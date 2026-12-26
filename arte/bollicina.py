# Bollicina Pigra: dorme pigiata in una damigiana, la faccia contro il vetro. Chi si appisola li' vicino finisce in una bolla, e nella bolla il tempo passa
from fumetto import *
from finitura import sfoca
random.seed(53)
FASE=globals().get('FASE',4)   # 0 sigillata, un occhio dietro l'impronta; 1 un naso nella nebbia; 2 mezza faccia e un alluce; 3 qualcuno si e' seduto accanto; 4 dorme
PD=('#f2e2c2','#a98c8c','#2b1c36')        # pelle di chi non vede il sole: malva e cera
KE=('#d3d882','#657c3c','#15282c')        # gambi
CA=('#e79ab4','#8a3a62','#260e2c')        # calici, prugna
LA=('#cf9a94','#7c4452','#261224')        # labbra
VT=('#a8d8a4','#2f6e58','#0a2024')        # vetro di bottiglia
PG=('#f6d890','#a8733a','#2a1722')        # paglia
OT=('#e8c884','#9c7038','#2c1a22')        # ottone
el=lambda cx,cy,rx,ry,a,b,n=40:[(cx+math.cos(math.radians(a+(b-a)*i/n))*rx,cy+math.sin(math.radians(a+(b-a)*i/n))*ry) for i in range(n+1)]
def rum(sh,s,seme):g=sfoca(np.random.default_rng(seme).normal(0,1,sh).astype(np.float32),s);return g/g.std()
def campo(box):Y,X=np.mgrid[box[1]:box[3],box[0]:box[2]].astype(np.float32);return X,Y
def maschera(Q,box,b=0):
    from PIL import Image,ImageDraw
    M=Image.new('L',(box[2]-box[0],box[3]-box[1]));ImageDraw.Draw(M).polygon([(x-box[0],y-box[1]) for x,y in Q],fill=255);m=np.asarray(M,np.float32)/255;return sfoca(m,b) if b else m
def cresta(X,Y,P,w,h):
    d=np.full(X.shape,1e9,np.float32)
    for x,y in cr(P,False,6):d=np.minimum(d,(X-x)**2+(Y-y)**2)
    return h*np.exp(-d/(w*w))
def sfuma(s,a,b,box=(0,0,1200,1200)):
    i=nuovo();x,y,X,Y=box;return f'<linearGradient id="g{i}" gradientUnits="userSpaceOnUse" x1="{a[0]}" y1="{a[1]}" x2="{b[0]}" y2="{b[1]}"><stop offset="0" stop-color="#000"/><stop offset="1" stop-color="#fff"/></linearGradient><mask id="m{i}" maskUnits="userSpaceOnUse" x="{x}" y="{y}" width="{X-x}" height="{Y-y}"><rect x="{x}" y="{y}" width="{X-x}" height="{Y-y}" fill="url(#g{i})"/></mask><g mask="url(#m{i})">{s}</g>'
# ═══ DAMIGIANA: la sagoma del vetro ═══
GL=[(650,340),(654,396),(696,446),(788,494),(886,564),(953,662),(976,772),(960,882),(914,985),(864,1060),(800,1090),(600,1096)]
VE=cr(GL+[(1200-x,y) for x,y in GL[:-1]][::-1],True,8)
# ═══ TESTA: una pelle sola che sale nel collo e diventa gambi ═══
AN=math.radians(7);q=lambda a,b:(556+a*math.cos(AN)+b*math.sin(AN),686-a*math.sin(AN)+b*math.cos(AN));qq=lambda L:[q(a,b) for a,b in L]
TE=cr([(566,430),(634,430),(664,474),(742,524),(812,594),(850,684),(846,784),(806,884),(724,952),(600,976),(470,966),(360,916),(284,842),(250,746),(256,652),(306,566),(396,506),(508,468)],True,8)
GAMBI={'S':([(556,540),(570,440),(572,372),(562,308),(514,262),(444,252),(384,272)],(60,46,36,34,31,28,26)),
 'C':([(600,540),(602,430),(602,350),(598,292),(576,248),(560,222)],(60,46,36,33,29,25)),
 'D':([(642,540),(634,440),(630,372),(642,310),(694,266),(758,250)],(60,46,36,34,30,26))}
TG={k:Tubo(P,W,seme=i,nodi=.03) for i,(k,(P,W)) in enumerate(GAMBI.items())}
def calice(T,k=1):   # il fiore a tromba che soffia la bolla: nasce dal gambo, stessa pelle
    a,b=T.p(.93,.5),T.p(1,.5);d=math.dist(a,b);f=((b[0]-a[0])/d,(b[1]-a[1])/d);e=lambda u,n:(b[0]+f[0]*u*k-f[1]*n*k,b[1]+f[1]*u*k+f[0]*n*k)
    return e,cr([e(-26,-13),e(4,-19),e(28,-33),e(46,-56),e(62,-66),e(66,-48),e(58,-32),e(70,-18),e(62,0),e(70,18),e(58,33),e(66,49),e(61,66),e(45,56),e(28,33),e(4,19),e(-26,13)],True,7)
CAL={k:calice(TG[k],c) for k,c in(('S',1.06),('C',.90),('D',1.0))}
if FASE<4:PARTE='gambi';exec(compile(open('bollicina_giovane.py').read(),'bollicina_giovane.py','exec'))
ap,gx={0:(15,152),3:(13,116)}.get(FASE,(0,142))   # quanto e' aperto l'occhio che spia, e dove guarda
BT={2:(150,80,990,1000),3:(60,170,990,1000)}.get(FASE,(150,170,990,1000));X,Y=campo(BT)
z=gonfia([TE]+[T.giro() for T in TG.values()]+[Q for _,Q in CAL.values()],BT)*.62
G=lambda a,b,ra,rb,h,p=2.:(lambda x,y:h*np.exp(-(((X-x)*math.cos(AN)-(Y-y)*math.sin(AN))/ra)**p-(((X-x)*math.sin(AN)+(Y-y)*math.cos(AN))/rb)**p))(*q(a,b))
D=lambda a,b,ra,rb,h:(lambda x,y:h*np.sqrt(np.maximum(0,1-(((X-x)*math.cos(AN)-(Y-y)*math.sin(AN))/ra)**2-(((X-x)*math.sin(AN)+(Y-y)*math.cos(AN))/rb)**2)))(*q(a,b))
K=lambda L,w,h:cresta(X,Y,qq(L),w,h)
z=z+D(-160,-74,88,52,40)+D(158,-86,84,50,38)                                   # i bulbi sotto le palpebre
z=z+K([(-262,-104),(-200,-132),(-130,-134),(-62,-112)],20,22)+K([(62,-116),(130,-138),(200,-134),(258,-104)],20,22)   # arcate pesanti
z=z+K([(-4,-130),(0,-80),(2,-36)],24,24)+D(0,20,84,58,46)+D(-76,36,42,34,30)+D(76,34,42,34,30)   # naso spiaccicato
z=z-K([(-108,24),(-128,70),(-150,120),(-140,166)],18,20)-K([(108,20),(132,62),(148,112),(136,160)],18,20)            # solchi ai lati della bocca
z=z+D(-232,54,92,104,40)+D(226,30,74,92,30)                                     # guance
z=z+K([(-120,118),(-74,82),(-30,74),(-6,84),(22,74),(70,82),(110,112)],22,26)+K([(-112,130),(-60,160),(-6,168),(54,160),(104,126)],24,28)   # labbra
z=z-K([(-60,196),(0,204),(60,196)],16,14)-K([(-248,-10),(-190,-10),(-120,-2),(-76,-20)],12,10)-K([(78,-26),(130,-18),(190,-22),(244,-30)],12,10)
for a,b,h in((-90,-60,12),(-30,-20,12),(26,20,12),(84,56,12)):z=z+K([(a*1.5,-176),(a*1.1,-214),(b*.8,-262)],13,h)   # la fronte tirata su verso il collo
# dove tocca il vetro si appiattisce e perde il sangue
PZ=[(-236,62,84,98),(0,8,66,32),(-100,99,44,14),(46,94,44,13),(-88,170,46,13),(232,34,40,60),(-30,-186,84,22)]
pat=np.zeros_like(X)
for a,b,ra,rb in PZ:x,y=q(a,b);u=((X-x)*math.cos(AN)-(Y-y)*math.sin(AN))/ra;v=((X-x)*math.sin(AN)+(Y-y)*math.cos(AN))/rb;pat=np.maximum(pat,1-sm(.86,1.06,np.sqrt(u*u+v*v)+.05*np.sin(np.arctan2(v,u)*5+a)))
zs=sfoca(z.astype(np.float32),26);z=z*(1-pat*.86)+zs*pat*.86;anello=np.clip(sfoca(pat.astype(np.float32),9)-pat,0,1)
verde=1-sm(440,540,Y+.10*np.abs(X-600))
bordeaux=np.zeros_like(X)
for e,Q in CAL.values():u=e(8,0);w=e(52,0);l=math.dist(u,w);t=((X-u[0])*(w[0]-u[0])+(Y-u[1])*(w[1]-u[1]))/l/l;bordeaux=np.maximum(bordeaux,np.clip(t,0,1)*maschera(Q,BT,2))
PELLE=pelle_unica(z,BT,(PD,KE,lambda x,y:verde),.42,.55,.012,1.6,.27*pat-.50*anello+.035*rum(z.shape,16,3)*(1-verde))
FIORE=pelle_unica(z,BT,(KE,CA,lambda x,y:np.clip(bordeaux*1.5-.25,0,1)),.47,.55,.012,1.6);F=PELLE;PF=PD[0]
# colori sotto la pelle: livido attorno agli occhi, sangue scacciato attorno ai punti schiacciati
for a,b,ra,rb,c,o in((-160,-24,96,26,'#4b2c52',.5),(158,-30,94,26,'#43284e',.55),(-160,-104,90,18,'#4b2c52',.4),(158,-108,90,18,'#43284e',.45),(-160,-34,70,24,'#5c7a72',.4),(158,-46,66,22,'#5c7a72',.4),(0,64,80,20,'#8c3a58',.45),(-236,60,112,128,'#b04868',.26),(0,16,92,62,'#b04868',.30),(-60,-10,30,46,'#33204a',.4),(66,-14,28,50,'#2a1a40',.55),(262,-60,40,120,'#241638',.6),(210,130,90,70,'#241638',.55),(-190,170,120,46,'#33204a',.5),(0,-250,130,40,'#3a3a2c',.35)):x,y=q(a,b);F+=f'<g transform="rotate({-math.degrees(AN):.0f} {x:.0f} {y:.0f})">{sf(x,y,ra,rb,c,o,1)}</g>'
for a,b,ra,rb in PZ[:2]:x,y=q(a,b);F+=f'<g transform="rotate({-math.degrees(AN):.0f} {x:.0f} {y:.0f})">{sf(x-ra*.1,y-rb*.1,ra*.8,rb*.75,"#fff6e4",.5,1)}</g>'
rg=lambda L,w,a=.3,b=.5,c=PF,dx=-3,dy=-5:riga(qq(L),w,a,b,c,dx,dy)
def orlo_pat(a,b,ra,rb,archi,w=6):   # il bordo della macchia schiacciata: qualche arco di china, mai un cerchio chiuso
    s=''
    for g0,g1 in archi:P=[(a+math.cos(math.radians(g0+(g1-g0)*i/8))*ra,b+math.sin(math.radians(g0+(g1-g0)*i/8))*rb) for i in range(9)];s+=brush(qq(P),w,.35,.45)
    return s
def tocco(a,b,ra,rb,seme,o=.78,raggi=14):   # dove tocca: una chiazza piatta e pallida, un livido attorno, la pelle che tira a raggiera
    R=random.Random(seme);f=[R.uniform(0,6.28) for _ in range(3)];r=lambda t:1+.05*math.sin(3*t+f[0])+.035*math.sin(5*t+f[1]);C=qq([(a+math.cos(t)*ra*r(t),b+math.sin(t)*rb*r(t)) for t in [i/48*6.283 for i in range(48)]]);x,y=q(a,b)
    s=f'<path d="{path(C)}" fill="none" stroke="#7a3a54" stroke-width="22" opacity=".42" filter="url(#b1)"/><path d="{path(C)}" fill="#f6e7cc" opacity="{o}" filter="url(#b0)"/>'+clip(C,sf(x-ra*.25,y-rb*.3,ra*.6,rb*.5,'#fffaf0',.8,1)+sf(x+ra*.5,y+rb*.55,ra*.6,rb*.4,'#c9a49a',.5,1))
    for i in range(raggi):t=i/raggi*6.283+R.uniform(-.15,.15);u=R.uniform(1.10,1.16);v=u+R.uniform(.10,.24)*min(1.4,60/min(ra,rb));s+=brush(qq([(a+math.cos(t)*ra*u,b+math.sin(t)*rb*u),(a+math.cos(t+.04)*ra*v,b+math.sin(t+.04)*rb*v)]),R.uniform(3.4,5),.2,.7)
    return s
F+=tocco(-236,62,84,98,1,.80,20)+tocco(0,8,66,32,2,.82,0)+tocco(-20,-172,92,17,4,.5,0)+tocco(232,40,38,58,5,.22,0)+orlo_pat(0,8,69,35,((-172,-8),(22,64),(118,160)),6)
F+=orlo_pat(-236,62,87,101,((-74,52),(66,132),(212,262)),6.5)+''+orlo_pat(232,34,43,64,((110,250),),5.5)+''
for a,b,c in((-146,20,10),(-142,46,12),(-142,74,12),(-150,104,10),(-166,132,9)):F+=brush(qq([(a,b),(a+c,b+6),(a+c*2.2,b+5)]),5,.1,.7)
# pieghe della fronte che salgono nel collo
F+=''.join(riga(P,w,.4,.45,PF,-3,-4) for P,w in(([(424,524),(484,496),(534,466),(562,430)],8),([(498,508),(546,478),(578,440)],6),([(594,476),(598,456),(599,430)],5),([(676,508),(642,476),(622,440)],6),([(760,542),(706,508),(662,474),(640,432)],8)))
F+=rg([(-118,-176),(-70,-184),(-22,-178)],6.5,.4,.5,PF,0,-6)+rg([(40,-184),(84,-186),(126,-176)],6.5,.4,.5,PF,0,-6)+rg([(-46,-140),(0,-146),(44,-142)],6,.4,.5,PF,0,-6)
F+=rg([(-12,-122),(-20,-98),(-14,-74)],6,.3,.6)+rg([(18,-124),(24,-100),(16,-76)],6,.3,.6)
# arcate, palpebre
def ciglia(L,n,l,m=1):
    P=cr(qq(L),False,8);s=''
    for i in range(n):t=.08+.84*i/(n-1);x,y=at(P,t);d=(t-.5)*1.5;s+=brush([(x,y-2),(x+d*l*.5+m*2,y+l*.55),(x+d*l*1.1+m*5,y+l*(.86-.3*abs(d)))],6,.05,.85)
    return s
def sopra(L,n,seme):   # sopracciglio: peli grigi coricati
    R=random.Random(seme);P=cr(qq(L),False,8);s=''
    for i in range(n):t=(i+R.uniform(0,.8))/n;x,y=at(P,t);u=at(P,min(1,t+.05));d=math.atan2(u[1]-y,u[0]-x)+R.uniform(-.5,.1);l=R.uniform(22,38);s+=brush([(x,y+R.uniform(-5,6)),(x+math.cos(d)*l*.5,y+math.sin(d)*l*.5-3),(x+math.cos(d)*l,y+math.sin(d)*l)],6,.1,.8)
    for i in range(n//2):t=(i+R.uniform(0,.8))/(n//2);x,y=at(P,t);u=at(P,min(1,t+.05));d=math.atan2(u[1]-y,u[0]-x)-.2;s+=brush([(x-1,y-4),(x+math.cos(d)*17,y+math.sin(d)*17-5)],3,.1,.8,'#d8c4c8',.9)
    return s
F+=sopra([(-262,-108),(-206,-138),(-134,-140),(-60,-116)],34,3)+sopra([(262,-108),(204,-136),(134,-142),(60,-120)],34,4)
# occhio sinistro: chiuso davvero
LL=[(-244,-66),(-206,-46),(-160,-36),(-112,-44),(-76,-66)]
F+=rg([(-246,-84),(-204,-116),(-156,-122),(-106,-110),(-70,-84)],7,.3,.4)+rg([(-222,-86),(-160,-104),(-98,-88)],5,.4,.4)+rg([(-214,-70),(-160,-84),(-106,-72)],4.5,.4,.4)+hatch(qq(LL),qq([(-232,-82),(-198,-66),(-158,-58),(-118,-64),(-88,-80)]),24,4.6,0,lo=.35,hi=1)
F+=brush(qq(LL),13,.12,.12)+ciglia(LL,9,13)
F+=rg([(-206,18),(-160,20),(-128,8)],5,.3,.6,PF,0,6)+rg([(136,28),(172,32),(200,22)],5,.3,.6,PF,0,6)+rg([(-240,-40),(-196,-14),(-146,-8),(-94,-26)],6.5,.3,.5,PF,0,6)+rg([(-222,-18),(-176,4),(-124,2)],5.5,.3,.6,PF,0,6)
# occhio destro: dorme anche lui, ma uno spiraglio guarda
A=cr(qq([(80,-50),(112,-52-ap*.6),(152,-50-ap),(198,-48-ap*.7),(236,-46),(200,-34+ap*.7),(152,-28+ap),(108,-36+ap*.7)]),True,8);ox,oy=q(gx,-46+ap*.2)
oc=f'<path d="{path(A)}" fill="#e8dcc0"/>'+''.join(brush([q(157+math.cos(a)*80,-66+math.sin(a)*26),q(157+math.cos(a+.15)*56,-66+math.sin(a+.15)*16),q(155+math.cos(a)*34,-66+math.sin(a)*8)],3.6,.05,.9,'#a02f3a',.85) for a in [random.uniform(0,6.28) for _ in range(20)])
oc+=f'<circle cx="{ox:.0f}" cy="{oy:.0f}" r="25" fill="{INK}"/><circle cx="{ox:.0f}" cy="{oy:.0f}" r="21.5" fill="#d79ae0"/>'+''.join(brush([(ox+math.cos(a)*21,oy+math.sin(a)*21),(ox+math.cos(a)*11,oy+math.sin(a)*11)],3.6,.05,.8,'#6c2f86' if i%2 else '#ffe8ff',.9) for i,a in enumerate(np.arange(0,6.28,.33)))+f'<ellipse cx="{ox:.0f}" cy="{oy:.0f}" rx="6" ry="9" fill="#0a0610"/><ellipse cx="{ox-8:.0f}" cy="{oy+7:.0f}" rx="4" ry="3" fill="#fff"/>'+sf(*q(157,-52),84,5,'#2a1838',.7,0)
LR=[(72,-52),(110,-54-ap*.6),(152,-52-ap),(200,-50-ap*.7),(246,-48)]
F+=rg([(62,-78),(104,-108),(156,-114),(208,-106),(252,-74)],7,.3,.4)+rg([(84,-78),(154,-96),(226,-74)],5,.4,.4)+rg([(100,-66),(152,-76),(210,-64)],4.5,.4,.4)+hatch(qq(LR),qq([(84,-72),(112,-80),(150,-82),(196,-78),(232,-68)]),22,4.6,0,lo=.35,hi=1)
F+=nero(A,8)+clip(A,oc)+brush(qq(LR),14,.12,.12)+ciglia(LR,8,9)
F+=brush(qq([(74,-50),(108,-35+ap*.7),(154,-27+ap),(206,-33+ap*.7),(244,-47)]),7,.2,.3)+rg([(84,-26+ap*.5),(140,-2+ap*.6),(196,-8+ap*.6),(244,-34)],7,.3,.5,PF,0,6)+rg([(112,2),(164,14),(214,2)],6,.3,.6,PF,0,6)
# naso: narici schiacciate all'insu'
F+=rg([(-22,-54),(-40,-30),(-90,-6),(-118,26),(-106,58),(-72,66)],7.5,.6,.2,PF,-4,-2)+rg([(24,-56),(42,-32),(90,-10),(118,20),(108,54),(74,64)],8,.6,.2,'#d8bcc8',4,-2)
for m in(-1,1):N=cr(qq([(m*22,54),(m*36,46),(m*62,40),(m*76,48),(m*60,62),(m*34,66)]),True,6);F+=nero(N,5)+f'<path d="{path(N)}" fill="#14060f"/>'+brush(qq([(m*26,68),(m*48,70),(m*72,58)]),4,.3,.3,'#c08a94',.7)
F+=brush(qq([(-24,60),(0,72),(24,60)]),6.5,.3,.3)+hatch(qq([(52,-34),(92,-10),(116,18),(108,46)]),qq([(34,-26),(70,-6),(92,14),(88,34)]),14,4.8,.05,lo=.4,hi=1)
F+=''.join(rg([(m*28,-46+i*13),(m*6,-52+i*13),(-m*16,-44+i*13)],5,.4,.5,PF,0,5) for i,m in enumerate((1,-1,1)))
# solchi e guance
F+=rg([(-92,2),(-120,34),(-168,74),(-196,122),(-186,170)],0.1,.25,.5,PF,-5,0)+rg([(98,6),(122,44),(140,88),(142,134),(124,176)],9,.25,.5,'#d8bcc8',5,0)+rg([(-88,34),(-118,60),(-142,86)],7,.3,.6,PF,-4,0)+rg([(142,30),(170,72),(182,124)],6,.3,.6,'#d8bcc8',4,0)
F+=hatch([(852,640),(852,740),(834,830),(792,900),(726,950)],[(806,650),(806,740),(790,810),(752,866),(700,908)],34,6,.05,lo=.3,hi=1)+hatch(qq([(-300,90),(-262,160),(-196,214),(-110,240)]),qq([(-270,96),(-234,146),(-178,190),(-104,212)]),24,6,-.05,lo=.35,hi=1)
for a,b in((-292,-60),(-296,-30),(-296,0)):F+=brush(qq([(a,b),(a+22,b+6),(a+38,b+3)]),5,.1,.7)
# bocca spiaccicata: le labbra si aprono sul vetro e lasciano vedere i denti
LQ=cr(qq([(-178,136),(-158,104),(-112,82),(-62,72),(-26,80),(8,70),(56,78),(96,100),(110,126),(94,156),(50,178),(-10,188),(-76,190),(-136,174)]),True,8);BO=cr(qq([(-132,132),(-96,114),(-40,112),(8,106),(52,110),(74,124),(54,144),(6,154),(-50,158),(-106,152)]),True,8);lx,ly=q(-34,130)
R0=random.Random(8);bo=nero(LQ,8)+clip(LQ,volume(LQ,LA,(lx,ly),(152,66),70,8,.44,.42)+''.join(sf(*q(a,b),c,d,'#f2cfc4',.9,0) for a,b,c,d in((-100,97,40,10),(46,92,40,9),(-88,172,44,10)))+''.join(brush(qq([(a+R0.uniform(-4,4),112-R0.uniform(0,3)),(a+R0.uniform(-3,3),104),(a*1.02,111-R0.uniform(12,24))]),R0.uniform(3,5),.1,.8,INK,.85) for a in range(-134,92,17))+''.join(brush(qq([(a+R0.uniform(-4,4),157),(a+R0.uniform(-3,3),166),(a*1.02,157+R0.uniform(12,25))]),R0.uniform(3,5),.1,.8,INK,.85) for a in range(-126,-24,16)))
de='';R=random.Random(12)
def dente(a,b,w,h,r,s=1):
    Q=cr(qq([(a-w/2,b),(a+w/2,b),(a+w*.46+r,b+h*.7),(a+w*.24+r,b+h),(a-w*.28+r,b+h),(a-w*.48+r,b+h*.7)]),True,6);c=q(a,b+h*.4);return nero(Q,6)+clip(Q,volume(Q,('#fbf0c8','#cbb482','#5a4450'),c,(w*.75,abs(h)*.85),16,4,.50)+brush(qq([(a+w*.16,b+h*.1),(a+w*.1+r,b+h*.8)]),2.6,.2,.6))
for a,b,w,h,r in((-108,158,17,-17,1),(-88,160,19,-24,2),(-65,161,18,-15,0),(-45,160,20,-22,-1)):de+=dente(a,b,w,h,r)
for a,b,w,h,r in((-112,108,16,20,3),(-93,104,19,27,2),(-70,102,21,24,0),(-46,102,24,33,1),(8,100,26,30,0),(33,100,19,21,-1),(53,104,15,18,-2)):de+=dente(a,b,w,h,r)   # ne manca uno
bo+=nero(BO,6)+f'<path d="{path(BO)}" fill="#14060f"/>'+clip(BO,de)+brush(BO+[BO[0]],6,.02,.02,mn=.7)
LI=cr(qq([(-30,140),(-2,130),(34,130),(56,146),(64,172),(56,196),(30,208),(0,208),(-24,194),(-34,168)]),True,8);LG=('#e8a0a8','#94405c','#30101f')   # la lingua si e' appiccicata al vetro
bo+=f'<path d="{path([(x+4,y+6) for x,y in LI])}" fill="#1a0614" opacity=".55" filter="url(#b0)"/>'+nero(LI,9)+clip(LI,volume(LI,LG,q(14,168),(50,42),54,8,.46,.5)+sf(*q(12,182),34,18,'#f6cfc4',.85,0)+sf(*q(12,140),44,12,'#30101f',.7,0)+riga(qq([(16,142),(13,164),(17,186)]),6,.2,.5,LG[0],-4,0)+hatch(qq([(62,152),(66,178),(54,200)]),qq([(44,156),(46,178),(38,190)]),10,4.4,.05,lo=.4,hi=1)+dots(*q(12,180),32,18,34,1.2,2.4,'#fbe0d4',.85)+dots(*q(10,164),36,24,16,1.2,2,INK,.55))+orlo_pat(12,184,37,20,((150,300),(-30,40)),4)
F+=bo+rg([(-150,196),(-104,212),(-56,212)],6,.3,.5)
pie=''
for k,T in TG.items():
    for a,b,e in((.32,.20,.94),(.66,.12,.90)):pie+=riga(T.r(a,b,e,16,.02),6,.4,.4,'#eef2b4',-2,-3)
    pie+=T.tratti(40,5,.3,.85,.26,.99)
for k,(e,Q) in CAL.items():   # nervature dei petali
    pie+=clip(Q,sf(*e(58,0),30,30,CA[0],.35,1)+''.join(riga([e(-6,n*.24),e(24,n*.52),e(52,n*.86),e(62,n)],4.6,.3,.4,'#f6c6d4',-2,-2) for n in(-50,-17,17,50))+hatch([e(4,19),e(28,33),e(46,56)],[e(6,4),e(34,16),e(56,34)],9,4.4,.05,lo=.4,hi=1))
CAPO=''.join(nero(T.giro(),13) for T in TG.values())+nero(TE,14)+''.join(clip(T.giro(),PELLE) for T in TG.values())+clip(TE,F)
# ═══ MANO aperta contro il vetro ═══
BM=(740,530,990,960);Xm,Ym=campo(BM)
DM=[([(836,716),(824,664),(814,620),(808,588)],(36,33,31,30)),([(864,708),(858,650),(852,600),(850,562)],(37,34,32,31)),([(892,712),(894,656),(894,612),(894,578)],(36,33,31,30)),([(916,730),(926,684),(930,650),(932,624)],(32,29,27,26)),([(838,806),(806,776),(782,748),(768,720)],(44,38,34,32))]
TM=[Tubo(P,W,seme=i) for i,(P,W) in enumerate(DM)];PM=cr([(818,712),(838,694),(872,688),(908,698),(932,728),(934,784),(922,840),(918,960),(838,960),(834,860),(818,806),(812,756)],True,7)
pd=[cerchio(*T.p(1,.5),w*.62,w*.70,18) for T,(P,W) in zip(TM,DM) for w in(W[-1],)]
zm=gonfia([T.giro() for T in TM]+[PM]+pd,BM)*.9
mc=np.zeros_like(Xm);MZ=[(*T.p(.98,.5),W[-1]*.46,W[-1]*.56) for T,(P,W) in zip(TM,DM)]+[(*T.p(.52,.5),W[1]*.36,W[1]*.62) for T,(P,W) in zip(TM[:4],DM)]+[(846,734,18,14),(874,728,18,14),(902,736,17,14),(840,806,22,34),(908,800,20,42)]
for x,y,a,b in MZ:mc=np.maximum(mc,1-sm(.80,1.08,np.hypot((Xm-x)/a,(Ym-y)/b)))
zm=zm*(1-.8*mc)+sfoca(zm.astype(np.float32),18)*.8*mc;am=np.clip(sfoca(mc.astype(np.float32),6)-mc,0,1)
MP=pelle_unica(zm,BM,(PD,PD,lambda x,y:0*x),.44,.55,.012,1.5,.20*mc-.30*am)
mano_v=''.join(nero(p,12) for p in[T.giro() for T in TM]+[PM]+pd)+''.join(clip(p,MP) for p in[PM]+[T.giro() for T in TM]+pd)
for T,(P,W) in zip(TM,DM):
    for t in(.30,.72):mano_v+=riga([T.p(t+.01,.12),T.p(t-.015,.5),T.p(t+.01,.88)],4.6,.3,.3,PF,0,4)
    mano_v+=T.tratti(10,4.4,.3,.8,.1,.9)
for x,y,a,b in MZ[:5]:mano_v+=''.join(brush(el(x,y,a*k,b*k,200,340,8),2.2,.3,.3,'#9a7480',.7) for k in(.75,.5,.25))   # le impronte
mano_v+=riga([(822,762),(852,770),(890,762),(928,744)],5.5,.3,.4,PF,0,5)+riga([(830,784),(866,792),(908,786)],5,.3,.5,PF,0,5)+riga([(838,750),(858,790),(862,846)],5.5,.3,.5,PF,-4,0)+hatch([(932,740),(934,790),(922,850),(918,900)],[(914,744),(914,790),(900,846),(898,900)],16,5,.05,lo=.4,hi=1)
# ═══ VETRO ═══
fondo_v=f'<path d="{path(VE)}" fill="#0c1c22"/>'+sf(600,640,330,260,'#23463f',.7,2)+sf(320,560,120,90,'#4a7a62',.45,2)+sf(860,560,110,110,'#17332f',.8,2)
i=nuovo();vetro=clip(VE,f'<path d="{path(VE)}" fill="none" stroke="#0e3a30" stroke-width="86" opacity=".78" filter="url(#b2)"/><path d="{path(VE)}" fill="none" stroke="#5fae84" stroke-width="26" opacity=".55" filter="url(#b1)"/>'
 +f'<path d="{path(VE)}" fill="none" stroke="#0b2622" stroke-width="22" opacity=".8" filter="url(#b0)"/>')
luce=lambda P,w,o,c='#effff0':brush(P,w,.4,.5,c,o)
vetro+=clip(VE,luce([(262,742),(272,650),(318,574),(396,522)],30,.62)+luce([(300,744),(306,676),(340,612)],9,.6)+luce([(430,504),(480,482),(520,462)],17,.55)+luce([(936,880),(954,790),(944,700),(910,630)],11,.55,'#a8f0c8')+luce([(562,352),(562,392),(552,424)],10,.7)+luce([(640,356),(640,396)],6,.5,'#a8f0c8'))
def voluta(P,w,o=.5):return brush(P,w,.35,.6,'#cfd8dc',o)+brush([(x,y+w*.45) for x,y in P],3.6,.35,.6,INK,.55)
nebbia=sf(876,560,96,44,'#b9c6d0',.42,2)+sf(300,560,60,30,'#b9c6d0',.3,2)+sf(600,470,90,30,'#b9c6d0',.22,2)
vetro+=clip(VE,''.join(sf(x,y,a,b,c,o,1) for x,y,a,b,c,o in((430,838,90,46,'#e8e6e4',.16),(640,800,70,50,'#e8e6e4',.14))))   # il fiato
vetro_s=vetro;R=random.Random(5)
for x,y in((372,800),(392,852),(676,846),(700,800),(690,874)):r=R.uniform(4,7);vetro+=brush([(x,y-R.uniform(30,54)),(x+2,y-14),(x,y)],r*.9,.3,.05,'#f0fff4',.55)+f'<ellipse cx="{x}" cy="{y}" rx="{r}" ry="{r*1.25}" fill="#dff4e6" stroke="{INK}" stroke-width="3" opacity=".9"/><circle cx="{x-r*.3}" cy="{y-r*.4}" r="{r*.32}" fill="#fff"/>'
corpo=nero(VE,18)+clip(VE,fondo_v+CAPO+clip([(500,300),(700,300),(700,452),(500,452)],pie)+nebbia+mano_v)+vetro
# ═══ COLLO della damigiana ═══
BD_=cr([(538,338),(540,322),(560,315),(600,313),(640,315),(660,322),(662,338),(664,356),(656,370),(630,376),(600,378),(570,376),(544,370),(536,356)],True,8);BOC=el(600,335,50,11,0,360)
labbro=nero(BD_,14)+clip(BD_,volume(BD_,VT,(600,346),(70,36),60,7,.46)+hatch([(662,350),(654,368),(620,378)],[(646,348),(638,360),(612,366)],12,5,.05,lo=.4,hi=1)+brush([(552,350),(584,358),(622,358)],7,.3,.5,'#effff0',.8)+brush([(646,352),(652,344)],5,.3,.3,'#d8ffe0',.8))+nero(BOC,8)+f'<path d="{path(BOC)}" fill="#0a1416"/>'
FUORI=[(0,0),(1200,0),(1200,460),(680,460),(664,340)]+el(600,335,52,11,0,180)+[(536,340),(520,460),(0,460)]
gambi_f=clip(FUORI,''.join(nero(T.giro(),13) for T in TG.values())+''.join(clip(T.giro(),FIORE) for T in TG.values())+''.join(nero(Q,12) for _,Q in CAL.values())+''.join(clip(T.giro(),FIORE) for T in TG.values())+''.join(clip(Q,FIORE) for _,Q in CAL.values())+pie+sf(600,332,54,12,'#10201c',.7,0))+brush(el(600,335,50,11,8,172),5,.1,.1)
# ═══ IL DORMIENTE: sempre lo stesso, in tre bolle. Nella prima si e' appena appisolato ═══
CE=('#ecc866','#94662c','#2a1826');CEV=('#a8a078','#5f5a48','#201a2a');CZ_=('#8a8498','#4a4458','#181426');ST=('#a8bc8c','#48604a','#121c20');BE=('#c25e4a','#6a282c','#200e1c');BEV=('#8a6460','#4e3238','#1c1220')
def omino(st):   # raggio della bolla = 100; schiena contro la curva, gambe distese, mani in grembo
    c_=CEV if st else CE;b_=BEV if st else BE;s=''
    t=lambda P,W,pal,w=6,seme=1,tr=0,**k:tubo(P,W,pal,w,seme,tr,2.8,.02,14,**k);osso_=lambda a,b,w:osso(a,b,w,w,OSSO,5)
    def stiv(x,y,g,k=1):   # stivale di gomma visto di lato, suola in fuori
        Q=cr([(-11,-30),(10,-31),(11,-8),(15,0),(27,4),(33,9),(32,15),(-12,15),(-13,2)],True,6);So=cr([(-14,12),(8,13),(33,12),(34,18),(10,19),(8,17),(-4,17),(-5,20),(-14,20)],True,4)
        return f'<g transform="translate({x} {y}) rotate({g}) scale({k})">'+nero(Q,6)+clip(Q,volume(Q,ST,(6,-6),(24,28),30,5,.48)+hatch([(10,-28),(10,-6),(26,8)],[(3,-26),(2,-4),(14,10)],9,2.8,0,lo=.4,hi=1)+riga([(-10,-6),(0,-2),(9,-7)],3,.3,.3,ST[0],0,2.6)+brush([(-6,-26),(-7,-4),(-5,10)],3.4,.2,.4,'#e6f2cc',.8))+nero(So,3)+f'<path d="{path(So)}" fill="#241c26"/>'+brush([(-11,-26),(0,-24),(10,-27)],2.6,.1,.1)+'</g>'
    if st<2:s+=t([(-16,60),(18,56),(46,58)],(24,20,17),CZ_,6,2,6)
    else:s+=osso_((-14,60),(20,56),13)+osso_((22,56),(52,60),11)
    s+=stiv(66,58,-76,.92)
    if st<2:s+=t([(-18,56),(16,40),(44,46)],(27,23,18),CZ_,6,3,8)
    else:s+=osso_((-16,54),(18,40),14)+osso_((20,40),(48,46),12)+t([(-18,56),(0,46),(10,42)],(27,25,24),CZ_,6,4,4)
    s+=stiv(60,42,-84,.96)
    BU=cr([(-62,0),(-50,-14),(-32,-12),(-16,0),(-6,22),(0,46),(-2,64),(-22,72),(-46,64),(-62,38)],True,7);s+=nero(BU,7)+clip(BU,volume(BU,c_,(-32,30),(36,48),40,7,.47)+hatch([(-4,20),(0,48),(-10,70)],[(-18,24),(-14,48),(-22,62)],9,3,.05,lo=.4,hi=1)+riga([(-30,-8),(-20,22),(-14,60)],3,.3,.3,c_[0],-3,0)+riga([(-54,48),(-40,56),(-26,54)],3,.3,.5,c_[0]))
    if st==2:   # la cerata si e' aperta: costole
        CV=cr([(-40,0),(-24,2),(-14,20),(-10,42),(-22,50),(-36,40),(-42,20)],True,6);s+=nero(CV,5)+f'<path d="{path(CV)}" fill="#170b18"/>'+clip(CV,''.join(brush([(-44,6+i*10),(-28,12+i*10),(-10,6+i*10)],5.4,.1,.1,OSSO[0]) for i in range(5))+brush([(-28,0),(-24,26),(-20,50)],4.6,.1,.1,OSSO[1]))
    if st:s+=''.join(f'<path d="{path(cr([(x-4,y),(x,y-4),(x+5,y),(x+1,y+5)],True,4))}" fill="{INK}"/>' for x,y in((-54,24),(-48,60),(-30,64)))
    g='translate(-32 -28) rotate(12) scale(.92)';vis=PD if st==0 else ('#e4dcd0','#9c8a96','#2a1c38')
    if st<2:
        TS_=cr([(-17,-10),(-13,-24),(2,-28),(15,-21),(17,-10),(18,2),(14,14),(6,22),(-6,20),(-14,10)],True,6);h=nero(TS_,6)+clip(TS_,volume(TS_,vis,(0,-2),(20,26),34,6,.48)+sf(8,2,12,8,'#8a4c50',.4,0))
        h+=brush([(-9,-4),(-3,-1),(3,-4)],3.2,.2,.2)+brush([(9,-5),(13,-2),(17,-5)],3,.2,.2)+brush([(-8,1),(-3,3),(2,1)],2,.3,.3)+brush([(-10,-10),(-3,-12),(3,-9)],3.6,.2,.4,pb0:=('#5e3222' if st==0 else '#e8e0dc'))
        NA=cr([(4,-7),(8,-7),(11,1),(13,6),(8,9),(3,7),(3,1)],True,5);na=nero(NA,4)+clip(NA,volume(NA,vis,(7,2),(8,9),18,4,.52)+hatch([(12,2),(11,8)],[(8,1),(7,7)],3,2.2,0))
        if st==0:
            BA=cr([(-15,2),(-8,9),(2,11),(12,9),(18,4),(19,16),(12,30),(3,35),(-8,29),(-16,16)],True,6);pb=('#b0744a','#5e3222','#1f0f18');h+=na+nero(BA,6)+clip(BA,volume(BA,pb,(2,18),(20,22),34,6,.46)+''.join(brush([(x,10),(x*1.05+2,20),(x*.8+2,32)],2.2,.2,.6) for x in range(-12,18,5))+''.join(brush([(x,10),(x*1.05+2,20),(x*.8+2,31)],1.6,.2,.6,pb[0]) for x in range(-10,18,5)))+brush([(0,15),(7,18),(14,14)],4,.2,.2)
    else:
        TS_=cr([(-17,-12),(-12,-25),(3,-28),(17,-20),(19,-6),(15,4),(12,12),(-5,13),(-11,6),(-17,0)],True,6);h=nero(TS_,6)+clip(TS_,volume(TS_,OSSO,(0,-6),(21,22),34,6,.50))+''.join(f'<ellipse cx="{x}" cy="-3" rx="6.4" ry="7" fill="{INK}"/>' for x in(-6,9))+f'<path d="M1 4L6 4L4 -2Z" fill="{INK}"/>'+''.join(brush([(x,7),(x,13)],2.2,.1,.1) for x in(-4,0,4,8));na=''
    CP=cr([(-20,-13),(-17,-31),(-4,-41),(9,-39),(18,-29),(20,-13),(8,-17),(-8,-17)],True,6);RI=cr([(-23,-13),(-9,-19),(9,-19),(23,-13),(22,-6),(9,-11),(-9,-11),(-22,-6)],True,5)
    h+=nero(CP,6)+clip(CP,volume(CP,b_,(0,-26),(22,20),34,6,.47)+''.join(brush([(x,-18),(x*.7,-32),(x*.3,-40)],2.4,.2,.5) for x in(-14,-7,1,8,15)))+nero(RI,5)+clip(RI,volume(RI,b_,(0,-12),(26,10),30,4,.54)+hatch([(-22,-8),(0,-12),(22,-7)],[(-22,-13),(0,-18),(22,-13)],13,2.2,0,lo=.7,hi=1))
    testa=f'<g transform="{g}">{h}</g>'
    if st:   # la barba degli anni: scende in grembo, scavalca le gambe e risale la curva
        pb=('#f8f2e6','#b8aab8','#4a3a58') if st==1 else ('#dcd6c8','#948a98','#3a2e48');P,W=([(-28,-14),(-20,8),(-4,24),(20,26),(42,18),(58,-2),(66,-26),(56,-44)],(28,36,33,29,25,20,13,2)) if st==1 else ([(-28,-16),(-22,4),(-14,24),(4,34),(24,28),(34,14)],(22,20,17,14,9,2));BL=Tubo(P,W,nodi=.10,seme=4);barba=nero(BL.giro(),6)+clip(BL.giro(),BL.pelle(pb,30,6)+''.join(brush(BL.r(k,a,b,12,.03),2.4,.2,.5) for k,a,b in((.2,.02,.7),(.4,.1,.95),(.6,.0,.8),(.8,.1,.98)))+''.join(brush(BL.r(k,a,b,12,.03),2,.2,.5,pb[0]) for k,a,b in((.3,.05,.8),(.5,.2,.9))))
    else:barba=''
    if st<2:
        M=cr([(-22,34),(-10,30),(4,34),(10,42),(2,49),(-14,48),(-22,44)],True,5);bra=t([(-54,8),(-52,30),(-20,40)],(24,23,18),c_,6,5,7)+nero(M,5)+clip(M,volume(M,vis,(-6,40),(16,11),20,4,.52)+''.join(brush([(x,36),(x+7,44)],2,.2,.4) for x in(-6,0)))
    else:bra=t([(-54,8),(-52,22),(-46,32)],(24,22,19),c_,6,5,5)+osso_((-48,28),(-16,42),9)+''.join(brush([(-16,42),(x,y-3),(x+6,y+5)],5,.1,.3)+brush([(-16,42),(x,y-3),(x+5,y+4)],2.6,.1,.3,OSSO[0]) for x,y in((-2,38),(0,45),(-6,51)))
    s+=testa+barba+(f'<g transform="{g}">{na}</g>' if st==1 else '')+bra
    if st==2:L_=((-14,-62),(14,-74),(44,-66),(66,-46));s+=''.join(brush([(58,16),(x,y)],1.8,.02,.02,'#e8e4f0',.9) for x,y in L_)+''.join(brush([(58+(x-58)*k,16+(y-16)*k+(4 if i%2 else 0)) for i,(x,y) in enumerate(L_)],1.6,.02,.02,'#e8e4f0',.85) for k in(.34,.58,.82))   # ragnatela tra lo stivale e la bolla
    return s
def bolla(x,y,r,st):
    C=cerchio(0,0,100,100,60);s=f'<path d="{path(C)}" fill="#2a2150"/>'+sf(0,-10,86,80,'#171034',.9,1)+sf(0,78,84,36,'#5a4a86',.7,1)
    s+=omino(st) if isinstance(st,int) else st
    s+=sf(0,90,80,16,'#b9a6dc',.35,1)
    a=lambda g0,g1,k,w,c,o:brush(el(0,0,100*k,100*k,g0,g1,24),w,.45,.45,c,o)
    s+=a(20,130,.95,9,'#e27ab8',.85)+a(40,150,.88,5,'#f2c06a',.6)+a(-70,30,.95,8,'#6fd8cc',.8)+a(120,230,.95,8,'#7fe0c8',.7)+a(-60,10,.87,4,'#e27ab8',.55)
    s+=brush(el(0,0,80,80,190,262,20),11,.35,.5,'#ffffff',.92)+brush(el(0,0,80,80,272,284,6),9,.4,.4,'#ffffff',.9)+brush(el(0,0,84,84,30,62,12),5,.4,.4,'#ffffff',.8)
    i=nuovo();return f'<g transform="translate({x} {y}) scale({r/100})">{nero(C,13*100/r)}{clip(C,s)}{brush(C+[C[0]],3,.01,.01,"#b890d8",.9,mn=1)}</g>'
BL_=[]
for k,r,st in(('S',120,0),('D',112,1),('C',100,2)) if FASE==4 else():
    e=CAL[k][0];m=66*(1.06,.0,.9)[0 if k=='S' else 2] if k!='D' else 66;c=e(56+r/((1.06 if k=='S' else .9 if k=='C' else 1.)),0);BL_.append((c[0],c[1],r,st))
bolle=''.join(bolla(*b) for b in BL_)
# ═══ PAGLIA: la cesta intrecciata, con uno strappo ═══
BP=(180,860,1020,1130);Xp,Yp=campo(BP);RW=392
sag=lambda x:np.sqrt(np.maximum(0,1-((x-600)/(RW+4))**2));su=lambda x:872+44*sag(x);gi=lambda x:1068+34*sag(x)
PC=cr([(212,868),(222,930),(250,990),(292,1046),(330,1078),(420,1096),(600,1104),(780,1096),(870,1078),(908,1046),(950,990),(978,930),(988,868)],False,8);CES=PC+[(x,float(su(x))) for x in range(986,212,-8)]
def lato(y):return np.interp(y,[868,930,990,1046,1078,1104],[388,378,350,308,276,240])
NR=9;NM=26;uu=np.arcsin(np.clip((Xp-600)/(lato(Yp)+8),-1,1));vv=(Yp-su(Xp))/(gi(Xp)-su(Xp))*NR;ri=np.floor(vv);tt=(vv-ri-.5)*2
onda_=np.cos(uu*NM+np.pi*ri);str_=np.sqrt(np.maximum(0,1-(tt*1.02)**2))*9+onda_*7   # striscia sopra e sotto i pali
palo=np.sqrt(np.maximum(0,1-((np.abs(((uu/np.pi*NM)%1)-.5)-.5)/.24)**2))
sotto=palo*9-3;zp=np.maximum(str_,sotto);gap=np.clip((2-zp)/8,0,1);fib=rum(zp.shape,1.2,3);fib=sfoca(fib,1);musch=np.clip(sm(1010,1100,Yp)*.8+.5*rum(zp.shape,16,6)*sm(960,1060,Yp),0,1)*.75
PAGL=pelle_unica(zp,BP,(PG,('#a4b060','#4c5c30','#141c20'),lambda x,y:musch),.47,.50,.006,1.0,-.34*gap+.05*rum(zp.shape,9,8)+.03*fib-.22*sm(330,392,np.abs(Xp-600))-.16*sm(1050,1100,Yp))
R=random.Random(21);HL,HR=[],[]   # lo strappo: ogni striscia finisce dove si e' rotta
rx0,rx1=(672,652,658,646,654,664,680),(862,878,868,882,870,858,836)
for i in range(7):
    r=i+1.1;f=lambda x,k:float(su(x)+(gi(x)-su(x))/NR*(r+k));a,b=rx0[i],rx1[i];HL+=[(a+3,f(a,.12)),(a+11,f(a,.5)),(a+3,f(a,.88))];HR+=[(b-3,f(b,.12)),(b-12,f(b,.5)),(b-3,f(b,.88))]
BUCO=HL+HR[::-1]
def clip_e(A,B,s):i=nuovo();return f'<clipPath id="c{i}"><path d="{path(A)}{path(B)}" clip-rule="evenodd"/></clipPath><g clip-path="url(#c{i})">{s}</g>'
righe=''
def psu(a,r):   # punto sulla cesta: angolo e riga
    x=600+math.sin(a)*380
    for _ in range(2):y=float(su(x)+(gi(x)-su(x))*r/NR);x=600+math.sin(a)*(float(lato(y))+8)
    return (x,float(su(x)+(gi(x)-su(x))*r/NR))
for r in range(NR):   # ogni striscia passa sopra un palo e s'infila sotto il successivo: la china segue il gonfiore
    for j in range(-15,16):
        a=(2*j-r)*np.pi/NM;d=np.pi/NM*.62
        if abs(a)+d>1.5:continue
        k=R.uniform(-.05,.05);righe+=brush([psu(a-d,r+.62),psu(a-d*.55,r+.93),psu(a,r+1.0+k),psu(a+d*.55,r+.93),psu(a+d,r+.58)],6.5,.3,.3)+brush([psu(a-d,r+.42),psu(a-d*.6,r+.10),psu(a,r+.03+k),psu(a+d*.6,r+.10)],3.6,.3,.4)+brush([psu(a-d*.6,r+.34),psu(a-d*.1,r+.26),psu(a+d*.4,r+.32)],3.4,.3,.5,PG[0],.9)+hatch([psu(a+d*.35,r+.9),psu(a+d*.95,r+.6)],[psu(a+d*.2,r+.5),psu(a+d*.7,r+.36)],3,3.2,0,lo=.5,hi=1)
for _ in range(90):   # fibre
    r=R.randrange(NR);a=R.uniform(-1.35,1.35);P=[]
    for d in(-.05,0,.05):x=600+math.sin(a+d)*380;P.append((x,float(su(x)+(gi(x)-su(x))*(r+.3+.4*(R.random()*.2+.3))/NR)))
    righe+=brush(P,2.4,.3,.5,INK if R.random()<.6 else PG[0],.75)
def corda_t(P,w,n,seme=1,pal=PG,buio=0):   # treccia di paglia: giri obliqui
    T=Tubo(P,[w]*len(P),nodi=.03,seme=seme);c=T.pelle(pal,60,7,.48)
    for i in range(n):
        t=i/n;d=.9/n;Q=[T.p(t,1),T.p(t+d*.5,.62),T.p(t+d,.3),T.p(t+d*1.35,0)];c+=brush(Q,5,.15,.15)+brush([(x+3,y+1) for x,y in Q[:3]],3,.2,.6,pal[0],.85)
    return nero(T.giro(),12)+clip(T.giro(),c+T.tratti(int(n*1.6),3.6,.3,.7)+(f'<path d="{path(T.giro())}" fill="#120a18" opacity="{buio}"/>' if buio else ''))
orlo_c=corda_t(el(600,868,390,46,184,-4,16),34,40);orlo_d=corda_t(el(600,868,390,46,176,364,16),34,30,2,PG,.45)
piede_d=corda_t(el(600,1062,304,38,176,364,14),26,30,4,PG,.5);piede_c=corda_t(el(600,1062,304,38,186,-6,14),26,34,3)
man_s=corda_t([(262,892),(206,884),(172,916),(188,962),(238,972)],24,14,5);man_d=corda_t([(938,892),(994,884),(1028,916),(1012,962),(962,972)],24,14,6)
# le dita del piede, schiacciate anche loro
BF=(600,880,920,1180);Xf,Yf=campo(BF);A2=math.radians(13);pf=lambda a,b:(754+.94*(a*math.cos(A2)-b*math.sin(A2)),1041+.94*0+.96*(a*math.sin(A2)+b*math.cos(A2)))
DP_=[(-56,-58,28,33),(-9,-72,18,23),(26,-65,17,21),(56,-48,15,19),(79,-23,14,17)];PI=[[pf(x+a*math.cos(t),y+b*math.sin(t)) for t in [i/22*6.283 for i in range(22)]] for x,y,a,b in DP_]
PG_=[Tubo([pf(x*.86,y+58),pf(x*.94,y+26),pf(x,y)],(a*1.7,a*1.35,a*1.5),seme=i).giro() for i,(x,y,a,b) in enumerate(DP_)];PN=cr([pf(*p) for p in((-84,26),(-80,-8),(-50,-24),(-8,-32),(30,-28),(64,-10),(86,14),(88,60),(70,130),(-52,130),(-76,80))],True,7)
zf=gonfia(PI+PG_+[PN],BF)*.9;mf=np.zeros_like(Xf)
for x,y,a,b in [(x-1,y-3,a*.70,b*.66) for x,y,a,b in DP_]+[(-44,24,34,27),(16,22,26,20),(58,34,20,22)]:u,v=pf(x,y);mf=np.maximum(mf,1-sm(.8,1.08,np.hypot((Xf-u)/a,(Yf-v)/b)))
af=np.clip(sfoca(mf.astype(np.float32),6)-mf,0,1);PEL_F=pelle_unica(zf*(1-.7*mf)+sfoca(zf.astype(np.float32),14)*.7*mf,BF,(PD,PD,lambda x,y:0*x),.46,.55,.012,1.4,.26*mf-.36*af)
piede=''.join(nero(p,10) for p in[PN]+PI+PG_)+''.join(clip(p,PEL_F) for p in[PN]+PG_+PI)
for x,y,a,b in DP_:piede+=clip(cerchio(*pf(x,y),a*1.1,b*1.1),''.join(brush([pf(x-1+math.cos(math.radians(g))*a*k,y-3+math.sin(math.radians(g))*b*k) for g in range(200,350,18)],2,.3,.3,'#9a7480',.7) for k in(.52,.3)))+riga([pf(x-a*.66,y+b*.86),pf(x,y+b*1.06),pf(x+a*.66,y+b*.84)],4.2,.35,.35,PF,0,4)
for (x,y,a,b),(x1,y1,a1,b1) in zip(DP_,DP_[1:]):m=((x+a+x1-a1)/2,(y+y1)/2);piede+=brush([pf(m[0],m[1]-6),pf(m[0]-1,m[1]+16),pf(m[0]-3,m[1]+36)],6.5,.1,.6)
piede+=riga([pf(-74,54),pf(-36,64),pf(-4,54)],5,.3,.5,PF,0,5)+riga([pf(6,50),pf(40,64),pf(78,58)],5,.3,.5,PF,0,5)+hatch([pf(86,12),pf(88,50),pf(82,96)],[pf(66,14),pf(68,50),pf(62,96)],10,4.6,.05,lo=.4,hi=1)
dentro_b=clip(BUCO,f'<path d="{path(VE)}" fill="#0c1c22"/>'+piede+sf(760,926,130,10,'#081214',.8,1))
monchi=''
for i in range(7):   # i capi spezzati
    for (x,y),m in((HL[i*3+1],1),(HR[i*3+1],-1)):
        for k in range(3):l=R.uniform(8,20);d=R.uniform(-7,7);monchi+=brush([(x-m*8,y+(k-1)*4),(x+m*l*.5,y+(k-1)*4+d*.3),(x+m*l,y+(k-1)*4+d)],6,.02,.5)+brush([(x-m*8,y+(k-1)*4),(x+m*l*.5,y+(k-1)*4+d*.3),(x+m*l*.8,y+(k-1)*4+d*.8)],2.8,.02,.6,PG[0])
for x,y0,y1 in((676,2,.75),(868,2,.5)):a=float(su(x)+(gi(x)-su(x))*1.1/NR);monchi+=tubo([(x,a-6),(x+2,a+14*y1),(x-3,a+34*y1)],(11,10,5),PG,7,3,0,3,.05,8)
cesta=man_s+man_d+piede_d+nero(CES,14)+dentro_b+f'<path d="{path(BUCO+[BUCO[0]])}" fill="none" stroke="{INK}" stroke-width="10" stroke-linejoin="round"/>'+clip_e(CES,BUCO,PAGL+righe)+monchi+piede_c+f'<path d="{path([(x,float(su(x))+24) for x in range(222,980,14)],False)}" fill="none" stroke="#1a0e18" stroke-width="18" opacity=".5" filter="url(#b0)"/>'+orlo_c
# ═══ FOGLIE pigre, sdraiate sul vetro; il tappo appeso; la sveglia stritolata ═══
def foglia(P,W,seme,bulbo=1):
    T=Tubo(P,[W*.24,W*.24,W*.26,W*.60,W*.96,W,W*.72,W*.30,2],nodi=.04,seme=seme);G=T.giro();c=T.pelle(KE,70,9,.45)+brush(T.r(.5,0,.95,16),7,.05,.85)+brush([(x-2,y-3) for x,y in T.r(.47,.02,.93,16)],4,.1,.8,'#eef2b4',.95);R=random.Random(seme)
    for i in range(10):
        t=.34+i*.056
        for k in(.02,.98):c+=riga([T.p(t,.5),T.p(t+.05,.5+(k-.5)*.5),T.p(t+.075,k)],4.4,.2,.6,'#dfe79c',-2,-2)
    c+=T.tratti(44,5,.25,.7,.12,.98)+brush(T.r(.13 if T.ombra() else .87,.36,.84,14),5,.3,.5,'#fbffd8',.75)
    return f'<path d="{path([(x+6,y+12) for x,y in G])}" fill="#081214" opacity=".55" filter="url(#b1)"/>'+nero(G,12)+clip(G,c)
FVV=[(0,0),(1200,0),(1200,1200),(676,1200),(664,336)]+el(600,335,52,11,0,180)+[(536,336),(524,1200),(0,1200)]   # tutto quello che esce dalla bocca del vetro passa dietro al labbro
foglie=clip(FVV,foglia([(592,392),(580,340),(556,304),(520,314),(470,362),(418,406),(366,450),(326,502),(300,562)],72,7)+foglia([(622,392),(634,342),(662,322),(700,346),(738,386),(774,420),(806,456),(834,506)],62,9))
SPA=cr([(538,392),(570,402),(600,404),(632,402),(662,392)],False,8);spago=brush(SPA,11,.02,.02,mn=.9)+brush(SPA,6,.02,.02,PG[1],mn=.9)+brush([(x,y-1.5) for x,y in SPA],2.4,.1,.1,PG[0])
def tappo(x,y,g,k=1):
    Q=cr([(-17,-26),(17,-26),(20,-10),(23,24),(12,30),(-12,30),(-23,24),(-20,-10)],True,5);su_=cerchio(0,-26,17,6)
    return f'<g transform="translate({x} {y}) rotate({g}) scale({k})">'+nero(Q,11)+clip(Q,volume(Q,('#e6c08a','#9a6a40','#2c1a20'),(0,2),(25,34),40,7,.47)+dots(0,4,18,24,22,1.4,3.4,'#5a3426',.85)+hatch([(20,-18),(23,24)],[(8,-16),(10,24)],10,4,0,lo=.4,hi=1))+nero(su_,6)+f'<path d="{path(su_)}" fill="#c99c66"/></g>'
tap=brush([(548,400),(520,412),(503,430)],10,.02,.02,mn=.9)+brush([(548,400),(520,412),(503,430)],5,.02,.02,PG[0],mn=.9)+tappo(494,452,14,.74)
SX,SY=1062,742
def sveglia(SX=SX,SY=SY,g=14,rotta=1,corta=[(3,4),(-8,-10),(-16,-22)],lunga=[(-2,6),(12,-8),(18,-26),(30,-30)]):
    Q=cr([(62*math.cos(a)*(1-.10*math.exp(-((a-2.6)/.35)**2)-.10*math.exp(-((a-5.9)/.35)**2)),62*math.sin(a)*(1-.10*math.exp(-((a-2.6)/.35)**2)-.10*math.exp(-((a-5.9)/.35)**2))) for a in np.arange(0,6.28,.35)],True,5);DI=cerchio(0,0,46,46,40);s=''
    for m in(-1,1):
        s+=tubo([(m*30,46),(m*42,66),(m*46,76)],(17,13,9),OT,9,2,0,3,.02,8);C=cr([(m*6,-56),(m*12,-78),(m*30,-86),(m*48,-76),(m*52,-56),(m*30,-50)],True,6);s+=nero(C,10)+clip(C,volume(C,OT,(m*30,-62),(26,26),34,7,.47)+hatch([(m*30+22,-60),(m*30+14,-78)],[(m*30+8,-56),(m*30+4,-68)],6,3.6,0,lo=.4,hi=1))
    s+=tubo([(0,-54),(1,-74),(-6,-92)],(8,7,6),OT,8,3,0,3,0,8)+tubo([(-15,-94),(3,-92)],(12,12),OT,8,4,0,3,0,6)
    s+=nero(Q,12)+clip(Q,volume(Q,OT,(0,0),(64,64),60,8,.47)+hatch([(60,10),(44,44),(6,62)],[(46,8),(34,34),(4,48)],16,4.4,.05,lo=.4,hi=1))+nero(DI,8)+clip(DI,volume(DI,('#f4ead0','#c8b494','#5a4658'),(0,0),(56,56),50,6,.54)+sf(26,28,30,24,'#6a4a62',.4,1)+''.join(brush([(math.cos(a)*41,math.sin(a)*41),(math.cos(a)*(31 if i%3==0 else 35),math.sin(a)*(31 if i%3==0 else 35))],6 if i%3==0 else 4,.05,.05) for i,a in enumerate(np.arange(0,6.28,.5236)))+brush(corta,7,.05,.4)+brush(lunga,5,.05,.4)+f'<circle cx="0" cy="2" r="4.6" fill="{INK}"/>'+''.join(brush(L,3,.05,.7,'#3a2a44',.95) for L in([(-34,20),(-14,14),(4,26),(26,18)],[(-14,14),(-10,-4),(-26,-14)],[(4,26),(2,42)],[(26,18),(34,2),(28,-14)]) if rotta)+brush([(-32,-16),(-22,-30),(-8,-38)],6,.3,.4,'#ffffff',.9))
    return f'<g transform="translate({SX} {SY}) rotate({g})">{s}</g>'
KT=lambda t:tra(KE,('#e8c470','#8a5a34','#2a1a28'),(t-.86)*6)
VIT=[(616,392),(624,346),(650,312),(690,310),(738,342),(812,390),(906,420),(992,470),(1048,548),(1080,630),(1116,682),(1138,728),(1134,764),(1106,786),(1062,790),(1014,778),(984,790),(992,820),(1034,842),(1076,848),(1110,830),(1132,846),(1120,872),(1098,868)];WV=[28,28,28,28,27,26,25,24,23,23,22,22,22,22,22,21,20,20,18,16,14,11,8,3]
viticcio=f'<path d="{path([(x+8,y+16) for x,y in cr(VIT[4:9])],False)}" fill="none" stroke="#081214" stroke-width="24" opacity=".5" filter="url(#b1)"/>'+corda(VIT,WV,KT)
giro_=VIT[11:17];mz=lambda a,b,k:(a[0]+(b[0]-a[0])*k,a[1]+(b[1]-a[1])*k);davanti_s=corda(giro_[1:5],[22]*4,KE,0,1,0)+corda([mz(giro_[1],giro_[0],.6)]+giro_[1:5]+[mz(giro_[4],giro_[5],.5)],[22]*5+[21],KE,1,0)
ombra_s=f'<path d="{path([(x,y-13) for x,y in cr(giro_[1:5])],False)}" fill="none" stroke="#1a0e18" stroke-width="16" opacity=".5" filter="url(#b0)"/>'
S=orlo_d+corpo+labbro+spago+cesta+bolle+gambi_f+foglie+brush(el(600,335,50,11,8,172),6,.1,.1)+tap+clip(FVV,viticcio)+sveglia()+clip(cerchio(SX,SY,60),ombra_s)+davanti_s
if FASE<4:PARTE='scena';exec(compile(open('bollicina_giovane.py').read(),'bollicina_giovane.py','exec'))
salva(f'strati/bollicina{"" if FASE==4 else f"-{FASE}"}.svg',1200,1200,f'<g transform="translate(26 40) scale(.95)">{S}</g>')
