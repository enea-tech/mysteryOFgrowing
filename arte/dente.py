# Dente di Leone, pianta della Tana. Tema: nomi veri di piante presi alla lettera. Un soffione vero, solo che al posto dei semi ci sono i denti: molari, incisivi e zanne,
# ognuno scolpito in tre dimensioni e piantato in una palla di gengiva. In mezzo si apre una gola da lampreda, file su file di zanne rivolte dentro; il gambo e' la sua trachea.
# Cinque eta': la prima zanna buca la terra, il boccio a labbra chiuse, la bocca che mette i denti, la palla intera, e per ultimo il dente d'oro (chi aspetta lo trova)
import sys,os,multiprocessing as mp
from resina import *
from resina import _n
from valvola import pezzo,liscio,contorno_k
AV=('#fffaea','#dccda4','#5a4152');GIA=('#f0cf8c','#b07c42','#3c1d26');RAD=('#e6c79a','#96683e','#2e1620');OROP=('#fff3a4','#e0a024','#5c2a0c');GEN=('#d8887e','#883044','#28071e');VERDE=('#b2c458','#506e28','#101b10');SANG=('#c03a40','#640e1e','#1e0410')
#      centro      raggio  denti  bocca  foglie
ETA={1:(600,760,60,.0,0,.44),2:(590,592,100,.34,0,.74),3:(574,446,138,.66,.60,.90),4:(560,338,168,1,1,1),5:(560,338,168,1,1,1)}
def eta(n):
    global FASE,CX,CY,RG,CRE,APE,KF,GAMBO,LG
    FASE=n;CX,CY,RG,CRE,APE,KF=ETA[n];LG={1:.6,2:.74,3:.88}.get(n,1);GAMBO=[(CX+2,CY+int(.6*RG))]+{2:[(588,700),(602,790)],3:[(570,570),(592,690),(606,790)]}.get(n,[(562,500),(574,600),(600,700),(606,790)])+[(600,874)]
eta(5);SOLO=False   # SOLO: il fiore raccolto, senza foglie e senza terra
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
taglio=lambda u,v:.90+.42*u+.10*np.sin(v*9+u*5)+.035*np.sin(u*31+v*17)
rotta=lambda u,v,w:smax(zanna(u,v,w),(w-taglio(u,v))*.72,.03)
def spina(u,v,w):   # zanna da lampreda: sottile, lunga, un po' uncinata
    q=np.clip(w/2.25,0,1);r=.30*np.clip(1-q**1.35,0,1)**.80+.014;c=.30*q*q*2.25-.05*np.sin(q*3.14);return smax((np.hypot(u,v-c)-r)*.86,(w-2.25)*.6,.04)
RAD_=[1.5,0.]   # lunghezza delle radici, e quanto divaricano (nei denti che volano si vedono)
def radici(u,v,w,f,n):
    L,ap=RAD_;g=np.clip(1+w/L,0,1);f=smax(f,(-w-.04)*.8,.16)   # la corona finisce al colletto
    if n==2:q=np.clip(-w,0,L);r=np.minimum(*(np.hypot(u-s*(.20+.05*ap+(.13+.16*ap)*q-(.10+.17*ap)*q*q/L),v-.04*s)-(.205-.02*ap)*g**(.55+.25*ap) for s in(-1,1)))
    else:r=np.hypot(u-.09*w*w,v)-.27*g**(.55+.30*ap)
    r=np.maximum(r,-w-L);r=np.maximum(r,w-.25);return smin(f,r,.13)
FORME=dict(m=molare,i=incisivo,z=zanna,r=rotta,g=spina)
def scolpisci(tipo,B,D,giro,s):   # il dente visto da qui: profondita', sagoma e coordinate sulla sua pelle
    w=nor(D);u=np.cross((0,-1,.31),w);u=nor(u);v=np.cross(w,u);c,q=math.cos(giro),math.sin(giro);u,v=u*c+v*q,-u*q+v*c;L=(2.1 if tipo!='g' else 2.6)*s;x0,x1=int(max(0,B[0]-L)),int(min(N,B[0]+L));y0,y1=int(max(0,B[1]-L)),int(min(N,B[1]+L));y,x=np.mgrid[y0:y1,x0:x1].astype(np.float32)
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
    if sg not in _r:
        f=np.fft.fftfreq(N)*2*np.pi;g=np.exp(-.5*(f*sg*.5)**2);q=np.fft.ifft2(np.fft.fft2(np.random.default_rng(900+sg).standard_normal((N,N)))*g[:,None]*g[None]).real;_r[sg]=(q/q.std()*rm_(sg,900+sg).std()).astype(np.float32)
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
    P=semina();vic=lambda d:int(np.argmax(P@nor(d)));oro=-1 if SOLO else vic((.46,-.42,.78));buchi={vic((.70,.34,.62)),vic((-.66,-.30,.68))} if FASE==5 else ();R=random.Random(21);T=[];x0,y0,a,b,c,q=GOLA()[2]
    for i,p in enumerate(P):
        k,g,h,e=R.random(),R.uniform(-.5,.5),R.uniform(0,1),R.random()
        if p[1]>.86 or i==oro and FASE<4 or e>{2:.62,3:.86}.get(FASE,2):continue   # sotto nasce il gambo; da giovane ne mancano
        X,Y=CX+p[0]*RG-x0,CY+p[1]*RG-y0;X,Y=(X*c+Y*q)/a,(-X*q+Y*c)/b
        if p[2]>0 and math.hypot(X,Y)<(1.20 if FASE>3 else 1.42 if APE else 1.5):continue   # qui c'e' la bocca
        t='z' if k<.40 else 'i' if k<.62 else 'm'
        if p[2]>.84 and t=='z':t='m'   # di punta non si capisce che e' una zanna
        T.append((i,p,'z' if i==oro else t,('oro' if FASE==5 else 'attesa') if i==oro else 'buco' if i in buchi else 'rotta' if t=='z' and h>.86 else 'nero' if h<.05 else '',g+(1.57 if e<.2 else 0),(.90+.20*h if t!='z' else .92+.36*h)*{'m':82,'i':76,'z':74}[t]*(1.30 if i==oro else .86 if p[1]<-.80 else 1)*RG/168*(.52+.48*CRE)))
    return T
# ═══ LA GOLA: 1 = orlo del labbro, 0 = in fondo
def GOLA():
    x0,y0=CX-.05*RG,CY+.12*RG;a,b=(.34+.17*APE)*RG,(.16+.28*APE)*RG;c,q=math.cos(-.17),math.sin(-.17);X=((XX-x0)*c+(YY-y0)*q)/a;Y=(-(XX-x0)*q+(YY-y0)*c)/b;fi=np.arctan2(Y,X);return np.hypot(X,Y)*(1+.050*np.sin(3*fi+1)+.040*np.sin(5*fi+2.2)+rm_(34,903)*.045),fi,(x0,y0,a,b,c,q)
GIRI=((.98,15,31),(.72,12,25),(.48,8,19))   # file di zanne: raggio, quante, grandezza
def scava(H,mg):   # il rilievo della bocca: labbro gonfio, pareti a imbuto con un gradino per fila, grinze
    d,fi,_=GOLA();lab=np.exp(-((d-1.12)/.17)**2);H=H+.070*RG*lab-1.05*RG*(.4+.6*APE)*sm(1.06,.22,d)+.013*RG*np.cos(fi*23+rm_(20,905)*1.6)*sm(.15,.8,d)*sm(1.36,1.02,d)+sum(.030*RG*np.exp(-((d-g[0]-.045)/.05)**2) for g in GIRI)
    return np.where(mg>.5,H,-1e3),d,lab
def colletti(H,mg,L):   # la carne si gonfia attorno a ogni zanna
    for d,q in L:x,y,_=q[1];z=q[4];H=H+z*.34*np.exp(-(((XX-x)**2+(YY-y)**2)/(z*.62)**2)**1.5)
    return np.where(mg>.5,H,-1e3)
def zanne_gola(H):   # dal fondo verso di noi, storte e fitte, tutte verso l'interno
    R=random.Random(66);x0,y0,a,b,c,q=GOLA()[2];L=[]
    for j,(g,n,z) in reversed(list(enumerate(GIRI if FASE>3 else GIRI[:2]))):
        n=n if FASE>3 else n-5
        for i in range(n):
            f=(i+.5*(j%2)+R.uniform(-.22,.22))/n*6.2832;X,Y=math.cos(f)*g*a,math.sin(f)*g*b;X,Y=X*c-Y*q,X*q+Y*c;l=math.hypot(X,Y)+1e-6;ux,uy=X/l,Y/l;z_=z*R.uniform(.70,1.26)*RG/168*(1 if FASE>3 else 1.16)
            if R.random()<.07:continue
            x,y=x0+X,y0+Y;v=R.uniform(-.24,.24);k=R.uniform(.62,.92);L.append((f'{j}',('g',(x+ux*z_*.10,y+uy*z_*.10,float(H[int(y),int(x)])-z_*.30),nor((-ux*k+uy*v,-uy*k-ux*v,.74)),math.atan2(uy,ux)+R.uniform(-.4,.4),z_,'nero' if R.random()<.08 else '',700+j*40+i,(.15 if FASE>3 else .05)*j+.10*max(0,-(ux*.5+uy*.62)))))
    return L
def bava(P,W,op=.80,nasce=1,pal=('#ffd8c8','#a83a48','#3c0818')):   # saliva e sangue: si vede attraverso, luccica, l'orlo e' scuro
    H,m,t,_=tubo_h(P,W,.9);m=netta(m,1.7)*(sm(.02,.22,t) if nasce else 1);C=luci(riempi(H,m,3),pal,base=.42,forza=.62,bagno=1.,luc=14,cavo=.03);o=np.clip((1-sm(.52,.96,sfoca(m,1.4)))*.85,0,1)[...,None];return tinta_('#22040e',np.clip(sfoca(np.roll(m,(3,2),(0,1)),3)*1.2-.2,0,.7)*.7)+immagine(C*(1-o)+esa('#5a1226')*o,m*(op-.25*sm(.2,.5,t)*sm(.8,.5,t)))
def fili():   # tesi da un dente all'altro: larghi dove si attaccano, un capello in mezzo
    x0,y0,a,b,c,q=GOLA()[2];s='';k=RG/168
    for X,Y,X2,Y2,sx,w in((-.46,-.56,-.66,.50,-12,2.6),(-.02,-.70,.16,.62,10,3),(.52,-.50,.50,.44,7,2.2)):
        A,B=(x0+X*a,y0+Y*b),(x0+X2*a,y0+Y2*b);M_=((A[0]+B[0])/2+sx*k,(A[1]+B[1])/2+4);s+=bava([A,M_,B],lambda t:k*(3.1+w*abs(2*t-1)**4+2.6*math.exp(-((t-.62)/.05)**2)),.92,0,('#fff0e4','#c88a88','#6a2434'))
    return s
def gengiva(T):   # una pelle sola: palla, colletti attorno a ogni dente, gambo fino a terra
    x,y=(XX-CX)/RG,(YY-CY)/RG;rr=np.hypot(x,y);r=np.ones((N,N),np.float32);f=np.s_[CY-240:CY+240,CX-240:CX+240];X,Y=x[f],y[f];q=np.ones(X.shape,np.float32);bu=np.zeros(X.shape,np.float32);co=np.zeros(X.shape,np.float32)
    for _ in range(9):
        z=np.sqrt(np.clip(q*q-X*X-Y*Y,1e-4,None));k=np.sqrt(X*X+Y*Y+z*z);C=np.zeros(X.shape,np.float32);bu*=0;co*=0
        for i,p,t,che,g,s in T:
            a=np.arccos(np.clip((X*p[0]+Y*p[1]+z*p[2])/k,-1,1));n=.40*s/RG;C=np.maximum(C,.125*np.exp(-((a-n*1.13)/.085)**2));co=np.maximum(co,np.exp(-((a-n)/.055)**2))
            if che in('buco','attesa'):bu=np.maximum(bu,sm(n*1.10,n*.40,a)*float(sm(.45,.92,p[2])))
        q=.45*q+.55*(1+C-.34*bu)
    M=np.zeros((N,N),np.float32);dent=(q-np.sqrt(X*X+Y*Y))*RG;M[f]=np.clip(dent+.5,0,1);H=np.full((N,N),-1e3,np.float32);H[f]=np.where(dent>0,np.sqrt(np.clip(q*q-X*X-Y*Y,0,None))*RG,-1e3);B=np.zeros((N,N),np.float32);B[f]=bu;K=np.zeros((N,N),np.float32);K[f]=co;return H,M,B,K
def gambo_h():   # la trachea: anelli di cartilagine storti che verso terra spariscono nel verde
    an=lambda t:(.5+.5*np.cos(6.2832*(t*(13 if FASE>3 else 10 if FASE>2 else 7)+.22*np.sin(t*11))))**.8*sm(.0,.10,t)*sm(.68,.46,t)
    H,m,t,S=tubo_h(GAMBO,lambda t:LG*(114-52*sm(.05,.36,t)+14*sm(.62,1,t))*(1+.02*math.sin(t*23)+.055*float(an(np.float64(t)))),1.);A=an(t+.016*(1-S*S)+rm_(24,908)*.004);return H+A*9*LG,m,t,A
# ═══ COLORE DI UN DENTE
def dente(tipo,B,D,giro,s,che='',seme=1,Hg=None,buio=0.,w_=4.6,omb=(8,13,9,.80),carne=None):
    H,m,(u,v,w)=scolpisci('r' if che=='rotta' else tipo,B,D,giro,s);corto=700<=seme<1000   # quelli della bocca: niente radici in vista, niente tacche
    if Hg is not None and not RAD_[1]:m=m*(w>(-.10 if corto else -.40))
    if Hg is not None:m=m*(H>Hg-1)
    m=netta(m)
    if m.max()<.5 or m.sum()<60:return'',m
    top=dict(m=.95,i=1.17,z=1.78,g=2.25)[tipo];n1,n2=rn(18,seme),rn(5,seme+3);H=np.where(H>-900,H,np.nan_to_num(H));H=sfoca(riempi(H,m,2),1+max(0,s-84)/14)
    if che=='oro':
        p=fondi(OROP,('#ffe07a','#b8701a','#3c1808'),np.clip(n1*.3+.25+.5*sm(.3,0,w),0,1));k=dict(base=.33,forza=.78,bagno=1.,luc=16,viola=.25,cavo=.05)
    else:
        gi=random.Random(seme).uniform(.02,.52);p=fondi(AV,('#f6e2ae','#c4a468','#4c2f3a'),np.clip(gi+n1*.16+.10,0,1));p=fondi(p,GIA,np.clip(sm(.46,.02,w+n2*.05)*.92,0,1));p=fondi(p,RAD,sm(.06,-.16,w+n2*.03))
        if che=='nero':p=fondi(p,('#94785c','#46322c','#140a10'),np.clip(.86-n1*.25,0,1))
        sa=random.Random(seme+7).uniform(.25,1);p=fondi(p,SANG,np.clip(sm(.44*sa,.02,w+n1*.20+n2*.05)*sa*.85,0,1))
        if che=='rotta':z=sm(.075,.02,abs(w-taglio(u,v)));p=fondi(p,('#e0b878','#8e5c34','#2e1418'),z);p=fondi(p,('#7a1c24','#30060e','#080204'),z*sm(.17,.09,np.hypot(u+.02,v-.10)+n2*.02))
        if RAD_[1]:p=fondi(p,SANG,sm(-.35,-.95,w+n1*.25+n2*.10)*.92)
        k=dict(base=.40,forza=.60,bagno=.55,luc=26,viola=.20,cavo=.045)
        if tipo=='m':
            so=np.exp(-((u+.03*np.sin(v*14))/.035)**2)+np.exp(-((v+.03*np.sin(u*13))/.035)**2);p=fondi(p,('#8a5a36','#4a2a20','#160a10'),np.clip(so*.85*sm(.55,.72,w)*sm(.40,.28,np.maximum(abs(u),abs(v))),0,1))
            if che=='piombo':z=sm(1.0,.86,np.minimum(np.hypot(u/.33,(v-.02)/.15),np.hypot((u+.02)/.14,v/.30))+n2*.03)*sm(.45,.55,w);p=fondi(p,('#e2dcd6','#837c84','#241c28'),z);H=H-sfoca(z,2)*5+z*n2*.7
            if che=='carie':z=sm(1.05,.6,np.hypot((u-.16)/.17,(v+.10)/.14)+n2*.10)*sm(.5,.65,w);p=fondi(p,('#5a3222','#24100e','#080406'),z);H=H-z*12
        else:   # crepe sottili nello smalto e tacche a china sul fianco in ombra
            cr_=np.exp(-((np.sin(u*12+seme+.5*np.sin(w*4+seme))+n1*.05)/.09)**2)*sm(.15,.5,w)*sm(top,.6*top,w);p=fondi(p,('#c0a070','#7c5c40','#2c1a22'),cr_*(.34 if not corto else 0))
        lx=np.clip((np.roll(1-m,-9,1)+np.roll(1-m,-9,0))*.5,0,1);lx=sfoca(lx,5);ta=sm(.14,.32,lx)*sm(.62,.92,np.sin(w*s*(.40+.07*(seme%4))+u*3+n1*1.3))*sm(.05,.25,w)*sm(-.5,.7,rn(13,seme+5));p=fondi(p,('#7a625a','#3f2a36','#160c18'),ta*(.62 if not corto else 0))
    k['scuro']=buio+.20*sm(.52,.02,w+n2*.02);ca=np.zeros((N,N),np.float32) if carne is None else carne
    return spunta(H,m,p,seme*13+3,w_,omb,ca,**k),m
riga=lambda d=0:846+d+27*np.sqrt(np.clip(1-((XX-600)/212)**2,0,1))   # fin dove si vede la terra: l'orlo davanti del vaso
# ═══ FOGLIE a lobi rovesciati, come quelle vere: nome guadagnato
def foglia(P,W,lobi,seme,buio=0.,pw=10,asim=1.):
    R=random.Random(seme);s,d,t,z=lin(P,W+30);Q=np.array(cr(P,False,14));L=float(np.hypot(*np.diff(Q,axis=0).T).sum());fa=[R.uniform(0,.35),R.uniform(.45,.85)]
    te=np.clip(t+.62*d/L,0,1.2);w=np.zeros_like(d);pk=np.ones_like(d)*W
    for k,la in((0,-1),(1,1)):
        ph=te*lobi+fa[k];i=np.floor(ph);f=ph-i;am=np.array([R.uniform(.72,1.08) for _ in range(lobi+4)])[np.clip(i.astype(int),0,lobi+3)]
        den=np.where(f<.16,f/.16,((1-f)/.84)**1.25);cor=np.clip(np.sin(np.pi*np.clip(te*.90+.07,0,1)),0,None)**.62;w=np.where(z==la,W*cor*(.20+.80*den*am)*(asim if la>0 else 1),w);pk=np.where(z==la,W*cor*(.20+.80*am)*(asim if la>0 else 1),pk)
    cima=W*.62*np.sqrt(np.clip((1.02-t)/.20,0,1))*(t>.74);w=np.maximum(w,cima*sm(.74,.86,t)*np.clip((1-t)/.16,0,1)**.7);w=np.maximum(w,(7+5*(1-t))*(t<.985))
    M=np.zeros((N,N),np.float32);M[s]=np.clip(w-d+.5,0,1);M=netta(M,2.6)*(1-np.clip(YY-riga(-8),0,1)*sm(134,122,np.abs(XX-600)));U=np.zeros((N,N),np.float32);U[s]=d/np.maximum(w,1);T=np.zeros((N,N),np.float32);T[s]=te;t2=np.zeros((N,N),np.float32);t2[s]=t;D_=np.zeros((N,N),np.float32);D_[s]=d;Z=np.zeros((N,N),np.float32);Z[s]=z;Pk=np.ones((N,N),np.float32)*999;Pk[s]=np.maximum(pk,14)
    ve=np.exp(-((np.sin((T*lobi+np.where(Z<0,fa[0],fa[1])-.12)*np.pi))/.15)**2)*sm(4,12,D_);H=gonfia(M,26,700,4)+16*np.exp(-(D_/8)**2)-9*np.exp(-((D_-13)/5)**2)-3*ve+2*np.sin(T*lobi*6.283*2+Z)*sm(8,30,D_)+rm_(16,seme+3)*1.6-20*sm(0,W,D_)*(Z>0)
    p=fondi(VERDE,('#7c9444','#2f4622','#0b140c'),np.clip(rm_(40,seme+4)*.35+.35,0,1));p=fondi(p,('#b8605a','#6a1e30','#220816'),ve*.62);p=fondi(p,('#f0a09a','#9c3f54','#33102a'),np.exp(-(D_/9)**2)*sm(1.,.55,t2)*.92)
    xx_=np.where(t2<.90,D_/Pk,0)*M+rn(9,seme)*.03;gn=np.exp(-((xx_-.585)/.060)**2);H=H+7*gn;p=fondi(p,GEN,np.clip(sfoca(gn.astype(np.float32),1.5)*1.05,0,1));pu=sfoca(sm(.635,.675,xx_).astype(np.float32),.8);p=fondi(p,('#5a1226','#30081a','#10030c'),np.exp(-((xx_-.655)/.022)**2)*.85);H=H+6*pu;p=fondi(p,('#fff4d4','#d2b984','#523440'),pu)   # le punte dei lobi diventano avorio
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
def _un(q):fuori,(t,B,p,g,sz,che,sd,buio)=q;a,m=dente(t,B,p,g,sz,che,sd,_H if fuori else None,buio=buio,carne=_C if fuori else None,w_=(3.4 if FASE>3 else 2.6) if 700<=sd<1000 else 4.6);return a,m.astype(np.float32)
def fg(P,W,l,*a):   # la stessa foglia, piu' giovane
    return [(600+(x-600)*KF,862+(y-862)*KF) for x,y in P],W*KF**.8,l if KF>.8 else l-1,*a
def colate():   # la saliva che scende dal labbro di sotto
    x0,y0,a_,b_,_,_=GOLA()[2];k=RG/168;return bava([(x0+.20*a_,y0+.90*b_),(x0+.23*a_,y0+b_+20*k),(x0+.20*a_,y0+b_+52*k),(x0+.22*a_,y0+b_+88*k)],goc(30*k,7*k,10*k,.40))+(bava([(x0-.30*a_,y0+.92*b_),(x0-.29*a_,y0+b_+16*k),(x0-.31*a_,y0+b_+44*k)],goc(22*k,5*k,7*k,.40)) if FASE>3 else '')
TAGLIO=lambda:CY+2.02*RG-.24*(XX-CX-33)   # dove passa il coltello: di sbieco, e non e' dritto
def reciso(ms):   # la bocca del gambo tagliato: orlo di carne, buco scuro, una goccia
    x,y=CX+33,CY+2.02*RG-1;c,q=math.cos(-.236),math.sin(-.236);X,Y=(XX-x)*c+(YY-y)*q,-(XX-x)*q+(YY-y)*c;d=np.hypot(X/(ms[int(y)-6].sum()*.52),Y/13)+rm_(9,77)*.04;m=np.clip((1-d)*14+.5,0,1);H=8*np.exp(-((d-.80)/.16)**2)-20*sm(.66,.30,d);p=fondi(('#ff9c98','#b8404e','#480a1c'),('#5c1020','#24050e','#080204'),sm(.70,.46,d))
    return pezzo(H,m,p,78,6,None,q=2,base=.44,forza=.55,bagno=.9,luc=22)+bava([(x-11,y+7),(x-11,y+30),(x-13,y+62)],goc(15,5,10,.35),.97,0,('#ff8a80','#a81c30','#38040f'))
def intera():
    T=assegna();Hs,ms,ts,An=gambo_h();Hg,Mg,Bu,Co=gengiva(T);prof=lambda p,k=1.:(CX+p[0]*RG*k,CY+p[1]*RG*k,p[2]*RG*k);M=np.zeros((N,N),np.float32);Md=M*0;dietro=fauci='';davanti=[];LL=nor(LU)
    ms=ms*(np.clip(TAGLIO()-YY,0,1) if SOLO else np.clip(860-YY,0,1));Hs=np.where(ms>0,Hs,-1e3);mg=np.maximum(Mg,ms);H=np.where(Hg<-500,Hs,np.where(Hs<-500,Hg,somma(Hg,Hs,30*LG)));H=np.where(mg>.5,sfoca(riempi(H,mg,3),3),-1e3)
    H,go,lab=scava(H,mg) if APE else (H,np.full((N,N),9.,np.float32),np.zeros((N,N),np.float32));cu=0
    if not APE:   # labbra serrate, angoli in giu'
        BO=[(CX+x*RG,CY+y*RG) for x,y in((-.60,.40),(-.40,.22),(-.12,.15),(.16,.20),(.40,.27),(.56,.46))];q,d,t,z=lin(BO,RG*.5);D_=np.full((N,N),99.,np.float32);D_[q]=d/RG;pu_=np.zeros((N,N),np.float32);pu_[q]=punta(t,.12,.12);cu=np.exp(-(D_/.030)**2)*pu_;lab=np.exp(-((D_-.105)/.06)**2)*pu_;H=np.where(mg>.5,H+.055*RG*lab-.15*RG*cu,-1e3)
    oro_=next((q[1] for q in T if q[3] in('oro','attesa')),None);LV=[];scelti={}
    if FASE>3:
        for q,d in(('piombo',(-.72,.30,.62)),('carie',(-.16,-.62,.76))):scelti[max((q_ for q_ in T if q_[2]=='m' and not q_[3]),key=lambda q_:q_[1]@nor(d))[0]]=q
    for i,p,t,che,g,sz in sorted(T,key=lambda q:q[1][2]):
        if che=='attesa':LV.append(('f',('z',prof(p,.66),p,g,50,'oro',100+i,.10)))   # la punta che sta per uscire
        if che in('buco','attesa') or p[2]<-.62:continue
        che=scelti.get(i,che);fuori=p[2]>-.04;LV.append(('f' if fuori else 'd',(t,prof(p,.965-.16*(1-CRE)),p,g,sz,che,100+i,float(.12*sm(.25,-.6,p[2])+.24*sm(.45,-.75,float(p@LL))))))
    if APE:ZG=zanne_gola(H);H=colletti(H,mg,ZG);LV=ZG+LV
    else:
        R=random.Random(4)
        for x,y,v,z in((-.36,.21,1,.17),(-.17,.17,1,.24),(.05,.20,-1,.15),(.21,.20,1,.21),(.40,.29,-1,.13)):LV.append(('0',('z',(CX+x*RG,CY+(y-.03*v)*RG,.93*RG),nor((R.uniform(-.12,.12),v*.80,.62)),R.uniform(-.4,.4),z*RG,'',800+len(LV),.02)))
    global _H,_C;_H,_C=H,Mg*.9
    with mp.get_context('fork').Pool(int(os.environ.get('MANI',3))) as P_:R_=P_.map(_un,LV,chunksize=4)
    for (dove,q),(a,m) in zip(LV,R_):
        if dove=='f':davanti.append((q[2][2],a));M=np.maximum(M,m)
        elif dove=='d':dietro+=a;M=np.maximum(M,m);Md=np.maximum(Md,m)
        else:fauci+=a
    # gengiva e trachea: una pelle sola
    ven=0;G_=GAMBO;ii=lambda k,dx:(G_[k][0]+dx*LG,G_[k][1])
    for P_,w in(([ii(0,-20),ii(1,-14),*[ii(k,-10) for k in range(2,len(G_)-1)]],5),([ii(0,28),ii(1,18),*[ii(k,14) for k in range(2,len(G_)-1)]],4)):q,d,t,z=lin(P_,20);a=np.zeros((N,N),np.float32);a[q]=np.exp(-(d/w)**2)*punta(t,.1,.2);ven=np.maximum(ven,a)
    if APE:   # vene gonfie sulla palla, partono dal labbro
        R=random.Random(31);x0,y0,a_,b_,_,_=GOLA()[2]
        for i in range(9):
            f=i*.70+R.uniform(-.2,.2);cu_=R.choice((-1,1))*R.uniform(.05,.13);Q=[(x0+math.cos(f+k*cu_+.05*(k%2))*(a_+(RG*.95-a_)*k/4.6),y0+math.sin(f+k*cu_+.05*(k%2))*(b_+(RG*.90-b_)*k/4.6)) for k in range(5)];q,d,t,z=lin(Q,20);a=np.zeros((N,N),np.float32);a[q]=np.exp(-(d/(4.6*RG/168))**2)*punta(t,.05,.5);ven=np.maximum(ven,a*(Mg[...]>.5))
    tt=ts*(Mg<.5);H=np.where(mg>.5,H+ven*7+rm_(7,31)*1.1+rm_(3,35)*.75*sm(1.,1.2,go)+rm_(22,32)*2.2,-1e3);p=fondi(GEN,('#b4788c','#5c2a4a','#1c0820'),np.clip(rm_(34,33)*.55+.30,0,1));p=fondi(p,SANG,Co*.62*(1-sm(1.3,1.,go)));p=fondi(p,('#f6c8b0','#b05e66','#3c0e28'),An*.80);p=fondi(p,('#a43446','#560f24','#1a0412'),np.clip(1-An*2.2,0,1)*sm(.04,.12,tt)*sm(.66,.46,tt)*.72)
    p=fondi(p,('#74406e','#34123a','#12051a'),ven*.85);p=fondi(p,('#6a1830','#2a0618','#0c0208'),np.exp(-((An-.10)/.09)**2)*sm(.05,.12,tt)*sm(.62,.46,tt)*.75);p=fondi(p,('#ff9a90','#b43048','#40081e'),lab*.75);p=fondi(p,('#c03c48','#560c20','#0e0208'),sm(1.06,.88,go));p=fondi(p,('#4c0814','#18030c','#040103'),np.maximum(sm(.60,.20,go),np.clip(cu*1.3,0,1)));p=fondi(p,('#5a1026','#2a0614','#0a0208'),np.clip(Bu*1.25,0,1));p=fondi(p,VERDE,np.clip(sm(.48,.74,tt+rm_(20,34)*.05),0,1))
    sc=.12*sm(CY+.24*RG,CY+1.04*RG,YY)*sm(CY+1.55*RG,CY+1.2*RG,YY);buio_=np.clip(Bu*2.2,0,1);Md=np.clip(sfoca(Md,2)*2.2-.6,0,1)*(YY<CY+RG);gg=tinta_('#3c0820',contorno_k(mg,2.2,43)*Md)+pezzo(H,mg,p,41,9,None,1-.95*Md,q=3,base=.38,forza=.64,bagno=.85*(1-buio_)*(1-sm(.62,.25,go)),luc=30,viola=.20,cavo=.045,scuro=sc+.30*Bu+.46*sm(.86,.12,go)+.2*cu);M=np.maximum(M,mg)
    if SOLO:s=reciso(ms)+fauci+''.join(a for _,a in sorted(davanti,key=lambda q:q[0]))+fili()+colate();M=np.maximum(M,sm(.34,.46,sfoca(M,11))*(np.hypot(XX-CX,YY-CY)<RG*1.44));return tinta_(INK,contorno_k(M,17,61))+dietro+gg+s
    # foglie: dietro, ai lati, davanti; cadono sull'orlo del vaso
    F1=[([(580,850),(524,770),(430,700),(330,672)],78,5,51,.16),([(624,850),(690,762),(790,696),(884,684)],80,5,52,.18)];F2=[([(566,862),(480,806),(356,794),(236,852),(168,952)],86,6,53,.02),([(640,862),(726,804),(852,794),(968,860),(1032,964)],88,6,54,.06)];F3=[([(506,862),(464,856),(428,892),(402,966),(398,1050)],58,5,55,.02),([(698,862),(740,856),(776,892),(802,968),(804,1046)],58,5,56,.07)];L_=[]
    for G in([fg(*q) for q in F1] if FASE>2 else [],[fg(*q) for q in F2],F3 if FASE>2 else []):
        a='';m3=np.zeros((N,N),np.float32)
        for q in G:h,m=foglia(*q,pw=7);a+=h;M=np.maximum(M,m);m3=np.maximum(m3,m)
        L_.append(a)
    s=fauci+''.join(a for _,a in sorted(davanti,key=lambda q:q[0]))
    if APE:
        s+=fili()+colate()
    if FASE==5:px,py=CX+oro_[0]*RG*1.62,CY+oro_[1]*RG*1.62;s+=scintilla(px-6,py+14,30)
    if FASE==4:px,py=CX+oro_[0]*RG*.98,CY+oro_[1]*RG*.98;s+=scintilla(px+8,py-10,19)
    M=np.maximum(M,sm(.34,.46,sfoca(M,11))*(np.hypot(XX-CX,YY-CY)<RG*(1.02+.42*CRE)))   # niente schegge di luce tra un dente e l'altro
    return cornice(M,L_[0]+dietro+L_[1]+gg+s+L_[2],m3)+(''.join(soffia(*q) for q in((938,322,16,1.,71,'m'),(1100,172,-9,.70,72,'z'))) if FASE==5 else '')
def germoglio():   # la prima zanna buca la terra; la gengiva la segue, due foglie ai lati
    H,m,t,_=tubo_h([(588,812),(600,830),(606,880)],lambda t:112+60*t+9*math.sin(t*5+1),.72);m=netta(m)*np.clip(862-YY,0,1);den=[('z',(592,830,2),nor((.05,-.92,.40)),.2,78,'',411,0.),('z',(650,846,2),nor((.34,-.86,.42)),-.3,40,'',412,.03),('i',(540,850,0),nor((-.36,-.84,.42)),.1,38,'nero',413,.05)]
    fuori=[(q[1][0]+q[2][0]*q[4]*.46,q[1][1]+q[2][1]*q[4]*.46,q[4]) for q in den]
    for x,y,z in fuori:H=H+z*.17*np.exp(-((np.hypot(XX-x,(YY-y)*1.5)-z*.45)/(z*.17))**2)*sm(-.5*z,.1*z,YY-y)
    H=np.where(m>.5,sfoca(riempi(H,m,3),2.4)+rm_(7,31)*1.1+rm_(3,35)*.7,-1e3);p=fondi(GEN,('#b4788c','#5c2a4a','#1c0820'),np.clip(rm_(34,33)*.55+.25,0,1));ca=np.zeros((N,N),np.float32)
    for x,y,z in fuori:ca=np.maximum(ca,np.exp(-((np.hypot(XX-x,(YY-y)*1.5)-z*.40)/(z*.20))**2))
    p=fondi(p,SANG,ca*.8);s=pezzo(H,m,p,41,8,None,q=3,base=.40,forza=.64,bagno=.85,luc=30,viola=.2,cavo=.045,scuro=.14*sm(820,862,YY));M=m;a=''
    for q in([(566,856),(520,806),(456,770),(384,776),(330,812)],52,4,61,.03),([(638,856),(694,800),(760,772),(828,790),(872,836)],50,4,62,.06):h,k=foglia(*q,pw=6);a+=h;M=np.maximum(M,k)
    for t_,B,D,g,z,che,sd,bu in den[::-1]:h,k=dente(t_,B,D,g,z,che,sd,H,buio=bu,carne=m*.9);s+=h;M=np.maximum(M,k)
    return cornice(M,a+s,np.zeros((N,N),np.float32))
def cornice(M,s,m3):zo,_=zolla(m3);terra=np.clip(YY-riga(-8),0,1)*np.clip(riga(60)-YY,0,1)*sm(196,180,np.abs(XX-600))*(1-sfoca(m3,7));return tinta_(INK,contorno_k(M,12,61)*(1-terra))+s+zo
# ═══ IL SEME: un molare caduto che ha messo il germoglio. IL DENTE D'ORO: quello che vola via quando lo raccogli
def nudo(tipo,B,D,giro,s,rad,ap):   # un dente grande, con le sue radici
    RAD_[:]=[rad,ap];H,m,P=scolpisci(tipo,B,D,giro,s);RAD_[:]=[1.5,0.];m=np.clip((sfoca(m,3)-.5)*3+.5,0,1);return sfoca(riempi(np.where(m>.3,H,-1e3),np.clip(m*2,0,1),3),4),m,P
def seme():
    B=(588,640,0);s=420;H,m,(u,v,w)=nudo('m',B,(.10,-.90,.42),.42,s,1.02,.80);n1,n2,n3=rm_(60,811),rm_(16,812),rm_(5,813)
    CR=[([(606,236),(600,300),(616,362),(586,430),(606,500),(580,566),(592,612)],44),([(616,362),(676,396),(706,452),(748,474)],13),([(586,430),(534,460),(512,518),(474,540)],12),([(606,506),(640,540),(646,584)],7)];ck=np.zeros((N,N),np.float32);lab=np.zeros((N,N),np.float32)
    for P,g in CR:   # la crepa: larga dove spinge il germoglio, poi si perde
        q,d,t,z=lin(P,60);r=g*np.clip(1-t,0,1)**(1.15 if g>40 else .62)*(1+.26*rm_(8,int(g)+820)[q])+.8;ck[q]=np.maximum(ck[q],np.clip(r-d+.5,0,1)*sm(1,.93,t));lab[q]=np.maximum(lab[q],np.exp(-((d-r-7)/7)**2)*sm(.97,.62,t)*sm(0,.12,t))
    lab=sfoca(lab,1.6)*(1-ck);H=H+n2*2.2+n3*.8-44*sfoca(ck,4)+9*lab-3*np.exp(-((np.sin(w*34+n1*.8))/.20)**2)*sm(.62,.40,w)*sm(.02,.12,w)*.5
    p=fondi(AV,('#f6e2ae','#c4a468','#4c2f3a'),np.clip(.24+n1*.22,0,1));p=fondi(p,GIA,np.clip(sm(.50,.0,w+n2*.05)*.86,0,1));p=fondi(p,RAD,sm(.07,-.16,w+n2*.04));p=fondi(p,('#9a6238','#54301e','#1c0c12'),sm(-.28,-1.0,w+n1*.10)*.55)
    so=np.exp(-((u+.03*np.sin(v*14))/.030)**2)+np.exp(-((v+.03*np.sin(u*13))/.030)**2);p=fondi(p,('#8a5a36','#4a2a20','#160a10'),np.clip(so*.80*sm(.58,.74,w)*sm(.40,.28,np.maximum(abs(u),abs(v))),0,1));ro=np.exp(-((w-.03+n2*.05)/.085)**2);p=fondi(p,SANG,np.clip(ro*(.62+n1*.4),0,1));co=sfoca(sm(.0,.9,np.sin(u*24+n1*2.2+n2*.5+1))*sm(-.98,-.02,w+n1*.16)*sm(.08,-.10,w),3);p=fondi(p,('#d2404a','#7a1020','#22040e'),np.clip(co*.85,0,1))   # il sangue scende lungo le radici
    p=fondi(p,('#ffd9b0','#c87a5e','#54202a'),np.clip(lab*.55*(ck<.5),0,1));p=fondi(p,('#c03c50','#48081a','#0c0206'),sfoca(ck,.8))
    C=luci(riempi(H,m,4),p,base=.38,forza=.64,cavo=.040,bagno=.62,luc=28,viola=.26);lx=np.clip((np.roll(1-m,-30,1)+np.roll(1-m,-30,0))*.5,0,1);lx=sfoca(lx,14);ta=sm(.10,.30,lx)*sm(.55,.95,np.sin(w*62+u*3+n1*.8))*sm(-1.0,-.7,w);C=C*(1-ta[...,None]*.42)
    k=(1-sm(.58,.97,sfoca(m,4)))[...,None];C=C*(1-k)+esa(INK)*k;D=immagine(C,np.clip(sfoca(m,1)*1.25-.12,0,1));M=m;a=''
    for q in([(606,296),(566,214),(486,150),(384,140),(296,206)],92,4,831,.0),([(614,296),(664,204),(744,136),(840,126),(926,186)],96,4,832,.0):h,k=foglia(*q,pw=13);a+=h;M=np.maximum(M,k)
    # il germoglio: carne in basso, verde appena vede la luce
    Hg,g,t,S=tubo_h([(596,470),(600,410),(612,350),(604,296),(612,240)],lambda t:(50-8*t)*(1+.05*math.sin(t*20)),1.);g=netta(g);den_=sfoca(np.clip(ck*1.0,0,1),1.2)*(YY>250)+(YY<=250);sp_=np.clip(np.maximum(den_,sm(292,262,YY)),0,1);g=g*sp_;an=(.5+.5*np.cos(t*46+.4*np.sin(t*9)))*sm(.75,.35,t);bo,z=[],0
    Hb,b,tb,_=tubo_h([(612,262),(616,226),(612,186)],lambda t:66*math.sin(math.pi*min(1,.30+.62*t))**.8+4,1.);b=netta(b)
    p=fondi(GEN,VERDE,sm(.30,.72,t+n2*.06));p=fondi(p,('#f6c8b0','#b05e66','#3c0e28'),an*.6);ger=pezzo(Hg+an*5,g,p,833,12,(8,12,9,.6),dove=sm(300,270,YY),q=3,base=.42,forza=.62,bagno=.9,luc=26,scuro=.62*sm(330,440,YY))
    pb=fondi(VERDE,GEN,sm(.35,.80,tb+n2*.05));pb=fondi(pb,('#fff4d4','#d2b984','#523440'),sm(.86,.96,tb));boc=pezzo(Hb+3*np.sin(np.arctan2(XX-612,60)*9),b,pb,834,12,(6,10,8,.6),q=3,base=.42,forza=.62,bagno=.8,luc=26);M=np.maximum(M,np.maximum(g*(YY<330),b))
    y0=int(np.where(m[:,300:560].max(1)>.5)[0].max());x0=300+int(np.argmax(m[y0-4,300:560]));gc=bava([(x0+2,y0-26),(x0+1,y0+10),(x0+1,y0+52)],goc(16,9,23,.30),.97,1,('#ff8a80','#a81c30','#38040f'))
    return tinta_(INK,contorno_k(M,17,835))+a+D+ger+boc+gc
def dorato():
    B=(540,640,0);s=310;H,m,(u,v,w)=nudo('z',B,(.40,-.86,.32),.3,s,1.30,.30);n1,n2=rm_(60,841),rm_(16,842);H=H+n1*3+n2*.5+rm_(5,844)*2.0*sm(.05,-.1,w);p=fondi(OROP,('#ffe07a','#b8701a','#3c1808'),np.clip(n1*.3+.25+.4*sm(.3,0,w),0,1));p=fondi(p,('#fff2b0','#8a4c10','#2a1006'),np.exp(-((u+.10+.05*np.sin(w*3))/.05)**2)*sm(.1,.4,w)*sm(1.6,1.2,w)*.75);p=fondi(p,('#ecd0a4','#9c6a44','#32161e'),sm(.03,-.09,w+n2*.05));vi=sfoca(sm(.1,.95,np.sin(u*26+n1*2+n2*.6)),2.5);p=fondi(p,SANG,np.clip(sm(.02,-.10,w+n2*.04)*(.30+.62*vi)*sm(-1.3,-.4,w+n1*.2)+np.exp(-((w+.07+n2*.05)/.09)**2)*.7,0,1));p=fondi(p,('#8a4a10','#4a2008','#160804'),np.exp(-((w-.03+n2*.02)/.022)**2)*.7)
    C=luci(riempi(H,m,4),p,base=.29,forza=.86,bagno=1.,luc=13,viola=.28,cavo=.055);k=(1-sm(.58,.97,sfoca(m,4)))[...,None];C=C*(1-k)+esa(INK)*k
    return tinta_(INK,contorno_k(m,20,843))+immagine(C,np.clip(sfoca(m,1)*1.25-.12,0,1))+(lambda y0:(lambda x0:bava([(x0+6,y0-30),(x0+1,y0+10),(x0+1,y0+60)],goc(18,10,25,.30),.97,1,('#ff8a80','#a81c30','#38040f')))(int(np.argmax(m[y0-4]>.5))))(int(np.where(m.max(1)>.5)[0].max()))+scintilla(690,330,100)
SOLI={'fiore-dente':intera,'seme-dente':seme,'dente-oro':dorato}
def una(n):
    global SOLO
    random.seed(1717);k=n[-1];SOLO=n=='fiore-dente';eta(4 if SOLO else int(k) if k.isdigit() else 5);_n[0]=(150000+list(SOLI).index(n)*4000) if n in SOLI else 170000+FASE*2000;scrivi(n,SOLI[n]() if n in SOLI else germoglio() if FASE==1 else intera())
if __name__=='__main__':una(sys.argv[1] if len(sys.argv)>1 else 'pianta-dente')
