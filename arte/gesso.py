# Il Cactus di Gesso (Luna Storta): sotto la polvere c'era un vuoto a forma di persona; l'hanno riempito di gesso per sapere chi era. Il gesso ha preso, e poi ha continuato a crescere.
# Fuori e' pietra vecchia come le altre; dove si rompe si vede il gesso bianco, e dentro il vuoto c'e' ancora: guarda fuori, e ride. Le spine sono i ferri dell'armatura. Sul braccio il vuoto ha fatto un fiore che inghiotte la luce.
# Il vaso e' un casco da astronauta rovesciato. python3 gesso.py -> strati/gesso.svg
import sys
from crateria import *
import luna_pezzi,muschio
nero=muschio.nero;LETT=luna_pezzi.LET
LETT.update({'V':[[(0,0),(.48,1),(.95,0)]],'U':[[(.04,0),(.02,.62),(.24,.98),(.70,.98),(.92,.62),(.92,0)]]})
GESSO=('#fbf6ea','#bdb4b8','#4a3c54');ALLU=('#dfe3ee','#7d8098','#1d1a33');ORO=('#fff0b0','#c87c24','#2c100c');RUGGI=('#cc7a40','#7e341a','#260c10');NOTTE=('#a084f4','#30206e','#08050f');LABB=('#b08a90','#60404e','#200e1c');VIOLA=('#b4a8d8','#544878','#160e2a');DENTI=('#f0e4c4','#a89670','#42302c')
VI=.25*esa('#5a4ab0')
def scur(C,b,t=.80):return C*(1-np.clip(b,0,t)[...,None]*(1-VI))
def ga_(x,y,a,b,e=1.):return np.exp(-(((XX-x)/a)**2+((YY-y)/b)**2)**e)
def grana_(seme,k=1.):return (rm_(9,seme)*1.3+rm_(3.4,seme+1)*1.1+rm_(1.6,seme+2)*.6)*k
def alone(x,y,rx,ry,c,op):r=((XX-x)/rx)**2+((YY-y)/ry)**2;m=np.clip(np.exp(-r*2.2)*op,0,1);m=np.where(m<.012,0,m-.012);return immagine(np.zeros((N,N,3),np.float32)+esa(c),m)
# ═══ IL VUOTO: lo stesso dappertutto
_v=None
def vuoto():
    global _v
    if _v is None:
        n=np.clip(.30+.20*rm_(46,1500)+.12*rm_(18,1501)+.05*rm_(7,1502),0,1);C=rampa(NOTTE,n*.62);t=np.clip(.35*rm_(60,1503)-.1,0,.5)[...,None];_v=C*(1-t)+esa('#1c5a78')*t*(.35+n[...,None])
    return _v
def stella(x,y,a,c='#fff6dc'):return f'<path d="M{x:.1f} {y-a:.1f}Q{x:.1f} {y:.1f} {x+a:.1f} {y:.1f}Q{x:.1f} {y:.1f} {x:.1f} {y+a:.1f}Q{x:.1f} {y:.1f} {x-a:.1f} {y:.1f}Q{x:.1f} {y:.1f} {x:.1f} {y-a:.1f}Z" fill="{c}"/>'
def dentro(P):
    def f(x,y):
        c=False
        for (a,b),(d,e) in zip(P,P[1:]+P[:1]):
            if (b>y)!=(e>y) and x<(d-a)*(y-b)/(e-b)+a:c=not c
        return c
    return f
def stelle(P,n,seme,r=(.9,2.2),via=()):   # sparse, mai ammucchiate; via = cerchi da lasciare liberi
    R=random.Random(seme);xs,ys=zip(*P);s='';D=dentro(P);o=[];g=0
    while len(o)<n and g<4000:
        g+=1;x,y=R.uniform(min(xs),max(xs)),R.uniform(min(ys),max(ys))
        if not D(x,y) or any(math.hypot(x-a,y-b)<c for a,b,c in via) or any(math.hypot(x-a,y-b)<14 for a,b in o):continue
        o.append((x,y));a=R.uniform(*r);s+=stella(x,y,a*2.8) if len(o)%5==1 else f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{a:.1f}" fill="{R.choice(("#ffffff","#d8d0ff","#ffeec0"))}"/>'
    return s
# ═══ IL CORPO: testa, tronco e due braccia nodose. Una pelle sola
ROT=[(648,102),(660,130),(692,124),(704,158),(738,162),(750,200),(782,214),(786,254),(812,280)]   # il pezzo di cranio che manca
TE=ROT+cr([(812,280),(818,332),(806,386),(822,436),(808,490),(784,540),(772,594),(746,644),(706,686),(652,708),(594,711),(538,702),(492,672),(458,628),(438,574),(412,518),(388,468),(398,420),(382,366),(376,306),(386,240),(414,178),(460,132),(512,108),(580,97),(648,102)],False,6)[1:-1]
onda=lambda t,n:.034*np.sin(t*13+n*2.1)+.016*np.sin(t*31+n)
COR=([(606,640),(604,740),(600,830),(602,940)],lambda t:float(np.interp(t,[0,.2,.4,.6,.8,1],[204,214,238,276,306,306]))+5*math.sin(t*26))
nodo=lambda w,c:(lambda t:float(np.interp(t,*w))*(1+.13*math.cos((t*c-.45)*2*math.pi)))
BR1=([(570,812),(470,836),(372,826),(292,772),(250,690),(244,566)],nodo(([0,.2,.5,.8,1],[150,142,132,124,120]),3.1))
BR2=([(640,806),(742,830),(836,810),(888,754),(900,694)],nodo(([0,.3,.7,1],[150,138,128,126]),2.6))
COS=((6,.2618),(4,.3927),(4,.3927));AMP=(27,21,21)
def off(P,W,t,u):C_=cr(P,False,14);a,b=at(C_,max(0,t-.01)),at(C_,min(1,t+.01));l=math.dist(a,b);c=at(C_,t);z=W(t)/2*u;return (c[0]-(b[1]-a[1])/l*z,c[1]+(b[0]-a[0])/l*z)
OC=(500,396)   # l'occhio rimasto
BUCO=ROT[:-1]+[(800,286),(784,316),(797,350),(781,386),(795,424),(772,452),(778,494),(754,514),(748,552),(728,562),(714,524),(690,508),(684,474),(652,458),(640,424),(616,402),(628,368),(608,332),(630,300),(616,262),(642,232),(628,196),(650,166),(636,134)]
BO=[(494,634),(514,598),(548,578),(592,571),(636,577),(672,596),(694,632),(678,660),(640,673),(592,677),(544,671),(508,659)]
CREPE=(([(728,562),(722,590),(704,612),(694,632)],7),([(722,590),(738,610),(736,636)],4.6),([(608,332),(584,322),(574,300),(548,292)],6),([(574,300),(580,274)],4),([(628,196),(604,190),(592,166)],5),([(616,402),(600,410),(590,430)],5),([(772,452),(796,466),(800,490)],4.6),([(797,350),(812,346)],4),([(442,486),(456,510),(448,538),(462,566)],5),([(408,300),(428,290),(436,266)],4.4))
PIEG=(([(556,500),(514,536),(484,586),(474,640)],8,22,10),([(700,540),(724,580)],6,16,-8),
      ([(440,300),(476,262),(530,250),(576,266)],7,18,8),([(452,262),(494,224),(548,214),(596,226)],6.4,15,7),([(478,218),(520,188),(566,180)],5,10,5),
      ([(564,436),(538,452),(500,458),(456,444)],7,17,-8),([(552,462),(516,480),(474,474)],5.4,12,-5),([(436,388),(418,374),(406,376)],5,12,-5),([(434,408),(414,408),(402,418)],5,12,-5),([(440,428),(424,438),(416,452)],4.6,11,-4),
      ([(596,340),(584,364),(592,386)],6,18,5),([(570,330),(562,352)],5,13,4),
      ([(430,500),(440,556),(462,612),(470,664)],6.4,18,8),([(452,560),(476,620),(500,672)],5.4,14,6),([(796,520),(776,574),(762,626)],6,16,-7),([(752,570),(744,620),(724,664)],5,13,-6),([(546,688),(592,696),(642,690)],6,12,5))
BAVA=[(566,108),(572,150),(562,206),(570,262),(560,300)],[(598,712),(604,760),(596,820),(600,880)]   # dove si chiudevano le due meta' dello stampo
BUCHE=((470,166,9),(536,150,6),(420,344,7),(604,470,6),(524,560,7),(430,452,6),(806,310,5),(384,790,8),(296,706,7),(780,836,8),(862,776,7),(560,824,7),(668,800,7))
def pungo():   # dove nascono le spine: (x, y, direzione, quante, lunghezza, apertura); sui dorsi delle coste, sfalsate
    R=random.Random(77);o=[]
    for n,((P,W),L_) in enumerate(((COR,((-.5,(.36,.58)),(0,(.30,.50,.70)),(.5,(.40,.62)))),(BR1,((-1,(.20,.36,.50,.64,.80)),(-.707,(.30,.56,.74)),(0,(.40,.66)),(.707,(.28,.52,.78)),(1,(.50,.80)))),(BR2,((-1,(.44,.80)),(-.707,(.44,.76)),(0,(.30,.60)),(.707,(.48,.82)),(1,(.26,.44,.62,.82)))))):
        for i,(u,ts) in enumerate(L_):
            for t in ts:
                t=t+R.uniform(-.015,.015)
                a,b=off(P,W,t,u+(float(onda(t,n)) if abs(u)<1 else 0)),off(P,W,t,0);g=math.degrees(math.atan2(a[1]-b[1],a[0]-b[0])) if u else 100;bordo=abs(u)==1;k=1.35 if bordo else 1.;o.append((a[0],a[1],g,(4 if bordo else R.choice((3,4))),(R.uniform(42,62) if bordo else R.uniform(28,38)),(32 if bordo else 58)))
    for x,y,g,n,l in((382,250,196,4,54),(376,330,184,4,58),(400,424,184,3,40),(424,166,222,4,54),(488,116,248,4,54),(566,97,268,3,44),(820,330,-4,4,54),(823,436,4,4,56),(800,512,18,4,48),(770,604,22,4,46),(738,656,38,3,40),(440,214,215,4,34),(520,140,250,3,32)):o.append((x,y,g,n,l,30 if l>36 else 54))
    return o
SPI=None
def spi():
    global SPI
    if SPI is None:SPI=pungo()
    return SPI
_f=None
def forma():
    global _f
    if _f is not None:return _f
    md=masc(TE);tondo=masc(cr([(648,102),(724,132),(782,196),(812,280),(818,332),(806,386),(822,436),(808,490),(784,540),(772,594),(746,644),(706,686),(652,708),(594,711),(538,702),(492,672),(458,628),(438,574),(412,518),(388,468),(398,420),(382,366),(376,306),(386,240),(414,178),(460,132),(512,108),(580,97)],True,6));Hd=gonfia(tondo,128,2400);V=np.zeros((N,N),np.float32)
    # il viso: orbite, zigomi, guance scavate, naso
    bozza(V,498,340,74,18,32,-14,2.4);bozza(V,*OC,72,44,-50,0,2.6);bozza(V,694,344,60,18,28,10,2.4);bozza(V,438,474,46,34,32,-20);bozza(V,786,470,40,34,26,18);bozza(V,466,566,36,54,-32,14);bozza(V,746,590,32,50,-28,-14);bozza(V,404,392,20,34,-16)
    Hq,mq,tq,uq=tubo_h([(588,352),(584,410),(588,470),(592,534)],lambda t:44+56*min(1,t*1.35),1.);V+=np.where(mq>.01,np.clip(1-uq*uq,0,1)**1.6*(38+32*np.clip(tq*1.3,0,1))*sm(0,.26,tq)*sm(.98,.74,tq),0);bozza(V,590,494,36,29,52,0,2.4);bozza(V,548,506,19,18,30,0,2.4);bozza(V,632,506,18,18,28,0,2.4);bozza(V,594,620,118,62,14,0,3.);bozza(V,594,692,60,18,22,0,2.4)
    bozza(V,OC[0],OC[1],58,36,22,0,2.6)
    for q,w,h,l in PIEG:solco(V,q,w,h,l,.15,.25)
    H=np.where(tondo>.02,Hd+V,-1e3).astype(np.float32);m=md.copy();T3=[];cop=1-np.clip(tondo-md,0,1)
    for n,((P,W),(c,_)) in enumerate(zip((COR,BR1,BR2),COS)):
        Ht,mt,T,S=tubo_h(P,W,.74,30);T=np.where(mt>0,sfoca(T*(mt>0),7)/np.maximum(sfoca((mt>0)*1.,7),1e-3),T)
        if n==2:   # il braccio rotto: finisce a denti
            e0,e1=off(P,W,.99,0),off(P,W,1,0);l=math.dist(e0,e1);s_=((XX-e1[0])*(e1[0]-e0[0])+(YY-e1[1])*(e1[1]-e0[1]))/l;mt=mt*np.clip(.5-s_,0,1)
        Su=np.clip(S-onda(T,n),-.999,.999);fi=np.arcsin(Su);fo=sm(.16,.34,T) if n==0 else sm(.08,.22,T);r=np.sqrt(np.abs(np.cos(fi*c))+1e-4)-1;Ht=np.where(mt>0,sfoca(np.where(mt>0,np.maximum(Ht,-40)+AMP[n]*r*fo,0),2.4),-1e3);T3.append((mt,T,S,fo,r));H=somma(H,Ht,26);m=np.maximum(m,mt)
    H=riempi(np.maximum(H,-60),m)
    for n,(P,W) in enumerate((BR1,BR2)):   # i nodi: una strozzatura, e la carne che sporge sopra e sotto
        for t in ((.31,.63,.93) if n==0 else (.37,.75)):q=[off(P,W,t+.060*(1-u*u)+.010*math.sin(u*9+t*20),u) for u in np.linspace(-1,1,13)];solco(H,q,10,26,0,.12,.12)
    for x,y,g,n,l,ap in spi():bozza(H,x,y,13,12,8,0,2.)
    for q in BAVA:sg,d,t,z=lin(q,14);H[sg]+=(9+4*np.sin(t*60)*np.sin(t*23))*np.exp(-(d/3.6)**2)*punta(t,.05,.08)
    for x,y,a in BUCHE:q=np.hypot((XX-x)/a,(YY-y)/(a*.82));H+=-a*.95*np.clip(1-q**2.4,0,1)+a*.34*np.exp(-((q-1.16)/.2)**2)
    # scheggiature: la pelle vecchia e' saltata e sotto e' bianco
    via=np.clip(ga_(*OC,90,60,2)+ga_(594,622,130,74,2)+ga_(590,480,60,70,2),0,1);sc=sm(1.62,1.74,rm_(15,1551)+.22*rm_(4,1552)-3*via)*m;H=H-6*sc+3*np.clip(sfoca(sc,3)-sc,0,1)
    H=H+(rm_(26,1510)*3.2+rm_(9,1511)*2.+rm_(3.2,1512)*1.15)*m;b=masc(BUCO);bs=sfoca(b,7)
    for q,w in CREPE:solco(H,q,w*1.1,26,0,.02,.6)
    H=H+6*np.exp(-((bs-.22)/.10)**2)*(1-b);_f=(H,m,md,T3,sc,b);return _f
def ruggine():   # sotto i ferri un alone, e una riga che scende
    r=np.zeros((N,N),np.float32);R=random.Random(19);wx=rm_(26,1520)*3
    for x,y,g,n,l,ap in spi():
        e=R.uniform(18,64);w=R.uniform(2.6,4.8);dy=YY-y;r+=.85*np.exp(-((XX-x)**2+dy**2)/(2*7.5**2))+.62*np.exp(-((XX-x-wx-R.uniform(-3,3))/w)**2)*sm(-2,6,dy)*np.clip(1-dy/e,0,1)**.7
    return np.clip(r,0,1)
def corpo():
    H,m,md,T3,sc,b=forma();giu=sm(660,880,YY);p=fondi(SASSO,OLIVA,np.clip(.34+.44*rm_(56,1540)+.26*giu,0,1));p=fondi(p,VIOLA,np.clip(.14+.26*rm_(44,1541)-.1*giu,0,.5));cr_=np.clip((H-sfoca(H,7)-1.6)/5,0,1);p=fondi(p,GESSO,np.clip(.42*cr_+.10,0,.55))
    p=fondi(p,CARNE,np.clip(.52*ga_(OC[0],OC[1]+6,74,44)+.40*ga_(590,508,40,24)+.34*ga_(594,622,120,64),0,.62));p=fondi(p,GESSO,np.clip(sc*.95,0,.95));wb=np.clip(np.exp(-((sfoca(b,5)-.30)/.16)**2)*(1-b)*(1.1+.5*rm_(8,1553)),0,.85);p=fondi(p,GESSO,wb)
    ru=ruggine();p=fondi(p,RUGGI,np.clip(ru*(.72+.2*rm_(5,1543)),0,.88));C=luci(H,p,base=.295,forza=.70,cavo=.040,seme=1542,viola=.28,bagno=.08,luc=20)
    C=C+(1-C)*(.30*ga_(581,456,12,46)+.26*ga_(582,488,19,13))[...,None]*esa('#d8d4e4')
    mc,T,S,fo,r=T3[0];gi=YY-706+((XX-600)/110)**2*26
    bu=.60*ga_(OC[0],OC[1]-22,82,30,1.3)+.42*ga_(OC[0]-6,OC[1]+38,62,16,1.2)+.40*sm(724,822,XX+rm_(20,1544)*8)*md+.50*ga_(464,574,38,58)+.52*ga_(748,594,36,56)+.40*ga_(590,532,60,11)+.34*ga_(556,560,46,12)+.24*ga_(404,396,26,40)+.78*np.exp(-(np.maximum(0,gi)/50)**2)*mc*(1-md)+.60*sm(800,872,YY)*mc
    for n,(mt,T,S,fo,r) in enumerate(T3):bu=bu+mt*(1-md)*fo*(.46*sm(.05,.95,-S if n==0 else S)+.55*np.clip(-r*1.15-.22,0,1))
    bu=bu+.55*ga_(246,656,90,36)+.40*ga_(480,866,90,20)+.40*ga_(724,866,80,20)
    return posa(scur(C,bu,.84),m,9.2,1545,(12,20,18,.66))
def segni():
    s='';R=random.Random(5);H,m,md,T3,sc,b=forma()
    for q,w,h,l in PIEG:s+=brush(q,w,.2,.45,INK,.95)
    # il naso
    s+=shape([(604,520),(618,510),(632,515),(624,526),(609,527)],'#0c050c')+shape([(578,521),(564,511),(551,516),(559,527),(574,527)],'#0c050c')+brush([(576,532),(591,539),(607,531)],5,.2,.2)+brush([(640,492),(650,507),(643,522),(630,529)],6,.2,.3)+brush([(540,494),(531,509),(538,524),(551,530)],6,.2,.35)+brush([(585,546),(582,560)],3.4,.1,.7)+brush([(602,546),(604,560)],3.4,.1,.7)+brush([(610,430),(618,454),(632,476)],4.6,.7,.2,INK,.9)
    for j in range(12):y=436+j*5.4;s+=brush([(624-j*.2+j*1.2,y),(614+j*1.1,y+3),(606+j,y+3)],2.8,.03,.9,INK,.75)
    # valli tra le coste e tratteggio dentro le valli
    for n,((P,W),(c,f0)) in enumerate(zip((COR,BR1,BR2),COS)):
        for j in range(3 if n==0 else 2):
            for v in(1,-1):
                u=math.sin(f0*(2*j+1))*v;t=(.24 if n==0 else .17)+R.uniform(0,.03);e=.90 if n==0 else (.95 if n==1 else .975)
                while t<e:
                    t1=min(e,t+R.uniform(.16,.34));q=[off(P,W,t+(t1-t)*i/5,u+float(onda(t+(t1-t)*i/5,n))) for i in range(6)];s+=brush([(x+R.uniform(-1,1),y+R.uniform(-1,1)) for x,y in q],(7.4 if j<2 else 5)*R.uniform(.8,1.05),.18,.3,INK,.94);t=t1+R.uniform(.004,.02)
                k=(.28 if n==0 else .20)
                while k<e-.02:   # trattini che scendono nella valle
                    lato=(-1 if n==0 else 1);uu=u+float(onda(k,n));l=R.uniform(.09,.20);s+=brush([off(P,W,k,uu),off(P,W,k+.006,uu-lato*l*.5),off(P,W,k+.012,uu-lato*l)],3.2,.03,.9,INK,.85);k+=(.0165 if n==0 else .022)*R.uniform(.8,1.5)
        for j in range(52 if n==0 else 44):   # il lato in ombra
            t=.24+j*.0135 if n==0 else .13+j*.0195;u0=-1 if n==0 else 1
            if t<.96:l=R.uniform(.16,.34);p,q,z=off(P,W,t,u0*(1.04 if n else .985)),off(P,W,t+.006,u0*(1-l*.5)),off(P,W,t+.014,u0*(1-l));s+=brush([p,q,z],4,.03,.9,INK,.9)
        if n:
            s+=''.join(brush([off(P,W,t,v*1.01) for t in np.linspace(.17,.97,14)],5.4,.1,.1) for v in(1,-1))
            for t in ((.31,.63) if n==1 else (.37,.75)):
                z_=lambda u:t+.060*(1-u*u)+.010*math.sin(u*9+t*20);q=[off(P,W,z_(u),u) for u in np.linspace(-1,1,13)];s+=brush(q[:5],6.6,.05,.7,INK,.94)+brush(q[7:],7.4,.7,.05,INK,.94)
                for u in (-.9,-.78,-.64,-.5,.28,.42,.56,.70,.82,.92):a=off(P,W,z_(u),u);z=off(P,W,z_(u)-R.uniform(.03,.06),u*.98);s+=brush([a,((a[0]+z[0])/2+R.uniform(-1,1),(a[1]+z[1])/2),z],3,.03,.9,INK,.82)
    # la testa: guance e tempie in ombra
    c=TE;dx=sorted((y,x) for x,y in c if x>690 and y>280);sx=sorted((y,x) for x,y in c if x<560 and y>120);yd,xd=[a for a,_ in dx],[a for _,a in dx];ys,xs=[a for a,_ in sx],[a for _,a in sx]
    for j in range(36):y=292+j*10.8;x=float(np.interp(y,yd,xd))-4;l=R.uniform(16,38)*(1 if j%3 else 1.3);s+=brush([(x,y),(x-l*.5,y+3+j*.08),(x-l,y+8+j*.14)],4.4,.03,.9)
    for j in range(24):y=360+j*12.4;x=float(np.interp(y,ys,xs))+4;l=R.uniform(9,22);s+=brush([(x,y),(x+l*.5,y+3),(x+l,y+7)],3.6,.03,.9,INK,.85)
    for x0,y0,g,n_,l0 in((452,540,70,11,20),(748,566,112,10,20)):   # le guance scavate
        for j in range(n_):t=j/(n_-1);x,y=x0+(18*t if x0<600 else -14*t),y0+86*t;l=l0*R.uniform(.7,1.3);a=math.radians(20 if x0<600 else 160);s+=brush([(x,y),(x+l*.5*math.cos(a),y+l*.5*math.sin(a)),(x+l*math.cos(a),y+l*math.sin(a)+2)],3.4,.05,.85,INK,.85)
    s+=brush([(500,684),(536,703),(566,711),(596,714),(634,712),(668,703),(700,684)],8.4,.14,.14,INK,.96)
    for j in range(15):x=596+j*7.4+R.uniform(-2,2);y=float(np.interp(x,[500,536,596,668,700],[688,706,717,706,688]))+R.uniform(5,16);l=R.uniform(16,34);s+=brush([(x+l*.5,y-3),(x,y+2),(x-l*.6,y+9)],3.4,.2,.7,INK,.85)
    for q in BAVA:   # la bava dello stampo, spezzata
        C_=cr(q,False);t=.04
        while t<.95:t1=min(.97,t+R.uniform(.05,.16));P=[at(C_,t+(t1-t)*i/3) for i in range(4)];s+=brush([(x+4.6,y) for x,y in P],3.2,.2,.3,INK,.85);t=t1+R.uniform(.02,.07)
    for x,y,a in BUCHE:s+=brush([(x+a*math.cos(g),y+a*.82*math.sin(g)) for g in np.linspace(-3.3,.25,9)],min(4,2+a*.16),.3,.3)+brush([(x+a*1.02*math.cos(g),y+a*.84*math.sin(g)) for g in np.linspace(.5,2.6,7)],1.8,.3,.3,'#eef0ff',.6)
    for q,w in CREPE:
        P=[q[0]]
        for a,b_ in zip(q,q[1:]):P+=[((a[0]+b_[0])/2+R.uniform(-2.4,2.4),(a[1]+b_[1])/2+R.uniform(-2.4,2.4)),b_]
        s+=brush([(x-2.6,y-1.6) for x,y in P],w*.6,.05,.5,'#f4ecdc',.75)+brush(P,w+1.8,.04 if any(math.dist(q[0],b_)<3 for b_ in BUCO+BO+[(722,590),(574,300)]) else .35,.70)
    return s
# ═══ L'OCCHIO RIMASTO: la pupilla e' un buco, e da li' si vede dentro
def occhio():
    x,y=OC;A=[(x+a,y+b) for a,b in((-58,12),(-41,-13),(-8,-25),(27,-22),(55,2),(36,21),(3,28),(-32,24))];D=cr(A,True,8);m=masc(D);ix,iy,ri=x+15,y-1,19.
    d=np.hypot(XX-ix,(YY-iy)*1.02);an=np.arctan2(YY-iy,XX-ix);r=np.hypot((XX-x)/62,(YY-y+1)/54);H=np.sqrt(np.clip(1-r*r,0,1))*46+rm_(6,1570)*.7;p=fondi(('#f6eedc','#bcaaa2','#4c3246'),('#d87a6a','#903a34','#2c0c1a'),np.clip(sm(24,60,d)*.85+.2*rm_(9,1571),0,1));rb=ri*(1+.10*np.sin(an*5+1)+.07*np.sin(an*9+2));bu=np.clip(rb-d+.5,0,1);p=fondi(p,('#fffaf0','#d8ccc4','#6a5868'),np.exp(-((d-rb-3)/3.4)**2)*.9)
    C=luci(H,p,base=.46,forza=.48,cavo=0,seme=1572);om=sfoca(np.roll(1-m,10,0),7);C=C*(1-np.clip(om*1.15,0,.78))[...,None];s=immagine(C,m);R=random.Random(15);w=''
    for k in range(15):g=(k+R.uniform(.05,.8))*.4189;w+=brush([(x+math.cos(g)*58,y+math.sin(g)*29),(ix+math.cos(g+.2)*(ri+15),iy+math.sin(g+.2)*(ri+6)),(ix+math.cos(g+.05)*(ri+5),iy+math.sin(g+.05)*(ri+3))],2.6,.02,.8,'#a02a24',.85)
    for g,l in((.5,17),(2.4,22),(3.5,24),(4.4,12),(5.7,20)):w+=brush([(ix+ri*math.cos(g),iy+ri*math.sin(g)),(ix+(ri+l*.5)*math.cos(g+.14),iy+(ri+l*.5)*math.sin(g+.14)),(ix+(ri+l)*math.cos(g-.05),iy+(ri+l)*math.sin(g-.05))],3.2,.04,.7,INK,.92)   # il gesso dell'occhio e' crepato
    s+=clip(D,w+contorno(bu,3.6,1573)+immagine(vuoto()*(1-.7*np.clip(sfoca(np.roll(np.roll(1-bu,5,0),4,1),4)*1.3,0,1)[...,None]),bu)+stella(ix+4,iy+3,6.5)+''.join(f'<circle cx="{ix+a}" cy="{iy+b}" r="{q}" fill="#fff"/>' for a,b,q in((-7,-4,1.5),(-3,8,1.2),(8,-8,1.3),(1,-9,.9),(10,9,1.))))
    P=A[:5];s+=brush(P,14,.10,.10)+brush(A[4:]+[A[0]],6.4,.15,.15)+brush([(a+1,b+6) for a,b in A[4:]+[A[0]]],4.2,.25,.25,'#d89084',.9)+brush([(x-58,y-8),(x-36,y-29),(x-4,y-39),(x+30,y-35),(x+58,y-12)],5.6,.2,.25)
    L=cr(A[4:]+[A[0]],False)
    for j in range(11):   # ciglia: fil di ferro
        t=(j+.6)/11.2;a=at(L,t);e=11+7*math.sin(j*2.1+1);dx_=(.5-t)*26;q=[(a[0],a[1]+2),(a[0]+dx_*.35,a[1]+e*.55),(a[0]+dx_+math.sin(j*3)*2,a[1]+e+4)];s+=brush(q,4.6,.1,.55,INK)+brush([q[0],q[1]],1.7,.1,.5,'#c47c48')
    for j in range(9):t=(j+.7)/9.4;a=at(cr(P,False),t);s+=brush([(a[0],a[1]-5),(a[0]+(t-.5)*6,a[1]-10),(a[0]+(t-.5)*12,a[1]-15)],3.2,.05,.9,INK,.9)
    s+=brush([(x-86,y-24),(x-66,y-46),(x-24,y-64),(x+22,y-74),(x+54,y-84)],12,.45,.22,INK,.96)   # sopracciglio: alto al centro, come chi ha paura
    for j in range(13):t=.08+j*.072;a=at(cr([(x-86,y-24),(x-66,y-46),(x-24,y-64),(x+22,y-74),(x+54,y-84)],False),t);s+=brush([(a[0],a[1]-2),(a[0]+5,a[1]-9),(a[0]+11,a[1]-13)],3.4,.05,.85,INK,.9)
    # la lacrima di ruggine
    q=(x-20,y+30);P=[q,(q[0]-4,q[1]+20),(q[0]+1,q[1]+44),(q[0]-5,q[1]+70),(q[0]-2,q[1]+92)];H,mg,tt,u=tubo_h(P,lambda t:9-3*t+6*math.exp(-((t-.95)/.06)**2),1.);return s+posa(luci(np.maximum(H,0),RUGGI,base=.30,forza=.62,seme=1575,bagno=.8,luc=22),mg,3.6,1576,(2,4,4,.5))
# ═══ LA CREPA: il gesso e' un guscio, dentro c'e' ancora il vuoto, e guarda fuori
def occhiaccio(x,y,a,h,g,seme):
    c,s_=math.cos(math.radians(g)),math.sin(math.radians(g));A=[(x+u*c-v*s_,y+u*s_+v*c) for u,v in((-a,h*.15),(-a*.55,-h*.72),(0,-h),(a*.55,-h*.70),(a,h*.05),(a*.5,h*.66),(0,h*.88),(-a*.5,h*.72))];D=cr(A,True,7);m=masc(D);d=np.hypot(XX-x,YY-y);an=np.arctan2(YY-y,XX-x);fib=.5+.5*np.sin(an*26+d*.5);l=np.clip(1.18-d/a*.98+.10*fib*(d>5)-.30*np.clip(sfoca(np.roll(1-m,6,0),4)*1.5,0,1),0,1)
    s=contorno(m,6.5,seme)+immagine(rampa(('#fff8b8','#f4b020','#6c2008'),l),m);p=[(x+1,y-h*.93),(x+a*.17,y-1),(x+1,y+h*.84),(x-a*.13,y)];return s+shape(cr(p,True,4),'#080308')+brush([(x-a*.05,y-h*.6),(x-a*.09,y),(x-a*.04,y+h*.5)],1.6,.3,.3,'#ffd860',.5)+f'<ellipse cx="{x-a*.36:.1f}" cy="{y-h*.36:.1f}" rx="2.800" ry="2.200" fill="#fffef0"/>'+brush(A[:5],5.4,.1,.1,'#05030a')
def chi_era():   # il viso di chi c'era, disegnato dalle stelle
    s='';G=(((640,334),(660,322),(684,328),(696,342)),((716,330),(738,312),(764,312)),((702,346),(706,376),(716,400),(700,410),(688,404)),((646,384),(664,412),(668,440)),((764,372),(756,398),(752,424)),((672,450),(692,438),(710,442),(730,432),(748,434)),((692,456),(714,462),(734,450)),((668,440),(682,472),(708,496),(734,484),(752,452),(752,424)))
    for q in G:
        for a,b in zip(q,q[1:]):s+=brush([a,((a[0]+b[0])/2,(a[1]+b[1])/2),b],1.9,.02,.02,'#a896f0',.72)
    R=random.Random(4)
    for q in G:
        for k,(x,y) in enumerate(q):s+=(stella(x,y,R.uniform(4.6,7)) if R.random()<.34 else f'<circle cx="{x}" cy="{y}" r="{R.uniform(1.5,2.5):.1f}" fill="{R.choice(("#ffffff","#e4dcff","#ffeec0"))}"/>')
    return s
def buco():
    H,m,md,T3,sc,b=forma();dx,dy=19,14;v=b*np.roll(np.roll(b,-dx,1),-dy,0);R=random.Random(23)
    alto=masc([(x,y) for x,y in ROT]+[(x-11,y+17) for x,y in ROT[::-1]])*b;v=v*(1-alto)   # l'orlo del cranio, dietro
    Hs=rm_(3,1561)*2+rm_(7,1562)*3;Cs=luci(Hs-XX*.45-YY*.30,fondi(GESSO,('#e8dcc4','#9c8676','#352634'),np.clip(.35+.3*rm_(9,1563),0,1)),base=.50,forza=.5,cavo=.09,seme=1564);Cs=scur(Cs,.55*sm(.45,1.,sfoca(v,6))+.35*sm(480,560,YY));s=immagine(Cs,b)
    om=np.clip(sfoca(np.roll(np.roll(1-b,12,0),10,1),11)*1.25,0,1);C=vuoto()*(1-.88*om[...,None]);s+=contorno(v,4,1565)+immagine(C,v)+clip(BUCO,clip([(x-dx,y-dy) for x,y in BUCO],alone(666,352,56,38,'#ff9a20',.46)+alone(737,338,56,38,'#ff9a20',.46)+alone(708,430,96,84,'#5a40c0',.46)+stelle([(x-dx,y-dy) for x,y in BUCO],20,31,(.7,1.5),((668,350,34),(738,336,34),(708,420,86)))+occhiaccio(666,352,28,17,12,1580)+occhiaccio(737,338,27,16.5,-14,1584)+chi_era()))
    W=[(640,150),(664,176),(700,190),(720,226),(708,252)];s+=clip(BUCO,brush(W,9.4,.05,.1,INK)+brush(W,5,.05,.12,'#8c4826')+brush([(x-1.2,y-1.2) for x,y in W],1.8,.2,.3,'#e8aa70',.9))   # il ferro dell'armatura
    q=BUCO+BUCO[:1]
    for a,c in zip(q,q[1:]):h=((a[0]+c[0])/2+R.uniform(-2.4,2.4),(a[1]+c[1])/2+R.uniform(-2.4,2.4));s+=brush([a,h,c],R.uniform(6,8.6),.06,.06,INK,.97)
    s+=''.join(f'<circle cx="{a:.1f}" cy="{c:.1f}" r="3.200" fill="{INK}"/>' for a,c in BUCO)
    for _ in range(26):   # graffi nello spessore del gesso
        i=R.randrange(9,17);a,c=q[i],q[i+1];t=R.random();x,y=a[0]+(c[0]-a[0])*t,a[1]+(c[1]-a[1])*t;l=R.uniform(8,16);s+=brush([(x,y),(x-l*.5,y-l*.32),(x-l,y-l*.66)],2.6,.05,.8,INK,.8)
    return s
# ═══ LA BOCCA: da li' hanno versato il gesso; quello che e' rimasto fa ancora i fili tra un labbro e l'altro
def labbro(P,W,q,v):
    H,ml,tt,u=tubo_h(P,W,.85);H=np.maximum(H,0)+np.sin(tt*52+u*2.4+rm_(30,q+5)*4)*.9+rm_(7,q)*2.2+rm_(2.8,q+6)*.7;s=posa(luci(H,fondi(LABB,SASSO,np.clip(.66+.26*rm_(26,q+1),0,1)),base=.29,forza=.62,cavo=.05,seme=q+2,bagno=.12,luc=22,viola=.15),ml,5,q+1,(3,7,7,.55));C_=cr(P,False);R=random.Random(q)
    for g in(.09,.17,.26,.35,.44,.53,.62,.71,.80,.90):a=at(C_,g+R.uniform(-.015,.015));w=W(g)*.5;s+=brush([(a[0],a[1]-v*w),(a[0]+R.uniform(-3,3),a[1]-v*w*.2),(a[0]+R.uniform(-3,3),a[1]+v*w*R.uniform(0,.7))],R.uniform(2.8,4.2),.06,.8,INK,.88)
    return s
def bocca():
    D=cr(BO,True,8);m=masc(D);R=random.Random(9);s=immagine(vuoto()*(1-.80*np.clip(sfoca(np.roll(1-m,11,0),9)*1.3,0,1)[...,None]),m)+clip(D,stelle(D,17,5,(.9,2.)));t='';X=[508,532,556,582,608,634,660,684]
    for r_ in(1,0):
        for i in range(7):
            if (r_,i) in((1,1),(1,5)):continue
            a,b=X[i]+1.5+2*r_,X[i+1]-1.5+2*r_;q=(a+b)/2;ar=abs(q-594)/90;y0,y1=(566,(612,617,622,624,614,618,612)[i]+R.uniform(-2,2)) if not r_ else (686,(646,0,640,644,637,0,648)[i]+R.uniform(-2,2));y0+=(ar**2*14 if not r_ else -ar**2*8);k=1 if not r_ else -1;P=[(a,y0),(b,y0),(b+1,(y0+y1)/2),(b-2,y1-3*k),(q+R.uniform(-2,2),y1+1.5*k),(a+2,y1-3*k),(a-1,(y0+y1)/2)]
            if (r_,i)==(0,4):P=[(a,y0),(b,y0),(b,y1-12),(q+5,y1-2),(q-3,y1-14),(a,y1-8)]
            mt=masc(cr(P,True,5));t+=posa(scur(luci(gonfia(mt,13,90)+rm_(4,1581+i)*.8,fondi(DENTI,('#b89058','#684628','#2a1414') if (i+r_)%3 else SASSO,np.clip(.34+.3*rm_(12,1582+i),0,1)),base=.35,forza=.60,seme=1583+i+9*r_,cavo=.03,bagno=.3,luc=26),(.55*sm(598,578,YY) if not r_ else .45*sm(656,674,YY))),mt,4.4,1584+i,(2,5,5,.6))
    for x0,x1,w,z in((545,540,9,0),(622,630,11,1),(660,656,7,2)):   # i fili di gesso
        P=[(x0,574),(x0+(x1-x0)*.3+2,604),(x0+(x1-x0)*.6-2,636),(x1,676)];H,mg,tt,u=tubo_h(P,lambda t:w*(.62+1.9*(abs(t-.5)*2)**2.6),1.);t+=posa(luci(np.maximum(H,0)+rm_(5,1590+z)*.8,GESSO,base=.36,forza=.62,cavo=.04,seme=1591+z,bagno=.2),mg,4,1592+z,(3,5,5,.6))
    s+=clip(D,t+nero(np.clip(sfoca(1-m,7)*1.5-.35,0,.8)*m,'#14060c'))
    return s+labbro([(488,632),(512,656),(552,676),(594,683),(640,678),(678,662),(700,630)],lambda t:9+13*math.sin(math.pi*t)**.8,1600,1)+labbro([(488,640),(508,602),(546,577),(582,568),(596,572),(610,568),(642,575),(680,598),(701,638)],lambda t:9+10*math.sin(math.pi*t)**.7,1605,-1)
# ═══ LE SPINE: ferri storti, ruggine alla base e punta lucida
def spina(x,y,g,e,b,w=1.):
    P=[(x,y),(x+e*.45*math.cos(g+b),y+e*.45*math.sin(g+b)),(x+e*.80*math.cos(g+b*.3),y+e*.80*math.sin(g+b*.3)),(x+e*math.cos(g-b*.4),y+e*math.sin(g-b*.4))];M=[((a[0]+c[0])/2,(a[1]+c[1])/2) for a,c in zip(P,P[1:])]
    return brush([(u+3,v+6) for u,v in P],4*w,.05,.5,'#0c0614',.40)+brush(P,8.4*w,.02,.42,INK)+brush([P[0],P[1],P[2]],4.6*w,.02,.4,'#94502c')+brush([P[1],P[2],(P[2][0]*.2+P[3][0]*.8,P[2][1]*.2+P[3][1]*.8)],3.2*w,.35,.45,'#f2dcb0')+brush([(u-.8*w,v-.9*w) for u,v in P[:2]],1.6*w,.2,.4,'#e8b080',.9)
def spine():
    s='';R=random.Random(43)
    for x,y,g,n,l,ap in sorted(spi(),key=lambda q:q[1]):
        s+=f'<ellipse cx="{x:.1f}" cy="{y:.1f}" rx="7.200" ry="6.200" fill="{INK}"/>'
        for k in range(5):h=R.uniform(0,6.28);s+=brush([(x,y),(x+8*math.cos(h),y+7*math.sin(h))],2.4,.1,.5,'#d8c8a8',.8)   # il ciuffetto di lana
        for k in sorted(range(n),key=lambda k:-abs(k-(n-1)/2)):
            c=k-(n-1)/2;z=math.radians(g+c*(ap+R.uniform(-9,9)));e=l*R.uniform(.72,1.05)*(1.12 if abs(c)<1 else .74);s+=spina(x,y,z,e,R.uniform(-.34,.34),.94 if l>39 else .82)
        s+=f'<circle cx="{x-.5:.1f}" cy="{y-.7:.1f}" r="2.800" fill="#5e2c18"/>'
    return s
# ═══ IL BRACCIO ROTTO: dal moncone escono i ferri, e il pezzo che manca ci pende ancora
def orlo_rotto(x,y,g,rx,k,seme,n=11):   # la bocca di un tubo spezzato: bianca, a denti, e dentro il vuoto
    co,si=math.cos(g),math.sin(g);R=random.Random(seme);am=[R.uniform(-.09,.09) for _ in range(44)];el=lambda z,q,o=0:[(x+rx*z*(1+q*am[i])*math.cos(h)*co-(rx*z*k*(1+q*am[i])*math.sin(h)+o+q*9*am[(i*3)%44])*si,y+rx*z*(1+q*am[i])*math.cos(h)*si+(rx*z*k*(1+q*am[i])*math.sin(h)+o+q*9*am[(i*3)%44])*co) for i,h in enumerate(np.linspace(0,6.283,45)[:-1])]
    E,I=el(1.03,1.),el(.70,1.6,2);m=masc(E);mi=masc(I);s=posa(luci(rm_(4,seme+1)*2.6+rm_(9,seme+2)*3-YY*.4,GESSO,base=.50,forza=.5,cavo=.08,seme=seme+3),m,7,seme+4,None);C=vuoto()*(1-.7*np.clip(sfoca(np.roll(1-mi,8,0),6)*1.3,0,1)[...,None]);s+=contorno(mi,5,seme+5)+immagine(C,mi)+clip(I,stelle(I,n,seme+6,(1.,1.9)))
    for j in range(26):h=R.uniform(0,6.28);f=lambda z,o:(x+rx*z*math.cos(h)*co-rx*z*k*math.sin(h)*si,y+rx*z*math.cos(h)*si+rx*z*k*math.sin(h)*co+o);s+=brush([f(.98,0),f(.86,1),f(R.uniform(.74,.82),2)],2.8,.1,.6,INK,.82)
    return s
def moncone():
    P,W=BR2;a,c=off(P,W,.999,-1),off(P,W,.999,1);x,y=(a[0]+c[0])/2,(a[1]+c[1])/2;g=math.atan2(c[1]-a[1],c[0]-a[0]);rx=math.dist(a,c)/2;s=orlo_rotto(x,y,g,rx,.36,1610);R=random.Random(3)
    D=(([(x-46,y-8),(x-62,y-44),(x-60,y-82),(x-34,y-108),(x-12,y-104)],12.5,None),([(x-20,y-17),(x-26,y-70),(x-10,y-122),(x+22,y-150),(x+48,y-138)],13.5,None),([(x+8,y-20),(x+18,y-76),(x+44,y-120),(x+84,y-134),(x+106,y-112)],13.5,None),([(x+34,y-15),(x+56,y-54),(x+92,y-76),(x+124,y-64),(x+130,y-38)],13,None),([(x+50,y-5),(x+80,y-14),(x+106,y-2),(x+112,y+22)],11.5,None))
    for q,w,_ in D:
        C_=cr(q,False);A=[at(C_,k) for k in np.linspace(0,1,9)];s+=brush([(a+5,b+9) for a,b in A],w*.8,.05,.3,'#0c0614',.35)+brush(A,w,.03,.24,INK)+brush(A,w*.60,.03,.24,'#8a4524')+brush([(a-1.4,b-1.6) for a,b in A],w*.2,.1,.35,'#eab07a',.95)+brush(A[6:],w*.30,.5,.4,'#f2dcb0')
        for k in np.linspace(.07,.84,int(sum(math.dist(a,b) for a,b in zip(C_,C_[1:]))/8.5)):   # il ferro da cemento ha le costole
            a,b=at(C_,k),at(C_,min(1,k+.02));l=math.dist(a,b);n=(-(b[1]-a[1])/l,(b[0]-a[0])/l);s+=brush([(a[0]-n[0]*w*.33-1.4,a[1]-n[1]*w*.33),(a[0]+n[0]*w*.33+1.4,a[1]+n[1]*w*.33)],2.4,.1,.1,INK,.82)
    return s
# ═══ IL FIORE: il vuoto ha bucato la punta del braccio. Al centro la luce ci gira attorno e ci cade dentro
FX,FY=240.,546.;SCH=.76   # quanto e' schiacciato
DF=np.hypot(XX-FX,(YY-FY)/SCH)
def petalo(a,L,W,seme,tipo):   # tutti piegati dallo stesso lato, come un gorgo
    g=math.radians(a);R=random.Random(seme);L*=R.uniform(.80,1.10);W*=R.uniform(.86,1.12);a+=R.uniform(-7,7);g=math.radians(a);tw=R.uniform(.30,.70);r0=30 if tipo else 40
    def f(t,u):h=g+tw*t*t+u*W/2/(r0+L*t+18);r=r0+L*t;return (FX+r*math.cos(h),FY+r*math.sin(h)*SCH)
    w=lambda t:float(np.interp(t,[0,.18,.45,.70,.88,1],[.45,.78,1.,.80,.36,0]))*(1+.05*math.sin(t*40+seme));q=cr([f(t,w(t)) for t in np.linspace(0,1,11)]+[f(t,-w(t)) for t in np.linspace(1,0,11)[1:]],True,3);m=masc(q);e=sfoca(m,5);H=gonfia(m,22,200);sg,d,t_,z=lin([f(t,0) for t in np.linspace(0,1,7)],int(W)+14);T=np.zeros((N,N),np.float32);U=np.zeros((N,N),np.float32);T[sg]=t_;U[sg]=d*z;H=H-9*np.exp(-(U/5)**2)*sm(1.,.7,T)+np.sin(U*.55+rm_(16,seme+1)*1.2)*1.5*sm(.05,.3,T)+rm_(5,seme+2)*1.1
    pa=fondi(('#b4a4ff','#43379c','#100a2c'),('#efe6ff','#9c88d8','#2c1c54'),np.clip(sm(.93,.60,e)*1.0+.14*rm_(12,seme+3),0,1)) if tipo else fondi(('#fff0f4','#c090b4','#4a2050'),('#fffaf0','#e0c4cc','#5c3450'),np.clip(sm(.93,.60,e),0,1));C=luci(H,pa,base=.32,forza=.66,cavo=.035,seme=seme+4,viola=.2,bagno=.12,luc=22)
    lu=np.exp(-np.maximum(0,DF-44)/(46 if tipo else 54));C=scur(C,.60*np.exp(-np.maximum(0,DF-96)/20)*tipo+.26*sm(FY+30,FY+120,YY));C=accendi(C,lu*(.55 if tipo else .72));s=posa(C,m,6.6,seme+5,(6,11,9,.66));k=''
    for j in range(16):t=.16+j*.05;v=(-1)**j;l=R.uniform(.25,.5);k+=brush([f(t,v*w(t)*.99),f(t-.02,v*(w(t)-l*.5)),f(t-.05,v*(w(t)-l))],3,.03,.9,INK,.80)
    k+=brush([f(t,0) for t in np.linspace(.08,.86,7)],3.8,.15,.5,INK,.88)
    if tipo:k+=stelle(q,3,seme+6,(.9,1.6))
    return s+clip(q,k)
def sepali():   # il gesso della punta, sfondato da sotto: lembi che si aprono
    s=''
    for i,(a,L,W) in enumerate(((58,112,64),(92,110,66),(126,114,62))):
        g=math.radians(a);f=lambda t,u:(FX+(L*t+24)*math.cos(g+u*W/2/(L*t+60)),FY+16+(L*t+24)*math.sin(g+u*W/2/(L*t+60))*.86);w=lambda t:float(np.interp(t,[0,.3,.6,.85,1],[.8,1.,.86,.5,.12]));q=[f(t,w(t)+.06*math.sin(t*30+i)) for t in np.linspace(0,1,8)]+[f(t,-w(t)+.06*math.sin(t*26+i)) for t in np.linspace(1,0,8)];m=masc(cr(q,True,3));C=luci(gonfia(m,18,160)+rm_(9,1640+i)*2.4+grana_(1641+i,.9),fondi(fondi(SASSO,OLIVA,np.clip(.45+.3*rm_(30,1642+i),0,1)),GESSO,np.clip(sm(.80,.45,sfoca(m,4))*.9+.08,0,.9)),base=.30,forza=.68,cavo=.04,seme=1643+i,viola=.25);s+=posa(scur(C,.55*np.exp(-np.maximum(0,DF-96)/26)),m,6.6,1644+i,(5,10,9,.66))
        R=random.Random(i);s+=clip(q,''.join(brush([f(t,(-1)**j*w(t)),f(t-.03,(-1)**j*(w(t)-.25)),f(t-.05,(-1)**j*(w(t)-.45))],3,.03,.9,INK,.8) for j,t in enumerate(np.linspace(.3,.95,10))))
    return s
def fiore():
    s=sepali()
    for i in range(9):s+=petalo(-90+40*((i*2)%9)+6,128,102,1660+i*8,1)
    for i in range(8):s+=petalo(-72+45*((i*3)%8),72,62,1750+i*8,0)
    # il gorgo: l'anello di luce, piu' forte da una parte, e il nero
    an=np.arctan2((YY-FY)/SCH,XX-FX);r=DF+rm_(10,1820)*1.4;sp=.5+.5*np.sin(an*3-np.log(np.maximum(r,4))*9);e=np.exp(-((r-40)/9)**2)*(1.05+.45*np.cos(an-2.4))+.50*np.exp(-((r-54)/12)**2)*sp;m=np.clip(e*1.5,0,1)*sm(80,62,r);s+=immagine(rampa(('#fffbe0','#ffb83c','#a83c0c'),np.clip(e*.86,0,1)),m)+alone(FX,FY,112,112*SCH,'#ffa830',.30)
    R=random.Random(51)
    for k in range(18):   # gli stami, tirati verso il centro a spirale
        h=k*.3491+R.uniform(-.07,.07);r0=R.uniform(58,76);q=[(FX+z*math.cos(h+o),FY+z*math.sin(h+o)*SCH) for z,o in((r0,0),(r0*.82,.16),(r0*.66,.42),(38,.80))];s+=brush(q,4.6,.12,.5,INK,.92)+brush(q,2.3,.12,.5,'#ffdc80')+f'<ellipse cx="{q[0][0]:.1f}" cy="{q[0][1]:.1f}" rx="5.600" ry="4.600" fill="{INK}"/><ellipse cx="{q[0][0]-.4:.1f}" cy="{q[0][1]-.6:.1f}" rx="3.600" ry="2.800" fill="#ffc63a"/><circle cx="{q[0][0]-1.2:.1f}" cy="{q[0][1]-1.4:.1f}" r="1.100" fill="#fff6d0"/>'
    n=np.clip((33-DF-rm_(12,1821)*.8)+.5,0,1);return s+contorno(n,4,1822)+immagine(np.zeros((N,N,3),np.float32)+esa('#030106'),n)+brush([(FX+33.5*math.cos(h),FY+33.5*SCH*math.sin(h)) for h in np.linspace(2.0,4.6,12)],2.6,.3,.3,'#fff4c8',.95)
# ═══ IL VASO: un casco da astronauta rovesciato, con il suo tubo dell'aria
PX,PY,PRX,PRY,GH=600.,868.,232.,40.,46.
VIS=dict(scr='VUOTO A RENDERE',pieno=1.,foro=True,crepe=None,briciole=(0,1,2,3,4))   # quello che cambia da una fase all'altra: targhetta, sagoma nella visiera, vetro, briciole
arc=lambda rx,ry,y,a,b,n:[(PX+rx*math.cos(g),y+ry*math.sin(g)) for g in np.linspace(a,b,n)]
def dietro():
    r=np.hypot((XX-PX)/PRX,(YY-PY)/PRY);m=np.clip((1-r)*PRY+.5,0,1);return posa(luci(rm_(10,1900)*2+(YY-PY)*.2,fondi(ALLU,FERRO,np.clip(.2+.3*rm_(24,1901),0,1)),base=.18,forza=.5,seme=1902),m,9,1903,None)
def polvere():
    r=np.hypot((XX-PX)/(PRX-16),(YY-PY-3)/(PRY-7));m=np.clip((1-r)*(PRY-7)+.5,0,1);C=luci(rm_(14,1910)*3.4+grana_(1911,1.3),fondi(('#b4b6c6','#686a84','#1d1b36'),OLIVA,np.clip(.2+.3*rm_(40,1912),0,1)),base=.29,forza=.64,cavo=.045,seme=1913);s=immagine(scur(C,.62*ga_(602,860,170,18)+.45*sm(.72,1.,r)*sm(PY+12,PY-20,YY)),m);R=random.Random(15)
    for _ in range(60):g=R.uniform(0,6.28);z=R.uniform(.5,.96)**.6;s+=f'<circle cx="{PX+(PRX-22)*z*math.cos(g):.0f}" cy="{PY+3+(PRY-12)*z*math.sin(g):.0f}" r="{R.uniform(1.1,2.6):.1f}" fill="{INK}" opacity=".8"/>'
    return s
def cumulo():
    P=[(392,902),(424,888),(456,880),(494,872),(532,874),(568,866),(604,872),(642,864),(680,872),(718,874),(756,882),(786,890),(810,902)];xs,ys=zip(*cr(P,False,6));m=masc(cr(P,False,6)+[(810,926),(392,926)]);z=np.clip(YY-np.interp(XX,xs,ys).astype(np.float32),0,80);H=20*(1-np.exp(-z/8))-z*.05+rm_(12,1940)*3.4+grana_(1941,1.2);C=luci(H,fondi(('#b4b6c6','#686a84','#1d1b36'),OLIVA,np.clip(.2+.3*rm_(40,1942),0,1)),base=.30,forza=.64,cavo=.045,seme=1943);s=immagine(C,m*np.clip((XX-394)/28,0,1)*np.clip((808-XX)/28,0,1))+brush(P[1:-1],5.4,.30,.30,INK,.92);R=random.Random(16)
    for k in range(20):x=424+k*18.6+R.uniform(-5,5);y=float(np.interp(x,xs,ys))+R.uniform(8,20);l=R.uniform(6,15);s+=brush([(x-l,y+2),(x,y),(x+l,y+3)],3,.3,.7,INK,.75)
    for x,y,a in():s+=sf(x+3,y+5,a*1.4,a*.6,'#0c0818',.7,0)+shape([(x-a,y),(x-a*.6,y-a*.8),(x+a*.2,y-a),(x+a,y-a*.3),(x+a*.8,y+a*.4),(x-a*.5,y+a*.4)],'#c8c4cc',f'stroke="{INK}" stroke-width="3.500"')+brush([(x-a*.5,y-a*.5),(x+a*.2,y-a*.7)],2.4,.2,.4,'#ffffff',.9)
    return s
V=[(424,962),(488,949),(600,944),(712,949),(776,962),(804,984),(806,1016),(782,1050),(728,1074),(664,1086),(600,1089),(536,1086),(472,1074),(418,1050),(394,1016),(396,984)]
FOR=[(424,994),(452,1002),(464,984),(458,962),(492,972),(536,966),(552,984),(604,992),(576,1008),(580,1034),(556,1042),(546,1078),(520,1062),(486,1070),(462,1052),(436,1050),(446,1026)]   # il buco nella visiera
def casco():
    s='';h=GH;R=random.Random(17)
    # la calotta
    P=arc(PRX-14,PRY,PY+h-6,math.pi,0,30)+[(848,946),(864,996),(858,1046),(830,1088),(782,1116),(716,1131),(600,1136),(484,1131),(418,1116),(370,1088),(342,1046),(336,996),(352,946)];m=masc(cr(P,True,4));u=np.clip((XX-PX)/266,-1,1);w=(YY-990)/150;H=np.sqrt(np.clip(1-u*u*.95-np.clip(w,0,1)**2*.82*(1-.4*u*u),.02,1))*230+rm_(30,1950)*2.4+rm_(4,1951)*.8;orlo=PY+h+PRY*np.sqrt(np.clip(1-((XX-PX)/PRX)**2,0,1))
    for x,y,a in((388,1078,15),(760,1106,12),(838,1030,10),(446,1112,9)):q=np.hypot((XX-x)/a,(YY-y)/(a*.75));H+=-a*.8*np.clip(1-q**2.4,0,1)+a*.3*np.exp(-((q-1.16)/.2)**2)   # ammaccature
    p=fondi(ALLU,GESSO,np.clip(.35+.3*rm_(34,1952),0,1));p=fondi(p,OLIVA,np.clip(.15+.3*rm_(50,1953)+.3*sm(1050,1130,YY),0,.6));p=fondi(p,RUGGI,np.clip(.5*sm(.9,1.7,rm_(18,1955)),0,.6))
    C=luci(H,p,base=.33,forza=.66,cavo=.03,seme=1953,bagno=.26,luc=24,viola=.32);s+=posa(scur(C,.70*np.exp(-(np.maximum(0,YY-orlo)/16)**2)+.36*sm(.45,1.,u)+.60*sm(1080,1140,YY)),m,9.4,1954,(8,10,12,.55))
    for k in range(40):g=-.10+k*.042;x,y=PX+262*math.cos(g),996+137*math.sin(g);l=R.uniform(14,42);s+=brush([(x,y),(x-l*.6,y-l*.1),(x-l,y+l*.02)],4.2,.03,.9,INK,.92)
    for x,y,a in((388,1078,15),(760,1106,12),(838,1030,10),(446,1112,9)):s+=brush([(x+a*math.cos(g),y+a*.75*math.sin(g)) for g in np.linspace(-3.3,.25,9)],3.6,.3,.3)
    for k in range(16):x,y=R.choice((R.uniform(350,392),R.uniform(806,850),R.uniform(450,560),R.uniform(650,760))),R.uniform(1094,1124);l=R.uniform(8,22);s+=brush([(x,y),(x+l,y-l*.3)],2.4,.3,.6,INK,.55)
    # la cornice, con la guarnizione di gomma e le viti
    q=cr(V,True,6);mv=masc(q);sc=lambda a,b:cr([(600+(x-600)*a,1016+(y-1016)*b) for x,y in V],True,6);cor=masc(sc(1.105,1.26));gom=masc(sc(1.035,1.085));s+=posa(luci(gonfia(cor,18,140)*(1-gom)+10*gom+rm_(5,1960)*.8,fondi(ALLU,FERRO,np.clip(.35+.3*rm_(20,1961),0,1)),base=.32,forza=.66,cavo=.035,seme=1962,bagno=.35,luc=18),cor,7,1963,(4,8,8,.6));s+=posa(luci(rm_(4,1964)*.8+YY*.1,('#5a5470','#2a2438','#0c0814'),base=.4,forza=.5,seme=1965),gom,4.4,1966,None)
    vt=sc(1.070,1.172)
    for k in range(18):x,y=vt[int((k+.5)/18*len(vt))];s+=f'<circle cx="{x:.1f}" cy="{y:.1f}" r="5.400" fill="{INK}"/><circle cx="{x-.8:.1f}" cy="{y-1.1:.1f}" r="3.300" fill="#b8bcd0"/>'
    # la visiera a specchio: ci e' rimasto quello che vedeva, la piana, la Terra, e una sagoma in piedi
    uv=(XX-600)/206;vv=(YY-1016)/72;rr=np.sqrt(np.abs(uv)**2.6+np.abs(vv)**2.4);oz=vv+.10+.42*uv*uv-.030*np.sin(uv*9+1)-.016*np.sin(uv*23);te=sm(-.014,.014,oz);cielo=.05+.22*sm(-.35,-1.,vv)+.04*rm_(30,1970);piana=.62-.46*np.clip(oz*1.1,0,1)**.8+.07*rm_(12,1971)*np.clip(oz*2.4,.25,1)+.05*np.sin(oz*34+rm_(30,1972)*2)*np.clip(oz*2,0,1);l=cielo*(1-te)+piana*te
    l=l+.62*np.exp(-((rr-.90)/.055)**2)*np.clip(.15+.85*sm(.2,-1.1,uv*.8+vv),0,1)+.30*np.exp(-((rr-.93)/.05)**2)*sm(.5,1.1,vv)-.40*sm(.45,1.,uv+.3*vv);C=rampa(ORO,np.clip(l,0,1));C=C+(1-C)*(np.exp(-((uv+.70+.10*vv)/.055)**2)*sm(.9,.3,np.abs(vv))*.55+np.exp(-((uv+.57+.10*vv)/.020)**2)*sm(.8,.2,np.abs(vv))*.45)[...,None]*esa('#ffe8b0')   # due strisce di riflesso: e' vetro curvo
    s+=immagine(np.clip(C*(1-.7*np.clip(sfoca(np.roll(1-mv,9,0),7)*1.2,0,1)[...,None]),0,1),mv);k_=stelle([(540,956),(740,960),(770,984),(700,992),(600,986),(540,980)],10,71,(.8,1.6),((716,976,26),))
    X,Y=640,1024;om_=[(X-5.5,Y+1),(X-6,Y-9),(X-5.4,Y-19),(X-7.4,Y-13),(X-10,Y-15),(X-9.6,Y-25),(X-7,Y-31),(X-2.4,Y-33.5),(X-4,Y-38),(X-2.6,Y-43),(X+1,Y-45),(X+4.6,Y-43),(X+5.8,Y-38),(X+4.2,Y-33.5),(X+8.8,Y-31),(X+11.2,Y-25),(X+11.4,Y-15),(X+9,Y-13),(X+7,Y-19),(X+7.4,Y-9),(X+6.8,Y+1),(X+2.6,Y+1),(X+.8,Y-14),(X-1.4,Y+1)];k_+=shape([(X-5,Y),(X+6,Y),(X+36,Y+30),(X+62,Y+62),(X+38,Y+62),(X+14,Y+28)],'#1c0a08','opacity=".75"');pi=VIS['pieno']   # la sagoma si riempie dal basso, come uno stampo
    if pi>0:k_+=(f'<path d="{path(cr(om_,True,5))}" fill="none" stroke="#ffdf98" stroke-width="1.500"/>'+clip([(X-20,Y+2),(X+20,Y+2),(X+20,Y-46*pi),(X-20,Y-46*pi)],f'<path d="{path(cr(om_,True,5))}" fill="#06030c"/>') if pi<1 else f'<path d="{path(cr(om_,True,5))}" fill="#06030c" stroke="#ffdf98" stroke-width="1.500"/>'+''.join(f'<circle cx="{X+a}" cy="{Y+b}" r="1" fill="#fff"/>' for a,b in((-3,-26),(4,-30),(1,-20),(1,-39),(-5,-10))))
    ex,ey,er=716,976,15;d=np.hypot(XX-ex,YY-ey);me=np.clip(er-d+.5,0,1);He=np.sqrt(np.clip(er*er-d*d,0,None));k=np.hypot(XX-ex+3,YY-ey-1);pa=fondi(('#ffe8c0','#c08850','#4a2018'),('#8cc4e8','#2c6ca8','#101c40'),sm(8.5,7.,k));pa=fondi(pa,('#08060c',)*3,sm(4.,3.2,k));k_+=contorno(me,3,1973)+immagine(scur(luci(He,pa,base=.44,forza=.5,cavo=0,seme=1974,bagno=.5,luc=20),me*.12),me)
    for x,y,e in((690,1058,16),(612,1064,12),(742,1036,12)):k_+=brush([(x+e*math.cos(g),y+e*.28*math.sin(g)) for g in np.linspace(math.pi,2*math.pi,7)],2.6,.3,.3,INK,.85)+brush([(x+e*math.cos(g),y+e*.30*math.sin(g)) for g in np.linspace(.3,2.8,7)],1.7,.3,.3,'#ffd88c',.8)
    # il buco nel vetro: dentro e' pieno di polvere
    mf=masc(FOR);Cf=luci(rm_(10,1975)*3.4+grana_(1976,1.3),fondi(SASSO,VIOLA,.35),base=.26,forza=.66,cavo=.05,seme=1977);bi=np.clip(mf*0+masc([(x+3.4,y+4) for x,y in FOR])*mf,0,1);fr=immagine(rampa(('#fff4c8','#d89038','#5a2410'),np.clip(.72+.2*rm_(5,1978),0,1)),mf)+contorno(bi,3.4,1979)+immagine(scur(Cf,1.0*np.clip(sfoca(np.roll(np.roll(1-mf,12,0),9,1),9)*1.4,0,1)+.95*sm(5,-5,YY-1016-8*np.sin(XX*.045+1)-rm_(10,1987)*2.4),.93),bi);n_=FOR+FOR[:1];cre=''
    for i,(a,b_) in enumerate(zip(n_,n_[1:])):
        fr+=brush([a,((a[0]+b_[0])/2+R.uniform(-1,1),(a[1]+b_[1])/2+R.uniform(-1,1)),b_],5,.05,.05,INK,.97)+f'<circle cx="{a[0]}" cy="{a[1]}" r="2.200" fill="{INK}"/>'
        g=math.atan2(a[1]-1030,a[0]-522);x,y=a;q_=[a]
        if i%2==0 or i==5:
            for _ in range(4):e=R.uniform(12,26);g+=R.uniform(-.3,.3);x+=e*math.cos(g);y+=e*.8*math.sin(g);q_.append((x,y))
            cre+=brush(q_,4.6,.02,.85,INK,.96)+brush([(u_-1.6,w_-1.6) for u_,w_ in q_[:4]],1.7,.05,.6,'#ffe9b0',.85)
    if not VIS['foro']:fr='';cre=VIS['crepe']() if VIS['crepe'] else ''
    s+=clip(q,k_+cre+fr)+brush([(q[i][0],q[i][1]) for i in range(0,len(q),4)]+[q[0]],4.4,.02,.02,INK,.9)
    # i perni ai lati, da cui la visiera girava
    for x,z in((352,1),(848,-1)):
        e=lambda a,b,o=0:np.clip((1-np.hypot((XX-x-o)/a,(YY-1004)/b))*a+.5,0,1);s+=posa(scur(luci(np.sqrt(np.clip(1-((XX-x)/27)**2-((YY-1004)/46)**2,0,1))*24+rm_(5,1981)*.7,fondi(ALLU,FERRO,np.clip(.35+.3*rm_(14,1980),0,1)),base=.32,forza=.66,seme=1982,bagno=.3,luc=16,viola=.25),(.35 if z<0 else 0)*e(27,46)),e(26,45),7.4,1983,(5,9,8,.62))+contorno(e(15,28,z*2),4,1984)+immagine(luci(np.sqrt(np.clip(1-((XX-x-z*2)/16)**2-((YY-1004)/29)**2,0,1))*16,fondi(ALLU,('#b8584c','#702030','#240a14'),.66),base=.32,forza=.64,seme=1985,bagno=.4,luc=16),e(15,28,z*2))+brush([(x-7+z*2,996),(x+7+z*2,1012)],4,.1,.1,INK)
    # la ghiera del collo
    Pg=arc(PRX+4,PRY,PY,math.pi,0,40)+arc(PRX+4,PRY,PY+h,0,math.pi,40);mg=masc(Pg);v=(YY-(orlo-h))/h;Hg=np.sqrt(np.clip(1-((XX-PX)/(PRX+10))**2,.01,1))*170+9*np.exp(-((v-.08)/.07)**2)+9*np.exp(-((v-.92)/.07)**2)+rm_(8,1990)*1.6+rm_(3,1991)*.7;p=fondi(ALLU,('#d0c4b0','#8c7a70','#2a2028'),np.clip(.25+.4*rm_(26,1992),0,1));p=fondi(p,RUGGI,np.clip(.6*sm(.8,1.6,rm_(16,1993)),0,.6));C=luci(Hg,p,base=.38,forza=.62,cavo=.04,seme=1994,bagno=.3,luc=18,viola=.24);s+=posa(scur(C,.42*sm(.4,1.,(XX-PX)/PRX)),mg,7.6,1995,(4,10,9,.66))
    for z in(.17,.84):s+=''.join(brush([(PX+(PRX+4)*math.cos(g),PY+PRY*math.sin(g)+h*z) for g in np.linspace(a,a-.62,6)],3.2,.15,.2,INK,.88) for a in(3.0,2.33,1.66,.99))
    for k in range(16):g=.06+k*.05;x,y=PX+(PRX+2)*math.cos(g),PY+PRY*math.sin(g)+h*R.uniform(.3,.7);l=R.uniform(10,22);s+=brush([(x,y),(x-l*.5,y+2),(x-l,y+3)],3.4,.03,.9,INK,.85)
    for g in(2.62,.52):   # le due chiusure a scatto
        x,y=PX+(PRX+3)*math.cos(g),PY+PRY*math.sin(g)+h*.5;P=[(x-15,y-17),(x+15,y-17),(x+17,y-4),(x+13,y+21),(x-13,y+21),(x-17,y-4)];mk=masc(cr(P,True,4));s+=posa(luci(gonfia(mk,12,90)+rm_(4,1996)*.7,fondi(ALLU,RUGGI,np.clip(.2+.4*rm_(10,1997),0,1)),base=.36,forza=.64,seme=1998,bagno=.35,luc=18),mk,5.6,1999,(3,7,6,.65))+brush([(x-8,y-6),(x+8,y-6)],3.4,.2,.2,INK,.9)+brush([(x-7,y+4),(x+7,y+4)],3.,.2,.2,INK,.8)
    return s+targa()
def targa():   # l'unica scritta: una targhetta avvitata sulla ghiera
    f=lambda a,b:(600+a,PY+GH*.5+PRY*math.sqrt(max(0,1-(a/(PRX+4))**2))+b);P=[f(a,-20) for a in np.linspace(-150,150,13)]+[f(a,21) for a in np.linspace(152,-152,13)];m=masc(P);H=gonfia(m,9,120)+rm_(20,2000)*1.6+rm_(3,2001)*.6;s=posa(luci(H,fondi(('#e4dcc8','#a49884','#3a3034'),RUGGI,np.clip(.02+.35*sm(.6,1.6,rm_(14,2002)),0,.6)),base=.46,forza=.56,cavo=.03,seme=2003,bagno=.18,luc=18),m,6.4,2004,(4,8,7,.65));t=VIS['scr'];w=[.60 if c==' ' else 1. for c in t];cu=[sum(w[:i]) for i in range(len(w)+1)];uu=min(23,262/(cu[-1]-.22))
    def dove(a,b):i=min(len(t)-1,max(0,int(a+.06)));z=-uu*(cu[-1]-.22)/2+uu*(cu[i]+a-i);return f(z,-11.5+b*24+math.sin(a*1.3)*.8)
    random.seed(83);s+=scritta(t,dove,5.2,0)
    for a in(-142,142):x,y=f(a,0);s+=f'<circle cx="{x:.1f}" cy="{y:.1f}" r="4.800" fill="{INK}"/><circle cx="{x-.7:.1f}" cy="{y-1:.1f}" r="2.900" fill="#d8dcec"/>'
    return s
TUBO=[(392,914),(338,912),(286,938),(262,992),(278,1050),(262,1098),(212,1118),(150,1118)]
def tubo():   # il tubo dell'aria, strappato: esce dalla ghiera e finisce a terra
    H,m,T,S=tubo_h(TUBO,lambda t:38,.95,16);R=random.Random(33);L=sum(math.dist(a,b) for a,b in zip(cr(TUBO,False),cr(TUBO,False)[1:]));n=int(L/13);an=np.abs(np.mod(T*n,1)-.5)*2;H=np.maximum(H,0)-6.5*an**1.6+rm_(4,2010)*.7;p=fondi(('#b8bcc8','#5c5c70','#17142a'),RUGGI,np.clip(.10+.4*sm(.7,1.6,rm_(16,2011)),0,.6));C=luci(H,p,base=.30,forza=.70,cavo=.05,seme=2012,bagno=.35,luc=18,viola=.3);s=posa(scur(C,.42*sm(0,.95,np.where(T<.35,-S,np.where(T<.8,-S*1.,-S)))+.34*an**3+.35*sm(1104,1134,YY)),m,8,2013,(9,8,9,.6));C_=cr(TUBO,False)
    for k in range(1,n):
        t=k/n
        if t<.97:P=[off(TUBO,lambda t:38,t+.006*(1-u*u),u) for u in np.linspace(-.98,.98,6)];s+=brush(P,3.6,.12,.12,INK,.85)
    a,b=at(C_,.995),at(C_,.97);x,y=a;g=math.atan2(a[1]-b[1],a[0]-b[0]);X,Y=(XX-x)*math.cos(g)+(YY-y)*math.sin(g),-(XX-x)*math.sin(g)+(YY-y)*math.cos(g);r=np.hypot(X/8.6,Y/20)/(1+.07*np.sin(np.arctan2(Y/20,X/8.6)*6));mo=np.clip((1-r)*9+.5,0,1);s+=posa(luci(rm_(4,2015)+Y*.2,('#9c9cb0','#4a485c','#17142a'),base=.45,forza=.5,seme=2016),mo,5.4,2017,None)+nero(np.clip((.70-r)*10,0,1),'#06030a')
    # l'innesto sulla ghiera
    P=[(396,914),(352,911)];H,m,T,S=tubo_h(P,lambda t:56-6*t,.8);s+=posa(luci(np.maximum(H,0)+5*np.exp(-((T-.5)/.12)**2)+rm_(4,2020)*.6,fondi(('#a8acc0','#54566e','#16132a'),('#b8584c','#702030','#240a14'),sm(.30,.36,T)*sm(.72,.66,T)*.85),base=.20,forza=.66,cavo=.04,seme=2021,bagno=.4,luc=18,viola=.2),m,7,2022,(4,9,8,.62));return s+brush([(377,889),(374,913),(378,939)],3.4,.1,.1,INK,.9)+brush([(363,890),(360,912),(364,936)],3.4,.1,.1,INK,.9)
def zeppe():
    s='';R=random.Random(61)
    for i,P in enumerate(([(388,1134),(376,1112),(396,1088),(430,1082),(466,1100),(500,1122),(506,1135),(446,1138)],[(700,1136),(712,1118),(746,1098),(782,1080),(818,1090),(834,1116),(824,1135),(764,1139)])):
        m=masc(P);cx=sum(p[0] for p in P)/8;H=gonfia(m,34,260)+rm_(16,2030+i)*5+grana_(2033+i,1.3)-(YY-1100)*.3;C=luci(H,fondi(SASSO,OLIVA,np.clip(.3+.3*rm_(20,2036+i),0,1)),base=.29,forza=.70,cavo=.045,seme=2038+i,viola=.28);s+=posa(scur(C,.50*sm(1112,1140,YY)+.30*sm(cx,cx+60,XX)),m,8,2040+i,(7,8,9,.6));k_=''
        for _ in range(11):x,y=cx+R.uniform(0,50),R.uniform(1096,1130);l=R.uniform(10,26);k_+=brush([(x,y),(x-l*.5,y+3),(x-l,y+4)],3.6,.03,.9,INK,.9)
        s+=clip(P,k_+brush([(cx-22,1090),(cx-8,1106),(cx-16,1120)],4,.1,.6,INK,.9))
    for i,(x,y,a) in enumerate(((906,1118,20),(952,1126,12),(884,1130,8),(982,1130,7),(930,1132,5))):   # quello che e' caduto dal braccio
        if i not in VIS['briciole']:continue
        R=random.Random(i+5);P=[(x+a*math.cos(g)*R.uniform(.8,1.1),y+a*.72*math.sin(g)*R.uniform(.8,1.1)) for g in np.linspace(0,6.283,8)[:-1]];m=masc(P);s+=posa(scur(luci(gonfia(m,a*.7,120)+rm_(4,2050+i)*1.4,fondi(GESSO,SASSO,np.clip(.25+.3*rm_(8,2051+i),0,1)),base=.34,forza=.66,cavo=.05,seme=2052+i),.5*sm(y,y+a*.7,YY)),m,6 if a>9 else 4.4,2053+i,(6,5,6,.6))
    return s
PARTI=[dietro,polvere,corpo,segni,occhio,buco,bocca,spine,moncone,fiore,cumulo,tubo,casco,zeppe]
def fai(k):
    import pezzi;pezzi.nid[0]=9600000+k*3000;random.seed(7100+k);Q.seed(7150+k);return '<g transform="translate(0,-2)">'+PARTI[k]()+'</g>'   # la base poggia alla stessa altezza delle altre
if __name__=='__main__':
    from multiprocessing import Pool
    with Pool(4) as p:salva('strati/gesso.svg',1200,1200,''.join(p.map(fai,range(len(PARTI)),chunksize=1)))
