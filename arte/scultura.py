# Scultura vera: superfici nello spazio dentro una sola memoria di profondita'. Le parti si toccano, si coprono e si fanno ombra da sole; poi luce unica e inchiostro
import os,math,random,numpy as np
from PIL import Image,ImageDraw
from paesaggio import samp,tile,cellule,mixc,esa,rampa,sm
from finitura import sfoca as _sf
from china import cr
G=float(os.environ.get('ZOOM','2'));n=int(1200*G);INK=esa('#120a1c')
yy,xx=(np.mgrid[0:n,0:n].astype(np.float32)+.5)/G
sfoca=lambda a,s:_sf(a.astype(np.float32),max(.5,s*G))
LU=np.array((-.50,-.62,.60),np.float32);LU/=np.linalg.norm(LU);HV=LU+np.array((0,0,1.),np.float32);HV/=np.linalg.norm(HV)
def rum(s,seme,ot=3,g=.5):   # rumore morbido sul foglio
    r=np.random.default_rng(seme);o=np.zeros((n,n),np.float32);a=1.
    for k in range(ot):
        q=int(1200/s)+5;u,v=r.random(2);o+=a*np.asarray(Image.fromarray(r.standard_normal((q,q)).astype(np.float32),'F').resize((n,n),Image.BICUBIC,box=(1+u,1+v,1+u+1200/s,1+v+1200/s)));a*=g;s/=2
    return o/(o.std()+1e-9)
norm3=lambda V:V/(np.linalg.norm(V,axis=-1,keepdims=True)+1e-9)
class Scena:
    def __init__(s):s.D=np.full(n*n,-1e6,np.float32);s.N=np.zeros((n*n,3),np.float32);s.U,s.V,s.R=(np.zeros(n*n,np.float32) for _ in range(3));s.M=np.zeros(n*n,np.int16);s.I=np.zeros(n*n,np.int32);s.T=np.zeros(n*n,np.int32)
    def mesh(s,X,Y,D,mat,oid,U,V,due=True,Nn=None):   # superficie fitta: ogni punto e' piu' piccolo di un pixel. R = -1 dove si vede il rovescio
        P=np.dstack([X,Y,D]).astype(np.float32)
        if Nn is None:Nn=norm3(np.cross(np.gradient(P,axis=0),np.gradient(P,axis=1)))
        f=np.sign(Nn[...,2]+1e-9);Nn=Nn*f[...,None] if due else Nn
        ix,iy=np.floor(P[...,0]*G).astype(np.int32).ravel(),np.floor(P[...,1]*G).astype(np.int32).ravel();ok=(ix>=0)&(iy>=0)&(ix<n)&(iy<n)&((Nn[...,2]>0).ravel());k=np.flatnonzero(ok);l=iy[k]*n+ix[k];d=P[...,2].ravel()[k]
        a=d>s.D[l];k,l,d=k[a],l[a],d[a];o=np.argsort(d);s.T[l[o]]=o;v=s.T[l]==np.arange(len(l));k,l,d=k[v],l[v],d[v]
        s.D[l]=d;s.N[l]=Nn.reshape(-1,3)[k];s.U[l]=np.broadcast_to(U,X.shape).ravel()[k];s.V[l]=np.broadcast_to(V,X.shape).ravel()[k];s.R[l]=f.ravel()[k];s.M[l]=mat;s.I[l]=oid
    def campo(s,H,m,d0,mat,oid):   # un rilievo (disegnato a 1200) che entra nella stessa memoria
        up=lambda a:np.asarray(Image.fromarray(a.astype(np.float32),'F').resize((n,n),Image.BICUBIC));H,m=up(H),up(m);gy,gx=np.gradient(H*G);k=1/np.sqrt(gx*gx+gy*gy+1);N_=np.dstack([-gx*k,-gy*k,k]).reshape(-1,3);d=(H+d0).ravel();a=(m.ravel()>.5)&(d>s.D)
        s.D[a]=d[a];s.N[a]=N_[a];s.U[a]=xx.ravel()[a];s.V[a]=yy.ravel()[a];s.R[a]=1;s.M[a]=mat;s.I[a]=oid
    def chiudi(s):   # si torna a immagini; eventuali puntini vuoti si riempiono coi vicini
        q=lambda a:a.reshape((n,n)+a.shape[1:]);s.D,s.N,s.U,s.V,s.R,s.M,s.I=map(q,(s.D,s.N,s.U,s.V,s.R,s.M,s.I));del s.T
        for _ in range(2):
            v=s.M>0;c=sum(np.roll(v,(a,b),(0,1)).astype(np.int8) for a in(-1,0,1) for b in(-1,0,1));bu=(~v)&(c>=6)
            for a,b in((0,1),(1,0),(0,-1),(-1,0)):
                g=bu&np.roll(v,(a,b),(0,1))&(s.M==0)
                for A in(s.D,s.N,s.U,s.V,s.R,s.M,s.I):A[g]=np.roll(A,(a,b),(0,1))[g]
        s.v=s.M>0;s.m=s.v.astype(np.float32);return s
    def media(s,A,q):return sfoca(A*s.m,q)/np.maximum(sfoca(s.m,q),1e-3)
    def ombre(s,lung=150,passi=44,k=1.):   # ombra portata: si cammina verso la luce e si guarda se qualcosa sta davanti
        o=np.zeros((n,n),np.float32);D=np.where(s.v,s.D,-1e6);r=LU[2]/math.hypot(LU[0],LU[1]);ux,uy=LU[0]/math.hypot(LU[0],LU[1]),LU[1]/math.hypot(LU[0],LU[1])
        for i in range(1,passi+1):
            t=lung*(i/passi)**1.6+1.5;a,b=int(round(-ux*t*G)),int(round(-uy*t*G));q=np.roll(D,(b,a),(0,1));o=np.maximum(o,np.clip((q-D-t*r-1.2)/(3+t*.16),0,1)*np.clip(1.25-t/lung,0,1))
        return sfoca(o,1.1)*s.m*k
    def cavita(s):return np.clip((s.media(s.D,3)-s.D)*.05,-.05,.22)+np.clip((s.media(s.D,9)-s.D)*.022,-.05,.24)+np.clip((s.media(s.D,30)-s.D)*.008,-.04,.22)
    def segni(s,t=2.6,grosso=1.):   # inchiostro dove una cosa finisce davanti a un'altra: piu' salto, piu' spessore
        e=np.zeros((n,n),np.float32);D=np.where(s.v,s.D,-300)
        for a,b in((0,1),(1,0),(1,1),(1,-1)):j=np.abs(D-np.roll(D,(a,b),(0,1)))*G/2;e=np.maximum(e,np.clip((j-t)/3,0,1)*(.52+.48*np.clip(j/60,0,1)))
        e*=sfoca(s.m,2)>.02;k=sfoca(e,1.15)*G/2;v=.20+.07*rum(30,901,3);return np.clip((k*2.1*grosso-v)*4.2,0,1)
def tubo3(P,r,giri=1.6,nt=None,na=None,rilievo=None):   # un tubo lungo una linea nello spazio. r: funzione di t; rilievo(t,a) in frazione del raggio
    P=np.array(P,np.float32);Q=np.stack([np.array(cr([(p[k],0) for p in P],False,30))[:,0] for k in range(3)],1) if len(P)>2 else P
    c=np.r_[0,np.cumsum(np.linalg.norm(np.diff(Q,axis=0),axis=1))];L=c[-1];rm=max(r(t) for t in np.linspace(0,1,12));nt=nt or max(8,int(L*G*giri));na=na or max(12,int(6.3*rm*G*giri));t=np.linspace(0,1,nt);C=np.stack([np.interp(t*L,c,Q[:,k]) for k in range(3)],1)
    C=np.stack([np.convolve(np.pad(C[:,k],8,mode='edge'),np.ones(17)/17,'valid') if nt>40 else C[:,k] for k in range(3)],1);T=norm3(np.gradient(C,axis=0));ref=np.tile(np.array((0,0,1.)),(nt,1));ref[np.abs(T[:,2])>.94]=(0,1,0);A=norm3(np.cross(T,ref));B=np.cross(A,T)
    a=np.linspace(0,2*np.pi,na);tt,aa=np.meshgrid(t,a,indexing='ij');R=np.array([r(q) for q in np.linspace(0,1,80)]);R=np.interp(tt,np.linspace(0,1,80),R)
    if rilievo is not None:R=R*(1+rilievo(tt*L,aa))
    X=C[:,None,:]+A[:,None,:]*(np.cos(aa)*R)[...,None]+B[:,None,:]*(np.sin(aa)*R)[...,None];return X[...,0],X[...,1],X[...,2],tt,aa/(2*np.pi)
def segno(L,G_=None,liscia=True):   # tratti di pennello: [(punti, spessore, attacco, coda), ...] -> maschera
    q=G*2;m=Image.new('L',(int(1200*q),)*2,0);d=ImageDraw.Draw(m);R=random.Random(7)
    for P,sp,a,b in L:
        Q=np.array(cr(P,False,10) if len(P)>2 else P,np.float32);k=len(Q);T=np.gradient(Q,axis=0);T/=np.hypot(T[:,0],T[:,1])[:,None]+1e-6;t=np.linspace(0,1,k);f=R.uniform(0,9);e=np.minimum(1,np.minimum(t/a if a else 1,(1-t)/b if b else 1));e=(.05+.95*np.sin(e*np.pi/2))*sp/2*(1+.07*np.sin(t*k*.7+f)+.05*np.sin(t*k*.23+f*2));A=Q+np.c_[-T[:,1],T[:,0]]*e[:,None];B=Q-np.c_[-T[:,1],T[:,0]]*e[:,None];d.polygon([tuple(p) for p in np.r_[A,B[::-1]]*q],fill=255)
    return np.asarray(m.resize((n,n),Image.BOX),np.float32)/255
def poli(P,liscia=True):
    q=G*2;m=Image.new('L',(int(1200*q),)*2,0);ImageDraw.Draw(m).polygon([(x*q,y*q) for x,y in(cr(P,True,10) if liscia else P)],fill=255);return np.asarray(m.resize((n,n),Image.BOX),np.float32)/255
# ═══ colore: ogni materia ha la sua scala dal buio alla luce; luna in alto, viola che torna dal basso ═══
e_=lambda c:c if isinstance(c,np.ndarray) else esa(c)
mc=lambda a,b,k:e_(a)*(1-np.asarray(k)[...,None])+e_(b)*np.asarray(k)[...,None]
class Quadro:
    def __init__(q,S,seme=1,ombra=1.):
        q.S=S;q.l=.36+.60*(S.N@LU)-S.cavita();q.o=S.ombre()*ombra;q.C=np.zeros((n,n,3),np.float32);q.sp=np.clip(S.N@HV,0,1);q.gr=np.random.default_rng(seme).standard_normal((n,n)).astype(np.float32)*.012
        q.su=np.clip(-(S.N[...,0]*.62+S.N[...,1]*.78),0,1);q.giu=np.clip(S.N[...,0]*.45+S.N[...,1]*.85,0,1)
    def tinta(q,sel,P,tono=0,om=.24,luc=0,dur=40,luna=.30,viola=.34,forza=1.):   # P: colori dal buio alla luce, uno per tutti o uno per pixel
        i=np.nonzero(sel)
        if not len(i[0]):return
        g=lambda a:a[i] if isinstance(a,np.ndarray) and a.shape[:2]==(n,n) else a;l=np.clip(.40+(q.l[i]-.40)*forza+g(tono)-om*q.o[i]+q.gr[i],0,1)*(len(P)-1);k=np.minimum(l.astype(int),len(P)-2);f=(l-k)[:,None];Q=np.stack([np.broadcast_to(g(e_(p)),(len(l),3)) for p in P]);r=np.arange(len(l));C=Q[k,r]*(1-f)+Q[k+1,r]*f
        a=(sm(.55,.98,q.su[i])*luna*(1-q.o[i]*.8))[:,None];C=C+(1-C)*esa('#eef0b4')*a;a=(sm(.30,.95,q.giu[i])*viola)[:,None];C=C+(1-C)*esa('#6646ac')*a*.75
        if luc:a=(q.sp[i]**dur*luc*(1-.85*q.o[i]))[:,None];C=C+(1-C)*esa('#fbf8e2')*a
        q.C[i]=C
    def velo(q,c,a):a=np.clip(a,0,1)[...,None];q.C=q.C*(1-a)+e_(c)*a
    def luce(q,c,a):a=np.clip(a,0,1)[...,None];q.C=q.C+(1-q.C)*e_(c)*a
