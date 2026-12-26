# pezzi che esistono solo mentre la Ninfea cresce (li chiama ninfea.py quando FASE<4)
def posa(s,k=S0):return f'<g transform="translate(600 884) scale({k}) translate(-600 -884)">{s}</g>'
def cerchi_acqua(x,y,rx,ry,n=2,luce='#f4b0c8'):   # onde attorno a quello che buca l'acqua
    s=''
    for i in range(n):k=1+i*.26;s+=brush(cerchio(x,y,rx*k,ry*k,16,14+i*8,166-i*8),6.5-i,.35,.35)+brush(cerchio(x,y-4,rx*k*.97,ry*k*.94,16,20+i*10,150-i*14),4.5-i,.35,.35,luce,.95-.25*i)
    return s
def pelo(s,x,y,rx,ry):   # taglia al pelo dell'acqua, seguendo il giro
    return clip([(0,0),(1200,0),(1200,y),(x+rx,y)]+cerchio(x,y,rx,ry,20,0,180)+[(0,y)],s)
def galleggia(x,y):   # gli occhiali di qualcuno, mezzi affondati
    s=brush([(x-92,y+2),(x-74,y-26),(x-26,y-36),(x-8,y-30)],13,.05,.05,mn=.8)+brush([(x-92,y+2),(x-74,y-26),(x-26,y-36),(x-8,y-30)],5.5,.05,.05,'#8d5a2c',mn=.8)
    for a,b,r in((x-48,y,42),(x+46,y+8,41)):
        q=cerchio(a,b,r,r*.36);s+=f'<path d="{path(q)}" fill="#a9d6b4" opacity=".30"/>'+brush([(a-r*.6,b+3),(a-r*.1,b-r*.22)],7,.2,.2,'#fdfff0',.7)+brush(q,14,closed=True)+brush(q,6.5,c='#8d5a2c',closed=True)+brush(cerchio(a-1,b-2,r,r*.36,14,180,300),3.4,.2,.3,'#e2b765')
    s+=brush([(x-8,y),(x-1,y-6),(x+6,y+3)],13,.05,.05,mn=.9)+brush([(x-8,y),(x-1,y-6),(x+6,y+3)],6,.05,.05,'#8d5a2c',mn=.9)
    s=clip([(0,0),(1200,0),(1200,y+14),(x+92,y+13),(x+70,y+15),(x+44,y+17),(x+8,y+12),(x-20,y+13),(x-52,y+10),(x-90,y+9),(0,y+9)],s)
    return s+brush([(x-104,y+8),(x-54,y+14),(x-4,y+13),(x+48,y+21),(x+98,y+14)],6,.3,.3)+brush([(x-88,y+15),(x-40,y+20),(x+20,y+21),(x+70,y+26)],4,.3,.3,'#f4b0c8',.8)
def polpastrelli():   # solo le punte: qualcuno cerca l'orlo. Il dito sale dall'acqua, si piega sulla nocca e scende sulla gomma
    s=''
    for x,d,l in((362,-9,60),(408,-5,70),(454,4,63)):
        y=or_(x,-50);a,c=(x,y),(x+d,y+l);b=(x+17,y+21);s+=cerchi_acqua(b[0]+4,b[1]+2,21,7,1)+pelo(osso((b[0]+4,b[1]+16),(a[0]+3,a[1]+2),21,24),b[0]+4,b[1]+3,18,6)
        s+=sf(x+d+7,y+l+4,17,16,'#08060c',.75,0)+osso(a,c,27,17);e=(c[0]+d*.3,c[1]+21);u=[(c[0]-9,c[1]+1),(e[0]-4,e[1]),(e[0]+3,e[1]+8),(c[0]+10,c[1]+1)];s+=nero(u,9)+shape(u,'#5a4450')+brush([(c[0]-3,c[1]+3),(e[0]-1,e[1])],3,.1,.5,'#c9b0a8')
    return s
def artiglio(a,c,w):e=(c[0]+(c[0]-a[0])*.36,c[1]+(c[1]-a[1])*.36);d=math.dist(a,c) or 1;n=(-(c[1]-a[1])/d*w,(c[0]-a[0])/d*w);u=[(c[0]+n[0],c[1]+n[1]),(e[0]+n[0]*.4,e[1]+n[1]*.4),(e[0]-n[0]*.4,e[1]-n[1]*.4),(c[0]-n[0],c[1]-n[1])];return nero(u,9)+shape(u,'#5a4450')+brush([(c[0]+n[0]*.3,c[1]+n[1]*.3),(e[0],e[1])],3,.1,.5,'#c9b0a8')
def mano_su(dy,oggetto):   # la mano esce dall'acqua e porge qualcosa: dita dietro, pollice davanti
    M_=lambda *P:[(x,y+dy) for x,y in P];s=''
    av=osso((400,985),M_((338,818))[0],27,25)+osso((432,985),M_((366,822))[0],29,26)
    s+=pelo(av,416,958,60,14)+cerchi_acqua(416,956,52,14,2)
    DI=[M_((294,734),(262,694),(248,650)),M_((318,718),(302,658),(308,602)),M_((346,712),(350,646),(346,584)),M_((374,722),(394,664),(384,604))]
    for D in DI:e=(D[2][0]+(D[2][0]-D[1][0])*.52,D[2][1]+(D[2][1]-D[1][1])*.52);s+=artiglio(D[2],e,7)+osso(D[2],e,20,13)+osso(D[1],D[2],23,20)
    for D,c in zip(DI,((332,788),(342,782),(354,780),(366,784))):s+=osso(D[0],D[1],26,24)+osso((c[0],c[1]+dy),D[0],22,26)
    for x,y,a,b,g in((332,802,13,11,.2),(352,808,14,11,1),(373,804,13,11,2),(341,788,12,9,.6),(363,789,13,9,1.4)):s+=sasso(x,y+dy,a,b,g)
    s+=oggetto;A,B,C_=M_((376,796),(414,752),(402,694));e=(C_[0]-15,C_[1]-24);return s+osso(A,B,24,24)+artiglio(C_,e,7)+osso(C_,e,20,13)+osso(B,C_,24,21)
def occhiali(x,y,g,k):   # gli stessi che portera' lei, piegati
    MM=('#e2b765','#8d5a2c','#3a1c1c');s=''
    for P in([(438,408),(520,440),(640,452)],[(772,400),(690,446),(566,470)]):s+=brush(P,21,.02,.1,mn=.8)+brush(P,10,.02,.1,MM[1],mn=.8)+brush([(a,b-2) for a,b in P],3,.1,.2,MM[0])
    return f'<g transform="translate({x} {y}) rotate({g}) scale({k}) translate(-605 -426)">{s}{lente(*EA,0)}{lente(*EB,0)}{ponte}</g>'
def nervo(P,W):return stelo(P,W,3)
def palpebra(x,y,r):   # un petalo carnoso che fa da palpebra: pesante, con l'orlo spesso
    f=lambda P:[(x+a*r,y+b*r) for a,b in P];O=[(-1.10,-.10),(-.62,-.40),(-.05,-.50),(.55,-.42),(1.10,-.16)];Q=cr(f(O))+cr(f([(1.10,-.16),(.92,-.72),(.45,-1.12),(0,-1.24),(-.48,-1.12),(-.94,-.68),(-1.10,-.10)]))
    s=nero(Q,13)+clip(Q,volume(Q,PC,(x-r*.05,y-r*.62),(r*1.15,r*.72))+sf(x+r*.7,y-r*.5,r*.4,r*.4,PC[2],.7,1)+brush(f([(-.86,-.44),(-.4,-.76),(.1,-.84),(.6,-.74),(.94,-.46)]),8,.3,.4)+brush(f([(-.80,-.36),(-.36,-.66),(.1,-.74),(.56,-.64)]),4,.3,.5,PC[0],.8)+''.join(brush(f([(a,-1.2),(a*1.05,-1.0),(a*1.12,-.9)]),4,.05,.8,SAN,.8) for a in(-.5,-.2,.15,.5)))
    return s+brush(f(O),17,.12,.12)+brush([(a-1,b-2) for a,b in f(O)],7,.15,.15,PT[0])+''.join(brush(f([(a,b),(a*1.05-.03,b+.13),(a*1.12-.09,b+.17)]),8,.02,.9) for a,b in((-.80,-.28),(-.50,-.42),(-.18,-.48),(.16,-.49),(.50,-.42),(.82,-.30)))
volume=fu.volume
if FASE==0:
    bo=lambda:''.join(petalo(P,W,z,12,bu,(),st_,l_) for P,W,z,bu,st_,l_ in(([(600,985),(604,900),(596,800),(606,690)],78,11,.35,(),1),([(570,985),(504,915),(494,815),(570,712)],62,12,.12,(),-1),([(630,985),(712,915),(716,815),(642,712)],62,13,.2,(),1)))
    B=bo()+sf(602,866,104,104,'#0c0714',.8,1)+globo(600,860,82,39,-9,9,seme=21)+palpebra(600,860,82)
    B+=''.join(petalo(P,W,z,12,0,bu,st_,l_) for P,W,z,bu,st_,l_ in(([(560,1000),(494,950),(474,890),(494,816)],50,14,(),(),-1),([(640,1000),(708,950),(730,890),(712,812)],50,15,(),(),1),([(572,1005),(544,965),(536,930),(552,892)],46,16,(),(),-1),([(634,1005),(660,965),(668,930),(652,890)],46,17,(),(),1),([(602,1010),(596,975),(606,940),(600,902)],48,18,(),(),1)))
    tutto=gomma+pelo(B,602,958,132,28)+cerchi_acqua(602,960,130,29,2)+galleggia(800,956)+bordi+ml+polpastrelli()
if FASE==1:
    X1,Y1,K1=622,690,.54
    dentro=cr([(604,560),(690,590),(712,700),(680,820),(600,872),(526,820),(498,700),(530,590)],True)
    retro=''.join(petalo(P,W,z,12,.38,(),(),l_) for P,W,z,l_ in(([(600,880),(604,760),(594,630),(608,486)],86,11,1),([(588,880),(492,800),(478,670),(556,524)],62,12,-1),([(612,880),(716,800),(732,670),(658,520)],62,13,1)))
    faccia=clip(dentro,f'<path d="{path(dentro)}" fill="#0b0612"/>'+f'<g transform="translate({X1} {Y1}) scale({K1}) translate(-600 -462)">{testa}</g>'+sf(505,700,34,150,'#0a0612',.8,1)+sf(706,690,40,150,'#0a0612',.9,1)+sf(600,850,120,40,'#0a0612',.9,1))
    av=''.join(petalo(P,W,z,12,0,bu,st_,l_) for P,W,z,bu,st_,l_ in(([(586,892),(484,826),(476,690),(574,538)],64,14,[(.42,-.4,10)],(),-1),([(614,892),(722,826),(736,690),(636,532)],64,15,(),[(.72,.5,1)],1),([(584,905),(552,878),(542,842),(556,806)],44,17,(),(),-1),([(618,905),(652,878),(660,842),(646,806)],44,18,(),(),1),([(600,908),(597,874),(604,838),(600,800)],54,26,(),(),1)))
    PD=lambda t:tra(('#4a5a5a','#22303a','#0c0a16'),PE,t*2.1-.22)
    def presa(x,y,k,l,g):   # un dito che scavalca l'orlo del petalo
        T=fu.Tubo([(x-k*13,y-3),(x+k*8,y-6+g*.2),(x+k*l*.62,y+g*.5),(x+k*l,y+8+g)],(22,24,20,15));return sf(x+k*l*.6+4,y+g*.6+13,l*.5,9,'#0a0612',.6,0)+nero(T.giro(),12)+fu.dito(T,PD,(),12)+clip(T.giro(),''.join(riga([T.p(t+.03,.04),T.p(t-.01,.5),T.p(t+.03,.96)],4.6,.25,.25,'#f4f8d8',2 if k>0 else -3,0) for t in(.44,.52,.76)))+fu.unghia(T,15)
    di=''.join(presa(*q) for q in((541,716,-1,56,0),(543,744,-1,62,3),(547,772,-1,58,6),(553,799,-1,46,9),(664,612,1,46,-6),(672,640,1,58,-4),(675,669,1,60,0),(674,698,1,50,4)))
    tutto=gomma+dorso+gambo+onda+galleggia(800,956)+bordi+ml+mano+retro+faccia+av+di
if FASE==2:
    tutto=gomma+gambo+onda+bordi+ml+posa(dietro+stami+testa+coll)+mano_su(18,occhiali(344,652,-15,.60))
if FASE==3:
    E_=(344,684);oc=nervo([(336,708),(314,760),(334,806),(306,846),(286,838)],(20,16,13,10,6))+globo(*E_,43,20,7,-3,('#f4faf0','#a9c8c0'),seme=31)
    tutto=gomma+gambo+onda+bordi+ml+posa(dietro+stami+coll+testa+cola)+f'<g transform="translate(-24 0)">{mano_su(46,oc)}</g>'
