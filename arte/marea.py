# Il Fior di Marea (Luna Storta): laggiu' e' la Luna che tira su il mare; qui il mare non c'e', e la Terra tira su lui. Il viso di pietra gli scivola verso l'alto: sotto e' fango secco spaccato, sopra e' gia' onda.
# Le lacrime salgono. I petali sono creste di polvere che stanno per rompersi, tutte verso la Terra. Il vaso e' una scialuppa arenata, e nella polvere che ha dentro qualcosa nuota. python3 marea.py -> strati/marea.svg
import sys
from crateria import *
import luna_pezzi,muschio
nero=muschio.nero;LETT=luna_pezzi.LET
LETT.update({'Q':[[(.5,0),(.08,.24),(.06,.72),(.46,1),(.86,.74),(.88,.24),(.5,0)],[(.56,.70),(1.0,1.10)]],'U':[[(.04,0),(.02,.62),(.24,.98),(.70,.98),(.92,.62),(.92,0)]]})
MARE=('#cfdcdc','#5e7c8a','#131a34');FONDO=('#93aab4','#3c5064','#0c1028');SPUMA=('#f6f1e2','#a9a6b6','#3a3352');SECCO=('#dcd4c4','#8e8378','#2b2030');ALLU=('#dfe3ee','#7d8098','#1d1a33');RUGGI=('#cc7a40','#7e341a','#260c10');LABB=('#a890a4','#584058','#1c0e20');VIOLA=('#b4a8d8','#544878','#160e2a');DENTI=('#f0e4c4','#a89670','#42302c');VERNI=('#d68a66','#94423a','#2c0f1e');CORDA=('#e4d2a8','#94784e','#30202a');KELP=('#aab070','#565c34','#171a1e');POL=('#b4b6c6','#686a84','#1d1b36')
VI=.25*esa('#5a4ab0')
def scur(C,b,t=.80):return C*(1-np.clip(b,0,t)[...,None]*(1-VI))
def ga_(x,y,a,b,e=1.):return np.exp(-(((XX-x)/a)**2+((YY-y)/b)**2)**e)
def grana_(seme,k=1.):return (rm_(9,seme)*1.3+rm_(3.4,seme+1)*1.1+rm_(1.6,seme+2)*.6)*k
# ═══ LA MAREA: il viso e' disegnato dritto, poi viene tirato. Tutto (contorni, rilievo, china) passa da qui
_ky=np.array([-300,120,200,280,340,396,440,494,540,625,711,900.]);_kv=np.array([-560,-40,64,166,252,344,420,498,560,666,772,1000.])
_ty=np.arange(-300,901.);_tv=np.interp(_ty,_ky,_kv);_tv=np.convolve(np.pad(_tv,40,mode='reflect',reflect_type='odd'),np.exp(-(np.arange(-40,41)/18.)**2)/np.exp(-(np.arange(-40,41)/18.)**2).sum(),'valid')
_ax=lambda y:np.interp(y,[60,200,300,396,494,625,711],[-104,-58,-26,-8,0,8,2])+5*np.sin(np.asarray(y)*.034)
_su=lambda x,y:44*sm(700,430,np.asarray(x,float))*sm(730,540,np.asarray(y,float))
CXV=612;KX=.93
def tira(p):x,y=p;return (float(CXV+(x-596)*KX+_ax(y)),float(np.interp(y,_ty,_tv)-_su(x,y)))
def _dritto():
    x=(XX-CXV)/KX+596;y=np.interp(YY,_tv,_ty)
    for _ in range(14):y=np.interp(YY+_su(x,y),_tv,_ty);x=(XX-CXV-_ax(y))/KX+596
    return x.astype(np.float32),y.astype(np.float32)
ORI={n:globals()[n] for n in('XX','YY','masc','brush','shape','clip','tubo_h','lin','solco','bozza')};_dr=None
def foglio():globals().update(ORI)
def viso():
    global _dr
    foglio()
    if _dr is None:_dr=_dritto()
    TT=lambda P:[tira(p) for p in P];O=ORI;Z=dict(XX=_dr[0],YY=_dr[1])
    Z['masc']=lambda P,z=3:O['masc'](TT(P),z);Z['brush']=lambda P,w,*q,**r:O['brush'](TT(P),w,*q,**r);Z['shape']=lambda P,*q,**r:O['shape'](TT(P),*q,**r);Z['clip']=lambda D,s:O['clip'](TT(D),s);Z['tubo_h']=lambda P,W,sch=1.,n=14:O['tubo_h'](TT(P),W,sch,n);Z['lin']=lambda P,pad,n=14,liscia=True:O['lin'](TT(P),pad,n,liscia);Z['solco']=lambda H,P,*q,**r:O['solco'](H,TT(P),*q,**r)
    def bz(H,cx,cy,rx,ry,h,rot=0,e=2.):c,s=math.cos(math.radians(rot)),math.sin(math.radians(rot));x,y=XX-cx,YY-cy;u=(x*c+y*s)/rx,(-x*s+y*c)/ry;H+=h*np.exp(-(u[0]**2+u[1]**2)**(e/2))
    Z['bozza']=bz;globals().update(Z)
def off(P,W,t,u):C_=cr(P,False,14);a,b=at(C_,max(0,t-.01)),at(C_,min(1,t+.01));l=math.dist(a,b)+1e-6;c=at(C_,t);z=W(t)/2*u;return (c[0]-(b[1]-a[1])/l*z,c[1]+(b[0]-a[0])/l*z)
# ═══ LE ONDE: polvere che si alza e si piega verso la Terra. u=+1 e' il dorso, u=-1 la pancia
OND=(([(716,300),(800,238),(846,156),(824,82),(770,58),(724,84)],128),([(736,400),(846,356),(922,276),(926,190),(880,150),(832,168)],132),([(726,520),(850,500),(948,436),(976,350),(944,294),(896,300)],132),([(700,620),(820,634),(918,586),(960,506),(936,446),(892,446)],124),([(660,706),(764,744),(864,718),(916,650),(904,588),(864,578)],112),
 ([(520,440),(420,416),(336,356),(262,318),(204,340),(188,388)],122),([(520,560),(410,552),(310,496),(232,452),(172,472),(154,522)],124),([(536,672),(430,684),(326,640),(246,596),(190,614),(176,660)],112))
LARG=lambda w:(lambda t:w*float(np.interp(t,[0,.25,.5,.7,.86,.95,1],[.92,1.,.94,.72,.44,.24,.05])))
def schiuma(L,seme,drip=()):   # polvere che si stacca dalla cresta: grumi, non palline
    R=random.Random(seme);n1,n2=rm_(9,seme)*2.6,rm_(4,seme+1)*1.2;H=np.full((N,N),-1e3,np.float32);M=np.zeros((N,N),np.float32)
    for x,y,r in L:
        s=np.s_[max(0,int(y-r-9)):int(y+r+9),max(0,int(x-r-9)):int(x+r+9)];a=R.uniform(.8,1.2);d=np.hypot((ORI['XX'][s]-x)*a,(ORI['YY'][s]-y)/a)+n1[s]+n2[s];H[s]=np.maximum(H[s],np.where(d<r,np.sqrt(np.clip(r*r-d*d,0,None))*.9,-1e3));M[s]=np.maximum(M[s],np.clip(r-d+.5,0,1))
    for P,w in drip:Ht,mt,T,S=ORI['tubo_h'](P,lambda t:w*float(np.interp(t,[0,.55,.85,1],[1.,.55,.62,.12])),.9);H=np.maximum(H,Ht);M=np.maximum(M,mt)
    H=riempi(np.maximum(H,-8),M);H=sfoca(H,1.6)+rm_(5,seme+2)*1.2+rm_(2.4,seme+3)*.7;C=luci(H,fondi(SPUMA,MARE,np.clip(.10+.28*rm_(14,seme+4),0,.6)),base=.30,forza=.70,cavo=.075,seme=seme+5,viola=.25,bagno=.10,luc=18);s=posa(C,M,5.6,seme+6,(5,9,8,.62));k=''
    for x,y,r in L:   # la china: una virgola sotto ogni grumo, e qualche buco
        if R.random()<.45:continue
        g=R.uniform(.2,1.1);k+=ORI['brush']([(x+r*.80*math.cos(g+z),y+r*.80*math.sin(g+z)) for z in np.linspace(-.7,.9,5)],R.uniform(2.4,3.6),.3,.5,INK,.82)
        if R.random()<.45:k+=f'<circle cx="{x+R.uniform(-.3,.3)*r:.1f}" cy="{y+R.uniform(-.4,.2)*r:.1f}" r="{R.uniform(1.1,2.2):.1f}" fill="{INK}" opacity=".8"/>'
    return s+k
def cresta(P,W,seme,t0=.52,k=1.):   # dove si rompe
    R=random.Random(seme+50);L=[];t=t0
    while t<.985:
        r=k*float(np.interp(t,[t0,t0+.10,.80,.92,1],[3.4,9.5,14,12.5,9]))*R.uniform(.88,1.14);x,y=off(P,W,t,R.uniform(.84,1.0)-.34*float(np.interp(t,[t0,t0+.13],[1,0])));L.append((x,y,r))
        if t>t0+.10 and R.random()<.8:x,y=off(P,W,t+.006,R.uniform(.35,.66));L.append((x,y,r*R.uniform(.62,.82)))
        t+=.013
    a,b=off(P,W,.97,0),off(P,W,1,0);l=math.dist(a,b)+1e-6;dx,dy=(b[0]-a[0])/l,(b[1]-a[1])/l;D=[]
    for j,(u,e) in enumerate(((.9,24),(.1,32),(-1.2,20))):x,y=off(P,W,.965,u);D.append(([(x,y),(x+dx*e*k*.5-dy*3,y+dy*e*k*.5+dx*3),(x+dx*e*k*.86-dy*8,y+dy*e*k*.86+e*.18)],12*k))
    L.append((b[0],b[1],11*k));return L,D
def onda_(i):
    P,w=OND[i];W=LARG(w);se=3000+i*40;R=random.Random(se);H,m,T,S=tubo_h(P,W,.52,20);T=np.where(m>0,sfoca(T*(m>0),5)/np.maximum(sfoca((m>0)*1.,5),1e-3),T);H=np.maximum(H,0)
    H=H+5.0*np.sin(S*7.5+T*3.4+rm_(34,se)*1.3)*sm(.02,.2,T)*sm(1.,.8,T)+1.6*np.sin(S*19+rm_(20,se+1)*2)-13*sm(-.25,-.95,S)*sm(.25,.6,T)+rm_(16,se+2)*2.6+grana_(se+3,1.25)
    p=fondi(fondi(MARE,FONDO,np.clip(.35-.55*S+.3*rm_(30,se+6),0,1)),SASSO,np.clip(.26+.40*sm(.5,.05,T)+.30*rm_(40,se+7),0,.8));p=fondi(p,OLIVA,np.clip(.16+.34*rm_(52,se+8),0,.45));p=fondi(p,SPUMA,np.clip(.62*sm(.35,1.,S+rm_(9,se+8)*.22)*sm(.30,.75,T),0,.75));C=luci(H,p,base=.28,forza=.70,cavo=.045,seme=se+9,viola=.26,bagno=.10,luc=20)
    C=scur(C,.62*sm(.34,.02,T)+.46*sm(-.1,-.95,S)*sm(.15,.5,T)+.20*(i>4)*sm(.7,.2,T));s=posa(C,m,8.2,se+10,(9,15,14,.66));k='';q=[off(P,W,t,1) for t in np.linspace(0,1,30)]+[off(P,W,t,-1) for t in np.linspace(1,0,30)]
    for u0 in(-.72,-.40,-.06,.26,.56):   # le righe dell'acqua, spezzate
        t=R.uniform(.12,.22)
        while t<.90:e=min(.95,t+R.uniform(.16,.36));z=[off(P,W,t+(e-t)*j/6,u0+.07*math.sin((t+(e-t)*j/6)*9+u0*5)) for j in range(7)];k+=brush(z,R.uniform(3.4,5.6),.3,.5,INK,.90);t=e+R.uniform(.02,.07)
    for j in range(34):t=.16+j*.0235;l=R.uniform(.16,.42);k+=brush([off(P,W,t,-1),off(P,W,t+.010,-1+l*.5),off(P,W,t+.024,-1+l)],3.4,.03,.9,INK,.86) if t<.94 else ''
    for j in range(22):t,u=R.uniform(.25,.85),R.uniform(-.5,.85);x,y=off(P,W,t,u);k+=f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{R.uniform(1.1,2.3):.1f}" fill="{INK}" opacity=".75"/>'
    return s+clip(q,k)+schiuma(*[(L:=cresta(P,W,se,.56,1.))[0],se+20,L[1]])
# ═══ LA TESTA: una pelle sola dal collo alla cresta
OCC=((500,396),(690,396))
SX=[(560,712),(514,694),(478,656),(454,606),(436,556),(412,508),(392,462),(398,416)];DX=[(818,334),(806,388),(818,436),(804,490),(780,540),(764,594),(738,646),(700,688),(648,710),(604,714)]
CIU=[(412,322),(398,286),(380,254),(352,230),(318,218),(286,222),(262,242),(246,274),(224,268),(210,236),(214,190),(240,142),(284,100),(344,68),(416,48),(500,40),(590,46),(668,72),(734,116),(778,168),(800,214)]   # la cresta: comincia dalla tempia sinistra, si arrotola e torna alla destra
def sagoma():return [tira(p) for p in SX]+CIU+[tira(p) for p in DX]
COL=([(600,726),(600,780),(603,850),(604,940)],lambda t:float(np.interp(t,[0,.3,.6,1],[150,146,168,214]))+4*math.sin(t*22))
FLU=([(772,206),(724,146),(640,104),(540,86),(430,92),(330,126),(268,180),(240,240)],[(752,246),(700,186),(616,146),(520,128),(424,134),(344,164),(300,196)],[(716,262),(664,214),(590,184),(508,168),(436,170),(388,192)],[(668,262),(618,234),(560,216),(500,208),(452,214)],[(788,222),(760,140),(690,82),(590,60),(480,58),(370,80),(280,126),(232,190)])   # la fronte: le rughe sono gia' acqua
NAS=([(556,500),(520,536),(490,584),(478,634)],8,20,9),([(632,500),(670,536),(700,584),(712,630)],8,20,-9)
PIEG=NAS+(([(564,436),(538,452),(500,458),(456,444)],7,16,-8),([(552,462),(516,480),(474,474)],5.4,12,-5),([(628,436),(654,452),(692,458),(734,444)],7,16,8),([(640,462),(676,480),(718,474)],5.4,12,5),
      ([(434,408),(416,402),(406,388)],5,11,-5),([(438,426),(420,430),(408,424)],4.6,10,-4),([(756,408),(776,402),(786,388)],5,11,5),([(752,426),(772,430),(784,424)],4.6,10,4),
      ([(578,336),(582,364),(574,390)],6,17,5),([(608,334),(606,362),(614,388)],6,17,-5),([(438,506),(448,560),(468,612),(474,660)],6,17,7),([(790,510),(772,566),(752,620)],6,16,-7),([(552,690),(594,698),(640,692)],6,12,5))
BALA=((586,812,12),(630,858,9))   # cirripedi: qui sono piccoli crateri con le coste
_f=None
def zolle(seme,passo,amb=.42):   # fango secco: distanza dalla spaccatura e altezza di ogni zolla
    R=np.random.default_rng(seme);x0,x1,y0,y1=400,840,560,940;PX=[];nx,ny=int((x1-x0)/passo)+2,int((y1-y0)/passo)+2
    for j in range(ny):
        for i in range(nx):PX.append((x0+(i+.5*(j%2))*passo+R.uniform(-amb,amb)*passo,y0+j*passo*.86+R.uniform(-amb,amb)*passo*.86))
    s=np.s_[y0:y1,x0:x1];gx=XX[s]+rm_(13,seme+1)[s]*3.4;gy=YY[s]+rm_(13,seme+2)[s]*3.4;d1=np.full(gx.shape,1e9);d2=d1.copy();k=np.zeros(gx.shape,int)
    for n,(a,b) in enumerate(PX):d=np.hypot(gx-a,gy-b);q=d<d1;d2=np.where(q,d1,np.minimum(d2,d));k=np.where(q,n,k);d1=np.where(q,d,d1)
    D=np.full((N,N),99.,np.float32);A=np.zeros((N,N),np.float32);D[s]=d2-d1;A[s]=R.uniform(-1,1,len(PX))[k];return D,A
def forma():
    global _f
    if _f is not None:return _f
    foglio();Q_=cr(sagoma(),True,5);md=masc(Q_);Hd=gonfia(md,118,2600);Hc,mc,T,S=tubo_h(COL[0],COL[1],.74,30);Hc=np.where(mc>0,np.maximum(Hc,-40)-9*np.abs(np.sin(S*6.2+rm_(40,3400)*.8+1.1))**6*sm(.1,.3,T),-1e3)
    viso();V=np.zeros((N,N),np.float32)
    for v,(x,y) in zip((1,-1),OCC):
        X=lambda a:a if v>0 else 1190-a
        bozza(V,X(498),340,76,18,36,-10*v,2.4);bozza(V,x,y,72,44,-54,0,2.6);bozza(V,x,y,58,36,24,0,2.6);bozza(V,X(440),474,46,34,34,-20*v);bozza(V,X(468),566,36,54,-34,14*v);bozza(V,X(404),392,20,34,-14);bozza(V,X(548),506,19,18,30,0,2.4)
    Hq,mq,tq,uq=tubo_h([(592,344),(588,410),(590,470),(593,534)],lambda t:42+56*min(1,t*1.35),1.);V+=np.where(mq>.01,np.clip(1-uq*uq,0,1)**1.6*(38+34*np.clip(tq*1.3,0,1))*sm(0,.26,tq)*sm(.98,.74,tq),0);bozza(V,592,494,36,29,54,0,2.4);bozza(V,594,622,112,60,14,0,3.);bozza(V,596,694,56,18,24,0,2.4)
    for q,w,h,l in PIEG:solco(V,q,w,h,l,.15,.25)
    V=sfoca(V,2.2);vf=sm(250,330,YY);foglio();fr=np.zeros((N,N),np.float32)
    for j,q in enumerate(FLU):solco(fr,q,7.5,20,8 if j%2 else -8,.10,.18)
    H=np.where(md>.02,Hd+V*(.15+.85*vf)+fr,-1e3).astype(np.float32);m=np.maximum(md,mc);H=somma(H,Hc,24);H=riempi(np.maximum(H,-60),m)
    # l'incavo del ricciolo e' piu' basso; il fango secco si spacca a placche
    H=H-22*np.exp(-(((XX-300)/70)**2+((YY-196)/34)**2));sc,al=zolle(3410,33);se=sm(640,770,YY+rm_(40,3412)*30)*m;b_=sm(1.,1.+7.*np.maximum(se,.05),sc);H=H+se*(-13*(1-b_)+3.4*al*b_+5*np.exp(-((sc-9)/5.)**2))
    for x,y,a in BALA:
        d=np.hypot(XX-x,(YY-y)*1.12);an=np.arctan2(YY-y,XX-x);r=d/a;H+=np.where(r<1.7,a*1.15*np.clip(1.7-r,0,1)*(1+.18*np.cos(an*7+x)),0)-a*1.9*np.clip(1-(r/.55)**2,0,1)
    acqua=sm(330,150,YY+rm_(46,3414)*26-.10*(XX-600));H=H+(rm_(26,3420)*3.2+rm_(9,3421)*2.*(1-.5*acqua)+rm_(3.2,3422)*1.15*(1-.6*acqua))*m;_f=(H,m,md,mc,S,se,b_,acqua);return _f
def corpo():
    H,m,md,mc,S,se,b_,acqua=forma();p=fondi(SASSO,OLIVA,np.clip(.34+.46*rm_(56,3430)+.20*sm(480,640,YY),0,1));p=fondi(p,VIOLA,np.clip(.16+.28*rm_(44,3431),0,.5));p=fondi(p,SECCO,np.clip(se*(.62+.3*rm_(24,3432)),0,.85));p=fondi(p,fondi(MARE,FONDO,np.clip(.24+.4*rm_(30,3433)+.3*sm(600,800,XX),0,1)),np.clip(acqua*.80,0,.80))
    viso();p=fondi(p,CARNE,np.clip(.50*sum(ga_(x,y+6,74,44) for x,y in OCC)+.42*ga_(592,508,40,24)+.36*ga_(594,626,120,60),0,.62));na=.28*ga_(584,452,12,46)+.24*ga_(585,488,19,13);gi=YY-708+((XX-600)/110)**2*26;bu=.62*sum(ga_(x,y-24,82,28,1.3) for x,y in OCC)+.40*sum(ga_(x,y+40,62,15,1.2) for x,y in OCC)+.42*sm(720,820,XX+rm_(20,3434)*8)*md*sm(260,330,YY)+.52*(ga_(468,574,38,58)+ga_(730,578,36,56))+.42*ga_(592,532,60,11)+.34*ga_(596,566,70,11)+.72*np.exp(-(np.maximum(0,gi)/34)**2)*mc*(1-md);foglio()
    C=luci(H,p,base=.295,forza=.70,cavo=.042,seme=3435,viola=.28,bagno=.08+.10*acqua,luc=18);C=C+(1-C)*na[...,None]*esa('#d8d4e4');bu=bu+.38*sm(.05,.95,S)*mc*(1-md)+.50*sm(836,892,YY)*mc+.35*se*(1-b_)+.50*np.exp(-(((XX-292)/64)**2+((YY-214)/26)**2))+.34*sm(700,810,XX)*sm(330,200,YY)
    C=C*(1-.0);return posa(scur(C,bu,.84),m,9.2,3436,(12,20,18,.66))
def segni():
    H,m,md,mc,S,se,b_,acqua=forma();s='';R=random.Random(5);k=''
    # l'acqua sulla fronte: righe lunghe, spezzate, con la luce accanto
    for j,q in enumerate(FLU):
        C_=cr(q,False);t=.02+.03*j
        while t<.94:e=min(.97,t+R.uniform(.20,.42));z=[at(C_,t+(e-t)*i/7) for i in range(8)];s+=brush(z,R.uniform(5.4,7.4) if j<3 else 5,.22,.45,INK,.93)+brush([(x-2.4,y-4.4) for x,y in z[1:6]],2.,.3,.6,'#eef2ee',.55);t=e+R.uniform(.015,.05)
        for i in range(15):t=.08+i*.058;a=at(C_,min(1,t));l=R.uniform(9,20);s+=brush([(a[0]+1,a[1]+2),(a[0]+l*.35,a[1]+l*.55),(a[0]+l*.35,a[1]+l)],3,.05,.9,INK,.80)
    # il fango: lungo le spaccature la china e' piu' nera
    s+=nero(np.clip((.55-b_)*2.6,0,1)*sm(.05,.5,se)*m*.95,INK)
    for x,y,a in BALA:
        s+=brush([(x+a*1.55*math.cos(g),y+a*1.38*math.sin(g)) for g in np.linspace(-.5,2.6,9)],3.6,.3,.3,INK,.9)+shape([(x+a*.50*math.cos(g)*(1+.12*math.cos(3*g)),y+a*.42*math.sin(g)) for g in np.linspace(0,6.283,10)[:-1]],'#0b0512')
        for j in range(7):g=j*.898+x;s+=brush([(x+a*.7*math.cos(g),y+a*.6*math.sin(g)),(x+a*1.4*math.cos(g),y+a*1.25*math.sin(g))],2.4,.1,.5,INK,.85)
    # il collo: pieghe tirate verso l'alto, e i segni della marea
    P,W=COL
    for u,e in((-.66,.62),(.62,.70)):q=[off(P,W,t,u+.05*math.sin(t*12+u*9)) for t in np.linspace(.24,e,8)];s+=brush(q,5.,.4,.5,INK,.85)
    for j in range(30):t=.20+j*.0225;l=R.uniform(.16,.40);s+=brush([off(P,W,t,-1),off(P,W,t+.01,-1+l*.5),off(P,W,t+.02,-1+l)],3.8,.03,.9,INK,.9)
    viso()
    for q,w,h,l in PIEG:s+=brush(q,w,.2,.45,INK,.95)
    s+=shape([(606,520),(620,510),(634,515),(626,526),(611,527)],'#0c050c')+shape([(580,521),(566,511),(553,516),(561,527),(576,527)],'#0c050c')+brush([(578,532),(593,539),(609,531)],5,.2,.2)+brush([(642,492),(652,507),(645,522),(632,529)],6,.2,.3)+brush([(542,494),(533,509),(540,524),(553,530)],6,.2,.35)+brush([(587,546),(584,560)],3.4,.1,.7)+brush([(604,546),(606,560)],3.4,.1,.7)+brush([(612,430),(620,454),(634,476)],4.6,.7,.2,INK,.9)
    for j in range(15):y=420+j*5.4;s+=brush([(628+j*.9,y),(617+j*1.,y+3),(608+j*.9,y+3)],2.8,.03,.9,INK,.75)
    dx=sorted((y,x) for x,y in DX);sx=sorted((y,x) for x,y in SX);yd,xd=[a for a,_ in dx],[a for _,a in dx];ys,xs=[a for a,_ in sx],[a for _,a in sx]
    for j in range(38):
        y=300+j*10;x=float(np.interp(y,yd,xd))-4;l=R.uniform(16,40)*(1 if j%3 else 1.3)
        if y<676:s+=brush([(x,y),(x-l*.5,y+3),(x-l,y+7)],4.4,.03,.9)
    for j in range(22):y=420+j*11.6;x=float(np.interp(y,ys,xs))+4;l=R.uniform(9,24);s+=brush([(x,y),(x+l*.5,y+3),(x+l,y+7)],3.6,.03,.9,INK,.85)
    for x0,v in((456,1),(742,-1)):
        for j in range(12):t=j/11;x,y=x0+v*18*t,536+90*t;l=22*R.uniform(.7,1.3);s+=brush([(x,y),(x+v*l*.5,y+l*.2),(x+v*l,y+l*.36)],3.4,.05,.85,INK,.85)
    s+=brush([(514,694),(548,708),(580,714),(612,714),(650,709),(692,692)],8.4,.14,.14,INK,.96);foglio();return s
# ═══ GLI OCCHI: tirati anche loro. Guardano chi li tira
IRI=('#e4f6e6','#5fa79c','#143240')
def occhio(i):
    (x,y),v=OCC[i],(1 if i==0 else -1);A=[(x+v*a,y+b) for a,b in((-57,10),(-42,-13),(-9,-26),(27,-23),(54,2),(36,19),(3,25),(-32,21))];D=cr(A,True,8);m=masc(D);ix,iy=x-11+(4 if i else 0),y-6;d=np.hypot(XX-ix,(YY-iy)*1.18);an=np.arctan2(YY-iy,XX-ix);r=np.hypot((XX-x)/62,(YY-y+1)/50);ri=21.
    H=np.sqrt(np.clip(1-r*r,0,1))*52+rm_(6,3500+i)*.7;p=fondi(('#f4ecdc','#b8a8a4','#48304a'),('#d0685c','#8c302e','#2a0a18'),np.clip(sm(28,62,d)*.80+.2*rm_(9,3502+i),0,1));fib=.5+.5*np.sin(an*23+rm_(9,3504)*3);p=fondi(p,IRI,sm(ri+1,ri-1,d));p=fondi(p,('#fff8d0','#d0b858','#5a4a20'),np.exp(-((d-9.5)/3.2)**2)*.75*(.5+.5*fib));p=fondi(p,('#1c3840','#0c1c28','#04080f'),np.exp(-((d-ri)/2.6)**2)*.85+.32*fib*sm(ri,ri-3,d)*sm(6,12,d));p=fondi(p,('#07050c',)*3,sm(7.8,6.8,d))
    C=luci(H,p,base=.46,forza=.48,cavo=0,seme=3506+i,bagno=.20,luc=30);om=sfoca(np.roll(1-m,13,0),8);C=C*(1-np.clip(om*1.2,0,.80))[...,None];s=immagine(C,m);R=random.Random(41+i);w=''
    for k in range(15):h=(k+R.uniform(0,1.))*.4189;z=R.uniform(-.24,.24);n_=R.uniform(3,14);w+=brush([(x+math.cos(h)*60,y+math.sin(h)*32),(ix+math.cos(h+z)*(ri+n_+14)+R.uniform(-3,3),iy+math.sin(h+z)*(ri+n_+8)),(ix+math.cos(h-z)*(ri+n_+5),iy+math.sin(h-z)*(ri+n_+2)),(ix+math.cos(h+z*.5)*(ri+n_),iy+math.sin(h+z*.5)*(ri+n_*.7))],R.uniform(1.8,2.8),.02,.8,'#a02a24',.85)
    gx,gy=tira((ix-6,iy-7));s+=clip(D,w+f'<ellipse cx="{gx:.1f}" cy="{gy:.1f}" rx="4.6" ry="6.6" fill="#fdfff8" opacity=".95"/>')
    P=A[:5];s+=brush(P,13.5,.10,.10)+brush(A[4:]+[A[0]],6.6,.15,.15)+brush([(a+1,b+5) for a,b in A[4:]+[A[0]]],4.2,.25,.25,'#d89084',.9)+brush([(x-v*56,y-9),(x-v*36,y-29),(x-v*4,y-40),(x+v*30,y-36),(x+v*58,y-12)],5.8,.2,.25)+brush([(x-v*44,y-30),(x-v*8,y-49),(x+v*30,y-46)],3.6,.3,.5,INK,.8)
    L=cr(P,False)
    for j in range(9):t=(j+.7)/9.4;a=at(L,t);s+=brush([(a[0],a[1]-4),(a[0]+v*(t-.5)*6-2,a[1]-9),(a[0]+v*(t-.5)*10-5,a[1]-14)],3.2,.05,.9,INK,.9)
    # il sopracciglio: peli lunghi, pettinati verso l'alto dalla marea
    B=cr([(x-v*78,y-30),(x-v*56,y-54),(x-v*16,y-67),(x+v*24,y-66),(x+v*56,y-50)],False)
    for j in range(46):t=j/45;a=at(B,t);l=R.uniform(9,17)*(.6+.8*math.sin(math.pi*min(1,t*.9+.1)));g=-1.57-.55+R.uniform(-.28,.28)-.25*v*(t-.5);q=[(a[0]+R.uniform(-2,2),a[1]+R.uniform(-1,5)),(a[0]+l*.5*math.cos(g+.3),a[1]+l*.5*math.sin(g+.3)),(a[0]+l*math.cos(g-.2),a[1]+l*math.sin(g-.2))];s+=brush(q,R.uniform(3.6,5.6),.05,.85,INK,.95)
    return s
def occhi():viso();s=occhio(0)+occhio(1);foglio();return s
# ═══ LA BOCCA: l'acqua che ha dentro sta attaccata al palato
def labbro(P,W,q,v):
    H,ml,tt,u=tubo_h(P,W,.85);H=np.maximum(H,0)+np.sin(tt*52+u*2.4+rm_(30,q+5)*4)*.9+rm_(7,q)*2.2+rm_(2.8,q+6)*.7;s=posa(luci(H,fondi(LABB,SASSO,np.clip(.60+.26*rm_(26,q+1),0,1)),base=.29,forza=.62,cavo=.05,seme=q+2,bagno=.14,luc=22,viola=.15),ml,5,q+1,(3,7,7,.55));C_=cr(P,False);R=random.Random(q)
    for g in(.08,.16,.25,.34,.43,.52,.61,.70,.79,.88):a=at(C_,g+R.uniform(-.015,.015));w=W(g)*.5;s+=brush([(a[0],a[1]-v*w*.7),(a[0]+R.uniform(-3,3),a[1]-v*w*.15),(a[0]+R.uniform(-3,3),a[1]+v*w*R.uniform(0,.6))],R.uniform(2.8,4.2),.06,.8,INK,.88)
    return s
def bocca():
    viso();BO=[(500,640),(520,606),(552,590),(594,584),(638,589),(670,606),(688,636),(674,660),(640,670),(594,673),(548,670),(516,658)];D=cr(BO,True,8);m=masc(D);R=random.Random(9);pelo=634+3.4*np.sin(XX*.085+1)+1.6*np.sin(XX*.21);ac=sm(1.6,-1.6,YY-pelo);C=rampa(('#5a2438','#240a1a','#0a030a'),np.clip(.42+.12*rm_(14,3600),0,1))
    A=rampa(MARE,np.clip(.40+.10*rm_(12,3601)+.16*np.sin(YY*.35+XX*.03+rm_(16,3602)*2)*.6-.20*sm(612,590,YY),0,1));C=C*(1-ac[...,None])+A*ac[...,None];C=C*(1-.74*np.clip(sfoca(np.roll(1-m,11,0),9)*1.3,0,1)[...,None]);s=immagine(C,m);t='';X=[506,530,556,582,608,634,660,684]
    for r_ in(1,0):
        for i in range(7):
            if (r_,i) in((0,4),(1,2)):continue
            a,b=X[i]+1.5+2*r_,X[i+1]-1.5+2*r_;q=(a+b)/2;ar=abs(q-594)/90;y0,y1=(574,(616,622,628,626,0,624,615)[i]+R.uniform(-2,2)) if not r_ else (684,(652,648,0,646,642,648,653)[i]+R.uniform(-2,2));y0+=(ar**2*14 if not r_ else -ar**2*8);k=1 if not r_ else -1;P=[(a,y0),(b,y0),(b+1,(y0+y1)/2),(b-3,y1-4*k),(q+R.uniform(-3,3),y1+1.5*k),(a+3,y1-4*k),(a-1,(y0+y1)/2)];mt=masc(cr(P,True,5))
            t+=posa(scur(luci(gonfia(mt,13,90)+rm_(4,3610+i)*.8,fondi(fondi(DENTI,('#b89058','#684628','#2a1414') if (i+r_)%3 else SASSO,np.clip(.34+.3*rm_(12,3611+i),0,1)),MARE,.34*(1-r_)),base=.35,forza=.60,seme=3612+i+9*r_,cavo=.03,bagno=.35,luc=26),(.50*sm(606,584,YY) if not r_ else .45*sm(654,674,YY))),mt,4.4,3613+i,(2,5,5,.6))
    # il pelo dell'acqua, a testa in giu', con le gocce che non cadono
    z=[(x,634+3.4*math.sin(x*.085+1)+1.6*math.sin(x*.21)) for x in np.linspace(500,690,24)];t+=brush([(x,y+1.6) for x,y in z],4,.05,.05,INK,.9)+brush([(x,y-1.4) for x,y in z],2.6,.05,.05,'#e8fff6',.95)
    for x,y,r in((622,612,4.6),(615,600,2.8),(629,622,2.4)):a=tira((x,y));t+=f'<circle cx="{a[0]:.1f}" cy="{a[1]:.1f}" r="{r}" fill="#9fdcd2" fill-opacity=".35" stroke="{INK}" stroke-width="1.8"/><circle cx="{a[0]-r*.3:.1f}" cy="{a[1]-r*.3:.1f}" r="{r*.3:.1f}" fill="#fff"/>'
    s+=clip(D,t+nero(np.clip(sfoca(1-m,7)*1.5-.35,0,.8)*m,'#0a0614'))
    s+=labbro([(492,638),(514,660),(552,677),(594,681),(640,677),(676,662),(696,634)],lambda t:9+13*math.sin(math.pi*t)**.8,3640,1)+labbro([(499,634),(514,606),(548,587),(583,580),(596,584),(609,580),(644,585),(676,602),(690,630)],lambda t:9+11*math.sin(math.pi*t)**.7,3650,-1);foglio();return s
# ═══ LE LACRIME: salgono
def lacrime():
    viso();s=''
    for i,(P,w) in enumerate((([(462,374),(452,344),(458,306),(446,270),(452,238)],13),([(734,374),(744,342),(733,302),(741,266)],12.5),([(539,366),(545,346),(541,330)],8.5),([(660,366),(655,348),(659,334)],7.5))):
        W=lambda t:w*(.26+.62*math.exp(-(t/.07)**2)+.10*math.cos(t*11)*(t<.8)+1.05*math.exp(-((t-.90)/.085)**2))*(1 if t<.9 else max(.1,math.sqrt(max(0,1-((t-.9)/.1)**2))));H,m,T,S=tubo_h(P,W,1.);d=1-np.clip(S*S,0,1);C=rampa(('#f0faf6','#8ab4ba','#1c3450'),np.clip(.40+.42*S*.6+.30*(1-d)+.2*sm(.8,1.,T),0,1));l=np.exp(-((S+.38)/.34)**2)*sm(.02,.2,T);C=C+(1-C)*(l*.62)[...,None];s+=ombra(m,3,5,4,.5)+contorno(m,3.0,3700+i)+immagine(C,m*.96);a=at(cr(P,False),.90);x,y=tira(a);s+=f'<ellipse cx="{x-w*.22:.1f}" cy="{y-w*.25:.1f}" rx="{w*.15:.1f}" ry="{w*.22:.1f}" fill="#fff"/>'
    for i,(x,y,r) in enumerate(((456,222,4.6),(449,208,2.8),(738,250,4.4),(744,238,2.6),(543,316,3.4),(657,322,3.))):   # gocce staccate, tonde, in fila verso l'alto
        a,b=tira((x,y));s+=f'<ellipse cx="{a:.1f}" cy="{b:.1f}" rx="{r:.1f}" ry="{r*1.25:.1f}" fill="#a4c8cc" stroke="{INK}" stroke-width="2.4"/><circle cx="{a-r*.3:.1f}" cy="{b-r*.4:.1f}" r="{r*.32:.1f}" fill="#fff"/>'
    foglio();return s
# ═══ LA CRESTA DELLA TESTA: dove si rompe
def ciuffo():
    R=random.Random(77);C_=cr(CIU,False,8);L=[]
    for t in np.linspace(.262,.585,50):
        a=at(C_,t);b=at(C_,min(1,t+.01));l=math.dist(a,b)+1e-6;n=(-(b[1]-a[1])/l,(b[0]-a[0])/l);k=float(np.interp(t,[.262,.31,.38,.46,.53,.585],[.95,1.25,1.3,1.1,.8,.5]));z=R.uniform(1,6)*k;L.append((a[0]+n[0]*z,a[1]+n[1]*z,k*R.uniform(10.5,13)))
        if R.random()<.6 and .30<t<.50:z=R.uniform(15,24)*k;L.append((a[0]+n[0]*z,a[1]+n[1]*z,k*R.uniform(7,10)))
    D=[([(250,266),(249,288),(240,308)],15),([(230,268),(225,292),(213,313)],17),([(212,248),(201,268),(187,281)],14)]
    return schiuma(L,3800,D)
def schegge():   # polvere gia' partita: sassolini che salgono
    s='';R=random.Random(88)
    for i,(x,y,r) in enumerate(((176,206,8),(150,176,5),(204,168,4.5),(716,18,6),(690,34,4),(1010,70,7),(1034,46,4.5),(1050,250,6),(108,440,6.5),(92,412,4),(120,610,5),(996,610,5))):
        n=R.randint(5,7);g0=R.uniform(0,6);P=[(x+r*R.uniform(.75,1.15)*math.cos(g0+6.283*j/n),y+r*R.uniform(.75,1.15)*math.sin(g0+6.283*j/n)) for j in range(n)];q=lambda P:'M'+'L'.join(f'{a:.1f} {b:.1f}' for a,b in P)+'Z';s+=f'<path d="{q(P)}" fill="#8f92aa" stroke="{INK}" stroke-width="{2.2+r*.18:.1f}" stroke-linejoin="round"/><path d="{q([P[-1],P[0],P[1],(x,y)] if False else [P[j] for j in range(n) if P[j][1]<y+1]+[(x,y)])}" fill="#dcdfe8" opacity=".85"/>'
    return s
# ═══ LE FOGLIE: alghe rimaste all'asciutto
ALG=(([(556,884),(492,824),(414,788),(330,780),(258,796),(196,780)],62,3900),([(652,884),(700,812),(772,768),(856,764),(926,794),(984,786)],58,3950))
def alga_(i):
    P,w,se=ALG[i];R=random.Random(se);v=1 if i else -1;W=lambda t:w*float(np.interp(t,[0,.12,.35,.62,.85,1],[.34,.62,1.,.94,.60,.06]))*(1+.10*math.sin(t*46+i*2)+.06*math.sin(t*83));H,m,T,S=tubo_h(P,W,.40,30);H=np.maximum(H,0)+7*np.sin(T*46+i*2+np.abs(S)*1.6)*np.abs(S)**1.4-10*np.exp(-(S/.10)**2)+6*np.exp(-((np.abs(S)-.24)/.10)**2)+rm_(9,se)*1.8+rm_(3,se+1)*.8;p=fondi(fondi(KELP,('#8fc0a0','#2f6a5a','#0c2028'),np.clip(.42+.5*rm_(40,se+2)-.3*T,0,1)),SECCO,np.clip(.7*sm(.55,1.,T+rm_(12,se+3)*.12)+.35*sm(.72,1.,np.abs(S)),0,.75));C=luci(H,p,base=.29,forza=.70,cavo=.045,seme=se+4,viola=.24,bagno=.14,luc=20)
    C=scur(C,.55*sm(.22,.0,T)+.30*sm(.1,1.,S*(1 if i else -1)));s=posa(C,m,7.6,se+5,(9,15,12,.66));k='';q=[off(P,W,t,1) for t in np.linspace(0,1,50)]+[off(P,W,t,-1) for t in np.linspace(1,0,50)];k+=brush([off(P,W,t,0) for t in np.linspace(.03,.95,12)],5.4,.1,.5,INK,.92)
    for j in range(40):t=.08+j*.0215;u=(-1)**j;l=R.uniform(.4,.8);k+=brush([off(P,W,t,u*.10),off(P,W,min(1,t+.02),u*l*.6),off(P,W,min(1,t+.05),u*l)],3.,.1,.8,INK,.82)
    for j in range(34):t=.06+j*.027;l=R.uniform(.12,.34);k+=brush([off(P,W,t,v*.99),off(P,W,t,v*(1-l))],3.2,.03,.9,INK,.85)
    for j in range(7):t=.2+j*.11;x,y=off(P,W,t,R.choice((-1,1))*R.uniform(.35,.65));a=R.uniform(3.5,6);k+=f'<ellipse cx="{x:.1f}" cy="{y:.1f}" rx="{a:.1f}" ry="{a*.8:.1f}" fill="#120a18" opacity=".85"/>'+brush([(x+a*math.cos(g),y+a*.8*math.sin(g)) for g in np.linspace(.3,2.6,5)],1.8,.3,.3,'#e4e8c0',.8)   # buchi secchi
    return s+clip(q,k)
# ═══ LA SCIALUPPA
BOR=[(226,832),(300,872),(400,899),(520,913),(640,914),(760,904),(850,886),(918,856)];DIE=[(226,832),(330,838),(460,844),(600,846),(740,844),(850,846),(918,856)]
SCA=[(918,856),(914,910),(902,976),(880,1042),(848,1090),(792,1123),(700,1134),(560,1135),(446,1121),(356,1070),(294,994),(250,906),(226,832)]
yb=lambda x:np.interp(x,[p[0] for p in cr(BOR,False)],[p[1] for p in cr(BOR,False)])
_kc=sorted((x,y) for x,y in cr(SCA,False) if y>860 or x<240);_kx=np.array([p[0] for p in _kc]);_kk=np.array([p[1] for p in _kc])
yk=lambda x:np.interp(x,_kx[_kx<=884],_kk[_kx<=884])
NF=4.4   # i corsi del fasciame
def dentro():   # l'interno: il lato lontano, buio, e la polvere
    P=DIE+BOR[::-1];m=masc(cr(DIE,False)+cr(BOR,False)[::-1]);C=luci(rm_(10,4000)*2+YY*.3+7*np.abs(np.sin(XX*.045)),fondi(VERNI,RUGGI,np.clip(.4+.3*rm_(24,4001),0,1)),base=.20,forza=.5,seme=4002);s=posa(scur(C,.35*sm(880,846,YY)),m,8,4003,None)
    Q_=[(258,848),(340,850),(470,852),(600,854),(740,853),(850,854),(896,860)]+BOR[::-1][1:-1];mp=masc(cr(Q_,True,5));H=rm_(16,4010)*4+grana_(4011,1.3);d=np.hypot((XX-812)/1.0,(YY-874)*3.0);H=H+4.2*np.sin(d*.30)*np.exp(-d/58)*sm(16,30,d);C=luci(H,fondi(POL,OLIVA,np.clip(.2+.3*rm_(40,4012),0,1)),base=.29,forza=.66,cavo=.045,seme=4013,viola=.2);s+=immagine(scur(C,.55*ga_(604,884,150,22)+.46*sm(872,850,YY)),mp);R=random.Random(15)
    for _ in range(54):x=R.uniform(270,890);y=R.uniform(858,900);s+=f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{R.uniform(1.1,2.5):.1f}" fill="{INK}" opacity=".8"/>' if y<yb(x)-6 else ''
    return s+brush(cr(DIE,False)[::4],7,.1,.1,INK,.95)+brush([(x,y-1.6) for x,y in cr(DIE,False)[::4]],3,.1,.1,'#c08a70',.9)
def pinna():   # nella polvere qualcosa nuota
    P=[(764,886),(774,864),(788,844),(810,826),(836,818),(831,834),(833,852),(841,870),(852,886)];P=[(812+(x-812)*1.18,887+(y-887)*1.18) for x,y in P];m=masc(cr(P,True,5));C=luci(gonfia(m,20,240)+rm_(9,4100)*2.2+grana_(4101,.9),fondi(fondi(SASSO,FONDO,np.clip(.5+.3*rm_(20,4102),0,1)),OLIVA,.2),base=.27,forza=.70,cavo=.04,seme=4103,viola=.3,bagno=.12,luc=18);s=posa(scur(C,.34*sm(866,886,YY)+.25*sm(812,846,XX)),m,6.6,4104,(7,9,9,.62));R=random.Random(3);k=''
    for j in range(12):t=j/11;x=float(np.interp(t,[0,1],[834,851]));y=822+t*56;l=R.uniform(9,20);k+=brush([(x,y),(x-l*.6,y+4),(x-l,y+9)],3.2,.03,.9,INK,.86)
    k+=brush([(830,816),(807,832),(791,853),(784,877)],3.2,.2,.6,INK,.8)+brush([(799,844),(793,851),(802,857)],3,.2,.4,INK,.85);s+=clip(cr(P,True,5),k)
    # la polvere che gli si apre davanti
    P2=[(756,886),(772,876),(794,880),(816,874),(838,880),(860,874),(878,884),(870,898),(816,904),(764,900)];m=masc(cr(P2,True,5));C=luci(gonfia(m,9,60)+rm_(10,4110)*3+grana_(4111,1.2),fondi(POL,OLIVA,.3),base=.32,forza=.66,cavo=.05,seme=4112);s+=immagine(C,m*sm(902,890,YY))+brush([(756,888),(772,876),(794,880),(816,874),(838,880),(860,874),(880,886)],4.6,.2,.2,INK,.92)
    for q in([(744,884),(728,892),(706,896)],[(752,896),(734,902),(716,904)],[(884,878),(894,882),(902,880)]):s+=brush(q,3.2,.1,.8,INK,.8)
    return s
def cumulo():
    P=[(430,914),(462,898),(500,886),(534,878),(572,884),(604,876),(640,884),(676,876),(712,886),(742,898),(770,914)];xs,ys=zip(*cr(P,False,6));m=masc(cr(P,False,6)+[(770,934),(430,934)]);z=np.clip(YY-np.interp(XX,xs,ys).astype(np.float32),0,80);H=20*(1-np.exp(-z/8))-z*.05+rm_(12,4120)*3.4+grana_(4121,1.2);C=luci(H,fondi(POL,OLIVA,np.clip(.2+.3*rm_(40,4122),0,1)),base=.30,forza=.64,cavo=.045,seme=4123);s=immagine(C,m*np.clip((XX-432)/28,0,1)*np.clip((768-XX)/28,0,1))+brush(P[1:-1],5.4,.30,.30,INK,.92);R=random.Random(16)
    for k in range(15):x=462+k*18.6+R.uniform(-5,5);y=float(np.interp(x,xs,ys))+R.uniform(8,20);l=R.uniform(6,15);s+=brush([(x-l,y+2),(x,y),(x+l,y+3)],3,.3,.7,INK,.75)
    return s
def fune(P,w,seme,passo=11.,omb=(5,9,8,.6),buio=None):   # corda ritorta
    H,m,T,S=tubo_h(P,lambda t:w,.9,20);C_=cr(P,False,20);L=sum(math.dist(a,b) for a,b in zip(C_,C_[1:]));T=np.where(m>0,sfoca(T*(m>0),2)/np.maximum(sfoca((m>0)*1.,2),1e-3),T);f=T*L/passo-S*.62;q=np.abs(np.mod(f,1)-.5)*2;H=np.maximum(H,0)-w*.30*np.clip((q-.62)/.38,0,1)**1.3+np.sin((S*5+f*2.2)*3)*.35+rm_(3,seme)*.6;C=luci(H,fondi(CORDA,('#8a8a94','#4a4656','#1a1428'),np.clip(.28+.35*rm_(22,seme+1),0,1)),base=.32,forza=.68,cavo=.07,seme=seme+2,viola=.2);C=scur(C,.55*np.clip((q-.70)/.30,0,1)+(0 if buio is None else buio));s=posa(C,m,max(4.4,w*.26),seme+3,omb);n=int(L/passo)
    s+=nero(np.clip((q-1+3.0/passo)*passo*.8,0,1)*m*.95,INK)
    return s
def scafo():
    Q_=cr(BOR,False)+cr(SCA,False)[1:];m=masc(Q_);yt=yb(XX);yf=np.maximum(yk(XX),yt+8);v=np.clip((YY-yt)/(yf-yt),0,1.05);u=np.clip((XX-585)/345,-1,1);c=v*NF+rm_(60,4200)*.05;fr=np.mod(c,1);nc=np.floor(c);H=np.sqrt(np.clip(1-u*u*.93,.02,1))*150+np.sqrt(np.clip(1-np.clip((v-.12)/.93,0,1)**2*.95,.02,1))*120+13*fr**1.5-5*np.exp(-(fr/.10)**2)+rm_(34,4201)*3.4+rm_(6,4202)*1.+grana_(4203,.6)
    fla=rm_(22,4204)*.9+rm_(7,4205)*.55+rm_(3,4206)*.25;via=np.clip(sm(.50,.62,fla+.30*sm(.55,1.,v)+.25*np.exp(-(fr/.16)**2))+sm(.92,1.,v),0,1);H=H-2.6*via+1.3*np.clip(sfoca(via,2.4)-via,0,1);base_=fondi(VERNI,('#7a2c34','#4a1a2a','#1a0a18'),np.clip(.2+.4*rm_(40,4207),0,1));base_=fondi(base_,('#e6dcc6','#a0948c','#362c3a'),sm(.0,.02,nc-.9)*sm(2.02,1.98,c)*.94)   # il corso chiaro, dove sta la targhetta
    p=fondi(base_,fondi(('#a8a4b0','#54505f','#17122a'),RUGGI,np.clip(.45+.7*rm_(16,4208)+.4*rm_(5,4209),0,1)),via);sale=np.exp(-((v-.70-.02*np.sin(XX*.03)-rm_(30,4210)*.02)/.012)**2)+.7*np.exp(-((v-.78-rm_(24,4211)*.02)/.010)**2);p=fondi(p,('#f4eee0','#bcb4b4','#50465a'),np.clip(sale*(-.1+1.*rm_(16,4212)),0,.55))
    C=luci(H,p,base=.31,forza=.68,cavo=.045,seme=4213,viola=.30,bagno=.14,luc=20);bu=.66*np.exp(-(np.maximum(0,YY-yt-12)/13)**2)+.52*np.exp(-(fr/.17)**2)*(c>.5)+.44*sm(.35,1.,u)+.62*sm(.72,1.,v)+.18*sm(-.55,-1.,u);s=posa(scur(C,bu,.86),m,9.4,4214,(9,12,14,.6));R=random.Random(21);k=''
    f=lambda x,z:(x,float(yb(x))+(max(float(yk(x)),float(yb(x))+8)-float(yb(x)))*z)
    for n in(1,2,3,4):   # i corsi: la china si apre e si chiude
        x=262+n*16
        while x<896-n*10:e=min(900-n*10,x+R.uniform(50,150));k+=brush([f(x+(e-x)*i/6,n/NF) for i in range(7)],R.uniform(4.6,7),.15,.25,INK,.93);x=e+R.uniform(1,7)
        for x in np.arange(286+n*14,880-n*6,47):   # ribattini
            X,Y=f(x+R.uniform(-3,3),(n-.17)/NF);k+=f'<circle cx="{X+1:.1f}" cy="{Y+1.6:.1f}" r="4.4" fill="{INK}" opacity=".85"/><circle cx="{X:.1f}" cy="{Y:.1f}" r="2.9" fill="{R.choice(("#b4a49c","#9a7c70","#c4bcc0"))}"/><circle cx="{X-.8:.1f}" cy="{Y-.9:.1f}" r="1" fill="#fff" opacity=".7"/>'
            if R.random()<.45:k+=brush([(X,Y+4),(X+R.uniform(-1,1),Y+14),(X+R.uniform(-2,2),Y+R.uniform(20,38))],R.uniform(2.4,4),.1,.8,'#6a2c18',.65)
        for x in np.arange(280+n*16,890-n*12,8.6):   # ombra sotto ogni corso
            X,Y=f(x,n/NF);l=R.uniform(6,17)*(1+.5*sm(700,880,x));k+=brush([(X,Y+1),(X-l*.25,Y+l*.6),(X-l*.35,Y+l)],2.9,.03,.9,INK,.80)
    for j in range(46):   # la poppa in ombra
        y=880+j*5.4;x=float(np.interp(y,[856,910,976,1042,1094,1128],[918,914,902,880,848,792]))-3;l=R.uniform(18,52);k+=brush([(x,y),(x-l*.5,y+2),(x-l,y+6)],4.2,.03,.9,INK,.9)
    for j in range(16):y=900+j*13;x=float(np.interp(y,[832,906,994,1074,1126],[226,250,294,356,446]))+5;l=R.uniform(8,20);k+=brush([(x,y),(x+l*.5,y+1),(x+l,y+4)],3.4,.03,.9,INK,.82)
    # uno squarcio nella lamiera: e' da li' che l'acqua se n'e' andata
    Z=[(774,1004),(784,1010),(781,1024),(792,1034),(786,1050),(793,1062),(783,1080),(770,1092),(764,1076),(752,1064),(757,1048),(748,1034),(758,1022),(762,1008)]
    k+=brush([(766,1090),(760,1106),(764,1122),(758,1136)],13,.1,.5,'#3a1420',.55)+brush([(775,1088),(777,1104),(772,1120)],7,.1,.6,'#e6dccb',.45)+f'<path d="M'+'L'.join(f'{x} {y}' for x,y in Z)+f'Z" fill="#0a0410" stroke="{INK}" stroke-width="5.4" stroke-linejoin="round"/>'
    k+=f'<ellipse cx="771" cy="1042" rx="15" ry="14" fill="#1c2a34"/><path d="M757 1043Q763 1030 772 1030Q782 1031 786 1042Q780 1053 771 1054Q762 1053 757 1043Z" fill="#a9b8a4" stroke="{INK}" stroke-width="3"/><path d="M760 1046Q771 1056 783 1046Q778 1053 771 1053Q764 1052 760 1046Z" fill="#c8705e" opacity=".55"/><circle cx="770" cy="1041.500" r="7.2" fill="#5c7c74" stroke="{INK}" stroke-width="1.6"/><circle cx="770" cy="1041.500" r="4.6" fill="#06040c"/><circle cx="767.6" cy="1038.600" r="1.8" fill="#fff"/>'+brush([(756,1043),(763,1031),(772,1029),(783,1033),(787,1042)],5,.1,.1,INK,1)   # chi nuota li' dentro
    for j in range(6,13):k+=brush([Z[j],((Z[j][0]+Z[j+1][0])/2-1,(Z[j][1]+Z[j+1][1])/2),Z[j+1]],2.6,.1,.1,'#e0bc94',.9)   # la lamiera piegata in fuori prende luce
    for q in([(772,1004),(766,990),(772,976)],[(792,1034),(806,1028),(818,1032)],[(748,1034),(734,1038),(724,1034)],[(793,1062),(806,1068),(814,1064)]):k+=brush(q,4,.05,.8,INK,.92)
    s+=clip(Q_,k);return s
def bordo():   # il parabordo di corda e la cima che gira attorno, a festoni
    s='';A=[(292,888),(372,914),(452,930),(748,926),(826,911),(894,886)]
    for i,(a,b) in enumerate(((0,1),(1,2),(3,4),(4,5))):P,Q_=A[a],A[b];s+=fune([(P[0],P[1]+4),(P[0]*.72+Q_[0]*.28,P[1]*.72+Q_[1]*.28+27),((P[0]+Q_[0])/2,(P[1]+Q_[1])/2+37),(P[0]*.28+Q_[0]*.72,P[1]*.28+Q_[1]*.72+29),(Q_[0],Q_[1]+4)],11,4300+i*7,8.5,(6,11,8,.62))
    for i,(x,y) in enumerate(A):s+=f'<circle cx="{x+1}" cy="{y+4}" r="10" fill="{INK}"/><circle cx="{x}" cy="{y+3}" r="7.4" fill="#8e8c9c"/><circle cx="{x-1.4}" cy="{y+1.4}" r="4.6" fill="#c8c8d6"/><circle cx="{x}" cy="{y+3}" r="2.6" fill="{INK}"/>'
    P=[(222,828),(300,870),(400,897),(520,911),(640,912),(760,902),(850,884),(922,852)];return s+fune(P,27,4350,15.,(5,11,10,.68))+sum_teste(P)
def sum_teste(P):   # i due capi della corda, fasciati di spago
    s=''
    for (x,y),(x2,y2) in((P[0],P[1]),(P[-1],P[-2])):
        l=math.hypot(x2-x,y2-y);dx,dy=(x2-x)/l,(y2-y)/l;nx,ny=-dy,dx
        for d in(8,15,22,29):q=[(x+dx*(d-2)+nx*15.5,y+dy*(d-2)+ny*15.5),(x+dx*(d+2),y+dy*(d+2)),(x+dx*(d-2)-nx*15.5,y+dy*(d-2)-ny*15.5)];s+=brush(q,9.4,.04,.04,INK,1)+brush([(a*.97+q[1][0]*.03,b*.97+q[1][1]*.03) for a,b in q],4.8,.08,.08,'#a8957a',1)+brush([(a-.6,b-1.2) for a,b in q[1:]],2.,.2,.3,'#e8dcc0',.8)
    return s
def targa():
    f=lambda a,b:(600+a,float(yb(600+a))+56+b);P=[f(a,-20) for a in np.linspace(-138,138,13)]+[f(a,20) for a in np.linspace(140,-140,13)];m=masc(P);H=gonfia(m,9,120)+rm_(20,4400)*1.6+rm_(3,4401)*.6;s=posa(luci(H,fondi(('#e4dcc8','#a49884','#3a3034'),RUGGI,np.clip(.02+.35*sm(.6,1.6,rm_(14,4402)),0,.6)),base=.46,forza=.56,cavo=.03,seme=4403,bagno=.18,luc=18),m,6.6,4404,(5,8,7,.65));t='ACQUA TRA POCO';w=[.60 if c==' ' else 1. for c in t];cu=[sum(w[:i]) for i in range(len(w)+1)];uu=min(23,240/(cu[-1]-.22))
    def dove(a,b):i=min(len(t)-1,max(0,int(a+.06)));z=-uu*(cu[-1]-.22)/2+uu*(cu[i]+a-i);return f(z,-11.5+b*23+math.sin(a*1.3)*.8)
    random.seed(83);s+=scritta(t,dove,5.2,0)
    for a in(-130,130):x,y=f(a,0);s+=f'<circle cx="{x:.1f}" cy="{y:.1f}" r="4.800" fill="{INK}"/><circle cx="{x-.7:.1f}" cy="{y-1:.1f}" r="2.900" fill="#d8dcec"/>'
    return s
def ancora():   # appoggiata allo scafo: qui non serve
    s=fune([(292,892),(262,928),(250,962),(262,986)],10,4500,8.,(5,8,8,.55));f0=len(s);fer=fondi(('#a4a2b4','#4c485c','#14102a'),RUGGI,np.clip(.42+.6*rm_(20,4501)+.3*rm_(6,4502),0,1));X0,Y0,X1,Y1=258,1004,176,1122
    # marre e fusto sono un ferro solo
    Ha,ma,ta,sa=tubo_h([(92,1056),(108,1100),(140,1128),(182,1134),(224,1122),(256,1090)],lambda t:12+16*math.sin(math.pi*t)**.7,.9);Hf,mf,tf,sf_=tubo_h([(X0,Y0),((X0+X1)/2,(Y0+Y1)/2),(X1,Y1)],lambda t:15+8*t,.9);H=somma(Ha,Hf,8);m=np.maximum(ma,mf)
    for P in([(78,1078),(80,1046),(94,1022),(112,1042),(124,1064),(104,1066)],[(236,1096),(250,1080),(262,1058),(276,1086),(280,1112),(262,1106)]):q=masc(cr(P,True,4));H=somma(H,np.where(q>.02,gonfia(q,12,80),-1e3),4);m=np.maximum(m,q)
    H=riempi(np.maximum(H,-6),m)+rm_(7,4503)*1.5+rm_(3,4504)*.9;C=luci(H,fer,base=.30,forza=.72,cavo=.05,seme=4505,viola=.3,bagno=.2,luc=18);s+=posa(scur(C,.45*sm(1112,1140,YY)+.2*sm(200,270,XX)),m,7.4,4506,(8,9,10,.6))
    Hc,mc,tc,sc=tubo_h([(196,1006),(236,1030),(282,1056)],lambda t:12+5*abs(t-.5)*2,.9);s+=posa(luci(np.maximum(Hc,0)+rm_(5,4507)*1.,fondi(fondi(('#a4a2b4','#4c485c','#14102a'),RUGGI,np.clip(.45+.7*rm_(9,4512),0,1)),SASSO,.15),base=.28,forza=.68,cavo=.05,seme=4508),mc,6,4509,(5,8,7,.6));d=np.hypot(XX-263,YY-996);r=d-12;ma=np.clip(5-np.abs(r)+.5,0,1);s+=posa(luci(np.sqrt(np.clip(25-r*r,0,None)),fondi(fer,SASSO,np.clip(.5+.5*rm_(8,4513),0,1)),base=.34,forza=.66,seme=4510),ma,4.6,4511,(3,6,5,.5));R=random.Random(4)
    for j in range(16):t=.12+j*.05;a=off([(92,1056),(108,1100),(140,1128),(182,1134),(224,1122),(256,1090)],lambda t:12+16*math.sin(math.pi*t)**.7,t,-.9);l=R.uniform(6,12);s+=brush([a,(a[0]-1,a[1]+l*.5),(a[0]-3,a[1]+l)],2.8,.05,.9,INK,.85)
    return s[:f0]+f'<g transform="translate(0,-9)">{s[f0:]}</g>'
def zeppe():
    s='';R=random.Random(61)
    for i,P in enumerate(([(392,1140),(378,1120),(396,1098),(428,1092),(464,1108),(496,1128),(502,1141),(446,1143)],[(772,1142),(780,1124),(812,1102),(850,1086),(886,1096),(902,1122),(892,1141),(832,1144)],[(512,1142),(520,1132),(540,1128),(556,1134),(560,1143)])):
        m=masc(P);cx=sum(p[0] for p in P)/len(P);H=gonfia(m,34 if i<2 else 14,260)+rm_(16,4600+i)*5+grana_(4603+i,1.3)-(YY-1108)*.3;C=luci(H,fondi(SASSO,OLIVA,np.clip(.3+.3*rm_(20,4606+i),0,1)),base=.29,forza=.70,cavo=.045,seme=4608+i,viola=.28);s+=posa(scur(C,.50*sm(1118,1146,YY)+.30*sm(cx,cx+60,XX)),m,8 if i<2 else 5.6,4610+i,(7,8,9,.6));k_=''
        for _ in range(11 if i<2 else 3):x,y=cx+R.uniform(0,50),R.uniform(1104,1136);l=R.uniform(10,26);k_+=brush([(x,y),(x-l*.5,y+3),(x-l,y+4)],3.6,.03,.9,INK,.9)
        s+=clip(P,k_+(brush([(cx-22,1098),(cx-8,1114),(cx-16,1128)],4,.1,.6,INK,.9) if i<2 else ''))
    return f'<g transform="translate(0,-7)">{s}</g>'
from functools import partial
ORDINE=(0,1,5,2,6,3,7,4)
PARTI=[dentro]+[partial(onda_,i) for i in ORDINE]+[schegge,pinna,corpo,segni,occhi,lacrime,bocca,ciuffo,partial(alga_,0),partial(alga_,1),cumulo,scafo,bordo,targa,ancora,zeppe]
def fai(k):
    import pezzi;foglio();pezzi.nid[0]=9900000+k*3000;random.seed(7500+k);Q.seed(7550+k);return PARTI[k]()
if __name__=='__main__':
    from multiprocessing import Pool
    with Pool(4) as p:salva('strati/marea.svg',1200,1200,''.join(p.map(fai,range(len(PARTI)),chunksize=1)))
