# foglia di cavolo con volume vero: una superficie increspata in 3D, vista di fronte, col rovescio che si vede dove l'orlo si ripiega
import numpy as np
from china import *
from pezzi import *
mix=lambda a,b,k:'#'+''.join(f'{max(0,min(255,round(int(a[i:i+2],16)*(1-k)+int(b[i:i+2],16)*k))):02x}' for i in(1,3,5))
def tinta(P,d):return mix(P[2],P[1],d/.5) if d<.5 else mix(P[1],P[0],(d-.5)/.5)
def tra(P,Q,k):return tuple(mix(a,b,max(0,min(1,k))) for a,b in zip(P,Q))
sm=lambda a,b,x:(lambda k:k*k*(3-2*k))(np.clip((x-a)/(b-a),0,1))
LU=np.array((-.5,-.62,.6));LU=LU/np.linalg.norm(LU)
# luce, colore, ombra
VI=('#b79fdb','#5d4391','#20143c');CO_=('#efe9f2','#a994c4','#4a3a72');OR=('#c4dcd2','#5f8f92','#24344e');RO=('#cfd6d8','#8b8fb0','#3a3560')
class Foglia:
    zona=.72   # da qui in poi comincia il colore dell'orlo
    def __init__(s,costa,W,larga=.62,base=.22,punta=.8,cresp=18,pieghe=7,cima=5,coppa=.25,arco=0,seme=1,nu=74,nv=34,asim=1,bolle=5,piega=.42,ombra=.3,becco=.3,torce=0,pal=None):
        s.nu,s.nv=nu,nv;rng=np.random.default_rng(seme);s.rng=random.Random(seme);s.pal=pal or(VI,CO_,OR,RO)
        Q=np.array(cr(costa,False,24));d=np.r_[0,np.cumsum(np.hypot(*np.diff(Q,axis=0).T))];L=d[-1];s.L=L;s.W=W
        u=np.linspace(0,1,nu+1);v=np.linspace(-1,1,nv+1);U,V=np.meshgrid(u,v,indexing='ij')
        def rib(a):
            a=np.asarray(a);k=np.clip(a,0,1)*L;x=np.interp(k,d,Q[:,0]);y=np.interp(k,d,Q[:,1]);e=(Q[-1]-Q[-6]);e=e/np.hypot(*e);o=(a-np.clip(a,0,1))*L;return x+e[0]*o,y+e[1]*o
        f1,f2,f3,f4=rng.uniform(0,6.28,4);A=np.abs(V)
        w=W*(base+(1-base)*sm(0,larga,U))*(1-(1-punta)*sm(larga,1,U));w=w*np.where(V<0,asim,1/asim)
        lato=np.where(V<0,f1,f2);fr=pieghe*(1+.18*np.sin(U*5+lato));o1=np.sin(6.283*fr*U+lato);o1c=np.cos(6.283*fr*U+lato)
        o2=np.sin(3.1416*cima*V+f3);o2c=np.cos(3.1416*cima*V+f3);T=U**5;S_=A**2.2*sm(.05,.35,U)
        a=U-becco*V**2*U**2.2+.02*np.sin(V*7+f4)*T                       # l'orlo in cima gira
        a=a+cresp/L*(piega*S_*o1c)+cresp*.45/L*T*o2                        # ondulazioni che si accavallano
        bx,by=rib(a);e=.004;x1,y1=rib(a+e);x0,y0=rib(a-e);tx,ty=x1-x0,y1-y0;l=np.hypot(tx,ty)+1e-9;tx,ty=tx/l,ty/l
        w=w*(1+.05*np.sin(U*23+lato*2)+.035*np.sin(U*41+lato))+cresp*.5*S_*o1+cresp*.6*T*o2c*V
        s.X=bx-ty*V*w;s.Y=by+tx*V*w
        ven=np.abs(np.sin(3.1416*(bolle*1.6*(U-.33*A))));s.Z=coppa*W*V**2+arco*W*U**2+torce*W*V*U+cresp*1.5*(S_*o1+.8*T*o2)+W*.05*np.sqrt(ven+.02)*A*(1-A*.4)*2-W*.1*np.exp(-(A/.09)**2)*(1-U)
        s.U,s.V,s.bolle=U,V,bolle
        P=np.dstack([s.X,s.Y,s.Z]);du=np.gradient(P,axis=0);dv=np.gradient(P,axis=1);N=np.cross(du,dv);N/=np.linalg.norm(N,axis=2,keepdims=True)+1e-9
        if N[nu//3,nv//2,2]<0:N=-N
        s.N=N;s.ombra=ombra
        s.orlo=[(s.X[i,0],s.Y[i,0]) for i in range(nu+1)]+[(s.X[nu,j],s.Y[nu,j]) for j in range(1,nv+1)]+[(s.X[i,nv],s.Y[i,nv]) for i in range(nu-1,-1,-1)]
        s.x0,s.y0=float(s.X.mean()),float(s.Y.mean())
    def p(s,u,v):   # punto sulla foglia
        i=max(0,min(s.nu-1e-6,u*s.nu));j=max(0,min(s.nv-1e-6,(v+1)/2*s.nv));a,b=int(i),int(j);f,g=i-a,j-b
        return tuple(float((M[a,b]*(1-f)+M[a+1,b]*f)*(1-g)+(M[a,b+1]*(1-f)+M[a+1,b+1]*f)*g) for M in(s.X,s.Y))
    def disegna(s,linea=9,velo=.0,ombra_sotto=1,brina=1,vene=1,luce=0,u0=0,tr=1):
        pal,cuo,orl,rov=s.pal;L=[];nu,nv=s.nu,s.nv
        giu=f'<path d="{path([(x+10,y+16) for x,y in s.orlo])}" fill="#120a1c" opacity="{.55*ombra_sotto}" filter="url(#b2)"/>' if ombra_sotto else ''
        giu+=f'<path d="{path(s.orlo)}" fill="{INK}" stroke="{INK}" stroke-width="{linea*1.5:.0f}" stroke-linejoin="round"/>'
        N=s.N;Nc=(N[:-1,:-1]+N[1:,:-1]+N[:-1,1:]+N[1:,1:])/4;Nc=Nc/(np.linalg.norm(Nc,axis=2,keepdims=True)+1e-9);G=Nc[...,2]>0
        for i in range(nu):
            for j in range(nv):
                u,v=(i+.5)/nu,(j+.5)/nv*2-1;n=Nc[i,j]*(1 if G[i,j] else -1);l=.44+.6*float(n@LU)-.05+luce-s.ombra*(1-u)**2.5+s.rng.gauss(0,.014);e=max(abs(v),(u-.55)/.45 if u>.55 else 0)
                c=tra(pal,cuo,max(0,1-abs(v)/.42)*max(0,1-u*1.05)*1.1) if e<s.zona else tra(pal,orl,(e-s.zona)/(1-s.zona)*.85)
                if not G[i,j]:c=rov
                q=[(i,j),(i+1.3,j),(i+1.3,j+1.3),(i,j+1.3)];z=float(s.Z[i,j]+s.Z[i+1,j+1])/2
                L.append((z,f'<path d="{path([s.g(a,b) for a,b in q])}" fill="{tinta(c,max(0,min(1,l)))}"/>'))
        def tratto(a,b,w,dz=3):   # pezzetto di linea, con la sua profondita'
            (i,j),(k,m)=a,b;z=float(s.Z[i,j]+s.Z[k,m])/2+dz;L.append((z,f'<path d="M{s.X[i,j]:.1f} {s.Y[i,j]:.1f}L{s.X[k,m]:.1f} {s.Y[k,m]:.1f}" stroke="{INK}" stroke-width="{w:.1f}" stroke-linecap="round"/>'))
        r=s.rng.uniform(0,6)
        for i in range(int(u0*nu),nu):
            w=linea*(.62+.38*math.sin(i*.31+r))*min(1,.3+(i/nu-u0)*4);tratto((i,0),(i+1,0),w);tratto((i,nv),(i+1,nv),w*1.15)
        for j in range(nv):tratto((nu,j),(nu,j+1),linea*(.66+.34*math.sin(j*.5+r)))
        for i in range(nu):   # dove la superficie si ripiega nasce una linea
            for j in range(nv):
                if j+1<nv and G[i,j]!=G[i,j+1]:tratto((i,j+1),(i+1,j+1),linea*.55)
                if i+1<nu and G[i,j]!=G[i+1,j]:tratto((i+1,j),(i+1,j+1),linea*.55)
        o=giu+''.join(t for z,t in sorted(L,key=lambda k:k[0]))
        if vene:
            R=s.rng;v_=''
            for sg in(-1,1):
                k=s.bolle
                for q in range(k):
                    a=(q+.35+R.uniform(-.12,.12))/k*.74+.03;hi=R.uniform(.7,.86);P=[s.p(min(.97,a+.33*t+.05*t*t*(1-a)),sg*hi*t) for t in[m/9 for m in range(10)]]
                    v_+=brush([(x+2.5,y+4.5) for x,y in P],6.5*vene,.05,.8,INK,.62)+brush(P,7*vene*(1-a*.4),.02,.85,mix(cuo[0],pal[0],.35+.3*a),.95)
                    for t0,d in((.38,1),(.62,-1),(.7,1)):
                        b=P[int(t0*9)];ub=a+.33*t0;c=s.p(min(.98,ub+(.16 if d>0 else .05)),sg*min(.9,hi*t0+(.08 if d>0 else .26)));m=((b[0]+c[0])/2+R.uniform(-4,4),(b[1]+c[1])/2+R.uniform(-4,4));v_+=brush([b,m,c],3.6*vene,.05,.8,mix(cuo[0],pal[0],.55),.8)
            for sg,n_,op in((1,15,.8),(-1,8,.6)):   # tratteggio a china: segue le nervature, piu' fitto nella meta' in ombra
                for q in range(n_):
                    a=.06+.8*(q+R.uniform(-.3,.3))/n_;t0=R.choice((.12,.14,.9));t1=t0+R.uniform(.16,.34)*(1 if t0<.5 else -1);v_+=brush([s.p(max(0,min(.97,a+.33*t)),sg*t) for t in(t0,(t0+t1)/2,t1)],R.uniform(3,5.5)*tr,.05,.85,INK,op)
            C=[s.p(t,0) for t in[u0+(.95-u0)*m/15 for m in range(16)]];w=min(26,s.W*.2)
            v_+=brush([(x+w*.2,y+w*.3) for x,y in C],w*1.12,.01,.95,INK,.75)+brush(C,w,.01,.95,cuo[1])+brush([(x-w*.12,y-w*.16) for x,y in C],w*.5,.02,.9,cuo[0],.95)
            o+=clip(s.orlo,v_)
        if velo:o+=clip(s.orlo,f'<path d="{path(s.orlo)}" fill="#1a1030" opacity="{velo}"/>')
        if brina:
            R=s.rng;b='';E=s.orlo;n=len(E);qd=dentro(E);a0=int(n*.16)
            for k in range(a0,n-a0,1):
                if R.random()>.62*brina:continue
                T_=E[max(0,k-4):k+5];arco_=sum(math.dist(p,q) for p,q in zip(T_,T_[1:]))
                if math.dist(T_[0],T_[-1])<.62*arco_:continue   # dove l'orlo si pizzica niente grumi di brina
                x,y=E[k];dx,dy=E[min(n-1,k+1)][0]-E[k-1][0],E[min(n-1,k+1)][1]-E[k-1][1];h=math.hypot(dx,dy) or 1;nx,ny=-dy/h,dx/h
                if not qd(x+nx*6,y+ny*6):nx,ny=-nx,-ny
                l_=R.uniform(5,20)*brina;b+=brush([(x+nx*2,y+ny*2),(x+nx*l_*.5+R.uniform(-2,2),y+ny*l_*.5+R.uniform(-2,2)),(x+nx*l_+R.uniform(-4,4),y+ny*l_+R.uniform(-4,4))],R.uniform(3,6.5),.05,.8,R.choice(('#f4fbfb','#d5eef0','#b9dfe6')),R.uniform(.6,.95))
                if R.random()<.2:b+=f'<ellipse cx="{x+nx*(l_+R.uniform(2,16)):.0f}" cy="{y+ny*(l_+R.uniform(2,16)):.0f}" rx="{R.uniform(1.2,2.8):.1f}" ry="{R.uniform(1,2.4):.1f}" fill="#e6f6f6" opacity=".75"/>'
            o+=clip(E,b)
        return o
    def g(s,i,j):
        i=min(s.nu,i);j=min(s.nv,j);a,b=min(s.nu-1,int(i)),min(s.nv-1,int(j));f,g=i-a,j-b
        return tuple(float((M[a,b]*(1-f)+M[a+1,b]*f)*(1-g)+(M[a,b+1]*(1-f)+M[a+1,b+1]*f)*g) for M in(s.X,s.Y))
