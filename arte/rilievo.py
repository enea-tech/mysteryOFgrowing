# Scultura a rilievo: ogni pezzo e' un'altezza in pixel, con una luce sola. Le parti si fondono per altezza, quindi non esistono attaccature: dal volume escono luce, ombra nelle pieghe e riflesso bagnato
import numpy as np,io,base64
from PIL import Image,ImageDraw
from finitura import sfoca
from foglia import *
def rumore(sh,s,seme):   # come nella finitura, ma senza striature ai bordi: si calcola piu' largo e si ritaglia
    p=int(s*3)+4;n=sfoca(np.random.default_rng(seme).standard_normal((sh[0]+2*p,sh[1]+2*p)).astype(np.float32),s)[p:-p,p:-p];return n/(n.std()+1e-9)
N=1200;YY,XX=np.mgrid[0:N,0:N].astype(np.float32)
esa=lambda c:np.array([int(c[i:i+2],16) for i in(1,3,5)],np.float32)/255
def rampa(P,l):   # tre toni (luce, colore, ombra) -> immagine; P = tre colori o tre immagini
    a,b,c=(esa(q) if isinstance(q,str) else q for q in P);l=np.clip(l,0,1)[...,None];k=np.clip(l*2,0,1);j=np.clip(l*2-1,0,1);return (c*(1-k)+b*k)*(1-j)+a*j
def fondi(P,Q,k):   # palette miste punto per punto
    k=np.clip(k,0,1)[...,None];return [(esa(a) if isinstance(a,str) else a)*(1-k)+(esa(b) if isinstance(b,str) else b)*k for a,b in zip(P,Q)]
def masc(Q,z=3):
    m=Image.new('L',(N*z//1,N*z//1),0);ImageDraw.Draw(m).polygon([(x*z,y*z) for x,y in Q],fill=255);return np.asarray(m.resize((N,N),Image.BOX),np.float32)/255
def gonfia(m,alto,giri=2600,q=5):   # membrana gonfiata sulla sagoma, poi radice: volume tondo e pieno
    n=N//q;a=np.asarray(Image.fromarray((m*255).astype('uint8')).resize((n,n),Image.BOX),np.float32)/255;a=(a>.5)*1.;a=np.pad(a,((0,60),(0,0)),mode='edge');u=np.zeros(a.shape,np.float32)
    for _ in range(giri):u=a*(.25*(np.roll(u,1,0)+np.roll(u,-1,0)+np.roll(u,1,1)+np.roll(u,-1,1))+.01)
    u=np.sqrt(np.maximum(u,0))[:n];u=np.asarray(Image.fromarray(u.astype(np.float32),'F').resize((N,N),Image.BICUBIC));return np.maximum(0,sfoca(u,3)/u.max()*alto)
def lin(P,pad,n=14,liscia=True):   # distanza da una curva: (finestra, distanza, posizione 0..1, lato)
    Q=np.array(cr(P,False,n) if liscia else P,np.float32);x0,y0=np.maximum(0,Q.min(0)-pad).astype(int);x1,y1=np.minimum(N,Q.max(0)+pad+1).astype(int);s=np.s_[max(0,y0):max(1,y1),max(0,x0):max(1,x1)];x,y=XX[s],YY[s]
    L=np.r_[0,np.cumsum(np.hypot(*np.diff(Q,axis=0).T))];B=np.full(x.shape,1e9,np.float32);T=np.zeros_like(B);Z=np.ones_like(B)
    for i in range(len(Q)-1):
        a,b=Q[i],Q[i+1];d=b-a;l=float(d@d)+1e-9;k=np.clip(((x-a[0])*d[0]+(y-a[1])*d[1])/l,0,1);ex,ey=x-a[0]-k*d[0],y-a[1]-k*d[1];e=ex*ex+ey*ey;v=e<B;B=np.where(v,e,B);T=np.where(v,(L[i]+k*(L[i+1]-L[i]))/L[-1],T);Z=np.where(v,np.sign(d[0]*(y-a[1])-d[1]*(x-a[0])+1e-6),Z)
    return s,np.sqrt(B),T,Z
def punta(t,a,b):k=np.minimum(1,np.minimum(t/a if a else 1,(1-t)/b if b else 1));return np.sin(np.clip(k,0,1)*np.pi/2)
def bozza(H,cx,cy,rx,ry,h,rot=0,e=2.):   # gobba o conca morbida
    c,s=math.cos(math.radians(rot)),math.sin(math.radians(rot));x,y=XX-cx,YY-cy;u=(x*c+y*s)/rx,(-x*s+y*c)/ry;H+=h*np.exp(-(u[0]**2+u[1]**2)**(e/2))
def solco(H,P,w,h,lab=0,a=.3,b=.4,lw=1.5):   # piega: un solco, e volendo la carne che gli si gonfia accanto (lab>0 a destra del tratto, <0 a sinistra)
    s,d,t,z=lin(P,w*(4+3*lw));k=punta(t,a,b);H[s]-=h*np.exp(-(d/w)**2)*k
    if lab:H[s]+=abs(lab)*np.exp(-((d*z*np.sign(lab)-w*1.9*lw)/(w*1.5*lw))**2)*k
def somma(A,B,k):   # unione morbida di due volumi: nessuna giunta
    h=np.clip(.5+.5*(A-B)/k,0,1);return B*(1-h)+A*h+k*h*(1-h)
def tubo_h(P,W,sch=1.,n=14):   # corno, antenna: larghezza variabile, sezione tonda
    W_=max(W(t) for t in np.linspace(0,1,20));s,d,t,z=lin(P,W_/2+4,n);w=np.interp(t,np.linspace(0,1,60),[W(q)/2 for q in np.linspace(0,1,60)]);u=d/w;H=np.full((N,N),-1e3,np.float32);T=np.zeros((N,N),np.float32);M=np.zeros((N,N),np.float32);S=np.zeros((N,N),np.float32)
    H[s]=np.where(u<1,np.sqrt(np.clip(1-u*u,0,1))*w*sch,-1e3);T[s]=t;M[s]=np.clip((w-d)+.5,0,1);S[s]=u*z;return H,M,T,S
def squame(passo,seme,sx=1.,sy=1.,piega=0,ox=None,oy=None):   # pelle di lumaca: granelli irregolari separati da canaletti; torna (bordo 0..1, numero casuale del granello)
    r=np.random.default_rng(seme);x=(XX if ox is None else ox)/(passo*sx);y=(YY if oy is None else oy)/(passo*sy);x=x+rumore((N,N),34,seme+1)*piega;y=y+rumore((N,N),34,seme+2)*piega;x-=x.min()-2;y-=y.min()-2;gx,gy=int(x.max())+4,int(y.max())+4;jx,jy,id_=r.uniform(.08,.92,(gy,gx)),r.uniform(.08,.92,(gy,gx)),r.random((gy,gx));ix,iy=x.astype(int),y.astype(int);F1=np.full(x.shape,9.,np.float32);F2=F1.copy();I=F1*0
    for a in(-1,0,1):
        for b in(-1,0,1):
            u,v=ix+a,iy+b;d=np.hypot(u+jx[v,u]-x,v+jy[v,u]-y);p=d<F1;F2=np.where(p,F1,np.minimum(F2,d));F1=np.where(p,d,F1);I=np.where(p,id_[v,u],I)
    return np.clip((F2-F1)/.34,0,1),I
def normali(H):gy,gx=np.gradient(H);k=1/np.sqrt(gx*gx+gy*gy+1);return -gx*k,-gy*k,k
HV=LU+np.array((0,0,1.));HV=HV/np.linalg.norm(HV)
def luci(H,pal,base=.43,forza=.56,cavo=.030,bagno=0,luc=46,verde=.0,viola=0,grana=.012,seme=1,scuro=None):   # altezza + colori -> immagine
    nx,ny,nz=normali(H);l=base+forza*(nx*LU[0]+ny*LU[1]+nz*LU[2])*1.0;l=l-np.clip((sfoca(H,5)-H)*cavo,-.10,.34)-np.clip((sfoca(H,20)-H)*cavo*.35,-.06,.22)
    if scuro is not None:l=l-scuro
    l=l+np.random.default_rng(seme).standard_normal(H.shape).astype(np.float32)*grana;C=rampa(pal,l)
    if verde:k=np.clip((nx*.86+ny*.12-.60)/.3,0,1)[...,None]*verde;C=C*(1-k)+esa('#a8dc4a')*k
    if viola:k=np.clip((nx*.9-ny*.1-.42)/.5,0,1)[...,None]*viola;C=C+(1-C)*k*esa('#8a5cf0')
    if np.any(bagno):k=np.clip(nx*HV[0]+ny*HV[1]+nz*HV[2],0,1)**luc;k=(np.clip(k,0,1)*bagno*(.55+.45*np.clip(rumore(H.shape,9,seme+5)+.4,0,1)))[...,None];C=C+(1-C)*k*np.array([1,.97,.88],np.float32)
    return np.clip(C,0,1)
def immagine(C,m,filo=0):   # pezzo -> svg, ritagliato; filo = l'orlo sfuma nell'inchiostro, cosi' tra colore e contorno non resta luce
    if filo:k=(1-sm(.62,.97,sfoca(m,2)))[...,None];C=C*(1-k)+esa(INK)*k
    y,x=np.where(m>.003);a,b,c,d=y.min(),y.max()+1,x.min(),x.max()+1;f=io.BytesIO();Image.fromarray((np.dstack([np.clip(C,0,1),np.clip(m,0,1)])[a:b,c:d]*255).round().astype('uint8'),'RGBA').save(f,'PNG');return f'<image x="{c}" y="{a}" width="{d-c}" height="{b-a}" href="data:image/png;base64,{base64.b64encode(f.getvalue()).decode()}"/>'
def ombra(m,dx=9,dy=15,s=9,k=.62,dove=None):   # ombra di contatto su quello che c'e' sotto
    o=sfoca(m,s);o=np.pad(o,((dy,0),(dx,0)),mode='edge')[:N,:N]*k;o=o*dove if dove is not None else o;return immagine(np.zeros((N,N,3),np.float32)+esa('#0c0514'),o)
def contorno(m,w=8,seme=1):   # inchiostro attorno alla sagoma, piu' spesso in basso a destra
    k=sfoca(m,w*.8);k=k+.35*(np.pad(k,((2,0),(2,0)),mode='edge')[:N,:N]-k);v=np.clip(.13+.04*rumore((N,N),26,seme),.05,.25);return immagine(np.zeros((N,N,3),np.float32)+esa(INK),np.clip((k-v)*9,0,1))
