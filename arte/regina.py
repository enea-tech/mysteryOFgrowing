# Regina del Frigo: cuore di cavolo viola dimenticato, una signora anziana e altezzosa col collo di foglie; sta nel cassetto della verdura, incrostato di ghiaccio
from foglia import *
from china import occhio
FASE=globals().get('FASE',4)   # 0 cavoletto chiuso, 1 dorme, 2 si sveglia offesa, 3 principessa, 4 regina (vedi regina_fasi.py)
S0,DG,GV,GO=((1,0,1,1),(.66,84,.88,1),(.79,42,.1,.95),(.92,12,0,.45),(1,0,0,0))[FASE]   # grandezza, testa ancora bassa tra le foglie, quanto e' acerba (verde freddo): in mezzo alla foglia e sull'orlo, dove il verde resta di piu'
random.seed(61)
o=[]
# ── foglie: tutte nascono dallo stesso torsolo, dietro la nuca o sotto il mento ──
SC=(('#7f78bd','#3a2d6c','#120c28'),('#b9b2dc','#6f60a8','#2a2050'),('#8fb6ba','#3f6a78','#182440'),('#a9b2c6','#5f628c','#262248'))
ME=(('#9f86d0','#4e3482','#1a1034'),('#dcd2ec','#8f79bd','#3a2c62'),('#b4d6d0','#548690','#203048'),('#c3ccd4','#7a7ea4','#302a56'))
CU=(('#d3c6e6','#8a72b8','#33235c'),('#f1ecf2','#b9a9d2','#584880'),('#d3e6de','#86aeb2','#33506a'),('#d8dcde','#9a9cbc','#443d6c'))
if FASE<4:   # acerba: verde acqua, col viola che arriva prima nelle nervature
    AC=(('#a8dcae','#3d8a72','#0f3036'),('#e8dcf0','#a77fc4','#45306a'),('#dcf4cc','#7cc09c','#1f4c50'),('#d2ead2','#7fb4a2','#28505a'));AS=(('#7cbca0','#286a64','#0b242c'),('#c4b8dc','#7a62aa','#2f2652'),('#a8dcc0','#439080','#143a42'),('#a8ccbc','#54888a','#1e3c4a'))
    Foglia.zona=(.72,.72,.4,.62)[FASE]
    SC,ME,CU=[tuple(tra(a,b,k) for a,b,k in zip(P,Q,(GV,GV*.5,GO,GO))) for P,Q in((SC,AS),(ME,AC),(CU,AC))]
DIETRO=[  # ventaglio dietro la testa, da fuori verso il centro
 Foglia([(560,800),(410,742),(262,690),(150,592)],118,seme=11,cresp=20,pieghe=6,pal=SC,coppa=-.2,ombra=.5),
 Foglia([(645,800),(790,748),(935,700),(1046,608)],114,seme=12,cresp=20,pieghe=6,pal=SC,coppa=-.2,ombra=.5),
 Foglia([(585,760),(455,610),(338,455),(252,300)],128,seme=13,cresp=21,pieghe=7,pal=SC,coppa=-.2,ombra=.5),
 Foglia([(620,760),(748,610),(858,462),(936,318)],122,seme=19,cresp=21,pieghe=7,pal=SC,coppa=-.2,ombra=.5),
]
CORONA=[
 Foglia([(570,420),(510,290),(456,204),(416,122)],82,seme=21,cresp=15,pal=ME,pieghe=4,punta=.6,becco=.2,ombra=.35),
 Foglia([(630,420),(694,290),(750,212),(792,138)],80,seme=22,cresp=15,pal=ME,pieghe=4,punta=.6,becco=.2,ombra=.35),
 Foglia([(600,420),(596,280),(604,176),(597,88)],92,seme=23,cresp=15,pal=ME,pieghe=4,punta=.6,becco=.2,ombra=.35),
]
if FASE<3:CORONA=[]
if FASE<2:DIETRO=[]
if FASE==2:   # le prime due foglie del collo, e la corona che spunta
    DIETRO=[Foglia([(560,800),(446,760),(336,712),(250,634)],96,seme=11,cresp=18,pieghe=5,pal=SC,coppa=-.2,ombra=.5),Foglia([(645,800),(756,760),(858,716),(944,646)],92,seme=12,cresp=18,pieghe=5,pal=SC,coppa=-.2,ombra=.5)]
    CORONA=[Foglia([(600,420),(597,290),(603,222),(596,152)],66,seme=23,cresp=12,pal=ME,pieghe=4,punta=.6,becco=.2,ombra=.35)]
if FASE==3:   # collo quasi completo, corona ancora corta e senza ghiaccio
    DIETRO[2:]=[Foglia([(585,760),(470,625),(372,500),(300,380)],112,seme=13,cresp=19,pieghe=6,pal=SC,coppa=-.2,ombra=.5),Foglia([(620,760),(736,625),(830,506),(896,392)],108,seme=19,cresp=19,pieghe=6,pal=SC,coppa=-.2,ombra=.5)]
    CORONA=[Foglia([(570,420),(516,300),(476,222),(446,154)],74,seme=21,cresp=14,pal=ME,pieghe=4,punta=.6,becco=.2,ombra=.35),Foglia([(630,420),(688,300),(730,228),(762,164)],72,seme=22,cresp=14,pal=ME,pieghe=4,punta=.6,becco=.2,ombra=.35),Foglia([(600,420),(596,290),(603,196),(597,118)],84,seme=23,cresp=14,pal=ME,pieghe=4,punta=.6,becco=.2,ombra=.35)]
for f in DIETRO:o.append(f.disegna(10,velo=.2))
for f in CORONA:o.append(f.disegna(9,brina=1.2))
# ── collo e viso: la pelle e' il cuore chiaro del cavolo ──
PE=('#f3f3df','#b4b9c4','#4c4372');CE='#e6ead8'
if FASE<4:PE=tra(PE,('#f1f7da','#a8ccb4','#2f5458'),GV*.8)
VISO=[(600,262),(672,280),(724,340),(742,420),(734,500),(706,572),(662,630),(612,662),(574,656),(520,612),(482,548),(462,470),(462,390),(486,320),(536,274)]
COLLO=[(520,600),(536,670),(530,740),(520,840),(690,840),(680,740),(668,670),(680,590)]
VQ=cr(VISO,True);nel=lambda s:clip(VQ,s)
q=cr(COLLO,True);o.append(f'<path d="{path(q)}" fill="{INK}" stroke="{INK}" stroke-width="16" stroke-linejoin="round"/>'+clip(q,f'<path d="{path(q)}" fill="{PE[1]}"/>'+sf(560,740,20,90,PE[0],.8,1)+sf(668,730,34,110,PE[2],.9,1)+sf(602,674,86,34,'#1d1436',.95,1)
 +''.join(brush(P,w,.1,.35) for P,w in(([(552,640),(562,700),(592,770)],10),([(570,650),(580,706),(600,766)],5),([(652,640),(644,706),(612,772)],11),([(630,650),(624,700),(608,752)],5)))+''.join(brush(P,5,.35,.45,INK,.8) for P in([(540,694),(556,704),(572,702)],[(584,712),(604,720),(628,712)],[(534,726),(552,738),(574,738)],[(590,740),(606,746),(622,740)]))+hatch([(668,650),(676,720),(706,800)],[(640,670),(642,740),(660,810)],22,5,.05)))
def pelle_viso():   # palla allungata, luce dall'alto a sinistra
    r='';na,nr=72,14
    for i in range(na):
        for j in range(nr):
            a,b=j/nr,min(1,(j+1.3)/nr);p=lambda t,k:(600+(at(VQ,t%1)[0]-600)*k,456+(at(VQ,t%1)[1]-456)*k);t0,t1=i/na,(i+1.35)/na;c=p((i+.5)/na,(a+b)/2);x=(c[0]-600)/140;y=(c[1]-456)/205;m=math.hypot(x,y);k=min(.98,m)*.92/(m or 1);x*=k;y*=k
            l=.5+.52*(x*LU[0]+y*LU[1]+math.sqrt(max(0,1-x*x-y*y))*LU[2])-.03+random.gauss(0,.012);r+=f'<path d="{path([p(t0,a),p(t1,a),p(t1,b),p(t0,b)])}" fill="{tinta(PE,max(0,min(1,l)))}"/>'
    return r
F=[pelle_viso()]
# zigomi, guance scavate, occhiaie, naso arrossato dal gelo
F.append(sf(500,500,30,24,'#f6f6e6',.85,1)+sf(696,492,22,20,'#d9dcd6',.6,1)+sf(498,566,26,46,'#5b5288',.75,1)+sf(700,560,30,54,'#352c5c',.85,1)+sf(600,300,90,34,'#c3c6d6',.5,1)+sf(534,452,56,34,'#7a6aa6',.6,1)+sf(668,446,54,34,'#574a86',.7,1)+sf(596,636,26,16,'#e6e8d8',.7,1)+sf(590,606,60,14,'#574c80',.6,1)+sf(510,508,30,18,'#c79ab4',.4,1)+sf(690,506,26,18,'#a97a9e',.4,1))
for P,w in(([(478,356),(500,398),(488,440)],5),([(498,398),(516,412)],3.5),([(724,360),(704,396),(716,436)],5),([(705,396),(690,408)],3.5),([(486,600),(512,566),(508,532)],4.5),([(512,566),(530,556)],3.4),([(684,604),(676,566),(690,536)],4.5),([(620,286),(628,322),(616,350)],4.5),([(628,322),(646,340)],3.4),([(566,284),(560,316),(574,344)],4)):F.append(brush([(x+1.5,y+2.5) for x,y in P],w,.1,.8,'#4a3a72',.55)+brush(P,w,.1,.8,'#a68fcb',.8))   # nervature di foglia sotto la pelle
F.append(''.join(f'<ellipse cx="{x:.0f}" cy="{y:.0f}" rx="1.8" ry="1.5" fill="{INK}" opacity=".4"/>' for x,y in[(random.uniform(470,735),random.uniform(300,650)) for _ in range(50)]))
pl=('#6d5a9c','#b9a8d8');pd=('#54447f','#9685bb')
if FASE<4:pl=tra(pl,('#4f9088','#b4e0c8'),GV*.75);pd=tra(pd,('#3d7a74','#8cc4b0'),GV*.75)
if FASE==3:F.append(occhio(534,440,50,40,6,20,'#c9eef0','#4d8ea6',(13,4),1,.95,1,pl)+occhio(666,434,49,40,-5,20,'#c9eef0','#4d8ea6',(10,3),-1,.95,2,pd))   # guarda dall'altra parte: non e' ancora il suo momento
if FASE==2:F.append(chiuso(534,446,50,38,6,1,pl)+occhio(666,434,50,42,-5,20,'#c9eef0','#4d8ea6',(-13,8),-1,.95,2,pd))
if FASE==1:F.append(chiuso(534,448,50,38,6,1,pl)+chiuso(666,444,49,38,-5,-1,pd))
if FASE==4:F.append(occhio(534,440,50,40,6,20,'#c9eef0','#4d8ea6',(-9,11),1,.95,1,pl)+occhio(666,434,49,40,-5,20,'#c9eef0','#4d8ea6',(-13,11),-1,.95,2,pd))
# sopracciglia sottili e altissime, disegnate a matita e bordate di brina
if FASE==1:
    for P in([(482,408),(508,392),(542,388),(574,400)],[(718,398),(698,380),(664,374),(628,390)]):F.append(brush([(x+1,y+3) for x,y in P],10,.35,.25,INK)+brush([(x-1,y-2) for x,y in P],3,.3,.4,'#e4f4f0',.8))
for P in()if FASE==1 else([(478,398),(500,364),(538,350),(578,372)],[(722,378),(704,340),(668,326),(624,356)]):F.append(brush([(x+1,y+4) for x,y in P],14,.35,.25,INK)+brush([(x-1,y-3) for x,y in P],4,.3,.4,'#d9f0f2',.85))
for P,w in(([(470,452),(484,458),(500,470)],5),([(730,468),(716,472),(702,480)],4.5))if FASE==1 else(([(484,372),(520,334),(566,342)],5),([(718,350),(690,310),(640,322)],5),([(590,392),(594,408),(588,424)],6),([(612,390),(608,406),(614,420)],5),([(470,452),(484,458),(500,470)],5),([(472,474),(488,474),(504,482)],4.5),([(732,446),(718,454),(704,468)],5),([(730,468),(716,472),(702,480)],4.5)):F.append(brush(P,w,.35,.5))
# naso lungo, con la gobba, visto un po' da sotto
F.append(shape([(584,420),(574,470),(560,520),(556,548),(576,560),(598,566),(622,560),(642,546),(636,518),(620,470),(614,420)],'#b3b6c6','opacity=".55"')+sf(588,480,10,54,'#f8f8ea',.95,0)+sf(618,500,14,60,'#5a5084',.85,1)+sf(594,540,26,16,'#d9a3b4',.8,1)+sf(588,532,9,7,'#fff8f0',.95,0)+sf(596,572,34,9,'#3f3466',.75,0)
 +hatch([(616,430),(624,480),(640,530)],[(602,440),(606,486),(618,532)],15,5,.05)+brush([(580,416),(576,452),(566,486),(558,520),(552,540),(560,556),(574,556)],11,.5,.2)+brush([(572,552),(584,566),(600,572),(616,565),(628,553)],10,.2,.2)+brush([(626,556),(642,552),(647,538),(638,516)],11,.2,.5)+shape([(566,549),(576,542),(588,551),(577,559)],INK)+shape([(610,551),(622,542),(634,548),(624,558)],INK)+brush([(580,462),(590,456),(600,462)],4,.4,.4))
# guance scavate e pieghe amare
for P,w in(([(552,560),(532,580),(522,612)],9),([(648,556),(668,576),(676,606)],9),([(478,512),(500,530),(514,566),(512,592)],10),([(728,506),(704,528),(692,562),(692,588)],10),([(540,600),(534,614),(538,628)],5),([(660,596),(664,610),(658,622)],5)):F.append(brush(P,w,.4,.5))
F.append(hatch([(486,516),(506,546),(514,582)],[(520,522),(536,556),(538,588)],13,4.5,.05,lo=.3,hi=.8)+hatch([(734,500),(712,560),(676,616)],[(690,508),(676,560),(646,606)],24,5.5,.05,lo=.4,hi=1))
# bocca piccola, stretta, col rossetto scuro screpolato
LS=[(552,602),(570,592),(588,586),(600,591),(612,586),(630,590),(650,598),(628,603),(602,604),(576,605)];LI=[(560,606),(584,607),(604,606),(626,605),(644,602),(632,619),(604,627),(576,621)]
for P,su in((LS,1),(LI,0)):
    F.append(shape(P,('','#94849c','#7c4a72','#74305f','#6b1f4e')[FASE])+clip(cr(P,True),(sf(584,593,16,5,'#c06a98' if FASE==4 else('','#c9bccb','#b886ab','#c072a0')[FASE],.9,0) if su else sf(592,612,24,6,'#d58ab0' if FASE==4 else('','#ddd3da','#cba0be','#d690b4')[FASE],.95,0))+sf(640,604,20,18,'#2a0a28',.8,0)+''.join(brush([(x,588),(x+(x-602)*.06,606),(x+(x-602)*.16,626)],2.8,.3,.5,'#2a0a28',.8) for x in range(562,648,9))))
if FASE==2:F.append(brush([(548,606),(538,618),(533,632)],9,.1,.6)+brush([(654,602),(666,612),(673,626)],9,.1,.6))   # broncio
F.append(brush([(540,612),(552,603),(576,606),(602,605),(630,604),(650,599),(664,605)],9,.25,.25)+brush(LS[:7],5.5,.3,.3)+brush([(562,610),(580,623),(604,629),(630,620),(644,606)],7,.3,.3)+brush([(578,640),(602,646),(626,638)],6,.35,.5)+brush([(538,618),(534,630)],5,.2,.7)+brush([(666,610),(671,622)],5,.2,.7))
F.append(f'<circle cx="652" cy="574" r="5.5" fill="{INK}"/>')   # neo
for x,y,n in((512,512,16),(694,508,12),(596,650,10)):F.append(dots(x,y,34,18,n,1.2,2.8,'#f2fbfb',.75))   # brina sugli zigomi
viso=f'<path d="{path(VQ)}" fill="{INK}" stroke="{INK}" stroke-width="18" stroke-linejoin="round"/>'+nel(''.join(F))
# ── cuffia: due foglie che nascono dalla nuca e si chiudono sulla fronte ──
CUFFIA=[Foglia([(650,692),(760,590),(780,430),(710,296),(590,232)],62,asim=.86,seme=36,pal=ME,piega=.05,cresp=9,pieghe=6,coppa=-.5,punta=.7,ombra=.25,becco=.25),
        Foglia([(548,692),(434,604),(406,440),(462,296),(600,218)],66,asim=1.12,seme=31,pal=ME,piega=.05,cresp=10,pieghe=6,coppa=-.5,punta=.7,ombra=.25,becco=.25)]
if FASE==1:
    CUFFIA=[Foglia([(604,226),(596,258),(588,300),(597,350)],84,seme=33,pal=ME,piega=.1,cresp=9,pieghe=3,cima=4,coppa=-.5,base=.75,punta=.8,ombra=.2,becco=.3),
            Foglia([(646,692),(744,590),(764,430),(698,292),(576,214)],66,asim=.92,seme=36,pal=ME,piega=.05,cresp=9,pieghe=6,coppa=-.5,punta=.75,ombra=.25,becco=.25),
            Foglia([(552,692),(450,604),(424,440),(476,290),(614,202)],70,asim=1.06,seme=31,pal=ME,piega=.05,cresp=10,pieghe=6,coppa=-.5,punta=.75,ombra=.25,becco=.25)]
# ── veste: foglie incrociate sul petto ──
if FASE<4:   # la testa sta piu' bassa: le foglie del petto sono piu' corte
    yv=lambda y:955-(955-y)*(1-DG/215);kv=1-DG/420;_F=Foglia;Foglia=lambda c,W,**k:_F([(x,yv(y)) for x,y in c],W*kv,**k)
VESTE=[Foglia([(530,955),(482,892),(436,812),(420,722)],100,seme=45,cresp=16,pieghe=5,coppa=-.3,ombra=.45,base=.5,piega=.25,pal=SC),
       Foglia([(690,955),(738,892),(782,812),(800,728)],96,seme=46,cresp=16,pieghe=5,coppa=-.3,ombra=.45,base=.5,piega=.25,pal=SC),
       Foglia([(612,960),(612,900),(609,840),(606,778)],100,seme=44,cresp=14,pieghe=4,cima=6,coppa=-.5,ombra=.5,base=.75,punta=.95,larga=.5,becco=.1,pal=CU),
       Foglia([(704,950),(676,884),(674,812),(716,742)],106,asim=1.16,seme=41,cresp=16,pieghe=5,coppa=-.45,base=.62,piega=.25,ombra=.3,pal=ME),
       Foglia([(504,950),(538,884),(540,812),(492,738)],112,asim=.86,seme=42,cresp=16,pieghe=5,coppa=-.45,base=.62,piega=.25,ombra=.3,pal=ME)]
MANTO=[Foglia([(735,905),(828,838),(930,822),(1016,872)],80,seme=51,cresp=18,pieghe=6,coppa=-.3,ombra=.45)]
COLA=Foglia([(478,912),(372,858),(262,880),(196,1010)],84,seme=52,cresp=18,pieghe=6,coppa=-.3,ombra=.45,becco=.2)   # questa scavalca il bordo
if FASE<4:
    Foglia=_F;COLA=None;m=dict(cresp=16,pieghe=5,coppa=-.3,ombra=.45,pal=ME)
    MANTO=[[],[_F([(712,925),(784,888),(856,884),(918,918)],50,seme=51,**m),_F([(496,925),(420,890),(346,886),(284,922)],52,seme=52,**m)],[_F([(724,915),(808,862),(894,850),(970,894)],66,seme=51,**m),_F([(486,915),(400,866),(314,858),(236,906)],68,seme=52,**m)],[_F([(735,905),(828,838),(926,824),(1008,876)],78,seme=51,**m),_F([(478,912),(376,852),(278,846),(200,900)],80,seme=52,**m)]][FASE]
TESTA=lambda t:f'<g transform="translate(0 34) translate(600 660) scale(1.1) translate(-600 -660)">{t}</g>'
# cristalli di ghiaccio sulle punte della corona: schegge sfaccettate che crescono dalla brina
def scheggia(x,y,g,l,w):
    g=math.radians(g);f=lambda a,b:(x+math.cos(g)*a*l-math.sin(g)*b*w,y+math.sin(g)*a*l+math.cos(g)*b*w);A,B,C,D,E,M=f(-.12,-.36),f(.62,-.5),f(1,.06),f(.7,.5),f(-.12,.4),f(.66,-.04);K=f(-.12,.02);z=lambda P,c:f'<path d="{path(P)}" fill="{c}"/>'
    s1,s2=('#f6ffff','#7fb0cc') if math.sin(g+.9)<.35 else('#cfeaf2','#5a86ac');k=f'<path d="{path([A,B,C,D,E])}" fill="{INK}" stroke="{INK}" stroke-width="11" stroke-linejoin="round"/>'+z([A,B,M,K],s1)+z([B,C,M],'#ffffff')+z([C,D,M],'#a9d4e4')+z([K,M,D,E],s2)
    return k+brush([K,M],2.6,.2,.2,'#2c4a6a',.8)+brush([B,M,D],2.4,.2,.2,'#2c4a6a',.6)+brush([f(.05,-.22),f(.45,-.3)],3.4,.3,.4,'#ffffff',.95)
def punta(x,y,g,z,meno=0):
    t=''.join(scheggia(x+dx*z,y+dy*z,g+d,z*l,z*w) for d,l,w,dx,dy in(((-30,1.15,.46,-.06,.04),(27,1.0,.42,.1,.04),(0,1.6,.52,0,.06)) if meno else ((-46,.8,.36,-.1,.08),(44,.72,.34,.12,.08),(-20,1.1,.4,-.04,.02),(22,1.0,.36,.08,.02),(2,1.5,.46,0,.06))))
    return t
die=''.join(o[:len(DIETRO)]);col=''.join(o[len(DIETRO)+len(CORONA):])
random.seed(17);cor=''
if FASE<4:cor=''.join(o[len(DIETRO):len(DIETRO)+len(CORONA)])
for f,g,z,t in()if FASE<4 else zip(CORONA,(-114,-64,-91),(40,38,50),o[len(DIETRO):len(DIETRO)+len(CORONA)]):
    x,y=f.p(.93,0);h=math.radians(g);cor+=punta(x,y,g,z,g!=-91)+t
    for u,v,l,d in((.95,-.5,.66,-20),(.97,.55,.6,18))[:2 if g==-91 else 1]:a,b=f.p(u,v);cor+=scheggia(a,b,g+d,z*l,z*l*.42)
    for _ in range(26):   # la brina sfuma dalla punta verso il basso
        u=1-abs(random.gauss(0,.11));v=random.uniform(-.8,.8);a,b=f.p(max(.6,u),v);cor+=brush([(a,b),(a+random.uniform(-5,5),b+random.uniform(4,9)),(a+random.uniform(-7,7),b+random.uniform(9,18))],random.uniform(3,7)*(u-.4)*1.5,.1,.8,random.choice(('#ffffff','#dff2f6','#b5dbe6')),.9)
corpo=f'<g transform="translate(0 {DG})">'*(FASE<4)+die+cor+TESTA('' if FASE==4 else f'<path d="{path(cr([(600,240),(700,300),(752,430),(736,560),(676,672),(600,712),(524,672),(462,560),(446,430),(500,300)],True))}" fill="{tinta(SC[0],.3)}"/>'+sf(600,650,120,50,tinta(SC[0],.12),.8,1))+col+TESTA(f'<g transform="rotate(-5 600 660)">{viso}</g>'+''.join(f.disegna(9,brina=.7) for f in CUFFIA))+'</g>'*(FASE<4)+''.join(f.disegna(9) for f in VESTE)+''.join(f.disegna(9) for f in MANTO)
if FASE==0:   # cavoletto: foglie strette una sull'altra, chiuse in cima; intorno due foglioline
    m=dict(coppa=-.75,ombra=.3,pal=ME,cresp=9,pieghe=4,cima=3,piega=.1,bolle=4)
    L=[_F([(566,930),(500,898),(440,890),(388,912)],38,seme=61,coppa=-.3,ombra=.4,pal=ME,cresp=10,pieghe=4),_F([(642,930),(706,896),(764,890),(816,914)],36,seme=62,coppa=-.3,ombra=.4,pal=ME,cresp=10,pieghe=4),
       _F([(604,950),(604,880),(606,800),(612,722)],96,seme=63,base=.7,punta=.55,becco=.35,**m),_F([(650,950),(692,890),(690,808),(606,736)],72,seme=64,base=.6,punta=.6,**m),_F([(556,950),(514,890),(518,806),(606,732)],76,seme=65,base=.6,punta=.6,**m),
       _F([(622,955),(632,900),(622,832),(582,774)],84,seme=66,base=.7,punta=.7,becco=.35,**m)]
    corpo=''.join(f.disegna(9,brina=.9) for f in L)
if FASE<4:corpo=f'<g transform="translate(602 916) scale({S0}) translate(-602 -916)">{corpo}</g>'
# ── cassetto della verdura ──
random.seed(7)
FR=[(178,934),(300,942),(460,946),(610,947),(770,945),(920,941),(1022,932),(1016,985),(1000,1060),(984,1118),(962,1146),(900,1158),(760,1163),(600,1165),(430,1163),(300,1158),(240,1146),(218,1116),(200,1058),(184,985)]
PL=('#e2eef0','#8ea9b8','#2f4258');q=cr(FR,True);bordo_y=lambda x:947-13*((x-600)/422)**2
b=f'<path d="{path(q)}" fill="{PL[1]}"/>'+sf(330,1010,150,90,PL[0],.8)+sf(930,1080,130,120,PL[2],.9)+sf(600,1160,380,24,'#1a2234',.8,1)
LT=lambda x:1006+7*math.sin(x*.021)+5*math.sin(x*.053+1)   # livello della terra, visto attraverso la plastica
b+=f'<g opacity=".9">'+clip([(204,LT(204))]+[(x,LT(x)) for x in range(210,1000,12)]+[(1000,1130),(960,1142),(600,1150),(240,1142),(208,1120)],f'<rect x="180" y="960" width="860" height="220" fill="#4a3432"/>'+terra(lambda x:(LT(x)+4,1146),205,1000,330,4,13)+sf(860,1100,200,90,'#1c1420',.7,1))+'</g>'
b+=brush([(x,LT(x)-1) for x in range(200,1006,20)],7,.05,.05,INK,.75)
for _ in range(34):
    x=random.uniform(225,975);b+=zolla(x,random.uniform(LT(x)+12,1128),random.uniform(9,19),random.choice(('#7d5238','#8d6245','#694331')))
b+=f'<path d="{path(q)}" fill="#a4bfcc" opacity=".17"/>'+sf(300,1040,60,110,'#dcecf0',.55,1)+sf(690,1110,150,30,'#c5dbe4',.35,1)
for x,y,l in((262,1000,120),(290,990,70),(936,1010,90)):b+=brush([(x,y),(x+6,y+l*.5),(x+16,y+l)],9,.4,.4,'#f6fcfc',.6)
for _ in range(26):x,y=random.uniform(230,980),random.uniform(1000,1140);l=random.uniform(20,60);b+=brush([(x,y),(x+l*.5,y-l*.2),(x+l,y-l*.3)],random.uniform(1.6,3),.3,.5,'#eaf4f6',.5)   # graffi
b+=hatch([(1010,960),(1004,1050),(970,1140)],[(930,970),(926,1060),(900,1140)],26,6,.05,lo=.3,hi=.9)+hatch([(260,1156),(600,1164),(940,1156)],[(262,1130),(600,1138),(936,1126)],60,6,.03,lo=.3,hi=1)
# maniglia: una conca scavata nella plastica
MA=[(452,1040),(520,1034),(606,1033),(690,1034),(756,1041),(748,1072),(724,1096),(660,1103),(604,1104),(546,1103),(486,1096),(460,1072)];mq=cr(MA,True)
b+=brush([(x,y+7) for x,y in MA[4:]+MA[:1]],16,.2,.2,'#eef7f8',.75)+f'<path d="{path(mq)}" fill="#24304a"/>'+clip(mq,sf(604,1040,170,20,'#0b0c18',.95,1)+sf(570,1094,130,14,'#7f9db0',.85,1)+hatch([(470,1042),(604,1036),(740,1042)],[(474,1080),(604,1080),(736,1080)],30,6,.03,lo=.3,hi=.9))+brush(MA,11,closed=True)
# bollino da frutta: ovale stampato male, consumato, un angolo che si stacca
bo=lambda a,k=1:(322+math.cos(a)*58*k*math.cos(-.2)-math.sin(a)*41*k*math.sin(-.2),1082+math.cos(a)*58*k*math.sin(-.2)+math.sin(a)*41*k*math.cos(-.2))
BL=[bo(-.02+i/15*5.2,1+random.uniform(-.025,.025)) for i in range(16)];bq=cr(BL,False);A_,B_=BL[0],BL[-1];bt=lambda x,y:bo(math.atan2(y/41,x/58),math.hypot(x/58,y/41))
b+=f'<path d="{path([(x+5,y+8) for x,y in bq])}" fill="#0f1020" opacity=".55" filter="url(#b0)"/><path d="{path(bq)}" fill="#e6b13a"/>'+clip(bq,sf(300,1060,34,20,'#ffdf83',.9,1)+sf(350,1106,40,20,'#8f5a1e',.85,1)+brush([bo(i/20*6.283,.84) for i in range(20)],4,closed=True,c='#7a2347')
  +shape([bt(-30,14),bt(-34,-12),bt(-18,0),bt(-11,-20),bt(0,-3),bt(12,-20),bt(18,0),bt(34,-12),bt(29,14),bt(0,18)],'#7a2347')+brush([bt(-25,9),bt(0,12),bt(25,9)],3.4,.2,.2,'#f3cf74')+''.join(f'<circle cx="{bt(x,y)[0]:.0f}" cy="{bt(x,y)[1]:.0f}" r="4" fill="#7a2347"/>' for x,y in((-35,-16),(-11,-24),(12,-24),(35,-16)))
  +''.join(brush([(x,y),(x+random.uniform(8,22),y-random.uniform(1,7))],random.uniform(2,4),.3,.5,'#f7e7b8',.8) for x,y in[(random.uniform(268,370),random.uniform(1050,1118)) for _ in range(9)]))+brush(BL,7,.03,.03)
def specchio(p):   # l'arco mancante ribaltato sulla linea di piega
    dx,dy=B_[0]-A_[0],B_[1]-A_[1];t=((p[0]-A_[0])*dx+(p[1]-A_[1])*dy)/(dx*dx+dy*dy);m=(A_[0]+dx*t,A_[1]+dy*t);return (m[0]*1.9-p[0]*.9,m[1]*1.9-p[1]*.9)
AR=[specchio(bo(-.02-i/8*1.08)) for i in range(9)];AR[0]=A_;AR[-1]=B_;ar=cr(AR,False)
b+=f'<path d="{path([(x-3,y+6) for x,y in ar])}" fill="#3a1420" opacity=".6" filter="url(#b0)"/><path d="{path(ar)}" fill="#f3ead2"/>'+clip(ar,sf(A_[0]*.5+B_[0]*.5,A_[1]*.5+B_[1]*.5,26,9,'#a8977a',.8,0)+sf(AR[4][0],AR[4][1],16,8,'#ffffff',.9,0))+brush(AR,5.5,.1,.1)+brush([A_,((A_[0]+B_[0])/2+2,(A_[1]+B_[1])/2-2),B_],6,.05,.05)
# crepa rattoppata col nastro
b+=brush([(846,948),(858,984),(842,1010),(866,1046),(858,1072)],7,.1,.6)+brush([(858,984),(884,1000)],5,.1,.7)+brush([(842,1010),(822,1026)],5,.1,.7)
fronte=clip(q,b)+brush(FR,19,.02,.02,closed=True)
# interno: parete di fondo, terra che gira attorno al torsolo e alle foglie
QB=cr([(232,868),(420,858),(600,855),(780,858),(966,866),(1012,930),(770,945),(600,947),(430,945),(186,930)],True)
fondo=lambda x:866-10*math.cos((x-600)/420*1.5)
dietro=f'<path d="{path(QB)}" fill="#3a2520" stroke="{INK}" stroke-width="24" stroke-linejoin="round"/>'+clip(QB,terra(lambda x:(fondo(x),940),190,1010,520,3,9)+sf(600,880,340 if FASE==4 else(130,250,300,330)[FASE],26,'#120a10',.75,1))
if FASE<4:   # il fondo del cassetto si vede: bordo di plastica, e brina sulla terra
    LB=[(188,934),(206,902),(228,874)]+[(252+i*38.7,863-9*math.cos((i-9)/9*1.4)) for i in range(19)]+[(972,872),(994,900),(1012,930)];dietro+=clip(QB,''.join(brush([(x,y),(x+a,y-b),(x+2*a,y+b)],w,.3,.5,c,.85) for x,y,a,b,w,c in[(random.uniform(200,1000),random.uniform(874,934),random.uniform(4,11),random.uniform(1,4),random.uniform(3,6),random.choice(('#f2fbfb','#c6e2ea','#9cc4d4'))) for _ in range((150,110,70,40)[FASE])]))+brush(LB,27,.01,.01,mn=.9)+brush(LB,14,.01,.01,PL[1],mn=.9)+brush([(x,y-3) for x,y in LB[2:15]],4,.2,.4,'#f2fafa',.9)+brush(LB[14:],6,.4,.1,'#3a506a',.8)
def attacco(x):   # dove le foglie entrano nella terra: tre conche, una per ciascun gruppo
    return max([908+0*x]+[Y+D*math.sqrt(max(0,1-((x-c)/w)**2)) for c,w,Y,D in((602,128 if FASE==4 else(112,96,108,120)[FASE],908,16),)])+2.5*math.sin(x*.07)+2*math.sin(x*.19+1)
XS=list(range(420,800,8));DT=[(XS[0],960)]+[(x,attacco(x)+8*max(0,abs(x-602)-150)/40) for x in XS]+[(XS[-1],960)]
davanti=clip(QB,sf(602,918,170,16,'#120a10',.8,1)+clip(DT,f'<path d="{path(DT)}" fill="#3a2520"/>'+terra(lambda x:(attacco(x)+3,946),424,790,170,4,10))+''.join(zolla(x,attacco(x)+random.uniform(-4,5),random.uniform(4,10)) for x in[random.uniform(450,760) for _ in range(52)]))
# ghiaccio: una crosta che ha mangiato il bordo e cola in ghiaccioli
def ghiaccio(x0,x1,alt,gocce,seme):
    R=random.Random(seme);up=[];x=x0
    while x<x1:t=(x-x0)/(x1-x0);up.append((x,bordo_y(x)-(4+alt*R.uniform(.45,1.15))*math.sin(max(.08,min(1,t*4,(1-t)*4))*1.57)));x+=R.uniform(16,30)
    up.append((x1,bordo_y(x1)+2));giu=[];gc=sorted(gocce,reverse=True)
    for i,(gx,l,w) in enumerate(gc):
        b_=bordo_y(gx)+18+R.uniform(-3,5);giu+=[(gx+w,b_),(gx+w*.5,b_+l*.35),(gx+w*.16,b_+l*.8),(gx,b_+l),(gx-w*.22,b_+l*.78),(gx-w*.55,b_+l*.34),(gx-w,b_+R.uniform(-3,3))]
    P=up+giu;Q=cr(P,True,8);r=f'<path d="{path([(x+7,y+12) for x,y in Q])}" fill="#0d1022" opacity=".5" filter="url(#b2)"/><path d="{path(Q)}" fill="{INK}" stroke="{INK}" stroke-width="13" stroke-linejoin="round"/><path d="{path(Q)}" fill="#a9cbdc"/>'
    c=''.join(sf(x,y+9,20,8,'#f8ffff',.95,1) for x,y in up)+''.join(sf(x+R.uniform(-8,8),bordo_y(x)+14,18,8,'#6f97b6',.7,1) for x,_ in up)
    for gx,l,w in gc:
        b_=bordo_y(gx)+16;c+=sf(gx+w*.35,b_+l*.4,w*.35,l*.5,'#557fa4',.85,0)+brush([(gx-w*.35,b_-6),(gx-w*.2,b_+l*.4),(gx-w*.04,b_+l*.86)],w*.36,.2,.5,'#ffffff',.95)+brush([(gx+w*.12,b_+4),(gx+w*.12,b_+l*.5)],2.6,.3,.6,'#2c4a6a',.6)
    for _ in range(int((x1-x0)/9)):x=R.uniform(x0+8,x1-8);y=bordo_y(x)+R.uniform(-alt*.7,16);c+=brush([(x,y),(x+R.uniform(4,12),y+R.uniform(-5,5)),(x+R.uniform(12,20),y+R.uniform(-2,9))],R.uniform(2,4),.3,.5,R.choice(('#ffffff','#4f7698','#e4f6fa')),.75)
    return r+clip(Q,c)
def orlo():   # labbro di plastica del cassetto
    L=[(176+i*(848/24),bordo_y(176+i*(848/24))-3) for i in range(25)];return brush(L,34,.02,.02,mn=.9)+brush(L,20,.02,.02,PL[1],mn=.9)+brush([(x,y-5) for x,y in L[:19]],6,.1,.5,'#f2fafa',.95)+brush([(x,y+6) for x,y in L[8:]],6,.4,.1,'#3a506a',.9)
gh=ghiaccio(330 if FASE==4 else 194,560,26,([] if FASE==4 else[(220,34,11),(258,74,15),(296,28,11),(328,52,13)])+[(362,44,13),(396,92,17),(432,30,11),(470,62,15),(512,26,12),(538,40,10)],3)+ghiaccio(664,1010,30,[(692,30,11),(728,70,15),(766,34,12),(806,112,18),(850,46,13),(892,78,16),(930,30,12),(966,60,14),(992,26,9)],5)
cola=COLA.disegna(9) if FASE==4 else ''
tutto=dietro+corpo+davanti+fronte+orlo()+gh+cola
F_='<filter id="{}" x="-60%" y="-60%" width="220%" height="220%"><feGaussianBlur stdDeviation="{}"/></filter>'
AL=f'<filter id="al" x="-5%" y="-5%" width="110%" height="110%" color-interpolation-filters="sRGB"><feGaussianBlur in="SourceAlpha" stdDeviation="6" result="a"/><feComponentTransfer in="a" result="i"><feFuncA type="linear" slope="16" intercept="-2.6"/></feComponentTransfer><feFlood flood-color="{INK}"/><feComposite in2="i" operator="in" result="ne"/><feMerge><feMergeNode in="ne"/><feMergeNode in="SourceGraphic"/></feMerge></filter>'
open('strati/regina'+('' if FASE==4 else f'-{FASE}')+'.svg','w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 1200" width="1200" height="1200"><defs>{F_.format("b0",4)}{F_.format("b1",9)}{F_.format("b2",6)}{F_.format("b3",34)}{AL}</defs><g transform="translate(18 14) scale(.97)" filter="url(#al)">{tutto}</g></svg>')
