# Cactus Elettrico: alieno magro e storto che ha preso troppe scosse, spine di rame, fiore-lampadina; sta in una vecchia batteria d'auto
from china import *
from china import occhio
from pezzi import *
FASE=globals().get('FASE',4)   # 0 pallina spenta, 1 dorme dritto, 2 prima scossa, 3 sotto tensione, 4 maturo con la lampadina accesa (vedi elettrico_fasi.py)
S0=(.56,.66,.8,.92,1)[FASE];TT=(0,.06,.34,.78,1)[FASE]   # grandezza e quanto e' storto
FX=0 if FASE==4 else (608-42*TT)-566;LX=0 if FASE==4 else (608+32*TT)-640
random.seed(41)
GA=('#d8dc78','#93a040','#4a5a30');OM='#2e2340';RM=('#ffd9a6','#de8a4a','#6e3823');VI=('#cfa6cc','#96649e','#4a2b58')
def ovale(x,y,rx,ry,n=20):return [(x+math.cos(k/n*6.283)*rx,y+math.sin(k/n*6.283)*ry) for k in range(n)]
# ── corpo: u da sinistra a destra, v dall'alto alla terra; storto come chi si e' irrigidito di colpo ──
AX=cr([(-.02,640),(.0,640),(.12,632),(.28,592),(.45,566),(.62,572),(.8,602),(.92,612),(1.02,608)],False,12)
LA=cr([(-.02,10),(.0,26),(.03,64),(.08,100),(.17,126),(.3,142),(.46,150),(.6,143),(.74,122),(.88,108),(1.02,114)],False,12)
if FASE<4:AX=[(a,608+(b-608)*TT) for a,b in AX]
if FASE==0:LA=cr([(-.02,10),(.0,34),(.04,84),(.12,130),(.3,160),(.5,166),(.75,152),(1.02,124)],False,12)
def leggi(T,v):
    for a,b in zip(T,T[1:]):
        if a[0]<=v<=b[0]:return a[1]+(b[1]-a[1])*(v-a[0])/(b[0]-a[0]+1e-9)
    return T[-1][1] if v>.5 else T[0][1]
Y1,Y2=(600 if FASE==0 else 232),926
def M(u,v):
    k=math.sin(max(-1,min(1,u))*1.5708);return (leggi(AX,v)+k*leggi(LA,v)*(1+.02*math.sin(v*41+u*3)),Y1+v*(Y2-Y1)-(1-k*k)*7*(v<.2)+5*math.sin(u*4+v*3))
mer=lambda u,a,b,n=9:[M(u+.012*math.sin(i*1.7+u*19),a+(b-a)*i/(n-1)) for i in range(n)]
SIL=[M(-1,i/18) for i in range(19)]+[M(1,1-i/18) for i in range(19)]
S_=cr(SIL,True,4);SV=[(x-FX,y) for x,y in S_]
# ── braccia: tubi della stessa pelle, alzate dalla scossa ──
def tubo(P,W):
    Q=cr(P,False,10);N=len(Q);L=[];R=[]
    for i,(x,y) in enumerate(Q):
        u=Q[min(N-1,i+1)];v=Q[max(0,i-1)];dx,dy=u[0]-v[0],u[1]-v[1];d=math.hypot(dx,dy) or 1;t=i/(N-1);w=leggi(W,t)*(1+.03*math.sin(i*.9));L.append((x+dy/d*w,y-dx/d*w));R.append((x-dy/d*w,y+dx/d*w))
    return Q,L,R
WB=cr([(-.01,50),(.0,50),(.2,42),(.45,39),(.7,41),(.88,36),(.96,24),(1.01,6)],False,10);WD=[(a,b*.86) for a,b in WB]
B1=tubo([(520,742),(456,752),(396,740),(356,694),(346,632),(360,566)],WB);B2=tubo([(650,566),(716,566),(772,540),(806,484),(812,424),(798,372)],WD)
if FASE==2:B1=tubo([(540,742),(480,748),(436,732),(414,694)],WB);B2=tubo([(x+FX,y) for x,y in((640,566),(712,566),(756,544),(776,500))],WD)
if FASE==3:B1=tubo([(524,742),(460,751),(402,738),(366,694),(358,644)],WB);B2=tubo([(x+FX,y) for x,y in((650,566),(716,566),(770,540),(798,490),(802,442))],WD)
b1,b2=[t[1]+t[2][::-1] for t in(B1,B2)]
RAMI=((B1,0),(B2,1)) if FASE>1 else ()
def riga(T,k,a,b,n=8):   # una linea lungo il braccio: k=-1 bordo L, 1 bordo R
    Q,L,R=T;return [(lambda p,q:(p[0]+(q[0]-p[0])*(k+1)/2,p[1]+(q[1]-p[1])*(k+1)/2))(at(L,a+(b-a)*i/(n-1)),at(R,a+(b-a)*i/(n-1))) for i in range(n)]
UN=nuovo();o=[f'<clipPath id="c{UN}">'+''.join(f'<path d="{path(q)}"/>' for q in((S_,b1,b2) if FASE>1 else (S_,)))+'</clipPath>']
c=f'<rect x="240" y="180" width="700" height="800" fill="{GA[1]}"/>'+sf(480,520,80,300,GA[0],.8)+sf(330,620,26,130,GA[0],.8,1)+sf(790,420,14,90,GA[0],.6,1)+sf(730,600,80,330,OM,.72)+sf(840,470,24,120,OM,.7,1)+sf(390,790,90,30,OM,.55,1)+sf(610,950,170,60,'#3a2c30',.7)
# costole: ogni costola ha la cresta in luce e la gola in ombra; attorno al viso si spianano
SO=(-.8,-.52,-.25,.03,.31,.57,.82);g=''
for i,u in enumerate(SO):
    A=mer(u,.015,1);B=mer(min(1,u+.13),.015,1);C_=mer(max(-1,u-.13),.015,1);g+=f'<path d="{path(cr(A)+cr(C_)[::-1])}" fill="{OM}" opacity=".6" filter="url(#b0)"/><path d="{path(cr(A)+cr(B)[::-1])}" fill="{GA[0] if u<.3 else "#a9b14c"}" opacity="{.75 if u<.3 else .4}" filter="url(#b0)"/>'
    g+=brush(mer(u,.03+.03*(i%2),1),10,.25,.05)+brush([(x+8,y) for x,y in mer(u,.05,.96)],4,.3,.3,'#eef0a6' if u<.2 else '#b7bd62',.6)
c+=f'<g mask="url(#mv)">{g}</g>' if FASE else g
for T,sc in RAMI:
    for k in(-.45,.1,.55):c+=brush(riga(T,k,.2,.97),7,.35,.15)+brush([(x-5,y-3) for x,y in riga(T,k,.24,.93)],4,.3,.3,'#eef0a6' if not sc else '#b7bd62',.6)
    c+=hatch(riga(T,.98,.12 if FASE!=2 else .5,.95),riga(T,.4,.14 if FASE!=2 else .52,.95),30 if FASE!=2 else 14,5,.05,lo=.3,hi=.85)
for _ in range(120):   # pelle: graffi e porosita'
    u=random.uniform(-1,1);a=random.uniform(.03,.9);c+=brush(mer(u,a,min(1,a+random.uniform(.03,.09)),4),random.uniform(2.5,5),.3,.6,random.choice((GA[0],GA[2],'#6f7c34') if u<.2 else (GA[2],'#3a3a38','#6f7c34')),.55)
for _ in range(30):x,y=M(random.uniform(-.9,.9),random.uniform(.05,.98));c+=sf(x,y,random.uniform(7,18),random.uniform(6,14),random.choice(('#6d7a34','#b9a24a','#6b5a62')),.45,0)
for a,b,n in((.06,.4,24),(.6,.97,24)):c+=hatch([M(.99,a+(b-a)*i/7) for i in range(8)],[M(.6,a+.02+(b-a)*i/7) for i in range(8)],n,7,.06,lo=.3,hi=.95)
for a,b,n in((.1,.64,20),(.81,.97,8)):c+=hatch([M(-.99,a+(b-a)*i/7) for i in range(8)],[M(-.76,a+.02+(b-a)*i/7) for i in range(8)],n,5,-.06,lo=.3,hi=.8)
for _ in range(30):x,y=M(random.uniform(-1,1),1-abs(random.gauss(0,.035)));c+=sf(x,y,random.uniform(12,28),random.uniform(8,18),random.choice(('#6b4a34','#543826','#4a3040')),.55,1)   # base sporca di terra
if FASE==4:c+=sf(640,236,90,40,'#f6e79a',.6,1)   # luce della lampadina sulla testa
o.append(f'<g clip-path="url(#c{UN})">{c}</g>')
# contorni: aperti dove nascono le braccia
if FASE>1:o.append(brush(SIL[0:13],19,.05,.45)+brush(SIL[14:19],18,.6,.02)+brush(SIL[19:27],23,.02,.5)+brush(SIL[29:38],22,.5,.05)+brush(SIL[36:]+SIL[:3],17,.3,.3))
else:o.append(brush(SIL[0:19],19,.05,.02)+brush(SIL[19:38],23,.02,.05)+brush(SIL[36:]+SIL[:3],17,.3,.3))
for T,a in((B1,.2),(B2,.17)) if FASE>1 else():Q,L,R=T;n=len(L);k=int(a*n);o.append(brush((L[k:]+R[k:][::-1])[::4],17,.06,.06))
# pieghe dove la pelle delle braccia esce dal corpo
for P,w in() if FASE<2 else(([(456,694),(470,702),(478,716)],10),([(470,792),(484,784),(496,770)],9),([(724+FX,526),(710+FX,532),(702+FX,544)],9),([(716+FX,612),(704+FX,604),(698+FX,590)],9)):o.append(brush(P,w,.4,.6))
# ── spine di filo di rame ──
def spina(x,y,g,l,w=5,storta=0,ric=0):
    q=[(x+math.cos(g)*l*t+math.cos(g+1.57)*l*storta*math.sin(t*3.1),y+math.sin(g)*l*t+math.sin(g+1.57)*l*storta*math.sin(t*3.1)) for t in(0,.33,.66,1)]
    if ric:
        X,Y=q[-1];z=8*ric;q+=[(X+math.cos(g+a*ric)*7+math.cos(g+1.57*ric)*b*7,Y+math.sin(g+a*ric)*7+math.sin(g+1.57*ric)*b*7) for a,b in((.3,.5),(1.2,1.5),(2.6,1.6),(3.4,.7))]
    return brush(q,w+7,.02,.5,mn=.3)+brush(q,w,.02,.5,RM[1],mn=.3)+brush([(a-1,b-1.4) for a,b in q[:4]],w*.45,.1,.4,RM[0]),q[-1]
def areola(x,y,D,z=8):
    s='';T=[]
    for g,l,st in D:a,t=spina(x,y,math.radians(g),l,5,st,0);s+=a;T.append(t)
    return f'<g clip-path="url(#c{UN})">'+sf(x+2,y+3,z*1.4,z*1.1,'#2b2a22',.7,0)+'</g>'+s+shape([(x+math.cos(k/8*6.283)*z*random.uniform(.8,1.15),y+math.sin(k/8*6.283)*z*random.uniform(.65,.95)) for k in range(8)],'#d9cc9a',f'stroke="{INK}" stroke-width="4"')+brush([(x-z*.5,y-z*.1),(x-z*.1,y-z*.45),(x+z*.4,y-z*.2)],3,.2,.3,'#fff6d2'),T
ap=ovale(566+FX,560,150,210,30);nelviso=dentro(ap);PU={}
def metti(nome,x,y,D,z=8):s,T=areola(x,y,D,z);PU[nome]=T;return s
sp=''
for i,(u,vs) in enumerate(((-.96,(.13,.27,.62,.86)),(-.66,(.08,.2,.83)),(-.38,(.13,.91)),(-.11,(.07,.19,.84)),(.17,(.13,.92)),(.44,(.07,.2,.82)),(.7,(.13,.9)),(.97,(.1,.24,.6,.78)))):
    for j,v in enumerate(vs):
        x,y=M(u,v);k=math.sin(u*1.5708)
        if FASE and nelviso(x,y):continue
        if FASE==0 and v>.7:continue
        g0=-90+k*(74 if v>.16 else 52);l=24+abs(k)*52+(38 if v<.1 else 14 if v<.16 else 0)
        D=[(g0+a+random.uniform(-9,9),l*b*random.uniform(.85,1.15),random.uniform(-.13,.13)) for a,b in(((-26,.75),(6,1.1),(38,.7)) if (i+j)%2 else ((-20,1.05),(22,.8)))]
        if FASE<4:   # da giovane pochi fili e corti: crescono con la corrente
            if FASE==0:D=[(g0-8,74,.1),(g0+22,52,-.08)] if (i,j)==(1,0) else [(g0+10,66,-.1)] if (i,j)==(5,0) else []
            else:D=[(a,b*(0,.55,.75,.92)[FASE],q) for a,b,q in D][:(0,1,2,9)[FASE]]
        sp+=metti((i,j),x,y,D,6.5+1.5*(1-abs(k)))
for n,T,L_ in() if FASE<2 else(('s',B1,((-.95,.34,118),(-.95,.56,168),(-.92,.78,198),(.0,.97,266),(.9,.86,338),(.1,.68,236))),('d',B2,((.95,.42,52),(.95,.64,14),(.85,.84,-16),(0,.97,-98),(-.9,.8,200),(.1,.6,-40)))):
    for m,(k,t,g0) in enumerate(L_):
        if FASE==2 and m not in(1,3):continue
        x,y=riga(T,k,t,t+.001,2)[0];l=62 if abs(k)>.7 or t>.9 else 32;sp+=metti((n,m),x,y,[(g0+a+random.uniform(-6,6),l*b*random.uniform(.85,1.15),random.uniform(-.1,.1)) for a,b in((-24,.8),(14,1.05))],6.5)
o.append(sp)
# ── faccia ──
F=[];pl=('#a6ae52','#dfe08a');pd=('#7f8a3c','#b4ba5e')
F.append(clip(SV,sf(500,486,96,84,'#5a4a3e',.5,1)+sf(640,486,74,56,'#4a3a48',.55,1)+sf(566,672,130,60,'#5a4a3e',.35,1)))
# occhio sbarrato: palpebre tirate indietro, bulbo che sporge, pupilla a spillo
def sbarrato(x,y,a,h):
    f=lambda L:[(x+p*a,y+q*h) for p,q in L];E=f([(-1.0,.08),(-.82,-.5),(-.38,-.92),(.16,-.98),(.68,-.7),(.98,-.12),(.86,.48),(.42,.86),(-.14,.92),(-.68,.64)]);lid=f([(-1.28,.1),(-1.06,-.66),(-.5,-1.22),(.18,-1.3),(.88,-.96),(1.26,-.2),(1.14,.62),(.56,1.14),(-.18,1.22),(-.9,.86)])
    r=shape(lid,pl[0])+clip(cr(lid,True),sf(x-a*.5,y-h*1.0,a*.7,h*.3,pl[1],.95,1)+sf(x+a*.7,y+h*.9,a*.7,h*.4,'#4f4a38',.8,1)+hatch(E+E[:1],lid+lid[:1],46,4,.05,lo=.3,hi=.8))+brush(lid,9,closed=True)
    r+=clip(cr(E,True),f'<path d="{path(cr(E,True))}" fill="#e6dcb0"/>'+sf(x+a*.7,y+h*.6,a*.6,h*.6,'#8d6a78',.7,1)+sf(x-a*.9,y+h*.1,a*.3,h*.6,'#b0664e',.55,1)+sf(x,y-h*1.05,a,h*.4,'#2a1b2c',.65,1)
        +''.join((lambda g:brush([(x+math.cos(g)*a*.98,y+math.sin(g)*h*.95),(x+math.cos(g+.1)*a*.78,y+math.sin(g+.1)*h*.76),(x+math.cos(g-.08)*a*random.uniform(.5,.62),y+math.sin(g-.08)*h*.56)],5,.05,.8,'#a8322a',.85)+brush([(x+math.cos(g+.1)*a*.78,y+math.sin(g+.1)*h*.76),(x+math.cos(g+.26)*a*.6,y+math.sin(g+.26)*h*.6)],3,.05,.8,'#a8322a',.8))(k/13*6.283+random.uniform(-.14,.14)) for k in range(13)))
    ix,iy,R=x+4,y+2,a*.42;r+=f'<circle cx="{ix}" cy="{iy}" r="{R+7:.1f}" fill="{INK}"/><circle cx="{ix}" cy="{iy}" r="{R:.1f}" fill="#7a56b0"/>'+sf(ix,iy+R*.3,R*.7,R*.5,'#c6a2ea',.9,0)
    for k in range(40):q=k/40*6.283+random.uniform(-.06,.06);z=random.uniform(.4,.7);r+=brush([(ix+math.cos(q)*R*.98,iy+math.sin(q)*R*.98),(ix+math.cos(q)*R*z,iy+math.sin(q)*R*z)],4,.02,.9,('#2c1a44','#e8d6fa','#553a86')[k%3],.85)
    return r+f'<circle cx="{ix}" cy="{iy}" r="{R*.2:.1f}" fill="#08050a"/>'+shape([(ix-R*.66,iy-R*.4),(ix-R*.4,iy-R*.68),(ix-R*.14,iy-R*.62),(ix-R*.3,iy-R*.36)],'#fffbe6')+f'<circle cx="{ix+R*.46:.1f}" cy="{iy+R*.44:.1f}" r="{R*.1:.1f}" fill="#fffbe6"/>'+brush(E,14,closed=True)
if FASE>2:
    F.append(sbarrato(498,476,64,62))
    # occhio che trema: strizzato, palpebra di sotto tirata su
    F.append(occhio(642,484,54,40,-9,21,'#b592e0','#5a3a92',(-6,-5),-1,1,2,pd))
    for P,w in(([(596,514),(640,524),(690,504)],8),([(604,530),(642,540),(686,522)],6),([(692,470),(712,462),(726,446)],7),([(694,482),(716,484),(732,476)],7),([(692,496),(712,506),(728,510)],6),([(700,452),(712,440),(716,424)],5)):F.append(brush(P,w,.2,.6))
    # fronte: sopracciglio sinistro schizzato in alto, destro schiacciato; rughe storte
    for P,w in(([(424,432),(448,392),(496,374),(544,384),(566,410)],13),([(440,396),(490,354),(546,360)],8),([(700,432),(662,424),(622,436),(594,462)],15),([(694,408),(652,398),(610,412)],8),([(556,398),(566,424),(562,448)],9),([(580,404),(580,428),(588,450)],8)):F.append(brush(P,w,.3,.45))
elif FASE==1:   # spento: dorme dritto
    F.append(chiuso(498,486,60,48,5,1,pl)+chiuso(640,482,58,46,-6,-1,pd))
    for P,w in(([(438,438),(472,410),(520,406),(556,428)],10),([(698,434),(664,408),(618,408),(586,430)],10),([(470,392),(520,384),(560,394)],6)):F.append(brush(P,w,.35,.45))
elif FASE==2:   # prima scossa: un occhio si spalanca, l'altro dorme ancora
    F.append(sbarrato(498,478,62,58)+chiuso(642,486,56,44,-8,-1,pd))
    for P,w in(([(430,428),(456,390),(502,372),(546,384),(566,408)],13),([(446,394),(494,354),(548,360)],7),([(700,436),(664,412),(620,412),(588,436)],10),([(572,408),(574,430),(570,450)],8)):F.append(brush(P,w,.3,.45))
# naso lungo e storto, rotto piu' volte
N=[(566,450),(556,486),(572,520),(556,552),(534,578),(540,602),(564,602),(584,612),(608,600),(630,592),(630,568),(612,544),(606,514),(596,482),(592,450)]
F.append(shape([(546,600),(586,616),(634,592),(640,622),(590,640),(546,628)],'#4a3a40','opacity=".6" filter="url(#b1)"')+shape(N,'#a9b14e')+clip(cr(N,True),sf(566,530,18,60,'#ecee9e',.95,1)+sf(618,556,20,56,'#5a4a50',.8,1)+sf(586,612,50,12,'#5a4a40',.8,1)+hatch([(600,470),(612,530),(636,590)],[(576,474),(584,532),(604,594)],14,6,.05)))
F.append(brush([(562,456),(554,488),(570,520),(554,552),(533,578),(543,603),(562,601)],12,.45,.2)+brush([(560,600),(584,613),(608,600)],9,.2,.2)+brush([(608,600),(632,592),(631,568),(612,544),(605,514),(598,488)],12,.2,.5)+shape([(548,590),(560,584),(568,591),(558,598)],INK)+shape([(604,590),(615,583),(623,588),(614,597)],INK)+brush([(556,506),(576,500),(596,506)],7,.4,.5)+brush([(560,568),(574,560),(586,568)],5,.4,.5))
# bocca: denti stretti, angoli tirati indietro
if FASE>2:
    k0=len(F)
    BO=[(446,668),(470,640),(520,644),(568,650),(620,640),(668,624),(690,640),(682,676),(640,696),(572,704),(504,702),(460,694)]
    F.append(shape([(452,690),(506,706),(572,710),(642,700),(686,676),(676,704),(630,722),(570,728),(500,722)],'#a8867a')+shape(BO,'#1a0c14'))
    def dente(x,y,w,h,c,s=0):return shape([(x,y),(x+w*.5,y-3),(x+w,y+s),(x+w-2,y+h*.7+s),(x+w*.55,y+h+s*.6),(x+2,y+h*.75)],c,f'stroke="{INK}" stroke-width="4.5" stroke-linejoin="round"')+brush([(x+w*.25,y+4),(x+w*.22,y+h*.6)],3,.2,.4,'#fff3c4',.8)
    D='';x=452
    for k,(w,h) in enumerate(((22,25),(26,29),(28,30),(31,29),(30,30),(29,28),(25,27),(22,24),(19,20))):
        t=(x+w/2-446)/244;y=644-6*math.sin(t*3.1)+(8*math.sin(t*6)-t*12);col='#c9883e' if k==6 else random.choice(('#e2d6a0','#d3c48a','#c4b277'));D+=dente(x,y,w,h,col,-t*2);x+=w+.5
    x=458
    for k,(w,h) in enumerate(((24,24),(27,26),(25,28),(29,28),(27,27),(28,26),(24,24),(21,20))):
        t=(x+w/2-446)/244;y=676+4*math.sin(t*3.1)-t*13+4*math.sin(t*6);D+=dente(x,y,w,h,random.choice(('#d3c48a','#c4b277','#b39f68')),-t*2);x+=w+.5
    F.append(clip(cr(BO,True),D+sf(566,636,130,10,'#1a0c14',.7,0)+sf(690,670,24,40,'#1a0c14',.7,1))+brush(BO,12,closed=True)+brush([(478,722),(570,734),(654,716)],8,.35,.4)+hatch([(470,712),(570,722),(664,704)],[(476,730),(570,740),(656,722)],22,4,.05,lo=.4,hi=.9))
    if FASE==3:F[k0:]=['<g transform="translate(566 668) scale(.86 .84) translate(-566 -668)">'+''.join(F[k0:])+'</g>']
elif FASE:
    LB=[(498,668),(566,676),(640,662),(622,690),(566,698),(514,692)] if FASE==1 else [(488,676),(540,674),(590,674),(646,662),(628,692),(566,702),(508,696)]
    F.append(shape(LB,'#a8867a')+clip(cr(LB,True),sf(536,678,44,9,'#dcbda6',.9,0)+sf(626,686,34,14,'#5b3f50',.7,0)+hatch([(498,672),(566,676),(642,666)],[(506,694),(566,700),(630,688)],15,4,.04,lo=.3,hi=.8)))
    F.append(brush([(474,652),(512,664),(566,670),(624,660),(664,644)] if FASE==1 else [(458,682),(476,662),(500,670),(528,658),(560,671),(588,660),(622,664),(646,646),(674,650)],13,.2,.2)+brush([(510,694),(566,704),(628,690)],7,.35,.4)+brush([(520,628),(566,622),(612,626)],5,.4,.4)+brush([(506,744),(566,754),(626,740)],7,.35,.5))
for P,w in(([(450,626),(444,648),(450,672)],6),([(688,606),(692,628),(686,650)],6)) if FASE<3 else(([(438,640),(428,664),(434,692),(446,708)],11),([(700,612),(710,636),(704,666),(690,690)],11),([(716,612),(724,638),(718,664)],6),([(526,616),(480,618),(446,634)],10),([(640,608),(676,602),(700,612)],10),([(500,756),(566,768),(634,752)],8),([(530,776),(568,782),(612,774)],6)):F.append(clip(SV,brush(P,w,.35,.55)))
if FASE:o.append(f'<g transform="translate({FX:.1f} 0)">'+''.join(F)+'</g>') if FASE<4 else o.extend(F)
# ── fiore-lampadina ──
def petalo(P,c,l,s):
    Q=cr(P,True);x0,x1=min(p[0] for p in P),max(p[0] for p in P);y0,y1=min(p[1] for p in P),max(p[1] for p in P)
    a,b=P[0],P[len(P)//2];r=f'<path d="{path(Q)}" fill="{c}" stroke="{INK}" stroke-width="10" stroke-linejoin="round"/>';d=sf(x0+(x1-x0)*.3,y0+(y1-y0)*.35,(x1-x0)*.3,(y1-y0)*.4,l,.8,0)+sf(a[0],a[1],20,20,s,.9,1)
    for k in range(7):t=(k-3)/3.4;nx,ny=-(b[1]-a[1]),b[0]-a[0];m=((a[0]+b[0])/2+nx*t*.24,(a[1]+b[1])/2+ny*t*.24);d+=brush([a,m,(b[0]*.92+a[0]*.08,b[1]*.92+a[1]*.08)],4,.1,.7,random.choice((s,s,l)),.8)
    return r+clip(Q,d)
la=''
for P in([(630,190),(590,140),(566,96),(560,64),(592,84),(626,132),(642,180)],[(652,188),(676,136),(704,96),(734,72),(734,106),(704,150),(668,192)]):la+=petalo(P,VI[1],VI[0],VI[2])
if FASE==3:la=''.join(petalo(P,VI[1],VI[0],VI[2]) for P in([(630,200),(596,160),(572,118),(566,84),(596,102),(626,144),(642,186)],[(652,200),(676,158),(700,118),(728,92),(728,124),(702,162),(668,198)]))
GL=[(622,206),(612,182),(590,154),(580,116),(592,78),(622,54),(656,52),(686,72),(702,108),(696,148),(676,178),(668,206)];gq=cr(GL,True)
gl=f'<path d="{path(gq)}" fill="#b98a2e"/>'+sf(642,116,62,66,'#ffe27a',1,1)+sf(642,116,36,38,'#fffbd8',1,1)+sf(700,120,16,70,'#6d4430',.75,1)+sf(646,206,40,22,'#5a3426',.8,1)
gl+=brush([(630,212),(628,170),(616,134),(618,116)],7,.05,.1,'#4a2c22')+brush([(658,212),(658,172),(668,136),(666,116)],7,.05,.1,'#4a2c22')
FI=[(617,116),(624,104),(629,122),(636,102),(641,121),(648,101),(653,120),(660,102),(667,116)];gl+=f'<path d="{path(cr(FI),False)}" fill="none" stroke="#e8842c" stroke-width="9" stroke-linejoin="round"/><path d="{path(cr(FI),False)}" fill="none" stroke="#fffef0" stroke-width="4.5" stroke-linejoin="round"/>'
gl+=brush([(596,150),(588,116),(598,86),(616,68)],9,.3,.5,'#fffbe6',.9)+brush([(606,164),(600,152)],7,.3,.4,'#fffbe6',.8)+brush([(690,146),(696,112),(686,86)],5,.4,.5,'#f2c78a',.7)+brush([(676,62),(668,80),(678,92),(670,108)],4,.05,.7)+brush([(678,92),(690,98)],3,.05,.7)
if FASE==3:   # vetro spento
    gl=f'<path d="{path(gq)}" fill="#77707c"/>'+sf(620,104,36,44,'#b9b2b4',.9,1)+sf(694,130,26,70,'#3a3044',.9,1)+sf(646,200,44,26,'#33262e',.85,1)+brush([(630,212),(628,170),(616,134),(618,116)],7,.05,.1,'#2c1d26')+brush([(658,212),(658,172),(668,136),(666,116)],7,.05,.1,'#2c1d26')+f'<path d="{path(cr(FI),False)}" fill="none" stroke="#2c1d26" stroke-width="5" stroke-linejoin="round"/>'+brush([(596,150),(588,116),(598,86),(616,68)],9,.3,.5,'#f4eee6',.85)+brush([(690,146),(696,112),(686,86)],5,.4,.5,'#a79aa6',.7)
la+=clip(gq,gl)+brush(GL,14,closed=True)
if FASE==2:   # boccio chiuso
    la=''.join(petalo(P,VI[1],VI[0],VI[2]) for P in([(626,214),(600,176),(598,132),(626,92),(642,124),(644,170),(642,212)],[(660,214),(688,178),(690,134),(662,90),(646,124),(642,170),(646,212)],[(632,216),(616,180),(620,136),(644,84),(668,136),(672,180),(656,216)]))
for P in() if FASE<3 else ([(640,206),(612,176),(570,140),(528,120),(540,156),(576,194),(620,228)],[(646,206),(680,172),(722,140),(760,130),(748,166),(712,200),(668,228)]) if FASE==3 else([(640,214),(606,190),(562,156),(514,146),(524,182),(566,214),(616,234)],[(646,214),(686,188),(732,158),(774,160),(760,194),(718,220),(668,234)]):la+=petalo(P,VI[1],VI[0],VI[2])
if FASE>2:la+=clip(gq,sf(644,204,40,14,'#3a2218',.6,0))
# collo avvitato: la pelle del cactus fa le spire e tiene il vetro
CO=[(604,250),(610,226),(606,208),(616,194),(634,204),(646,192),(660,204),(676,194),(684,210),(678,228),(684,252)]
la+=shape(CO,GA[1])+clip(cr(CO,True),sf(620,222,14,34,GA[0],.95,0)+sf(682,226,16,40,OM,.75,1)+sf(644,250,40,14,GA[1],.9,0))+brush(CO[:4],12,.6,.2)+brush(CO[3:8],11,.15,.15)+brush(CO[7:],13,.2,.6)
la+=brush([(608,214),(640,224),(680,212)],8,.1,.4)+brush([(609,230),(642,241),(682,228)],7,.1,.5)+brush([(612,219),(640,229),(670,222)],4,.2,.4,'#eef0a6',.8)
if FASE>1:o.append(la if FASE==4 else f'<g transform="translate({LX:.1f} 0)">{la}</g>')
# ── scariche verdi tra le punte dei fili ──
def spezza(p,q,k,n):
    if n==0:return [p]
    dx,dy=q[0]-p[0],q[1]-p[1];t=random.uniform(.36,.64);z=random.uniform(-k,k);m=(p[0]+dx*t-dy*z,p[1]+dy*t+dx*z);return spezza(p,m,k*.92,n-1)+spezza(m,q,k*.92,n-1)
def tratto(L,w,c,op=1,punta=0):
    A=[];B=[];N=len(L)
    for i,(x,y) in enumerate(L):
        u=L[min(N-1,i+1)];v=L[max(0,i-1)];dx,dy=u[0]-v[0],u[1]-v[1];d=math.hypot(dx,dy) or 1;t=i/(N-1);h=w/2*(random.uniform(.6,1.25))*(1-t*.9 if punta else .55+.45*math.sin(t*3.14));A.append((x-dy/d*h,y+dx/d*h));B.append((x+dy/d*h,y-dx/d*h))
    return f'<path d="{path(A+B[::-1])}" fill="{c}" stroke="{c}" stroke-width="{w*.25:.1f}" stroke-linejoin="round" opacity="{op}"/>'
def fulmine(p,q):
    L=spezza(p,q,.24,4)+[q];R=[L]
    for i in random.sample(range(4,12),2):
        g=math.atan2(q[1]-p[1],q[0]-p[0])+random.choice((-1,1))*random.uniform(.6,1.1);l=math.hypot(q[0]-p[0],q[1]-p[1])*random.uniform(.2,.34);e=(L[i][0]+math.cos(g)*l,L[i][1]+math.sin(g)*l);R.append(spezza(L[i],e,.2,2)+[e])
    r=''
    for w,c,op in((15,INK,1),(7.5,'#7ccf35',1),(3.2,'#f7ffd8',1)):
        for j,X in enumerate(R):st=random.getstate();random.seed(j*7+5);r+=tratto(X,w*(1 if j==0 else .72),c,op,j>0);random.setstate(st)
    return ''.join(''.join(brush([(a,b),(a+math.cos(g)*l*.5,b+math.sin(g)*l*.5),(a+math.cos(g)*l,b+math.sin(g)*l)],w,.02,.9,c) for w,c,l in((9,INK,15),(5,'#7ccf35',13),(3,'#f7ffd8',10)) for g,l in((.4,l*.6),(1.7,l*1.05),(3.0,l*.5),(4.5,l*1.2),(5.6,l*.55))) for a,b in(p,q))+r
random.seed(3)
punte=[t for T in PU.values() for t in T]
def vicina(x,y):return min(punte,key=lambda p:(p[0]-x)**2+(p[1]-y)**2)
COP=(((455,250),(560,170)),((345,540),(425,395)),((800,350),(745,250)),((275,700),(420,850)),((870,470),(770,640)))
COP=((),(),(((440,330),(590,150)),),(((455,250),(570,190)),((350,600),(430,400)),((800,410),(750,270)),((290,740),(430,850))),COP)[FASE]
COP=[(vicina(*a),vicina(*b)) for a,b in COP];sca=''.join(fulmine(a,b) for a,b in COP)
print([(tuple(map(round,a)),tuple(map(round,b))) for a,b in COP])
# la scarica illumina di verde la pelle vicina
o.append(f'<g clip-path="url(#c{UN})">'+''.join(sf(x,y,44,40,'#b6f25a',.5,1) for a,b in COP for x,y in(a,b))+'</g>')
# ── batteria ──
random.seed(8)
FL,FR,BR,BL=(312,924),(816,930),(892,864),(396,856)
AP=[(424,880),(456,862),(520,857),(590,860),(660,856),(736,860),(786,872),(790,888),(752,900),(744,914),(690,912),(668,922),(600,916),(552,922),(520,912),(470,914),(452,900),(428,896)]
PL=('#6a6078','#3b3448','#1d1728')
SOP=[FL,(480,922),(660,929),FR,(858,896),BR,(720,858),(560,859),BL,(350,892)]
b_=shape(SOP,PL[1])+clip(cr(SOP,True),sf(430,880,110,26,PL[0],.95,1)+sf(850,880,50,26,PL[2],.8,1)+dots(600,892,290,38,60,1.5,4,'#8d829c',.6)+hatch([(330,912),(560,918),(810,922)],[(350,900),(566,906),(816,908)],30,3.5,.03,c='#8d829c',op=.6,lo=.3,hi=.9))
dietro=b_+brush([FL,(350,892),BL,(560,859),(720,858),BR,(858,896),FR],17,.03,.03)+shape(AP,'#170d14')+brush(AP,9,closed=True)+brush([(430,876),(458,859),(520,853),(590,856),(660,852),(738,856),(790,870)],5,.3,.3,'#9a8fa8',.9)
dav=[(312,924),(480,924),(660,931),(816,930),(818,1010),(812,1100),(806,1150),(660,1158),(480,1156),(326,1150),(318,1080),(314,1000)]
lat=[(816,930),(858,896),(892,864),(890,960),(882,1060),(872,1102),(838,1132),(806,1150),(812,1080),(818,1000)]
b=shape(lat,PL[2])+clip(cr(lat,True),sf(836,960,16,80,'#4a4260',.7,1)+hatch([(890,880),(886,980),(874,1100)],[(824,930),(824,1010),(814,1130)],30,6,.04,lo=.4,hi=1))+brush(lat,15,closed=True)
q=cr(dav,True);t=f'<path d="{path(q)}" fill="{PL[1]}"/>'+sf(390,1010,70,110,PL[0],.9)+sf(760,1060,90,120,PL[2],.85)+sf(560,1160,280,26,'#120c18',.8,1)
t+=shape([(312,924),(480,922),(660,929),(818,930),(818,958),(660,962),(480,956),(312,954)],'#4c445c')+brush([(312,956),(480,958),(660,964),(818,960)],9,.05,.05)+brush([(318,930),(480,929),(640,935)],6,.1,.5,'#a79cb6',.9)
for i in range(13):   # nervature del guscio
    x=338+i*38+random.uniform(-3,3)
    if 420<x<700:t+=brush([(x,970),(x+1,985)],7,.1,.5)+brush([(x+2,1140),(x+1,1152)],7,.5,.1);continue
    t+=brush([(x,972),(x+3,1040),(x+1,1100),(x+2,1146)],9,.15,.15)+brush([(x+9,976),(x+11,1050),(x+9,1140)],5,.2,.3,'#8d829c' if x<560 else '#544c66',.75)
# etichetta consumata: fulmine, niente scritte
ET=[(420,990),(520,984),(620,990),(706,986),(710,1040),(704,1100),(712,1132),(640,1128),(596,1136),(520,1130),(424,1134),(418,1080),(426,1036)]
t+=shape([(x+5,y+7) for x,y in ET],'#120c18','opacity=".8"')+shape(ET,'#cdbd8a')+clip(cr(ET,True),sf(470,1030,70,60,'#f3e9c0',.9,1)+sf(700,1080,60,80,'#6d5a5e',.8,1)+shape([(410,1096),(520,1104),(620,1100),(720,1106),(720,1140),(410,1140)],'#6b4a86')+shape([(410,980),(720,976),(720,1002),(560,1004),(410,1000)],'#a5452f')
    +shape([(588,1008),(536,1062),(560,1064),(534,1098),(606,1046),(580,1044),(616,1010)],'#2a1a30')+brush([(584,1012),(544,1058)],5,.2,.4,'#d8b04a')+dots(560,1060,150,80,70,2,6,'#8d7550',.6)+dots(640,1030,60,50,20,3,9,'#3b3448',.7)+hatch([(712,990),(708,1060),(710,1130)],[(670,992),(668,1060),(668,1128)],18,4,.05)+brush([(424,1062),(470,1056),(520,1068)],4,.1,.7,'#7d6846')+brush([(650,992),(642,1030),(656,1060)],5,.05,.8))+brush(ET,9,closed=True)
# acido che cola da una crepa
t+=brush([(748,964),(738,1000),(752,1030),(740,1062)],9,.05,.6)+brush([(752,1030),(770,1048)],6,.05,.8)
for x,y,l,w in((742,1004,70,15),(754,1034,96,18),(772,1050,46,11)):P=[(x,y),(x+random.uniform(-3,3),y+l*.5),(x+random.uniform(-4,4),y+l)];t+=brush(P,w+8,.1,.02,mn=.6)+brush(P,w,.1,.02,'#7fb636',mn=.6)+f'<ellipse cx="{P[2][0]:.0f}" cy="{P[2][1]:.0f}" rx="{w*.62:.0f}" ry="{w*.8:.0f}" fill="#7fb636"/>'+brush([(p-w*.2,r) for p,r in P],w*.3,.2,.3,'#dcf29a',.9)
t+=hatch([(330,1158),(560,1162),(806,1156)],[(332,1128),(560,1136),(804,1124)],50,6,.03,lo=.4,hi=1)
b+=clip(q,t)+brush(dav,20,closed=True)
# ── terra: gira attorno alla base tonda ──
random.seed(9)
apq=cr(AP,True)
HW,YL,DP=((82,874,15),(76,876,15),(90,874,18),(103,873,20),(112,872,22))[FASE]
YB,YG=883,YL+DP/2   # quota locale del cactus che tocca la terra, e dove finisce sulla batteria
PT='' if FASE==4 else f'translate(608 {YG}) scale({S0}) translate(-608 {-YB})'
gruppo=lambda t:f'<g transform="{PT}">{t}</g>' if PT else t
def attacco(x):t=max(0,1-((x-608)/HW)**2);return YL+DP*math.sqrt(t)+2.5*math.sin(x*.09)+2*math.sin(x*.23+1)
bocca_t=clip(apq,sf(606,892,200,34,'#3a2318',1,0)+terra(lambda x:(858,922),424,790,230,3,8))
FT=[(420+i*9.4,attacco(420+i*9.4)) for i in range(41)]
sopra=[(410,896),(410,800),(800,800),(800,884)]+AP[7:]
davanti=clip(cr(AP[7:]+[AP[0]])+[(424,820),(790,820)],shape(FT+[(800,960),(410,960)],'#3a2318')+sf(608,898,100,7,'#160b0c',.75,0)+terra(lambda x:(attacco(x)+4,924),424,790,190,3,9.5)+''.join(zolla(x,attacco(x)+random.uniform(-3,4),random.uniform(4,10)) for x in[470+k*8.4+random.uniform(-4,4) for k in range(34)]))
briciole=''.join(zolla(x,attacco(x)-abs(random.gauss(0,13))-4,random.uniform(1.6,3.8)) for x in[random.uniform(608-102*HW/112,608+102*HW/112) for _ in range(int(28*S0))])
ombra=clip(S_,''.join(sf(608+(x-608)/S0,YB+(attacco(x)-YG)/S0-3,24/S0,11/S0,'#1d1014',.55,1) for x in range(608-int(108*HW/112),608+int(114*HW/112),20)))
bordo_=brush(AP[7:]+[AP[0]],15,.05,.05)+brush([(x,y+3) for x,y in AP[7:]],6,.1,.1,'#8d829c')
# ── morsetti arrugginiti e cavi ──
def cavo(P,w,c,l,s):return brush(P,w+16,.01,.01,mn=.95)+brush(P,w,.01,.01,c,mn=.95)+brush([(x+w*.18,y+w*.24) for x,y in P],w*.34,.05,.05,s,.8)+brush([(x-w*.16,y-w*.22) for x,y in P],w*.22,.1,.2,l,.9)
def morsetto(x,y,fl,k=1.36):return f'<g transform="translate({x} {y}) scale({k}) translate({-x} {-y})">{morsetto_(x,y,fl)}</g>'
def morsetto_(x,y,fl):
    f=lambda L:[(x+a*fl,y+b_) for a,b_ in L]
    r=sf(x,y+16,46,12,'#0f0a14',.8,0)
    # anello di piombo stretto attorno al polo, con la vite
    A=f([(-34,2),(-30,-16),(-6,-24),(22,-20),(34,-8),(50,-10),(62,-4),(62,12),(48,16),(34,12),(20,20),(-10,22),(-30,16)]);r+=shape(A,'#8a5a42',f'stroke="{INK}" stroke-width="9" stroke-linejoin="round"')+clip(cr(A,True),sf(x-14,y-14,30,9,'#c99a78',.95,0)+sf(x+10*fl,y+18,50,8,'#3b2028',.9,0)+dots(x+8*fl,y,46,20,40,1.5,5,'#b0602c',.8)+dots(x+8*fl,y,46,20,22,1.5,4,'#4a2620',.8))
    P=f([(-17,-12),(-16,-30),(-2,-36),(14,-31),(15,-12),(0,-5)]);r+=shape(P,'#8f8a98',f'stroke="{INK}" stroke-width="8" stroke-linejoin="round"')+clip(cr(P,True),sf(x-8,y-26,9,14,'#dcd8e0',.95,0)+sf(x+12,y-14,8,16,'#4a4458',.9,0))+brush(f([(-15,-28),(-1,-23),(14,-29)]),5,.2,.2)
    V=f([(44,-20),(56,-22),(64,-14),(62,-2),(50,0),(42,-8)]);r+=shape(V,'#a07050',f'stroke="{INK}" stroke-width="7" stroke-linejoin="round"')+brush(f([(47,-15),(59,-7)]),5,.1,.1)
    # ossido: croste turchesi nate attorno al polo
    for _ in range(26):g=random.uniform(0,6.283);z=random.uniform(3,8);X,Y=x+math.cos(g)*random.uniform(16,32),y-4+math.sin(g)*random.uniform(8,20);r+=shape([(X-z,Y),(X-z*.3,Y-z*.9),(X+z*.8,Y-z*.4),(X+z*.7,Y+z*.6),(X-z*.4,Y+z*.6)],random.choice(('#8fc9b8','#c9e6d4','#5f9c92')),f'stroke="{INK}" stroke-width="{1.5 if z<5 else 2.5}"')
    return r
mors=cavo([(890,888),(934,868),(952,812),(924,752),(860,738),(800,766),(766,822),(752,884)],21,'#7a3a34','#d98a70','#3c1a22')
mors+=''.join(zolla(752+random.uniform(-26,26),890+random.uniform(-4,8),random.uniform(4,9)) for _ in range(16))
mors+=cavo([(300,890),(262,908),(246,962),(262,1030),(246,1092),(206,1118)],21,'#3f3a52','#8d86a8','#1c1626')
for g,l in((146,40),(158,54),(170,46),(182,56),(196,44),(210,34)):a,_=spina(204,1118,math.radians(g),l,4,random.uniform(-.2,.2));mors+=a
mors+=brush([(218,1100),(204,1116),(206,1134)],9,.1,.1)
mors+=morsetto(362,884,-1)+morsetto(836,888,1)
tutto=dietro+bocca_t+gruppo(''.join(o)+ombra)+briciole+davanti+b+bordo_+mors+gruppo(sca)
F_='<filter id="{}" x="-60%" y="-60%" width="220%" height="220%"><feGaussianBlur stdDeviation="{}"/></filter>'
MV=f'<radialGradient id="gv" cx=".5" cy=".5" r=".5"><stop offset=".72" stop-color="#000"/><stop offset="1" stop-color="#fff"/></radialGradient><mask id="mv" maskUnits="userSpaceOnUse" x="0" y="0" width="1200" height="1200"><rect width="1200" height="1200" fill="#fff"/><ellipse cx="{566+FX:.1f}" cy="566" rx="172" ry="262" fill="url(#gv)"/>'+(f'<ellipse cx="480" cy="744" rx="86" ry="78" fill="url(#gv)"/><ellipse cx="{704+FX:.0f}" cy="568" rx="80" ry="74" fill="url(#gv)"/>' if FASE in(2,3) else '')+'</mask>'
open('strati/elettrico'+('' if FASE==4 else f'-{FASE}')+'.svg','w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 1200" width="1200" height="1200"><defs>{MV}{F_.format("b0",4)}{F_.format("b1",9)}{F_.format("b2",6)}{F_.format("b3",34)}<filter id="al" x="-5%" y="-5%" width="110%" height="110%" color-interpolation-filters="sRGB"><feGaussianBlur in="SourceAlpha" stdDeviation="6" result="a"/><feComponentTransfer in="a" result="i"><feFuncA type="linear" slope="16" intercept="-2.6"/></feComponentTransfer><feFlood flood-color="{INK}"/><feComposite in2="i" operator="in" result="ne"/><feMerge><feMergeNode in="ne"/><feMergeNode in="SourceGraphic"/></feMerge></filter></defs><g transform="translate(42 6) scale(.985)" filter="url(#al)">{tutto}</g></svg>')
