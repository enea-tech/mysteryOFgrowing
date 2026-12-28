# Cosimo Spento (Luna Storta): il becchino delle stelle. Un vecchio di pietra lunare che seppellisce le stelle morte. Una era ancora calda: non l'ha sepolta, se l'e' chiusa nel petto.
# Le stelle, quando muoiono, chiudono le braccia come i ragni. Quella viva invece si tiene stretta alle sue costole. Tutta la luce calda viene da li'. python3 cosimo.py [pezzi] -> strati/cosimo.svg
import sys
from crateria import *
from ottavio import snodi
import ottavio,luna_pezzi
from palpebre import palp,chiuso
nero=__import__('fumetto').nero
VI=.25*esa('#5a4ab0');LETT={**LET,**luna_pezzi.LET};LABB=('#a08894','#584656','#1c1020')
def scur(C,b,t=.80):return C*(1-np.clip(b,0,t)[...,None]*(1-VI))
def ga_(x,y,a,b,e=1.):return np.exp(-(((XX-x)/a)**2+((YY-y)/b)**2)**e)
# ═══ LA LUCE: parte dalla stella, passa tra le costole, cala con la distanza
SX,SY=664.,962.
DS=np.hypot(XX-SX,YY-SY)
SUM=(648,912)   # lo sterno finisce qui
COD=[([(588,836),(640,818),(704,822),(760,848),(806,890)],25),([(590,894),(644,872),(708,874),(764,898),(808,940)],26),([(594,956),(612,949),(630,944)],26),([(594,1034),(646,1022),(704,1026),(754,1042),(800,1070)],25),([(600,1084),(648,1078),(698,1084),(744,1102),(784,1126)],21)]
CO2=([(796,1000),(764,972),(734,955)],25)   # l'altro pezzo della terza costola, quella rotta
COS=[([(572,842),(540,832),(506,846),(470,880)],24),([(570,898),(534,886),(498,902),(462,940)],26),([(570,956),(534,944),(498,960),(464,996)],26),([(574,1014),(538,1004),(504,1018),(470,1052)],24),([(580,1066),(548,1060),(518,1074),(490,1102)],21)]
_g=None
def grata():   # quello che la luce trova davanti: costole e sterno
    global _g
    if _g is None:
        m=np.zeros((N,N),np.float32)
        for P,w in COD+[CO2]+COS:m=np.maximum(m,tubo_h(P,lambda t:w,1.)[1])
        _g=np.maximum(m,tubo_h([(580,790),(580,900),(588,1000),(596,1090)],lambda t:34,1.)[1])
    return _g
def proietta(m,k):   # l'ombra delle costole, ingrandita dalla distanza
    return np.asarray(Image.fromarray(m.astype(np.float32),'F').transform((N,N),Image.AFFINE,(1/k,0,SX*(1-1/k),0,1/k,SY*(1-1/k)),Image.BILINEAR))
def righe(k=3.3,s=9.):return sfoca(proietta(grata(),k),s)
def cala(r0=130.,l=430.,e=1.35):return np.exp(-(np.maximum(0,DS-r0)/l)**e)
def scalda(C,e):   # la luce della stella si somma: bianca vicino, oro, poi rossa lontano
    e=np.clip(e,0,1.7)[...,None];v=cala(60,330)[...,None];col=(esa('#ff6a1e')*(1-v)+esa('#ffc65a')*v);col=col*(1-np.clip(e-.75,0,.6))+esa('#fff2c4')*np.clip(e-.75,0,.6);return 1-(1-C)*(1-np.clip(col*np.clip(e,0,1),0,1))
def rendi(H,m,p,base=.27,forza=.62,lampo=1.,zl=170.,k=3.3,s=9.,riga=.62,bagno=.08,luc=20,cavo=.040,viola=.26,seme=1,copre=None,r0=130.,l=430.,alb=.80,scuro=None):   # luna fredda dall'alto, stella calda dal petto
    H=riempi(H,m);C=luci(H,p,base=base,forza=forza,cavo=cavo,seme=seme,viola=viola,bagno=bagno,luc=luc,scuro=scuro);nx,ny,nz=normali(sfoca(H,1.6));lx,ly=SX-XX,SY-YY;r=np.sqrt(lx*lx+ly*ly+zl*zl);K=np.clip((nx*lx+ny*ly+nz*zl)/r+.02,0,1)
    K=K*cala(r0,l)*lampo*(1-riga*righe(k,s));cv=np.clip((sfoca(H,6)-H)*.05,0,.6);K=K*(1-cv)
    if copre is not None:K=K*(1-copre)
    A=rampa(p,np.zeros((N,N),np.float32)+alb);A=.35+.65*A/np.maximum(A.max(-1,keepdims=True),.2);C2=scalda(C,K*1.25);return np.clip(C+(C2-C)*A,0,1)
# ═══ LA TESTA: lunga, scavata, un cranio con poca pietra sopra. Orecchie da vecchio e barba colata: e' la stessa pietra, scesa goccia a goccia in quattro miliardi di anni
TESTA=cr([(604,58),(664,64),(720,90),(762,134),(784,190),(790,250),(782,302),(787,352),(796,396),(782,442),(758,486),(744,530),(738,580),(718,628),(690,664),(650,690),(606,700),(560,694),(516,670),(480,632),(460,584),(456,534),(440,488),(416,446),(406,398),(414,352),(418,302),(410,252),(414,192),(436,136),(480,90),(540,64)],True,6)
OCC=((508,352),(690,350))
ORE=([(424,352),(398,312),(362,300),(336,322),(326,366),(334,414),(352,452),(358,494),(376,528),(402,524),(414,488),(428,452)],[(778,352),(804,308),(842,296),(868,320),(876,362),(868,404),(850,440),(846,470),(832,488),(812,480),(800,456),(780,452)])   # la destra ha perso il lobo
GOC=[(468,536,466,628,30,18,0),(486,566,500,736,46,31,0),(515,592,512,682,30,21,0),(538,604,548,776,46,32,0),(568,616,564,712,34,24,0),(598,622,586,826,56,41,0),(631,618,640,742,34,26,0),(656,606,650,790,44,31,0),(684,590,690,694,32,22,0),(711,566,700,758,46,29,0),(731,536,727,682,32,21,0)]   # da dove parte, dove finisce, larga in alto, larga a meta'
PIEG=([(446,236),(500,220),(552,232),(598,244),(648,230),(704,220),(756,238)],8,20,9),([(454,196),(516,180),(572,192),(604,202),(648,190),(700,182),(746,200)],6.6,17,8),([(486,152),(540,140),(596,152),(660,144),(712,160)],5.4,12,6),\
     ([(586,286),(577,312),(584,342)],7.5,20,-6),([(616,284),(624,312),(616,340)],7.5,20,6),([(600,262),(602,298)],5,12,0),\
     ([(560,392),(536,410),(498,416),(456,398)],7.4,17,-9),([(548,424),(514,440),(470,430)],5.6,13,-7),([(640,390),(664,408),(702,414),(744,396)],7.4,17,9),([(654,422),(688,438),(732,428)],5.6,13,7),\
     ([(450,360),(432,350),(422,332)],5,12,-5),([(450,374),(432,374),(418,364)],4.6,10,-4),([(746,360),(764,350),(774,332)],5,12,5),([(748,374),(766,374),(780,364)],4.6,10,4),\
     ([(556,462),(522,488),(500,530),(494,574)],8,24,12),([(646,462),(680,486),(702,528),(708,570)],8,24,-12),([(446,440),(462,488),(478,540)],7,20,10),([(756,438),(740,486),(724,536)],7,20,-10),([(424,420),(438,464),(454,508)],5,13,5),([(776,418),(764,460),(750,502)],5,13,-5),\
     ([(556,592),(600,582),(648,590)],6.6,14,-7),([(524,560),(520,580),(526,598)],5,10,5),([(680,556),(686,576),(680,594)],5,10,-5)
CRA=((700,122,25,.80),(748,204,15,.8),(478,176,17,.8),(560,108,13,.8),(438,262,11,.8),(764,286,10,.8),(640,84,9,.6),(532,206,6,.9),(716,470,8,.8),(470,470,7,.8),(662,176,6,.9),(596,118,5,.9))
BOC=[(530,548),(552,538),(578,533),(602,539),(626,533),(650,537),(674,552)]
_f=None
def forma():
    global _f
    if _f is not None:return _f
    mt=masc(TESTA);H=np.where(mt>.02,gonfia(mt,136,2400),-1e3).astype(np.float32);m=mt.copy()
    for v,Q in zip((1,-1),ORE):   # le orecchie nascono dalla testa: stessa pelle, stesso rilievo
        o=masc(cr(Q,True,8));G=gonfia(o,30,700)+8;x0=np.mean([q[0] for q in Q]);H=np.where(o>.02,somma(H,np.where(o>.02,G,-1e3),20),H);m=np.maximum(m,o)
    V=np.zeros((N,N),np.float32)
    for v,(x,y) in zip((1,-1),OCC):
        X=lambda a:a if v>0 else 1198-a
        bozza(V,X(504),288,80,21,46,-7*v,2.4);bozza(V,X(446),304,40,20,22,30*v,2.2);bozza(V,x,y-2,70,46,-66,0,2.5);bozza(V,x,y,54,35,34,0,2.6);bozza(V,X(446),422,48,28,44,-24*v,2.2);bozza(V,X(474),516,34,62,-46,16*v,2.2);bozza(V,X(424),318,20,50,-30);bozza(V,X(540),160,70,60,10);bozza(V,X(466),240,40,60,-10);bozza(V,X(530),560,24,34,12)
    Hq,mq,tq,uq=tubo_h([(601,300),(607,346),(596,398),(592,446),(600,494)],lambda t:float(np.interp(t,[0,.3,.5,.75,1],[44,50,64,68,58])),1.)
    V+=np.where(mq>.01,np.clip(1-uq*uq,0,1)**1.35*np.interp(tq,[0,.2,.42,.62,.85,1],[8,34,54,58,66,40]),0);bozza(V,599,488,27,26,54,0,2.4);bozza(V,560,474,17,17,30,0,2.4);bozza(V,638,473,17,17,28,0,2.4)
    bozza(V,600,512,62,24,18);bozza(V,600,606,56,26,34,0,2.4);bozza(V,600,570,40,12,-14)
    # labbra sottili: quella di sotto sporge appena
    for q,w,h in(([(536,546),(570,527),(602,532),(632,527),(668,548)],20,12),([(546,556),(576,556),(604,559),(634,555),(662,558)],22,16)):s,d,t,z=lin(q,30);V[s]+=h*np.exp(-(d/(w*.52))**2)*punta(t,.25,.25)
    for q,w,h,l in PIEG:solco(V,q,w,h,l,.15,.25)
    solco(V,BOC,5.4,24,0,.20,.20);solco(V,[(531,546),(520,560),(516,576)],5,12,0,.45,.5);solco(V,[(673,550),(684,564),(686,580)],5,12,0,.45,.5)
    H=np.where(mt>.02,H+V*sm(.3,1,sfoca(mt,5)),H)
    for i,Q in enumerate(ORE):   # dentro l'orecchio: l'elice, la conca, il trago
        v=1 if i==0 else -1;C_=cr(Q[1:8] if i==0 else Q[1:7],False);cx=sum(p[0] for p in Q)/len(Q);cy=sum(p[1] for p in Q)/len(Q);q=[(cx+(x-cx)*.60,cy+(y-cy)*.76) for x,y in C_];solco(H,q,7.5,20,0,.12,.25);bozza(H,cx+v*8,cy+2,16,34,-22,-6*v,2.4);q=[(cx+(x-cx)*.20,cy-6+(y-cy)*.46) for x,y in C_];solco(H,q,4.6,9,6*v,.2,.3);bozza(H,cx+v*30,cy+22,10,15,16)
    for x,y,a,k in CRA:q=np.maximum(0,np.hypot((XX-x)/a,(YY-y)/(a*k))+rm_(7,int(x))*.05);H+=np.where(mt>.02,-a*.62*np.clip(1-q**2.4,0,1)+a*.32*np.exp(-((q-1.14)/.20)**2),0)
    # la barba: colate di pietra, partono da dentro la guancia
    Tt=[]
    for i,(x0,y0,x1,y1,wa,wb,ro) in enumerate(GOC):
        L=y1-y0;st=1. if ro==2 else 0;W=lambda t,wa=wa,wb=wb,i=i,st=st:(wa*(1-t)**1.6+wb*(1-(1-t)**1.6)*((1-t**2.6) if not st else 1-.18*t))*(1+.09*math.sin(t*L/9+i*2.1)+.05*math.sin(t*L/4.3+i))+(7 if not st else 2);b=6.5*math.sin(i*2.7)
        P=[(x0+(x0-600)*-.10,y0-46),(x0,y0),(x0*.6+x1*.4+b,y0+L*.42),(x0*.22+x1*.78-b,y0+L*.76),(x1,y1)];h,mm,t,u=tubo_h(P,W,.92,20);h=np.where(mm>0,h+np.interp(t,[0,.2,.5,.8,1],[60,64,44,22,8])-74*(1-sm(0,.36,t)),-1e3);kk=4+20*(1-sm(.20,.60,t));H=np.where(mm>0,somma(H,np.maximum(h,-26)-kk*.25,kk),H);m=np.maximum(m,mm*(t>.12));Tt.append((mm,t,u))
    H=riempi(np.maximum(H,-40),m);H=H+(rm_(26,5010)*3.4+rm_(9,5011)*2.1+rm_(3.2,5012)*1.1)*m
    _f=(H,m,mt,Tt);return _f
def testa():
    H,m,mt,Tt=forma();barba=np.zeros((N,N),np.float32);punte=barba.copy()
    for mm,t,u in Tt:barba=np.maximum(barba,mm*sm(.12,.45,t));punte=np.maximum(punte,mm*sm(.45,1.,t))
    p=fondi(SASSO,OLIVA,np.clip(.30+.42*rm_(56,5020)+.25*sm(420,620,YY),0,1));mari=sm(.5,1.1,rm_(40,5021)+.3*rm_(11,5022));p=fondi(p,('#8f90ac','#4a4868','#14122a'),mari*.50);p=fondi(p,CARNE,np.clip(.40*sum(ga_(x,y+8,66,40) for x,y in OCC)+.46*ga_(598,474,42,26)+.34*(ga_(446,422,42,28)+ga_(752,422,42,28))+.36*(ga_(370,410,30,90)+ga_(836,400,30,80)),0,.62))
    p=fondi(p,('#ece6d8','#9c8f92','#332842'),np.clip(barba*.55+punte*.25,0,.8));pol=sm(-.5,1.5,(150-YY)/70+rm_(30,5023)*.35+rm_(3,5027)*.12)*mt;p=fondi(p,('#f0f0f6','#a6a8c6','#3a3a60'),pol*.62)
    bu=.66*sum(ga_(x,y-26,74,26,1.3) for x,y in OCC)+.36*sum(ga_(x,y+36,58,13,1.2) for x,y in OCC)+.42*(ga_(474,520,32,62)+ga_(724,518,32,62))+.40*ga_(600,506,54,10)+.34*(ga_(424,322,18,46)+ga_(774,322,18,46))+.34*sm(700,800,XX+rm_(20,5024)*8)*(mt)
    C=rendi(H,m,p,base=.30,forza=.68,seme=5025,copre=np.clip(.8*sum(ga_(x,y-20,60,22,1.4) for x,y in OCC)+.86*ga_(604,622,84,46,1.4)+.55*ga_(604,562,70,14),0,.86),lampo=1.35,riga=.45,l=500);C=C+(1-C)*(.22*ga_(593,420,10,44)+.14*ga_(600,120,90,30))[...,None]*esa('#d8d4e4');C=scur(C,bu,.84)
    return posa(C,m,9.4,5026,(10,18,16,.6))
INC=-3.5
gira=lambda s:f'<g transform="rotate({INC} 600 660)">{s}</g>'
def segni():
    R=random.Random(7);s='';H,m,mt,Tt=forma()
    for q,w,h,l in PIEG:s+=brush(q,w*1.1,.2,.4,INK,.95)
    # naso: narici, ali, il gobbo
    s+=shape([(614,494),(625,488),(635,491),(631,499),(619,503)],'#0c050c')+shape([(585,495),(574,489),(564,493),(568,500),(580,504)],'#0c050c')+brush([(577,490),(585,506),(600,513),(615,505),(623,489)],6.4,.25,.25)+brush([(650,456),(660,472),(654,488),(642,496)],6.4,.2,.3)+brush([(548,457),(539,473),(545,489),(557,497)],6.4,.2,.35)+brush([(594,521),(592,533)],3.4,.1,.7)+brush([(609,521),(611,533)],3.4,.1,.7)+brush([(620,344),(626,376),(632,404),(640,440)],5,.6,.2,INK,.92)+brush([(582,388),(576,404),(572,430)],3.4,.6,.4,INK,.8)
    for j in range(17):y=350+j*5.6;x=float(np.interp(y,[344,376,404,440],[620,626,632,640]))-1;l=R.uniform(9,19);s+=brush([(x,y),(x-l*.5,y+2.4),(x-l,y+3)],3.,.03,.9,INK,.8)
    s+=brush(BOC,8.2,.10,.10,INK,.97)+brush([(534,545),(522,558),(516,576)],6.6,.03,.6)+brush([(670,549),(683,563),(686,580)],6.6,.03,.6)+brush([(566,570),(600,575),(638,569)],4.4,.3,.3,INK,.85)
    for x in(549,566,579,604,622,641,657):y=float(np.interp(x,*zip(*BOC)));e=R.uniform(-3,3);s+=brush([(x,y-2),(x+e*.6,y-9),(x+e,y-R.uniform(13,21))],3.,.05,.85,INK,.85)+(brush([(x+4,y+2),(x+4+e*.5,y+9),(x+4+e,y+R.uniform(12,18))],2.8,.05,.85,INK,.8) if R.random()<.8 else '')
    # le guance scavate, tratteggiate
    for x0,y0,v in((452,468,1),(750,466,-1)):
        for j in range(17):t=j/16;x,y=x0+v*30*t,y0+92*t;l=30*R.uniform(.7,1.3);s+=brush([(x,y),(x+v*l*.5,y+l*.22),(x+v*l,y+l*.40)],4,.05,.85,INK,.88)
    # il lato in ombra
    c=TESTA;dx=sorted((y,x) for x,y in c if x>690 and y<560);yd,xd=zip(*dx)
    for j in range(38):
        y=110+j*12;x=float(np.interp(y,yd,xd))-3
        if 300<y<455:continue
        l=R.uniform(18,40)*(1 if j%3 else 1.35);s+=brush([(x,y),(x-l*.5,y+3+j*.08),(x-l,y+8+j*.14)],4.6,.03,.9)
    sx=sorted((y,x) for x,y in c if x<520 and y<560);ys,xs=zip(*sx)
    for j in range(30):
        y=130+j*14;x=float(np.interp(y,ys,xs))+3
        if 300<y<470:continue
        l=R.uniform(9,20);s+=brush([(x,y),(x+l*.5,y+3),(x+l,y+7)],3.6,.03,.9,INK,.85)
    for v,(x,y) in zip((1,-1),OCC):   # sotto l'arcata: due pieghe e tratti che le seguono
        s+=brush([(x-v*44,y-40),(x-v*6,y-50),(x+v*34,y-42),(x+v*58,y-22)],4.4,.3,.5,INK,.85)
        for j in range(13):t=j/12;a=x+v*(56-t*40);b=y-14-24*t;l=R.uniform(10,18);s+=brush([(a,b),(a+v*l*.5,b-l*.55),(a+v*l,b-l*.8)],3.,.05,.85,INK,.8)
    for x,y,a,k in CRA:s+=brush([(x+a*math.cos(g),y+a*k*math.sin(g)) for g in np.linspace(-3.4,.2,10)],min(6,2.3+a*.13),.3,.3,INK,.93)+brush([(x+a*1.14*math.cos(g),y+a*k*1.14*math.sin(g)) for g in np.linspace(.5,2.6,8)],min(3.4,1.2+a*.08),.3,.4,INK,.75)+''.join(brush([(x+a*.94*math.cos(g),y+a*k*.94*math.sin(g)),(x+a*.55*math.cos(g+.1),y+a*k*.55*math.sin(g+.1))],2.8,.04,.9,INK,.85) for g in np.linspace(-2.9,-.4,max(3,int(a/2.6))) if a>9)
    for i,Q in enumerate(ORE):   # orecchie
        v=1 if i==0 else -1;C_=cr(Q[1:8] if i==0 else Q[1:7],False);cx=sum(p[0] for p in Q)/len(Q);cy=sum(p[1] for p in Q)/len(Q);s+=brush([(cx+(x-cx)*.60,cy+(y-cy)*.76) for x,y in C_],6.6,.15,.35,INK,.95)+brush([(cx+(x-cx)*.20,cy-6+(y-cy)*.46) for x,y in C_],4.4,.2,.4,INK,.9)
        for j in range(9):g=(2.0+j*.28) if i==0 else (1.14-j*.28);a=(cx+14*math.cos(g)+v*9,cy+30*math.sin(g));s+=brush([a,(a[0]+v*7,a[1]+4),(a[0]+v*13,a[1]+9)],3.2,.05,.9,INK,.88)
        for j in range(5):s+=brush([(cx+v*(34+R.uniform(-3,3)),cy+4+j*7),(cx+v*(26+R.uniform(-5,3)),cy+2+j*7),(cx+v*(15+R.uniform(-6,3)),cy-1+j*7+R.uniform(-5,5))],1.9,.1,.8,'#c8c4d4' if j%2 else INK,.8)   # i peli
    # crepe
    for q in([(650,64),(640,96),(652,120),(640,148),(650,176)],[(652,120),(676,134)],[(640,148),(622,160)],[(436,300),(452,316),(446,334)],[(846,470),(836,452),(842,436)]):s+=brush([(x+2.4,y+2) for x,y in q],2.2,.2,.6,'#eceaf6',.55)+brush(q,5,.06,.7,INK,.94)
    # la barba: anelli di crescita, il lato in ombra, le punte
    for i,(x0,y0,x1,y1,wa,wb,ro) in enumerate(GOC):
        L=y1-y0
        t=.16+R.uniform(0,.05)
        while t<.95:   # gli anelli: fitti o radi, mai a passo
            x,y=x0+(x1-x0)*t,y0+L*t;w=wb*.5*(1-t**2.6*.8);k=R.random();s+=brush([(x+w*.95,y+1),(x+w*.5,y+4),(x+w*(R.uniform(-.5,.0) if k<.25 else R.uniform(.05,.45)),y+4.6)],2.9 if k<.25 else 2.4,.05,.85,INK,.86)
            if k>.72:s+=brush([(x-w*.95,y),(x-w*.6,y+3),(x-w*.25,y+4)],2.2,.05,.85,INK,.7)
            t+=R.choice((7,9,10,13,17,22))/L
        if i<len(GOC)-1:   # il solco tra una colata e l'altra
            X0,Y0,X1,Y1=GOC[i+1][:4];a=((x0+X0)/2,(y0+Y0)/2+R.uniform(-6,10));b=((x0*.6+x1*.4+X0*.6+X1*.4)/2,min(y1,Y1)-R.uniform(16,34));m_=lambda q,z:(a[0]+(b[0]-a[0])*q+z,a[1]+(b[1]-a[1])*q);s+=brush([a,m_(.3,R.uniform(-6,6)),m_(.65,R.uniform(-6,6)),b],R.uniform(3.6,5.2),.75,.10,INK,.9)+(brush([m_(R.uniform(.1,.3),R.uniform(7,12)),m_(.5,R.uniform(6,10)),m_(.7,R.uniform(4,8))],2.6,.5,.5,INK,.75) if R.random()<.6 else '')
    return s
def occhio(i):
    x,y=OCC[i];v=1 if i==0 else -1;A=[(x+v*a,y+b) for a,b in((-54,4),(-40,-6),(-8,-10+4*i),(26,-5+3*i),(52,10),(34,21),(2,26),(-32,18))];A=palp(A);D=cr(A,True,8);m=masc(D);ix,iy=x+4,y+5;d=np.hypot((XX-ix)*1.02,YY-iy);an=np.arctan2(YY-iy,XX-ix);r=np.hypot((XX-x)/58,(YY-y-1)/48);ri=21.;sd=5100+20*i
    H=np.sqrt(np.clip(1-r*r,0,1))*48+rm_(6,sd)*.7;p=fondi(('#efe8dc','#b4a8a8','#443050'),('#d0685c','#8c302e','#2a0a18'),np.clip(sm(32,66,d)*.80+.2*rm_(9,sd+2),0,1));fib=.5+.5*np.sin(an*23+rm_(9,sd+3)*3);p=fondi(p,('#a8b8d0','#5c6c90','#1c2036'),sm(ri+1,ri-1,d));p=fondi(p,('#ffe0a0','#e09040','#6a3018'),np.exp(-((d-9.5)/3.2)**2)*.8*(.4+.6*fib));p=fondi(p,('#20203c','#12101e','#0a0408'),np.exp(-((d-ri)/2.5)**2)*.9+.30*fib*sm(ri,ri-3,d)*sm(7,13,d));p=fondi(p,('#07050c',)*3,sm(6.8,5.8,d))
    C=luci(H,p,base=.47,forza=.46,cavo=0,seme=sd+6,bagno=.15,luc=30);C=C*(1-np.clip(sfoca(np.roll(1-m,12,0),7)*1.05,0,.80))[...,None];lu=np.clip((YY-iy)/20,0,1)*sm(ri+2,ri-4,d)*sm(6,10,d);C=C+(1-C)*(lu*.55)[...,None]*esa('#ffb04a');s=immagine(C,m);R=random.Random(sd);w=''   # la luce entra dal basso
    for k in range(15):h=(k+R.uniform(0,1.))*.4189;z=R.uniform(-.24,.24);n_=R.uniform(3,14);w+=brush([(x+math.cos(h)*56,y+math.sin(h)*28),(ix+math.cos(h+z)*(ri+n_+14),iy+math.sin(h+z)*(ri+n_+6)),(ix+math.cos(h-z)*(ri+n_+4),iy+math.sin(h-z)*(ri+n_+1)),(ix+math.cos(h+z*.5)*(ri+n_),iy+math.sin(h+z*.5)*(ri+n_*.6))],R.uniform(1.7,2.8),.02,.8,'#a02a24',.85)
    s+=clip(D,w+f'<ellipse cx="{ix+5}" cy="{iy+10}" rx="5.200" ry="3.200" fill="#ffe9a8"/><ellipse cx="{ix-7}" cy="{iy-6}" rx="2.800" ry="2.300" fill="#f4f6ff" opacity=".9"/>')
    P=A[:5];s+=brush(P,14,.10,.10)+brush(A[4:]+[A[0]],6.6,.15,.15)+brush([(a+1,b+5.5) for a,b in A[4:]+[A[0]]],4.2,.25,.25,'#e09a70',.92)+brush([(x-v*57,y-6),(x-v*36,y-19),(x-v*4,y-25),(x+v*28,y-19),(x+v*57,y+2)],6,.2,.25)+brush([(x-v*46,y-24),(x-v*8,y-39),(x+v*30,y-33)],3.6,.3,.5,INK,.8);L=cr(P,False)
    for j in range(9):t=(j+.7)/9.4;a=at(L,t);q_=-1 if chiuso() else 1;s+=brush([(a[0],a[1]-5*q_),(a[0]+v*(t-.5)*6,a[1]-9*q_),(a[0]+v*(t-.5)*10,a[1]-13*q_)],3.,.05,.9,INK,.85)
    return s
def ciglia():   # le sopracciglia: fili lunghi, da vecchio, ognuno per conto suo
    s='';R=random.Random(12)
    for i,(x,y) in enumerate(OCC):
        v=1 if i==0 else -1;al=-8 if i else 0;B=cr([(x+v*64,y-34),(x+v*34,y-56+al*.3),(x-v*8,y-70+al),(x-v*48,y-62+al),(x-v*82,y-38+al*.5)],False)
        for k in range(4):
            for j in range(46):
                t=(j+.25*k)/46;a=at(B,min(.999,t));l=R.uniform(16,34)*(.45+1.0*sm(.0,.75,t));g=(math.pi if v>0 else 0)+v*(.95-1.35*t+R.uniform(-.32,.32));o=(a[0]+R.uniform(-3,3),a[1]+R.uniform(-6,7)-k*1.5);gi=v*R.uniform(-.1,.7)*(1 if t>.4 else -.4)
                q=[o,(o[0]+l*.4*math.cos(g),o[1]+l*.4*math.sin(g)),(o[0]+l*.75*math.cos(g-gi*.5),o[1]+l*.75*math.sin(g-gi*.5)),(o[0]+l*math.cos(g-gi),o[1]+l*math.sin(g-gi))];s+=brush(q,R.uniform(4,6.4),.08,.85,INK,.94) if k<2 else brush(q,R.uniform(1.5,2.5),.1,.85,R.choice(('#8c8aa4','#a8a6ba','#5e5c76','#74728c','#c8c4d2')),.94)
    return s
def occhi():return occhio(0)+occhio(1)+ciglia()
# ═══ IL PETTO: la pietra si e' aperta. Dentro, dove stava il cuore, c'e' la stella
CAR=('#fff0d8','#a88478','#2c1828');CAPP=('#80646e','#40303e','#120a18');SETA=('#94829a','#4c3e58','#150e20');LOGO=('#b8a08c','#6e5650','#22151e');POLV=('#f0f0f8','#a4a6c2','#3a3a5e')
BUCO=[(474,872),(490,836),(512,842),(530,812),(562,820),(584,796),(622,806),(648,792),(690,806),(722,800),(752,824),(786,836),(804,872),(822,916),(818,968),(800,1016),(786,1066),(752,1098),(722,1130),(684,1128),(650,1146),(606,1134),(574,1140),(540,1112),(520,1080),(494,1056),(488,1010),(470,972),(478,930),(464,900)]
CAL=(('#1a0508',0.),('#6a1608',.14),('#c83c0c',.30),('#ff8a20',.50),('#ffc94e',.68),('#fff0b0',.84),('#fffdf2',1.))
def acceso(I):X=[k for _,k in CAL];C=np.array([esa(c) for c,_ in CAL]);return np.stack([np.interp(I,X,C[:,j]) for j in range(3)],-1).astype(np.float32)
def orlo_c(m,w,c,op=1.):return immagine(np.zeros((N,N,3),np.float32)+esa(c),np.clip((sfoca(m,w)-.10)*5,0,1)*op)
def cavita():
    b=masc(BUCO);l=np.clip(1.30*np.exp(-(DS/205)**1.5)+.09*rm_(16,5200)*np.exp(-DS/160)+.04*rm_(5,5201),0,1);C=rampa(('#ffd070','#e0601a','#3a0c10'),l);bs=np.clip(sfoca(np.roll(1-b,14,0),12)*1.2,0,1);C=C*(1-.55*bs)[...,None]
    s=immagine(C,b);z='';R=random.Random(2)
    for k in range(5):   # le costole di dietro
        y=860+k*58;P=[(470,y+34),(540,y+6),(640,y-6),(740,y+4),(820,y+36)];z+=brush(P,15,.05,.05,'#3a0c10',.75)+brush([(x,y_-6) for x,y_ in P],3,.1,.1,'#ff8a3a',.45)
    for k in range(46):g=R.uniform(0,6.28);r0=R.uniform(96,130);r1=r0+R.uniform(18,46);z+=brush([(SX+r0*math.cos(g),SY+r0*math.sin(g)),(SX+r1*math.cos(g+.03),SY+r1*math.sin(g+.03))],3,.4,.8,'#1c060c',.7)
    return s+clip(BUCO,z)
# ═══ LA STELLA: crosta gia' fredda ai bordi, il cuore ancora bianco. Le braccia sono dita
def w_dito(w):return lambda t:w*(1-.80*t**.85)*(1+.26*math.exp(-((t-.34)/.055)**2)+.30*math.exp(-((t-.66)/.05)**2))+1.5
BRA=[([(626,930),(596,908),(560,884),(526,876),(500,884)],19),([(612,956),(576,934),(540,930),(502,936)],17),([(612,984),(574,988),(536,994),(504,1012)],18),([(626,1012),(594,1046),(556,1056),(528,1072)],17),([(720,940),(760,926),(790,930),(812,948)],18),([(716,1000),(760,1012),(790,1030),(806,1044)],17),([(690,1022),(724,1062),(764,1078),(790,1100)],17),([(660,1026),(650,1066),(618,1102),(600,1122)],17)]
PRE=[([(650,940),(628,914),(612,888),(608,866),(616,850),(630,848)],21),([(668,936),(668,902),(676,868),(694,846),(712,838),(720,850)],22),([(694,944),(724,920),(748,892),(766,878),(782,884)],19),
     ([(646,984),(626,1008),(612,1038),(616,1070),(630,1088)],20),([(684,990),(700,1018),(704,1046),(690,1066)],18),([(640,962),(606,950),(574,944),(546,952),(536,974),(544,990)],21)]   # quelle che stringono le costole
def braccia(L,seme):
    H=np.full((N,N),-1e3,np.float32);m=np.zeros((N,N),np.float32);I=m.copy()
    for k,(P,w) in enumerate(L):h,mm,t,u=tubo_h(P,w_dito(w),1.,18);v=h>H;H=np.where(v,h,H);m=np.maximum(m,mm);I=np.where(v&(mm>0),(1.0-.42*t)*(1-.40*np.abs(u)**2.2)-.20*(np.exp(-((t-.52)/.012)**2)+np.exp(-((t-.80)/.012)**2)),I)
    return H,m,np.clip(I+.05*rm_(5,seme),0,1)
def stella():
    H,m,I=braccia(BRA,5210);s=immagine(np.zeros((N,N,3),np.float32)+esa('#ff9a30'),np.clip(.85*np.exp(-(DS/110)**2),0,1)*masc(BUCO))+orlo_c(m,4,'#4a0c06',.9)+immagine(acceso(I*.90),m)
    an=np.arctan2(YY-SY,XX-SX);R_=72*(1+.05*np.sin(an*5+.6)+.045*np.sin(an*8+2)+.03*np.sin(an*13));d=DS/R_;b=np.clip((1-d)*R_+.5,0,1);g,i_=squame(17,5220,1,1,.6);g2,_=squame(7,5224,1,1,.5);cr_=sm(.42,.92,d+rm_(16,5221)*.10+.22*(i_-.5));I=np.clip(1.08-.34*d**2.2-.10*(1-g2)*sm(.2,.6,d),0,1);cro=cr_*sm(.10,.55,g);I=I*(1-cro)+cro*(.10+.10*i_)+cr_*(1-sm(.10,.55,g))*-.22
    Hs=np.sqrt(np.clip(1-d*d,0,1))*40+cro*5;C=acceso(np.clip(I,0,1));fr=luci(Hs+rm_(3,5222)*1.2,('#8a7480','#3c2630','#10060c'),base=.34,forza=.55,seme=5223);k=(cro*.86)[...,None];C=C*(1-k)+scalda(fr,.30+.0*d)*k
    s+=orlo_c(b,5,'#4a0c06',.9)+immagine(C,b)+immagine(np.zeros((N,N,3),np.float32)+esa('#fff6d0'),np.clip(1.1*np.exp(-(np.hypot(XX-SX+2,YY-SY-2)/36)**2),0,.95));return clip(BUCO,s)
def dita():
    H,m,I=braccia(PRE,5230);via=sm(62,92,DS);s=ombra(m,1,3,4,.5,masc(BUCO)*via)+immagine(np.zeros((N,N,3),np.float32)+esa('#2c0608'),np.clip((sfoca(m,3.6)-.10)*5,0,1)*via)+immagine(acceso(I),m*sm(44,70,DS))
    for P,w in PRE:   # l'unghia, le pieghe sulle nocche
        Q_=cr(P,False,20)
        for t in(.36,.40,.68):x,y=at(Q_,t);x1,y1=at(Q_,t+.02);a=math.atan2(y1-y,x1-x)+1.57;r=w*.30*(1.1-t);s+=brush([(x-r*math.cos(a),y-r*math.sin(a)),(x+2*math.cos(a-1.57),y+2*math.sin(a-1.57)),(x+r*math.cos(a),y+r*math.sin(a))],2.2,.3,.3,'#a83408',.8)
        q=[at(Q_,t) for t in(.93,.97,1.)];s+=brush(q,4.4,.05,.8,'#5a1408',.9)
    return s
def spezza(m,x,y,g,seme):   # taglio a denti
    c,z=math.cos(g),math.sin(g);d=(XX-x)*c+(YY-y)*z;q=-(XX-x)*z+(YY-y)*c;return m*np.clip(.5-(d+rm_(3.4,seme)*2.2+4.5*np.abs(((q/7.+.3)%2)-1)),0,1)
def costole():   # un osso solo: le costole escono dallo sterno senza giunta
    s='';OS=fondi(OSSO_,SASSO,np.clip(.45+.35*rm_(30,5240),0,1));L=[(P,w,0) for P,w in COS]+[(P,w,1) for P,w in COD];ST=[(576,770),(577,840),(582,920),(588,1010),(598,1098)];WS=lambda t:float(np.interp(t,[0,.12,.22,.3,.5,.7,.88,1],[74,62,40,46,40,32,30,12]))+2.4*math.sin(t*37)
    H,m,T,U=tubo_h(ST,WS,.62,16);H=np.where(m>0,H-4*np.exp(-(U/.25)**2),-1e3);W=lambda w:(lambda t:w*(1+.20*(2*t-1)**2+.04*math.sin(t*23)));a_=np.abs(U)
    for j,(P,w,q) in enumerate(L):
        h,mm,t,u=tubo_h(P,W(w),.8,16)
        if q==1 and len(P)==3:mm=spezza(mm,626,943,-.4,5250)
        H=np.where(mm>0,somma(H,np.where(mm>0,h,-1e3),7),H);a_=np.where(mm>m,np.abs(u),a_);m=np.maximum(m,mm)
    h,mm,t,u=tubo_h(CO2[0],W(CO2[1]),.8,16);mm=spezza(mm,744,955,3.5,5251);H=np.where(mm>0,np.maximum(H,h),H);a_=np.where(mm>m,np.abs(u),a_);m=np.maximum(m,mm)
    H=riempi(np.maximum(H,-5),m)+(rm_(9,5241)*1.2+rm_(3,5242)*.8)*m;C=rendi(H,m,OS,base=.17,forza=.56,zl=-46,riga=0,lampo=1.5,r0=40,l=210,seme=5243,cavo=.05,viola=.10);rim=sm(.06,.50,sfoca(1-m,6))*np.exp(-(np.maximum(0,DS-50)/130)**1.4);C=scalda(C,rim*.85);C=scur(C,.45*np.clip(sfoca(np.roll(1-masc(BUCO),16,0),12),0,1));s=posa(C,m,5.4,5244,(2,5,5,.55))
    for j,(P,w,q) in enumerate(L+[(CO2[0],CO2[1],2)]):
        R=random.Random(j);Q_=cr(P,False,14);D=math.dist(P[0],P[-1]);t0=.12
        while t0<.95:
            x,y=at(Q_,t0);x1,y1=at(Q_,min(1,t0+.02));a=math.atan2(y1-y,x1-x)+1.57;r_=W(w)(t0)*.5*(1 if x1>x else -1);t0+=R.uniform(8,17)/D
            if (q==1 and len(P)==3 and x>618) or (q==2 and x<750):continue
            s+=brush([(x+r_*.95*math.cos(a),y+r_*.95*math.sin(a)),(x+r_*R.uniform(.15,.55)*math.cos(a)+2,y+r_*R.uniform(.15,.55)*math.sin(a))],2.8,.05,.9,INK,.8)
    for q in([(560,850),(548,846),(540,852)],[(700,828),(708,836),(706,846)],[(532,1006),(526,1016)],[(744,1036),(752,1044)],[(570,800),(576,812),(570,824)]):s+=brush(q,3.2,.1,.7,INK,.88)
    # il bagliore copre anche l'osso, vicino alla stella
    return clip(BUCO,s+immagine(np.zeros((N,N,3),np.float32)+esa('#ff9a34'),np.clip(.34*np.exp(-(DS/80)**2),0,1)*m))
PET=cr([(486,600),(714,600),(722,700),(790,752),(850,820),(860,960),(850,1230),(420,1230),(400,960),(404,820),(430,756),(482,700)],True,8)
CREP=[[(490,836),(470,820),(458,800),(462,784)],[(562,820),(556,800),(542,790),(540,772)],[(690,806),(700,786),(696,768)],[(786,836),(800,816)],[(488,1010),(466,1018),(452,1038)],[(520,1080),(500,1100),(496,1130),(478,1150)],[(606,1134),(600,1160),(612,1190)],[(684,1128),(700,1156),(694,1190)],[(470,820),(450,826)],[(500,1100),(478,1098)]]
def petto():
    b=masc(BUCO);m=masc(PET)*(1-b);H=np.zeros((N,N),np.float32)
    for v in(1,-1):X=lambda x:x if v>0 else 1200-x;solco(H,[(X(588),764),(X(530),752),(X(470),764),(X(420),744)],9,-26,0,.12,.2);bozza(H,X(490),728,60,18,-26,-8*v);h,mm,t,u=tubo_h([(X(505),600),(X(530),680),(X(580),756)],lambda t:46-18*t,.8);H+=np.where(mm>0,h,0)*.8;bozza(H,X(446),900,40,90,14)
    bozza(H,600,764,20,16,-22);bozza(H,602,690,24,40,20);bs=sfoca(b,6);H=H-30*sm(.04,.5,bs)+8*np.exp(-((bs-.06)/.05)**2)*(1-b)+rm_(26,5260)*3.4+rm_(9,5261)*2.2+rm_(3.2,5262)*1.1
    for q in CREP:solco(H,q,4.6,20,0,.02,.6)
    p=fondi(SASSO,OLIVA,np.clip(.40+.42*rm_(56,5263),0,1));p=fondi(p,CAR,np.clip(np.exp(-((bs-.22)/.16)**2)*(1.05+.5*rm_(8,5264)),0,.85));C=rendi(H,m,p,base=.27,forza=.62,zl=46,k=2.0,s=5,riga=.35,seme=5265,r0=170,l=260,lampo=1.2);bu=.75*sm(800,690,YY)+.3*sm(1080,1220,YY);C=scur(C,bu,.8);s=immagine(C,m);R=random.Random(9);q=BUCO+BUCO[:1]
    for a,c in zip(q,q[1:]):h=((a[0]+c[0])/2+R.uniform(-2.4,2.4),(a[1]+c[1])/2+R.uniform(-2.4,2.4));s+=brush([a,h,c],R.uniform(5,7.6),.06,.06,INK,.97)
    s+=''.join(f'<circle cx="{a:.1f}" cy="{c:.1f}" r="2.800" fill="{INK}"/>' for a,c in BUCO)
    for _ in range(64):   # lo spessore della pietra rotta
        i=R.randrange(len(BUCO));a,c=q[i],q[i+1];t=R.random();x,y=a[0]+(c[0]-a[0])*t,a[1]+(c[1]-a[1])*t;g=math.atan2(y-960,x-640);l=R.uniform(7,17);s+=brush([(x,y),(x+l*.5*math.cos(g),y+l*.5*math.sin(g)),(x+l*math.cos(g+.1),y+l*math.sin(g+.1))],2.6,.05,.8,INK,.8)
    for q in CREP:s+=brush([(x+2,y+2) for x,y in q],2,.2,.6,'#ffd8a0',.55)+brush(q,5,.06,.75,INK,.94)
    return s
# ═══ IL CAPPOTTO: lana da funerale, lisa sui bordi. Sulle spalle c'e' la polvere di tutte le buche che ha scavato
FSX=[(472,752),(432,706),(392,650),(364,600),(338,604),(322,660),(326,738),(276,776),(204,822),(146,896),(112,1000),(98,1112),(92,1240),(524,1240),(500,1140),(470,1040),(446,950),(438,868),(448,804)]
FDX=[(738,752),(776,706),(818,648),(848,592),(874,600),(888,660),(882,734),(930,772),(1000,818),(1058,892),(1092,996),(1108,1110),(1114,1240),(722,1240),(734,1160),(752,1090),(752,1024),(772,960),(802,884),(804,814),(776,776)]
def stoffa(H,m,seme,pal=CAPP,liso=1.):   # trama, creste consumate, polvere nelle pieghe
    n_=rm_(.9,seme+30);tr=sum(np.roll(n_,(k,-k),(0,1)) for k in range(9))/3.4;v=sfoca(H,2)-sfoca(H,13);p=fondi(pal,('#6a6070','#2c2636','#0a0814'),np.clip(.30+.35*rm_(24,seme+1),0,.8));p=fondi(p,LOGO,np.clip(sm(1.2,6.,v)*.80*liso+.25*sm(.8,1.8,rm_(12,seme+2)),0,.8));or_=np.exp(-((sfoca(m,4)-.62)/.12)**2)*liso;p=fondi(p,LOGO,np.clip(or_*.8*(1.+.6*rm_(9,seme+3)),0,.8));p=fondi(p,('#1a1420','#0e0a16','#06040a'),np.clip(sm(-.8,-5.,v)*.5,0,.6));return H+tr*.13+rm_(4,seme+4)*.6,p
import ilpalombaro as pb
random.seed(41);Q.seed(17)
PSX=[([(300,800),(262,872),(238,960),(232,1060),(240,1240)],15,22,1,7.4),([(330,744),(352,790),(400,820)],12,16,-1,5.4),([(116,1010),(166,1034),(226,1034)],12,14,1,4.8),([(238,1070),(196,1100),(140,1104)],12,14,-1,4.6),([(106,1140),(156,1160),(220,1148)],12,13,1,4.4),([(396,1090),(410,1160),(400,1240)],13,16,1,5.),([(464,1090),(446,1150),(452,1240)],11,14,-1,4.6),([(352,614),(350,670),(372,724)],10,14,-1,4.4),([(196,860),(176,930),(172,1000)],12,12,1,4.4)]
PDX=[([(906,796),(944,872),(964,950),(972,1040)],15,22,-1,7.4),([(880,744),(858,790),(812,822)],12,16,1,5.4),([(858,610),(860,668),(838,722)],10,14,1,4.4),([(1010,850),(1034,930),(1040,1010)],12,12,-1,4.4),([(836,930),(862,900),(896,880)],12,18,-1,5.4),([(850,902),(866,856),(900,816)],10,14,-1,4.6),([(780,1130),(800,1180),(796,1240)],12,15,1,5.),([(856,1120),(864,1180),(850,1240)],12,15,1,4.8)]
RSX=[(472,752),(432,706),(400,744),(366,806),(330,868),(306,918),(356,914),(362,968),(398,1010),(446,1046),(468,1034),(446,950),(438,868),(448,804)]
RDX=[(738,752),(776,706),(812,744),(850,804),(884,862),(910,910),(862,910),(860,962),(822,1006),(776,1040),(750,1030),(772,960),(802,884),(804,814),(776,776)]
def polvere_s(m,dove,seme):   # si posa dove la stoffa e' piana, in cima; sotto finisce a frange morbide
    su=np.zeros((N,N),np.float32)
    for d in(10,18,28,40,54):su+=np.clip(m-np.roll(m,d,0),0,1)/5
    k=sfoca(su,3)*dove;return sm(.22,.70,k+.11*rm_(15,seme)+.05*rm_(5,seme+1)+.11*rm_(1.5,seme+2)-.03)*m*sm(.05,.22,k)
def falda(PP,PG,seme,v,RR):
    m=masc(PP);H=np.where(m>0,gonfia(m,58,900,5),0)
    for P,w,h,l,_ in PG:pb.piega(H,P,w,h,l)
    H,p=stoffa(H,m,seme);dv=(sm(350,300,XX) if v>0 else sm(870,920,XX))*sm(700,770,YY);po=polvere_s(m,dv,seme+9);H=H+sfoca(po,2.4)*8+rm_(2.6,seme+11)*1.3*po;p=fondi(p,POLV,po*.92)
    C=rendi(H,m,p,base=.23,forza=.58,zl=64,k=2.7,s=12,riga=.35,lampo=1.35,r0=110,l=230,seme=seme+5,bagno=.03,viola=.26);C=scur(C,.42*sm(1120,1240,YY)+.35*sm(690,600,YY)*(1-po),.7);s=posa(C,m,8.4,seme+6,(8,14,12,.6))+clip(PP,''.join(pb.segna(P,w_,l,seme+j) for j,(P,w,h,l,w_) in enumerate(PG)))
    # il risvolto
    r=masc(RR);Hr=gonfia(r,20,500);t_=[(424,748),(396,808),(380,868),(392,940),(430,1010)] if v>0 else [(790,748),(822,808),(838,868),(824,936),(786,1006)];pb.piega(Hr,t_,12,12,-v)
    Hr,q=stoffa(Hr,r,seme+20,SETA,1.2);C=rendi(Hr,r,q,base=.28,forza=.58,zl=74,k=2.4,s=9,riga=.45,lampo=1.6,r0=130,l=240,seme=seme+25,bagno=.10,luc=14,viola=.22);C=scur(C,.40*sm(770,690,YY),.6);s+=posa(C,r,6.4,seme+26,(5,10,8,.6))
    tac=[(306,918),(356,914),(402,846)] if v>0 else [(910,910),(862,910),(822,842)];s+=brush(tac[1:],5,.05,.6,INK,.94)+ottavio.cuci([(414,730),(380,800),(338,872),(322,900)] if v>0 else [(796,732),(834,802),(874,866),(890,894)],14,7,seme+30,'#8c7a8a',2.);R=random.Random(seme)
    for j in range(26):   # l'ombra sotto il risvolto e i fili dell'orlo consumato
        L=cr([(366,806),(330,868),(306,918)] if v>0 else [(850,804),(884,862),(910,910)],False);x,y=at(L,j/26);l=R.uniform(12,26);s+=brush([(x-v*2,y+3),(x-v*l*.5,y+l*.5),(x-v*l*.8,y+l*.9)],3.2,.05,.9,INK,.8)
    E=cr(PP[-6:] if v>0 else [PP[k] for k in(13,14,15,16,17,18,19)],False)
    for j in range(24):x,y=at(E,R.uniform(.02,.98));l=R.uniform(5,15);g=(0 if v>0 else math.pi)+R.uniform(-.9,.9);s+=brush([(x,y),(x+l*.5*math.cos(g),y+l*.5*math.sin(g)),(x+l*math.cos(g+.5),y+l*math.sin(g+.5))],1.9,.1,.6,R.choice(('#c8a890','#8a6c68',INK)),.9)
    for j in range(40):   # il lato in ombra del braccio
        x0,y0=(112+R.uniform(-1,2),920+j*7.6) if v>0 else (1092,930+j*7.4);x=float(np.interp(y0,*zip(*sorted((b,a) for a,b in(PP[8:13] if v>0 else PP[9:13])))));l=R.uniform(16,38);s+=brush([(x+v*2,y0),(x+v*l*.5,y0+3),(x+v*l,y0+8)],4,.03,.9,INK,.88) if v<0 or j%2 else ''
    return s
def falda_s():return falda(FSX,PSX,5300,1,RSX)
def falda_d():return falda(FDX,PDX,5400,-1,RDX)
def collo_d():   # dentro il bavero, dietro la testa
    P=cr([(352,598),(420,622),(500,640),(604,646),(704,640),(790,618),(860,592),(850,700),(790,790),(600,820),(410,790),(344,700)],True,8);m=masc(P);H=gonfia(m,-20,500)*0+rm_(24,5500)*3;H,p=stoffa(H,m,5501,('#7a4a4c','#401f2c','#12070f'));C=rendi(H,m,p,base=.24,forza=.5,seme=5502,lampo=.8,zl=200);return posa(scur(C,.55*np.exp(-((XX-600)/190)**2),.7),m,7,5503,None)
# ═══ LE STELLE MORTE: chiudono le braccia, come i ragni
CARB=('#8c84a4','#332d42','#08060e');CEN=('#d8d2dc','#8a8296','#2a2438')
def morta(x,y,r,g,seme,A):   # un carbone, e le braccia che gli si sono chiuse sopra
    R=random.Random(seme);co,si=math.cos(math.radians(g)),math.sin(math.radians(g));pt=lambda u,v:(x+r*(u*co-v*si),y+r*(u*si+v*co));d=np.hypot(XX-x,YY-y);rb=r*.70*(1+.06*np.sin(np.arctan2(YY-y,XX-x)*5+seme));H=np.where(d<rb,np.sqrt(np.clip(1-(d/rb)**2,0,1))*r*.42,-1e3).astype(np.float32);m=np.clip(rb-d+.5,0,1);s=''
    def pelle(H,m,q,sc=0.):
        H=riempi(np.maximum(H,-10),m)+(rm_(5,seme+q)*1.2+rm_(2.4,seme+1)*.9)*m;p=fondi(CARB,CEN,np.clip(.02+.22*rm_(9,seme+2)+.03*(H-sfoca(H,6)),0,.35));return scur(rendi(H,m,p,base=.12,forza=.70,cavo=.07,zl=60,seme=seme+3,riga=.2,lampo=.8,l=420,bagno=.10),sc,.8)
    cr_,_=squame(r*.30,seme+7,1,1,.5);H=np.where(m>0,H-3*(1-cr_),H);s+=posa(pelle(H,m,0,.45),m,5,seme+4,(4,8,6,.6))
    for k,(a,l,v) in enumerate(A):   # raggi secchi: due snodi, e la punta che si ripiega
        a=math.radians(a);w=r*.31;q=lambda e,b:pt(e*math.cos(a+b*v),e*math.sin(a+b*v));P=[q(.34,0),q(.62*l,-.07),q(.92*l,-.05),q(1.22*l,.07),q(1.42*l,.24),q(1.40*l,.40),q(1.24*l,.43)];h,mm,t,u=tubo_h(P,lambda t:w*(1-.90*t**.8)*(1+.26*math.exp(-((t-.28)/.05)**2)+.45*math.exp(-((t-.54)/.045)**2))+1.,1.,18);s+=posa(pelle(np.where(mm>0,h,-1e3),mm,k+1),mm,3.0,seme+20+k,(2,5,4,.6));Q_=cr(P,False,16)
        for t0 in(.25,.31,.51,.56):p0,p1=at(Q_,t0),at(Q_,t0+.02);b=math.atan2(p1[1]-p0[1],p1[0]-p0[0])+1.57;z=w*.36*(1-.7*t0);s+=brush([(p0[0]-z*math.cos(b),p0[1]-z*math.sin(b)),(p0[0]+z*math.cos(b),p0[1]+z*math.sin(b))],1.9,.2,.3,INK,.9)
    # la crosta davanti, sopra l'attacco dei raggi
    m2=np.clip(rb*.80-d+.5,0,1);H2=np.where(m2>0,np.sqrt(np.clip(1-(d/(rb*.80))**2,0,1))*r*.5-3*(1-cr_),-1e3);C=pelle(H2,m2,9);C=C+(1-C)*(.0*d)[...,None];s+=immagine(C,sfoca(m2,1.6)*m2)
    for g_ in range(5):h=g_*1.257+seme;s+=brush([(x+r*.70*.12*math.cos(h),y+r*.70*.12*math.sin(h)),(x+r*.70*.45*math.cos(h+.3),y+r*.70*.45*math.sin(h+.3)),(x+r*.70*.78*math.cos(h+.1),y+r*.70*.78*math.sin(h+.1))],2.6,.2,.6,INK,.9)
    return s
def tasca():
    s='';X=lambda P:P;bo=cr([(182,938),(262,930),(346,942),(340,966),(262,956),(188,962)],True,6);s+=immagine(np.zeros((N,N,3),np.float32)+esa('#08050c'),sfoca(masc(bo),2)*.95)
    s+=morta(306,922,44,0,5600,((-176,.9,1),(-4,.95,-1),(-142,1.05,1),(-34,.98,-1),(-106,1.12,1),(-66,1.02,-1)))+morta(222,908,52,0,5640,((-178,.98,1),(-2,.8,-1),(-150,1.1,1),(-30,1.0,-1),(-122,.98,1),(-56,1.08,-1),(-91,1.2,1)))
    P=cr([(180,944),(262,937),(350,948),(350,1040),(336,1088),(304,1106),(262,1112),(220,1104),(194,1084),(184,1036)],True,8);m=masc(P);H=gonfia(m,22,500);pb.piega(H,[(200,1060),(262,1078),(330,1064)],9,8,1);or_=np.interp(XX,[180,262,350],[944,937,948]);H+=5*np.exp(-((YY-or_-15)/9)**2)-5*np.exp(-((YY-or_-30)/3)**2);H,p=stoffa(H,m,5640,liso=1.2);s+=posa(rendi(H,m,p,base=.29,forza=.60,zl=90,seme=5645,riga=.5,l=420),m,6,5646,(5,10,8,.6));s+=ottavio.cuci([(196,964),(262,957),(338,967)],13,7,5647,'#a08c8c',2.)+ottavio.cuci([(196,980),(198,1036),(208,1076),(232,1094),(262,1099),(296,1094),(324,1078),(336,1036),(338,984)],13,7,5648,'#a08c8c',2.)
    # l'etichetta, cucita a mano
    e=[(208,1000),(262,996),(322,1001),(324,1022),(320,1043),(262,1040),(210,1044),(206,1022)];me=masc(cr(e,True,4));He=gonfia(me,5,200,3)+rm_(9,5650)*1.2;s+=posa(rendi(He,me,fondi(('#efe4cc','#b8a490','#4a3a40'),LOGO,np.clip(.2+.35*rm_(14,5651),0,.7)),base=.36,forza=.5,seme=5652,riga=.4),me,4,5653,(3,5,4,.6));random.seed(77);s+=''.join(brush([(219+(i+x*.70)*15.6+random.uniform(-.4,.4),1009+y*23-1.5*math.sin(i*.9)+random.uniform(-.5,.5)) for x,y in q],4.6,.08,.12,INK) for i,c in enumerate('SPENTE') for q in LETT[c])
    for x,y,a in((210,1004,.8),(320,1005,-.8),(320,1038,.7),(212,1040,-.7)):s+=brush([(x-7*math.cos(a),y-7*math.sin(a)),(x+7*math.cos(a),y+7*math.sin(a))],3.,.1,.1,INK)+brush([(x-6*math.cos(a),y-6*math.sin(a)),(x+6*math.cos(a),y+6*math.sin(a))],1.6,.1,.1,'#c89a80')
    return s
# ═══ LA PALA: dietro la spalla. Una tacca per ogni stella sepolta; l'ultima fila aspetta la quinta
def pala():
    lg=[(212,430),(222,560),(236,700),(246,840)];h,m,t,u=tubo_h(lg,lambda t:34,.8);H=np.where(m>0,h,0)+1.6*np.sin(u*9+rm_(40,5700)*2)*m+rm_(5,5701)*.6;s=posa(rendi(H,m,fondi(('#c8a078','#6e4a34','#22121a'),SASSO,np.clip(.2+.3*rm_(16,5702),0,.6)),base=.28,forza=.62,seme=5703,l=520,riga=.4),m,6.4,5704,(6,10,8,.5))
    P=cr([(196,84),(222,104),(262,148),(290,206),(300,272),(294,334),(282,372),(250,380),(208,384),(160,382),(124,376),(110,336),(104,270),(116,206),(142,150),(172,108)],True,8);m=masc(P);Hm=gonfia(m,20,700);H=-Hm*.7+24*np.exp(-((XX-206)/13)**2)*sm(110,220,YY)+9*np.exp(-((sfoca(m,5)-.62)/.10)**2)+(12*np.exp(-((YY-372)/9)**2))*(np.abs(XX-206)>20)
    for x,y,r,a in((262,262,26,-9),(146,310,20,8),(250,176,16,-7)):bozza(H,x,y,r,r*.8,a)
    H+=rm_(20,5710)*2.+rm_(5,5711)*1.2;ru=np.clip(sm(.1,1.,rm_(26,5712)+.5*rm_(8,5713)),0,1);p=fondi(('#cdd0de','#6e7090','#1a1730'),('#c07848','#74381f','#220e12'),np.clip(ru*.85,0,.85));fi=np.exp(-((sfoca(m,4)-.62)/.10)**2)*sm(330,260,YY);p=fondi(p,('#f6f6fa','#b0b4cc','#44446a'),fi*.8);po=sm(.2,.9,(190-YY)/70+rm_(12,5714)*.4)*m;p=fondi(p,POLV,po*.85);H+=po*(4+rm_(3,5715)*1.6)
    s+=posa(rendi(H,m,p,base=.33,forza=.64,seme=5716,l=560,riga=.35,bagno=.22,luc=16,viola=.3),m,8.4,5717,(8,14,12,.55));R=random.Random(6)
    for gx,gy,n in((130,214,5),(234,216,5),(128,276,5),(240,278,4)):   # le tacche
        for k in range(min(n,4)):x=gx+k*11+R.uniform(-1.5,1.5);d_=R.uniform(-2,2);q=[(x-d_,gy+R.uniform(-3,3)),(x+R.uniform(-.6,.6),gy+18),(x+d_,gy+38+R.uniform(-4,4))];s+=brush(q,5.4,.1,.3,INK,.92)+brush([(a+2.2,b+1) for a,b in q],1.8,.2,.4,'#f0ece8',.9)
        if n==5:q=[(gx-9,gy+30),(gx+16,gy+18),(gx+44,gy+6)];s+=brush(q,5.4,.1,.3,INK,.92)+brush([(a+1,b+2.4) for a,b in q],1.8,.2,.4,'#f0ece8',.9)
    # il collo di ferro che tiene il manico
    h,m,t,u=tubo_h([(206,320),(207,390),(210,440),(214,500)],lambda t:float(np.interp(t,[0,.25,.5,1],[10,34,50,46])),.8);H=np.where(m>0,h,0)-7*np.exp(-((u-.05)/.10)**2)*m*sm(.3,.5,t)+rm_(5,5720)*.9;s+=posa(rendi(H,m,fondi(FERRO,RUGG,np.clip(.35+.5*rm_(14,5721),0,.9)),base=.31,forza=.64,seme=5722,l=560,riga=.3,bagno=.2,luc=16),m,6,5723,(5,9,7,.6))+brush([(209,392),(211,440),(215,496)],4,.3,.1,INK,.9)
    for x,y in((198,470),(228,468)):s+=f'<circle cx="{x}" cy="{y}" r="7" fill="{INK}"/><circle cx="{x-1}" cy="{y-1}" r="4.600" fill="#9a8a92"/><circle cx="{x-2}" cy="{y-2.4}" r="1.600" fill="#f4f0f0"/>'
    for j in range(24):y=150+j*9.4;x=float(np.interp(y,[104,148,206,272,334,372],[222,262,290,300,294,282]))-4;l=R.uniform(12,28);s+=brush([(x,y),(x-l*.5,y+3),(x-l,y+7)],3.8,.03,.9,INK,.88)
    for j in range(9):y=112+j*10;s+=brush([(219+j*.1,y+60),(228,y+63),(236+R.uniform(-3,5),y+67)],3,.05,.9,INK,.75)
    return s
# ═══ LA MANO: tiene chiuso il cappotto. Ossa, nocche, unghie
DIT=[([(872,966),(826,936),(784,930),(748,942),(724,968)],44),([(852,1004),(806,980),(762,980),(724,998),(704,1028)],46),([(852,1044),(808,1028),(766,1032),(734,1052),(718,1080)],43),([(868,1082),(832,1074),(798,1084),(772,1104),(760,1128)],36)]
POL=[(930,990),(908,936),(872,896),(836,880),(806,882)]
SPO=lambda P:[(x+15*min(1,max(0,(1010-x)/130)),y) for x,y in P]
DIT=[(SPO(P),w) for P,w in DIT];POL=SPO(POL)
def mano():
    dor=masc(cr(SPO([(1030,1096),(996,1050),(950,1000),(908,962),(872,944),(844,960),(832,1000),(832,1044),(848,1084),(876,1104),(918,1124),(966,1156),(1010,1176)]),True));H=np.where(dor>.02,gonfia(dor,46,900),-1e3);H=H*np.where(dor>.02,.18+.82*sm(852,985,XX),1);M=dor.copy()
    for (P_,w),x0 in zip(DIT,(0,14,28,42)):x,y=P_[0];solco(H,[(986-x0*.6,1078+x0),((986+x)/2+4,(1078+x0+y)/2-6),(x+10,y+2)],6.6,-13,0,.4,.12)
    for P in([(1000,1120),(960,1078),(930,1066),(900,1026)],[(960,1078),(944,1040),(916,1006)]):solco(H,P,4,-7,0,.2,.35)
    bozza(H,1000,1086,20,18,14)
    lp=lambda t:46*(1-.18*t)*(.80+.18*math.exp(-((t-.56)/.09)**2)+.16*math.exp(-((t-.88)/.09)**2))*(1 if t<.95 else 1-.3*((t-.95)/.05)**2);hp,mp,tp,up=tubo_h(POL,lp,.85);H=np.where(mp>0,somma(H,hp+8*sm(0,.3,tp)-4*sm(.8,1,tp),18*(1-sm(.2,.4,tp))+3),H);M=np.maximum(M,mp);dd=[]
    for i,(P_,w) in list(enumerate(DIT))[::-1]:
        h,m,t,u=tubo_h(P_,snodi(w),.92,20);h=np.where(m>0,h*(1-.10*np.exp(-((t-.62)/.10)**2))+16*np.exp(-((t-.44)/.20)**2)+(9-2*i)*sm(0,.2,t)-22*sm(.80,1.02,t),-1e3);kk=2.5+24*(1-sm(.08,.30,t));H=np.where(m>0,somma(H,np.maximum(h,-26)-kk*.25,kk),H);M=np.maximum(M,m);dd.append((i,m,t,u))
    R=random.Random(31);RU=[]
    for i,(P_,w) in enumerate(DIT+[(POL,40)]):
        Q_=cr(P_,False,20)
        for c0,L_ in(((.44,((-.050,.30,-7),(-.012,.36,-3),(.030,.27,5),(.062,.17,6))),(.80,((-.018,.27,-4),(.016,.22,4)))) if i<4 else ((.56,((-.04,.30,-6),(0,.36,-2),(.04,.26,5))),)):
            for o,l,cu in L_:t0=c0+o+R.uniform(-.006,.006);x,y=at(Q_,t0);x1,y1=at(Q_,t0+.02);a=math.atan2(y1-y,x1-x);g=a+math.pi/2+R.uniform(-.16,.16);l=w*l*R.uniform(.85,1.15);k1,k2=l*R.uniform(.6,1.1),l*R.uniform(.8,1.1);cu*=R.uniform(.7,1.2);P=[(x-math.cos(g)*k1+math.cos(a)*cu,y-math.sin(g)*k1+math.sin(a)*cu),(x,y),(x+math.cos(g)*k2+math.cos(a)*cu,y+math.sin(g)*k2+math.sin(a)*cu)];RU.append((P,R.uniform(2.2,3.2)));solco(H,P,3,5,0,.4,.4)
    H=np.where(M>.02,np.maximum(H,-26),0)
    for (P_,w),q in zip(DIT,(18,19,18,15)):x,y=P_[0];H=H+(M>.02)*q*np.exp(-((np.hypot((XX-x-2)/18,(YY-y)/16))**2)**1.15)
    H0=riempi(H.copy(),M);H=H0+(rm_(9,5800)*1.7+rm_(3.2,5801)*1.1+rm_(24,5802)*1.6)*M;noc=sum(np.exp(-(((XX-at(cr(P_,False,20),q)[0])/18)**2+((YY-at(cr(P_,False,20),q)[1])/15)**2)) for P_,_ in DIT for q in(.0,.44,.80));p=fondi(SASSO,OLIVA,np.clip(.34+.42*rm_(40,5803),0,1));p=fondi(p,CARNE,np.clip(noc*.42,0,.5));cr_=np.clip((H-sfoca(H,7)-1.6)/5,0,1);p=fondi(p,CEN,cr_*.4);cav=np.clip(sfoca(H0,6)-H0,0,30)
    C=rendi(H,M,p,base=.30,forza=.64,zl=34,k=2.0,s=4,riga=.25,lampo=1.5,r0=110,l=170,copre=np.clip(.95*sm(830,900,XX),0,.95),seme=5804,scuro=cav*.012,viola=.26);n=(np.clip((sfoca(H0,3.6)-H0-3.0)/2.2,0,1)*M)[...,None];C=C*(1-n*.88)+esa('#0e0712')*n*.88;s=posa(C,M,7.4,5805,(7,13,10,.72))
    for P,w in RU:s+=brush(P,w,.4,.5,INK,.85,mn=.02)
    for P in([(872,944),(846,936),(818,952)],[(838,1000),(812,1002),(792,1002)],[(840,1044),(812,1050),(790,1052)]):s+=brush([(x,y+18) for x,y in P],4.8,.3,.6,INK,.85)
    for (P_,w),(u0,l_) in zip(DIT+[(POL,40)],((.925,19),(.925,20),(.925,19),(.925,16),(.92,20))):   # unghie spesse, gialle, orlate di terra
        Q0=cr(P_,False,20);x,y=at(Q0,u0);x1,y1=at(Q0,min(.999,u0+.03));a=math.atan2(y1-y,x1-x);L_=lambda q:[(x+c*l_*math.cos(a)-d*w*.36*math.sin(a),y+c*l_*math.sin(a)+d*w*.36*math.cos(a)) for c,d in q];Qn=cr(L_([(-.70,-.48),(-.82,0),(-.70,.5),(0,.70),(.62,.66),(1.02,.44),(1.14,.02),(1.02,-.42),(.58,-.66),(0,-.70)]),True,6);m=masc(Qn);h=gonfia(m,9,200,3);v=((XX-x)*math.cos(a)+(YY-y)*math.sin(a))/l_;q_=(XX-x)*-math.sin(a)+(YY-y)*math.cos(a)
        s+=immagine(np.zeros((N,N,3),np.float32)+esa('#1c0a14'),np.clip((sfoca(m,3)-.10)*2.0,0,.7)*(1-m))+contorno(m,3.,5810)+immagine(rendi(h+np.sin(q_*1.1+rm_(6,5811)*2)*.3,m,fondi(('#efe0b4','#a8906a','#3a2828'),('#4a4048','#221a26','#0c0810'),np.clip(sm(.55,1.,v)*.9+.25*rm_(5,5812),0,.9)),base=.36,forza=.52,bagno=.4,luc=22,zl=60,seme=5813,riga=0),m,1)
    for j in range(17):t=j/16;x,y=1008-t*160,1172-t*82+10*math.sin(t*3);l=R.uniform(14,28);s+=brush([(x,y),(x+l*.2,y-l*.5),(x+l*.5,y-l)],3.6,.05,.9,INK,.85)   # il taglio della mano, in ombra
    return s
MAN=[(936,1160),(950,1122),(980,1082),(1020,1052),(1042,1050),(1088,1078),(1134,1124),(1166,1180),(1176,1240),(916,1240),(922,1196)]
def manica():
    m=masc(cr(MAN,True,8));H=gonfia(m,52,900)
    for P,w,h,l in(([(1052,1066),(1064,1120),(1040,1176),(1050,1240)],13,18,1),([(980,1140),(1010,1180),(1000,1240)],12,15,1),([(1110,1112),(1112,1170),(1130,1240)],12,15,1)):pb.piega(H,P,w,h,l)
    H,p=stoffa(H,m,5900,liso=1.2);C=rendi(H,m,p,base=.29,forza=.62,zl=90,k=2.6,riga=.5,seme=5905,l=330);s=posa(scur(C,.35*sm(1140,1240,YY),.6),m,8,5906,(6,12,10,.62));s+=''.join(pb.segna(P,5.4,1,5907+j) for j,P in enumerate(([(1052,1066),(1064,1120),(1040,1176),(1050,1240)],[(980,1140),(1010,1180),(1000,1240)],[(1110,1112),(1112,1170),(1130,1240)])))
    return s+ottavio.cuci([(954,1168),(972,1126),(1004,1092),(1044,1072)],14,7,5910,'#a08c8c',2.)
def polsino():   # il buio dentro la manica: la mano esce da li'
    e=cr([(934,1164),(948,1120),(980,1080),(1022,1050),(1040,1060),(1026,1096),(996,1134),(956,1168)],True,8);m=masc(e);return contorno(m,7,5920)+immagine(np.zeros((N,N,3),np.float32)+esa('#0c0610'),m)
def raggi():   # la luce nell'aria: passa dove le costole la lasciano passare
    an=np.arctan2(YY-SY,XX-SX);g=righe(2.6,6);st=.6+(np.clip(.55+.30*np.sin(an*17+rm_(200,5950)*2)+.25*np.sin(an*31+1.3),0,1)-.6)*sm(80,190,DS);a=.30*np.exp(-(np.maximum(0,DS-60)/170)**1.2)*(1-.75*g)*(.35+.65*st);a=a*sfoca(np.maximum(np.maximum(masc(FSX),masc(FDX)),np.maximum(masc(PET),masc(TESTA))),3);a=np.where(a<.006,0,a-.006);s=immagine(np.zeros((N,N,3),np.float32)+esa('#ffb45a'),a);R=random.Random(8)
    for _ in range(22):   # polvere che si accende quando passa nel raggio
        h=R.uniform(-2.7,-.4);r=R.uniform(90,330);x,y=SX+r*math.cos(h),SY+r*math.sin(h);q=R.uniform(1.,2.6);s+=f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{q*2.4:.1f}" fill="#ffb050" opacity=".10"/><circle cx="{x:.1f}" cy="{y:.1f}" r="{q:.1f}" fill="#ffeab8" opacity="{.9-r/500:.2f}"/>'
    return s
PEZZI=dict(pala=pala,collo_d=collo_d,cavita=cavita,stella=stella,costole=costole,dita=dita,petto=petto,falda_s=falda_s,falda_d=falda_d,tasca=tasca,testa=lambda:gira(testa()),segni=lambda:gira(segni()),occhi=lambda:gira(occhi()),polsino=polsino,mano=mano,manica=manica,raggi=raggi)
def fai(k):
    import pezzi;j=list(PEZZI).index(k);pezzi.nid[0]=6000000+j*3000;random.seed(1500+j);Q.seed(1550+j);return PEZZI[k]()
if __name__=='__main__':   # senza nomi li rifa' tutti; coi nomi rifa' quelli e tiene gli altri da cosimo.pk
    from multiprocessing import Pool
    import pickle,os
    F=sys.argv[1:] or list(PEZZI);C=pickle.load(open('cosimo.pk','rb')) if sys.argv[1:] and os.path.exists('cosimo.pk') else {};F+=[k for k in PEZZI if k not in C and k not in F]
    with Pool(4) as p:C.update(zip(F,p.map(fai,F,chunksize=1)))
    pickle.dump(C,open('cosimo.pk','wb'));salva('strati/cosimo.svg',1200,1200,''.join(C[k] for k in PEZZI))
