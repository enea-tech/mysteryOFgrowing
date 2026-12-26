# Canna Fosforina: la tifa che brilla e' solo l'esca. Chi pesca sta nel bidone, e il bidone e' la sua bocca
from fumetto import *
FASE=globals().get('FASE',4)   # 0 bidone sigillato e una lucina, 1 il coperchio si alza e due occhi guardano, 2 la testa esce col coperchio in capo, 3 la bocca si apre: il cappello e' ancora tra i denti, 4 Canna Fosforina (vedi canna_fasi.py)
random.seed(31)
RUG=(.12,.085,.05,.02,0)[FASE]   # quanta vernice resiste
PE=('#d9e0a0','#74895a','#1d2a34')        # pelle di fango: luce, colore, ombra
VE=('#d6e48a','#5f8a4c','#152c30')        # canna
LU_=('#d8ffc4','#4cf0a4','#0f8f7c')       # la luce
VV=('#c99058','#74432a','#250f1c')        # velluto delle tife
RU=('#e0935a','#8f4526','#2a1218');TE=('#a9c2b4','#4d7a7c','#14262e')   # ruggine, vernice rimasta
FERRO=('#dfe6e0','#8b9aa0','#2c3440')
def sfuma(s,a,b,box=(0,0,1200,1200)):   # nasce dal corpo: invisibile in a, piena in b
    i=nuovo();x,y,X,Y=box;return f'<linearGradient id="g{i}" gradientUnits="userSpaceOnUse" x1="{a[0]}" y1="{a[1]}" x2="{b[0]}" y2="{b[1]}"><stop offset="0" stop-color="#000"/><stop offset="1" stop-color="#fff"/></linearGradient><mask id="m{i}" maskUnits="userSpaceOnUse" x="{x}" y="{y}" width="{X-x}" height="{Y-y}"><rect x="{x}" y="{y}" width="{X-x}" height="{Y-y}" fill="url(#g{i})"/></mask><g mask="url(#m{i})">{s}</g>'
# ═══ BIDONE ═══
BX,BY,RX,RY,H=600,708,268,62,368
RN=np.random.default_rng(5);GR=[RN.random((n,2*n)) for n in(5,10,22)]
def rumore(u,v):
    s=0
    for g,k in zip(GR,(.55,.30,.15)):
        n,m=g.shape;y=v*(n-1.001);x=u*(m-1.001);i,j=int(y),int(x);a,b=y-i,x-j;a=a*a*(3-2*a);b=b*b*(3-2*b);s+=k*((g[i,j]*(1-b)+g[i,j+1]*b)*(1-a)+(g[i+1,j]*(1-b)+g[i+1,j+1]*b)*a)
    return s
costola=lambda q:sum(math.exp(-((q-c)/.022)**2) for c in(.27,.71))
def bar(t,q):   # t 0..1 da sinistra a destra, q 0 orlo .. 1 terra
    a=math.pi*(1-t);r=1+.022*costola(q)-.030*math.exp(-((q-.50)/.13)**2-((t-.0)/.16)**2)-.022*math.exp(-((q-.86)/.10)**2-((t-1)/.14)**2);return (BX+math.cos(a)*RX*r,BY+math.sin(a)*RY*(1+.03*costola(q))+H*q)
fr=lambda x,q:(x,BY+RY*math.sqrt(max(0,1-((x-BX)/RX)**2))+H*q)
FQ=[bar(0,i/20) for i in range(21)]+[bar(i/40,1) for i in range(1,41)]+[bar(1,1-i/20) for i in range(1,21)]+[bar(1-i/40,0) for i in range(1,40)]
f='';NT,NQ=104,64
for i in range(NT):
    for j in range(NQ):
        t,q=(i+.5)/NT,(j+.5)/NQ;a=math.pi*(1-t);nx=math.cos(a);n=rumore(t,q);k=float(sm(.47,.53,n+.10*q-.04*costola(q)-RUG+(FASE in(1,2,3) and .15*math.exp(-((t-.5)/.26)**2-((q-.40)/.10)**2))));l=.56+.46*(nx*-.62+math.sin(a)*.10)-.13*q+.20*(math.exp(-((q-.252)/.012)**2)+math.exp(-((q-.692)/.012)**2))-.26*(math.exp(-((q-.305)/.018)**2)+math.exp(-((q-.745)/.018)**2))+(n-.5)*.35+random.gauss(0,.02)
        f+=f'<path d="{path([bar(i/NT,j/NQ),bar((i+1.4)/NT,j/NQ),bar((i+1.4)/NT,min(1,(j+1.3)/NQ)),bar(i/NT,min(1,(j+1.3)/NQ))])}" fill="{tinta(tra(TE,RU,k),max(0,min(1,l)))}"/>'
R=random.Random(12)
for _ in range(900):   # l'orlo scrostato della vernice: qualche graffio di china dove la ruggine comincia
    t,q=R.random(),R.random();n=rumore(t,q)+.10*q-.04*costola(q)-RUG
    if abs(n-.485)<.012:x,y=bar(t,q);d=R.uniform(5,12);f+=brush([(x-d,y+R.uniform(-3,3)),(x,y+R.uniform(-4,4)),(x+d,y+R.uniform(-3,3))],R.uniform(3,5.5),.2,.5,INK,.85)+brush([(x-d,y-4),(x+d*.6,y-4)],2.4,.2,.5,TE[0],.7)
for _ in range(46):
    t,q=R.uniform(.05,.95),R.random();x,y=bar(t,q)
    if rumore(t,q)-RUG>.52:f+=f'<ellipse cx="{x:.0f}" cy="{y:.0f}" rx="{R.uniform(1.6,4):.1f}" ry="{R.uniform(1.4,3):.1f}" fill="#1c0b12"/>'
for t,q,l in((.13,.31,.26),(.19,.75,.16),(.30,.76,.20),(.84,.31,.30),(.90,.75,.15),(.72,.77,.14),(.94,.33,.22)):f+=brush([bar(t,q),bar(t+.003,q+l*.5),bar(t-.002,q+l)],11,.1,.8,'#5a2416',.7)+brush([bar(t+.012,q),bar(t+.013,q+l*.6)],4,.1,.8,INK,.8)   # colature di ruggine
for c in(.27,.71):
    for d,w,cl,op in((-.030,5,INK,1),(.034,11,INK,1),(-.012,5,'#f4d9b0',.55)):f+=brush([bar(.01+.98*i/30,c+d+.002*math.sin(i*1.7)) for i in range(31)],w,.1,.1,cl,op)
f+=hatch([bar(1-.004*k,k/12) for k in range(13)],[bar(.86,k/12) for k in range(13)],38,8,.05,lo=.4,hi=1)+hatch([bar(.012,k/12) for k in range(13)],[bar(.07,k/12) for k in range(13)],22,6,-.05,lo=.3,hi=.9)+hatch([bar(k/30,1) for k in range(31)],[bar(k/30,.93) for k in range(31)],44,7,0,lo=.3,hi=1)
# scritta a mascherina, quasi andata
LET={'N':[[(0,1),(0,0)],[(.1,.1),(.9,.9)],[(1,1),(1,0)]],'O':[[(.38,0),(0,.2),(0,.8),(.38,1)],[(.62,0),(1,.2),(1,.8),(.62,1)]],'A':[[(0,1),(.42,0)],[(.58,0),(1,1)],[(.3,.66),(.7,.66)]],'P':[[(0,1),(0,0)],[(.14,0),(.9,.08),(.95,.42),(.16,.52)]],'R':[[(0,1),(0,0)],[(.14,0),(.9,.08),(.95,.40),(.16,.50)],[(.42,.56),(1,1)]],'I':[[(.5,0),(.5,1)]],'E':[[(0,1),(0,0)],[(.16,0),(.95,0)],[(.16,.5),(.75,.5)],[(.16,1),(.95,1)]]}
x=424
for c in 'NON APRIRE':
    if c==' ':x+=20;continue
    w=12 if c=='I' else 25
    for S in LET[c]:P=[fr(x+a*w,.815+b*.105) for a,b in S];f+=brush(P,8,.02,.02,'#1a1016',.55,mn=.8)+brush([(a-1,b-1.5) for a,b in P],6.4,.02,.02,'#e8dcae',.88,mn=.75)
    x+=w+13
for _ in range((5,9,15,20,26)[FASE]):x=R.uniform(420,775);a,b=fr(x,R.uniform(.80,.93));f+=brush([(a-R.uniform(4,10),b),(a+R.uniform(4,10),b+R.uniform(-4,4))],R.uniform(3,7),.2,.4,mix(RU[1],RU[2],R.uniform(0,.4)),.9)
el=lambda rx,ry,a,b,n=36,dy=0:[(BX+math.cos(math.radians(a+(b-a)*i/n))*rx,BY+dy+math.sin(math.radians(a+(b-a)*i/n))*ry) for i in range(n+1)]
# dentro: lamiera scura e liquido che brilla
dentro=nero(el(RX,RY,0,360,50),20)+clip(el(RX,RY,0,360,50),f'<rect x="300" y="620" width="600" height="170" fill="#170d18"/>'+hatch(el(RX-4,RY-3,184,356),el(RX-20,RY-10,184,356,36,20),70,6,0,c='#6a3a2a')+f'<path d="{path(el(RX-14,RY-10,0,360,50,16))}" fill="#2f9a6a"/>'+sf(400,722,70,16,'#c8ff8c',.95,1)+sf(800,722,70,18,'#d8ff9c',.95,1)+sf(600,680,200,12,'#1a5a4c',.8,1)+''.join(brush([(x-w,y),(x,y+4),(x+w,y)],5,.3,.3,c,.9) for x,y,w,c in((392,716,26,INK),(402,726,20,'#f6ffc8'),(812,712,24,INK),(806,724,20,'#f6ffc8'),(780,738,18,INK),(430,740,20,INK))))
bordo_d=brush(el(RX-2,RY-1,180,360),17,.04,.04)+brush(el(RX-2,RY-2,184,350),8,.05,.05,RU[1])+brush(el(RX-1,RY-4,190,300),4,.2,.3,RU[0],.95)
bordo_f=brush([(x,y+3) for x,y in el(RX+1,RY+1,-2,182)],31,.03,.03,mn=.8)+brush([(x,y+1) for x,y in el(RX,RY,2,178)],18,.04,.04,RU[1],mn=.8)+brush([(x,y-4) for x,y in el(RX,RY,66,176)],6,.2,.2,RU[0],.95)+brush([(x,y+7) for x,y in el(RX,RY,2,120)],6,.2,.2,RU[2],.9)+hatch([(x,y+10) for x,y in el(RX,RY,4,176)],[(x,y-2) for x,y in el(RX,RY,4,176)],52,4.5,0,lo=.4,hi=1)+''.join(brush([(x-9,y+2),(x,y-3),(x+9,y+1)],6,.2,.2,TE[1],.9) for x,y in(el(RX,RY,150,151,1)[0],el(RX,RY,128,129,1)[0],el(RX,RY,44,45,1)[0]))
fianco=nero(FQ,22)+clip(FQ,f)
# ═══ FOGLIE A LAMA ═══
def lama(P,W,seme,scuro=0.,luce=.25,rotta=0):   # due falde e una costa: una prende la luce, l'altra no
    T=Tubo(P,[W*.62,W,W*.92,W*.62,3],seme=seme);G=T.giro();R=random.Random(seme);c='';A,B=T.p(.4,0),T.p(.4,1);v=((A[0]-B[0])*LUC[0]+(A[1]-B[1])*LUC[1])/(math.dist(A,B) or 1);nt=int(sum(math.dist(a,b) for a,b in zip(P,P[1:]))/9)
    P0=tuple(mix(x,'#170f28',scuro) for x in VE);P1=tuple(mix(x,'#170f28',scuro*.6) for x in LU_)
    for i in range(nt):
        for j in range(6):
            t,k=(i+.5)/nt,(j+.5)/6;l=.50+.30*(1 if k<.5 else -1)*v+.14*math.sin(k*6.283*1.0+.6)+.07*math.sin(t*9+seme)+R.gauss(0,.015);c+=f'<path d="{path([T.p(i/nt,j/6),T.p((i+1.35)/nt,j/6),T.p((i+1.35)/nt,min(1,(j+1.2)/6)),T.p(i/nt,min(1,(j+1.2)/6))])}" fill="{tinta(tra(P0,P1,(t-1+luce)/luce),max(0,min(1,l)))}"/>'
    c+=brush(T.r(.5,0,.96,12),max(5,W*.16),.02,.8)+brush([(x-2,y-1) for x,y in T.r(.46,0,.93,12)],max(2.4,W*.07),.05,.8,P0[0],.9)
    for k in(.20,.34,.66,.80):c+=brush(T.r(k,R.uniform(0,.1),R.uniform(.55,.8),10),3.4,.05,.8,INK,.75)
    c+=T.tratti(int(nt*.62),W*.11,.25,.6,.02,.9)
    return sf(P[0][0]+6,P[0][1],W*.6,12,'#0c0814',.6,0)+nero(G,12)+clip(G,c)
# ═══ TIFE ═══
def tifa(P,a,b,w,seme,crepe=(),scuro=0.,punta=1):
    R=random.Random(seme);C=cr(P);s=tubo(P,(17,15,13,9),tuple(mix(x,'#170f28',scuro) for x in VE),12,seme,int(math.dist(P[0],P[-1])/16),4.5)
    q=[at(C,a+(b-a)*k/4) for k in range(5)];T=Tubo(q,(w*.62,w*.98,w,w*.97,w*.60),seme=seme);A,B=T.A,T.B;u=q[0];v=q[4];dx,dy=v[0]-u[0],v[1]-u[1];d=math.hypot(dx,dy);dx/=d;dy/=d
    G=cr([T.p(0,0),T.p(.2,0),T.p(.5,0),T.p(.8,0),T.p(1,0),(v[0]+dx*w*.20,v[1]+dy*w*.20),T.p(1,1),T.p(.8,1),T.p(.5,1),T.p(.2,1),T.p(0,1),(u[0]-dx*w*.20,u[1]-dy*w*.20)],True,8);VP=tuple(mix(x,'#170f28',scuro) for x in VV)
    cc=((T.p(.5,.5)[0]),(T.p(.5,.5)[1]));c=f'<path d="{path(G)}" fill="{VP[1]}"/>'
    E=Tubo([(u[0]-dx*w*.3,u[1]-dy*w*.3)]+q+[(v[0]+dx*w*.3,v[1]+dy*w*.3)],(w,w,w,w,w,w,w),seme=seme);c+=E.pelle(VP,int(d/6),8)
    for _ in range(int(d*w/52)):t,k=R.random(),R.uniform(.05,.95);x,y=E.p(t,k);z=R.uniform(4,9);c+=brush([(x,y),(x+dx*z*.4-dy*2,y+dy*z*.4+dx*2),(x+dx*z,y+dy*z)],R.uniform(2.4,3.8),.1,.7,INK if R.random()<.55+.35*(k>.6) else VP[0],.85)
    c+=E.tratti(int(d/7),w*.10,.35,.8)
    for t,k,l,z in crepe:   # il velluto si spacca, sotto c'e' la luce
        n=7;S=[];D_=[]
        for i in range(n+1):e=i/n;x,y=E.p(t+(l/d)*(e-.5),k+.05*math.sin(e*7+t*9));h=z*math.sin(math.pi*min(1,e*1.0))*R.uniform(.55,1.1)+.6;S.append((x+dy*h,y-dx*h));D_.append((x-dy*h,y+dx*h))
        O=cr(S+D_[::-1],True,5);c+=sf(sum(p[0] for p in O)/len(O),sum(p[1] for p in O)/len(O),z*2.3,l*.62,'#4cf0a4',.5,1)+nero(O,8)+f'<path d="{path(O)}" fill="{LU_[1]}"/>'+brush([((a_+c_)/2,(b_+d_)/2) for (a_,b_),(c_,d_) in list(zip(S,D_))[1:-1]],z*.9,.3,.3,LU_[0])
    s+=nero(G,14)+clip(G,c)
    if punta:s=tubo([(v[0],v[1]),(v[0]+dx*w*.8,v[1]+dy*w*.8),(v[0]+dx*w*1.55+dy*3,v[1]+dy*w*1.55)],(12,9,3),LU_,11,seme)+s
    return s
# ═══ CAPPELLO: l'ultimo che ha abboccato ═══
def amo(x,y,k,g=0,c=FERRO):   # occhiello in alto, curva, ardiglione
    P=[(0,0),(1,34),(-1,62),(-16,84),(-38,80),(-46,58),(-42,42)];t=math.radians(g);m=lambda L:[(x+(a*math.cos(t)-b*math.sin(t))*k,y+(a*math.sin(t)+b*math.cos(t))*k) for a,b in L]
    B_=[(-42,42),(-28,54),(-33,62)];return brush(m(P),15*k,.02,.1,mn=.55)+brush(m(B_),12*k,.1,.7)+brush(m(P),7*k,.02,.1,c[1],mn=.5)+brush([(a-1.4*k,b-1*k) for a,b in m(P)],2.8*k,.05,.2,c[0],mn=.5)+brush(m([(-41,46),(-32,54)]),3.4*k,.1,.7,c[0])
def cappello(x,y,g,k):
    CA=('#efdca0','#a48a58','#3e2c30');S=[(-62,6),(-58,-34),(-40,-66),(-4,-74),(36,-68),(58,-36),(62,8),(0,22)];F=[(-112,20),(-88,2),(-60,2),(0,16),(60,2),(92,4),(116,24),(88,44),(30,56),(-36,54),(-90,40)]
    SQ,FQ_=cr(S,True),cr(F,True);s=nero(FQ_,15)+nero(SQ,15)+clip(FQ_,volume(FQ_,CA,(0,24),(118,36),40,6,.44)+brush([(-100,26),(-40,42),(30,44),(98,28)],5,.3,.3)+brush([(-92,34),(-30,48),(34,50),(86,38)],3.6,.3,.3,CA[0],.8)+hatch([(110,24),(60,50),(0,56)],[(80,20),(40,36),(0,40)],14,5,0,lo=.4,hi=1))
    s+=clip(SQ,volume(SQ,CA,(0,-24),(66,54),40,7,.46)+sf(0,16,70,12,CA[2],.8,0)+brush([(-60,-8),(-20,4),(24,4),(60,-8)],19,.02,.02,'#5a2a3a',mn=.9)+brush([(-58,-14),(-20,-3),(24,-3),(56,-14)],3.4,.1,.1,'#b0707a',.9)+brush([(-20,-70),(-12,-44),(-16,-20)],6,.1,.7)+brush([(26,-68),(20,-46),(26,-24)],5,.1,.7)+hatch([(60,-30),(62,6)],[(34,-30),(34,6)],9,5,0,lo=.4,hi=1)+hatch([(-10,-74),(58,-40)],[(-6,-60),(44,-32)],9,4.5,0,lo=.4,hi=1))
    s+=brush([(-62,4),(-20,17),(24,17),(62,4)],7,.1,.1)+amo(-26,-6,.52,14)+amo(28,-4,.46,-22,('#ffe6a0','#c08a3a','#4a2a1c'))
    return f'<g transform="translate({x} {y}) rotate({g}) scale({k})">{s}</g>'
# ═══ FALENE ═══
def falena(x,y,g,k,seme=1):
    R=random.Random(seme);AL=('#e9dcc0','#93809a','#33243e');s=''
    for m in(-1,1):
        for W,c in(([(m*4,4),(m*34,16),(m*46,40),(m*26,54),(m*8,34)],(m*26,32)),([(m*4,-8),(m*40,-40),(m*78,-46),(m*84,-22),(m*62,6),(m*28,16),(m*5,8)],(m*44,-14))):
            Q=cr(W,True);s+=nero(Q,10)+clip(Q,volume(Q,AL,c,(44,34),30,5,.48)+brush([(m*6,0),(c[0],c[1]),(W[2][0],W[2][1])],4,.05,.6)+brush([(m*6,4),(c[0]+m*6,c[1]+12),(W[3][0],W[3][1])],3.6,.05,.6)+f'<ellipse cx="{c[0]+m*8}" cy="{c[1]-4}" rx="9" ry="8" fill="{INK}"/><ellipse cx="{c[0]+m*7}" cy="{c[1]-5}" rx="4.6" ry="4" fill="{LU_[1]}"/>')
    C=cr([(0,-26),(11,-14),(12,8),(7,32),(0,44),(-7,32),(-12,8),(-11,-14)],True);s+=nero(C,9)+clip(C,volume(C,('#d8c49a','#7a5a5a','#2a1a2c'),(0,6),(13,36),24,5)+''.join(brush([(-10,b),(0,b+3),(10,b)],4,.1,.1) for b in(12,20,28,35)))+''.join(brush([(m*4,-24),(m*12,-42),(m*26,-52)],9,.05,.4)+brush([(m*4,-24),(m*12,-42),(m*26,-52)],3.6,.05,.4,'#d8c49a') for m in(-1,1))
    s+=nero(cr([(-11,-14),(0,-24),(11,-14),(9,-3),(6,7),(-6,7),(-9,-3)],True),5)+shape([(-11,-14),(0,-24),(11,-14),(9,-3),(6,7),(-6,7),(-9,-3)],'#f6ecc8')+f'<ellipse cx="-4.6" cy="-10" rx="3.9" ry="4.6" fill="{INK}"/><ellipse cx="4.6" cy="-10" rx="3.9" ry="4.6" fill="{INK}"/><path d="M-1.6 -2L0 -5L1.6 -2Z" fill="{INK}"/><path d="M-3 2V8M0 2V8M3 2V8" stroke="{INK}" stroke-width="1.8"/>'
    return f'<g transform="translate({x} {y}) rotate({g}) scale({k})">{s}</g>'
# ═══ TESTA ═══
CM=Tubo([(606,476),(616,360),(660,214),(766,100),(876,92),(940,156),(950,252)] if FASE!=3 else [(606,476),(616,360),(652,232),(738,142),(836,136),(894,196),(902,280)],(118,62,43,35,29,23,17),seme=2)
tk=lambda y:min((abs(CM.p(i/400,.5)[1]-y),i/400) for i in range(150))[1]
T0,T1=tk(322),tk(180)   # sotto T0 lo stelo e' cranio che si allunga: un contorno solo, nessuna giuntura
sL,sR=[CM.p(T1+(T0-T1)*i/8,0) for i in range(9)],[CM.p(T0+(T1-T0)*i/8,1) for i in range(9)]
GR_=[(568,366),(544,398),(502,424),(450,460),(410,518),(412,566),(428,606),(400,650),(402,704),(428,800),(772,800),(798,704),(800,650),(772,606),(788,566),(790,518),(754,462),(708,428),(672,402),(650,368)]
VQ=cr(sL+GR_+sR,True,9);STELO=CM.giro()
NQ_=cr([(574,520),(578,566),(576,606),(566,642),(570,684),(558,722),(536,748),(531,774),(546,790),(570,784),(586,800),(600,826),(612,804),(630,785),(652,790),(668,772),(662,746),(644,718),(634,682),(640,640),(628,602),(626,562),(628,520)],True)
BT=(372,170,828,842);YY,XX=np.mgrid[BT[1]:BT[3],BT[0]:BT[2]].astype(np.float32)
z=gonfia([VQ,[(428,790),(772,790),(760,900),(440,900)]],BT)
def cresta(P,w,h):   # un rilievo lungo una linea
    C=cr(P,False,6);d=np.full(z.shape,1e9,np.float32)
    for x,y in C:d=np.minimum(d,(XX-x)**2+(YY-y)**2)
    return h*np.exp(-d/(w*w))
z=z+gonfia([NQ_],BT)*.86*sm(528,650,YY)+cresta([(600,470),(600,540),(601,600),(600,650)],17,15)*sm(470,560,YY)   # il naso cresce dalla fronte: in alto non c'e', piu' giu' sporge
z=z+cresta([(560,516),(516,492),(470,488),(432,514)],20,13)+cresta([(642,516),(686,490),(732,486),(772,512)],20,13)-cresta([(572,560),(576,588)],12,7)-cresta([(632,560),(630,588)],12,7)   # arcate, e l'incavo ai lati della radice
for a,b,h in((-26,-92,7),(-8,-34,7),(10,34,6),(26,96,7)):z=z+cresta([(618+a*.5,300),(612+a*.8,356),(606+a*1.3,400),(604+b,452)],9,h)*sm(300,350,YY)*(1-sm(410,470,YY))   # tendini: la pelle tirata verso lo stelo
verde=lambda y:1-sm(196,372,y);PELLE=pelle_unica(z,BT,(PE,VE,lambda x,y:verde(y)))
F=PELLE
F+=sf(496,590,78,74,'#33324c',.8,1)+sf(708,586,74,72,'#2a2c48',.85,1)+sf(552,470,60,20,'#f0f2c0',.45,1)+sf(470,706,44,40,'#26323e',.85,1)+sf(738,706,46,42,'#18222f',.9,1)+sf(436,650,26,16,'#eef2c0',.8,1)+sf(766,650,26,16,'#cfe0a0',.7,1)+sf(424,560,16,40,'#26323e',.8,1)+sf(780,560,18,40,'#18222f',.8,1)+sf(500,700,40,20,'#dfe6a8',.6,1)
for P,w in(([(446,500),(530,480),(586,500)],11),([(640,500),(690,478),(756,502)],11)):F+=riga(P,w,.3,.35,'#f2f4c8',-1,6)
for P,w in(([(414,600),(438,620),(430,660)],6),([(438,620),(458,632)],4),([(790,600),(768,626),(778,664)],6),([(768,626),(750,636)],4)):F+=brush(P,w,.05,.85,'#4c4a72',.85)
for x,y,r in((452,640,6),(464,650,4)  ):F+=f'<circle cx="{x}" cy="{y}" r="{r+3}" fill="{INK}"/><circle cx="{x}" cy="{y}" r="{r}" fill="{PE[1]}"/><circle cx="{x-r*.3:.1f}" cy="{y-r*.35:.1f}" r="{r*.45:.1f}" fill="{PE[0]}"/>'
F+=hatch([(790,506),(772,606),(802,680),(782,790)],[(752,512),(740,606),(748,690),(728,790)],32,8,.05,lo=.4,hi=1)+hatch([(410,506),(428,606),(398,680),(420,790)],[(436,512),(452,606),(436,690),(454,790)],22,6,-.05,lo=.4,hi=.9)
for k in range(2):F+=riga([(420+k*13,700+k*7),(428+k*13,724+k*6),(426+k*13,756+k*3)],8.5,.2,.3,'#e8ecb4',-4,0)+riga([(782-k*13,700+k*7),(774-k*13,724+k*6),(776-k*13,756+k*3)],8.5,.2,.3,'#b4c890',-4,0)   # branchie
F+=riga([(420,628),(456,664),(500,684),(528,712)],13,.2,.55,'#eef2c0',2,-7)+riga([(782,628),(746,664),(704,684),(676,712)],14,.2,.55,'#d6e6a4',-2,-7)   # zigomi
for d in range(3):F+=riga([(462+d*21,690+d*9),(476+d*20,708+d*9),(480+d*18,728+d*7),(474+d*17,742+d*5)],9-d,.2,.7,'#c9d89a',-4,0)+riga([(742-d*21,690+d*9),(728-d*20,708+d*9),(724-d*18,728+d*7),(730-d*17,742+d*5)],10-d,.2,.7,'#93ac78',-4,0)
F+=riga([(430,520),(470,494),(520,498),(566,526)],17,.25,.35,'#f0f4c4',0,-9)+riga([(770,518),(732,492),(684,496),(636,526)],17,.25,.35,'#e2ecb0',0,-9)   # arcate
F+=brush([(784,522),(785,548),(778,576),(766,602)],6,.35,.4,'#6df5b0',.85)+brush([(776,630),(789,654),(788,688),(782,712)],7,.35,.4,'#6df5b0',.85)   # la luce dell'esca sul fianco
def occhiaccio(x,y,r,ir,lx,ly,lato,seme):   # occhio da pesce di fondo: sporge, palpebra pesante che scende verso il naso
    R=random.Random(seme);Q=cerchio(x,y,r,r*.95);b=''
    for i in range(8,0,-1):k=i/8;b+=f'<circle cx="{x-r*.28*(1-k):.1f}" cy="{y-r*.30*(1-k):.1f}" r="{r*k*1.04:.1f}" fill="{mix("#fbf6cf","#7c7f74",k**2.4)}"/>'
    for i in range(12):a=R.uniform(0,6.283);p=[(x+math.cos(a)*r,y+math.sin(a)*r),(x+math.cos(a+.16)*r*.78,y+math.sin(a+.16)*r*.78),(x+math.cos(a-.05)*r*R.uniform(.5,.64),y+math.sin(a-.05)*r*R.uniform(.5,.64))];b+=brush(p,r*.085,.02,.9,'#a3302a',.9)+brush([p[1],(p[1][0]+R.uniform(-.2,.2)*r,p[1][1]+R.uniform(-.2,.2)*r)],r*.05,.05,.9,'#a3302a',.8)
    X,Y=x+lx,y+ly;b+=f'<circle cx="{X}" cy="{Y}" r="{ir*1.2:.1f}" fill="{INK}"/><circle cx="{X}" cy="{Y}" r="{ir}" fill="#2f9a7c"/>'
    for i in range(22):a=i/22*6.283+R.uniform(-.1,.1);b+=brush([(X+math.cos(a)*ir*.96,Y+math.sin(a)*ir*.96),(X+math.cos(a)*ir*.42,Y+math.sin(a)*ir*.42)],ir*.16,.05,.8,LU_[1] if i%3 else INK,.95)
    b+=f'<circle cx="{X}" cy="{Y}" r="{ir*.27:.1f}" fill="#06040a"/><ellipse cx="{X+ir*.48:.1f}" cy="{Y-ir*.42:.1f}" rx="{ir*.17:.1f}" ry="{ir*.32:.1f}" fill="#fbffe0"/>'
    b+=hatch(cerchio(x,y,r*.99,None,12,-20,110),cerchio(x,y,r*.74,None,12,-14,104),16,r*.09,.05,lo=.4,hi=1)
    m=lambda L:[(x+u*lato*r,y+v*r) for u,v in L]   # u>0 verso il naso
    S=[(-1.14,-.52),(-.6,-.56),(0,-.42),(.6,-.10),(1.14,.34)];PL=cr(m(S))+cr(m([(1.14,.34),(1.16,-.5),(.7,-1.16),(0,-1.34),(-.7,-1.18),(-1.18,-.80),(-1.14,-.52)]));PQ=PL
    s=nero(Q,16)+clip(Q,b)+nero(PQ,13)+clip(PQ,volume(PQ,PE,(x-r*.1,y-r*.62),(r*1.25,r*.86),40,7,.45)+riga(m([(-.96,-.62),(-.4,-.86),(.2,-.80),(.84,-.44)]),r*.16,.3,.35,'#eef2c0',-1,6)+hatch(m(S),m([(a,b-.34) for a,b in S]),16,r*.08,.04,lo=.35,hi=.9))+brush(m(S),r*.26,.08,.08)
    return s+riga(m([(-1.12,.44),(-.5,1.12),(.2,1.24),(.92,.86)]),r*.17,.25,.35,'#e6ecb4',0,7)+riga(m([(-.9,.96),(-.3,1.42),(.4,1.42)]),r*.12,.3,.5,'#e6ecb4',0,6)
GU=((9,6,-3,7),(4,-4,0,-3),(20,-2,12,-2),(12,20,-6,21),(9,6,-3,7))[FASE]   # dove guarda
OCC=occhiaccio(506,588,62,27,GU[0],GU[1],1,3)+occhiaccio(692,584,58,25,GU[2],GU[3],-1,4);F+=OCC
for P,w,l in(([(562,516),(577,540),(574,572),(560,590)],11,'#eef2c0'),([(640,516),(625,542),(629,572),(644,588)],11,'#dfe8ac')):F+=riga(P,w,.25,.6,l,-5,0)
F0=F
# naso: scavalca l'orlo e penzola fuori
NL=[(580,588),(578,612),(566,642),(570,684),(558,722),(536,748),(531,774),(546,790),(570,784),(586,800),(600,826)];NR=[(625,588),(630,610),(640,640),(634,682),(644,718),(662,746),(668,772),(652,790),(630,785),(612,804),(600,826)]
SOTTO=lambda y:[(480,y),(720,y),(720,860),(480,860)]
nd=sf(592,656,10,30,'#f8fad0',.75,1)+sf(592,748,15,28,'#f4f6cc',.75,1)+sf(646,744,20,38,'#1c2a34',.7,1)+hatch([(626,560),(630,604),(641,640),(635,682),(646,718),(668,756)],[(615,562),(612,606),(619,644),(613,686),(622,716),(642,756)],26,6.5,.05,lo=.3,hi=1)+riga([(589,508),(594,538),(590,570),(584,596)],8,.3,.7,'#eef2c0',-5,0)+riga([(612,506),(608,532),(611,560)],7,.3,.7,'#eef2c0',-4,0)
nd+=riga([(574,692),(566,722),(556,744)],8,.2,.6,'#f4f6cc',-4,0)+riga([(626,692),(638,722),(648,744)],8,.2,.6,None)+brush([(574,776),(588,790),(600,812)],7,.2,.4)+brush([(628,778),(612,794),(602,814)],7,.2,.4)+sf(556,776,11,7,'#0b0610',1,0)+sf(644,777,12,7,'#0b0610',1,0)+sf(556,776,8,5,'#0b0610',1,0)+sf(644,777,9,5,'#0b0610',1,0)+brush([(662,752),(664,774),(650,784)],6,.3,.4,'#6df5b0',.85)
naso=clip(FQ,sf(622,824,72,26,'#0a0610',.75,1))+clip(SOTTO(706),nero(NQ_,12))+clip(SOTTO(696),clip(NQ_,F0))+clip(NQ_,nd)+brush(NL,11,.42,.02,mn=.1)+brush(NR,11,.42,.02,mn=.1)
naso+=amo(664,764,.62,-16,('#ffe0a0','#b9803a','#4a2a1c'))+brush([(664,766),(678,748),(690,752),(702,738)],7,.1,.3)+brush([(664,766),(678,748),(690,752),(702,738)],2.8,.1,.3,'#e8e4f0')
# ═══ CANNA MAESTRA: la fronte si allunga e diventa la lenza ═══
cp=lambda t:tra(PE,VE,verde(CM.p(t,.5)[1]))
c_=CM.tratti(46,6.5,.3,.85,T0+.01,1)+riga(CM.r(.34,.33,.9,16,.02),6,.3,.3,'#f0f4b4',-3,-2)
for t in(.30,.42,.565,.70,.83):P=[CM.p(t+.006,.0),CM.p(t-.006,.5),CM.p(t+.006,1)];c_+=brush(P,10,.05,.05,mn=.6)+(brush([CM.p(t-.022,.05),CM.p(t-.034,.5),CM.p(t-.022,.8)],5,.2,.2,'#f0f4b4',.9) if t>.4 else '')
pieghe=''
S=lambda t,k:CM.p(t,k)   # pieghe: partono nello stelo e muoiono nelle rughe della fronte
for P,w,l in(([S(.24,.24),S(T0,.20),(578,366),(556,410),(518,440),(470,462)],11,'#f4f6cc'),([S(.27,.46),S(T0,.42),(597,372),(586,426),(560,462),(548,478)],8,'#f4f6cc'),([S(.22,.66),S(T0,.62),(618,376),(616,430),(604,476)],8.5,'#eaf0bc'),([S(.25,.84),S(T0,.84),(640,374),(660,414),(696,440),(738,466)],11,'#dfe8ac'),([(630,392),(640,430),(658,462),(668,476)],7,'#dfe8ac')):pieghe+=riga(P,w,.45,.55,l,-4,-1)
F+=hatch([S(.22,1),S(T0,1),(650,368),(672,402),(708,428),(754,462),(788,518)],[S(.22,.72),S(T0,.74),(634,374),(654,414),(692,446),(738,480),(764,526)],30,6,.04,lo=.35,hi=1)
testa=nero(VQ,24)+nero(STELO,24)+clip(VQ,F)+clip(STELO,sfuma(CM.pelle(cp,96,9),(604,318),(616,236),(480,20,1010,330))+c_)+pieghe
# ═══ ESCA ═══
def esca(EX=950,EY=254,k=1.,uncino=1,seme=9):
    h=k**.45;E=lambda a,b:(EX+a*k,EY+b*k);L=lambda *P:[E(*p) for p in P]
    G=cr(L((0,-10),(26,8),(41,50),(43,110),(34,168),(8,194),(-14,192),(-36,164),(-43,106),(-38,46),(-22,6)),True)
    c=volume(G,LU_,E(-2,92),(50*k,114*k),50,10,.50,.44)+sf(EX-7*k,EY+82*k,12*k,46*k,'#fbffe0',.95,1)
    R=random.Random(seme)
    for _ in range(int(70*k)):a,b=R.uniform(-40,40),R.uniform(0,188);z=R.uniform(4,8);c+=brush([E(a,b),E(a+1,b+z/h)],R.uniform(2.4,3.6)*h,.1,.7,'#0c7a6c' if a>-6 else '#22b88a',.8)
    c+=hatch(L((44,40),(44,110),(24,186)),L((22,44),(24,108),(6,168)),max(8,int(20*h)),5.5*h,.05,lo=.4,hi=1)+brush(L((-30,40),(-34,100),(-26,150)),7*h,.3,.4,'#ffffee',.95)
    for P in((((-8,22),(2,58),(-6,92),(6,128)),((2,58),(16,76),(14,96)),((-6,92),(-20,110),(-18,128))) if k>.55 else (((-8,22),(2,58),(-6,92),(6,128)),)):c+=brush(L(*P),6*h,.1,.7,'#0b6a62',.9)
    cap=cr(L((-24,18),(-20,-8),(0,-20),(20,-8),(25,18),(12,10),(2,22),(-10,10)),True)
    a=amo(*E(2,176),1.28*k**.8,-4) if uncino else ''.join(brush(L((0,186),(5,214),(-6,240),(-30,240),(-34,218),(-18,214)),w,.05,.4,c,mn=.3) for w,c in((15*h,INK),(6.5*h,VE[1])))   # all'inizio e' solo un viticcio
    return a+nero(G,16*h)+clip(G,c)+nero(cap,10*h)+clip(cap,volume(cap,VE,E(0,2),(26*k,24*k),30,5))
gocce=''.join(f'<path d="{path(cr([(x,y-r*1.7),(x+r*.8,y),(x+r*.5,y+r*.8),(x,y+r),(x-r*.5,y+r*.8),(x-r*.8,y)],True))}" fill="{LU_[1]}" stroke="{INK}" stroke-width="7" stroke-linejoin="round" paint-order="stroke"/><circle cx="{x-r*.25}" cy="{y}" r="{r*.3}" fill="#fffff0"/>' for x,y,r in((948,592,11),))
# ═══ BOCCA: la ruggine si e' aperta e dentro c'e' qualcuno ═══
MX,MY,MA,MB=600,918,(184,184,176,164,184)[FASE],(82,82,15,52,82)[FASE]
mx=lambda x:MX+(x-600)*MA/184
RB=random.Random(17);JJ=[RB.uniform(.92,1.08) for _ in range(24)]
def orlo(g,k=1.):a=math.radians(g);i=(g%360)/15;j=int(i)%24;r=JJ[j]*(1-(i-int(i)))+JJ[(j+1)%24]*(i-int(i));return (MX+math.cos(a)*MA*r*k,MY+math.sin(a)*MB*r*k-20*(math.cos(a)*k)**2)
BO=cr([orlo(g) for g in range(0,360,15)],True,5)
def lembo(g,l,w,st,pi=.62):   # lingua di lamiera: due tagli quasi dritti, la punta si piega in fuori e mostra il rovescio
    a,b,u=orlo(g-w),orlo(g+w),orlo(g);d=math.radians(g);dx,dy=math.cos(d)*.75,math.sin(d);n=math.hypot(dx,dy);dx/=n;dy/=n;t=(u[0]+dx*l-dy*st,u[1]+dy*l+dx*st);L=lambda p,q,k,e=0:(p[0]+(q[0]-p[0])*k-dy*e,p[1]+(q[1]-p[1])*k+dx*e);RL=random.Random(int(g*7+l))
    P=[orlo(g-w,.94),a,L(a,t,.30,RL.uniform(-3,2)),L(a,t,.52,RL.uniform(1,5)),L(a,t,.80,RL.uniform(-3,1)),t,L(b,t,.72,RL.uniform(0,4)),L(b,t,.48,RL.uniform(-5,0)),L(b,t,.24,RL.uniform(-1,3)),b,orlo(g+w,.94)]
    Q=[p for q in zip(P,P[1:]) for p in(q[0],L(q[0],q[1],.5,RL.uniform(-1.5,1.5)))]+[P[-1]];c=((u[0]+t[0])/2,(u[1]+t[1])/2)
    s=f'<path d="{path([(x+9,y+16) for x,y in Q])}" fill="#0a0610" opacity=".65" filter="url(#b0)"/>'+nero(Q,13)+clip(Q,volume(Q,('#d9c8b4','#8d5540','#2a141c'),c,(l*.72,l*.72),36,7,.46)+brush([orlo(g-w*.9,1.03),orlo(g,1.05),orlo(g+w*.9,1.03)],l*.36,.1,.1,'#1c0d16',.9)+hatch([b,L(b,t,.6)],[L(b,a,.4),L(L(b,t,.6),L(a,t,.6),.45)],7,4.5,.05,lo=.4,hi=1))
    F1,F2=L(a,t,pi),L(b,t,pi-.08);K=[F1,L(F1,F2,.5,0),F2,t];s+=clip(Q,f'<path d="{path(K)}" fill="#c9764a"/>'+brush([F1,L(F1,F2,.5),F2],9,.05,.05)+brush([L(F1,t,.12,0),L(L(F1,F2,.5),t,.16),L(F2,t,.12)],5,.2,.2,'#ffd6a0',.95)+hatch([F2,t],[L(F1,F2,.45),t],7,4,.05,lo=.5,hi=1))
    return s+brush([L(a,t,.12),L(a,t,.40)],3.4,.2,.4,'#f0e0c8',.8)
lembi=''.join(lembo(*q) for q in{2:((200,30,7,-8),(238,34,6,6),(306,30,6,-6),(344,34,7,8),(24,32,6,8),(66,40,6,-8),(118,34,6,8),(152,36,7,-6)),3:((350,40,11,8),(191,42,11,-8),(214,58,14,14),(241,46,12,-10),(300,44,11,10),(327,62,14,-14),(21,54,13,14),(52,40,11,-10),(83,46,12,10),(121,50,13,10),(157,56,13,-12))}.get(FASE)or((350,48,11,8),(191,50,11,-8),(214,80,15,16),(241,60,14,-10),(300,58,13,10),(327,86,15,-18),(21,74,14,18),(52,50,12,-10),(83,58,14,10),(121,68,14,12),(157,78,14,-16)))
g=f'<path d="{path(BO)}" fill="#0c0612"/>'+sf(600,944,104,34,'#1f6a50',.95,1)+sf(606,950,60,20,'#8ff08a',.95,1)+sf(606,952,26,9,'#fbffd0',.95,0)
g+=brush([orlo(a,.93) for a in range(190,351,16)],38,.1,.1,'#6e2c4a')+brush([orlo(a,.90) for a in range(196,345,16)],10,.2,.2,'#c0687a',.9)+brush([orlo(a,.93) for a in range(170,9,-16)],36,.1,.1,'#5a2240')+brush([orlo(a,.97) for a in range(164,14,-15)],8,.2,.2,'#b0607a',.8)
def ago(x,y,X,Y,w,cv=0):   # dente ad ago, appena curvo, mezzo trasparente in punta
    dx,dy=X-x,Y-y;d=math.hypot(dx,dy);n=(-dy/d,dx/d);T=Tubo([(x,y),(x+dx*.35+n[0]*cv,y+dy*.35+n[1]*cv),(x+dx*.7+n[0]*cv*.8,y+dy*.7+n[1]*cv*.8),(X,Y)],(w,w*.80,w*.46,2));G=T.giro();return nero(G,9)+clip(G,T.pelle(lambda t:tra(('#fdf3c6','#cfbd86','#5c4648'),('#f4ffe0','#b4dcae','#4a7a70'),t*1.3-.4),22,6,.5)+T.tratti(int(d/7),w*.14,.35,.8,0,.8))+brush([(x-w*.6,y-(3 if dy>0 else -3)),(x,y+(w*.34 if dy>0 else -w*.34)),(x+w*.6,y-(3 if dy>0 else -3))],7,.2,.2,'#4a1830')
RT=random.Random(3)
for x,l in((mx(x),l*(MB/82)**.8) for x,l in((468,38),(502,62),(538,48),(574,70),(612,50),(650,74),(690,50),(726,40))):y=min(p[1] for p in BO if abs(p[0]-x)<16)+13;g+=ago(x,y,x+RT.uniform(-9,9),y+l,19,RT.uniform(-5,5))
sotto=''
for x,l in((mx(x),l*(MB/82)**.8) for x,l in((486,74),(520,102),(556,82),(592,110),(630,86),(668,106),(706,78))):y=max(p[1] for p in BO if abs(p[0]-x)<16)-11;sotto+=ago(x,y,x+RT.uniform(-10,10),y-l,21,RT.uniform(-6,6))
bocca=sf(600,930,214,112,'#1a0a12',.55,1)+lembi+nero(BO,12)+clip(BO,g+sotto)+brush(BO+[BO[0]],9,.02,.02,mn=.7)
zanne=ago(452,946,440,842,25,-9)+ago(750,942,766,836,25,9)
# colata che brilla
def colata(su,go,giu):   # su: orlo di sopra; giu: quanto scende il velo prima che comincino le gocce
    C=cr(su);yy=lambda x:min(C,key=lambda p:abs(p[0]-x))[1]+giu;P=list(su);E=su[-1];P.append((E[0]+9,E[1]+giu*.45))
    for x,w,y in sorted(go,reverse=True):P+=[(x+w*.66,yy(x+w*.6)+R.uniform(-2,3)),(x+w*.44,(yy(x)+y)/2),(x+w*.52,y-w*.38),(x,y),(x-w*.52,y-w*.38),(x-w*.40,(yy(x)+y)/2),(x-w*.66,yy(x-w*.6)+R.uniform(-2,3))]
    P.append((su[0][0]-9,su[0][1]+giu*.45));Q=cr(P,True,7)
    return f'<path d="{path([(a+7,b+11) for a,b in Q])}" fill="#0a0810" opacity=".55" filter="url(#b0)"/>'+nero(Q,14)+clip(Q,f'<path d="{path(Q)}" fill="#48dc94"/>'+brush([(a+3,b+9) for a,b in su],10,.25,.25,'#eaffb0',.95)+''.join(brush([(x+w*.34,yy(x)),(x+w*.36,(yy(x)+y)/2),(x+w*.3,y-w*.4)],w*.30,.1,.4,'#2a9a74',.9)+brush([(x-w*.16,yy(x)-4),(x-w*.14,(yy(x)+y)/2),(x-w*.14,y-w*.5)],w*.24,.2,.4,'#fbffd8',.95) for x,w,y in go))
traboc=sfuma(colata([(796,728),(808,718),(828,713),(846,716),(858,722)],[(803,17,818),(828,25,878),(851,14,800)],52),(0,722),(0,752),(740,690,900,920))
cola=traboc+colata([(452,948),(476,962),(504,976),(534,986),(560,990)],[(470,16,1012),(503,26,1040),(543,17,1026)],20)
# ═══ TUTTO ═══
def base(s,x,y,rx=30):return clip([(0,0),(1200,0),(1200,y),(x+rx,y)]+cerchio(x,y,rx,9,14,0,180)+[(0,y)],s)+brush(cerchio(x,y+1,rx*1.05,10,12,10,170),5.5,.3,.3)+brush(cerchio(x,y-3,rx*.95,9,12,20,150),3.6,.3,.3,'#f6ffc8',.9)
if FASE<4:exec(compile(open('canna_giovane.py').read(),'canna_giovane.py','exec'))
else:
    dietro=base(lama([(520,712),(488,470),(470,270),(486,118)],46,3,.32),520,694,26)+base(lama([(690,712),(748,470),(764,330),(728,226)],50,4,.30),690,694,28)+base(tifa([(566,712),(556,430),(548,210),(556,64)],.66,.92,60,5,((.42,.42,64,7),(.72,.62,40,5)),.12),566,692,16)
    dietro+=base(lama([(452,712),(372,470),(326,290),(340,150)],50,6,.12),452,700,26)+base(tifa([(474,714),(440,470),(416,290),(414,120)],.60,.88,62,7,((.38,.40,70,8),(.74,.60,44,6),(.62,.24,26,4))),474,702,15)
    dietro+=base(lama([(786,716),(850,626),(944,622),(1022,740)],50,8,.05,.34),786,712,26)+base(lama([(420,718),(330,600),(214,560),(118,652)],52,9,0,.34),420,712,26)+base(tifa([(400,720),(330,560),(282,420),(262,262)],.44,.74,56,10,((.34,.42,52,7),(.70,.60,36,5)),0,0),400,714,14)+cappello(258,272,-13,1.0)
    davanti=clip(FQ,sf(338,850,40,80,'#0a0610',.75,1))+lama([(392,752),(330,738),(286,800),(262,934)],50,14,0,.3)
    tutto=dentro+bordo_d+dietro+testa+fianco+bordo_f+bocca+naso+cola+zanne+davanti+esca()+gocce+falena(1074,392,-24,.92,1)+falena(1036,196,28,.66,2)
NOME='canna' if FASE==4 else f'canna-{FASE}'
open(f'strati/{NOME}.svg','w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 1200" width="1200" height="1200"><defs>{DEF}<filter id="al" x="-5%" y="-5%" width="110%" height="110%" color-interpolation-filters="sRGB"><feGaussianBlur in="SourceAlpha" stdDeviation="6" result="a"/><feComponentTransfer in="a" result="i"><feFuncA type="linear" slope="16" intercept="-2.6"/></feComponentTransfer><feFlood flood-color="{INK}"/><feComposite in2="i" operator="in" result="ne"/><feMerge><feMergeNode in="ne"/><feMergeNode in="SourceGraphic"/></feMerge></filter></defs><g transform="translate(26 22) scale(.955)" filter="url(#al)">{tutto}</g></svg>')
