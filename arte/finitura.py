# Finitura pittorica unica: toglie l'effetto "forme sovrapposte".
# linee organiche -> colore sfumato dentro i contorni -> volume e luce unica -> ombre di contatto -> linee colorate -> pennellata
import numpy as np,sys
from PIL import Image,ImageFilter
INK=np.array([18,12,20])/255.
def box(a,r):
    r=max(1,int(r));
    for ax in(0,1):
        p=[(0,0)]*a.ndim;p[ax]=(r+1,r);c=np.cumsum(np.pad(a,p,mode='edge'),axis=ax,dtype=np.float64);n=a.shape[ax]
        a=(np.take(c,range(2*r+1,2*r+1+n),axis=ax)-np.take(c,range(0,n),axis=ax))/(2*r+1)
    return a.astype(np.float32)
def sfoca(a,s):
    r=max(1,round(s*.98));return box(box(box(a,r),r),r)
def rumore(sh,s,seme):
    n=np.random.default_rng(seme).standard_normal(sh).astype(np.float32);n=sfoca(n,s);return n/(n.std()+1e-9)
def sposta(im,dx,dy):
    h,w=im.shape[:2];y,x=np.mgrid[0:h,0:w].astype(np.float32);x=np.clip(x+dx,0,w-1.01);y=np.clip(y+dy,0,h-1.01);i,j=x.astype(int),y.astype(int);u,v=(x-i)[...,None],(y-j)[...,None]
    return im[j,i]*(1-u)*(1-v)+im[j,i+1]*u*(1-v)+im[j+1,i]*(1-u)*v+im[j+1,i+1]*u*v
S=lambda a,b,x:np.clip((x-a)/(b-a),0,1)**2*(3-2*np.clip((x-a)/(b-a),0,1))
lum=lambda c:c@np.array([.3,.59,.11],np.float32)
def filt(m,k,f):return np.asarray(Image.fromarray((np.clip(m,0,1)*255).astype('uint8')).filter(f(k)),np.float32)/255
def finitura(im,onda=4.5,giri=130,vol=.62,ao=.5,linea=.8,seme=4,zone=None,morbido=.085):
    a=np.asarray(im.convert('RGBA'),np.float32)/255;h,w=a.shape[:2]
    a[...,:3]*=a[...,3:];a=sposta(a,rumore((h,w),46,seme)*onda+rumore((h,w),5,seme+1)*.8,rumore((h,w),46,seme+2)*onda+rumore((h,w),5,seme+3)*.8)
    A=a[...,3];C=a[...,:3]/np.maximum(A,1e-3)[...,None];C=np.clip(C,0,1);L=lum(C)
    ink=1-S(.075,.17,L);ink[A<.5]=1
    fitto=S(.8,.97,box(ink,13)) ;fitto=fitto*S(.96,.995,box(A,22)); ink=ink*(1-fitto)   # le grandi zone scure sono colore, non linea
    grosse=filt(filt(ink,7,ImageFilter.MinFilter),9,ImageFilter.MaxFilter);grosse[A<.5]=1
    # colore sotto le linee
    W=(1-S(.25,.6,ink))*(A>.6);B=np.zeros_like(C);R=np.ones((h,w),np.float32)
    for s in(3,8,22):
        den=sfoca(W,s);num=sfoca(C*W[...,None],s);k=np.minimum(R,S(.02,.12,den));B+=num/np.maximum(den,1e-4)[...,None]*k[...,None];R=R-k
    B=B+R[...,None]*C;U=B*S(.25,.6,ink)[...,None]+C*(1-S(.25,.6,ink))[...,None]
    # sfumatura che si ferma ai contorni e alle luci forti
    cond=1-.985*S(.3,.7,np.maximum(ink*.75,grosse))
    def diff(D,c,n):
        for _ in range(n):
            O=np.zeros_like(D)
            for a_,b_ in((np.s_[1:],np.s_[:-1]),(np.s_[:,1:],np.s_[:,:-1])):
                N=D[a_]-D[b_];q_=(np.minimum(c[a_],c[b_])*np.exp(-(np.abs(N).max(-1)/morbido)**2))[...,None]*N;O[b_]+=q_;O[a_]-=q_
            D=D+.23*O
        return D
    h2,w2=h//2*2,w//2*2;m4=lambda x:(x[0:h2:2,0:w2:2]+x[1:h2:2,0:w2:2]+x[0:h2:2,1:w2:2]+x[1:h2:2,1:w2:2])/4
    G=diff(m4(U),m4(cond),giri//4);G=np.dstack([np.asarray(Image.fromarray(G[...,k_].copy()).resize((w,h),Image.BICUBIC)) for k_ in range(3)])
    vic=np.exp(-(np.abs(G-U).max(-1)/.13)**4)[...,None];D=diff(G*vic+U*(1-vic),cond,12)
    P=D*.84+U*.16
    # volume: ogni zona gonfiata, poi tutta la figura insieme
    q=4;hh,ww=h//q,w//q;m=np.asarray(Image.fromarray((grosse*255).astype('uint8')).resize((ww,hh),Image.BOX),np.float32)/255;lib=1-S(.2,.5,m);u=np.zeros((hh,ww),np.float32)
    for _ in range(900):u=lib*(.25*(np.roll(u,1,0)+np.roll(u,-1,0)+np.roll(u,1,1)+np.roll(u,-1,1))+.0045)
    u=np.sqrt(np.maximum(u,0));al=np.asarray(Image.fromarray((A*255).astype('uint8')).resize((ww,hh),Image.BOX),np.float32)/255
    H=sfoca(u,2)*26+sfoca(al,26)*70+sfoca(al,9)*14;gy,gx=np.gradient(H);n=1/np.sqrt(gx*gx+gy*gy+1);sh=(gx*.52+gy*.6)*n+n*.61
    sh=np.asarray(Image.fromarray(sh.astype(np.float32),'F').resize((w,h),Image.BICUBIC));sh=sfoca(sh,3)-.61
    # luce calda, ombra viola
    k=vol*sh[...,None];lu=np.clip(k,0,1);om=np.clip(-k,0,1)
    P=np.clip(P,0,1)**.93;P=P+(1-P)*lu*np.array([.95,.86,.66])*(.4+P);P=P+(1-P)*(S(.16,.34,sh)[...,None]*vol)*np.array([.3,.28,.2])*(.3+P);P=P*(1-om*np.array([.66,.8,.55]))
    # ombre di contatto, spostate verso il basso a destra
    g=grosse*(A>.5);o1=np.roll(np.roll(sfoca(g,9),7,0),5,1);o2=sfoca(ink*(A>.5),3)
    P*=1-(ao*o1+.16*o2)[...,None]*np.array([.8,.95,.72])
    # pennellata e pigmento
    t=np.random.default_rng(seme+9).standard_normal((h,w)).astype(np.float32);b=sum(np.roll(np.roll(t,i,0),-i*2//3,1) for i in range(-9,10));b=sfoca(b,1);b/=b.std();pig=rumore((h,w),16,seme+7)
    P*=(1+.011*b+.04*pig)[...,None]
    # linee: tono scuro del colore vicino all'interno, inchiostro pieno sul bordo esterno
    est=1-S(.55,.97,sfoca(A,9));loc=sfoca(P,4)*.27+INK*.35;mix=(linea*(1-est)*(1-.35*S(.5,1,grosse)))[...,None]
    Lc=INK*(1-mix)+loc*mix;op=S(.12,.8,ink)[...,None];R_=P*(1-op)+Lc*op
    R_=np.clip(R_,0,1);R_=R_+.05*(R_-lum(R_)[...,None])
    return Image.fromarray((np.dstack([np.clip(R_,0,1),A])*255).round().astype('uint8'),'RGBA')
if __name__=='__main__':
    finitura(Image.open(sys.argv[1])).save(sys.argv[2])
