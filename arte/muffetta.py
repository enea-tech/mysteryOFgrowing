# Muffetta Timida: muffa aliena adulta che si tira il cappello sugli occhi, dentro un barattolo di latta
from china import *
from china import occhio
random.seed(17)
VI=[('#a487bd','#76558c','#432b55'),('#8f70ab','#62447a','#382348')]
VE=[('#b3bd6a','#7d8c42','#414f2c'),('#9aa957','#67793a','#354426'),('#c3c98c','#8d9a58','#4c5a35')]
def ciocca(x,y,L,rot,w,pal,bend=0,ink=7,fili=3,nero=None):
    ci=INK if (random.random()<.34 if nero is None else nero) else pal[2]
    # ciocca di pelo: punta sottile, base che si perde nelle altre
    a=math.radians(rot);S=[(x,y)];n=12
    for i in range(n):
        g=a+math.radians(bend)*((i+1)/n)**1.4;S.append((S[-1][0]+math.cos(g)*L/n,S[-1][1]+math.sin(g)*L/n))
    U=[];D=[]
    for i,(p,q) in enumerate(S):
        u=S[min(n,i+1)];v=S[max(0,i-1)];dx,dy=u[0]-v[0],u[1]-v[1];d=math.hypot(dx,dy) or 1;t=i/n;h=w/2*(math.sin(math.pi*min(1,(t*.82+.18)))**.8 if t<1 else 0)*(1.1-.55*t)
        U.append((p+dy/d*h,q-dx/d*h));D.append((p-dy/d*h,q+dx/d*h))
    A,B=(U,D) if U[n//2][0]+U[n//2][1]<D[n//2][0]+D[n//2][1] else (D,U)
    o=f'<path d="{path(U+D[::-1])}" fill="{ci}" stroke="{ci}" stroke-width="{ink}" stroke-linejoin="round"/><path d="{path(U+D[::-1])}" fill="{pal[1]}"/><path d="{path(A[:-1]+[at(S,.55),at(S,.2)])}" fill="{pal[0]}" opacity=".85"/><path d="{path(B[:-1]+[at(S,.7),at(S,.1)])}" fill="{pal[2]}" opacity=".6"/>'
    for k in range(fili):
        f=(k+1)/(fili+1)*1.5-.75;Q=[(S[i][0]+(U[i][0]-S[i][0])*f,S[i][1]+(U[i][1]-S[i][1])*f) for i in(1,4,7,10)];o+=brush(Q,max(1.8,w*.055),.3,.7,pal[2] if k%2 else pal[0],.75)
    return o
def dentro(P):
    Q=cr(P,True)
    def f(x,y):
        c=False;j=len(Q)-1
        for i in range(len(Q)):
            if (Q[i][1]>y)!=(Q[j][1]>y) and x<(Q[j][0]-Q[i][0])*(y-Q[i][1])/(Q[j][1]-Q[i][1])+Q[i][0]:c=not c
            j=i
        return c
    return f
def manto(P,passo,L,w,dire,pal,orl=1.0):
    # pelo su una forma: file sfalsate, dal basso in alto, così chi sta sopra copre
    d=dentro(P);xs=[p[0] for p in P];ys=[p[1] for p in P];o='';C=[]
    y=min(ys)
    while y<max(ys):
        x=min(xs)+random.uniform(0,passo)
        while x<max(xs):
            a,b=x+random.uniform(-.35,.35)*passo,y+random.uniform(-.35,.35)*passo
            if d(a,b):C.append((a,b))
            x+=passo
        y+=passo*.72
    return C
# ── gambi con le teste di spore ──
def gambo(P,r,w=17,tono=0,giu=0):
    p=VE[tono];Q=cr(P);x,y=P[-1];o=brush(P,w+13,.01,.05,mn=.7)+brush(P,w,.01,.05,p[1],mn=.7)+brush([(a-w*.2,b-w*.1) for a,b in P],w*.3,.05,.2,p[0])+brush([(a+w*.26,b+w*.1) for a,b in P],w*.26,.05,.2,p[2])
    for k in range(9):
        t=random.uniform(.12,.9);a,b=at(Q,t);s=random.choice((-1,1));o+=brush([(a+s*w*.4,b),(a+s*(w*.4+random.uniform(9,20)),b+random.uniform(-10,8))],5,.02,.8)
    # testa: sacca irregolare piena di granelli, aperta in basso con un collarino
    rot=math.degrees(math.atan2(Q[-1][1]-Q[-9][1],Q[-1][0]-Q[-9][0]))+90;k=[random.uniform(.9,1.1) for _ in range(9)]
    T=[(math.cos(i/9*6.283-1.57)*r*k[i]*(1 if i not in(4,5) else .8),math.sin(i/9*6.283-1.57)*r*k[i]*1.12-r*.75) for i in range(9)]
    o+=f'<g transform="translate({x:.0f} {y:.0f}) rotate({rot:.0f})">'
    for i in range(16):
        g=i/16*6.283+random.uniform(-.15,.15);o+=brush([(math.cos(g)*r*.95,math.sin(g)*r*1.05-r*.75),(math.cos(g)*r*random.uniform(1.15,1.34),math.sin(g)*r*random.uniform(1.18,1.4)-r*.75)],r*.13,.02,.8)
    o+=shape(T,'#b7a06a')+f'<clipPath id="t{id(P)}"><path d="{path(cr(T,True))}"/></clipPath><g clip-path="url(#t{id(P)})" >'
    ar=math.radians(-rot);lx,ly=math.cos(ar)*-.35-math.sin(ar)*-.4,math.sin(ar)*-.35+math.cos(ar)*-.4
    o+=f'<ellipse cx="{-lx*r*1.1:.0f}" cy="{-ly*r*1.1-r*.75:.0f}" rx="{r*.95:.0f}" ry="{r:.0f}" fill="#6d4b2c" opacity=".85"/><ellipse cx="{lx*r:.0f}" cy="{ly*r-r*.75:.0f}" rx="{r*.55:.0f}" ry="{r*.5:.0f}" fill="#e6d8a0" opacity=".8"/>'
    G=[(random.uniform(-1,1),random.uniform(-1.05,1.05)) for _ in range(int(r*1.5))]
    for u,v in G:
        if u*u+v*v<1.05:
            z=r*random.uniform(.07,.14);lum=(u*lx+v*ly)>.12;o+=f'<ellipse cx="{u*r:.1f}" cy="{v*r-r*.75:.1f}" rx="{z+2:.1f}" ry="{z+1.4:.1f}" fill="{INK}" opacity=".7"/><ellipse cx="{u*r:.1f}" cy="{v*r-r*.75:.1f}" rx="{z:.1f}" ry="{z*.85:.1f}" fill="{"#efe3b0" if lum else "#a27c48"}"/>'
    o+='</g>'+brush(T,r*.16+4,closed=True)+shape([(-r*.42,r*.2),(0,r*.34),(r*.42,r*.2),(r*.2,r*.5),(0,r*.42),(-r*.24,r*.52)],p[1])+brush([(-r*.42,r*.2),(-r*.24,r*.52),(0,r*.42),(r*.2,r*.5),(r*.42,r*.2)],7,.1,.1)+'</g>'
    return o
o=[]
G1=[([(440,800),(300,640),(170,520),(120,400)],52,20,1),([(430,700),(300,470),(232,330),(250,232)],36,16,1),([(430,820),(290,760),(190,730),(142,800)],28,14,1),([(480,420),(420,260),(350,170),(330,120)],24,12,0),([(780,700),(930,470),(1020,330),(1010,226)],56,21,0),([(800,820),(950,650),(1040,580),(1100,610)],33,15,1)]
for p,r,w,t in G1:o.append(gambo(p,r,w,t))
# ── corpo ──
COR=[(420,560),(372,680),(338,790),(326,880),(352,936),(430,930),(600,944),(770,930),(852,940),(880,880),(862,790),(826,680),(780,560),(600,520)]
o.append(shape(COR,'#262b1e'))
def dirc(x,y):return 90+(600-x)*(.12 if y<800 else .03)+random.uniform(-9,9)
C=manto(COR,27,0,0,0,0)+[(348+i*13.6+random.uniform(-6,6),884+random.uniform(-10,18)) for i in range(38)]
onda=lambda x,y:16*math.sin(x*.021+y*.013)+11*math.sin(x*.047-y*.02+1.3)
C.sort(key=lambda c:-c[1]+random.uniform(-30,30))
for x,y in C:
    t=(x-300)/600;p=VE[2] if t<.34 and random.random()<.7 else VE[1] if t>.62 else VE[0];L=random.choice((62,80,96,122))*random.uniform(.85,1.15);o.append(ciocca(x,y-22,L,dirc(x,y)+onda(x,y),random.uniform(13,25),p,onda(x+40,y)*1.6,5,2))
# ── faccia nell'ombra del cappello ──
FA=[(436,596),(420,680),(446,756),(520,800),(604,812),(690,800),(762,752),(786,676),(768,590),(600,560)]
o.append(shape(FA,'#4a5531')+shape([(660,600),(700,700),(660,808),(770,770),(800,680),(780,590)],'#333d27','opacity=".9"')+shape([(450,700),(470,760),(540,792),(560,770),(500,744)],'#8d9a52','opacity=".85"'))
for x,y in [p for p in cr(FA,True,9) if p[1]>640]:
    a=math.degrees(math.atan2(y-680,(x-604)));o.append(ciocca(x-math.cos(math.radians(a))*26,y-math.sin(math.radians(a))*26,random.uniform(40,78),a*.6+36+random.uniform(-10,10) if x>604 else (a if a>0 else a+360)*.6+36+random.uniform(-10,10),random.uniform(12,20),VE[1] if x>640 else VE[0],0,6,2))
OP=('#6e7a3d','#a3ac5c')
o.append(f'<g>{occhio(502,688,66,54,-13,27,"#d99a3a","#8a4518",(-16,8),1,.95,1,OP)}{occhio(698,684,72,60,13,29,"#d99a3a","#8a4518",(-18,8),-1,.95,2,OP)}</g>')
o.append(shape([(440,600),(470,640),(600,632),(740,628),(784,600),(760,570),(600,540),(450,560)],'#10130c','opacity=".55" filter="url(#b1)"'))
# sopracciglia di pelo, alzate al centro: imbarazzo, non rabbia
for P,p in(([(566,612),(530,618),(490,636),(446,660)],VE[0]),([(632,608),(672,614),(716,634),(764,660)],VE[1])):
    Q=cr(P)
    for i in range(15):
        a,b=at(Q,i/15);g=math.degrees(math.atan2(P[-1][1]-P[0][1],P[-1][0]-P[0][0]));o.append(ciocca(a,b+random.uniform(-4,4),random.uniform(26,40),g+random.uniform(-12,12)-(8 if P[0][0]>600 else -8),random.uniform(9,13),p,0,5,1,1 if i%3==0 else 0))
# occhiaie, rossore, bocca stretta
o.append(brush([(452,744),(498,760),(548,746)],6,.4,.5)+brush([(650,748),(702,762),(752,740)],6,.4,.5))
o.append('<ellipse cx="476" cy="772" rx="34" ry="15" fill="#a2505a" opacity=".5" filter="url(#b1)"/><ellipse cx="722" cy="772" rx="34" ry="15" fill="#8a3f50" opacity=".5" filter="url(#b1)"/>')
o.append(brush([(556,790),(578,781),(600,789),(624,780),(650,788)],12,.25,.3)+brush([(588,728),(582,742),(592,750)],7,.3,.5)+brush([(618,726),(626,740),(616,749)],7,.3,.5))
# ── cappello ──
CAP=[(250,656),(248,566),(300,452),(376,352),(452,262),(560,196),(690,176),(800,214),(872,306),(908,420),(956,530),(944,604),(860,618),(760,606),(690,590),(600,588),(500,610),(400,656),(310,690)]
o.append('<path d="%s" fill="#0d0812" opacity=".6" transform="translate(6 44)" filter="url(#b1)"/>'%path(cr(CAP,True)));o.append(shape(CAP,'#2b1a38'))
apx=(700,150)
def dirk(x,y):return math.degrees(math.atan2(y-apx[1],(x-apx[0])*1.0))+random.uniform(-8,8)
orlo=[p for p in cr(CAP[10:]+CAP[:1],False,7)]
C=[(x,y,0) for x,y in manto(CAP,31,0,0,0,0)]+[(x+k,y-26+k*.4,1) for x,y in orlo for k in(-9,9)]
C.sort(key=lambda c:-math.hypot(c[0]-apx[0],(c[1]-apx[1]))+random.uniform(-34,34))
for x,y,b in C:
    t=(x-260)/680;p=(VI[0] if random.random()<.8 else VI[1]) if t<.62 else (VI[1] if random.random()<.8 else VI[0]);d=dirk(x,y)
    if b:d=d*.45+90*.55+random.uniform(-9,9)
    d+=onda(x,y)*(.9 if not b else .5)
    # tre strati: base scura, ciocca, polvere di spore
    o.append(ciocca(x,y,random.choice((64,84,104,128))*random.uniform(.85,1.1)*(1 if not b else .72),d,random.uniform(16,29),p,onda(x+60,y)*1.4,5,2))
# chiazze di muffa chiara: lobi irregolari fusi insieme, bordo sfumato in peluria corta
ciuffo=[]
for g,L in((168,150),(150,128),(128,118),(108,96),(186,104),(70,84),(46,112),(28,92),(205,120),(222,84),(92,120)):ciuffo.append(ciocca(700+random.uniform(-26,22),200+random.uniform(-12,14),L,g+random.uniform(-10,10),random.uniform(17,25),VI[0] if g>100 else VI[1],random.uniform(-40,40),5,2))
random.shuffle(ciuffo);o.append(''.join(ciuffo))
for cx,cy,r,lob in((396,470,50,((0,0,1),(46,-34,.7),(-30,38,.6),(70,10,.42))),(560,306,40,((0,0,1),(-42,22,.62),(30,30,.5))),(690,452,40,((0,0,1),(34,40,.66),(-36,-20,.45))),(850,470,32,((0,0,1),(-16,-44,.6))),(566,520,20,((0,0,1),(26,-8,.6))),(800,300,22,((0,0,1),(18,26,.6)))):
    p=('#d3d8a0','#a3b071','#5f6d44') if cx<650 else ('#b3bd84','#7f8e56','#4a5836');m='';k=''
    for dx,dy,f in lob:
        R=r*f
        for _ in range(int(R*1.5)):
            g=random.uniform(0,6.283);e=random.uniform(.45,.95);x,y=cx+dx+math.cos(g)*R*e,cy+dy+math.sin(g)*R*e*.85;q=dirk(x,y)
            m+=brush([(x,y),(x+math.cos(math.radians(q))*R*.3,y+math.sin(math.radians(q))*R*.3),(x+math.cos(math.radians(q+18))*R*random.uniform(.5,.85),y+math.sin(math.radians(q+18))*R*random.uniform(.5,.85))],random.uniform(6,10),.02,.8,random.choice(p[:2]))
        k+=shape([(cx+dx+math.cos(i/8*6.283)*R*random.uniform(.55,.95),cy+dy+math.sin(i/8*6.283)*R*random.uniform(.5,.85)) for i in range(8)],p[0])
        k+=dots(cx+dx,cy+dy,R*.8,R*.7,int(R*.5)+3,1.6,5,p[2],.75)+dots(cx+dx-R*.2,cy+dy-R*.2,R*.6,R*.5,int(R*.4)+2,1.5,3.6,'#f6f4d8',.95)
    o.append(m+k)
# ── dita che tirano giù la tesa ──
def dito(P,w,p):
    Q=cr(P);x,y=P[-1];g=math.degrees(math.atan2(Q[-1][1]-Q[-6][1],Q[-1][0]-Q[-6][0]))
    r=brush(P,w+15,.12,.1,mn=.75)+brush(P,w,.12,.1,p[1],mn=.75)+brush([(a-w*.2,b) for a,b in P],w*.34,.1,.3,p[0])+brush([(a+w*.27,b+2) for a,b in P],w*.3,.1,.3,p[2])
    for t in(.3,.36,.62,.68):
        a,b=at(Q,t);r+=brush([(a-w*.36,b-3),(a,b+3),(a+w*.34,b-4)],5,.3,.4)
    r+=f'<g transform="translate({x:.0f} {y:.0f}) rotate({g-90:.0f})">'+shape([(-w*.27,-w*.62),(0,-w*.76),(w*.27,-w*.62),(w*.23,-w*.05),(0,w*.14),(-w*.23,-w*.05)],'#d8cf9f')+brush([(-w*.27,-w*.62),(0,-w*.76),(w*.27,-w*.62),(w*.23,-w*.05),(0,w*.14),(-w*.23,-w*.05)],5,closed=True)+brush([(-w*.1,-w*.5),(-w*.1,-w*.1)],4,.3,.5,'#fff6d2')+'</g>'
    return r
for P,w in(([(384,800),(336,740),(312,668),(326,606)],36),([(410,806),(376,740),(358,656),(372,584)],41),([(436,810),(418,744),(410,664),(422,600)],38)):o.append(dito(P,w,VE[0]))
for P,w in(([(778,800),(796,730),(806,640),(794,570)],37),([(806,800),(840,726),(856,628),(842,552)],40),([(832,804),(884,740),(906,652),(894,590)],35)):o.append(dito(P,w,VE[1]))
# il pelo copre le nocche
for x0,x1,p in((318,452,VE[0]),(760,888,VE[1])):
    K=[(random.uniform(x0,x1),random.uniform(742,800)) for _ in range(46)];K.sort(key=lambda c:-c[1]+random.uniform(-10,10))
    for x,y in K:o.append(ciocca(x,y,random.uniform(60,112),dirc(x,y)+onda(x,y),random.uniform(14,24),VE[2] if x0<400 and random.random()<.4 else p,onda(x+40,y)*1.6,5,2))
# ── barattolo ──
V=[(384,900),(388,1000),(382,1080),(392,1150),(470,1172),(600,1180),(730,1172),(808,1150),(816,1080),(812,1000),(816,900)]
b=f'<clipPath id="cv"><path d="{path(cr(V)+[(816,880),(384,880)])}"/></clipPath><g clip-path="url(#cv)"><rect x="350" y="860" width="500" height="340" fill="#8c8f86"/>'
b+=shape([(640,860),(652,1000),(640,1200),(860,1200),(860,860)],'#5d5f60')+shape([(744,860),(750,1000),(730,1200),(870,1200),(870,860)],'#38363f')+shape([(410,880),(414,1000),(410,1160),(462,1170),(456,1000),(456,880)],'#cfd0bf')
for y in(944,1128,1150):b+=brush([(384,y-14),(480,y+4),(600,y+9),(720,y+4),(818,y-14)],9,.02,.02)+brush([(388,y-5),(480,y+13),(600,y+18),(700,y+14)],6,.05,.4,'#e2e0cc',.8)
b+=shape([(376,1118),(430,1128),(470,1156),(560,1160),(600,1186),(380,1190)],'#8a4a26','opacity=".8"')+shape([(700,1160),(760,1130),(830,1110),(830,1190),(690,1190)],'#5c2c1c','opacity=".85"')+dots(470,1150,90,26,50,2,6,'#5a2a18',.8)+dots(760,1140,60,30,30,2,6,'#a75a2c',.7)
b+=hatch([(822,890),(818,1020),(814,1160)],[(716,900),(720,1020),(706,1170)],26,7,.05)+hatch([(384,920),(384,1040),(390,1150)],[(424,926),(426,1040),(430,1150)],10,4)
# ammaccatura
b+=shape([(716,1010),(750,980),(790,1000),(796,1050),(760,1080),(724,1060)],'#2a2830','opacity=".8"')+brush([(716,1010),(750,980),(790,1000)],8,.3,.4)+brush([(724,1064),(756,1082),(788,1062)],5,.4,.5,'#8c8f86',.7)
# etichetta strappata
ET=[(400,966),(480,980),(600,986),(700,980),(706,1006),(690,1030),(704,1058),(684,1084),(694,1108),(600,1116),(480,1112),(400,1098)]
b+=shape(ET,'#e3d6b2')+f'<clipPath id="et"><path d="{path(cr(ET,True))}"/></clipPath><g clip-path="url(#et)"><path d="M380 950L720 975L720 1006Q560 1018 380 994Z" fill="#6b4a86"/>'+shape([(620,970),(640,1050),(620,1130),(720,1130),(720,970)],'#a8966c','opacity=".7"')+hatch([(706,990),(690,1050),(690,1110)],[(650,996),(646,1050),(640,1112)],14,4)+'</g>'+brush(ET,10,closed=True)
b+=brush([(464,1048),(496,1072),(540,1080),(584,1072),(614,1046)],13,.2,.2)+''.join(brush([(x,y),(x+dx,y+dy)],9,.02,.7) for x,y,dx,dy in((478,1062,-14,18),(508,1076,-8,22),(540,1081,0,24),(572,1076,8,22),(602,1060,14,17)))+brush([(480,1030),(540,1014),(600,1028)],6,.4,.4)
b+='</g>'+brush(V,21,.03,.03)
# coperchio aperto, dietro
cop=f'<g transform="translate(884 866) rotate(24)"><path d="M-40 20L-6 14L30 -190L-62 -196Z" fill="{INK}"/>'
D=[(math.cos(i/40*6.283)*(72 if i%2 else 82),math.sin(i/40*6.283)*(122 if i%2 else 134)-100) for i in range(40)];E=[(math.cos(i/20*6.283)*60,math.sin(i/20*6.283)*106-100) for i in range(20)]
cop+=f'<path d="{path(D)}" fill="#8c8f86" stroke="{INK}" stroke-width="15" stroke-linejoin="round"/>'+shape(E,'#a9ab9c')+shape([(0,-206),(52,-150),(58,-70),(20,0),(6,-60),(14,-140)],'#5d5f60')+brush(E,7,closed=True)+brush([(math.cos(i/12*6.283)*38,math.sin(i/12*6.283)*72-100) for i in range(12)],6,closed=True)+hatch([(50,-170),(62,-100),(40,-20)],[(14,-160),(22,-100),(8,-30)],14,4)+brush([(-40,-150),(-48,-100),(-40,-50)],8,.4,.4,'#e6e4d0')+'</g>'
# ciuffi che colano sul bordo, davanti alla latta
col=''
for x in sorted([330+i*22 for i in range(26)],key=lambda x:-abs(x-600)+random.uniform(-60,60)):
    e=random.uniform(.8,1.3)*(1.25 if x<470 else 1);col+=ciocca(x,868+random.uniform(-10,10)-abs(x-600)*.02,random.uniform(74,104)*e,90+(600-x)*.05+random.uniform(-8,8),random.uniform(32,42),VE[2] if x<480 and random.random()<.6 else VE[0] if x<680 else VE[1],random.uniform(-26,26),7,3)
colate=gambo([(448,900),(436,990),(396,1050)],25,13,0)
# spore che volano via
sp=''
for x,y,r in((86,470,9),(120,520,6),(1006,300,8),(1040,250,5),(470,120,7),(1130,560,7),(96,770,6),(760,96,6)):sp+=f'<circle cx="{x}" cy="{y}" r="{r+5}" fill="{INK}"/><circle cx="{x}" cy="{y}" r="{r}" fill="#dccb8e"/>'
corpo=''.join(o)
i=len(G1);tutto=''.join(o[:i])+cop+b+''.join(o[i:i+1])+''
gr=''.join(o[i:]);tutto=''.join(o[:i])+cop+b+gr.replace('XX','')
open('strati/muffetta.svg','w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 1200" width="1200" height="1200"><defs><filter id="b1" x="-60%" y="-60%" width="220%" height="220%"><feGaussianBlur stdDeviation="9"/></filter><filter id="al" x="-5%" y="-5%" width="110%" height="110%" color-interpolation-filters="sRGB"><feGaussianBlur in="SourceAlpha" stdDeviation="7" result="a"/><feComponentTransfer in="a" result="i"><feFuncA type="linear" slope="16" intercept="-2.6"/></feComponentTransfer><feFlood flood-color="{INK}"/><feComposite in2="i" operator="in" result="ne"/><feMerge><feMergeNode in="ne"/><feMergeNode in="SourceGraphic"/></feMerge></filter></defs><g transform="translate(36 14) scale(.94)" filter="url(#al)">{tutto}</g></svg>')
