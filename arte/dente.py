# Dente di Leone, pianta della Tana. Tema: nomi veri di piante presi alla lettera. Un soffione vero, solo che al posto dei semi ci sono i denti: molari, incisivi e zanne,
# ognuno scolpito in tre dimensioni e piantato in una palla di gengiva; la gengiva scende e diventa gambo, tutta una pelle. L'ultimo a spuntare e' d'oro
import sys,multiprocessing as mp
from resina import *
from resina import _n
from valvola import pezzo,liscio,contorno_k
AV=('#fffaea','#dccda4','#5a4152');GIA=('#f0cf8c','#b07c42','#3c1d26');RAD=('#e6c79a','#96683e','#2e1620');OROP=('#fff3a4','#e0a024','#5c2a0c');GEN=('#f7b0a6','#bf5262','#3e1030');VERDE=('#c4d468','#66802c','#17240f')
CX,CY,RG=560,322,168
nor=lambda v:np.array(v,float)/np.linalg.norm(v)
smin=lambda a,b,k:(lambda h:b*(1-h)+a*h-k*h*(1-h))(np.clip(.5+.5*(b-a)/k,0,1))
smax=lambda a,b,k:-smin(-a,-b,k)
G2=lambda x,y,r:np.exp(-(x*x+y*y)/r**2)
# ═══ FORME: u = largo, v = spesso, w = verso la punta (0 = colletto). Tornano quanto manca alla superficie
def molare(u,v,w):
    a=.405+.105*np.sin(np.pi*np.clip(w*.86+.10,0,1));b=a*.94;k=((np.abs(u/a))**3.4+(np.abs(v/b))**3.4+1e-9)**(1/3.4)
    t=.80+.20*(G2(u-.23,v-.21,.17)+G2(u+.23,v-.20,.17)*.9+G2(u-.21,v+.22,.17)*1.06+G2(u+.22,v+.21,.17)*.94)-.075*np.exp(-((u+.03*np.sin(v*14))/.045)**2)-.075*np.exp(-((v+.03*np.sin(u*13))/.045)**2)-.07*G2(u,v,.13)
    return radici(u,v,w,smax((k-1)*.44,(w-t)*.72,.11),2)
def incisivo(u,v,w):
    q=np.clip(w,0,1.2);a=.33+.15*sm(0,.85,q)-.03*sm(.9,1.15,q);b=.31*(1-np.clip(q/1.32,0,1))**.62+.045;e=v-.10*q*q+.02;k=((np.abs(u/a))**2.8+(np.abs(e/b))**2.2+1e-9)**(1/2.5)
    return radici(u,v,w,smax((k-1)*np.minimum(a,b),(w-1.17-.025*np.cos(u*19)+.10*(u/.5)**4)*.7,.05),1)
def zanna(u,v,w):
    q=np.clip(w/1.78,0,1);r=.37*np.clip(1-q**1.55,0,1)**.72+.018;c=.24*q*q*1.78-.05*np.sin(q*3.14);d=np.hypot(u,(v-c)*1.02)
    return radici(u,v,w,smax((d-r)*.86,(w-1.78)*.6,.05),1)
RAD_=[1.5,0.]   # lunghezza delle radici, e quanto divaricano (nei denti che volano si vedono)
def radici(u,v,w,f,n):
    L,ap=RAD_;g=np.clip(1+w/L,0,1);f=smax(f,(-w-.04)*.8,.16)   # la corona finisce al colletto
    if n==2:q=np.clip(-w,0,L);r=np.minimum(*(np.hypot(u-s*(.20+.05*ap+(.13+.16*ap)*q-(.10+.17*ap)*q*q/L),v-.04*s)-(.205-.02*ap)*g**(.55+.25*ap) for s in(-1,1)))
    else:r=np.hypot(u-.09*w*w,v)-.27*g**(.55+.30*ap)
    r=np.maximum(r,-w-L);r=np.maximum(r,w-.25);return smin(f,r,.13)
FORME=dict(m=molare,i=incisivo,z=zanna)
def scolpisci(tipo,B,D,giro,s):   # il dente visto da qui: profondita', sagoma e coordinate sulla sua pelle
    w=nor(D);u=np.cross((0,-1,.31),w);u=nor(u);v=np.cross(w,u);c,q=math.cos(giro),math.sin(giro);u,v=u*c+v*q,-u*q+v*c;L=2.1*s;x0,x1=int(max(0,B[0]-L)),int(min(N,B[0]+L));y0,y1=int(max(0,B[1]-L)),int(min(N,B[1]+L));y,x=np.mgrid[y0:y1,x0:x1].astype(np.float32)
    x=x-B[0];y=y-B[1];z=np.full(x.shape,L,np.float32);f=FORME[tipo];loc_=lambda z:[(x*e[0]+y*e[1]+z*e[2])/s for e in(u,v,w)];ok=np.zeros(x.shape,bool)
    zz=z.ravel();fatto=ok.ravel();A=np.arange(zz.size);xx,yy=x.ravel(),y.ravel()
    for _ in range(70):   # solo i raggi ancora in viaggio
        d=f(*[(xx[A]*e[0]+yy[A]*e[1]+zz[A]*e[2])/s for e in(u,v,w)]);t=d<.006;fatto[A[t]]=True;A=A[~t];zz[A]-=np.clip(d[~t],.004,.5)*s*.80;A=A[zz[A]>-L]
        if not len(A):break
    ok&=z>-L;m=np.zeros((N,N),np.float32);H=np.full((N,N),-1e3,np.float32);P=[np.zeros((N,N),np.float32) for _ in range(3)];f_=np.s_[y0:y1,x0:x1];m[f_]=ok;H[f_]=np.where(ok,z+B[2],-1e3)
    for p,q in zip(P,loc_(z)):p[f_]=q*ok
    return H,m,P
_r={}
def rn(sg,k):   # stesso rumore, spostato: veloce
    if sg not in _r:_r[sg]=rm_(sg,900+sg)
    return np.roll(_r[sg],(k*137%N,k*211%N),(0,1))
def spunta(H,m,p,seme,w,omb,carne,**k):   # come pezzo, ma l'inchiostro e' sottile e rosso scuro dove il dente tocca la gengiva
    ys,xs=np.where(m>.003);g=60;f=np.s_[max(0,ys.min()-g):min(N,ys.max()+g),max(0,xs.min()-g):min(N,xs.max()+g)];t=lambda v:v[f] if isinstance(v,np.ndarray) and v.shape[:2]==(N,N) else v;m,H,ca,p=t(m),t(H),t(carne),[t(v) for v in p];k={a:t(v) for a,v in k.items()};s=''
    if omb:dx,dy,sg,op=omb;o=np.pad(sfoca(m,sg),((dy,0),(dx,0)),mode='edge')[:m.shape[0],:m.shape[1]];s+=immagine(np.zeros(m.shape+(3,),np.float32)+esa('#1c0414'),o*op)
    z=sfoca(m,w*.8);z=z+.35*(np.pad(z,((2,0),(2,0)),mode='edge')[:m.shape[0],:m.shape[1]]-z);z=np.clip((z-np.clip(.15+.05*rn(26,seme)[f],.06,.27))*9,0,1);c=ca[...,None];s+=immagine(esa(INK)*(1-c)+esa('#3c0820')*c,z*(1-.30*ca))
    C=luci(riempi(H,m,2),p,**k);o=(1-sm(.60,.97,sfoca(m,2)))[...,None]*(1-.35*c);C=C*(1-o)+(esa(INK)*(1-c)+esa('#3c0820')*c)*o;x,y=xs.min()-g,ys.min()-g;return f'<g transform="translate({max(0,x)} {max(0,y)})">{s}{immagine(C,np.clip(sfoca(m,1)*1.25-.12,0,1))}</g>'
def scintilla(x,y,r):
    P=[];
    for i in range(8):a=i*math.pi/4+.12;q=r if i%2==0 else r*.10;P.append((x+math.cos(a)*q,y+math.sin(a)*q*1.12))
    return tinta_('#fff2b0',.75*np.exp(-((XX-x)**2+(YY-y)**2)/(r*.62)**2))+'<path d="M'+'L'.join(f'{a:.1f} {b:.1f}' for a,b in P)+'Z" fill="#fffbe6"/>'
netta=lambda m,a=2.2:np.clip((sfoca(m,2)-.5)*a+.5,0,1)
# ═══ DOVE STANNO: sparsi sulla palla come i semi del soffione
def semina(n=74,seme=8):
    R=random.Random(seme);P=[]
    for i in range(n):z=1-2*(i+.5)/n;a=i*2.39996+.7;r=math.sqrt(1-z*z);P.append(nor((r*math.cos(a)+R.uniform(-.06,.06),z+R.uniform(-.05,.05),r*math.sin(a)+R.uniform(-.06,.06))))
    P=np.array(P)
    for _ in range(40):   # si fanno posto a gomitate
        d=P[:,None]-P[None];r=np.linalg.norm(d,axis=2)+np.eye(n);P=P+(d/r[...,None]**4).sum(1)*.0011;P/=np.linalg.norm(P,axis=1,keepdims=True)
    return P
def assegna():
    P=semina();vic=lambda d:int(np.argmax(P@nor(d)));oro=vic((.46,-.42,.78));buchi={vic((-.30,.40,.86)),vic((.60,.30,.74))};R=random.Random(21);T=[]
    for i,p in enumerate(P):
        if p[1]>.86:continue   # qui sotto nasce il gambo
        k=R.random();t='z' if k<.27 else 'i' if k<.56 else 'm'
        if p[2]>.80 and t=='z':t='m'   # di punta non si capisce che e' una zanna
        T.append((i,p,'z' if i==oro else t,'oro' if i==oro else 'buco' if i in buchi else '',R.uniform(-.5,.5)+(1.57 if R.random()<.3 else 0),R.uniform(.92,1.10)*{'m':82,'i':76,'z':74}[t]*(1.30 if i==oro else 1)))
    return T
def gengiva(T):   # una pelle sola: palla, colletti attorno a ogni dente, gambo fino a terra
    x,y=(XX-CX)/RG,(YY-CY)/RG;rr=np.hypot(x,y);r=np.ones((N,N),np.float32);f=np.s_[CY-240:CY+240,CX-240:CX+240];X,Y=x[f],y[f];q=np.ones(X.shape,np.float32);bu=np.zeros(X.shape,np.float32);co=np.zeros(X.shape,np.float32)
    for _ in range(9):
        z=np.sqrt(np.clip(q*q-X*X-Y*Y,1e-4,None));k=np.sqrt(X*X+Y*Y+z*z);C=np.zeros(X.shape,np.float32);bu*=0;co*=0
        for i,p,t,che,g,s in T:
            a=np.arccos(np.clip((X*p[0]+Y*p[1]+z*p[2])/k,-1,1));n=.40*s/RG;C=np.maximum(C,.125*np.exp(-((a-n*1.13)/.085)**2));co=np.maximum(co,np.exp(-((a-n)/.055)**2))
            if che=='buco':bu=np.maximum(bu,sm(n*1.10,n*.40,a)*float(sm(.45,.92,p[2])))
        q=.45*q+.55*(1+C-.34*bu)
    M=np.zeros((N,N),np.float32);dent=(q-np.sqrt(X*X+Y*Y))*RG;M[f]=np.clip(dent+.5,0,1);H=np.full((N,N),-1e3,np.float32);H[f]=np.where(dent>0,np.sqrt(np.clip(q*q-X*X-Y*Y,0,None))*RG,-1e3);B=np.zeros((N,N),np.float32);B[f]=bu;K=np.zeros((N,N),np.float32);K[f]=co;return H,M,B,K
GAMBO=[(CX+2,CY+100),(562,500),(574,600),(600,700),(606,790),(600,874)]
def gambo_h():
    H,m,t,S=tubo_h(GAMBO,lambda t:(118-58*sm(.05,.36,t)+14*sm(.62,1,t))*(1+.03*math.sin(t*23)),1.);return H,m,t,S
# ═══ COLORE DI UN DENTE
def dente(tipo,B,D,giro,s,che='',seme=1,Hg=None,buio=0.,w_=4.6,omb=(8,13,9,.80),carne=None):
    H,m,(u,v,w)=scolpisci(tipo,B,D,giro,s)
    if Hg is not None:m=m*(H>Hg-1)
    m=netta(m)
    if m.max()<.5 or m.sum()<60:return'',m
    top=dict(m=.95,i=1.17,z=1.78)[tipo];n1,n2=rn(18,seme),rn(5,seme+3);H=np.where(H>-900,H,np.nan_to_num(H));H=sfoca(riempi(H,m,2),1)
    if che=='oro':
        p=fondi(OROP,('#ffe07a','#b8701a','#3c1808'),np.clip(n1*.3+.25+.5*sm(.3,0,w),0,1));k=dict(base=.33,forza=.78,bagno=1.,luc=16,viola=.25,cavo=.05)
    else:
        gi=random.Random(seme).uniform(0,.30);p=fondi(AV,('#f6e2ae','#c4a468','#4c2f3a'),np.clip(gi+n1*.16+.10,0,1));p=fondi(p,GIA,np.clip(sm(.46,.02,w+n2*.05)*.92,0,1));p=fondi(p,RAD,sm(.06,-.16,w+n2*.03))
        k=dict(base=.40,forza=.60,bagno=.55,luc=26,viola=.20,cavo=.045)
        if tipo=='m':
            so=np.exp(-((u+.03*np.sin(v*14))/.035)**2)+np.exp(-((v+.03*np.sin(u*13))/.035)**2);p=fondi(p,('#8a5a36','#4a2a20','#160a10'),np.clip(so*.85*sm(.55,.72,w)*sm(.40,.28,np.maximum(abs(u),abs(v))),0,1))
            if che=='piombo':z=sm(1.0,.86,np.minimum(np.hypot(u/.33,(v-.02)/.15),np.hypot((u+.02)/.14,v/.30))+n2*.03)*sm(.45,.55,w);p=fondi(p,('#e2dcd6','#837c84','#241c28'),z);H=H-sfoca(z,2)*5+z*n2*.7
            if che=='carie':z=sm(1.05,.6,np.hypot((u-.16)/.17,(v+.10)/.14)+n2*.10)*sm(.5,.65,w);p=fondi(p,('#5a3222','#24100e','#080406'),z);H=H-z*12
        else:   # crepe sottili nello smalto e tacche a china sul fianco in ombra
            cr_=np.exp(-((np.sin(u*12+seme+.5*np.sin(w*4+seme))+n1*.05)/.09)**2)*sm(.15,.5,w)*sm(top,.6*top,w);p=fondi(p,('#c0a070','#7c5c40','#2c1a22'),cr_*.34)
        lx=np.clip((np.roll(1-m,-9,1)+np.roll(1-m,-9,0))*.5,0,1);lx=sfoca(lx,5);ta=sm(.14,.32,lx)*sm(.62,.92,np.sin(w*s*(.40+.07*(seme%4))+u*3+n1*1.3))*sm(.05,.25,w)*sm(-.5,.7,rn(13,seme+5));p=fondi(p,('#7a625a','#3f2a36','#160c18'),ta*.62)
    k['scuro']=buio+.20*sm(.52,.02,w+n2*.02);ca=np.zeros((N,N),np.float32) if carne is None else carne
    return spunta(H,m,p,seme*13+3,w_,omb,ca,**k),m
riga=lambda d=0:846+d+27*np.sqrt(np.clip(1-((XX-600)/212)**2,0,1))   # fin dove si vede la terra: l'orlo davanti del vaso
# ═══ FOGLIE a lobi rovesciati, come quelle vere: nome guadagnato
def foglia(P,W,lobi,seme,buio=0.,pw=10,asim=1.):
    R=random.Random(seme);s,d,t,z=lin(P,W+30);Q=np.array(cr(P,False,14));L=float(np.hypot(*np.diff(Q,axis=0).T).sum());fa=[R.uniform(0,.35),R.uniform(.45,.85)]
    te=np.clip(t+.62*d/L,0,1.2);w=np.zeros_like(d)
    for k,la in((0,-1),(1,1)):
        ph=te*lobi+fa[k];i=np.floor(ph);f=ph-i;am=np.array([R.uniform(.72,1.08) for _ in range(lobi+4)])[np.clip(i.astype(int),0,lobi+3)]
        den=np.where(f<.16,f/.16,((1-f)/.84)**1.25);cor=np.clip(np.sin(np.pi*np.clip(te*.90+.07,0,1)),0,None)**.62;w=np.where(z==la,W*cor*(.20+.80*den*am)*(asim if la>0 else 1),w)
    cima=W*.62*np.sqrt(np.clip((1.02-t)/.20,0,1))*(t>.74);w=np.maximum(w,cima*sm(.74,.86,t)*np.clip((1-t)/.16,0,1)**.7);w=np.maximum(w,(7+5*(1-t))*(t<.985))
    M=np.zeros((N,N),np.float32);M[s]=np.clip(w-d+.5,0,1);M=netta(M,2.6)*(1-np.clip(YY-riga(-8),0,1)*sm(134,122,np.abs(XX-600)));U=np.zeros((N,N),np.float32);U[s]=d/np.maximum(w,1);T=np.zeros((N,N),np.float32);T[s]=te;t2=np.zeros((N,N),np.float32);t2[s]=t;D_=np.zeros((N,N),np.float32);D_[s]=d;Z=np.zeros((N,N),np.float32);Z[s]=z;Wl=np.zeros((N,N),np.float32);Wl[s]=w
    ve=np.exp(-((np.sin((T*lobi+np.where(Z<0,fa[0],fa[1])-.12)*np.pi))/.15)**2)*sm(4,12,D_);H=gonfia(M,26,700,4)+16*np.exp(-(D_/8)**2)-9*np.exp(-((D_-13)/5)**2)-3*ve+2*np.sin(T*lobi*6.283*2+Z)*sm(8,30,D_)+rm_(16,seme+3)*1.6-20*sm(0,W,D_)*(Z>0)
    p=fondi(VERDE,('#9ab04c','#3f5a22','#0f1a0e'),np.clip(rm_(40,seme+4)*.35+.35,0,1));p=fondi(p,('#e2dc8c','#8f9a3c','#26300f'),ve*.55);p=fondi(p,('#f0a09a','#9c3f54','#33102a'),np.exp(-(D_/9)**2)*sm(1.,.55,t2)*.92)
    pu=sm(W*.60,W*.92,D_)*sm(.62,.94,U);p=fondi(p,('#fff4d4','#d6bf8c','#5a3c40'),np.clip(pu*1.1,0,1))   # le punte dei lobi diventano avorio
    lx=np.clip((np.roll(1-M,-12,1)+np.roll(1-M,-14,0))*.5,0,1);lx=sfoca(lx,6);ta=sm(.08,.30,lx)*(np.sin(T*L*.40)>.25);p=fondi(p,('#5c7430','#1c2c14','#070d08'),sfoca(ta.astype(np.float32),1)*.7)
    return pezzo(H,M,p,seme+9,pw,(6,12,9,.55),q=3,base=.36,forza=.62,bagno=.28,luc=20,viola=.22,cavo=.045,scuro=buio),M
def soffia(x,y,g,z,seme,tipo):   # un dente che se ne va, appeso per la radice alla sua seta
    R=random.Random(seme);c,s_=math.cos(math.radians(g)),math.sin(math.radians(g));F=lambda a,b:(x+(a*c-b*s_)*z,y+(a*s_+b*c)*z);hub=F(6,-150);s='';H=[]
    for i in range(17):
        a=math.radians(-90+(i/16-.5)*158+R.uniform(-3,3));l=(84+14*abs(math.cos(a)))*R.uniform(.88,1.06);H.append((F(6+math.cos(a)*l*.62,-150+math.sin(a)*l*.36),F(6+math.cos(a)*l,-150+math.sin(a)*l*.80-6),a,l))
    for w,co in((8.5*z+2,INK),(3.6*z,'#f6eedd')):
        for m,e,a,l in H:s+=brush([hub,m,e],w,.03,.9,co,1)
    for m,e,a,l in H:   # ogni raggio finisce in un ciuffetto
        for q in(-.95,-.5,-.1,.3,.8):l2=R.uniform(9,15)*z;s+=brush([e,(e[0]+math.cos(a+q+math.radians(g))*l2,e[1]+math.sin(a+q+math.radians(g))*l2)],1.9*z,.02,.9,'#efe6d4',.8)
    for w,co in((9*z+3,INK),(4.6*z,'#d9b98a')):s+=brush([F(0,-28),F(-7,-90),hub],w,.02,.1,co)
    RAD_[:]=[1.18,1.];t,_=dente(tipo,(*F(0,0),0),(-s_*.93,c*.93,.36),R.uniform(-.12,.12),62*z,'',seme,w_=6.5,omb=None);RAD_[:]=[1.5,0.];return s+t
def zolla(F):   # la terra: gambo e foglie ci affondano dentro
    P=[(398,868),(404,852),(430,850),(462,842),(492,844),(520,836),(548,842),(572,832),(604,836),(640,830),(664,842),(700,838),(726,846),(752,842),(778,851),(797,853),(800,868),(740,900),(600,910),(460,900)];m=masc(cr(P,True,8))*np.clip(riga()-YY+.5,0,1)*(1-F*sm(98,116,np.abs(XX-600)));b,i=squame(12,701,1.,.74,.05,XX+rm_(9,702)*3,YY+rm_(9,703)*3);H=gonfia(m,16,400,3)+7*sm(0,.9,b)**.6+rm_(5,704)*1.2
    p=fondi(('#a06c46','#4e3024','#160b0f'),('#6e4632','#2e1b1a','#0e060a'),np.clip(i*1.3-.1,0,1));p=fondi(p,('#e0c08a','#94683e','#321c18'),(i>.90)*sm(.1,.5,b)*.8);return pezzo(H,m,p,705,4,None,1.*(YY<riga(-9))*(1-F),q=2,base=.36,forza=.60,bagno=.10,luc=16),m
def _un(q):fuori,(t,B,p,g,sz,che,sd,buio)=q;a,m=dente(t,B,p,g,sz,che,sd,_H if fuori else None,buio=buio,carne=_C if fuori else None);return a,m.astype(np.float32)
def intera():
    T=assegna();Hs,ms,ts,S=gambo_h();Hg,Mg,Bu,Co=gengiva(T);prof=lambda p,k=1.:(CX+p[0]*RG*k,CY+p[1]*RG*k,p[2]*RG*k);s='';M=np.zeros((N,N),np.float32);dietro='';davanti=[];LL=nor(LU)
    ms=ms*np.clip(860-YY,0,1);Hs=np.where(ms>0,Hs,-1e3);mg=np.maximum(Mg,ms);H=np.where(Hg<-500,Hs,np.where(Hs<-500,Hg,somma(Hg,Hs,30)));H=np.where(mg>.5,sfoca(riempi(H,mg,3),3),-1e3)
    oro_=next(q[1] for q in T if q[3]=='oro')
    LV=[];scelti={};
    for q,d in(('piombo',(-.55,.12,.83)),('carie',(-.10,-.62,.78))):scelti[max((q_ for q_ in T if q_[2]=='m' and not q_[3]),key=lambda q_:q_[1]@nor(d))[0]]=q
    for i,p,t,che,g,sz in sorted(T,key=lambda q:q[1][2]):
        if che=='buco' or p[2]<-.62:continue
        che=che or scelti.get(i,'')
        fuori=p[2]>-.04;LV.append((fuori,(t,prof(p,.965),p,g,sz,che,100+i,float(.12*sm(.25,-.6,p[2])+.24*sm(.45,-.75,float(p@LL))))))
    global _H,_C;_H,_C=H,Mg*.9
    with mp.get_context('fork').Pool(3) as P_:R_=P_.map(_un,LV,chunksize=4)
    for (fuori,q),(a,m) in zip(LV,R_):
        M=np.maximum(M,m)
        if fuori:davanti.append((q[2][2],a,q[5]))
        else:dietro+=a
    # gengiva
    ven=0
    for P_,w in(([(540,470),(552,540),(560,620),(588,700),(592,790)],5),([(586,480),(578,560),(596,640),(618,720),(614,800)],4),([(552,540),(572,580),(588,650)],3)):q,d,t,z=lin(P_,20);a=np.zeros((N,N),np.float32);a[q]=np.exp(-(d/w)**2)*punta(t,.1,.2);ven=np.maximum(ven,a)
    tt=ts*(Mg<.5);H=H+ven*5+rm_(7,31)*.8+rm_(22,32)*2.2;p=fondi(GEN,('#e58a92','#93304e','#2a0a24'),np.clip(rm_(26,33)*.35+.30,0,1));p=fondi(p,('#ffc4b4','#d8707a','#5a1a38'),Co*.55);p=fondi(p,('#5a1026','#2a0614','#0a0208'),np.clip(Bu*1.25,0,1));p=fondi(p,VERDE,np.clip(sm(.38,.74,tt+rm_(20,34)*.05),0,1));p=fondi(p,('#b87aa0','#6a2a58','#200a24'),ven*.75)
    sc=.12*sm(CY+40,CY+175,YY)*sm(CY+260,CY+200,YY);gg=pezzo(H,mg,p,41,9,None,q=3,base=.38,forza=.62,bagno=.80*(1-np.clip(Bu*2.2,0,1)),luc=22,viola=.22,cavo=.040,scuro=sc+.30*Bu);M=np.maximum(M,mg)
    # foglie: dietro, ai lati, davanti; cadono sull'orlo del vaso
    F1=[([(580,850),(524,770),(430,700),(330,672)],78,5,51,.12),([(624,850),(690,762),(790,696),(884,684)],80,5,52,.14)];F2=[([(566,862),(480,806),(356,794),(236,852),(168,952)],86,6,53,0.),([(640,862),(726,804),(852,794),(968,860),(1032,964)],88,6,54,.04)];F3=[([(506,862),(464,856),(428,892),(402,966),(398,1050)],58,5,55,0.),([(698,862),(740,856),(776,892),(802,968),(804,1046)],58,5,56,.05)];L_=[]
    for G in(F1,F2,F3):
        a='';m3=0
        for q in G:h,m=foglia(*q,pw=7);a+=h;M=np.maximum(M,m);m3=np.maximum(m3,m)
        L_.append(a)
    zo,m=zolla(m3);terra=np.clip(YY-riga(-8),0,1)*np.clip(riga(60)-YY,0,1)*sm(196,180,np.abs(XX-600))*(1-sfoca(m3,7));fuga=''.join(soffia(*q) for q in((938,322,16,1.,71,'m'),(1100,172,-9,.70,72,'z')));px,py=CX+oro_[0]*RG*1.62,CY+oro_[1]*RG*1.62
    return tinta_(INK,contorno_k(M,12,61)*(1-terra))+L_[0]+dietro+L_[1]+gg+''.join(a for _,a,_ in sorted(davanti,key=lambda q:q[0]))+scintilla(px-6,py+14,30)+L_[2]+zo+fuga
def una(n):random.seed(1717);_n[0]=170000;scrivi(n,intera())
if __name__=='__main__':una(sys.argv[1] if len(sys.argv)>1 else 'pianta-dente')
