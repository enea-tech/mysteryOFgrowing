# Sgrinfio: ladro di pianerottolo. Il cappuccio e' il guscio di carta di un alchechengi secco, la faccia e' la bacca; sotto il braccio c'e' lo zerbino di casa tua
T_=open('micelio.py').read();exec(T_[:T_.index('# ciocca di micelio')])
random.seed(17);RN=np.random.default_rng(17)
sp=lambda P,n=24:np.array(cr(P,False,n))
# ═══ superficie qualunque: P[i,j] = punti in 3D, le normali guardano fuori
class Sup:
    def __init__(s,P,fuori):
        s.P=P;s.nt,s.nu=P.shape[0]-1,P.shape[1]-1;N=np.cross(np.gradient(P,axis=0),np.gradient(P,axis=1));N/=np.linalg.norm(N,axis=2,keepdims=True)+1e-9
        s.N=N*np.sign((N*fuori)[s.nt//3].sum())
    def g(s,i,j):
        i=max(0,min(s.nt,i));j=max(0,min(s.nu,j));a,b=min(s.nt-1,int(i)),min(s.nu-1,int(j));f,q=i-a,j-b;p=(s.P[a,b]*(1-f)+s.P[a+1,b]*f)*(1-q)+(s.P[a,b+1]*(1-f)+s.P[a+1,b+1]*f)*q
        return (float(p[0]),float(p[1]))
    def z(s,i,j):return float(s.N[max(0,min(s.nt,int(i))),max(0,min(s.nu,int(j))),2])
# tubo ombreggiato lungo una curva: dita, picciolo
def tubo(P,W,pal,ril=lambda t:0,linea=13,ombra=1,k7=8,n=18):
    Q=cr(P,False,n);N=len(Q);nor=[]
    for i in range(N):
        a,b=Q[max(0,i-1)],Q[min(N-1,i+1)];dx,dy=b[0]-a[0],b[1]-a[1];h=math.hypot(dx,dy) or 1;nor.append((-dy/h,dx/h))
    w=[W(i/(N-1))/2 for i in range(N)];q=lambda i,m:(Q[i][0]+nor[i][0]*w[i]*m,Q[i][1]+nor[i][1]*w[i]*m);D=[q(i,1) for i in range(N)]+[q(i,-1) for i in range(N)][::-1]
    s=(f'<path d="{path([(x+8,y+14) for x,y in D])}" fill="#12060c" opacity="{.62*ombra}" filter="url(#b0)"/>' if ombra else '')+f'<path d="{path(D)}" fill="{INK}" stroke="{INK}" stroke-width="{linea}" stroke-linejoin="round"/>'
    for i in range(N-1):
        t=i/(N-1);p=pal(t);j=min(N-1,i+1)
        for k in range(k7):
            a,b=-1+k*2/k7,min(1,-1+(k+1.4)*2/k7);m=(a+b)/2;l=.42+.55*(m*nor[i][0]*LU[0]+m*nor[i][1]*LU[1]+math.sqrt(max(0,1-m*m))*LU[2])+ril(t)+random.gauss(0,.012);e=(Q[j][0]+(Q[j][0]-Q[i][0])*.3-Q[j][0],Q[j][1]+(Q[j][1]-Q[i][1])*.3-Q[j][1])
            A,B,C,E_=q(i,a),q(j,a),q(j,b),q(i,b);s+=f'<path d="{path([A,(B[0]+e[0],B[1]+e[1]),(C[0]+e[0],C[1]+e[1]),E_])}" fill="{tinta(p,max(0,min(1,l)))}"/>'
    return s,q,N
# ═══ IL GUSCIO ═══
PR=sp([(9,52),(20,78),(44,106),(104,134),(190,172),(270,236),(314,326),(330,424),(326,560),(306,690),(274,800),(244,884),(240,950),(286,1006),(372,1040)]);d_=np.r_[0,np.cumsum(np.hypot(*np.diff(PR,axis=0).T))];LT=d_[-1];prof=lambda t:(np.interp(t*LT,d_,PR[:,0]),np.interp(t*LT,d_,PR[:,1]))
WY=[(0,0),(388,0),(396,.17),(414,.37),(452,.55),(500,.67),(570,.745),(680,.74),(800,.735),(880,.74),(950,.72),(1050,.60)];wy=lambda y:np.interp(y,[p[0] for p in WY],[p[1] for p in WY])+np.where(np.asarray(y)>430,.020*np.sin(np.asarray(y)*.047)+.016*np.sin(np.asarray(y)*.113+1)+.012*np.sin(np.asarray(y)*.21),0)
COS=[-2.45,-1.60,-.66,.42,1.38,2.35,3.14]   # le coste, come angoli dal davanti
def angd(a,b):return np.abs((a-b+math.pi)%(2*math.pi)-math.pi)
nt,nu=230,380;T,U=np.meshgrid(np.linspace(0,1,nt+1),np.linspace(-1,1,nu+1),indexing='ij')
def forma(T,U,rilievo=None):
    w=wy(prof(T)[1]);G=np.where(U<0,-1,1)*(math.pi-np.abs(U)*(math.pi-w))   # angolo dal davanti: negativo a sinistra
    punta=sum(np.exp(-(angd(G,c)/.24)**2) for c in COS);LG=.885+.115*np.clip(punta,0,1)+.012*np.sin(G*9)      # in fondo i sepali finiscono a punta
    te=T*(1-(1-LG)*sm(.72,1,T));r,y=prof(te);co=sum(np.exp(-(angd(G,c)/.17)**2) for c in COS);va=1-np.clip(sum(np.exp(-(angd(G,c)/.46)**2) for c in COS),0,1)
    k=sm(.03,.25,T)*(1-.45*sm(.75,1,T));r=r*(1+k*(.12*co-.115*va))*(1+.012*np.sin(G*3+1)+.012*np.sin(T*11+G*2))
    if rilievo is not None:r=r+rilievo
    s=np.clip((np.abs(U)-.84)/.16,0,1);ap=sm(396,540,y);r=r+ap*(34*s**2+9*s*np.sin(T*37+np.sign(U)*2)*sm(420,600,y))
    y=y-ap*10*s**2+5*np.sin(G*4+T*6)*sm(.8,1,T)
    return np.stack([r*np.sin(G),y-560,r*np.cos(G)*.86],-1),G,te
M=rot(-9,0,0);C0=np.array([600,560,0.])
# cellette tra le nervature: un reticolo irregolare, piu' fitto verso l'orlo
SE=[];GR={}
for _ in range(9000):   # punti sparsi a distanza minima
    p=(RN.uniform(-2.3,2.3)*300,RN.uniform(.03,1.02)*LT);c=(int(p[0]//36),int(p[1]//36));R=27+8*math.sin(p[0]*.01)
    if all(math.dist(p,q)>R for a in(-1,0,1) for b in(-1,0,1) for q in GR.get((c[0]+a,c[1]+b),())):SE.append(p);GR.setdefault(c,[]).append(p)
def reticolo(S):   # Voronoi: triangolazione di Delaunay per inserimento, poi un lato per ogni coppia di triangoli vicini
    S=[tuple(p) for p in S];n=len(S);V=S+[(-9e3,-9e3),(9e3,-9e3),(0,1.6e4)]
    def cer(t):
        (a,b),(c,d),(e,f)=(V[k] for k in t);D=2*(a*(d-f)+c*(f-b)+e*(b-d));A,B,C=a*a+b*b,c*c+d*d,e*e+f*f;x=(A*(d-f)+B*(f-b)+C*(b-d))/D;y=(A*(e-c)+B*(a-e)+C*(c-a))/D;return x,y,(a-x)**2+(b-y)**2
    Tr={(n,n+1,n+2):cer((n,n+1,n+2))}
    for k in sorted(range(n),key=lambda k:S[k][1]):
        x,y=S[k];via=[t for t,(a,b,r) in Tr.items() if (a-x)**2+(b-y)**2<r];E={}
        for t in via:
            del Tr[t]
            for e in((t[0],t[1]),(t[1],t[2]),(t[2],t[0])):e=tuple(sorted(e));E[e]=E.get(e,0)+1
        for e,m in E.items():
            if m==1:t=(e[0],e[1],k);Tr[t]=cer(t)
    L={}
    for t,(x,y,_) in Tr.items():
        for e in((t[0],t[1]),(t[1],t[2]),(t[2],t[0])):L.setdefault(tuple(sorted(e)),[]).append((x,y))
    return [(e,v) for e,v in L.items() if len(v)==2 and max(e)<n]
RET=reticolo(SE);SE=np.array(SE)
def celle(T,G):
    X=np.stack([np.clip(G,-2.5,2.5)*300,T*LT],-1).reshape(-1,2).astype(np.float32);S=SE.astype(np.float32);A=np.empty(len(X));I=np.empty(len(X),int)
    for a in range(0,len(X),4000):
        d=np.sqrt(((X[a:a+4000,None]-S[None])**2).sum(-1));k=np.argpartition(d,1,axis=1)[:,:2];q=np.take_along_axis(d,k,1);A[a:a+4000]=np.abs(q[:,0]-q[:,1]);I[a:a+4000]=np.where(q[:,0]<q[:,1],k[:,0],k[:,1])
    return A.reshape(T.shape),I.reshape(T.shape)
P0,G,TE=forma(T,U);bo,ID=celle(T,G);gonf=np.clip(bo/16,0,1)**.7*4.2*sm(.03,.12,T)
P1,_,_=forma(T,U,gonf);H=Sup(P1@M.T+C0,np.stack([np.sin(G),0*G,np.cos(G)],-1)@M.T)
ug=lambda t,g:(1 if g>=0 else -1)*(math.pi-abs(g))/(math.pi-float(wy(prof(t)[1])))
def hp(t,g):return H.g(t*nt,(ug(t,g)+1)/2*nu)
def hz(t,g):return H.z(t*nt,(ug(t,g)+1)/2*nu)
def den(t,g):return abs(ug(t,g))<=1 and t<=1
# buchi: dove la carta e' caduta restano le nervature
def orlo_d(x,y):t=y/LT;g=x/300;return (abs(g)-float(wy(prof(min(1,t))[1])))*300 if prof(min(1,t))[1]>400 else 999
BU=set()
for i,(x,y) in enumerate(SE):
    e=orlo_d(x,y);t=y/LT;p=.80*math.exp(-(max(0,e)/62)**2)*float(sm(.36,.56,t))+.55*float(sm(.86,.97,t))*(RN.random()<.8)+(.80 if any(math.hypot((x-a)/k,y-b*LT)<r_ for a,b,r_,k in((312,.425,54,.85),(-250,.47,44,.6),(-300,.25,34,1.3),(-70,.29,20,1.5))) else 0)
    if RN.random()<p:BU.add(i)
ARA=('#ffb868','#d2622a','#40122e');PAG=('#f6e6bf','#b99768','#4a3040');VER=('#cfc873','#7c7434','#2c2422');INT=('#5c2836','#2a1026','#0e0714')
def guscio(davanti):
    L=[];tono=RN.normal(0,.045,len(SE));tin=RN.random(len(SE))
    Nc=(H.N[:-1,:-1]+H.N[1:,:-1]+H.N[:-1,1:]+H.N[1:,1:])/4;Nc/=np.linalg.norm(Nc,axis=2,keepdims=True)+1e-9;Zc=(H.P[:-1,:-1,2]+H.P[1:,1:,2])/2
    for i in range(nt):
        for j in range(nu):
            n=Nc[i,j];fu=n[2]>0;z=Zc[i,j]
            if davanti!=(z>-20):continue
            if davanti==0 and fu:continue
            k=int(ID[i,j])
            if k in BU:continue
            t=(i+.5)/nt;m=n if fu else -n;l=.40+.74*float(m@LU)+tono[k]
            if fu:
                e=max(0,1-orlo_d(float(G[i,j])*300,t*LT)/120)*float(sm(.3,.55,t));p=tra(VER,ARA,float(sm(.02,.19,t+.05*math.sin(G[i,j]*5))));cv=max(math.exp(-(float(angd(G[i,j],c_))/.2)**2) for c_ in COS);p=tra(p,('#ff9a52','#b23c20','#33102c'),.6*cv);p=tra(p,PAG,min(.92,max(e,float(sm(.78,1,t))*.9)*.9+.22*tin[k]))
                l+=.07*max(0,-n[0])+.03   # la carta secca lascia passare un po' di luce
            else:p=INT if z<0 else ('#e8a878','#9a4a34','#3a1426');l-=.30 if z<0 else .02
            q=[H.g(i,j),H.g(min(nt,i+1.4),j),H.g(min(nt,i+1.4),min(nu,j+1.4)),H.g(i,min(nu,j+1.4))]
            L.append((z,f'<path d="{path(q)}" fill="{tinta(p,max(0,min(1,l)))}"/>'))
    return ''.join(c for z,c in sorted(L,key=lambda a:a[0]))
def linea(Q,w,c=INK,op=1,a=.2,b=.4,lim=.13):   # disegna solo i tratti che si vedono
    o='';S=[]
    for t,g in list(Q)+[(None,None)]:
        if t is not None and den(t,g) and hz(t,g)>lim:S.append(hp(t,g))
        else:
            if len(S)>(7 if lim>.13 else 2):o+=brush(S,w,a,b,c,op)
            S=[]
    return o
def nervature():
    o='';lu=''
    for (p,q),(A,B) in RET:
        if math.dist(A,B)>70:continue
        f=lambda P:(P[1]/LT,P[0]/300);(t0,g0),(t1,g1)=f(A),f(B)
        if not(.03<t0<1 and .03<t1<1 and den(t0,g0) and den(t1,g1)) or hz(t0,g0)<.14 or hz(t1,g1)<.14:continue
        h=(p in BU)+(q in BU);m=((t0+t1)/2+RN.uniform(-.0012,.0012),(g0+g1)/2+RN.uniform(-.006,.006));X=[hp(t0,g0),hp(*m),hp(t1,g1)]
        if h==2 and RN.random()<.38:continue
        if h:o+=brush(X,8.5 if h==1 else 7.5,.01,.01,mn=1)+brush(X,4.6 if h==1 else 3.8,.01,.01,'#c99a5c' if RN.random()<.6 else '#e3c084',mn=1)
        else:
            w=RN.uniform(1.8,3.6)
            if RN.random()<.86:o+=brush(X,w,.2,.2,'#4a1a22',.8)
            if RN.random()<.4:lu+=brush([(x-2.2,y-2.4) for x,y in X],1.8,.2,.3,'#ffe2a4',.55)
    o+=lu
    # secondarie: escono dalle coste e scendono in obliquo
    CO=sorted(c if c<=math.pi else c-2*math.pi for c in COS)
    for c in CO:
        if abs(c)>2.2:continue
        for sg in(-1,1):
            al=[x for x in CO if (x-c)*sg>0];gap=min((abs(x-c) for x in al),default=.8)
            for k in range(11):
                t0=.09+k*.082+RN.uniform(-.014,.014);l=RN.uniform(.30,.54);Q=[(t0+.085*(q/8)**1.4,c+sg*gap*l*(q/8)+.018*math.sin(q+k)) for q in range(9)]
                o+=linea([(t+.002,g+.006) for t,g in Q],8,'#3a1220',.75,.05,.8)+linea(Q,5,'#e8a45c' if k<8 else '#ecc98e',.95,.05,.8)
    for c in CO:   # coste: creste di carta piegata
        if abs(c)>2.2:continue
        Q=[(t,c+.02*math.sin(t*16+c*4)) for t in np.linspace(.035,.998,70)]
        o+=linea([(t,g+.032) for t,g in Q],15,'#2c0e1c',.62,.1,.06,.3)+linea(Q,10,'#8c3a22',1,.1,.06,.3)+linea([(t,g-.011) for t,g in Q],5.5,'#ffe0a0',.95,.12,.2,.3)
    return o
I0=int(np.argmax(TE[:,0]*0+prof(TE[:,0])[1]*(np.arange(nt+1)>20)>394))
def bordo_guscio():   # il filo dell'orlo, sopra tutto
    o=''
    for sg in(0,nu):
        P=[H.g(i,sg) for i in range(I0,nt+1,3)];o+=brush(P,13,.12,.02,mn=.5)+brush([(x-1.5,y-1.5) for x,y in P],5.5,.12,.05,'#eac286',.95)
    P=[(H.g(nt,j),H.P[nt,j,2]) for j in range(0,nu+1,2)];S=[]
    for p,z in P+[((0,0),-999)]:
        if z>-40:S.append(p)
        else:
            if len(S)>3:o+=brush(S,12,.02,.02,mn=.8)+brush([(x-1,y-2) for x,y in S],5,.05,.05,'#eac286',.95)
            S=[]
    return o
def sag():   # sagoma esterna del guscio
    Q=H.P[...,:2].reshape(-1,2);c=np.array([600,520.]);an=np.arctan2(Q[:,1]-c[1],Q[:,0]-c[0]);d=np.hypot(*(Q-c).T);n=240;k=((an+math.pi)/(2*math.pi)*n).astype(int)%n;r=[d[k==i].max() for i in range(n)];return [(float(c[0]+math.cos((i+.5)/n*6.2832-math.pi)*r[i]),float(c[1]+math.sin((i+.5)/n*6.2832-math.pi)*r[i])) for i in range(n)]
SG=sag();APE=[H.g(i,0) for i in range(I0,nt+1,3)]+[H.g(i,nu) for i in range(nt,I0,-3)]
DEF=T_[T_.index("DEF='")+5:];DEF=DEF[:DEF.index("<linearGradient")]
DEF+='<filter id="cont" x="-10%" y="-10%" width="120%" height="120%"><feMorphology in="SourceAlpha" operator="dilate" radius="6"/><feGaussianBlur stdDeviation="1.6"/><feComponentTransfer result="k"><feFuncA type="linear" slope="6" intercept="-2.2"/></feComponentTransfer><feFlood flood-color="#120c14"/><feComposite in2="k" operator="in"/><feMerge><feMergeNode/><feMergeNode in="SourceGraphic"/></feMerge></filter>'
# ═══ LA FACCIA: una bacca blu-viola con la pruina, consumata dagli anni e dalle scale
PE=('#e4ee94','#8a9f3a','#232038')
VISO=[(600,372),(700,392),(772,452),(800,548),(796,636),(768,712),(738,776),(704,842),(662,898),(620,928),(584,924),(540,884),(500,828),(470,770),(440,710),(412,636),(404,552),(428,452),(502,392)];VQ=cr(VISO,True)
def pelle():
    r='';na,nr=110,22
    for i in range(na):
        for j in range(nr):
            a,b=j/nr,min(1,(j+1.35)/nr);p=lambda t,k:(602+(at(VQ,t%1)[0]-602)*k,640+(at(VQ,t%1)[1]-640)*k);t0,t1=i/na,(i+1.35)/na;c=p((i+.5)/na,(a+b)/2);x=(c[0]-602)/204;y=(c[1]-632)/286;m=math.hypot(x,y);k=min(.985,m)*.94/(m or 1);x*=k;y*=k
            l=.45+.56*(x*LU[0]+y*LU[1]+math.sqrt(max(0,1-x*x-y*y))*LU[2])-.03+random.gauss(0,.01);r+=f'<path d="{path([p(t0,a),p(t1,a),p(t1,b),p(t0,b)])}" fill="{tinta(PE,max(0,min(1,l)))}"/>'
    return r
def fili(P,N,w0,w1,l,C,sp_=9,giu=0):   # peli secchi: nascono dalla pelle lungo una linea
    Q=cr(P,False,20);s=''
    for _ in range(N):
        t=random.uniform(0,.9);k=int(t*(len(Q)-1));x,y=Q[k];e=Q[min(len(Q)-1,k+8)];d=math.hypot(e[0]-x,e[1]-y) or 1;u=((e[0]-x)/d,(e[1]-y)/d);o_=random.uniform(-sp_,sp_);L=l*random.uniform(.6,1.2);v=random.uniform(-.25,.25)+giu
        s+=brush([(x,y+o_),(x+u[0]*L*.55,y+u[1]*L*.55+o_-3+v*L*.3),(x+u[0]*L,y+u[1]*L+o_*.5+v*L)],random.uniform(w0,w1),.12,.7,random.choice(C),.96,mn=.1)
    return s
def faccia():
    LU_,OM,OS='#eef4b0','#3c2a4c','#3a1450';F=[pelle()]
    # zigomi in luce, guance scavate, orbite, tempie
    F.append(sf(478,680,46,22,'#e2ec94',.85,1)+sf(716,676,38,20,'#b4c25c',.75,1)+sf(492,786,34,66,OM,.9,1)+sf(724,782,38,78,'#2a1838',.95,1)+sf(604,892,40,20,'#c2cf6a',.8,1)+sf(596,858,74,12,OM,.75,1)+sf(596,486,120,30,'#c0cc68',.6,2))
    # la mascherina: la buccia attorno agli occhi e' annerita, sfuma nella pelle
    MA=cr([(396,566),(440,548),(500,540),(560,552),(602,568),(648,550),(706,538),(766,544),(806,556),(802,610),(780,650),(730,664),(676,658),(640,634),(618,618),(588,622),(566,644),(530,664),(474,668),(430,654),(406,618)],True)
    F.append(f'<path d="{path(MA)}" fill="#4a2464" opacity=".7" filter="url(#b3)"/><path d="{path(MA)}" fill="#371650" opacity=".93" filter="url(#b5)"/>'+sf(470,566,44,12,'#7a549a',.8,1)+sf(690,560,40,10,'#5c3a7c',.8,1)+sf(602,594,14,20,'#6d478c',.8,1)+''.join(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{r_:.1f}" fill="#3a1a50" opacity=".8"/>' for x,y,r_ in[(MA[k][0]+random.uniform(-9,9),MA[k][1]+random.uniform(-14,16),random.uniform(1.5,5)) for k in range(0,len(MA),3)]))
    for P,w in(([(418,560),(434,644),(462,730)],6),([(788,556),(776,644),(748,728)],7),([(462,790),(494,838),(532,882)],5),([(746,784),(712,842),(676,884)],6)):F.append(brush(P,w,.3,.6,'#221432',.8))
    F.append(hatch([(798,540),(796,646),(744,782),(668,900)],[(740,566),(736,668),(690,772),(630,872)],46,6,.06)+hatch([(406,560),(414,650),(466,776)],[(438,570),(450,656),(500,768)],20,4.8,-.05,lo=.3,hi=.9))
    F.append(''.join(sf(x,y,a,b,'#6a3a7c',q,3) for x,y,a,b,q in((448,480,60,34,.5),(760,470,50,40,.55),(700,470,40,20,.3),(520,884,30,30,.45),(748,700,24,50,.4))))
    # pori e macchie della buccia
    F.append(dots(470,660,46,50,20,1.6,4,'#5c3a6a',.55)+dots(590,480,120,26,22,1.6,4,'#5c3a6a',.45)+dots(690,740,46,56,18,1.6,4,INK,.45)+dots(486,690,30,20,9,1.2,2.4,'#f6fac8',.7)+dots(600,896,46,18,10,1.4,3,'#5c3a6a',.5))
    for P,w in(([(462,508),(530,490),(606,502)],7),([(618,500),(690,488),(748,506)],7),([(486,474),(556,458),(640,466)],5.5),([(580,528),(592,556),(581,582)],9),([(626,528),(616,556),(625,584)],9),([(603,518),(605,540),(602,558)],5)):F.append(brush([(x,y+5) for x,y in P],w*.8,.3,.6,LU_,.6)+brush(P,w,.35,.5))
    # occhi gialli che guardano di lato
    p1=('#2c1040','#5a3a74');p2=('#220a34','#452a5e')
    F.append(occhio(504,612,62,50,8,23,'#fff07a','#e0a01c',(24,7),-1,1.05,1,p1)+occhio(702,606,60,46,-9,23,'#fff07a','#e0a01c',(20,8),1,1.05,2,p2))
    for P,w in(([(444,656),(496,680),(556,662)],8),([(456,676),(502,700),(548,684)],6),([(654,652),(706,672),(758,646)],8),([(664,672),(708,692),(748,670)],6),([(470,700),(506,716),(536,706)],4.5)):F.append(brush([(x-1,y+6) for x,y in P],w*.7,.4,.5,'#a88cc0',.65)+brush(P,w,.35,.45))
    F.append(sf(502,694,38,8,'#dbe68c',.7,0)+sf(706,686,34,8,'#a9b85a',.6,0))
    # naso stretto e lungo, rotto da una porta e guarito storto
    F.append(sf(592,626,9,34,LU_,.95,1)+sf(602,690,10,38,LU_,.95,1)+sf(638,676,17,66,'#2a1838',.95,1)+sf(612,738,22,18,'#c4a45c',.95,1)+sf(605,730,9,7,'#fbffe0',.95,0)+sf(612,784,40,9,OM,.85,1)
     +hatch([(628,584),(646,640),(652,706)],[(612,594),(626,646),(630,706)],15,5.2,.05)+brush([(574,592),(574,630),(586,660),(582,700),(572,728),(572,748),(588,756)],9,.5,.2)+brush([(586,756),(602,770),(618,776),(636,768),(646,754)],9,.2,.2)+brush([(646,756),(658,752),(662,732),(652,708),(648,680)],10,.2,.7)+shape([(584,752),(596,742),(608,754),(598,763)],INK)+shape([(626,755),(640,744),(650,750),(640,763)],INK)
     +brush([(592,646),(610,656),(630,648)],8,.4,.4)+brush([(594,657),(611,667),(626,660)],3.6,.35,.4,LU_,.85)+brush([(594,634),(610,641),(626,632)],4.5,.4,.5)+brush([(578,604),(592,610),(608,603)],5,.4,.5))
    # pieghe: piu' profonda dove tira il ghigno
    for P,w in(([(562,754),(520,780),(492,828),(498,868)],13),([(664,748),(706,762),(738,794),(740,828)],14),([(440,712),(470,742),(486,786),(480,818)],10),([(770,704),(752,732),(744,762),(752,792)],11),([(500,880),(520,900),(548,908)],6)):F.append(brush([(x-6,y-2) for x,y in P],w*.7,.4,.6,'#dbe68c',.6)+brush(P,w,.4,.5))
    # ── bocca: buio, gengiva, dente che ne esce, poi il labbro di sopra che lo copre
    F.append(sf(600,846,70,9,OM,.6,1)+shape([(508,838),(560,828),(620,820),(676,808),(724,790),(698,822),(636,844),(566,850)],'#0f0410')+shape([(616,822),(652,812),(700,800),(706,808),(694,818),(660,826),(630,832)],'#8a3440')+sf(664,816,24,5,'#d0707a',.8,0))
    F.append(shape([(520,846),(566,850),(632,844),(696,820),(712,812),(690,844),(640,864),(576,866)],'#76803c')+sf(590,858,40,5,'#c8d27e',.85,0)+brush([(520,846),(566,850),(632,843),(700,816)],5,.3,.3)+hatch([(530,850),(616,850),(700,820)],[(552,862),(622,860),(688,838)],15,3,.03,lo=.4,hi=.9))
    D=[(640,812),(662,806),(682,802),(687,826),(685,852),(680,874),(673,889),(668,880),(661,892),(652,876),(645,846)];Q=cr(D,True)
    F.append(f'<path d="{path([(x+9,y+8) for x,y in Q[len(Q)//5:]])}" fill="#1c0512" opacity=".75" filter="url(#b5)"/>'+f'<path d="{path(Q)}" fill="{INK}" stroke="{INK}" stroke-width="11" stroke-linejoin="round"/>'+clip(Q,f'<path d="{path(Q)}" fill="#dcc68e"/>'+sf(654,850,8,36,'#fffbe6',.95,0)+sf(682,856,8,36,'#7a5538',.9,0)+brush([(668,820),(664,842),(670,862),(667,884)],3,.3,.3,'#5a3a2a',.9)+brush([(650,868),(659,874),(662,886)],2.6,.3,.3,'#8a6a4a',.9)+hatch([(684,816),(681,880)],[(673,820),(671,876)],9,2.4,0,c='#5a3a2a')+sf(662,816,28,11,'#4a1a1c',.95,0)))
    LS=[(494,840),(540,822),(584,810),(612,812),(640,802),(684,792),(738,776),(704,802),(684,811),(662,817),(640,822),(600,830),(550,838)]
    F.append(f'<path d="{path([(x+3,y+7) for x,y in cr(LS,True)])}" fill="#12040c" opacity=".6" filter="url(#b5)"/>'+shape(LS,'#4c5530')+sf(572,820,26,4,'#94a352',.9,0)+sf(662,802,20,4,'#6a7640',.85,0)+hatch([(520,834),(610,822),(712,792)],[(546,824),(610,812),(694,788)],15,3,.03,lo=.4,hi=.9)+brush([(488,842),(540,838),(606,829),(662,817),(704,801),(744,772)],9,.25,.25)+brush([(744,772),(756,758),(756,742)],9,.2,.6)+brush([(488,842),(478,846),(474,858)],8,.2,.6)+brush([(548,874),(590,884),(636,882)],7,.4,.4))
    # sopracciglia e barba: fibra secca, la stessa del guscio
    FB=('#3a1c26','#7a4c30','#c09a62','#f2dcae')
    F.append(brush([(424,556),(474,542),(534,550),(592,580)],20,.3,.3,'#1e0a30',.8)+brush([(782,520),(734,512),(676,534),(620,574)],20,.3,.3,'#190828',.85))
    for N,a,b,C in((60,7,11,FB[:2]),(60,5,8,FB[1:3]),(38,3,5,FB[2:])):F.append(fili([(424,550),(474,537),(534,546),(596,578)],N,a,b,46,C,8)+fili([(784,512),(734,505),(676,528),(616,570)],int(N*.9),a,b,42,C,7,.1))
    for _ in range(150):
        u=random.uniform(-1,1);v=random.random();x=606+u*108*(1-v*.5);y=862+v*62-u*u*34
        if 520<x<706 and y<884-(x-600)*.1:continue
        F.append(brush([(x,y),(x+u*5+random.uniform(-3,3),y+random.uniform(8,20))],random.uniform(2.6,5),.05,.9,random.choice(FB+(INK,)),.95,mn=.2))
    for _ in range(90):
        sg=random.choice((-1,1));x=606+sg*random.uniform(66,128);y=random.uniform(776,872);F.append(brush([(x,y),(x-sg*3,y+random.uniform(7,13))],random.uniform(2,3.6),.1,.8,random.choice(('#2a1838','#3c2a4c','#c09a62')),.7,mn=.2))
    return f'<path d="{path(VQ)}" fill="{INK}" stroke="{INK}" stroke-width="20" stroke-linejoin="round"/>'+clip(VQ,''.join(F))
def testa():
    TF='translate(602 640) scale(1.1 1.07) translate(-602 -640)'
    om=f'<clipPath id="vv"><path d="{path(VQ)}" transform="{TF}"/></clipPath><g clip-path="url(#vv)"><path d="M-200 -200H1400V1400H-200Z{path([(x+14,y+30) for x,y in APE])}" fill="#14041a" fill-rule="evenodd" opacity=".8" filter="url(#b1)"/></g>'
    return '<g filter="url(#cont)">'+guscio(0)+'</g>'+f'<g transform="{TF}">{faccia()}</g>'+om+'<g filter="url(#cont)">'+guscio(1)+nervature()+bordo_guscio()+'</g>'

# ═══ IL BUSTO ═══ cappotto di lana blu notte, maglia a righe, colletto alzato
LA=('#7f93b4','#33405e','#120d22')
SPA=[(430,900),(330,922),(220,956),(122,1004),(54,1084),(18,1200),(0,1320),(0,1420),(1200,1420),(1200,1320),(1184,1190),(1142,1078),(1064,1006),(964,958),(862,922),(770,900)];SQ=cr(SPA,True)
def lana(Q,n,sc=0,seme=3):   # trama: puntini e fili obliqui, piu' chiari in luce
    r=random.Random(seme);xs=[p[0] for p in Q];ys=[p[1] for p in Q];q=dentro(Q);o='';x0,x1,y0,y1=max(-10,min(xs)),min(1210,max(xs)),min(ys),min(1210,max(ys))
    for _ in range(int(n*2.6)):
        x,y=r.uniform(x0,x1),r.uniform(y0,y1)
        if not q(x,y):continue
        l=r.uniform(3,7);k=x/1200+sc;c=r.choice(('#8fa3c4','#5d7296','#a98a5c') if r.random()>k*.8 else ('#0f0b1c','#1a1a34','#4d5f84'));o+=f'<path d="M{x:.0f} {y:.0f}l{l*.7:.0f} {l*.6:.0f}" stroke="{c}" stroke-width="{r.uniform(1.1,2):.1f}" opacity="{r.uniform(.25,.6):.2f}" stroke-linecap="round"/>'
    return o
def pieghe(L,ch,cs,cl):
    c=''
    for P,w,g in L:c+='<g filter="url(#b4)">'+brush([(x+4,y+w*.8) for x,y in P],w*1.05,.5,.7,cs,.8)+brush(P,w*.75,.5,.8,ch,.85 if g else .5)+'</g>'+('<g filter="url(#b5)">'+brush([(x,y-w*.1) for x,y in P[:3]],w*.24,.5,.9,cl,.6)+'</g>' if g else '')
    return c
def cappotto():
    c=f'<path d="{path(SQ)}" fill="{LA[1]}"/>'+sf(150,1050,130,60,'#5a6d92',.9,2)+sf(1010,1010,120,40,'#4a5b80',.9,2)+sf(1120,1160,110,110,'#17132c',.95,2)+sf(760,1140,70,120,'#17132c',.9,2)+sf(420,1130,90,110,'#1c1836',.8,2)
    c+=pieghe([([(90,1110),(170,1060),(280,1030),(360,1030)],34,1),([(1130,1110),(1070,1060),(980,1040)],26,1),([(1170,1220),(1110,1150),(1060,1130)],34,0),([(790,1010),(840,990),(930,985)],24,1)],'#6d82a8','#120d22','#b4c4de')
    c+=lana(SQ,1500)+hatch([(1180,1190),(1136,1090),(1040,1010),(900,945)],[(1140,1230),(1096,1130),(1006,1056),(884,980)],24,4.6,.05,lo=.2,hi=.9)+hatch([(60,1100),(130,1020),(250,962)],[(90,1130),(160,1060),(270,1000)],14,4.6,.05,lo=.2,hi=.8)
    # cucitura della spalla
    for P in([(880,930),(960,985),(1010,1060)],):c+=brush(P,8,.2,.3)+brush([(x+5,y+4) for x,y in P],3,.2,.3,'#8fa3c4',.6)
    return f'<path d="{path(SQ)}" fill="{INK}" stroke="{INK}" stroke-width="22" stroke-linejoin="round"/>'+clip(SQ,c)+brush([(1072,1018),(1130,1068),(1168,1130),(1186,1196)],7,.4,.3,'#b6f04a',.8)
# maglia: righe che girano sul petto, punti veri
def maglia():
    Q=cr([(470,800),(452,900),(480,1000),(540,1130),(560,1260),(660,1260),(680,1130),(730,1000),(752,900),(736,800)],True);c=f'<path d="{path(Q)}" fill="#cdb98c"/>'
    ar=lambda y,x:y+34*(1-((x-602)/160)**2)
    for k in range(9):
        y=800+k*52;P=[(x,ar(y,x)) for x in range(430,780,20)];c+=shape(P+[(x,yy+27) for x,yy in P[::-1]],'#46284e')
    for r in range(40):   # punti a V
        y=790+r*11.5
        for q in range(30):
            x=436+q*11.6;yy=ar(y,x);sc=int((y-800)//26)%2==0 and y>=800;l=.62-(x-602)/420+random.uniform(-.14,.14);cc=tinta(('#7d5488','#46284e','#180c20') if sc else ('#f2e4bc','#bba272','#4a3448'),max(0,min(1,l)))
            c+=f'<path d="M{x:.1f} {yy:.1f}l5 6.5l5 -6.5" fill="none" stroke="{cc}" stroke-width="3.6" stroke-linejoin="round" stroke-linecap="round"/>'
    c+=sf(600,846,150,66,'#140820',.95,2)+sf(720,980,46,170,'#140820',.85,2)+sf(482,980,30,120,'#140820',.7,2)
    return f'<path d="{path(Q)}" fill="{INK}" stroke="{INK}" stroke-width="14"/>'+clip(Q,c)
def bavero(P,chiaro,L):
    Q=cr(P,True,6);xs=[p[0] for p in Q];ys=[p[1] for p in Q];mx=(min(xs)+max(xs))/2;c=f'<path d="{path(Q)}" fill="{"#465678" if chiaro else "#2a3350"}"/>'+(sf(min(xs)+60,min(ys)+90,60,110,'#7f93b4',.85,2)+sf(max(xs)-30,max(ys)-120,40,120,'#1a1632',.8,2) if chiaro else sf(max(xs)-50,min(ys)+80,50,80,'#51648a',.8,2)+sf(min(xs)+40,max(ys)-120,60,130,'#130e24',.9,2))+lana(Q,420,-.2 if chiaro else .25,9)
    return f'<path d="{path([(x+(10 if chiaro else -2),y+18) for x,y in Q])}" fill="#0a0614" opacity=".65" filter="url(#b0)"/><path d="{path(Q)}" fill="{INK}" stroke="{INK}" stroke-width="17" stroke-linejoin="round"/>'+clip(Q,c+''.join(L))
cuci=lambda P,c='#a9bbd8':''.join(brush([p,((p[0]+q[0])/2,(p[1]+q[1])/2+1),q],3.6,.1,.2,c,.75) for p,q in zip(P[::2],P[1::2]))
BS=[(476,836),(432,806),(380,820),(352,880),(338,960),(352,1010),(330,1064),(404,1122),(486,1196),(556,1290),(566,1190),(536,1080),(494,970)];BD=[(728,836),(770,804),(826,818),(856,880),(872,952),(856,1006),(880,1056),(806,1116),(728,1192),(652,1290),(640,1190),(668,1080),(710,970)]
def baveri():
    return bavero(BD,0,[brush([(858,1008),(800,1000),(738,968)],8,.2,.5),hatch([(730,850),(712,970),(676,1080),(648,1200)],[(780,860),(766,980),(736,1080),(700,1190)],32,5,.05),cuci(cr([(842,892),(854,950),(840,1006),(858,1050),(792,1102),(716,1176)],False,10))])+bavero(BS,1,[brush([(352,1010),(410,1002),(470,972)],8,.2,.5),hatch([(478,850),(496,970),(536,1080),(562,1200)],[(446,860),(460,970),(494,1070),(526,1160)],22,5,.05),cuci(cr([(366,890),(354,960),(370,1010),(350,1058),(418,1108),(498,1180)],False,10))])
# ═══ LO ZERBINO: cocco vero, setole una per una; la scritta e' nel colore delle setole
CC=('#e9bf7c','#a06c36','#3a1c22');CV=('#3f8276','#2a5c57','#1d3a40')
RZ,LZ=132,420;MZ=rot(-36,0,7);CZ=(268,912)
def cil(r,h,a):p=MZ@np.array([r*math.cos(a),h,r*math.sin(a)]);return (CZ[0]+float(p[0]),CZ[1]+float(p[1])),float(p[2])   # h scende dalla cima
LET={'S':[[(1.1,.10),(.6,-.02),(.0,.10),(.05,.36),(.55,.50),(1.05,.66),(1.05,.92),(.5,1.02),(-.1,.92)]],'A':[[(0,1),(.5,0),(1,1)],[(.2,.64),(.8,.64)]],'L':[[(.1,0),(.1,1),(.9,1)]],'V':[[(0,0),(.5,1),(1,0)]],'E':[[(.9,0),(.1,0),(.1,1),(.9,1)],[(.1,.48),(.75,.48)]]}
SEG=[]
for k,ch in enumerate('SALVE'):   # u = lunghezza d'arco dal davanti, verso destra
    for P in LET[ch]:
        W_,G_=46,17;x0=(k-2)*(W_+G_)-W_/2-2-(10 if ch=='S' else 0)
        for p,q in zip(P,P[1:]):SEG.append((x0+p[0]*W_,38+p[1]*78,x0+q[0]*W_,38+q[1]*78))
def ds(x,y,s_):a,b,c,d=s_;vx,vy=c-a,d-b;t=max(0,min(1,((x-a)*vx+(y-b)*vy)/(vx*vx+vy*vy)));return math.hypot(x-a-t*vx,y-b-t*vy)
def zerbino():
    r=random.Random(8);SG_=[cil(RZ,0,math.pi+q/24*math.pi)[0] for q in range(25)]+[cil(RZ,LZ*q/8,0)[0] for q in range(9)]+[cil(RZ,LZ,q/12*math.pi)[0] for q in range(13)]+[cil(RZ,LZ*(8-q)/8,math.pi)[0] for q in range(9)]
    o=f'<path d="{path([(x+22,y+20) for x,y in SG_])}" fill="#0a0614" opacity=".7" filter="url(#b1)"/><path d="{path(SG_)}" fill="{INK}" stroke="{INK}" stroke-width="20" stroke-linejoin="round"/><path d="{path(SG_)}" fill="#6a4226"/>'
    # la lingua: dentro gomma a coste, fuori setole
    gir=3.1;A0=.30;fl=lambda a:RZ-.83*(RZ-12)/gir+88*(max(0,A0-a)/.95)**1.3;AA=[A0-.95*q/12 for q in range(13)];e0=[cil(fl(a),0,a)[0] for a in AA];e1=[cil(fl(a),LZ,a)[0] for a in AA];FQ=e0+e1[::-1];fu=[cil(fl(a)+24*min(1,(A0-a)/.25),0,a)[0] for a in AA];fd=[cil(fl(a)+24*min(1,(A0-a)/.25),LZ,a)[0] for a in AA]
    o+=f'<path d="{path([(x+14,y+14) for x,y in fu+fd[::-1]])}" fill="#0a0614" opacity=".7" filter="url(#b0)"/>'+''.join(f'<path d="{path(P)}" fill="{c}" stroke="{INK}" stroke-width="16" stroke-linejoin="round"/>' for P,c in((fu+fd[::-1],'#5a3524'),))+f'<path d="{path(FQ)}" fill="#3a3242"/>'
    for h in range(14,LZ,15):P=[cil(fl(a),h,a)[0] for a in AA];o+=brush(P,4,.1,.1,INK,.8)+brush([(x,y-4) for x,y in P],2.4,.1,.1,'#75697f',.7)
    for _ in range(420):a=r.choice(AA[3:])-r.uniform(0,.07);f=r.random();(x,y),_z=cil(fl(a)+24*f,0,a);(x2,y2),_z=cil(fl(a)+26*f+r.uniform(-2,5),-r.uniform(5,12),a);o+=f'<path d="M{x:.1f} {y:.1f}L{x2:.1f} {y2:.1f}" stroke="{tinta(CC,max(0,min(1,.35+.4*f+r.gauss(0,.12))))}" stroke-width="{r.uniform(2.2,4):.1f}" stroke-linecap="round"/>'
    for _ in range(700):a=AA[-1];h=LZ*r.random();(x,y),_z=cil(fl(a)+r.uniform(0,24),h,a);o+=f'<path d="M{x:.1f} {y:.1f}l{r.uniform(3,10):.1f} {r.uniform(5,12):.1f}" stroke="{tinta(CC,max(0,min(1,r.gauss(.3,.14))))}" stroke-width="{r.uniform(2.2,4):.1f}" stroke-linecap="round"/>'
    L=[]
    for _ in range(11000):   # fianco
        a=r.uniform(-.06,math.pi+.06);h=LZ*r.random();u=(math.pi/2-a)*RZ;n=MZ@np.array([math.cos(a),0,math.sin(a)]);l=.40+.58*float(n@LU)+r.gauss(0,.11);dl=r.uniform(8,14);d=min(ds(u,h+dl*.5,s_) for s_ in SEG);w=d<(6 if u<-88 else 7.4)+r.uniform(-.7,.7);b=138<h+dl*.5<149
        (x,y),z=cil(RZ,h,a);(x2,y2),_z=cil(RZ+r.uniform(3,9),h+dl,a+r.uniform(-.05,.05));c=tinta(CV if w or b else CC,max(0,min(1,l)));L.append((h,f'<path d="M{x:.1f} {y:.1f}L{x2:.1f} {y2:.1f}" stroke="{c}" stroke-width="{r.uniform(2.4,4.4):.1f}" stroke-linecap="round"/>'+(f'<path d="M{x+2:.1f} {y+2:.1f}L{x2+2:.1f} {y2+2:.1f}" stroke="{INK}" stroke-width="1.6" stroke-linecap="round" opacity=".6"/>' if r.random()<.22 and not(w or b) else '')))
    o+=''.join(q for h,q in sorted(L,key=lambda k:-k[0]))
    # cima: spirale di gomma scura e cocco; il giro esterno finisce in una lingua che si scosta
    T0=[cil(RZ+2,-2,q/40*2*math.pi)[0] for q in range(40)];o+=f'<path d="{path(T0)}" fill="#2a1a22"/>'
    pa=(RZ-12)/gir;rr=lambda q:RZ-pa*max(0,q-3.6)/2.68 if q<6.28 else RZ-pa*q/(2*math.pi)
    L=[]
    for _ in range(7000):
        q=(1-r.random()**.5)*gir*2*math.pi;rad=rr(q)-r.random()*pa*.66
        if rad<5 or rad>RZ:continue
        a=A0+q;(x,y),z=cil(rad,0,a);dr=r.uniform(-2,6);(x2,y2),_=cil(rad+dr,-r.uniform(5,13),a+r.uniform(-.05,.05));f=(rr(q)-rad)/(pa*.66);l=.74-.5*f+r.gauss(0,.14)-.10*(1-rad/RZ);L.append((y,f'<path d="M{x:.1f} {y:.1f}L{x2:.1f} {y2:.1f}" stroke="{tinta(CC,max(0,min(1,l)))}" stroke-width="{r.uniform(2.2,4):.1f}" stroke-linecap="round"/>'+(f'<path d="M{x+2:.1f} {y+1:.1f}L{x2+2:.1f} {y2+1:.1f}" stroke="{INK}" stroke-width="1.8" stroke-linecap="round" opacity=".75"/>' if r.random()<.1 else '')))
    o+=''.join(q for y,q in sorted(L,key=lambda k:k[0]))
    G=[cil(fl(A0+q) if q<0 else rr(q)-pa*.83,-3,A0+q)[0] for q in[k*.09-.9 for k in range(int((gir*2*math.pi+.9)/.09)-11)]]
    for w,c,dx in((16,INK,0),(8.5,'#4a4054',0),(2.4,'#85788f',-2)):o+=''.join(brush([(x+dx,y+dx) for x,y in G[k:k+9]],w,.02,.02,c,mn=.9) for k in range(0,len(G)-8,7))
    return o
# ═══ LA MANO: dita lunghe che stringono lo zerbino
def dito(h,a0,a1,w,seme,sale=0,da=None):
    random.seed(seme);P=[cil(RZ+w*.42,h-sale*(q/9)+6*math.sin(q/9*3.1),a0+(a1-a0)*q/9)[0] for q in range(10)];return ditoP(da+P,w)
def ditoP(P,w):
    W=lambda t:w*(1+.20*math.exp(-((t-.27)/.08)**2)+.11*math.exp(-((t-.58)/.05)**2)+.08*math.exp(-((t-.79)/.04)**2)-.10*math.exp(-((t-.06)/.1)**2))*(1-.16*t)*(1 if t<.93 else math.sqrt(max(.02,1-((t-.93)/.07)**2)))
    s,q,N=tubo(P,W,lambda t:tra(PE,('#d4a0d0','#6e4080','#22102e'),.55*float(sm(.72,1,t))),lambda t:.09*math.exp(-((t-.26)/.06)**2)-.07*max(0,1-t/.2),13,1,9,18)
    k=lambda t,m:q(max(0,min(N-1,int(t*(N-1)))),m)
    for t0 in(.56,.58,.60,.775,.79,.805):m0=random.uniform(.5,.8);s+=brush([k(t0,-m0),k(t0+.012,0),k(t0,m0*.8)],4.6,.4,.5,INK,.85)+brush([k(t0+.014,-m0*.8),k(t0+.026,-.1),k(t0+.014,m0*.4)],2.6,.4,.5,'#f0f6b8',.6)
    # unghia: nasce sotto la pelle, orlo scuro in fondo
    U_=[k(.89,-.6),k(.88,-.1),k(.89,.42),k(.95,.5),k(.988,.1),k(.988,-.3),k(.95,-.64)];s+=shape([(x+1,y+2) for x,y in U_],INK,f'stroke="{INK}" stroke-width="6" stroke-linejoin="round"')+shape(U_,'#c9b27a')+brush([k(.90,-.4),k(.92,-.42),k(.95,-.44)],5,.3,.4,'#f8efc4',.95)+brush([k(.97,-.42),k(.98,-.1),k(.97,.34)],4.5,.2,.2,'#33203a',.9)
    s+=hatch([k(t,.92) for t in(.3,.42,.55,.7)],[k(t,.35) for t in(.3,.42,.55,.7)],13,3.4,.03,lo=.3,hi=.9)+dots(*k(.5,-.2),20,8,5,1.2,2.4,'#5c3a6a',.5)
    return s
def mano():
    s=''
    # dal polso alle nocche alle punte: quattro dita lunghe, dal mignolo in su
    for f in((330,2.90,1.40,46,4,-4,[(60,1236),(88,1238)]),(284,2.93,1.16,50,3,0,[(58,1202),(84,1196)]),(237,2.93,1.12,51,2,4,[(56,1166),(80,1152)]),(190,2.90,1.28,48,1,10,[(54,1134),(72,1110)])):s+=dito(*f)
    # polsino e manica
    M_=cr([(14,1300),(13,1210),(15,1140),(26,1084),(50,1062),(76,1078),(95,1128),(104,1190),(102,1300)],True);s+=f'<path d="{path([(x+16,y+4) for x,y in M_])}" fill="#0a0614" opacity=".7" filter="url(#b0)"/><path d="{path(M_)}" fill="{INK}" stroke="{INK}" stroke-width="17"/>'+clip(M_,f'<path d="{path(M_)}" fill="{LA[1]}"/>'+sf(46,1108,24,34,'#8fa3c4',.9,1)+sf(22,1190,9,80,'#1c1836',.8,1)+sf(86,1200,22,70,'#120d22',.9,1)+lana(M_,220,-.2,5)+cuci(cr([(58,1078),(78,1130),(86,1200)],False,8))+brush([(24,1140),(40,1160),(48,1192)],5,.3,.5)+brush([(20,1178),(32,1190),(38,1208)],4,.3,.5))
    return s
# ═══ LA TASCA: quello che ha "spostato"
def tasca():
    s=''
    # cucchiaino
    s+=brush([(1030,1110),(1022,1060),(1023,1010)],27,.02,.1,mn=.9)+brush([(1030,1110),(1022,1060),(1023,1010)],14,.02,.1,'#8f97ae',mn=.9)+brush([(1026,1100),(1018,1060),(1019,1016)],4,.1,.3,'#f0f4ff',.95)
    C=cr([(1022,1018),(998,996),(988,960),(994,926),(1018,906),(1044,920),(1054,954),(1048,992)],True);s+=f'<path d="{path(C)}" fill="{INK}" stroke="{INK}" stroke-width="13"/>'+clip(C,f'<path d="{path(C)}" fill="#8f97ae"/>'+sf(1008,944,11,26,'#f6f8ff',.95,1)+sf(1040,966,14,36,'#2a2844',.9,1)+sf(1022,1000,16,8,'#e08a4a',.7,1))+brush([(1004,978),(1014,996),(1030,998)],3.4,.3,.4,'#f6f8ff',.8)
    # foglia
    f=Foglia([(878,1150),(868,1060),(846,986),(806,926)],78,larga=.45,base=.25,punta=.20,cresp=11,pieghe=6,cima=4,coppa=.3,seme=6,nu=46,nv=22,bolle=5,piega=.3,pal=(('#cfe58a','#5f8a3c','#182c30'),('#eef4c0','#a4b868','#3c4a3c'),('#a8cc6a','#3f7440','#16282e'),('#9cb87a','#56704a','#22303a')));s+=f.disegna(linea=9,brina=0,tr=.9)
    # campanello strappato dal muro, coi fili ancora attaccati
    for P,c in(([(952,948),(944,912),(968,884),(956,854)],'#b8402e'),([(970,946),(978,904),(1002,886),(1008,860)],'#4a7a9a')):s+=brush(P,13,.05,.1,mn=.8)+brush([(x-1,y-1) for x,y in P],7,.05,.1,c,mn=.8)+brush([P[-1],(P[-1][0]+(P[-1][0]-P[-2][0])*.4,P[-1][1]-13)],6,.1,.5,'#e8a45c')
    g='<g transform="translate(951 1036) rotate(-8)">';B=[(-50,-88),(0,-93),(50,-88),(56,-40),(56,60),(50,110),(-50,110),(-56,60),(-56,-40)];Q=cr(B,True)
    g+=f'<path d="{path([(x+10,y+12) for x,y in Q])}" fill="#0a0614" opacity=".7" filter="url(#b0)"/><path d="{path(Q)}" fill="{INK}" stroke="{INK}" stroke-width="15"/>'+clip(Q,f'<path d="{path(Q)}" fill="#a8762e"/>'+sf(-34,-50,18,50,'#ffe6a0',.9,1)+sf(44,0,18,90,'#43241a',.9,1)+sf(10,-84,40,8,'#f0c870',.8,0)+dots(0,20,46,70,18,1.4,3.4,'#4a2a18',.6)+dots(-20,10,30,60,10,2,5,'#5f8a72',.55))
    for x,y in((-38,-72),(38,-72)):g+=f'<circle cx="{x}" cy="{y}" r="8" fill="{INK}"/><circle cx="{x-1}" cy="{y-1}" r="5.4" fill="#d9b45a"/>'+brush([(x-4,y+2),(x+3,y-4)],2.4,.1,.1)
    for r_,c in((36,INK),(29,'#7a4e20'),(23,INK),(19,'#efe2c4')):g+=f'<circle cx="0" cy="-34" r="{r_}" fill="{c}"/>'
    g+=sf(-6,-41,7,6,'#ffffff',.95,0)+sf(8,-25,10,8,'#8a6a5a',.7,0)+brush([(-24,-48),(-14,-58),(4,-60)],4,.3,.4,'#ffe6a0',.9)
    g+=shape([(-36,14),(36,12),(38,34),(-36,36)],INK,f'stroke="{INK}" stroke-width="6"')+shape([(-34,16),(34,14),(35,32),(-34,34)],'#e9dcb8')+brush([(-26,26),(-14,20),(-4,29),(8,21),(20,27),(28,22)],3.6,.2,.3,'#3a2440')+'</g>';s+=g
    # la tasca davanti, gonfia
    T1=cr([(806,1092),(870,1078),(950,1066),(1044,1050),(1056,1068),(1070,1160),(1076,1280),(800,1290),(798,1190),(796,1110)],True)
    s+=f'<path d="{path([(x+2,y-9) for x,y in T1])}" fill="#0a0614" opacity=".75" filter="url(#b0)"/><path d="{path(T1)}" fill="{INK}" stroke="{INK}" stroke-width="15" stroke-linejoin="round"/>'+clip(T1,f'<path d="{path(T1)}" fill="#33405e"/>'+sf(890,1140,70,40,'#6d82a8',.85,2)+sf(1050,1180,36,110,'#120d22',.95,2)+sf(830,1200,30,80,'#1c1836',.7,2)+pieghe([([(830,1190),(900,1170),(960,1176)],20,1),([(940,1130),(990,1120),(1030,1130)],14,1)],'#6d82a8','#120d22','#b4c4de')+lana(T1,460,.05,4)+hatch([(1064,1080),(1074,1210)],[(1010,1090),(1020,1210)],17,4.6,.05)+brush([(800,1122),(870,1106),(960,1092),(1056,1078)],7,.1,.1)+brush([(808,1100),(880,1086),(960,1073),(1036,1060)],5,.2,.3,'#b4c4de',.7)+cuci(cr([(806,1132),(880,1115),(970,1101),(1056,1088)],False,10)))
    return s
def picciolo():
    P=[(601,104),(600,62),(590,20),(604,-26),(648,-44),(684,-26)];W=lambda t:46*(1-.52*min(1,t*1.5))*(1+.05*math.sin(t*30))+(9*(t>.86));s,q,N=tubo(P,W,lambda t:tra(('#d2d878','#6f8038','#1e2430'),('#e0c080','#8a6236','#321c26'),float(sm(.6,1,t))),lambda t:.05*math.sin(t*26),13,0,9,14)
    for m in(-.5,-.1,.35):s+=brush([q(int(k*(N-1)/8),m+.1*math.sin(k)) for k in range(1,8)],3.6,.3,.4,INK,.75)
    e=q(N-1,0);return s+f'<ellipse cx="{e[0]:.0f}" cy="{e[1]:.0f}" rx="9" ry="15" transform="rotate(26 {e[0]:.0f} {e[1]:.0f})" fill="#e9cf9a" stroke="{INK}" stroke-width="7"/>'
if __name__=='__main__':
    TT='<g transform="translate(120 70) scale(.8) rotate(-3 600 900)">'
    collo=cr([(520,760),(516,850),(500,920),(600,960),(704,920),(688,850),(684,760)],True)
    gola=f'<path d="{path(collo)}" fill="{INK}" stroke="{INK}" stroke-width="12"/>'+clip(collo,f'<path d="{path(collo)}" fill="#5d6a34"/>'+sf(560,880,26,40,'#a9b85a',.8,1)+sf(610,800,110,56,'#1c1030',.95,2)+sf(680,880,34,70,'#1c1030',.9,1)+''.join(brush(P,w,.3,.6) for P,w in(([(556,830),(566,880),(590,926)],9),([(650,830),(640,880),(616,926)],11))))
    lm=[p for p in SG if p[0]>870 and 300<p[1]<700];lm=sorted(lm,key=lambda p:p[1]);lum_=brush([(x-9,y) for x,y in lm[::4]],8,.4,.3,'#b6f04a',.8)
    s=cappotto()+maglia()+gola+f'<g filter="url(#b1)" opacity=".7"><ellipse cx="600" cy="880" rx="250" ry="60" fill="#0a0614"/></g>'+baveri()+tasca()+f'<g clip-path="url(#bu)"><g filter="url(#b1)" opacity=".7"><ellipse cx="420" cy="905" rx="110" ry="40" fill="#0a0614"/><ellipse cx="800" cy="905" rx="110" ry="40" fill="#0a0614"/></g></g>'+TT+picciolo()+testa()+lum_+'</g>'+zerbino()+mano()
    DEF+=f'<clipPath id="bu"><path d="{path(SQ)}"/><path d="{path(cr(BS,True))}"/><path d="{path(cr(BD,True))}"/></clipPath>'
    open('strati/sgrinfio.svg','w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 1200" width="1200" height="1200"><defs>{DEF}</defs>{s}</svg>');print(len(s)//1000,'KB')
