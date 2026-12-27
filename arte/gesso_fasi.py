# le quattro fasi prima del Cactus di Gesso. 0: nella polvere c'e' solo un buco a forma di viso. 1: ci hanno versato il gesso: ha preso, e dorme. 2: cresce, e i ferri dell'armatura gli bucano le braccia da dentro.
# 3: la prima crepa, e li' dentro qualcosa si accorge di te. Nella visiera la sagoma si riempie dal basso, come uno stampo. python3 gesso_fasi.py [0 1 2 3] -> strati/gesso-N.svg
import sys
import gesso as g
from gesso import *
F=0
LETT.update({'Z':[[(.04,0),(.86,.02),(.02,.98),(.90,1)]]})
CEN=((602,724),(600,694),(600,590),(596,476));KAP=(.50,.585,.68,.82);GIR=(-3,-4,-6,5)   # dove sta la faccia (il suo 596,404), quanto e' grande, quanto e' piegata
FRE=(0,.68,.40,.14)   # quanto il gesso e' ancora fresco
SCRITTE=('VUOTO','PIENO','TROPPO PIENO','MEZZO VUOTO');PIENO=(0,.34,.66,.90)
# ═══ LA VISTA: i pezzi sono scritti nelle coordinate del fiore; qui si spostano, si rimpiccioliscono e si piegano, la luce resta quella del foglio
ORI={n:getattr(g,n) for n in('XX','YY','masc','brush','shape','clip','tubo_h','lin','solco','bozza','gonfia','posa','luci','path')};XX0,YY0=XX,YY
def vista(c=None,C=None,k=1.,gr=0):
    O=ORI;Z=dict(O);T=lambda p:p
    if c is not None:
        a=math.radians(gr);co,si=math.cos(a),math.sin(a);sp=k**.40
        def T(p):x,y=p[0]-c[0],p[1]-c[1];return C[0]+k*(x*co-y*si),C[1]+k*(x*si+y*co)
        TT=lambda P:[T(p) for p in P];dx,dy=XX0-C[0],YY0-C[1];Z['XX'],Z['YY']=(dx*co+dy*si)/k+c[0],(-dx*si+dy*co)/k+c[1]
        Z['masc']=lambda P,z=3:O['masc'](TT(P),z);Z['brush']=lambda P,w,*q,**r:O['brush'](TT(P),w*sp,*q,**r);Z['shape']=lambda P,*q,**r:O['shape'](TT(P),*q,**r);Z['clip']=lambda D,s:O['clip'](TT(D),s);Z['path']=lambda Q,z=True:O['path'](TT(Q),z)
        Z['tubo_h']=lambda P,W,sch=1.,n=14:O['tubo_h'](TT(P),lambda t:W(t)*k,sch,n)
        def lin_(P,pad,n=14,liscia=True):s,d,t,z=O['lin'](TT(P),pad*k,n,liscia);return s,d/k,t,z
        Z['lin']=lin_;Z['solco']=lambda H,P,w,h,*q,**r:O['solco'](H,TT(P),w*k,h,*q,**r);Z['bozza']=lambda H,x,y,rx,ry,h,rot=0,e=2.:O['bozza'](H,*T((x,y)),rx*k,ry*k,h,rot+gr,e);Z['gonfia']=lambda m,a_,*q:O['gonfia'](m,a_*k,*q)
        Z['posa']=lambda C_,m,w=9,seme=1,om=(8,14,10,.6):O['posa'](C_,m,w*sp,seme,om);Z['luci']=lambda H,*q,**r:O['luci'](H*k**.7,*q,**r)
    for n,v in Z.items():setattr(g,n,v);globals()[n]=v
    return T
viso_v=lambda:vista((596,404),CEN[F],KAP[F],GIR[F])
# ═══ LA FACCIA INTERA: quella che era prima di rompersi
TI=[(648,102),(724,132),(782,196),(812,280),(818,332),(806,386),(822,436),(808,490),(784,540),(772,594),(746,644),(706,686),(652,708),(594,711),(538,702),(492,672),(458,628),(438,574),(412,518),(388,468),(398,420),(382,366),(376,306),(386,240),(414,178),(460,132),(512,108),(580,97)]
OD=(690,396);OCC=(OC,OD);sp_=lambda P,d=0:[(1190-x+d,y) for x,y in P];sn=lambda q:(sp_(q[0]),q[1],q[2],-q[3])
NASO=PIEG[0];BORSA=PIEG[5],PIEG[6];ZAMPE=PIEG[7:10];CIP=PIEG[10],([(570,330),(562,352)],5,13,4);GUANCE=PIEG[12:14];MENTO=PIEG[16]
def pieghe():
    if F<2:return [(NASO[0][:3],5.4,14,7),(sp_(NASO[0][:3]),5.4,14,-7),([(560,436),(530,450),(498,455),(466,446)],5,10,-4),([(630,436),(660,450),(692,455),(724,446)],5,10,4),MENTO]+([([(476,262),(516,250),(556,252)],5,11,5),([(628,250),(668,246),(706,258)],5,11,5)] if F==0 else [])
    B=[NASO,sn(NASO),*BORSA,*map(sn,BORSA),*ZAMPE,*map(sn,ZAMPE),MENTO,GUANCE[0],sn(GUANCE[0])]
    if F==2:return B+[([(578,322),(588,350),(584,386)],7,19,5),([(616,322),(606,350),(610,386)],7,19,-5),([(556,336),(566,358)],5,13,4),([(640,336),(630,358)],5,13,-4),([(444,286),(506,266),(566,290),(596,302),(628,290),(690,266),(752,286)],7,18,8),([(470,240),(530,226),(596,246),(662,226),(722,240)],6,15,6),([(520,194),(596,206),(672,194)],5,11,5),([(566,424),(582,432)],4.6,11,3),([(628,424),(612,432)],4.6,11,-3)]
    return B+[*GUANCE[1:],sn(GUANCE[1]),([(440,300),(476,262),(530,250),(584,266),(622,276)],7,18,8),([(452,262),(494,224),(548,214),(600,226),(628,234)],6.4,15,7),([(478,218),(520,188),(572,178),(616,184)],5,10,5),*CIP,sn(CIP[1]),([(752,300),(772,322),(784,344)],5,13,-5)]
BU_=((470,166,9),(536,150,6),(420,344,7),(604,470,5),(524,560,7),(430,452,6),(806,310,5),(742,560,8),(776,420,6),(650,166,7),(700,640,6))
TAC=[(634,96),(646,116),(668,112),(680,134),(704,130),(714,120),(700,96)]   # il primo pezzo di cranio saltato via
def rilievo_viso():
    md=masc(cr(TI,True,6));H=gonfia(md,128,2400);V=np.zeros((N,N),np.float32)
    for v in(-1,1):
        X=lambda x:595+v*(595-x)*-1 if v>0 else x
        X=(lambda x:x) if v<0 else (lambda x:1190-x);k=-v
        bozza(V,X(498),342,74,18,32,-14*k,2.4);bozza(V,X(500),396,72,44,-50,0,2.6);bozza(V,X(438),474,46,34,28,-20*k)
        if F>1:bozza(V,X(462),566,36,54,-(14,14,20,30)[F],14*k)
        bozza(V,X(404),392,20,34,-16);bozza(V,X(548),506,19,18,29,0,2.4)
    Hq,mq,tq,uq=tubo_h([(592,352),(590,410),(591,470),(594,534)],lambda t:44+56*min(1,t*1.35),1.);V+=np.where(mq>.01,np.clip(1-uq*uq,0,1)**1.6*(38+32*np.clip(tq*1.3,0,1))*sm(0,.26,tq)*sm(.98,.74,tq),0);bozza(V,592,494,36,29,52,0,2.4);bozza(V,594,620,118,62,14,0,3.);bozza(V,594,692,60,18,22,0,2.4)
    for i,(x,y) in enumerate(OCC):
        if F<2:bozza(V,x,y-2,52,31,42,0,2.4);solco(V,[(x-50,y+9),(x-28,y+19),(x+2,y+23),(x+30,y+18),(x+50,y+7)],6,20,4,.1,.1)
        else:bozza(V,x,y,58,36,22,0,2.6)
    if F==2:
        for x in(462,728):bozza(V,x,640,20,24,16)   # stringe i denti
    for q,w,h,l in pieghe():solco(V,q,w,h,l,.15,.25)
    return md,np.where(md>.02,H+V,-1e3).astype(np.float32)
# ═══ IL CORPO CHE CRESCE: tronco e braccia. Le cime sono tonde: non si e' ancora rotto niente
def tonda(ws,a,c=0,amp=.10):
    return lambda t:max(2.,float(np.interp(t,*ws))*(1+(amp*math.cos((t*c-.45)*2*math.pi) if c else .018*math.sin(t*22)))*math.sqrt(max(0,1-(max(0,t-a)/(1-a))**2)))
TUB=((),(),(([(600,730),(600,790),(601,860),(602,940)],lambda t:float(np.interp(t,[0,.3,.7,1],[150,164,210,232])),4,.3927,17),([(584,846),(520,866),(452,850),(414,792),(404,716),(408,664)],tonda(([0,.25,.6,1],[112,108,102,98]),.84,1.6,.07),3,.5236,13),([(622,848),(690,862),(748,838),(780,784),(790,728)],tonda(([0,.3,.7,1],[108,104,98,94]),.80,1.5,.07),3,.5236,13)),
 (([(598,680),(600,770),(601,850),(602,940)],lambda t:float(np.interp(t,[0,.25,.55,.85,1],[176,186,232,270,272]))+4*math.sin(t*24),6,.2618,23),([(576,822),(490,848),(402,836),(332,784),(298,704),(294,628)],tonda(([0,.2,.6,1],[138,130,120,112]),.995,2.4,.10),4,.3927,18),([(630,820),(722,846),(806,826),(858,770),(874,696),(872,632)],tonda(([0,.3,.7,1],[136,126,116,110]),.87,2.2,.10),4,.3927,18)))
NODI=((),(),((.52,),(.50,)),((.36,.70),(.34,.68)))
def arco(n,t,q):return t+.055*(1-q*q)+.010*math.sin(q*9+t*20)
# i ferri: dove, in che direzione, quanti, quanto lunghi. All'inizio sono punte sole che bucano la pelle
def ferri():
    R=random.Random(90+F);o=[]
    if F<2:return o
    L=((((0,(.42,)),(.62,(.62,))),((-1,(.44,.72)),(0,(.60,)),(1,(.34,.62,.86))),((-1,(.52,.84)),(0,(.38,.70)),(1,(.40,.74)))) if F==2 else
       (((-.5,(.48,.66)),(0,(.36,.58,.76)),(.5,(.50,.70))),((-1,(.26,.46,.66,.86)),(-.707,(.36,.80)),(0,(.44,.60)),(.707,(.32,.56,.76)),(1,(.54,.80))),((-1,(.46,.74)),(-.707,(.40,.62)),(0,(.52,.78)),(.707,(.36,.66)),(1,(.30,.48,.66,.82)))))
    for n,((P,W,c,f0,am),L_) in enumerate(zip(TUB[F],L)):
        for u,ts in L_:
            for t in ts:a,b=off(P,W,t,u+(float(onda(t,n)) if abs(u)<1 else 0)),off(P,W,t,0);h=math.degrees(math.atan2(a[1]-b[1],a[0]-b[0])) if u else R.uniform(60,130);bo=abs(u)==1;o.append((a[0],a[1],h,(1 if F==2 else 3),(R.uniform(26,38) if bo else R.uniform(19,24)) if F==2 else (R.uniform(36,50) if bo else R.uniform(24,31)),34 if bo else 58))
    T=viso_v();D=((424,166,222,1,40),(566,97,268,1,30),(384,330,184,1,36),(806,250,-24,1,38),(520,140,250,1,22)) if F==2 else ((382,250,196,3,52),(378,330,184,2,46),(400,424,184,2,34),(424,166,222,3,50),(488,116,248,3,48),(566,97,268,2,42),(820,330,-4,3,50),(823,436,4,3,50),(800,512,18,2,42),(770,604,22,2,38),(440,214,215,3,30),(520,140,250,2,28))
    for x,y,h,n,l in D:x,y=T((x,y));o.append((x,y,h+GIR[F],n,l*KAP[F],30 if l>32 else 54))
    vista();return o
_f=None
def forma_f():
    global _f
    if _f is not None:return _f
    vista();U=[];H=None;mt_=np.zeros((N,N),np.float32)
    for n,(P,W,c,f0,am) in enumerate(TUB[F]):
        Ht,mt,T,S=tubo_h(P,W,.74,30);T=np.where(mt>0,sfoca(T*(mt>0),7)/np.maximum(sfoca((mt>0)*1.,7),1e-3),T)
        if n==1 and F==3:e0,e1=off(P,W,.99,0),off(P,W,1,0);l=math.dist(e0,e1);s_=((XX-e1[0])*(e1[0]-e0[0])+(YY-e1[1])*(e1[1]-e0[1]))/l;mt=mt*np.clip(.5-s_,0,1)
        Su=np.clip(S-onda(T,n),-.999,.999);fi=np.arcsin(Su);fo=sm(.16,.34,T) if n==0 else sm(.10,.26,T);r=np.sqrt(np.abs(np.cos(fi*c))+1e-4)-1;Ht=np.where(mt>0,sfoca(np.where(mt>0,np.maximum(Ht,-40)+am*r*fo,0),2.4),-1e3);U.append((mt,T,S,fo,r));H=Ht if H is None else somma(H,Ht,22);mt_=np.maximum(mt_,mt)
    viso_v();md,Hv=rilievo_viso()
    if F==3:md=md*(1-masc(TAC))
    m=np.maximum(md,mt_);H=somma(Hv,H,24) if H is not None else Hv;H=riempi(np.maximum(H,-60),m)
    for x,y,a in BU_[:(0,3,7,11)[F]]:q=np.hypot((g.XX-x)/a,(g.YY-y)/(a*.82));H+=KAP[F]*(-a*.95*np.clip(1-q**2.4,0,1)+a*.34*np.exp(-((q-1.16)/.2)**2))
    for q in g.BAVA[:1]:sg,d,t,z=lin(q,14);H[sg]+=(9+4*np.sin(t*60)*np.sin(t*23))*np.exp(-(d/3.6)**2)*punta(t,.05,.08)
    via=np.clip(sum(ga_(x,y,84,56,2) for x,y in OCC)+ga_(594,626,130,70,2)+ga_(592,480,60,70,2),0,1);vista()
    for n,ts in enumerate(NODI[F]):
        P,W=TUB[F][n+1][:2]
        for t in ts:solco(H,[off(P,W,arco(n,t,u),u) for u in np.linspace(-1,1,13)],8,22,0,.12,.12)
    sc=sm(*((9,10),(9,10),(1.78,1.90),(1.66,1.78))[F],rm_(15,1551)+.22*rm_(4,1552)-3*via)*m if F>1 else np.zeros((N,N),np.float32);H=H-6*sc+3*np.clip(sfoca(sc,3)-sc,0,1)
    for x,y,h,n,l,ap in ferri():bozza(H,x,y,11,10,8,0,2.)
    # il gesso fresco e' liscio, con le onde della colata; poi si fa pietra
    k=(0,.34,.8,1.)[F];H=H+(rm_(26,1510)*3.2+rm_(9,1511)*2.*k+rm_(3.2,1512)*1.15*k)*m
    if F==3:viso_v();b=masc(BUF);bs=sfoca(b,6);H=H+6*np.exp(-((bs-.22)/.10)**2)*(1-b);[solco(H,q,w*1.1,24,0,.02,.6) for q,w in CREF];vista()
    _f=(H,m,md,U,sc);return _f
def ruggine_f():
    r=np.zeros((N,N),np.float32);R=random.Random(19);wx=rm_(26,1520)*3
    for x,y,h,n,l,ap in ferri():e=R.uniform(16,48);w=R.uniform(2.4,4.2);dy=YY-y;r+=.85*np.exp(-((XX-x)**2+dy**2)/(2*7.**2))+.60*np.exp(-((XX-x-wx-R.uniform(-3,3))/w)**2)*sm(-2,6,dy)*np.clip(1-dy/e,0,1)**.7
    if F==1:   # sotto la pelle liscia i ferri ci sono gia': si vede la macchia
        T=viso_v();P=[T(p) for p in((444,206),(758,236),(700,160))];vista()
        for x,y in P:r+=.80*np.exp(-(((XX-x)/5.5)**2+((YY-y)/4.6)**2))+.50*np.exp(-((XX-x-wx)/2.4)**2)*sm(-2,6,YY-y)*np.clip(1-(YY-y)/34,0,1)
    return np.clip(r,0,1)
def corpo_f():
    H,m,md,U,sc=forma_f();ru=ruggine_f();viso_v();X,Y=g.XX,g.YY;fr=FRE[F];giu=sm(600,880,YY0) if F>1 else 0
    p=fondi(SASSO,OLIVA,np.clip(.34+.44*rm_(56,1540)+.26*giu,0,1));p=fondi(p,VIOLA,np.clip(.14+.26*rm_(44,1541)-.1*giu,0,.5));cr_=np.clip((H-sfoca(H,7)-1.6)/5,0,1);p=fondi(p,GESSO,np.clip(.42*cr_+.10+fr*(.86+.34*rm_(30,1546)),0,.92))
    p=fondi(p,CARNE,np.clip((.46*sum(ga_(x,y+6,74,44) for x,y in OCC)+.40*ga_(592,508,40,24)+.34*ga_(594,626,120,60))*(1-.55*fr),0,.62));p=fondi(p,GESSO,np.clip(sc*.95,0,.95))
    if F==3:b=masc(BUF);p=fondi(p,GESSO,np.clip(np.exp(-((sfoca(b,4)-.30)/.16)**2)*(1-b)*1.2,0,.85))
    p=fondi(p,RUGGI,np.clip(ru*(.72+.2*rm_(5,1543)),0,.88));C=ORI['luci'](H,p,base=(0,.255,.29,.295)[F],forza=.70,cavo=.042,seme=1542,viola=.30,bagno=(0,.20,.12,.08)[F],luc=(20,16,18,20)[F])
    C=C+(1-C)*(.26*ga_(584,456,12,46)+.22*ga_(585,488,19,13))[...,None]*esa('#d8d4e4')
    gi=Y-706+((X-596)/110)**2*26;bu=(.60 if F>1 else .34)*sum(ga_(x,y-22,82,30,1.3) for x,y in OCC)+.36*sum(ga_(x,y+38,62,16,1.2) for x,y in OCC)+.40*sm(724,822,X+rm_(20,1544)*8)*md+(.18,.20,.40,.50)[F]*(ga_(464,574,38,58)+ga_(726,574,38,58))+.40*ga_(594,532,60,11)+.32*ga_(596,568,70,10)+.24*(ga_(404,396,26,40)+ga_(786,396,26,40))
    if F<2:bu=bu+.60*sm(640,730,Y+rm_(16,1547)*10)
    for n,(mt,T,S,fo,r) in enumerate(U):
        bu=bu+mt*(1-md)*fo*(.46*sm(.05,.95,-S if n==0 else S)+.55*np.clip(-r*1.15-.22,0,1))
        if n==0:bu=bu+(.46 if F==2 else .74)*np.exp(-(np.maximum(0,gi)/60)**2)*mt*(1-md)+(.40 if F==2 else .60)*sm(800,872,YY0)*mt
        else:P=TUB[F][n][0];bu=bu+mt*(1-md)*.40*sm(800,872,YY0)
    if F==3:bu=bu+.50*np.exp(-(((XX0-294)/80)**2+((YY0-660)/30)**2))
    C=scur(C,bu,.84);vista();return posa(C,m,9.0,1545,(12,20,18,.66))
def segni_f():
    s='';R=random.Random(5);H,m,md,U,sc=forma_f();k_=(0,.7,.8,.92)[F]
    for n,(P,W,c,f0,am) in enumerate(TUB[F]):
        for j in range(3 if c==6 else 2):
            for v in(1,-1):
                f1=f0*(2*j+1)
                if f1>1.5:continue
                u=math.sin(f1)*v;t=(.24 if n==0 else .18)+R.uniform(0,.03);e=.90 if n==0 else .95
                while t<e:t1=min(e,t+R.uniform(.18,.36));q=[off(P,W,t+(t1-t)*i/5,u+float(onda(t+(t1-t)*i/5,n))) for i in range(6)];s+=brush([(x+R.uniform(-1,1),y+R.uniform(-1,1)) for x,y in q],(7.2 if j<2 else 5)*R.uniform(.8,1.05)*k_,.18,.3,INK,.94);t=t1+R.uniform(.004,.02)
                k=.28 if n==0 else .22
                while k<e-.03:lato=(-1 if n==0 else 1);uu=u+float(onda(k,n));l=R.uniform(.10,.22);s+=brush([off(P,W,k,uu),off(P,W,k+.006,uu-lato*l*.5),off(P,W,k+.012,uu-lato*l)],3.1*k_+.2,.03,.9,INK,.85);k+=(.021 if n==0 else .027)*R.uniform(.8,1.5)
        for j in range(40 if n==0 else 38):
            t=.26+j*.0175 if n==0 else .16+j*.0215;u0=-1 if n==0 else 1
            if t<.95:l=R.uniform(.16,.34);s+=brush([off(P,W,t,u0*(1.02 if n else .985)),off(P,W,t+.006,u0*(1-l*.5)),off(P,W,t+.014,u0*(1-l))],3.8,.03,.9,INK,.9)
        if n:
            for t in NODI[F][n-1]:
                q=[off(P,W,arco(n,t,u),u) for u in np.linspace(-1,1,13)];s+=brush(q[:5],6.2*k_,.05,.7,INK,.94)+brush(q[8:],7.*k_,.7,.05,INK,.94)
                for u in(-.9,-.76,-.6,.44,.60,.76,.90):a=off(P,W,arco(n,t,u),u);z=off(P,W,arco(n,t,u)-R.uniform(.03,.06),u*.98);s+=brush([a,((a[0]+z[0])/2+R.uniform(-1,1),(a[1]+z[1])/2),z],2.9,.03,.9,INK,.82)
    viso_v()
    for q,w,h,l in pieghe():s+=brush(q,w,.2,.45,INK,.95)
    s+=shape([(606,520),(620,510),(634,515),(626,526),(611,527)],'#0c050c')+shape([(580,521),(566,511),(553,516),(561,527),(576,527)],'#0c050c')+brush([(578,532),(593,539),(609,531)],5,.2,.2)+brush([(642,492),(652,507),(645,522),(632,529)],6,.2,.3)+brush([(542,494),(533,509),(540,524),(553,530)],6,.2,.35)+brush([(587,546),(584,560)],3.4,.1,.7)+brush([(604,546),(606,560)],3.4,.1,.7)
    if F>1:
        s+=brush([(612,430),(620,454),(634,476)],4.6,.7,.2,INK,.9)
        for j in range(12):y=436+j*5.4;s+=brush([(626+j*1.,y),(616+j*1.1,y+3),(608+j,y+3)],2.8,.03,.9,INK,.75)
    dx=sorted((y,x) for x,y in TI if x>690 and y>190);sx=sorted((y,x) for x,y in TI if x<560 and y>120);yd,xd=[a for a,_ in dx],[a for _,a in dx];ys,xs=[a for a,_ in sx],[a for _,a in sx]
    for j in range(42):
        y=214+j*11;x=float(np.interp(y,yd,xd))-4;l=R.uniform(16,38)*(1 if j%3 else 1.3)
        if y<680:s+=brush([(x,y),(x-l*.5,y+3+j*.08),(x-l,y+8+j*.14)],4.4,.03,.9)
    for j in range(24):y=360+j*12.4;x=float(np.interp(y,ys,xs))+4;l=R.uniform(9,22);s+=brush([(x,y),(x+l*.5,y+3),(x+l,y+7)],3.6,.03,.9,INK,.85)
    if F>1:
        for x0,y0,n_,l0 in((452,540,11,20),(738,540,11,22)):
            for j in range(n_):t=j/(n_-1);v=1 if x0<600 else -1;x,y=x0+v*18*t,y0+86*t;l=l0*R.uniform(.7,1.3);a=math.radians(20 if v>0 else 160);s+=brush([(x,y),(x+l*.5*math.cos(a),y+l*.5*math.sin(a)),(x+l*math.cos(a),y+l*math.sin(a)+2)],3.4,.05,.85,INK,.85)
        s+=brush([(500,684),(536,703),(566,711),(596,714),(634,712),(668,703),(700,684)],8.4,.14,.14,INK,.96)
        for j in range(13):x=600+j*7.4+R.uniform(-2,2);y=float(np.interp(x,[500,536,596,668,700],[688,706,717,706,688]))+R.uniform(5,16);l=R.uniform(16,34);s+=brush([(x+l*.5,y-3),(x,y+2),(x-l*.6,y+9)],3.4,.2,.7,INK,.85)
    C_=cr(g.BAVA[0],False);t=.04
    while t<.95:t1=min(.97,t+R.uniform(.05,.16));P=[at(C_,t+(t1-t)*i/3) for i in range(4)];s+=brush([(x+4.6,y) for x,y in P],3.2,.2,.3,INK,.85);t=t1+R.uniform(.02,.07)
    for x,y,a in BU_[:(0,3,7,11)[F]]:s+=brush([(x+a*math.cos(h),y+a*.82*math.sin(h)) for h in np.linspace(-3.3,.25,9)],min(4,2+a*.16),.3,.3)+brush([(x+a*1.02*math.cos(h),y+a*.84*math.sin(h)) for h in np.linspace(.5,2.6,7)],1.8,.3,.3,'#eef0ff',.6)
    if F==3:
        for q,w in CREF:
            P=[q[0]]
            for a,b_ in zip(q,q[1:]):P+=[((a[0]+b_[0])/2+R.uniform(-2.4,2.4),(a[1]+b_[1])/2+R.uniform(-2.4,2.4)),b_]
            s+=brush([(x-2.6,y-1.6) for x,y in P],w*.6,.05,.5,'#f4ecdc',.75)+brush(P,w+1.8,.05,.70)
    vista();return s
# ═══ GLI OCCHI. Prima cuciti dal sonno, poi si guarda il braccio, poi guarda in su, da dove viene il rumore
def occhio_f(i,ap,gi,ox,oy,ri,ve,seme,bu_stelle):
    (x,y),v=OCC[i],(1 if i==0 else -1);A=[(x+v*a,y+(b*ap if b<0 else b*gi)) for a,b in((-58,12),(-41,-13),(-8,-25),(27,-22),(55,2),(36,21),(3,28),(-32,24))];D=cr(A,True,8);m=masc(D);X,Y=g.XX,g.YY;ix,iy=x+ox,y+oy
    d=np.hypot(X-ix,(Y-iy)*1.02);an=np.arctan2(Y-iy,X-ix);r=np.hypot((X-x)/62,(Y-y+1)/(54*max(1,ap*.95)));H=np.sqrt(np.clip(1-r*r,0,1))*46+rm_(6,seme)*.7;p=fondi(('#f6eedc','#bcaaa2','#4c3246'),('#d87a6a','#903a34','#2c0c1a'),np.clip(sm(24,60,d)*.85+.2*rm_(9,seme+1),0,1));rb=ri*(1+.10*np.sin(an*5+seme)+.07*np.sin(an*9+2));bu=np.clip((rb-d)*KAP[F]+.5,0,1);p=fondi(p,('#fffaf0','#d8ccc4','#6a5868'),np.exp(-((d-rb-3)/3.4)**2)*.9)
    C=luci(H,p,base=.46,forza=.48,cavo=0,seme=seme+2);om=sfoca(np.roll(1-m,int(10*KAP[F]),0),6);C=C*(1-np.clip(om*1.15,0,.78))[...,None];s=immagine(C,m);R=random.Random(seme);w=''
    for k in range(ve):h=(k+R.uniform(.0,1.))*6.283/ve;z=R.uniform(-.22,.22);n_=R.uniform(6,20);w+=brush([(x+math.cos(h)*60,y+math.sin(h)*32*max(1,ap)),(ix+math.cos(h+z)*(ri+n_+16)+R.uniform(-3,3),iy+math.sin(h+z)*(ri+n_+8)),(ix+math.cos(h-z)*(ri+n_+6),iy+math.sin(h-z)*(ri+n_+2)),(ix+math.cos(h+z*.5)*(ri+n_),iy+math.sin(h+z*.5)*(ri+n_*.7))],R.uniform(1.8,2.8),.02,.8,'#a02a24',.85)
    for h,l in((.5,17),(2.4,22),(3.5,24),(4.4,12),(5.7,20))[:3 if F==2 else 5]:l*=ri/19;w+=brush([(ix+ri*math.cos(h),iy+ri*math.sin(h)),(ix+(ri+l*.5)*math.cos(h+.14),iy+(ri+l*.5)*math.sin(h+.14)),(ix+(ri+l)*math.cos(h-.05),iy+(ri+l)*math.sin(h-.05))],3.,.04,.7,INK,.92)
    s+=clip(D,w+contorno(bu,3.4,seme+3)+immagine(vuoto()*(1-(.94 if not bu_stelle else .7)*np.clip(sfoca(np.roll(np.roll(1-bu,4,0),3,1),3)*1.3+(0 if bu_stelle else .7),0,1)[...,None]),bu)+(stella(*T_((ix+2,iy+2)),4.6)+''.join('<circle cx="%.1f" cy="%.1f" r="%s" fill="#fff"/>'%(*T_((ix+a,iy+b)),q) for a,b,q in((-7,-4,1.1),(-3,8,1.),(7,-7,1.))) if bu_stelle else ''))
    P=A[:5];s+=brush(P,14 if ap<1 else 11.5,.10,.10)+brush(A[4:]+[A[0]],6.4,.15,.15)+brush([(a+1,b+6) for a,b in A[4:]+[A[0]]],4.2,.25,.25,'#d89084',.9);e=max(0,25*(ap-1));s+=brush([(x-v*58,y-8),(x-v*36,y-29-e),(x-v*4,y-39-e),(x+v*30,y-35-e),(x+v*58,y-12)],5.6,.2,.25)
    L=cr(A[4:]+[A[0]],False);LP=cr(P,False)
    if F==3:
        for j in range(9):t=(j+.7)/9.6;a=at(L,t);z=8+5*math.sin(j*2.1+1);dx_=(.5-t)*24*v;q=[(a[0],a[1]+2),(a[0]+dx_*.35,a[1]+z*.55),(a[0]+dx_,a[1]+z+3)];s+=brush(q,4.4,.1,.55,INK)+brush([q[0],q[1]],1.6,.1,.5,'#c47c48')
    for j in range(8):t=(j+.7)/8.4;a=at(LP,t);s+=brush([(a[0],a[1]-5),(a[0]+v*(t-.5)*6,a[1]-10),(a[0]+v*(t-.5)*12,a[1]-15)],3.2,.05,.9,INK,.9)
    return s
def ciglio(P,w,verso=1):
    s=brush(P,w,.45,.22,INK,.96);C_=cr(P,False)
    for j in range(12):t=.08+j*.077;a=at(C_,t);s+=brush([(a[0],a[1]-2),(a[0]+5*verso,a[1]-9),(a[0]+11*verso,a[1]-13)],3.4,.05,.85,INK,.9)
    return s
T_=None
def occhi_f():
    global T_
    s='';T_=viso_v()
    if F<2:
        for i,(x,y) in enumerate(OCC):
            v=1 if i else -1;L=[(x+v*a,y+b) for a,b in((-52,5),(-29,18),(1,23),(30,18),(54,4))];s+=brush(L,9.5,.12,.12)+brush([(a+1,b+8) for a,b in L[1:4]],2.6,.3,.3,'#f4ecdc',.6)+brush([(x+v*a,y+b) for a,b in((-46,-14),(-22,-28),(6,-31),(32,-24),(54,-8))],4.4,.2,.3)
            s+=brush([(x+v*a,y+b) for a,b in((-48,-44),(-22,-58),(10,-63))],6,.3,.6,INK,.85)+brush([(x+v*a,y+b) for a,b in((30,-62),(60,-50),(84,-28))],5,.4,.5,INK,.80)
        # il gesso e' sceso dalle palpebre e si e' fermato li'
        for x,y,l,w in((474,412,46,15),(716,413,30,13)) if F==1 else ():H,mg,tt,u=tubo_h([(x,y),(x-2,y+l*.5),(x+1,y+l)],lambda t:w*(.7+.7*math.exp(-((t-.9)/.18)**2)),1.);s+=posa(luci(np.maximum(H,0),GESSO,base=.40,forza=.60,seme=1575,bagno=.5,luc=18),mg,3.2,1576,(2,4,4,.5))
    elif F==2:
        s+=occhio_f(0,.62,.80,-21,9,10,13,2100,0)+occhio_f(1,.92,.86,-22,9,10,13,2110,0)
        s+=ciglio([(414,362),(440,336),(482,330),(528,346),(562,372)],11.5)+ciglio([(780,352),(750,326),(706,322),(662,342),(628,370)],11.5,-1)
    else:
        s+=occhio_f(0,1.42,1.0,14,-14,13.5,13,2100,1)+occhio_f(1,1.50,1.0,13,-15,13.5,13,2110,1)
        s+=ciglio([(412,366),(432,340),(474,316),(520,304),(556,294)],12)+ciglio([(780,372),(762,342),(720,318),(674,308),(640,300)],12,-1)
    vista();return s
# ═══ LE BOCCHE
def labbro_f(P,W,q,v):
    H,ml,tt,u=tubo_h(P,W,.85);H=np.maximum(H,0)+np.sin(tt*52+u*2.4+rm_(30,q+5)*4)*.9*(F>1)+rm_(7,q)*(2.2 if F>1 else .8)+rm_(2.8,q+6)*.5;s=posa(luci(H,fondi(fondi(LABB,SASSO,np.clip(.66+.26*rm_(26,q+1),0,1)),GESSO,FRE[F]*.8),base=.29,forza=.62,cavo=.05,seme=q+2,bagno=.14,luc=20,viola=.15),ml,5,q+1,(3,6,6,.5));C_=cr(P,False);R=random.Random(q)
    for h in(.12,.26,.38,.50,.62,.74,.88) if F<2 else (.09,.17,.26,.35,.44,.53,.62,.71,.80,.90):a=at(C_,h+R.uniform(-.015,.015));w=W(h)*.5;s+=brush([(a[0],a[1]-v*w),(a[0]+R.uniform(-3,3),a[1]-v*w*.2),(a[0]+R.uniform(-3,3),a[1]+v*w*R.uniform(0,.7))],R.uniform(2.6,3.8),.06,.8,INK,.85)
    return s
def denti_f(BU,X,c,y0_,y1_,via,sem,vuoto_):
    D=cr(BU,True,8);m=masc(D);s=immagine(vuoto()*(1-(.80 if vuoto_ else .93)*np.clip(sfoca(np.roll(1-m,9,0),8)*1.3+(0 if vuoto_ else .5),0,1)[...,None]),m)+(clip(D,ORI['clip']([(0,0),(1200,0),(1200,1200),(0,1200)],stelle([T_(p) for p in D],9,5,(.9,1.8)))) if vuoto_ else '');t='';R=random.Random(sem)
    for r_ in(1,0):
        for i in range(len(X)-1):
            if (r_,i) in via:continue
            d=3*r_;a,b=X[i]+1+d,X[i+1]-1+d;q=(a+b)/2;e=c(q)[r_]+R.uniform(-2,2);y0=y1_(q) if r_ else y0_(q);z=-1 if r_ else 1;mt=masc(cr([(a,y0),(b,y0),(b+.6,(y0+e)/2),(b-1.8,e-2.4*z),(q+R.uniform(-3,3),e+1.5*z),(a+1.8,e-2.4*z),(a-.6,(y0+e)/2)],True,5))
            t+=posa(luci(gonfia(mt,13,90)+rm_(4,sem+i)*.8,fondi(DENTI,('#b89058','#684628','#2a1414') if (i+r_)%3 else SASSO,np.clip(.34+.3*rm_(12,sem+1+i),0,1)),base=.35,forza=.60,seme=sem+2+i+9*r_,cavo=.03,bagno=.3,luc=26),mt,4.4,sem+3+i,(2,4,4,.55))
    return D,m,s,t
def bocca_f():
    global T_
    T_=viso_v();v=lambda b,a:(lambda t:b+a*math.sin(math.pi*t)**.8)
    if F==1:   # chiusa: da li' hanno versato il gesso, ed e' traboccato
        s=labbro_f([(536,646),(566,650),(595,650),(624,648),(656,642)],v(7,14),870,1)+labbro_f([(530,640),(560,631),(584,625),(595,629),(606,625),(630,629),(662,636)],v(6,10),875,-1)+brush([(516,648),(538,642),(566,639),(595,640),(624,637),(652,638),(676,644)],7.8,.14,.14)+brush([(512,638),(505,651),(510,664)],4.4,.2,.4)+brush([(680,633),(687,645),(682,658)],4.4,.2,.4)
    if F==2:
        BU=[(504,644),(530,618),(566,608),(604,606),(644,600),(682,608),(676,634),(650,654),(608,664),(562,668),(524,662)];me=lambda q:638-(q-594)*.06;D,m,s,t=denti_f(BU,[506,526,547,569,592,615,637,658,680],lambda q:(me(q),me(q)+2),lambda q:598-(q-594)*.05,lambda q:676-(q-594)*.16,((1,6),),2200,0)
        s+=clip(D,t+nero(np.clip(sfoca(1-m,6)*1.5-.35,0,.8)*m,'#14060c'))+labbro_f([(498,654),(526,674),(566,680),(612,676),(656,664),(688,634)],v(8,11),1600,1)+labbro_f([(496,644),(526,608),(562,598),(590,597),(600,601),(612,595),(646,589),(690,604)],v(8,9),1605,-1)+brush([(488,632),(482,650),(490,668)],5.4,.2,.4)+brush([(698,592),(705,608),(698,626)],5.4,.2,.4)
    if F==3:
        BU=[(500,644),(520,606),(554,588),(596,583),(638,588),(672,606),(690,642),(672,662),(638,672),(594,674),(550,671),(516,660)];D,m,s,t=denti_f(BU,[506,530,555,581,607,633,659,684],lambda q:(622+abs(q-594)*.02,646-abs(q-594)*.02),lambda q:574+((q-594)/90)**2*14,lambda q:686-((q-594)/90)**2*8,((1,1),),2300,1)
        for x0,x1,w,z in((545,541,8,0),(636,642,9,1)):H,mg,tt,u=tubo_h([(x0,580),(x0+(x1-x0)*.3+2,608),(x0+(x1-x0)*.6-2,636),(x1,674)],lambda t:w*(.62+1.9*(abs(t-.5)*2)**2.6),1.);t+=posa(luci(np.maximum(H,0)+rm_(5,1590+z)*.8,GESSO,base=.36,forza=.62,cavo=.04,seme=1591+z,bagno=.2),mg,4,1592+z,(3,5,5,.6))
        s+=clip(D,t+nero(np.clip(sfoca(1-m,6)*1.5-.35,0,.8)*m,'#14060c'))+labbro_f([(492,642),(516,664),(552,679),(594,684),(638,680),(676,664),(698,638)],v(9,12),1600,1)+labbro_f([(494,648),(512,608),(550,584),(584,577),(597,581),(610,577),(642,582),(678,604),(698,646)],v(9,10),1605,-1)
    vista();return s
# ═══ LA PRIMA CREPA: un guscio che si apre, e un occhio solo che ci arriva dietro
BUF=[(640,96),(652,118),(672,114),(684,136),(708,132),(724,128),(742,148),(738,172),(764,190),(760,216),(782,238),(770,262),(776,286),(752,304),(750,326),(730,344),(724,366),(712,340),(696,328),(692,300),(668,288),(660,262),(640,244),(648,216),(628,196),(642,170),(630,146),(644,124)]
CREF=(([(724,366),(734,392),(752,410),(756,440),(746,470),(756,500)],7),([(756,440),(776,452),(782,474)],4.6),([(640,244),(616,238),(604,218)],5.4),([(628,196),(600,190),(588,166)],5),([(770,262),(794,272),(800,292)],5),([(692,300),(676,312),(668,326)],4.6))
def crepa_f():
    T=viso_v();b=masc(BUF);dx,dy=13,10;v=b*np.roll(np.roll(b,-dx,1),-dy,0);R=random.Random(23);A=TAC[1:6];v=v*(1-masc(TAC+[(714,150),(684,154),(646,140),(632,120)])*b)
    Hs=rm_(3,1561)*2+rm_(7,1562)*3;Cs=ORI['luci'](Hs-XX0*.45-YY0*.30,fondi(GESSO,('#e8dcc4','#9c8676','#352634'),np.clip(.35+.3*rm_(9,1563),0,1)),base=.50,forza=.5,cavo=.09,seme=1564);Cs=scur(Cs,.55*sm(.45,1.,sfoca(v,5)));s=immagine(Cs,b)
    om=np.clip(sfoca(np.roll(np.roll(1-b,9,0),7,1),9)*1.2,0,1);C=vuoto()*(1-.88*om[...,None]);s+=contorno(v,4,1565)+immagine(C,v);D=[(x-15,y-12) for x,y in BUF]
    q=clip(D,alone(706,238,52,40,'#ff9a20',.62)+ORI['clip']([(0,0),(1200,0),(1200,1200),(0,1200)],stelle([T(p) for p in D],12,31,(.7,1.4),(((*T((706,238)),30)),)))+occhiaccio(704,236,36,24,-6,1580));s+=clip(BUF,q)
    W=[(650,136),(670,160),(700,166),(716,188)];s+=clip(BUF,brush(W,9,.05,.1,INK)+brush(W,5,.05,.12,'#8c4826')+brush([(x-1.2,y-1.2) for x,y in W],1.8,.2,.3,'#e8aa70',.9))
    q=BUF+BUF[:1]
    for a,c in zip(q,q[1:]):h=((a[0]+c[0])/2+R.uniform(-2,2),(a[1]+c[1])/2+R.uniform(-2,2));s+=brush([a,h,c],R.uniform(5.6,8),.06,.06,INK,.97)+brush([(a[0]-1,a[1]),(a[0]+1.4,a[1]+.6)],6,.3,.3,INK)
    for _ in range(20):i=R.randrange(8,16);a,c=q[i],q[i+1];t=R.random();x,y=a[0]+(c[0]-a[0])*t,a[1]+(c[1]-a[1])*t;l=R.uniform(7,14);s+=brush([(x,y),(x-l*.5,y-l*.32),(x-l,y-l*.66)],2.6,.05,.8,INK,.8)
    vista();return s
# ═══ I FERRI CHE BUCANO
def lato(n,k=.99):P,W=TUB[F][n][:2];return [off(P,W,t,-k) for t in np.linspace(.02,.995,26)]+[off(P,W,t,k) for t in np.linspace(.995,.02,26)]
def sulla_pelle(s):   # tutta la pelle insieme: le crepe non escono dal bordo
    import pezzi;T=viso_v();h=[T(p) for p in cr(TI,True,5)];vista();i=pezzi.nuovo();return f'<clipPath id="c{i}"><path d="'+''.join(path(q) for q in [h]+[lato(n) for n in range(3)])+f'"/></clipPath><g clip-path="url(#c{i})">{s}</g>'
def spine_f():
    s='';R=random.Random(43)
    for x,y,h,n,l,ap in sorted(ferri(),key=lambda q:q[1]):
        if F==2:   # la pelle salta: raggi di crepa e una scaglia bianca
            for k in range(3):a=k*2.09+R.uniform(-.7,.7);e=R.uniform(12,30);q=[(x,y),(x+e*.5*math.cos(a+.2),y+e*.5*math.sin(a+.2)),(x+e*math.cos(a),y+e*math.sin(a))];s+=sulla_pelle(brush([(u-1.6,w-1.2) for u,w in q],1.8,.1,.7,'#f4ecdc',.55)+brush(q,2.8,.05,.8,INK,.92))
        s+=f'<ellipse cx="{x:.1f}" cy="{y:.1f}" rx="{6.6 if F==3 else 4.4}" ry="{5.6 if F==3 else 3.8}" fill="{INK}"/>'
        if F==3:
            for k in range(4):a=R.uniform(0,6.28);s+=brush([(x,y),(x+8*math.cos(a),y+7*math.sin(a))],2.3,.1,.5,'#d8c8a8',.8)
        for k in sorted(range(n),key=lambda k:-abs(k-(n-1)/2)):c=k-(n-1)/2;z=math.radians(h+c*(ap+R.uniform(-9,9)));e=l*R.uniform(.78,1.05)*(1.12 if abs(c)<1 else .78);s+=spina(x,y,z,e,R.uniform(-.30,.30),.92 if F==2 else .86)
        s+=f'<circle cx="{x-.5:.1f}" cy="{y-.7:.1f}" r="2.600" fill="#5e2c18"/>'
    return s
def artigli():   # i cinque ferri che saranno le dita: escono dalla cima, ancora intera
    P,W=TUB[3][2][:2];cx,cy=off(P,W,.90,0);s='';R=random.Random(6)
    for h,r,l,w,cu in((-164,36,52,11,.75),(-128,34,82,12.5,.80),(-92,33,96,13,.85),(-54,34,80,12.5,.95),(-14,37,50,11,1.0)):
        a=math.radians(h);x,y=cx+r*math.cos(a)*1.02,cy+r*math.sin(a)*.98
        for k in range(5):z=a+math.pi+(k-2)*.62+R.uniform(-.2,.2);e=R.uniform(12,28);q=[(x,y),(x+e*.5*math.cos(z+.2),y+e*.5*math.sin(z+.2)),(x+e*math.cos(z),y+e*math.sin(z))];s+=clip(lato(2),brush(q,3.2,.05,.75,INK,.92))
        q=[(x-6*math.cos(a),y-6*math.sin(a)),(x+l*.4*math.cos(a+cu*.2),y+l*.4*math.sin(a+cu*.2)),(x+l*.8*math.cos(a+cu*.6),y+l*.8*math.sin(a+cu*.6)),(x+l*math.cos(a+cu),y+l*math.sin(a+cu))];C_=cr(q,False);A=[at(C_,k) for k in np.linspace(0,1,8)]
        s+=f'<ellipse cx="{x:.1f}" cy="{y:.1f}" rx="8" ry="7" fill="{INK}"/>'+brush([(u+4,v+7) for u,v in A],w*.8,.05,.3,'#0c0614',.35)+brush(A,w,.03,.30,INK)+brush(A,w*.60,.03,.30,'#8a4524')+brush([(u-1.3,v-1.5) for u,v in A],w*.2,.1,.35,'#eab07a',.95)+brush(A[5:],w*.30,.5,.4,'#f2dcb0')
        for k in np.linspace(.16,.72,int(l/9)):u,v=at(C_,k),at(C_,min(1,k+.03));d=math.dist(u,v);n=(-(v[1]-u[1])/d,(v[0]-u[0])/d);s+=brush([(u[0]-n[0]*w*.33-1.2,u[1]-n[1]*w*.33),(u[0]+n[0]*w*.33+1.2,u[1]+n[1]*w*.33)],2.3,.1,.1,INK,.82)
    return s
# ═══ IL BOCCIO: il fiore e' ancora avvitato su se stesso, e dalle fessure esce gia' la luce
def boccio():
    if F==2:P,W=TUB[2][1][:2];x,y=off(P,W,.93,0);vista((0,0),(x+1,y-2),.64,4)
    else:P,W=TUB[3][1][:2];x,y=off(P,W,1,0);vista((0,0),(x,y),1.16,-5)
    X,Y=g.XX,g.YY;s='';luce=1. if F==3 else .75
    PE=(([(-4,14),(-20,-40),(-12,-100),(12,-152)],46,.16),([(14,14),(40,-30),(38,-84),(14,-136)],50,.10),([(-18,14),(-42,-30),(-30,-84),(9,-132)],54,.0),([(20,16),(38,-10),(38,-52),(16,-106)],46,.12),([(-16,18),(-26,-16),(-6,-66),(25,-106)],58,.0),([(8,18),(18,-6),(20,-34),(34,-70)],40,.06))
    k0=masc(cr([(-34,16),(-42,-30),(-28,-84),(4,-120),(30,-84),(42,-30),(34,16)],True,5));s+=immagine(np.zeros((N,N,3),np.float32)+esa('#c8600c'),k0)
    for i,(P,L_,om) in enumerate(PE):
        R=random.Random(60+i);C_=cr(P,False);w=lambda t:L_/2*float(np.interp(t,[0,.2,.45,.7,.88,1],[.70,.96,1.,.72,.34,.02]))*(1+.05*math.sin(t*34+i))
        def f(t,u):a,b=at(C_,max(0,t-.02)),at(C_,min(1,t+.02));l=math.dist(a,b);c=at(C_,t);return (c[0]-(b[1]-a[1])/l*u*w(t),c[1]+(b[0]-a[0])/l*u*w(t))
        q=cr([f(t,-1) for t in np.linspace(0,1,10)]+[f(t,1) for t in np.linspace(1,0,10)[1:]],True,3);m=masc(q,2);e=sfoca(m,4);H=gonfia(m,17,170);sg,d,t_,z=lin([f(t,0) for t in np.linspace(0,1,7)],int(L_)+6);T=np.zeros((N,N),np.float32);U=T.copy();T[sg]=t_;U[sg]=d*z
        H=H-6*np.exp(-(U/4)**2)*sm(1.,.7,T)+np.sin(U*.62+rm_(16,2430+i)*1.2)*1.3+rm_(5,2440+i)*1.;C=luci(H,fondi(('#b4a4ff','#43379c','#100a2c'),('#efe6ff','#9c88d8','#2c1c54'),np.clip(sm(.93,.62,e)+.14*rm_(12,2450+i),0,1)),base=.30,forza=.68,cavo=.035,seme=2460+i,viola=.2,bagno=.12,luc=22)
        C=scur(C,om+.40*sm(6,46,X)+.42*sm(-26,18,Y));u_=U/np.maximum(np.interp(T,[0,.2,.45,.7,.88,1],[w(q) for q in(0,.2,.45,.7,.88,1)]),3);C=accendi(C,luce*np.clip(1.15*sm(.25,1.,-u_)*sm(.92,.55,T)+.20*sm(-70,10,Y),0,1.2));s+=posa(C,m,5.6,2470+i,(4,7,6,.62))
        k_=brush([f(t,0) for t in np.linspace(.06,.84,6)],3.2,.15,.5,INK,.85)
        k_+=brush([f(t,-.93) for t in np.linspace(.06,.86,8)],4.6,.2,.5,'#ffd27a',.95)
        for j in range(9 if F==3 else 5):t=.14+j*(.085 if F==3 else .15);v=1;l=R.uniform(.30,.65);k_+=brush([f(t,v*.99),f(t-.02,v*(1-l*.5)),f(t-.05,v*(1-l))],2.7,.03,.9,INK,.80)
        s+=clip(q,k_)
    # la punta di gesso che il fiore ha sfondato: lembi che nascono dal braccio, senza taglio sotto
    giu=sm(60,16,Y)
    for i,P in enumerate(([(-42,60),(-47,34),(-55,10),(-70,-16),(-66,-34),(-54,-30),(-50,-42),(-40,-28),(-34,-6),(-20,8),(-12,34),(-10,60)],[(42,60),(47,34),(56,8),(68,-14),(60,-30),(50,-24),(44,-36),(36,-14),(28,4),(16,16),(10,36),(8,60)],[(-38,60),(-36,30),(-32,12),(-20,-2),(-16,-18),(-6,-14),(2,-30),(10,-12),(20,-8),(26,10),(36,26),(38,60)])):
        R=random.Random(i+9);P=[(x+R.uniform(-1.6,1.6),y+R.uniform(-1.6,1.6)) for x,y in P];mk=masc(cr(P,True,3),2);e=sfoca(mk,4);C=luci(gonfia(mk,15,150)+rm_(9,2410+i)*2.6+grana_(2413+i,1.),fondi(fondi(SASSO,OLIVA,np.clip(.45+.3*rm_(30,2416+i),0,1)),GESSO,np.clip(sm(.84,.5,e)*.95*sm(24,4,Y)+.08+FRE[F]*.45,0,.92)),base=.30,forza=.68,cavo=.045,seme=2419+i,viola=.25);C=scur(C,.22*(i==1)+.30*sm(30,60,X)*(i==1))
        k=sfoca(mk,4.6);s+=nero(np.clip(sfoca(np.roll(np.roll(mk,4,0),3,1),5)*.5,0,1)*giu,'#0c0514')+immagine(np.zeros((N,N,3),np.float32)+esa(INK),np.clip((k-.13)*9,0,1)*giu)+immagine(C,mk*giu);k_='';cx=sum(p[0] for p in P)/len(P);top=min(P,key=lambda p:p[1])
        k_+=brush([(top[0]+2,top[1]+4),(top[0]+(3 if i==2 else -4 if i else 5),4),(cx,24)],3.2,.1,.7,INK,.85)
        for _ in range(9):x,y=cx+R.uniform(-16,22),R.uniform(-20,28);l=R.uniform(7,15);k_+=brush([(x,y),(x+l*.4,y+3),(x+l,y+4)],2.7,.05,.9,INK,.78)
        s+=clip(cr(P,True,3),k_)
    vista();return s
# ═══ LA POLVERE: prima un mucchio intero con dentro lo stampo, poi le sponde che ha rotto venendo su
POL=('#b4b6c6','#686a84','#1d1b36')
DU=[(368,906),(378,862),(394,818),(402,770),(428,728),(438,676),(462,640),(478,596),(516,572),(540,540),(584,532),(626,518),(664,540),(700,554),(724,598),(752,624),(762,676),(786,716),(794,770),(818,808),(824,864),(834,906)]
def orlo_buco():   # il profilo dello stampo, sbeccato
    R=random.Random(12);C=cr(TI,True,3);return [(x+R.uniform(-5,5),y+R.uniform(-5,5)) for x,y in C]
def duna():
    vista();O=orlo_buco();m=masc(cr(DU,False,6));H=ORI['gonfia'](m,110,1500)+rm_(40,2500)*7+rm_(13,2501)*4.4+grana_(2502,1.5)+2.6*np.sin(YY*.12+rm_(50,2503)*4+XX*.02)
    T=viso_v();md=masc(O,3);bs=sfoca(md,8);H=H+11*np.exp(-((bs-.26)/.13)**2)*(1-md)
    CR=[[(414,178),(380,150),(366,110)],[(376,306),(336,300),(306,316)],[(412,518),(372,540),(352,576)],[(724,132),(760,96),(756,60)],[(818,332),(858,322),(884,340)],[(784,540),(826,566),(838,604)],[(560,98),(552,60),(566,34)],[(458,628),(424,654),(414,690)]]
    for q in CR:solco(H,q,7,17,0,.02,.7)
    p=fondi(POL,OLIVA,np.clip(.22+.3*rm_(40,2504),0,1));C=ORI['luci'](H,p,base=.30,forza=.68,cavo=.045,seme=2505,viola=.25);vista();C=scur(C,.42*sm(700,840,XX+rm_(20,2506)*10)+.45*sm(800,890,YY));s=posa(C,m,9,2507,(10,16,14,.6))
    # dentro: il viso alla rovescia. La luce entra di sbieco e tocca solo la parete lontana
    viso_v();mt,Hv=rilievo_viso();Hc=-np.maximum(Hv,-20)*1.12*KAP[0]+rm_(12,2510)*2.+grana_(2511,.9);C=ORI['luci'](Hc,fondi(fondi(POL,VIOLA,.45),OLIVA,np.clip(.1+.2*rm_(30,2512),0,1)),base=.25,forza=.74,cavo=.05,seme=2513,viola=.18);om=np.clip(sfoca(np.roll(np.roll(1-md,20,0),15,1),13)*1.35,0,1);C=scur(C,.94*om+.16,.95);s+=immagine(C,md);k_=''
    for q,w,h,l in pieghe():k_+=brush(q,w*.9,.2,.45,INK,.80)
    k_+=brush([(560,360),(566,420),(548,486),(540,512)],6,.3,.3,INK,.85)+brush([(642,494),(650,510),(640,526)],6,.2,.3,INK,.85)+brush([(566,530),(594,540),(622,530)],5.6,.2,.2,INK,.85)
    # occhi e bocca vanno piu' giu': li' sotto non c'e' il fondo
    for P,n,sd in(([(446,404),(462,382),(494,372),(530,376),(552,396),(536,416),(500,424),(466,420)],5,3),([(638,398),(658,376),(692,372),(728,382),(744,402),(724,420),(690,424),(656,416)],5,4),([(516,632),(536,604),(566,594),(594,600),(624,594),(656,604),(678,634),(656,656),(622,666),(590,668),(554,664),(530,652)],8,6)):
        q=cr(P,True,7);mb=masc(q);k_+=contorno(mb,7,2520+n)+immagine(vuoto()*(1-.80*np.clip(sfoca(np.roll(np.roll(1-mb,7,0),5,1),6)*1.4,0,1)[...,None]),mb)+ORI['clip']([T(p) for p in q],stelle([T(p) for p in q],n,sd,(1.,1.9)))+brush([q[i] for i in range(int(len(q)*.52),int(len(q)*.96),3)],2.6,.3,.3,'#d8daf0',.65)
    for j in range(26):R=random.Random(j);y=170+j*20;x=float(np.interp(y,[132,196,280,332,386,436,490,540,594,644,686],[724,782,812,818,806,822,808,784,772,746,706]))-8;l=R.uniform(14,34);k_+=brush([(x,y),(x-l*.5,y+2),(x-l,y+6)],3.8,.03,.9,INK,.7)
    s+=clip(O,k_);q=O+O[:1];s+=''.join(brush([a,((a[0]+b[0])/2+1,(a[1]+b[1])/2-1),b],9.5 if (a[0]<596 and a[1]<560) or a[1]<200 else 6,.02,.02,INK,.96) for a,b in zip(q,q[1:]))
    s+=brush([(x+5,y+6) for x,y in O[14:44]],3.6,.3,.3,'#e4e6f6',.75)
    s+=ORI['clip'](cr(DU,False,6),''.join(brush([(x-2.6,y-2) for x,y in q],3.4,.05,.6,'#d8dcf0',.6)+brush(q,7,.03,.75,INK,.94) for q in CR))
    vista();return s+tratti_duna(DU,2600,46)
def tratti_duna(P,seme,n):   # la china sulla polvere: archetti, tratteggio a destra, sassolini
    R=random.Random(seme);D=dentro(cr(P,False,6));s='';T=viso_v();vista();tv=dentro([T(p) for p in orlo_buco()]) if F==0 else (lambda x,y:False);c=0
    while c<n:
        x,y=R.uniform(372,830),R.uniform(560,890)
        if not D(x,y) or not D(x-14,y) or not D(x+14,y) or tv(x-20,y) or tv(x+20,y) or tv(x,y):continue
        c+=1;l=R.uniform(7,15);s+=brush([(x-l,y+2),(x,y-1),(x+l,y+3)],3,.3,.7,INK,.72) if c%4 else f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{R.uniform(1.4,3):.1f}" fill="{INK}" opacity=".85"/>'
    E=[p for p in cr(P,False,6) if p[0]>690 and p[1]<880]
    for i in range(0,len(E),1):x,y=E[i];l=R.uniform(16,40);s+=brush([(x-3,y+2),(x-l*.6,y+8),(x-l,y+16)],4,.03,.9,INK,.88)
    return s
SPO=[(368,906),(374,862),(382,820),(398,786),(422,770),(444,784),(466,774),(484,796),(498,828),(536,856),(580,866),(620,868),(660,858),(696,834),(706,806),(724,782),(746,772),(766,788),(790,778),(806,812),(822,862),(834,906)]
def sponde():
    R=random.Random(31);Q_=[(x+R.uniform(-4,4),y+R.uniform(-4,4)) for x,y in cr(SPO,False,5)];m=masc(Q_);xs,ys=zip(*sorted(Q_));z=np.clip(YY-np.interp(XX,xs,ys).astype(np.float32),0,90);H=ORI['gonfia'](m,60,700)+10*np.exp(-((z-9)/8)**2)+rm_(30,2700)*5+rm_(12,2701)*4+grana_(2702,1.4)
    for q in([(444,784),(438,812),(452,840)],[(400,790),(410,822),(402,852)],[(766,788),(772,820),(758,846)],[(712,800),(722,828),(716,856)]):solco(H,q,7,16,0,.02,.6)
    C=luci(H,fondi(POL,OLIVA,np.clip(.22+.3*rm_(40,2703),0,1)),base=.30,forza=.68,cavo=.045,seme=2704,viola=.25);C=scur(C,.40*sm(700,840,XX+rm_(20,2706)*10)+.45*sm(810,890,YY));s=nero(np.clip(sfoca(np.roll(m,-10,0),8)*.75,0,1)*masc([T_f(p) for p in TI]),'#0c0514')+posa(C,m,8,2705,None)
    for q in([(444,784),(438,812),(452,840)],[(400,790),(410,822),(402,852)],[(766,788),(772,820),(758,846)],[(712,800),(722,828),(716,856)]):s+=brush([(x-2.4,y) for x,y in q],3.2,.05,.6,'#d8dcf0',.6)+brush(q,6.4,.03,.75,INK,.94)
    return s+tratti_duna(SPO,2710,24)
def T_f(p):T=viso_v();q=T(p);vista();return q
def colata():   # il gesso di troppo: esce dallo stampo, passa sull'orlo del casco e si ferma li'
    s=''
    for i,P in enumerate(([(376,884),(392,866),(420,856),(446,858),(468,846),(496,848),(516,856),(546,852),(574,860),(604,862),(636,856),(662,852),(690,856),(712,846),(738,850),(762,846),(784,856),(806,866),(824,884),(827,902),(820,916),(811,908),(806,894),(796,898),(795,922),(799,944),(790,960),(777,956),(774,938),(776,914),(768,902),(756,904),(749,916),(739,912),(734,902),(700,899),(650,904),(600,906),(550,904),(500,901),(476,904),(473,922),(463,928),(453,920),(450,908),(441,912),(440,940),(446,972),(441,998),(426,1006),(412,996),(411,972),(418,944),(414,914),(404,912),(400,930),(389,936),(379,926),(380,906)],)):
        q=cr(P,True,6);m=masc(q);H=gonfia(m,16,240)+rm_(24,2800+i)*3.+2.4*np.sin((YY-860)*.30+rm_(40,2807)*2.6)*sm(905,890,YY)+rm_(5,2801+i)*.6;C=luci(H,fondi(GESSO,SASSO,np.clip(.16+.3*rm_(20,2802+i),0,1)),base=.34,forza=.66,cavo=.04,seme=2803+i,bagno=.45,luc=16,viola=.25);s+=posa(scur(C,.62*np.exp(-(np.maximum(0,YY-864+((XX-606)/110)**2*20)/11)**2)*sm(150,90,np.abs(XX-606))+.24*sm(890,906,YY)*sm(960,920,YY)+.34*sm(700,810,XX)),m,6.4,2804+i,(5,9,8,.62));R=random.Random(i+4);k_=''
        for _ in range(12):x,y=R.uniform(min(p[0] for p in P),max(p[0] for p in P)),R.uniform(856,960);l=R.uniform(8,18);k_+=brush([(x,y),(x+l*.5,y+2),(x+l,y+1)],2.6,.2,.8,INK,.7)
        s+=clip(q,k_)
    return s
def crepe_vetro():   # nella visiera la prima crepa arriva insieme a quella della testa
    R=random.Random(8);s='';X,Y=506,1024;G=[]
    for h,l in((.10,96),(.95,52),(2.0,58),(2.75,84),(3.75,70),(4.5,56),(5.35,88)):
        x,y=X,Y;q=[(x,y)];d=0
        while d<l:e=R.uniform(15,30);h+=R.uniform(-.22,.22);x+=e*math.cos(h);y+=e*.74*math.sin(h);d+=e;q.append((x,y))
        G.append(q)
    for q in G:
        Q_=[p for a,b in zip(q,q[1:]) for p in(a,((a[0]*.6+b[0]*.4),(a[1]*.6+b[1]*.4)),((a[0]*.15+b[0]*.85),(a[1]*.15+b[1]*.85)))]+[q[-1]];s+=brush([(x-2.2,y-1.8) for x,y in Q_],2.8,.02,.7,'#ffe9b0',.90)+brush(Q_,4.4,.02,.8,INK,.95)
    for i,j,k in((0,1,1),(1,2,1),(3,4,1),(4,5,2),(6,0,1),(5,6,1)):
        a,b=G[i][min(k,len(G[i])-1)],G[j][min(1,len(G[j])-1)];s+=brush([(a[0]-1.4,a[1]-1.4),(b[0]-1.4,b[1]-1.4)],1.9,.1,.1,'#ffe9b0',.85)+brush([a,b],3.2,.1,.1,INK,.92)
    a,b,c=G[6][1],G[0][1],(X,Y);return s+f'<path d="M{a[0]:.1f} {a[1]:.1f}L{b[0]:.1f} {b[1]:.1f}L{c[0]} {c[1]}Z" fill="#12060e" stroke="#ffe9b0" stroke-width="1.4"/>'
# ═══
def zeppe_f():return zeppe()
def parti(f):
    B=[g.dietro,g.polvere]
    return B+[[duna,g.cumulo],[corpo_f,segni_f,occhi_f,bocca_f,sponde],[corpo_f,segni_f,occhi_f,bocca_f,spine_f,boccio,g.cumulo],[corpo_f,segni_f,occhi_f,crepa_f,bocca_f,spine_f,artigli,boccio,g.cumulo]][f]+[g.tubo,g.casco]+([colata] if f==1 else [])+[g.zeppe]
def fai(a):
    global F,_f
    f,k=a
    if f!=F:F=f;_f=None
    g.VIS.update(scr=SCRITTE[F],pieno=PIENO[F],foro=False,crepe=crepe_vetro if F==3 else None,briciole=(1,2) if F==3 else ());vista()
    import pezzi;pezzi.nid[0]=9700000+f*60000+k*3000;random.seed(7300+f*40+k);Q.seed(7350+f*40+k);return '<g transform="translate(0,-2)">'+parti(f)[k]()+'</g>'
if __name__=='__main__':
    from multiprocessing import Pool
    for f in [int(a) for a in sys.argv[1:]] or range(4):
        with Pool(4) as p:salva(f'strati/gesso-{f}.svg',1200,1200,''.join(p.map(fai,[(f,k) for k in range(len(parti(f)))],chunksize=1)))
