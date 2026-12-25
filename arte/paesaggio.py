# Strumenti per dipingere un paesaggio intero con una luce sola: rumore, acqua in prospettiva, rami scolpiti a rilievo, inchiostro. Misure in unita' del disegno (1080 di larghezza)
import numpy as np,math,random
from PIL import Image,ImageDraw
from china import cr
from finitura import sfoca as _sf
W,H,Z=1080,1240,1.5;w,h=int(W*Z),int(H*Z)
YY,XX=(np.mgrid[0:h,0:w].astype(np.float32)+.5)/Z
sfoca=lambda a,s:_sf(a.astype(np.float32),max(.6,s*Z))
sm=lambda a,b,x:(lambda k:k*k*(3-2*k))(np.clip((x-a)/(b-a),0,1))
esa=lambda c:np.array([int(c[i:i+2],16) for i in(1,3,5)],np.float32)/255 if isinstance(c,str) else np.asarray(c,np.float32)
mixc=lambda a,b,k:esa(a)*(1-np.asarray(k)[...,None])+esa(b)*np.asarray(k)[...,None]
LU=np.array((-.52,-.62,.58));LU=LU/np.linalg.norm(LU);INK=esa('#120a1c')
def rampa(P,l):   # colori dal buio alla luce, a passi uguali
    P=[esa(p) for p in P];l=np.clip(l,0,1)*(len(P)-1);i=np.minimum(l.astype(int),len(P)-2);f=(l-i)[...,None];Q=np.stack(P);return Q[i]*(1-f)+Q[i+1]*f
def noise(sx,sy,seme,ot=4,g=.5,forma=None):   # rumore morbido a ottave, con grana larga sx e alta sy
    r=np.random.default_rng(seme);o=np.zeros((h,w),np.float32);a=1.
    for k in range(ot):
        a_,b_=int(H/sy)+5,int(W/sx)+5;t=r.standard_normal((a_,b_)).astype(np.float32);u,v=r.random(2)
        o+=a*np.asarray(Image.fromarray(t,'F').resize((w,h),Image.BICUBIC,box=(1+u,1+v,1+u+W/sx,1+v+H/sy)));a*=g;sx/=2;sy/=2
    return (o-o.mean())/(o.std()+1e-9)
def tile(b,seme,k0=1,k1=200,ax=1.,ay=1.,n=1024):   # trama che si ripete senza giunte
    f=np.fft.fftfreq(n)*n;fy,fx=np.meshgrid(f,f,indexing='ij');k=np.hypot(fx*ax,fy*ay);k[0,0]=1;s=k**-b*(k>=k0)*(k<=k1);s[0,0]=0
    t=np.fft.ifft2(np.fft.fft2(np.random.default_rng(seme).standard_normal((n,n)))*s).real;return (t/t.std()).astype(np.float32)
def samp(T,x,y):   # legge la trama in un punto qualunque
    n,m=T.shape[:2];x0,y0=np.floor(x),np.floor(y);u,v=(x-x0).astype(np.float32),(y-y0).astype(np.float32);i,j=x0.astype(int)%m,y0.astype(int)%n;i1,j1=(i+1)%m,(j+1)%n
    if T.ndim==3:u,v=u[...,None],v[...,None]
    return (T[j,i]*(1-u)+T[j,i1]*u)*(1-v)+(T[j1,i]*(1-u)+T[j1,i1]*u)*v
def cellule(x,y,seme,n=256):   # celle irregolari: (distanza dal centro, orlo, numero a caso, dx, dy)
    r=np.random.default_rng(seme);jx,jy,id_=r.uniform(.12,.88,(n,n)),r.uniform(.12,.88,(n,n)),r.random((n,n));ix,iy=np.floor(x).astype(int),np.floor(y).astype(int)
    F1=np.full(x.shape,9.,np.float32);F2=F1.copy();I=F1*0;DX=F1*0;DY=F1*0
    for a in(-1,0,1):
        for b in(-1,0,1):
            u,v=ix+a,iy+b;U,V=u%n,v%n;ex=u+jx[V,U]-x;ey=v+jy[V,U]-y;d=np.hypot(ex,ey);p=d<F1;F2=np.where(p,F1,np.minimum(F2,d));F1=np.where(p,d,F1);I=np.where(p,id_[V,U],I);DX=np.where(p,ex,DX);DY=np.where(p,ey,DY)
    return F1,F2-F1,I,DX,DY
class Tela:   # il quadro: si dipinge dal fondo verso chi guarda
    def __init__(s):s.C=np.zeros((h,w,3),np.float32)
    def su(s,C,A):A=np.clip(A,0,1)[...,None];s.C=s.C*(1-A)+esa(C)*A
    def luce(s,C,A):A=np.clip(A,0,1)[...,None];s.C=s.C+(1-s.C)*esa(C)*A
    def ombra(s,A,c='#0c0618'):A=np.clip(A,0,1)[...,None];s.C=s.C*(1-A)+s.C*esa(c)*A
    def salva(s,f):Image.fromarray((np.clip(s.C,0,1)*255).round().astype('uint8')).resize((W,H),Image.LANCZOS).save(f)
class China:   # pennellate su una maschera: spessore vivo, punte sottili
    def __init__(s,q=2,seme=1):s.q=q*Z;s.m=Image.new('L',(int(W*s.q),int(H*s.q)),0);s.d=ImageDraw.Draw(s.m);s.r=random.Random(seme)
    def t(s,P,sp,a=.25,b=.25,op=1,j=.08,mn=.06,liscia=True):
        Q=np.array(cr(P,False,8) if liscia and len(P)>2 else P,np.float32);n=len(Q)
        if n<2:return
        d=np.gradient(Q,axis=0);d/=np.hypot(d[:,0],d[:,1])[:,None]+1e-6;t=np.linspace(0,1,n);f=s.r.uniform(0,9)
        k=np.minimum(1,np.minimum(t/a if a else 1,(1-t)/b if b else 1));k=mn+(1-mn)*np.sin(k*np.pi/2)
        e=np.interp(t,np.linspace(0,1,len(sp)),sp) if isinstance(sp,(list,tuple)) else sp;e=e/2*k*(1+j*np.sin(t*n*.8+f)+j*np.sin(t*n*.3+f*2));e=np.maximum(e,.28)
        L=Q+np.c_[-d[:,1],d[:,0]]*e[:,None];R=Q-np.c_[-d[:,1],d[:,0]]*e[:,None];s.d.polygon([tuple(p) for p in np.r_[L,R[::-1]]*s.q],fill=int(255*op))
    def poli(s,P,op=1,liscia=False):s.d.polygon([(x*s.q,y*s.q) for x,y in(cr(P,True,8) if liscia else P)],fill=int(255*op))
    def a(s):return np.asarray(s.m.resize((w,h),Image.BOX),np.float32)/255
def tubi(R,k=.35,fino=7):   # rami: [(punti, larghezze), ...] -> altezza, maschera, posizione lungo e di traverso (in unita' del disegno). I rami si fondono, niente giunte
    A=np.full((h,w),-60.,np.float32);M=np.zeros((h,w),np.float32);Lu=np.zeros((h,w),np.float32);Tr=np.zeros((h,w),np.float32);Sp=np.ones((h,w),np.float32)
    for g,(P,S_) in enumerate(R):
        Q=np.array(cr(P,False,fino) if len(P)>2 else P,np.float32);n=len(Q);S=np.interp(np.linspace(0,1,n),np.linspace(0,1,len(S_)),S_)/2;c=np.r_[0,np.cumsum(np.hypot(*np.diff(Q,axis=0).T))]
        p=S.max()+3;x0,y0=np.floor((Q.min(0)-p)*Z).astype(int);x1,y1=np.ceil((Q.max(0)+p)*Z).astype(int);x0,y0=max(0,x0),max(0,y0);x1,y1=min(w,x1),min(h,y1)
        if x1<=x0 or y1<=y0:continue
        B=np.full((y1-y0,x1-x0),9.,np.float32);LL=np.zeros_like(B);TT=np.zeros_like(B);SS=np.ones_like(B)
        for i in range(n-1):
            a,b=Q[i],Q[i+1];p=max(S[i],S[i+1])+2;u0=max(x0,int((min(a[0],b[0])-p)*Z));u1=min(x1,int((max(a[0],b[0])+p)*Z)+1);v0=max(y0,int((min(a[1],b[1])-p)*Z));v1=min(y1,int((max(a[1],b[1])+p)*Z)+1)
            if u1<=u0 or v1<=v0:continue
            q=np.s_[v0-y0:v1-y0,u0-x0:u1-x0];x,y=XX[v0:v1,u0:u1],YY[v0:v1,u0:u1];d=b-a;l=float(d@d)+1e-6;e=np.clip(((x-a[0])*d[0]+(y-a[1])*d[1])/l,0,1);ex,ey=x-a[0]-e*d[0],y-a[1]-e*d[1]
            s=S[i]+e*(S[i+1]-S[i]);r=np.hypot(ex,ey)/s;f=r<B[q];B[q]=np.where(f,r,B[q]);LL[q]=np.where(f,c[i]+e*(c[i+1]-c[i]),LL[q]);TT[q]=np.where(f,np.sign(d[0]*ey-d[1]*ex)*r,TT[q]);SS[q]=np.where(f,s,SS[q])
        z=np.s_[y0:y1,x0:x1];hh=np.where(B<1,np.sqrt(np.clip(1-B*B,0,1))*SS,-60);kk=np.maximum(k*SS,.6);v=hh>A[z];mx=np.maximum(hh,A[z]);df=np.clip(1-np.abs(hh-A[z])/kk,0,1);A[z]=mx+np.where(mx>-1,df*df*kk*.25,0)
        M[z]=np.maximum(M[z],np.clip((1-B)*SS*Z+.5,0,1));Lu[z]=np.where(v,LL+g*137.7,Lu[z]);Tr[z]=np.where(v,np.arcsin(np.clip(TT,-1,1))*SS,Tr[z]);Sp[z]=np.where(v,SS,Sp[z])
    return A,M,Lu,Tr,Sp
def normali(A):gy,gx=np.gradient(A*Z);k=1/np.sqrt(gx*gx+gy*gy+1);return -gx*k,-gy*k,k
def orlo(M,sp=2.4,seme=1):   # inchiostro attorno alla sagoma, piu' grosso dal lato in ombra
    k=sfoca(M,sp*.8);d=int(1.4*Z);k=k+.3*(np.pad(k,((d,0),(d,0)),mode='edge')[:h,:w]-k);v=np.clip(.16+.05*noise(26,26,seme,2),.05,.28);return np.clip((k-v)*7,0,1)*(1-sm(.50,.94,sfoca(M,sp*.30)))
class Strato(Tela):   # un oggetto dipinto a parte, con la sua trasparenza: serve per il riflesso
    def __init__(s):s.C=np.zeros((h,w,3),np.float32);s.A=np.zeros((h,w),np.float32)
    def su(s,C,A):a=np.clip(A,0,1);n=a+s.A*(1-a);k=(a/np.maximum(n,1e-5))[...,None];s.C=s.C*(1-k)+esa(C)*k;s.A=n
def gb(x,y,a,b=None):return np.exp(-((XX-x)/a)**2-((YY-y)/(b or a))**2)
def assi(L,seme=1):   # tavole consumate: [(x0,y0,x1,y1,larghezza,rilievo), ...] -> altezza, sagoma, tono di ogni tavola, lungo, traverso. L'ultima sta davanti
    A=np.full((h,w),-9.,np.float32);M=np.zeros((h,w),np.float32);I=np.zeros((h,w),np.float32);Lu=np.zeros((h,w),np.float32);Tr=np.zeros((h,w),np.float32);r=random.Random(seme)
    n1,n2=noise(7,7,seme+500,3)*.45,noise(7,7,seme+501,3)*.45
    for k,(x0,y0,x1,y1,la,ri) in enumerate(L):
        D=math.hypot(x1-x0,y1-y0);cx,cy=(x1-x0)/D,(y1-y0)/D;p=la/2+4;a,b=max(0,int((min(x0,x1)-p)*Z)),min(w,int((max(x0,x1)+p)*Z));c,d=max(0,int((min(y0,y1)-p)*Z)),min(h,int((max(y0,y1)+p)*Z))
        if b<=a or d<=c:continue
        q=np.s_[c:d,a:b];x,y=XX[q]+n1[q]-x0,YY[q]+n2[q]-y0;u=x*cx+y*cy;v=-x*cy+y*cx;s1,s2=r.uniform(-1,1)*la*.12,r.uniform(-1,1)*la*.12;e=np.minimum(np.minimum(u+v*s1/la,D-u+v*s2/la),la/2-np.abs(v))
        m=np.clip(e*Z+.5,0,1);z=ri+np.minimum(np.maximum(e,0),1.6)*.9;s=m>.5;A[q]=np.where(s,z,A[q]);M[q]=np.maximum(M[q],m);I[q]=np.where(s,r.random(),I[q]);Lu[q]=np.where(s,u+k*91,Lu[q]);Tr[q]=np.where(s,v,Tr[q])
    return A,M,I,Lu,Tr
