from china import *
random.seed(41)
SK,SH,DK,HI,HH,RIM='#5e8a72','#3b6457','#213f3c','#8db58a','#cfe0b0','#b6f04a'
SP,SPD,SPL='#d9c48c','#8d6f3e','#fbf0c8'
o=[];CX=598
def clip(i,P,c):return f'<clipPath id="{i}"><path d="{path(cr(P,True))}"/></clipPath><g clip-path="url(#{i})">{c}</g>'
def tr(P,c,s=''):return f'<path d="{path(cr(P,True))}" fill="{c}" {s}/>'
HEAD=[(566,128),(640,118),(716,142),(786,190),(842,264),(880,356),(900,462),(906,570),(898,680),(902,780),(880,870),(838,940),(800,1010),(790,1090),(404,1090),(394,1010),(350,946),(306,868),(290,772),(298,672),(288,566),(296,458),(322,350),(368,258),(428,186),(494,146)]
def costa(k,t):   # punto sulla superficie: k = spicchio (-4..4), t = 0 cima .. 1 collo
    s=math.sin(k*.375);w=(math.sin(min(1,t*1.55)*math.pi/2)**.72)*304*(1-.13*max(0,(t-.72)/.28)**2);return (CX+6+s*w+math.sin(t*5+k)*7,132+t*960-abs(k)*7*(1-t))
def spina(x,y,a,l,w=8):
    b=random.uniform(-.14,.14);p=[(x,y),(x+math.cos(a+b)*l*.5,y+math.sin(a+b)*l*.5),(x+math.cos(a)*l,y+math.sin(a)*l)]
    return brush(p,w+5,.01,.97,'#2a1f1c',mn=.16)+brush(p,w,.01,.98,random.choice([SP,SP,'#c2a868']),mn=.08)+brush([(q[0]-1,q[1]-1) for q in p],w*.4,.01,.9,SPL,mn=.05)
def areola(x,y,n,l,verso=None,sp=2.6,z=1):
    # ciuffo irregolare: una spina lunga, le altre corte e a ventaglio, ombra sulla pelle
    v=verso if verso is not None else random.uniform(0,6.283);s=f'<ellipse cx="{x+5}" cy="{y+7}" rx="{17*z}" ry="{12*z}" fill="{DK}" opacity=".6" filter="url(#b1)"/>';L=sorted((random.uniform(-.5,.5)*sp for _ in range(n)))
    for i,d in enumerate(L):s+=spina(x+random.uniform(-4,4),y+random.uniform(-3,3),v+d,l*(1.5 if i==n//2 else random.uniform(.5,.95)),(5.5 if i==n//2 else 4)*z)
    return s+dots(x,y,9*z,7*z,8,2*z,4.5*z,'#e9dcb4')+dots(x+2,y+3,8*z,6*z,6,1.6,3,SPD)
# ── giaccone
SPA=[(330,930),(214,962),(104,1024),(44,1108),(16,1290),(1184,1290),(1158,1112),(1090,1020),(984,958),(868,928)]
j=tr(SPA,'#7d5429')
for x,y,rx,ry,c,q in[(180,1060,130,90,'#a8763a',.9),(1040,1100,150,130,'#4b3018',.95),(600,1200,240,120,'#3a2614',.9)]:j+=f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="{c}" opacity="{q}" filter="url(#b)"/>'
j+=shape([(60,1080),(130,1026),(230,990),(180,1030),(110,1090),(60,1150)],'#c99650')+shape([(1010,990),(1090,1040),(1170,1140),(1200,1290),(1060,1290),(1080,1140)],'#3a2614','opacity=".8"')
for P,w in[([(120,1290),(150,1180),(120,1090)],12),([(200,1290),(214,1190),(176,1120)],7),([(1066,1290),(1040,1180),(1072,1090)],13),([(980,1290),(972,1200),(1012,1130)],8),([(60,1200),(100,1210),(150,1180)],7),([(1090,1190),(1130,1204),(1180,1180)],7),([(250,1120),(236,1180),(260,1290)],6)]:j+=brush(P,w,.3,.5)
j+=hatch([(26,1120),(100,1036),(214,972)],[(70,1180),(150,1090),(250,1030)],24,6)+hatch([(1180,1120),(1090,1030),(980,968)],[(1110,1200),(1040,1100),(930,1040)],28,7)
for _ in range(34):
    x,y=random.choice([(random.uniform(40,280),random.uniform(1060,1200)),(random.uniform(940,1180),random.uniform(1060,1200))]);j+=brush([(x,y),(x+random.uniform(6,22),y+random.uniform(-8,8)),(x+random.uniform(18,44),y+random.uniform(-10,14))],random.uniform(2.4,4.5),.4,.6,random.choice(['#c99650',INK,'#4b3018']),.8)
o.append(clip('gi',SPA,j)+brush(SPA[:5],20,.05,.05)+brush(SPA[5:],22,.05,.05)+brush([(876,914),(988,944),(1108,1008),(1200,1100)],8,.2,.2,RIM,.85))
# toppa col numero
o.append(f'<g transform="translate(1046 1132) rotate(9)">'+shape([(-58,-40),(4,-46),(58,-38),(62,6),(54,44),(-6,48),(-60,40),(-64,0)],'#8a3226',f'stroke="{INK}" stroke-width="11"')+shape([(-46,-30),(0,-36),(30,-32),(-20,-22),(-48,10)],'#b4513a')+brush([(-26,-22),(-27,2),(-24,24)],11,.1,.2,'#f1e2b8')+brush([(14,-24),(-8,0),(-22,4)],10,.1,.2,'#f1e2b8')+brush([(-16,2),(2,8),(18,26)],10,.1,.2,'#f1e2b8')+''.join(brush([(x,y),(x+dx,y+dy)],4,.1,.1,'#e8c878') for x,y,dx,dy in((-52,-34,10,-2),(-24,-38,11,-1),(8,-40,11,1),(36,-36,10,2),(-50,38,10,3),(-20,44,11,1),(14,44,11,-1),(38,40,9,-2)))+'</g>')
o.append('<g transform="translate(150 1150) rotate(-12)">'+f'<circle r="66" fill="{INK}"/>'+shape([(math.cos(a)*57*random.uniform(.96,1.03),math.sin(a)*57*random.uniform(.96,1.03)) for a in[k*.5236 for k in range(12)]],'#2f3f63')+shape([(10,-54),(48,-20),(50,24),(16,54),(34,10)],'#1e2742')+dots(0,-10,46,40,14,1.6,3.6,'#f3dc9a')+shape([(-22,-2),(22,-2),(16,34),(-16,34)],'#b4643a',f'stroke="{INK}" stroke-width="7"')+shape([(-26,-12),(26,-12),(26,2),(-26,2)],'#d08850',f'stroke="{INK}" stroke-width="6"')+brush([(0,-12),(-2,-26),(3,-42)],12,.05,.2)+brush([(0,-12),(-2,-26),(3,-42)],6,.05,.2,'#8db58a')+brush([(-54,14),(-20,30),(30,22),(56,-10)],13,.1,.3)+brush([(-54,14),(-20,30),(30,22),(56,-10)],6,.1,.3,'#dfae4c')+''.join(brush([(math.cos(a)*61,math.sin(a)*61),(math.cos(a+.1)*61,math.sin(a+.1)*61)],5,.1,.1,'#c79a3a') for a in[k*.2618 for k in range(24)])+'</g>')
# ── maglia e collo
o.append('<path d="M380 960H820L900 1290H300Z" fill="#2f2838"/>'+brush([(400,1030),(446,1130),(520,1190),(604,1208),(692,1186),(756,1124),(796,1030)],15,.1,.1)+hatch([(410,1060),(600,1212),(790,1060)],[(400,1120),(600,1262),(800,1120)],30,5,0,c='#574a5e'))
# ── testa
f=tr(HEAD,SK)
for x,y,rx,ry,c,q in[(430,360,120,190,HI,.85),(820,620,150,420,SH,.95),(600,1050,240,90,DK,.9),(470,720,80,60,'#8d7a52',.45),(720,720,80,60,'#6a5a48',.45),(600,230,150,60,'#7fa58a',.6),(600,900,120,60,'#7a9a78',.45)]:f+=f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="{c}" opacity="{q}" filter="url(#b)"/>'
# ogni costa e' un volume: solco scuro, fianco in ombra, dorso chiaro
def tratto(k,a,b,n=9):return [costa(k,a+(b-a)*i/(n-1)) for i in range(n)]
for k in(-3.5,-2.5,-1.5,-.5,.5,1.5,2.5,3.5):
    a,b=(.02,1) if abs(k)>2 else (.02,.33+.03*abs(k))
    f+=brush(tratto(k+.16,a,b),46 if abs(k)<3 else 30,.3,.35 if b<1 else .02,SH,.9)+brush(tratto(k+.06,a,b),24,.3,.4 if b<1 else .02,DK,.95)
for k in(-3,-2,-1,0,1,2,3):
    b=.95 if abs(k)>2 else .30
    f+=brush(tratto(k-.2,.05,b),22 if k<1 else 11,.4,.6,HI,.9)+brush(tratto(k-.26,.09,b*.8),8 if k<1 else 0.1,.4,.7,HH,.95)
# arcata, orbite, zigomi, mento
f+=(shape([(372,560),(420,500),(520,506),(570,560),(560,626),(480,648),(396,632)],DK)+shape([(640,556),(690,500),(792,498),(838,552),(816,626),(730,648),(650,622)],DK)
 +shape([(344,470),(420,428),(520,442),(596,486),(676,438),(780,420),(864,462),(856,520),(780,500),(690,514),(604,556),(516,520),(420,508),(352,528)],SK)
 +shape([(360,470),(430,436),(520,452),(580,488),(510,476),(430,468),(368,494)],HI)+shape([(392,460),(440,446),(500,456),(440,458)],HH)+shape([(690,462),(770,440),(836,462),(770,462),(700,484)],HI,'opacity=".7"')
 +shape([(330,680),(392,664),(478,682),(500,730),(440,770),(362,752)],HI,'opacity=".85"')+shape([(360,690),(410,680),(460,694),(410,704)],HH)
 +shape([(716,690),(800,668),(866,684),(850,750),(770,776)],SK)+shape([(740,740),(830,730),(880,700),(884,800),(820,880),(760,840)],DK,'opacity=".75"')+shape([(330,770),(420,790),(446,860),(400,900),(340,860)],SH)
 +shape([(500,900),(560,880),(640,882),(704,900),(690,966),(604,990),(520,968)],SK)+shape([(520,910),(566,894),(610,902),(570,922),(530,930)],HI)+shape([(620,900),(700,904),(700,970),(620,992)],SH)+shape([(400,980),(600,1026),(800,980),(800,1100),(400,1100)],DK))
f+=(hatch([(880,360),(904,520),(900,680),(890,830),(800,1000)],[(800,390),(822,540),(810,690),(790,820),(712,940)],54,7,.1)
 +hatch([(296,480),(294,620),(300,800),(360,940)],[(336,490),(338,620),(350,780),(430,900)],26,6,-.08)+hatch([(420,970),(600,1012),(780,970)],[(424,1060),(600,1090),(776,1060)],26,7,.02)
 +hatch([(560,500),(602,560),(604,600)],[(520,520),(566,580),(570,620)],8,5,.05)+hatch([(640,506),(612,560),(616,600)],[(690,524),(650,584),(650,622)],8,5,.05)+hatch([(640,972),(690,950),(720,910)],[(600,930),(650,916),(684,890)],9,5,.05))
f+=dots(430,840,60,60,30,3,9,'#8d7a52',.6)+dots(760,360,60,80,26,3,10,DK,.5)+dots(470,300,50,60,16,3,8,HH,.5)+dots(560,1000,160,40,40,2,5,INK,.6)
# solchi a china, sopra i volumi
for k in(-3.5,-2.5,-1.5,-.5,.5,1.5,2.5,3.5):
    if abs(k)>2:f+=brush(tratto(k,.03,.36),13,.2,.3)+brush(tratto(k,.52 if k<0 else .5,.99),12,.35,.05)
    else:f+=brush(tratto(k,.03,.335+.02*abs(k)),12,.2,.45)
f+=brush([(660,132),(780,196),(856,300),(886,440),(896,580),(888,700),(892,790),(864,880),(822,950)],8,.4,.5,RIM,.75).replace('<path','<path transform="translate(3 0)"')
o.append('<g transform="rotate(-3 600 1000)">')
# ── polloni ai lati, come orecchie da pugile
def pollone(cx,cy,r,s,i):
    P=[(cx+math.cos(a)*r*(1.0+.10*math.sin(a*3+i)),cy+math.sin(a)*r*1.18*(1+.07*math.cos(a*2+i))) for a in[k*math.pi/6 for k in range(12)]];q=tr(P,SK if s<0 else SH)+f'<ellipse cx="{cx+r*.5}" cy="{cy+r*.4}" rx="{r*.7}" ry="{r}" fill="{DK}" opacity=".8" filter="url(#b1)"/>'
    for k in(-1.4,-.5,.5,1.4):q+=brush([(cx+s*r*.2,cy-r*1.1),(cx+k*r*.62,cy),(cx-s*r*.1,cy+r*1.15)],10,.3,.3)+brush([(cx+s*r*.2-6,cy-r),(cx+k*r*.62-10,cy),(cx-s*r*.1-6,cy+r)],7,.4,.5,HI if s<0 else SK)
    u=''.join(areola(cx+math.cos(a)*r*.86,cy+math.sin(a)*r*1.0,4,38,a,1.5,.8) for a in((2.4,3.2,4.0,4.8) if s<0 else (-1.5,-.7,.1,.9)))
    return clip(f'po{i}',P,q)+brush(P,15,closed=True)+u
o.append(pollone(270,596,56,-1,1)+pollone(284,690,34,-1,2)+pollone(926,580,50,1,3))
# spine sul profilo, dietro il contorno
Q=cr(HEAD,True);n=len(Q)
for i in range(8,n-8,15):
    x,y=Q[i];u,v=Q[(i+3)%n],Q[i-3];a=math.atan2(v[0]-u[0],-(v[1]-u[1]))
    if y<930 and not(520<y<740 and x<330) and not(520<y<650 and x>860):o.append(areola(x,y,3,46,math.atan2(y-560,(x-600)*1.5),1.2,.95))
o.append(clip('te',HEAD,f)+brush(HEAD,22,closed=True))
# spine sul dorso delle coste
for k in(-3,-2,-1,0,1,2,3):
    T=[.08,.17,.26,.345] if abs(k)<2.5 else [.1,.2,.3,.4]
    if abs(k)==3:T+=[.68,.78,.88]
    for t in T:
        x,y=costa(k,t+(abs(k)%2)*.04)
        if y<455-(40 if abs(k)<1 else 0) or abs(k)==3:o.append(areola(x,y,random.randint(4,5),40+t*26,-1.2+k*.12+(2.6 if y>600 else 0),3.4,.95))
# ── occhi: uno pesto, mezzo chiuso
random.seed(6);pal=('#4d7564','#7fa886')
o.append(occhio(474,574,74,50,6,25,'#a9ccd4','#3f6574',(9,8),-1,1.1,1,pal)+occhio(728,570,76,54,-6,26,'#a9ccd4','#3f6574',(-1,6),1,1.1,2,pal))
o.append(shape([(392,560),(420,526),(480,516),(536,536),(556,566),(500,556),(440,560),(400,578)],'#6b5470')+shape([(410,552),(436,530),(484,524),(520,534),(470,536),(430,548)],'#927596')+brush([(384,582),(420,566),(474,562),(526,568),(562,584)],17,.2,.2)+brush([(396,548),(430,524),(482,514),(532,530)],7,.4,.4)+shape([(410,632),(470,650),(530,636),(510,664),(450,668),(416,654)],'#6b5470','opacity=".8"')+brush([(408,640),(466,664),(534,646)],8,.4,.4)+brush([(424,662),(470,680),(516,670)],5,.4,.4))
# arcate pesanti, una spezzata dalla cicatrice
o.append(brush([(348,520),(420,500),(510,512),(578,556),(600,584)],27,.3,.3)+brush([(856,508),(786,490),(694,504),(628,552),(608,584)],27,.3,.3)+brush([(360,476),(430,440),(520,452),(588,496)],9,.4,.4)+brush([(850,462),(774,430),(684,448),(618,492)],9,.4,.4)+brush([(588,470),(596,510),(590,548)],10,.4,.4)+brush([(616,468),(612,510),(618,546)],10,.4,.4)+brush([(560,452),(576,480),(578,504)],6,.4,.4))
o.append(brush([(786,392),(772,450),(782,502),(768,536)],20,.3,.3,'#b9a77c')+brush([(780,392),(766,450),(776,502),(762,536)],5,.3,.3)+brush([(794,396),(781,450),(791,500)],4,.3,.3)+hatch([(762,410),(756,450),(764,490)],[(806,404),(800,446),(808,486)],4,6,0,lo=1,a=.2,b=.2))
# ── naso rotto: scende e poi devia
o.append(shape([(572,540),(588,620),(566,680),(530,724),(546,762),(600,768),(660,764),(700,736),(684,692),(650,668),(640,600),(628,540)],SK)+shape([(630,540),(646,610),(660,668),(696,700),(704,740),(656,768),(612,770),(640,730),(626,670)],SH)+shape([(590,560),(604,620),(598,668),(620,700),(628,650),(618,590)],HI)+shape([(578,690),(604,684),(628,700),(610,722),(584,718)],HI)+shape([(588,696),(608,692),(616,702),(596,708)],HH)
 +brush([(574,560),(588,620),(566,676),(530,716),(532,752),(560,764)],14,.4,.3)+brush([(640,566),(646,616),(664,668),(698,700),(702,744),(672,766)],15,.4,.3)+shape([(556,752),(578,738),(598,752),(586,772),(562,770)],INK)+shape([(636,756),(654,738),(680,746),(674,768),(646,772)],INK)+hatch([(652,610),(676,668),(708,710)],[(628,640),(644,694),(670,736)],9,5,.05)+brush([(596,640),(612,646),(630,636)],7,.4,.4))
# cerotto
o.append('<g transform="translate(612 622) rotate(-13)">'+shape([(-86,-20),(-30,-26),(40,-24),(88,-18),(92,4),(84,24),(20,26),(-50,26),(-90,20)],'#d8b98a',f'stroke="{INK}" stroke-width="12" stroke-linejoin="round"')+shape([(-84,6),(0,12),(88,4),(82,22),(10,24),(-84,18)],'#a07c50')+shape([(-28,-22),(26,-22),(28,20),(-26,22)],'#eedcb0')+dots(0,0,20,15,10,2,3.4,'#a07c50')+dots(-62,-2,14,12,5,2,3.2,'#8d6f3e')+dots(62,-2,14,12,5,2,3.2,'#8d6f3e')+brush([(-88,-10),(-70,-4),(-88,8)],4)+'</g>')
# ── baffi: una massa di spine che scorre dal naso
def baffo(N,w0,w1,l0,l1,C,dy=0):
    s=''
    for i in range(N):
        u=(i+random.random())/N*2-1;x=610+u*166;y=778+abs(u)**1.7*44+dy+random.uniform(-10,10);a=math.pi/2-u*1.02+random.uniform(-.12,.12);l=random.uniform(l0,l1)*(1-.12*abs(u))
        p=[(x,y),(x+math.cos(a)*l*.5+u*9,y+math.sin(a)*l*.46),(x+math.cos(a)*l+u*30,y+math.sin(a)*l*.9)];s+=brush(p,random.uniform(w0,w1),.06,.95,random.choice(C),mn=.14)
    return s
o.append(shape([(500,890),(560,872),(610,878),(664,870),(716,884),(676,910),(612,916),(548,912)],'#5b5448')+shape([(556,892),(610,898),(664,888),(640,906),(590,908)],'#93907a')+brush([(530,916),(612,930),(694,912)],9,.4,.4)
 +shape([(420,842),(470,790),(560,762),(612,772),(668,760),(752,788),(806,836),(812,900),(750,884),(690,872),(612,880),(536,874),(470,890),(408,910)],INK)
 +baffo(70,16,24,84,112,[INK,'#4a3520'])+baffo(66,11,17,70,102,[SPD,'#6b5230'])+baffo(62,8,13,60,94,[SP,'#b89a60',SPD])+baffo(40,5,8,46,80,[SPL,SP])+baffo(24,3,5,50,90,[INK]))
o.append(brush([(520,772),(470,776),(424,812),(404,866)],10,.4,.5)+brush([(704,770),(756,772),(800,806),(820,858)],10,.4,.5))
# mento con fossetta e barba di aculei corti
o.append(brush([(612,944),(606,966),(612,986)],9,.4,.4)+brush([(520,966),(560,992),(612,1000),(666,990),(706,960)],8,.4,.4))
for _ in range(46):
    x=random.uniform(400,810);y=930+random.uniform(-30,60)-((x-606)/230)**2*50
    if not(560<x<660 and y>950):o.append(brush([(x,y),(x+random.uniform(-5,5),y+random.uniform(12,24))],5,.02,.95,random.choice([INK,INK,SP]),mn=.2))
# ── un fiore solo, un po' appassito
def petalo(a,l,w,c1,c2):
    q=lambda t,s:(456+math.cos(a)*l*t-math.sin(a)*w*s,178+math.sin(a)*l*t*.8+math.cos(a)*w*s)
    P=[q(0,-.2),q(.35,-.8),q(.75,-.9),q(1.02,-.25),q(.96,.3),q(.7,.85),q(.3,.7),q(0,.2)];return shape(P,c1,f'stroke="{INK}" stroke-width="11" stroke-linejoin="round"')+shape([q(.05,.0),q(.4,.1),q(.9,.1),q(.7,.75),q(.3,.6)],c2)+brush([q(.1,0),q(.5,-.06),q(.88,.02)],5,.1,.7)+brush([q(.2,-.3),q(.5,-.5),q(.76,-.5)],3.5,.2,.7,'#ffd9c0')
random.seed(9)
for i in range(9):o.append(petalo(-3.0+i*.39+random.uniform(-.1,.1),random.uniform(84,112),random.uniform(23,30),'#c4574e','#8a2f3c'))
for i in range(6):o.append(petalo(-2.8+i*.55+random.uniform(-.1,.1),random.uniform(52,70),20,'#e58a6c','#b04a48'))
o.append(petalo(2.5,86,24,'#b06050','#7a2f38')+''.join(brush([(456,176),(456+math.cos(a)*24,166+math.sin(a)*20),(456+math.cos(a)*36,160+math.sin(a)*30)],5,.1,.3,'#f0cc6c')+f'<circle cx="{456+math.cos(a)*37:.0f}" cy="{160+math.sin(a)*31:.0f}" r="5" fill="#f7e3a0" stroke="{INK}" stroke-width="3"/>' for a in[-2.9+k*.5 for k in range(7)]))
o.append('</g>')
# ── bavero di montone: lana disegnata a riccioli, non un bordo
BL=[(404,960),(352,926),(284,936),(220,988),(196,1060),(232,1130),(300,1180),(372,1240),(430,1290),(560,1290),(520,1200),(450,1110),(410,1030)];BR=[(800,956),(852,920),(924,930),(990,984),(1012,1060),(974,1134),(904,1182),(836,1240),(780,1290),(650,1290),(690,1200),(752,1110),(794,1030)]
def lana(P,i,m):
    Q=cr(P,True)[::5];xs=[p[0] for p in Q];ys=[p[1] for p in Q]
    def d(x,y):
        c=False
        for (a,b),(e,g) in zip(Q,Q[1:]+Q[:1]):
            if(b>y)!=(g>y) and x<(e-a)*(y-b)/(g-b)+a:c=not c
        return c
    c=tr(P,'#a8936e' if m else '#c9b68c')
    for N,w,C in((150,20,['#6e5a44','#8d7756']),(170,14,['#c9b68c','#b39f76','#8d7756'] if m else ['#dccb9f','#c9b68c','#b39f76']),(150,8,['#efe2bd','#dccb9f'] if not m else ['#dccb9f','#b39f76']),(120,4.5,['#4a382c','#6e5a44'])):
        for _ in range(N):
            x,y=random.uniform(min(xs),max(xs)),random.uniform(min(ys),min(1240,max(ys)))
            if not d(x,y):continue
            a=random.uniform(0,6.283);s=random.choice((-1,1));r=random.uniform(12,22);c+=brush([(x+math.cos(a+s*t*4.4)*r*(1-t*.72),y+math.sin(a+s*t*4.4)*r*(1-t*.72)) for t in[k/6 for k in range(7)]],w*random.uniform(.7,1.1),.2,.5,random.choice(C))
    c+=f'<ellipse cx="{420 if not m else 960}" cy="1140" rx="90" ry="170" fill="#2a1a1c" opacity=".55" filter="url(#b)"/>'
    b=''.join(brush([(x,y),(x+random.uniform(-16,16),y+random.uniform(-12,12)),(x+random.uniform(-22,22),y+random.uniform(-18,18))],15,.2,.6,'#dccb9f' if not m else '#a8936e') for x,y in cr(P,True)[::6] if y<1210)
    return brush(P,34,closed=True,j=.3)+b+clip(i,P,c)
o.append(lana(BR,'br',1)+lana(BL,'bl',0))
# medaglia al collo: secondo posto
o.append(brush([(440,1080),(520,1170),(596,1204)],15,.05,.02,mn=.9)+brush([(440,1080),(520,1170),(596,1204)],7,.05,.02,'#8a3226',mn=.9)+brush([(764,1078),(686,1168),(610,1204)],15,.05,.02,mn=.9)+brush([(764,1078),(686,1168),(610,1204)],7,.05,.02,'#6b241c',mn=.9))
sil=tr(SPA,'x').replace('fill="x"','')+'<g transform="rotate(-3 600 1000)">'+tr(HEAD,'x').replace('fill="x"','')+'<ellipse cx="270" cy="596" rx="56" ry="66"/><ellipse cx="284" cy="690" rx="34" ry="40"/><ellipse cx="926" cy="580" rx="50" ry="59"/></g>'+tr(BL,'x').replace('fill="x"','')+tr(BR,'x').replace('fill="x"','')
halo=f'<g fill="{INK}" stroke="{INK}" stroke-width="26" stroke-linejoin="round">{sil}</g>'
import re
Z=open('zorbo.py').read();fi=re.search(r'<filter id="b" .*?(?=\n<clipPath id="hl")',Z,re.S).group(0)
open('kaktus.svg','w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 1200" width="1200" height="1200"><defs>{fi}</defs><g transform="translate(30 -6) scale(.95)">{halo}<g filter="url(#gr)">{"".join(o)}</g></g></svg>')
