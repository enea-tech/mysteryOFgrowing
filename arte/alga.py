# Alga Canterina: una diva affogata canta nella vasca col doccino in mano. Chi la sente, si tuffa
from fumetto import *
from finitura import sfoca
random.seed(47)
FASE=globals().get('FASE',4)   # 0 vasca libera e una bolla, 1 un ciuffo e quattro dita, 2 due occhi a pelo d'acqua, 3 si schiarisce la voce, 4 canta
PD=('#ece8dc','#9a93a4','#271f3c')        # pelle d'annegata: lilla
KE=('#d9d67c','#6c7c36','#16282a');KA=('#f6cf80','#a8742e','#3a1f24')   # alga: oliva, e ambra in punta
LA=('#a84a62','#54182f','#180612')        # rossetto
SM=('#f6f0d8','#bdb49c','#3a3448');RU=('#e0935a','#8f4526','#2a1218')   # smalto, ruggine
BR=('#d8b06a','#6a4a30','#1a1018');CR_=('#eef4f0','#8e9ea6','#262c3c')  # zampe di bronzo, cromo
PR=('#a45a78','#4c1c3e','#160a1c')        # abito
AC=('#9fe0b4','#2c7a68','#0a1f28')        # acqua
def sfuma(s,a,b,box=(0,0,1200,1200)):
    i=nuovo();x,y,X,Y=box;return f'<linearGradient id="g{i}" gradientUnits="userSpaceOnUse" x1="{a[0]}" y1="{a[1]}" x2="{b[0]}" y2="{b[1]}"><stop offset="0" stop-color="#000"/><stop offset="1" stop-color="#fff"/></linearGradient><mask id="m{i}" maskUnits="userSpaceOnUse" x="{x}" y="{y}" width="{X-x}" height="{Y-y}"><rect x="{x}" y="{y}" width="{X-x}" height="{Y-y}" fill="url(#g{i})"/></mask><g mask="url(#m{i})">{s}</g>'
el=lambda cx,cy,rx,ry,a,b,n=40:[(cx+math.cos(math.radians(a+(b-a)*i/n))*rx,cy+math.sin(math.radians(a+(b-a)*i/n))*ry) for i in range(n+1)]
def rum(sh,s,seme):g=sfoca(np.random.default_rng(seme).normal(0,1,sh).astype(np.float32),s);return g/g.std()
# ═══ VASCA ═══
VX,VY,RX,RY=600,786,462,60
VB=(110,700,1090,1110);YV,XV=np.mgrid[VB[1]:VB[3],VB[0]:VB[2]].astype(np.float32)
GU=cr([(140,784),(150,850),(182,925),(236,992),(312,1040),(420,1066),(600,1076),(784,1064),(890,1038),(964,990),(1018,922),(1050,850),(1060,784)],False,12);VQ=GU+el(VX,VY,RX,RY,360,180,40)
zv=gonfia([VQ],VB)*.62;nv=.6*rum(zv.shape,24,5)+.4*rum(zv.shape,8,6);n2=.5*rum(zv.shape,11,15)+.5*rum(zv.shape,4,16);scr=.62*nv+.55*n2+.75*sm(960,1080,YV)+.5*np.exp(-((YV-846)/16)**2)-.25;K_=sm(1.0,1.035,scr);orl=np.exp(-((scr-.95)/.06)**2);alga_=np.exp(-((YV-880+8*np.sin(XV/31)+5*np.sin(XV/12))/20)**2)*(.6+.4*nv)
smalto=pelle_unica(zv,VB,(SM,RU,lambda x,y:K_),.50,.52,.004,2,-.34*orl-.16*np.clip(alga_,0,1)*(1-K_)-.10*np.clip(nv,0,1)*(1-K_)-.20*sm(985,1080,YV)+.05*(1-K_)*np.exp(-((YV-868)/26)**2))
R=random.Random(9);v=smalto
for _ in range(2600):   # il bordo delle scheggiature, a china
    x,y=R.uniform(150,1050),R.uniform(800,1070);i,j=int(y-VB[1]),int(x-VB[0])
    if abs(scr[i,j]-1.0)<.07:d=R.uniform(4,9);v+=brush([(x-d,y+R.uniform(-3,3)),(x,y+R.uniform(-3,3)),(x+d,y+R.uniform(-3,3))],R.uniform(2.6,4.6),.2,.5,INK,.85)
for x,y,l,w in((262,846,120,9),(342,858,70,6),(706,872,150,10),(724,874,90,5),(884,852,96,8),(964,836,80,6),(486,872,60,5)):v+=brush([(x,y-6),(x+3,y+l*.3),(x+1,y+l*.6),(x-2,y+l)],w*1.7,.05,.9,'#a8613a',.45)+brush([(x+1,y-6),(x+4,y+l*.25),(x+1,y+l*.5),(x,y+l*.8)],w*.8,.05,.9,'#6e3420',.8)+brush([(x+w*.4,y+4),(x+w*.4+2,y+l*.5)],2.6,.1,.8,INK,.6)
for P in([(340,890),(362,924),(352,956),(378,996)],[(362,924),(390,934),(398,960)],[(820,900),(806,930),(822,962)]):v+=brush(P,5,.1,.8,INK,.9)+brush([(x+3,y+2) for x,y in P],2.4,.1,.8,SM[0],.8)   # crepe
v+=hatch([(1056,820),(1034,900),(986,968),(900,1030),(784,1062)],[(996,820),(978,884),(934,944),(866,992),(772,1024)],38,8,.05,lo=.4,hi=1)+hatch([(150,850),(182,925),(236,992),(312,1040)],[(176,846),(210,912),(262,970),(330,1012)],16,6,-.05,lo=.3,hi=.9)+hatch([(330,1046),(430,1068),(600,1076),(780,1064)],[(336,1022),(434,1044),(600,1054),(776,1040)],34,6.5,0,lo=.35,hi=1)
v+=brush(el(VX,VY+26,RX-14,RY,8,172),12,.12,.12,'#2a2036',.55)
def graffio(P,w):return brush([(x+2,y+2) for x,y in P],w+3,.1,.35,'#fffbe8',.8)+brush(P,w,.08,.4,'#2a1826',.95)
for gx,gy,n_ in((420,926,5),(486,934,5),(552,930,3)):   # quanti ne ha gia' fatti tuffare
    if FASE<4:continue   # prima non c'era nessuno da contare
    for i in range(min(n_,4)):v+=graffio([(gx+i*12+R.uniform(-2,2),gy+R.uniform(-4,3)),(gx+i*12+R.uniform(-3,3),gy+22),(gx+i*12+R.uniform(-3,3),gy+46+R.uniform(-5,6))],5)
    if n_>4:v+=graffio([(gx-12,gy+38),(gx+18,gy+22),(gx+48,gy+2)],5)
v+=riga([(690,960),(730,972),(774,962)],7,.3,.4,SM[0],0,6)+riga([(250,900),(284,914),(320,908)],6,.3,.4,SM[0],0,6)+hatch([(690,964),(730,977),(774,966)],[(700,980),(734,996),(768,982)],9,4.4,0,lo=.4,hi=1)
v+=hatch([(1050,850),(1018,922),(964,990),(890,1038),(784,1064)],[(960,842),(934,892),(890,936),(824,976),(736,1010)],26,6,.12,lo=.25,hi=.8)+hatch([(180,838),(400,858),(600,864),(800,858),(1010,836)],[(184,856),(402,880),(600,888),(798,880),(1002,856)],78,5,0,lo=.35,hi=1)
for i in range(46):
    x=R.uniform(180,1000);y=R.uniform(880,1050);d=R.uniform(5,14)
    if not(400<x<610 and 905<y<1000):v+=brush([(x-d,y+R.uniform(-3,3)),(x+d,y+R.uniform(-3,3))],R.uniform(2.4,4),.2,.6,INK,.75)
def zampa(x,y,m,k=1,scuro=0):   # zampa di bronzo che artiglia le assi
    P=tuple(mix(c,'#120a18',scuro) for c in BR);q=lambda a,b:(x+m*a*k,y+b*k);D=[([q(-20,20),q(-46,20),q(-64,36),q(-66,60)],(32*k,32*k,25*k,14*k)),([q(0,24),q(-8,36),q(-14,52),q(-14,70)],(35*k,35*k,28*k,15*k)),([q(22,20),q(40,22),q(50,38),q(50,60)],(32*k,32*k,25*k,14*k))]
    DO=cr([q(-34,-26),q(-46,-58),q(-30,-84),q(14,-88),q(48,-66),q(40,-30),q(34,-4),q(36,20),q(22,36),q(-24,36),q(-34,18),q(-28,-4)],True,7)
    ex=riga([q(-26,-66),q(0,-52),q(30,-66)],6*k,.3,.3,P[0])+riga([q(-22,-44),q(0,-30),q(28,-44)],6*k,.3,.3,P[0])+riga([q(-16,-22),q(2,-10),q(22,-22)],5*k,.3,.3,P[0])+riga([q(-20,-80),q(-10,-30),q(-14,16)],6*k,.3,.6,P[0])+hatch([q(-30,-84),q(14,-88),q(46,-66)],[q(-24,-68),q(12,-72),q(36,-56)],12,4.6*k,0,lo=.4,hi=1)+hatch([q(46,-66),q(38,-30),q(32,0),q(34,24)] if m>0 else [q(-44,-58),q(-32,-26),q(-26,-2),q(-32,20)],[q(14,-60),q(12,-28),q(10,0),q(10,24)] if m>0 else [q(-10,-56),q(-8,-26),q(-6,0),q(-10,18)],14,5*k,.05,lo=.4,hi=1)
    return f'<path d="{path([(a+m*0+9*k,b+6*k) for a,b in DO])}" fill="#0a0610" opacity=".6" filter="url(#b1)"/>'+mano(D,DO,P,13,24*k,('#16101c','#c8bca8'),tr=9,extra=ex)
zampe_d=zampa(420,1046,-1,.72,.55)+zampa(784,1046,1,.72,.55);zampe=zampa(300,1050,-1,1.02)+zampa(902,1048,1,1.02)
def rotolo(a,b,w=30,n=90):
    T=Tubo(el(VX,VY,RX,RY,a,b,30),[w]*31,seme=3);c=T.pelle(SM,n,7,.50);o=nero(T.giro(),12)
    R=random.Random(int(a+b));dd=1/n
    for t,l in((.09,.030),(.15,.016),(.33,.022),(.52,.034),(.58,.014),(.79,.026),(.92,.030)):
        k0=R.choice((.25,.7,.8));m=9;Q=cr([T.p(t+l*.5*math.cos(6.283*i/m)*R.uniform(.6,1.2),k0+.24*math.sin(6.283*i/m)*R.uniform(.5,1.3)) for i in range(m)],True,3);c+=nero(Q,5)+f'<path d="{path(Q)}" fill="{RU[1]}"/>'+clip(Q,brush([T.p(t-l*.5,k0-.12),T.p(t+l*.5,k0-.10)],4,.2,.2,INK,.8)+brush([T.p(t-l*.3,k0+.08),T.p(t+l*.3,k0+.10)],4,.2,.4,RU[0],.9))
    c+=T.tratti(int(n*.8),4.6,.3,.7,.02,.98)+brush(T.r(.24,.04,.62,30),4,.1,.3,'#fffef0',.8)
    return o+clip(T.giro(),c)
dentro_v=nero(el(VX,VY,RX,RY,0,360,60),18)+clip(el(VX,VY,RX,RY,0,360,60),f'<rect x="120" y="700" width="960" height="170" fill="#141622"/>'+sf(300,752,150,16,'#5a5560',.8,1)+hatch(el(VX,VY,RX-8,RY-6,184,356,30),el(VX,VY+16,RX-18,RY-8,184,356,30),80,5,0)+f'<path d="{path(el(VX,VY+17,RX-20,RY-10,0,360,60))}" fill="{mix(AC[1],AC[2],.12)}"/>'+sf(300,808,150,13,'#4fb090',.9,1)+sf(850,810,120,12,'#4fb090',.85,1)+''.join(brush([(x-w,y),(x,y+3),(x+w,y)],4.6,.3,.3,c,.9) for x,y,w,c in((232,792,26,INK),(246,798,20,AC[0]),(300,824,30,INK),(720,790,24,INK),(730,796,18,AC[0]),(860,784,30,INK),(872,790,22,AC[0])))+sf(600,776,280,12,AC[2],.85,1))
def onda(x,y,rx,ry=9):return brush(el(x,y,rx,ry,14,166,14),6,.3,.3)+brush(el(x,y-3,rx*.94,ry*.9,22,150,14),3.4,.3,.3,AC[0],.95)
base=lambda s,x,y,rx,ry=9:clip([(0,0),(1200,0),(1200,y),(x+rx,y)]+el(x,y,rx,ry,0,180,16)+[(0,y)],s)+onda(x,y+2,rx*1.06,ry+2)
# ═══ FRONDE ═══
def fronda(P,W,seme,scuro=0.,vescica=1,amb=.45):   # vescichetta, poi il nastro che ondeggia e sfuma nell'ambra
    R=random.Random(seme);S='#141226';A=tuple(mix(c,S,scuro) for c in KE);B=tuple(mix(c,S,scuro) for c in KA);T=Tubo(P,[W*.22,W*.72,W,W*.90,W*.62,W*.30,2],nodi=.07,seme=seme);d=sum(math.dist(a,b) for a,b in zip(P,P[1:]));n=max(14,int(d/8));G=T.giro();o=T.ombra()
    c=T.pelle(lambda t:tra(A,B,(t-amb)*1.7),n,6)+brush(T.r(.5,0,.92,12),max(3.4,W*.12),.05,.85)+brush([(x-2,y-2) for x,y in T.r(.45,.02,.9,12)],max(2.2,W*.07),.1,.8,A[0],.9)
    for i in range(int(d/15)):   # nervature oblique, corte, quasi tutte sul lato in ombra
        t=(i+R.uniform(.2,.8))/(d/15);k=(.97 if o else .03) if R.random()<.8 else (.03 if o else .97);c+=brush([T.p(t,k),T.p(t+.035,k+(.5-k)*.4),T.p(t+.06,k+(.5-k)*R.uniform(.5,.8))],R.uniform(2.6,4),.05,.85,INK,.9)
    c+=brush(T.r(.12 if o else .88,.10,.80,12),max(2.4,W*.08),.3,.5,B[0],.75)
    s=nero(G,10)+clip(G,c)
    if vescica:x,y=T.p(.03,.5);r=W*.42;V_=cerchio(x,y,r,r*.92,16);s+=nero(V_,9)+clip(V_,volume(V_,A,(x,y),(r*1.05,r),22,5,.5)+sf(x-r*.35,y-r*.4,r*.22,r*.16,'#fbffe0',.95,0))
    return s
def corista(x,y,g,k,seme,gambo=1):   # la vescichetta in cima canta anche lei: un vecchio volto di pesce affogato
    R=random.Random(seme);Q=cr(([(10,-60),(13,-44)] if gambo else [(0,-34)])+[(24,-28),(32,-6),(26,18),(16,40),(0,49),(-16,40),(-26,18),(-32,-6),(-24,-28)]+([(-13,-44),(-10,-60)] if gambo else []),True);c=volume(Q,lambda a,b:tra(KE,tra(PD,KE,.12),(b+46)/26),(0,4),(33,46 if not gambo else 58),40,8,.47)
    for m in(-1,1):c+=sf(m*13,-6,12,12,'#150f26',.95,0)+sf(m*12,-6,9,8,'#0d0818',.9,0)+brush([(m*4,-6),(m*13,0),(m*23,-7)],4.6,.2,.2)+brush([(m*5,-9),(m*13,-4),(m*21,-10)],2.2,.3,.3,PD[0],.7)+riga([(m*2,-15),(m*13,-21),(m*27,-14)],5.5,.2,.4,PD[0],0,5)+brush([(m*24,2),(m*17,16),(m*20,30)],5,.2,.5)+brush([(m*9,4),(m*15,14),(m*14,28)],3.6,.2,.6)+brush([(m*12,2),(m*12,12)],3,.1,.8,'#2a2140',.9)
    c+=brush([(-12,-25),(0,-28),(12,-25)],3.4,.3,.3)
    B=cerchio(0,25,9,16,16);c+=nero(cerchio(0,25,10,17,16),6)+f'<path d="{path(B)}" fill="#0c0410"/>'+clip(B,''.join(f'<rect x="{a}" y="7" width="3.6" height="{h}" fill="#d8cca4"/>' for a,h in((-7,6),(-2,8),(3,6)))+f'<rect x="-5" y="36" width="3.6" height="7" fill="#d8cca4"/><rect x="2" y="35" width="3.6" height="7" fill="#d8cca4"/>')+brush([(-4,6),(0,-1),(4,6)],4,.2,.2)
    if gambo:c+=riga([(-5,-58),(-7,-42),(-12,-28)],4,.2,.6,KE[0],-2,0)+riga([(5,-58),(7,-42),(12,-30)],4,.2,.6)
    return f'<g transform="translate({x} {y}) rotate({g}) scale({k})">{nero(Q,11)+clip(Q,c)}</g>'
# ═══ TESTA e capelli: una pelle sola. I gambi dell'alga crescono dal cranio ═══
FX=515
VOLTO=cr([(515,236),(584,246),(632,290),(655,348),(654,404),(660,440),(646,474),(624,512),(615,560),(618,628),(598,694),(552,732),(515,739),(478,732),(434,694),(412,628),(415,560),(406,512),(384,474),(370,440),(376,404),(375,348),(398,290),(446,246)],True,9)
GAMBI={'L3':([(442,372),(388,312),(330,318),(300,392),(312,490),(296,590),(308,690),(296,800)],(84,54,40,33,30,28,26,25)),
 'L2':([(452,330),(404,236),(318,182),(226,186),(160,232),(140,292)],(84,52,37,29,23,18)),
 'L1':([(482,306),(452,198),(390,124),(312,92),(250,106),(222,158)],(82,50,36,28,23,18)),
 'C':([(514,300),(520,190),(548,122),(536,78)],(80,48,32,12)),
 'R1':([(546,306),(584,200),(652,130),(738,104),(800,120),(832,172)],(82,50,36,28,23,18)),
 'R2':([(574,330),(632,244),(722,204),(822,222),(884,286)],(84,52,37,28,20)),
 'R3':([(588,372),(648,312),(730,312),(792,366),(806,440)],(84,54,39,30,22))}
TG={k:Tubo(P,W,seme=i,nodi=.03) for i,(k,(P,W)) in enumerate(GAMBI.items())}
BT=(90,30,1000,840);YY,XX=np.mgrid[BT[1]:BT[3],BT[0]:BT[2]].astype(np.float32)
NQ_=cr([(505,372),(507,412),(502,444),(488,470),(478,484),(484,498),(500,498),(515,506),(530,498),(546,498),(552,484),(542,470),(529,444),(524,412),(526,372)],True)
BO=cr([(515,530),(542,534),(566,552),(584,582),(590,616),(582,656),(556,694),(515,706),(474,694),(448,656),(440,616),(446,582),(464,552),(488,534)],True)
def cresta(z,P,w,h):
    C=cr(P,False,6);d=np.full(z.shape,1e9,np.float32)
    for x,y in C:d=np.minimum(d,(XX-x)**2+(YY-y)**2)
    return h*np.exp(-d/(w*w))
z=gonfia([VOLTO]+[T.giro() for T in TG.values()],BT)
z=z+gonfia([NQ_],BT)*1.25*sm(366,450,YY)+cresta(z,[(515,340),(515,400),(515,450)],11,8)
for m in(-1,1):
    X=lambda a:FX+m*a
    z=z+cresta(z,[(X(66),462),(X(104),454),(X(136),436)],15,16)-cresta(z,[(X(98),500),(X(102),545),(X(96),600)],15,14)+cresta(z,[(X(20),372),(X(56),352),(X(100),362)],16,12)-cresta(z,[(X(36),398),(X(82),396)],24,18)-cresta(z,[(X(94),520),(X(98),580),(X(86),640)],17,15)+cresta(z,[(X(72),520),(X(80),600),(X(66),668)],12,8)
    for a,b,h in((14,30,7),(44,74,8),(78,108,8)):z=z+cresta(z,[(X(a*.7),272),(X(a),304),(X(b*.95),336)],10,h)*(1-sm(318,352,YY))
z=z+cresta(z,[(500,706),(530,706)],16,7)
dst=np.hypot((XX-FX)/150,(YY-400)/170);kelp=np.where(YY<400,sm(.74,1.06,dst),sm(148,176,np.abs(XX-FX)));kelp=np.maximum(kelp*sm(300,330,np.abs(XX-FX)+np.where(YY<400,400,0)+np.where(YY>=400,170,0)),kelp*(YY<400))
PELLE=pelle_unica(z,BT,(PD,KE,lambda x,y:kelp))
F=PELLE
# incavi, colori freddi sotto la pelle
for x,y,a,b,c,o in((455,402,58,46,'#241a3c',.95),(575,400,58,46,'#1e1534',.97),(424,560,17,86,'#2c2344',.85),(606,560,20,86,'#1c1530',.92),(452,436,30,16,'#5a7a6a',.45),(580,470,18,30,'#4c6c60',.4),(515,430,26,30,'#f6f0f4',.35),(440,446,26,12,'#f8f0f4',.7),(586,446,24,11,'#e4dcec',.55),(515,300,60,26,'#f4eef0',.4)):F+=sf(x,y,a,b,c,o,1)
for P in([(398,470),(412,500),(404,532)],[(412,500),(426,512)],[(634,462),(620,494),(628,528)],[(470,300),(462,322),(470,340)]):F+=brush(P,4.6,.1,.8,'#5f7f78',.7)
# sopracciglia sottili da diva, disegnate a matita
for m,P in((-1,[(494,340),(470,340),(436,352),(404,376)]),(1,[(538,338),(562,336),(598,350),(630,376)])):F+=brush(P,9,.25,.6)+brush([(x,y-7) for x,y in P],3.4,.3,.5,'#fff8fa',.6)
F+=riga([(500,322),(505,344),(500,374)],7,.3,.6,PD[0])+riga([(531,320),(526,344),(530,374)],7,.3,.6,PD[0])+riga([(452,322),(478,316),(500,324)],6,.4,.3,PD[0],0,5)+riga([(532,322),(556,314),(582,320)],6,.3,.4,PD[0],0,5)
def occhio_d(x,y,m,seme,gx=0,gy=0,pal=0,cola=1):   # palpebra pesante, trucco sciolto, iride velata che guarda te
    R=random.Random(seme);q=lambda a,b:(x+m*a,y+b);A=cr([q(-40,6),q(-24,-15),q(0,-23),q(26,-16),q(44,-2),q(28,16),q(2,23),q(-22,19)],True);c=f'<path d="{path(A)}" fill="#e9e3cf"/>'+sf(x,y-17,44,9,'#6c6a80',.8,0)
    for i in range(13):a=R.uniform(-.7,3.9);p=(x+math.cos(a)*42,y+math.sin(a)*21);c+=brush([p,(x+math.cos(a+.2)*28,y+math.sin(a+.2)*12),(x+math.cos(a)*18,y+math.sin(a)*7)],3.4,.05,.9,'#a3302a',.85)
    X,Y=x-m*2+gx,y-1+gy;c+=f'<circle cx="{X}" cy="{Y}" r="13.5" fill="{INK}"/><circle cx="{X}" cy="{Y}" r="10.8" fill="#c4dccb"/>'
    for i in range(14):a=i/14*6.283;c+=brush([(X+math.cos(a)*10.5,Y+math.sin(a)*10.5),(X+math.cos(a)*5.5,Y+math.sin(a)*5.5)],2.4,.05,.8,'#4c8478' if i%2 else '#f4ffe8',.9)
    c+=f'<circle cx="{X}" cy="{Y}" r="2.9" fill="#0a0610"/><ellipse cx="{X+5}" cy="{Y-6}" rx="2.4" ry="3.2" fill="#ffffff"/>'
    su=[q(-42,8),q(-25,-15+pal),q(1,-22+pal),q(26,-15+pal),q(50,-2)];PA=cr(su)+cr([q(50,-2),q(34,-28),q(4,-37),q(-26,-29),q(-42,8)]);s=nero(A,9)+clip(A,c)+nero(PA,8)+clip(PA,volume(PA,('#7f9c94','#33505a','#100f24'),(x,y-22),(48,20),34,5,.48)+hatch([q(-30,-2),q(2,-15),q(34,-8)],[q(-26,-16),q(2,-30),q(30,-20)],12,3.6,0,lo=.4,hi=.9))
    s+=brush(su,11,.12,.25)+''.join(brush([q(a,b),q(a+c_*.5,b-7),q(a+c_,b-15)],5,.05,.85) for a,b,c_ in((20,-13,8),(32,-9,13),(44,-6,17)))
    s+=brush([q(-40,8),q(-22,19),q(2,24),q(28,17),q(46,0)],9,.2,.2)
    s+=riga([q(-36,20),q(-8,33),q(24,29),q(44,12)],7,.3,.5,PD[0],0,5)
    for a,l,w in((-26,40,6),(-10,92,9),(4,58,6),(16,120,10),(30,70,7)):l*=cola;P=[q(a,14),q(a-2,14+l*.4),q(a+3,14+l*.75),q(a+1,14+l)];s+=brush(P,w,.05,.6,'#171024',.9,mn=.3)+(brush([(x_-2,y_) for x_,y_ in P[1:]],2.2,.2,.6,'#8f84a8',.8) if w>8 else '')   # il trucco cola
    return s
OC=occhio_d(455,400,-1,2)+occhio_d(575,398,1,5)
# pieghe della bocca spalancata: la mandibola e' scesa troppo
for m in(-1,1):
    q=lambda a,b:(FX+m*a,b);lu=PD[0] if m<0 else '#cfc6dc'
    F+=riga([q(38,492),q(62,520),q(84,566),q(90,622),q(78,672)],9,.25,.45,lu,-4,-1)+riga([q(112,488),q(97,524),q(96,570),q(103,632)],8,.35,.6,lu,-4,-1)+riga([q(58,470),q(80,482),q(92,508),q(94,540)],8,.3,.6,lu,-3,-3)
F+=hatch([(664,404),(668,440),(654,476),(632,512),(623,560),(626,628),(604,700),(554,740)],[(620,404),(622,436),(612,466),(598,506),(596,560),(602,620),(580,672),(546,712)],40,6.5,.05,lo=.4,hi=1)+hatch([(368,404),(362,440),(376,476),(398,512),(407,560),(404,628),(428,700)],[(398,408),(396,438),(406,466),(424,504),(430,556),(426,620),(448,676)],24,5.5,-.05,lo=.35,hi=1)
for m,l,n_ in((-1,'#f0ece4',6),(1,'#c8bed4',8)):   # solchi delle guance e zampe di gallina
    for i in range(n_):y=486+i*13;F+=brush([(FX+m*(120-i*3.2),y),(FX+m*(108-i*2),y+9),(FX+m*(94-i*.6),y+12)],6-i*.25,.1,.7)
    for a,b in((-10,-14),(-2,2),(8,16)):F+=riga([(FX+m*108,400+a),(FX+m*120,400+a+b*.5),(FX+m*132,400+a+b)],5,.15,.6,l,0,-4)
for y,a,b,c in((300,-46,40,5),(284,-34,30,5)):F+=riga([(FX+a,y+8),(FX+a*.4,y),(FX+b*.3,y+3),(FX+b,y+9)],c,.35,.4,PD[0],0,5)
F+=hatch([(420,372),(440,360),(470,352)],[(432,392),(448,380),(474,372)],8,4.4,0,lo=.4,hi=1)+hatch([(560,350),(592,360),(616,376)],[(556,372),(584,382),(604,394)],9,4.8,0,lo=.4,hi=1)+hatch([(418,424),(436,440),(462,446)],[(428,442),(444,456),(466,462)],9,4.4,0,lo=.4,hi=1)+hatch([(566,446),(594,440),(614,424)],[(562,462),(588,458),(606,444)],10,4.8,0,lo=.4,hi=1)
F+=riga([(486,708),(515,702),(546,708)],6,.3,.4,PD[0],0,5)
# naso: gia' in rilievo, qui solo narici e il lato in ombra
nd=brush([(504,404),(503,440),(490,468),(479,482),(483,496),(498,499),(515,507)],7,.55,.1)+brush([(526,404),(528,440),(541,468),(552,482),(548,497),(531,499),(515,507)],8,.45,.1)+sf(497,494,7,4,'#0b0610',1,0)+sf(534,494,8,4,'#0b0610',1,0)+hatch([(526,410),(529,444),(542,470),(550,486)],[(516,414),(517,446),(524,472),(530,488)],14,4.6,.05,lo=.4,hi=1)
# bocca
LQ=cr([(515,524),(529,516),(552,522),(580,548),(595,582),(599,618),(590,662),(562,704),(515,718),(468,704),(440,662),(431,618),(435,582),(450,548),(478,522),(501,516)],True)
lab=nero(LQ,8)+clip(LQ,volume(LQ,LA,(515,616),(88,108),60,6,.42,.46)+''.join(brush([(515+math.cos(a)*71,617+math.sin(a)*86),(515+math.cos(a)*85,617+math.sin(a)*101)],4.4,.2,.6,INK if i%3 else LA[0],.8) for i,a in enumerate(np.arange(0,6.28,.17)))+brush([(464,542),(494,524),(515,530),(536,524),(562,538)],4,.3,.3,'#d88a9a',.8)+brush([(474,696),(515,711),(552,698)],5,.4,.4,'#c87a8c',.8))
bo=f'<path d="{path(BO)}" fill="#14060f"/>'+sf(515,634,50,52,'#4a1630',.95,1)+sf(515,620,26,36,'#d8c84c',.8,1)+sf(515,622,13,22,'#fbf6a0',.9,1)
LG=cr([(466,680),(484,660),(515,654),(548,660),(566,678),(552,712),(515,718),(478,712)],True);bo+=nero(LG,8)+clip(LG,volume(LG,('#d8788a','#8a3450','#34101f'),(515,684),(52,34),40,6,.48)+riga([(515,660),(513,678),(516,700)],6,.2,.4,'#f0a8b0')+dots(515,674,40,10,26,1,2.2,'#f4b8c0',.8))
def denti(L,g,h0,dy):   # denti da persona, consumati e storti
    s=''
    for x,y,w,h,r in L:Q=cr([(x-w/2,y),(x+w/2,y),(x+w*.46+r,y+h*.7),(x+w*.26+r,y+h),(x-w*.28+r,y+h),(x-w*.48+r,y+h*.7)],True,6);s+=nero(Q,7)+clip(Q,volume(Q,('#fbf2ce','#cdbb8c','#5a4450'),(x,y+h*.4),(w*.7,abs(h)*.8),16,4,.5)+brush([(x+w*.18,y+h*.1),(x+w*.12+r,y+h*.8)],2.4,.2,.6))
    return s
bo+=denti([(470,574,12,18,3),(484,560,13,20,2),(500,554,14,22,0),(516,553,14,21,0),(532,555,14,23,0),(548,562,13,19,-2),(562,576,12,16,-3)],0,0,0).replace('#fbf2ce','#a89a80')+sf(515,556,62,10,'#14060f',.5,0)+denti([(458,678,14,-20,2),(470,692,16,-26,1),(486,701,17,-24,1),(503,706,18,-29,0),(521,706,18,-23,-1),(538,702,17,-28,0),(554,694,16,-22,-1),(569,680,14,-20,-2)],0,0,0)+denti([(453,572,13,20,2),(465,554,16,27,1),(481,540,18,31,0),(500,532,20,36,1),(521,531,20,31,-1),(541,535,18,37,1),(558,548,16,27,-1),(572,564,14,20,-2)],0,0,0)
ug=brush([(515,552),(513,574),(515,592)],12,.02,.1,mn=.8)+brush([(515,552),(513,574),(515,592)],5,.02,.1,'#c25a72',mn=.8)+corista(515,610,3,.62,3,0)   # l'ugola canta con lei
bocca=lab+nero(BO,7)+clip(BO,bo.replace('@','')+'')
bocca=lab+nero(BO,7)+clip(BO,bo)+clip(BO,ug)+brush(BO+[BO[0]],6,.02,.02,mn=.7)
for m,L in((-1,((8,560,668,8),(20,582,650,6),(1,596,640,5))),(1,((7,556,664,7),(18,574,656,8),(2,600,646,5)))):   # la guancia si e' strappata: restano i fili
    for d,a,b,w in L:x=FX+m*(72-d);bocca+=brush([(x-m*3,a),(x+m*4,(a+b)/2),(x-m*2,b)],w+7,.02,.02,mn=1.25)+brush([(x-m*3,a),(x+m*4,(a+b)/2),(x-m*2,b)],w,.02,.02,PD[1] if m<0 else mix(PD[1],PD[2],.3),mn=1.5)+brush([(x-m*3-2,a+4),(x+m*4-2,(a+b)/2),(x-m*2-2,b-4)],2,.2,.2,PD[0],.9)
bocca+=clip(VOLTO,brush([(474,708),(466,718),(464,734)],6,.1,.8,LA[1],.6)+brush([(558,702),(568,712),(571,726)],7,.1,.8,LA[1],.55))
# pieghe dalla fronte dentro ai gambi
pie=''
for k in TG:
    T=TG[k];sx=k[0]=='L';lu='#f4f2d0'
    for j,(a,b,e) in enumerate(((.30,.24,.60),(.66,.02,.46)) if k!='C' else ((.34,.05,.62),(.70,.0,.4))):pie+=riga(T.r(a,b*.7,e,12,.02),7.5 if j else 6,.45,.55,lu,-3,-2)
    pie+=T.tratti(int(sum(math.dist(p,q) for p,q in zip(GAMBI[k][0],GAMBI[k][0][1:]))/11),5.5,.3,.85,.16,1)
L3_=nero(TG['L3'].giro(),13)+clip(TG['L3'].giro(),PELLE);SOPRA=[(0,0),(1200,0),(1200,700),(0,700)]
testa=''.join(nero(T.giro(),13) for T in TG.values())+nero(VOLTO,16)+clip(VOLTO,'')+''.join(clip(T.giro(),PELLE) for T in TG.values())+clip(VOLTO,F)+''.join(clip(T.giro(),PELLE) for T in ())+pie+clip(VOLTO,nd)+bocca+OC
# ═══ BUSTO e braccia ═══
BU=cr([(466,650),(466,724),(436,752),(378,764),(342,792),(346,880),(688,880),(692,792),(654,764),(596,752),(566,724),(566,650)],True,8)
BS=Tubo([(384,798),(322,782),(262,750),(228,694),(206,634),(194,584)],(80,68,58,48,38,34),seme=1);BD=Tubo([(650,800),(724,802),(800,792),(846,748),(846,694),(826,646)],(80,68,58,48,40,40),seme=2)
MD=cr([(174,600),(162,562),(150,526),(166,502),(196,496),(222,508),(226,546),(212,596)],True,7)
DT=[Tubo(P,W,seme=i) for i,(P,W) in enumerate((([(210,522),(224,476),(231,440),(223,406)],(31,27,24,19)),([(192,518),(197,460),(200,418),(191,380)],(31,27,24,19)),([(172,520),(166,468),(161,430),(147,398)],(30,26,23,18)),([(160,536),(136,498),(119,474),(97,458)],(27,23,20,16)),([(212,568),(240,546),(261,518),(267,490)],(32,28,25,20))))]
def punta(T):   # polpastrello tondo e unghia che ci nasce sopra
    a,b=T.p(.86,.5),T.p(1,.5);L=math.dist(a,b) or 1;f=((b[0]-a[0])/L,(b[1]-a[1])/L);R_=math.dist(T.p(1,0),T.p(1,1))*.5;e=lambda k,h:(b[0]+f[0]*k-f[1]*h,b[1]+f[1]*k+f[0]*h);l0=1 if (T.p(.5,0)[0]-T.p(.5,.5)[0])*-f[1]+(T.p(.5,0)[1]-T.p(.5,.5)[1])*f[0]>0 else -1
    G=cr([T.p(t,0) for t in(0,.25,.5,.72,.88)]+[e(R_*.30,l0*R_*.86),e(R_*.80,l0*R_*.46),e(R_*.95,0),e(R_*.80,-l0*R_*.46),e(R_*.30,-l0*R_*.86)]+[T.p(t,1) for t in(.88,.72,.5,.25,0)],True,6)
    U=cr([e(-R_*.6,-R_*.42),e(R_*.4,-R_*.60),e(R_*1.5,-R_*.36),e(R_*2.6,R_*.05),e(R_*1.5,R_*.38),e(R_*.4,R_*.60),e(-R_*.6,R_*.44),e(-R_*.9,0)],True,6)
    un=nero(U,6)+clip(U,volume(U,('#e08aa0','#7c2a4c','#2a0c22'),e(R_*.3,0),(R_*2,R_*.8),16,4,.48)+brush([e(-R_*.5,-R_*.2),e(R_*.6,-R_*.28),e(R_*1.8,-R_*.05)],R_*.26,.2,.6,'#f4b8c4',.9))
    return G,un
DG=[punta(T) for T in DT]
BB=(60,340,860,900);zb=gonfia([BU,BS.giro(),BD.giro(),MD,cr([(706,560),(740,530),(790,540),(836,590),(846,650),(800,690),(760,690)],True,6)]+[g for g,_ in DG],BB);Yb,Xb=np.mgrid[BB[1]:BB[3],BB[0]:BB[2]].astype(np.float32)
def cb(P,w,h):
    d=np.full(zb.shape,1e9,np.float32)
    for x,y in cr(P,False,6):d=np.minimum(d,(Xb-x)**2+(Yb-y)**2)
    return h*np.exp(-d/(w*w))
zb=zb+cb([(496,700),(500,740),(510,766)],9,10)+cb([(536,700),(532,740),(522,766)],9,10)+cb([(388,770),(450,772),(504,780)],10,9)+cb([(642,770),(582,772),(528,780)],10,9)-cb([(516,730),(516,772)],8,8)
CARNE=pelle_unica(zb,BB,(PD,PD,lambda x,y:0*x))
u=(-.42,-.907);n=(.907,-.42);C_=(752,632);q=lambda a,b:(C_[0]+u[0]*a+n[0]*b,C_[1]+u[1]*a+n[1]*b)
DP=cr([q(-58,40),q(-52,74),q(-24,84),q(16,78),q(46,58),q(54,34),q(48,14),q(0,10),q(-46,14)],True,7)
bd=''.join(nero(q,15) for q in[BU,BS.giro(),BD.giro(),MD,DP]+[g for g,_ in DG]);corpo=CARNE
bu=sf(516,724,96,30,'#1c1434',.9,1)+hatch([(470,700),(466,724),(440,750),(380,764)],[(496,704),(492,734),(470,764),(404,784)],14,5.5,-.05,lo=.3,hi=.9)+hatch([(566,700),(566,724),(594,752),(654,764),(690,792)],[(540,704),(540,738),(562,772),(630,790),(664,808)],20,6.5,.05,lo=.4,hi=1)+riga([(492,712),(498,748),(510,772)],7,.4,.4,PD[0])+riga([(542,712),(536,748),(524,772)],7,.4,.4,PD[0])+riga([(392,776),(450,778),(500,786)],6.5,.4,.4,PD[0],0,-6)+riga([(638,776),(582,778),(532,786)],6.5,.4,.4,PD[0],0,-6)
for i in range(3):bu+=riga([(474,700+i*13),(484,706+i*13),(486,716+i*12)],6,.2,.5,'#d8708a',-3,0)+riga([(560,700+i*13),(550,706+i*13),(548,716+i*12)],6,.2,.5,'#b85a78',3,0)   # branchie sul collo
br=BS.tratti(26,6,.3,.85,.15,.98)+BD.tratti(30,6.5,.35,.95,.1,.98)+riga(BS.r(.34,.5,.95,8,.03),4.6,.4,.6,PD[0])+riga(BD.r(.36,.5,.95,8,.03),4.6,.4,.6,PD[0])+brush([BS.p(.50,.12),BS.p(.53,.4),BS.p(.52,.62)],6,.2,.7)+brush([BD.p(.52,.2),BD.p(.55,.5),BD.p(.52,.75)],6,.2,.7)
for P in([BS.p(.55,.6),BS.p(.68,.5),BS.p(.8,.62),BS.p(.94,.5)],[BD.p(.55,.45),BD.p(.7,.6),BD.p(.86,.5)]):br+=brush(P,4,.1,.7,'#5f7f78',.7)
for T in DT:   # nocche e unghie
    for t in(.40,.70):x,y=T.p(t,.5);br+=''.join(brush([T.p(t+d+.01,.16),T.p(t+d-.01,.5),T.p(t+d+.01,.80)],3.4,.35,.35) for d in(-.02,.02))
    br+=T.tratti(11,4.4,.3,.8,.05,.95)
br+=riga([(206,566),(190,560),(178,538)],5.5,.3,.6,PD[0])+riga([(176,520),(190,528),(208,522)],5,.3,.5,PD[0])+hatch([(224,520),(226,548),(212,592)],[(206,522),(208,548),(198,588)],10,4.6,.05,lo=.4,hi=1)
UN=('#3a1430','#d0708a')
# abito
AB=cr([(328,808),(372,798),(440,804),(516,810),(592,804),(660,797),(704,806),(712,890),(326,890)],True,8);abito=nero(AB,12)+clip(AB,volume(AB,PR,(516,850),(200,80),70,8,.36)+''.join(riga([(x,804),(x+d,830),(x+d*1.6,870)],6,.2,.4,PR[0]) for x,d in((370,-6),(410,4),(450,-3),(560,5),(604,-4),(650,6)))+brush([(338,812),(374,804),(440,810),(516,816),(592,810),(660,803),(698,811)],4,.1,.1,PR[0],.9))
# collana: occhi di pesce, piccoli
co=''
for i in range(9):
    t=(i/8-.5)*2;x=516+t*80;y=793-t*t*40;r=9.4-abs(t)*2;co+=f'<circle cx="{x+2:.0f}" cy="{y+4:.0f}" r="{r+3:.1f}" fill="#0a0610" opacity=".6"/><circle cx="{x:.0f}" cy="{y:.0f}" r="{r+2.6:.1f}" fill="{INK}"/><circle cx="{x:.0f}" cy="{y:.0f}" r="{r:.1f}" fill="#efe8cc"/><circle cx="{x+1:.1f}" cy="{y+.5:.1f}" r="{r*.62:.1f}" fill="#c89a3c"/><circle cx="{x+1:.1f}" cy="{y+.5:.1f}" r="{r*.34:.1f}" fill="#0a0610"/><circle cx="{x-r*.3:.1f}" cy="{y-r*.35:.1f}" r="{r*.24:.1f}" fill="#fff"/>'
diva=bd+clip(BU,corpo+bu)+''.join(clip(q,corpo) for q in[BS.giro(),BD.giro(),MD,DP]+[g for g,_ in DG])+br+''.join(u_ for _,u_ in DG)+abito+co
# ═══ DOCCINO ═══
HD=Tubo([(796,740),(780,694),(752,632),(716,560)],(20,22,25,17),seme=8)
tubo_f=Tubo([(794,734),(808,770),(790,800),(760,826)],(17,17,17,17),seme=9)
flex=nero(tubo_f.giro(),11)+clip(tubo_f.giro(),tubo_f.pelle(CR_,30,6)+''.join(brush([tubo_f.p(t,0),tubo_f.p(t+.012,.5),tubo_f.p(t,1)],3.4,.05,.05) for t in[i/22 for i in range(23)]))
def soffione(x,y,g,k):   # la rosetta di profilo, coi buchi verso la bocca
    Q=cr([(-30,-40),(-22,-46),(-8,-34),(10,-16),(20,-9),(20,9),(10,16),(-8,34),(-22,46),(-30,40)],True,6);E=cerchio(-28,0,11,45,26);s=nero(Q,12)+clip(Q,volume(Q,CR_,(-8,0),(30,46),40,6,.48)+hatch([(18,10),(-8,34),(-24,46)],[(8,2),(-14,16),(-26,26)],9,4.4,.05,lo=.5,hi=1))+nero(E,10)+clip(E,volume(E,('#dfe8d8','#7f8f90','#2a3040'),(-28,0),(11,45),30,4,.5)+''.join(f'<ellipse cx="{-28+a}" cy="{b}" rx="2" ry="3.2" fill="{INK}"/>' for a,b in((0,-32),(-4,-20),(4,-20),(0,-9),(-5,2),(5,2),(0,13),(-4,23),(4,23),(0,34))))
    return f'<g transform="translate({x} {y}) rotate({g}) scale({k})">{s}</g>'
def ditone(P,W,un=1,seme=1,tr=9):   # nocca tonda da una parte, polpastrello con l'unghia dall'altra
    T=Tubo(P,W,seme=seme);a,b=T.p(0,.5),T.p(.12,.5);c,d=T.p(.88,.5),T.p(1,.5);v=lambda p,q_:((q_[0]-p[0])/(math.dist(p,q_) or 1),(q_[1]-p[1])/(math.dist(p,q_) or 1));i_=v(b,a);f_=v(c,d);r0=math.dist(T.p(0,0),T.p(0,1))*.42;r1=math.dist(T.p(1,0),T.p(1,1))*.5
    Q=cr([T.p(.06,0),T.p(.3,0),T.p(.62,0),T.p(.92,0),(d[0]+f_[0]*r1,d[1]+f_[1]*r1),T.p(.92,1),T.p(.62,1),T.p(.3,1),T.p(.06,1),(a[0]+i_[0]*r0,a[1]+i_[1]*r0)],True,8);m=T.p(.5,.5);L=math.dist(a,d);g=math.atan2(d[1]-a[1],d[0]-a[0])
    c_=T.pelle(PD,18,8);c_=f'<path d="{path(Q)}" fill="{PD[1]}"/>'+Tubo([(a[0]+i_[0]*r0,a[1]+i_[1]*r0)]+list(P)+[(d[0]+f_[0]*r1,d[1]+f_[1]*r1)],[W[0]]+list(W)+[W[-1]],seme=seme).pelle(PD,22,8)
    c_+=T.tratti(tr,4.6,.3,.8,.02,.98)+sf(*T.p(.10,.36),W[0]*.34,W[0]*.24,'#fffaf0',.7,0)+''.join(brush([T.p(t+.02,.18),T.p(t-.02,.5),T.p(t+.02,.80)],3.6,.35,.35) for t in(.20,.27,.60))+sf(d[0]+f_[0]*r1,d[1]+f_[1]*r1,r1*.9,r1*.9,PD[2],.45,0)
    s=nero(Q,10)+clip(Q,c_)
    if un:
        e=lambda k,h:(d[0]+f_[0]*k-f_[1]*h,d[1]+f_[1]*k+f_[0]*h);U=cr([e(-r1*.7,-r1*.5),e(r1*.5,-r1*.66),e(r1*1.7,-r1*.2),e(r1*2.1,r1*.1),e(r1*1.5,r1*.4),e(r1*.4,r1*.62),e(-r1*.7,r1*.5),e(-r1*1.0,0)],True,6);s+=nero(U,6)+clip(U,f'<path d="{path(U)}" fill="{UN[0]}"/>'+brush([e(-r1*.7,-r1*.2),e(r1*.5,-r1*.3),e(r1*1.6,-r1*.05)],r1*.5,.2,.6,UN[1],.95))
    return s
pugno_d=''
dita=''.join(ditone([q(a,-l),q(a+3,-l*.2),q(a-1,20),q(a-5,r_)],(28,29,26,19),1,20+i) for i,(a,l,r_) in enumerate(((-38,24,32),(-13,29,38),(12,30,40),(37,26,36))))
pollice=ditone([q(18,74),q(48,62),q(70,36),q(76,8)],(34,33,28,19),1,31,8)
doccia=nero(HD.giro(),12)+clip(HD.giro(),HD.pelle(CR_,24,7)+HD.tratti(12,4.6,.4,.9)+''.join(brush([HD.p(t,0),HD.p(t,.5),HD.p(t,1)],6,.05,.05) for t in(.86,)))+soffione(698,536,38,1.12)+dita+pollice
# ═══ L'ULTIMO AMMIRATORE: si e' tuffato di testa ═══
def gamba(P,W,pal,righe=None,seme=1):
    T=Tubo(P,W,seme=seme);c=T.pelle(pal,34,8)
    if righe:
        for i in range(9):
            t=i/8.6;Q=[T.p(t,0),T.p(t+.012,.5),T.p(t,1),T.p(t+.058,1),T.p(t+.07,.5),T.p(t+.058,0)];c+=f'<path d="{path(Q)}" fill="{righe}" opacity=".72"/>'
    return T,nero(T.giro(),13)+clip(T.giro(),c+T.tratti(18,6,.35,.95))
TS=('#b8a884','#6a5a4c','#201624');CZ=('#f0e6cc','#b0a08c','#3a2c40');CU=('#b07a50','#5c3626','#190c14')
def pantalone(x,y0,y1,w,seme):   # il calzone scivola verso il ginocchio e fa le grinze
    Q=cr([(x-w*.62,y0+12),(x-w*.66,y0-4),(x-w*.30,y0+2),(x,y0-6),(x+w*.34,y0+4),(x+w*.68,y0-3),(x+w*.64,y0+16),(x+w*.72,(y0+y1)/2),(x+w*.70,y1+30),(x-w*.72,y1+30),(x-w*.70,(y0+y1)/2)],True,7);R=random.Random(seme);c=volume(Q,TS,(x,(y0+y1)/2),(w*.8,(y1-y0)*.75),44,7,.46)
    for i in range(3):a=y0+16+i*(y1-y0)*.26;c+=riga([(x-w*.66,a+R.uniform(-4,6)),(x-w*.1,a+R.uniform(8,16)),(x+w*.5,a+R.uniform(-2,8))],7,.2,.6,TS[0],0,-6)
    for d in(-.34,0,.34):c+=brush([(x+d*w,y0),(x+d*w*1.15,(y0+y1)/2),(x+d*w*1.1,y1+20)],3,.1,.1,'#3c2c34',.7)
    return nero(Q,13)+clip(Q,c+hatch([(x+w*.72,y0+10),(x+w*.74,y1+10)],[(x+w*.22,y0+14),(x+w*.24,y1+10)],16,6,.05,lo=.4,hi=1)+brush([(x-w*.64,y0+14),(x,y0+10),(x+w*.66,y0+18)],4.5,.1,.1))
TA,ga=gamba([(914,770),(906,680),(902,622),(904,588)],(48,44,40,42),CZ,'#7a2c4a',3);TB_,gb=gamba([(992,770),(1010,690),(1002,640),(992,606)],(46,42,38,38),CZ,'#2f6a66',4)
def scarpa():   # suola in su, tacco consumato, un buco
    Q=cr([(880,604),(876,574),(866,548),(864,520),(878,508),(910,512),(936,506),(972,500),(1004,506),(1016,524),(1006,546),(976,556),(948,566),(932,584),(930,606),(906,612)],True,8);S_=cr([(862,520),(862,500),(884,494),(910,500),(914,508),(940,500),(976,490),(1010,494),(1022,508),(1018,520),(1004,512),(972,508),(938,514),(910,519),(880,516)],True,7)
    s=nero(Q,14)+clip(Q,volume(Q,CU,(926,546),(84,56),50,7,.46)+hatch([(1010,530),(976,554),(946,568),(932,600)],[(984,520),(956,536),(926,548),(912,590)],18,5.5,.05,lo=.4,hi=1)+riga([(876,574),(904,580),(934,578)],6,.2,.3,CU[0])+''.join(brush([(898+i*11,552-i*5),(910+i*11,560-i*5)],4.6,.1,.1,'#e8dcc0',.95) for i in range(4))+riga([(972,508),(964,530),(972,552)],5.5,.2,.5,CU[0]))
    return s+nero(S_,12)+clip(S_,volume(S_,('#9a8a80','#4a3a3c','#160c14'),(940,506),(84,16),44,4,.5))+brush([(948,499),(962,495),(974,497)],8,.3,.3)
def piede():   # l'altra scarpa e' sparita: calzino bucato, alluce fuori
    Q=cr([(970,630),(968,600),(960,574),(962,552),(980,540),(1010,538),(1040,532),(1064,532),(1078,542),(1076,562),(1056,576),(1026,588),(1012,604),(1014,632),(992,640)],True,8)
    AL=cr([(1046,540),(1060,522),(1082,512),(1104,514),(1118,528),(1116,546),(1098,558),(1074,562),(1052,564)],True,8);s=nero(AL,13)+clip(AL,volume(AL,PD,(1084,536),(42,27),44,8,.48)+hatch([(1112,550),(1090,560),(1064,564)],[(1106,536),(1086,546),(1060,552)],8,4.4,0,lo=.4,hi=1)+riga([(1072,520),(1078,534),(1074,550)],5,.2,.4,PD[0],-4,0))
    UA=cr([(1096,512),(1112,514),(1122,526),(1118,538),(1106,534),(1096,524)],True,6);s+=nero(UA,7)+clip(UA,volume(UA,('#f2e6c4','#b09a72','#4a3440'),(1108,524),(16,14),16,4,.5)+brush([(1100,518),(1110,530)],2.4,.2,.6))
    c=volume(Q,CZ,(1016,566),(66,44),54,8,.46);tl=(972,606)
    for g0 in(196,222,250,276,300,322):   # le righe girano attorno al calcagno e arrivano in punta
        a=math.radians(g0);b=math.radians(g0+13);o=(1006,622);f=lambda r,t:(o[0]+math.cos(t)*r,o[1]+math.sin(t)*r);Z=cr([f(14,a),f(60,a),f(120,a),f(120,b),f(60,b),f(14,b)],True,5);c+=f'<path d="{path(Z)}" fill="#2f6a66" opacity=".78"/>'
    c+=hatch([(1078,560),(1056,578),(1026,590),(1012,606),(1014,632)],[(1062,548),(1040,564),(1008,572),(996,590),(998,622)],18,5.6,.05,lo=.4,hi=1)+riga([(964,572),(978,584),(980,604)],5.5,.3,.5,CZ[0])+brush([(1000,556),(1010,562),(1016,558)],4,.2,.3)
    BU_=cr([(1052,531),(1063,536),(1068,548),(1064,560),(1054,572),(1048,566),(1056,556),(1056,544),(1046,538)],True,5)
    s+=nero(Q,13)+clip(Q,c)+nero(BU_,5)+f'<path d="{path(BU_)}" fill="{CZ[1]}"/>'+''.join(brush([(x,y),(x+7,y+d)],3.4,.1,.8,CZ[0],.95) for x,y,d in((1062,536,-3),(1067,547,1),(1065,558,4)))
    return s
def spira(T,t,k=1):   # un giro di alga attorno alla caviglia
    a,b=T.p(t,0),T.p(t,1);w=math.dist(a,b);x,y=(a[0]+b[0])/2,(a[1]+b[1])/2;return tubo([(x-w*.68,y-14),(x-w*.40,y+4),(x,y+12),(x+w*.42,y+2),(x+w*.70,y-20)],(12,22,25,22,10),KE,11,int(t*50),9,4.2)
sposta=lambda s,x,y:f'<g transform="translate({x} {y})">{s}</g>'
gambe=base(sposta(gb+pantalone(1000,716,800,48,2)+piede(),26,54),1026,800,42,8)+base(sposta(ga+pantalone(910,704,802,52,3)+scarpa(),24,0),935,808,48,9)
cattura=base(sposta(fronda([(858,816),(846,760),(862,706),(884,664),(886,628)],22,61,0,0,.9),22,0),878,810,14,5)+sposta(spira(TA,.60)+spira(TA,.80)+fronda([(874,626),(846,640),(836,676),(850,712),(838,744)],24,62,0,1),24,0)
# ═══ capelli liberi ═══
def lungo(T,t,m,L,gx=0,gy=34,a=40):
    p=T.p(t,.5);u=T.p(min(1,t+.02),.5);v=T.p(t-.02,.5);d=math.atan2(u[1]-v[1],u[0]-v[0])+math.radians(m*a);e=T.p(t,0 if m<0 else 1);k=lambda s,c:(e[0]+math.cos(d)*L*s+gx*c,e[1]+math.sin(d)*L*s+gy*c);s_=m*L*.13;nx,ny=-math.sin(d)*s_,math.cos(d)*s_;W_=lambda P,h:(P[0]+nx*h,P[1]+ny*h);return [e,W_(k(.24,.02),.8),W_(k(.48,.2),-.5),W_(k(.72,.6),-1.1),W_(k(.92,1.1),.1),k(1.08,1.7)]
dietro='';fro='';sd=100
for k,L in(('L2',((.40,-1,120),(.52,1,130),(.66,-1,110),(.78,1,120),(.90,-1,56))),('L1',((.42,1,64),(.55,1,130),(.70,-1,66),(.80,1,100),(.90,-1,60))),('R1',((.40,1,120),(.54,-1,70),(.68,1,130),(.82,-1,60),(.92,1,80))),('R2',((.40,1,130),(.54,-1,120),(.68,1,130),(.82,-1,90),(.92,1,90))),('R3',((.48,1,120),(.62,-1,120),(.78,1,110),(.90,-1,80))),('L3',((.30,1,110),(.42,1,120),(.52,-1,90),(.62,1,100),(.74,1,80))),('C',((.52,-1,70),(.62,1,74),(.86,-1,50),(.94,1,44)))):
    for t,m,l in L:
        sd+=1;P=lungo(TG[k],t,m,l*1.35);(dq:=fronda(P,29,sd,.22 if sd%2 else .06));dietro+=dq
# dietro la testa, un fondo scuro di fronde
fondo=''.join(fronda([(FX+math.cos(a)*90,370+math.sin(a)*110),(FX+math.cos(a)*190,370+math.sin(a)*190),(FX+math.cos(a+.10)*262,376+math.sin(a+.10)*250),(FX+math.cos(a+.05)*318,392+math.sin(a+.05)*284)],46,200+i,.52,0) for i,a in enumerate([math.radians(g) for g in(172,196,216,236,254,272,290,308,328,350,12)]))
def fine(k,sc,seme):T=TG[k];a,b=T.p(.94,.5),T.p(1,.5);g=math.degrees(math.atan2(-(b[0]-a[0]),b[1]-a[1]));r=math.radians(g);return corista(b[0]-math.sin(r)*46*sc,b[1]+math.cos(r)*46*sc,g,sc,seme)
cr_=fine('L2',.98,1)+fine('L1',.90,2)+fine('R1',.90,4)+fine('R2',.98,5)+fine('R3',.92,6)
# ciocche che scavalcano l'orlo e arrivano al molo
fuori=fronda([(250,800),(222,806),(204,838),(212,900),(198,968),(214,1040)],40,71,.0,0,.5)+fronda([(212,792),(176,802),(152,838),(148,900),(128,960),(136,1020)],36,72,.06,0,.5)+fronda([(690,824),(696,846),(712,880),(700,922),(720,962)],28,73,0,1,.45)
bolle=''.join(f'<circle cx="{x}" cy="{y}" r="{r+3.4}" fill="{INK}"/><circle cx="{x}" cy="{y}" r="{r}" fill="{AC[1]}"/><circle cx="{x}" cy="{y}" r="{r*.72}" fill="{mix(AC[1],AC[2],.45)}"/>'+brush([(x-r*.6,y-r*.1),(x-r*.4,y-r*.55),(x,y-r*.68)],r*.3,.2,.3,'#f4ffe8') for x,y,r in((742,806,11),(766,814,7),(296,816,9),(318,808,6),(640,820,8)))
acqua=onda(516,816,206,12)
tutto=zampe_d+dentro_v+rotolo(180,360)+fondo+dietro+base(diva,516,826,214,6)+gambe+flex.replace('§','')+pugno_d+testa+cr_+doccia+cattura+bolle+nero(VQ,20)
corpo_v=clip(VQ,v)
tutto=zampe_d+dentro_v+rotolo(180,360)+fondo+dietro+base(L3_+clip(TG['L3'].giro(),TG['L3'].tratti(40,5.5,.3,.85,.16,1)),297,800,15,5)+base(diva,516,826,214,6)+gambe+base(flex,782,806,15,4)+clip(SOPRA,testa)+clip([(330,600),(700,600),(700,760),(330,760)],testa)+cr_+doccia+cattura+bolle
davanti=clip([(0,VY)]+el(VX,VY,RX,RY,180,0,40)+[(1200,VY),(1200,1200),(0,1200)],nero(VQ,20)+corpo_v)+rotolo(0,180)+zampe+fuori
if FASE<4:exec(compile(open('alga_giovane.py').read(),'alga_giovane.py','exec'))
FI2=f'<filter id="al" x="-5%" y="-5%" width="110%" height="110%" color-interpolation-filters="sRGB"><feGaussianBlur in="SourceAlpha" stdDeviation="6" result="a"/><feComponentTransfer in="a" result="i"><feFuncA type="linear" slope="16" intercept="-2.6"/></feComponentTransfer><feFlood flood-color="{INK}"/><feComposite in2="i" operator="in" result="ne"/><feMerge><feMergeNode in="ne"/><feMergeNode in="SourceGraphic"/></feMerge></filter>'
open(f'strati/alga{"" if FASE==4 else f"-{FASE}"}.svg','w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 1200" width="1200" height="1200"><defs>{DEF}{FI2}</defs><g transform="translate(52 52) scale(.94)" filter="url(#al)">{tutto+davanti}</g></svg>')
