# Fungo Ronzante: spugnola aliena col cappello ad alveare, gli inquilini fanno baccano e lui ha i tappi nelle orecchie. Sta in uno stivale sfondato
from china import *
from china import occhio
random.seed(31)
MI=('#e8b95c','#b9792f','#6b3a22');GA=('#ded7ae','#aba27c','#5f5768');CU=('#b9744a','#7f4630','#3b1f2b')
nid=[0]
def nuovo():nid[0]+=1;return nid[0]
def dentro(Q):
    def f(x,y):
        c=False;j=len(Q)-1
        for i in range(len(Q)):
            if (Q[i][1]>y)!=(Q[j][1]>y) and x<(Q[j][0]-Q[i][0])*(y-Q[i][1])/(Q[j][1]-Q[i][1])+Q[i][0]:c=not c
            j=i
        return c
    return f
def clip(Q,s):
    i=nuovo();return f'<clipPath id="c{i}"><path d="{path(Q)}"/></clipPath><g clip-path="url(#c{i})">{s}</g>'
sf=lambda x,y,rx,ry,c,op=.8,b=3:f'<ellipse cx="{x:.0f}" cy="{y:.0f}" rx="{rx:.0f}" ry="{ry:.0f}" fill="{c}" opacity="{op}" filter="url(#b{b})"/>'
# ── moscerini alieni ──
def moscerino(x,y,s,rot=0,fl=1,ali=1,c=('#6f8f3a','#c3d45c','#2c3a22')):
    f=lambda L:[(a*s*fl,b*s) for a,b in L];o=f'<g transform="translate({x} {y}) rotate({rot})">'
    if ali:
        for P,col in((f([(.1,-.25),(-.2,-1.0),(-.75,-1.45),(-1.15,-1.25),(-1.0,-.75),(-.45,-.3)]),'#b9c4b4'),(f([(.2,-.3),(.35,-1.1),(.1,-1.75),(-.35,-1.8),(-.45,-1.25),(-.15,-.5)]),'#dfe6cf')):
            o+=shape(P,col,f'stroke="{INK}" stroke-width="{max(5,s*.13):.1f}" stroke-linejoin="round"');m=[(sum(p[0] for p in P[1:5])/4,sum(p[1] for p in P[1:5])/4)]
            for q in P[1:5]:o+=brush([P[0],((P[0][0]+q[0])/2+s*.05,(P[0][1]+q[1])/2),(q[0]*.9+P[0][0]*.1,q[1]*.9+P[0][1]*.1)],s*.07,.05,.7,'#6d7c74',.9)
    for a,b,e,g,h,k in((-.2,.25,-.5,.62,-.42,1.0),(.05,.3,-.02,.75,.16,1.05),(.3,.25,.5,.62,.72,.9)):o+=brush(f([(a,b),(e,g*1.1),(h,k*1.25)]),s*.2,.02,.4)+brush(f([(a,b),(e,g*1.1),(h,k*1.2)]),s*.08,.02,.4,'#9a86ac')
    B=f([(.35,-.3),(.0,-.42),(-.55,-.3),(-1.0,.02),(-1.25,.4),(-.85,.42),(-.3,.38),(.25,.3)]);o+=shape(B,c[0],f'stroke="{INK}" stroke-width="{max(6,s*.17):.1f}" stroke-linejoin="round"')
    o+=clip(cr(B,True),shape(f([(.2,-.3),(-.5,-.25),(-1.0,.08),(-.6,.02),(.1,-.1)]),c[1])+shape(f([(.3,.35),(-.4,.42),(-1.2,.45),(-.6,.2),(.1,.12)]),c[2])+''.join(brush(f([(t,-.5),(t-.12,0),(t-.02,.5)]),s*.14,.05,.05) for t in(-.2,-.5,-.8)))
    T=f([(.25,-.3),(.6,-.42),(.95,-.2),(1.0,.12),(.7,.34),(.35,.28)]);o+=shape(T,'#4a3a58',f'stroke="{INK}" stroke-width="{max(6,s*.16):.1f}" stroke-linejoin="round"')+shape(f([(.4,-.24),(.62,-.34),(.8,-.24),(.6,-.14)]),'#8a739c')
    o+=f'<ellipse cx="{.74*s*fl:.1f}" cy="{-.04*s:.1f}" rx="{s*.22:.1f}" ry="{s*.2:.1f}" fill="#e9dfae" stroke="{INK}" stroke-width="{s*.07:.1f}"/><circle cx="{.8*s*fl:.1f}" cy="{.0:.1f}" r="{s*.085:.1f}" fill="{INK}"/>'+brush(f([(.52,-.2),(.76,-.26),(.98,-.1)]),s*.11,.2,.2)
    return o+brush(f([(.7,-.4),(.86,-.72),(1.12,-.82)]),s*.09,.02,.6)+brush(f([(.86,-.34),(1.1,-.56),(1.36,-.54)]),s*.09,.02,.6)+'</g>'
o=[]
# ── gambo con la faccia: un corpo solo, che si allarga sotto il cappello e affonda nella terra ──
PR=cr([(-.02,262),(.0,260),(.1,246),(.17,212),(.24,170),(.32,146),(.46,156),(.64,164),(.8,154),(.94,138),(1.04,132)],False,12)
def W(v):
    for a,b in zip(PR,PR[1:]):
        if a[0]<=v<=b[0]:return a[1]+(b[1]-a[1])*(v-a[0])/(b[0]-a[0]+1e-9)
    return PR[-1][1] if v>.5 else PR[0][1]
cx=lambda v:572-34*v+12*math.sin(v*4.2)
def M(u,v):k=math.sin(max(-1,min(1,u))*1.5708);return (cx(v)+k*W(v)*(1+.018*math.sin(v*13+u*4)),455+v*480+6*math.sin(u*5+v*3))
mer=lambda u,a,b,du=0,n=8:[M(u+du*(i/(n-1))**1.4+.014*math.sin(i*1.4+u*17),a+(b-a)*i/(n-1)) for i in range(n)]
SIL=[M(-1,i/16) for i in range(17)]+[M(1,1-i/16) for i in range(17)]
# orecchie: mensole di fungo che escono dal gambo, col tappo di sughero
def orecchio(P,Q,tx,ty,lu,fl):
    r=shape(P,GA[1])+clip(cr(P,True),sf(min(p[0] for p in P)+20,min(p[1] for p in P)+20,60,40,GA[0],.9,1)+sf(sum(p[0] for p in P)/len(P)+20,max(p[1] for p in P),80,34,GA[2],.8,1)+hatch(P[1:5],Q[1:5],20,5,.05,lo=.4,hi=.9))
    r+=brush(P,15,.05,.05)+brush(Q,8,.2,.4)+shape([(tx-30,ty-24),(tx+2,ty-34),(tx+30,ty-20),(tx+32,ty+18),(tx+4,ty+32),(tx-28,ty+22)],'#1b0f18')
    T=[(tx+a*fl,ty+b) for a,b in((-40,-22),(-14,-25),(2,-22),(22,-16),(24,14),(2,24),(-16,25),(-39,20),(-46,0))]
    return r+shape(T,'#b98a58',f'stroke="{INK}" stroke-width="8" stroke-linejoin="round"')+clip(cr(T,True),sf(tx-22,ty-14,26,14,'#e0bb84',.9,0)+sf(tx+14,ty+22,26,10,'#5d3a2a',.8,0)+dots(tx-8*fl,ty,34,22,16,1.8,4.5,'#5d3a2a',.85))
o.append(orecchio([(440,574),(392,552),(338,566),(312,612),(326,664),(372,694),(424,700),(450,690)],[(440,600),(398,582),(358,594),(342,624),(354,654),(390,672),(440,672)],384,630,1,1))
o.append(orecchio([(696,566),(744,542),(798,554),(826,600),(812,654),(766,686),(716,694),(690,684)],[(696,592),(738,572),(776,582),(794,612),(782,644),(746,662),(696,664)],756,618,0,-1))
S_=cr(SIL,True,4);c=f'<path d="{path(S_)}" fill="{GA[1]}"/>'+sf(480,680,86,230,'#f1ebc8',.85)+sf(720,720,80,300,'#4d4358',.9)+sf(560,930,200,54,'#4a3a44',.85)
for _ in range(150):
    u=random.uniform(-1,1);a=random.uniform(0,.75);c+=brush(mer(u,a,min(1.02,a+random.uniform(.1,.35)),random.uniform(-.05,.05)),random.uniform(3,7),.3,.6,random.choice((GA[0],GA[2],'#857c68') if u<.2 else (GA[2],'#3f3548','#857c68')),.7)
for _ in range(26):x,y=M(random.uniform(-.9,.9),random.uniform(.1,.98));c+=sf(x,y,random.uniform(8,20),random.uniform(6,14),random.choice(('#8f7f5c','#9aa067','#75657a')),.5,0)
c+=hatch([M(.98,i/9) for i in range(1,10)],[M(.55,.02+i/9) for i in range(1,10)],44,7,.06,lo=.3,hi=.95)+hatch([M(-.99,i/9) for i in range(3,10)],[M(-.72,.02+i/9) for i in range(3,10)],22,5,-.06,lo=.3,hi=.8)
o.append(clip(S_,c)+brush(SIL[:4],17,.02,.6)+brush(SIL[8:17],19,.5,.02)+brush(SIL[17:26],23,.02,.5)+brush(SIL[30:],19,.6,.02))
o.append(sf(440,632,26,62,'#d6cea8',.95,1)+sf(436,632,14,50,'#d6cea8',.95,1)+sf(698,628,26,60,'#8b8189',.95,1)+sf(706,628,12,46,'#8b8189',.95,1)+brush([(430,590),(444,612),(440,640),(446,668)],7,.4,.6)+brush([(708,584),(696,606),(700,634),(692,660)],8,.4,.6))
o.append(clip(S_,''.join(brush(mer(u,.08,random.uniform(.2,.25)+abs(u)**2*random.uniform(.03,.12)),random.uniform(6,10),.05,.85,INK,.9)+brush([(x-7,y) for x,y in mer(u,.08,.2+abs(u)**2*.06)],5,.05,.8,'#efe6bf' if u<.3 else '#9d93a0',.7) for u in[-.97+k*.0882 for k in range(23)])))
# ── faccia ──
F=[]
PAL=('#a39a74','#d2caa0')
F.append(sf(500,668,70,30,'#6d4f66',.55,1)+sf(640,664,70,30,'#57405a',.6,1))
F.append(occhio(498,628,62,48,8,26,'#7fc4b4','#235a62',(14,-9),1,1,1,PAL)+occhio(640,622,62,48,-8,26,'#7fc4b4','#235a62',(16,-9),-1,1,2,('#8f8568','#b9b08c')))
# borse e rughe
for P,w in(([(446,672),(492,690),(546,676)],7),([(456,694),(496,710),(538,698)],6),([(594,672),(646,688),(692,666)],7),([(604,694),(646,706),(684,688)],6),([(430,622),(416,606),(410,584)],7),([(428,640),(410,636),(400,622)],6),([(704,614),(716,596),(720,576)],7)):F.append(brush(P,w,.3,.5))
# fronte aggrottata: due pieghe pesanti che scendono verso il naso
for P,w in(([(440,574),(486,560),(528,572),(552,596)],13),([(698,564),(654,552),(612,566),(588,592)],13),([(462,548),(506,538),(548,552)],8),([(676,540),(636,532),(596,546)],8),([(560,560),(566,586),(560,604)],9),([(580,558),(578,582),(584,600)],8)):F.append(brush(P,w,.3,.45))
# naso lungo e pesante, che cresce dalla fronte
N=[(556,600),(546,650),(528,700),(514,738),(530,764),(556,762),(576,772),(600,760),(626,758),(638,730),(620,694),(600,648),(590,600)]
F.append(shape([(520,756),(576,790),(640,752),(650,790),(580,812),(516,790)],'#5f5262','opacity=".6" filter="url(#b1)"')+shape(N,'#bdb38a')+clip(cr(N,True),sf(552,700,24,60,'#f3ecc8',.95,1)+sf(618,710,26,70,'#75667a',.85,1)+sf(570,772,60,16,'#6d5a66',.8,1)+hatch([(626,640),(640,700),(640,760)],[(590,650),(598,710),(600,760)],13,6,.05)))
F.append(brush([(550,612),(544,654),(526,700),(512,738),(528,766),(552,762)],12,.4,.2)+brush([(552,760),(576,774),(602,760)],10,.2,.2)+brush([(600,760),(628,760),(640,730),(622,694),(604,652),(598,620)],12,.2,.45)+shape([(534,748),(546,740),(556,748),(546,758)],INK)+shape([(604,746),(616,738),(624,746),(614,756)],INK)+brush([(536,724),(552,716),(566,726)],6,.4,.5)+brush([(610,726),(620,716),(632,724)],5,.4,.5))
# bocca: smorfia all'ingiu', labbro di sotto che sporge
F.append(shape([(478,846),(520,824),(576,818),(634,822),(676,840),(650,868),(580,876),(508,870)],'#a8867e')+clip(cr([(478,846),(520,824),(576,818),(634,822),(676,840),(650,868),(580,876),(508,870)],True),sf(530,852,50,10,'#dcbda6',.9,0)+sf(640,860,40,20,'#5b3f50',.8,0)+hatch([(500,846),(580,838),(664,842)],[(506,872),(580,880),(652,870)],20,4,.04,lo=.4,hi=.9)))
F.append(brush([(462,862),(484,838),(524,820),(576,814),(632,818),(672,832),(696,854)],15,.2,.2)+brush([(504,870),(580,882),(652,870)],8,.35,.35)+brush([(520,898),(580,906),(636,896)],7,.4,.4)+brush([(448,770),(456,806),(446,846),(456,876)],10,.4,.6)+brush([(694,758),(690,796),(704,836),(698,866)],10,.4,.6)+brush([(470,760),(476,790)],6,.3,.6)+brush([(530,800),(576,794),(624,798)],6,.4,.4))
o.append('<g transform="translate(0 28) scale(1 .95)">'+''.join(F)+'</g>')
# ── cappello ad alveare ──
CAP=[(250,484),(228,398),(252,300),(318,196),(420,120),(548,82),(676,98),(790,166),(872,274),(912,392),(894,482),(846,526),(786,506),(716,534),(640,508),(560,530),(486,508),(414,538),(344,512),(292,528)]
Q=cr(CAP,True);dn=dentro(Q);CX,CY,RX,RY=570,330,345,262
o.append(clip(S_,f'<path d="{path(Q)}" fill="#1c1020" opacity=".5" transform="translate(10 26)" filter="url(#b1)"/>'))
def met(x,y):return max(.34,math.sqrt(max(0,1-((x-CX)/RX)**2*.92))),max(.42,math.sqrt(max(0,1-max(0,(CY+30-y)/RY)**2*.8)))
G=[(438,300,1.7),(690,372,1.55),(596,196,1.35)];D=lambda x,y:58*max([1]+[1+(g-1)*math.exp(-((x-a)**2+(y-b)**2)/70**2) for a,b,g in G])
dist=lambda a,b,p,q:(lambda s:math.hypot((a-p)/s[0],(b-q)/s[1]/1.22))(met((a+p)/2,(b+q)/2))
C=[(a,b) for a,b,_ in G]
for _ in range(9000):
    x,y=random.uniform(228,912),random.uniform(82,540)
    if dn(x,y) and dn(x,min(539,y+24)) and all(dist(x,y,p,q)>(D(x,y)+D(p,q))/2 for p,q in C):C.append((x,y))
pozzi=[]
for i,(x,y) in enumerate(C):
    P=[];n=18;V=[c for j,c in enumerate(C) if j!=i and math.hypot(c[0]-x,c[1]-y)<260]
    for k in range(n):
        g=k/n*6.283;t=0;w=D(x,y)
        while t<130:
            t+=2.5;a,b=x+math.cos(g)*t,y+math.sin(g)*t
            if not dn(a+math.cos(g)*7,b+math.sin(g)*7) or any(dist(a,b,p,q)*D(x,y)<dist(a,b,x,y)*D(p,q) for p,q in V):break
        P.append(max(5,t*.86-3.5)*random.uniform(.93,1.05))
    P=[(P[k-1]+2*P[k]+P[(k+1)%n])/4 for k in range(n)];pozzi.append((x,y,[(x+math.cos(k/n*6.283)*P[k],y+math.sin(k/n*6.283)*P[k]) for k in range(n)],sum(P)/n))
c=f'<path d="{path(Q)}" fill="{MI[1]}"/>'+sf(430,230,210,170,'#f4cf78',.9)+sf(850,430,150,230,'#54263a',.9)+sf(600,540,380,50,'#5a2c28',.85)
for _ in range(260):   # grana della cresta
    x,y=random.uniform(228,912),random.uniform(82,540);g=math.atan2(y-60,x-CX)+random.uniform(-.4,.4);l=random.uniform(10,30);c+=brush([(x,y),(x+math.cos(g)*l*.5+2,y+math.sin(g)*l*.5),(x+math.cos(g)*l,y+math.sin(g)*l)],random.uniform(2.5,5),.3,.6,random.choice((MI[0],MI[2],'#f6dc97') if x+y<900 else (MI[2],MI[2],'#8a5230')),.75)
pozzi.sort(key=lambda p:p[1]);occ=[]
for i,(x,y,P,r) in enumerate(pozzi):
    q=cr(P,True,5);lu=x+y<960
    # orlo rialzato, parete interna in luce in basso a destra, fondo buio spostato verso la luce
    c+=brush([(x+(a-x)*1.13,y+(b-y)*1.13) for a,b in P],max(4,r*.15),closed=True,c='#f4d389' if lu else '#a8683a',op=.7)
    fondo=[(x-r*.1+(a-x)*.8,y-r*.12+(b-y)*.8) for a,b in P]
    s=f'<path d="{path(q)}" fill="{"#a4622f" if lu else "#6d3a2c"}"/>'+sf(x+r*.6,y+r*.65,r*.6,r*.55,'#e3a552' if lu else '#8f5434',.95,0)+shape(fondo,'#2a121f',f'filter="url(#b0)"')+shape([(x-r*.16+(a-x)*.6,y-r*.2+(b-y)*.6) for a,b in P],'#12080f')
    s+=hatch([P[k] for k in(16,17,0,1,2,3,4,5,6)],[(x+(P[k][0]-x)*.5,y+(P[k][1]-y)*.5) for k in(16,17,0,1,2,3,4,5,6)],int(6+r/4),max(3,r*.09),.05,lo=.4,hi=.95)
    c+=clip(q,s)+brush(P,max(6,r*.2),closed=True)
    if 24<r<46 and random.random()<.42 and dn(x+60,y) and dn(x-60,y):occ.append((x,y,r))
o.append(clip(Q,c))
# occhietti nel buio
for x,y,r in occ:
    for d in(-1,1):o.append(f'<ellipse cx="{x-r*.12+d*r*.2:.1f}" cy="{y-r*.1:.1f}" rx="{r*.13:.1f}" ry="{r*.15:.1f}" fill="#d9e27a"/><circle cx="{x-r*.09+d*r*.2:.1f}" cy="{y-r*.07:.1f}" r="{r*.055:.1f}" fill="{INK}"/>')
o.append(brush(CAP,24,closed=True)+hatch(CAP[10:],[(x,y-26) for x,y in CAP[10:]],52,5,.03,lo=.4,hi=1))
# inquilini: due che escono dai buchi grandi, uno sul naso, tre in volo
o.append(clip([(300,60),(560,60),(560,322),(300,330)],moscerino(432,296,46,-38,-1))+brush([(396,318),(420,334),(452,332),(476,314)],10,.3,.3))
o.append(clip([(560,240),(840,240),(840,398),(560,392)],moscerino(700,372,44,-52,1))+brush([(664,390),(692,404),(722,396),(738,380)],10,.3,.3))
o.append(moscerino(574,676,27,4,1))
fuori=moscerino(168,214,50,-14,1)+moscerino(980,196,54,12,-1)+moscerino(966,560,42,-20,-1)
# ── stivale ──
BO=[(358,864),(352,930),(366,1000),(352,1060),(344,1116),(352,1146),(460,1152),(600,1148),(760,1146),(900,1144),(974,1134),(1004,1092),(990,1022),(938,976),(872,968),(816,982),(768,964),(738,924),(728,864)]
el=lambda a0,a1,rx=184,ry=35,cx_=542,cy=862,n=26:[(cx_+math.cos(math.radians(a0+(a1-a0)*k/n))*rx,cy+math.sin(math.radians(a0+(a1-a0)*k/n))*ry) for k in range(n+1)]
LI=[(660,890),(664,842),(686,812),(726,800),(772,806),(800,826),(796,848),(768,858),(750,876),(738,904)]
dietro=f'<path d="{path(el(0,360))}" fill="#170d14"/>'+brush(el(180,360),30,.02,.02,mn=.8)+brush(el(180,360),15,.02,.02,CU[1],mn=.8)+brush([(x,y-3) for x,y in el(190,300)],5,.3,.3,'#dba878',.9)+shape(el(0,360,166,27,542,868)[::3],'#2c1a14')+dots(542,866,154,21,90,2,7,'#5e3b28',.9)
SU=cr(BO)[:-1]+el(0,180)
b=f'<path d="{path(SU)}" fill="{CU[1]}"/>'+sf(424,1010,46,120,'#cf8e5e',.9)+sf(890,1008,70,24,'#dca270',.9,1)+sf(720,1130,280,40,'#2f1826',.85)+sf(640,1000,70,120,'#4a2630',.6)
for _ in range(170):
    x,y=random.uniform(350,995),random.uniform(866,1150);g=random.uniform(-.5,.5)+(1.4 if x<640 else .25);l=random.uniform(12,36);b+=brush([(x,y),(x+math.cos(g)*l*.5,y+math.sin(g)*l*.5+2),(x+math.cos(g)*l,y+math.sin(g)*l)],random.uniform(2,5),.3,.6,random.choice((CU[0],CU[2],CU[2],'#dba878')),.6)
# grinze della caviglia e del collo del piede
for P,w in(([(362,994),(420,1022),(500,1020),(566,996)],12),([(366,1022),(430,1046),(516,1040)],8),([(364,962),(424,982),(490,976)],7),([(752,962),(724,1004),(676,1034),(612,1044)],12),([(796,988),(764,1026),(716,1054),(654,1064)],10),([(812,1016),(788,1052),(750,1076)],7),([(600,1090),(540,1098)],7),([(366,900),(396,908),(440,906)],6)):b+=brush(P,w,.15,.6)+brush([(x+2,y+9) for x,y in P],w*.6,.3,.6,'#cf8e5e',.75)
# toppa cucita e mascherina della punta
TO=[(404,1064),(452,1056),(496,1066),(500,1106),(490,1136),(440,1140),(402,1132)];b+=shape(TO,'#6d5a78',f'stroke="{INK}" stroke-width="7" stroke-linejoin="round"')+clip(cr(TO,True),sf(424,1076,40,24,'#a491ac',.9,1)+hatch([(498,1066),(500,1130)],[(462,1070),(462,1130)],9,4))+''.join(brush([(x-9*dx,y-9*dy),(x+9*dx,y+9*dy)],6,.1,.1,'#e6d4a4') for x,y,dx,dy in((420,1060,.2,1),(448,1056,0,1),(478,1062,-.2,1),(500,1084,1,.1),(498,1112,1,.1),(474,1138,.1,1),(440,1140,0,1),(410,1134,-.2,1),(403,1106,1,0),(404,1080,1,0)))
# mascherina della punta, doppia cucitura
b+=brush([(836,976),(812,1018),(806,1068),(826,1140)],13,.05,.1)+''.join(brush([(x,y),(x+a,y+11)],4.5,.1,.3,'#e6d4a4') for x,y,a in((814,990,-4),(803,1010,-3),(796,1032,-1),(794,1054,0),(795,1076,2),(799,1098,3),(806,1118,4)))+''.join(brush([(x,y),(x+a,y+11)],4.5,.1,.3,'#e6d4a4') for x,y,a in((840,1000,-4),(829,1022,-3),(824,1046,-1),(825,1070,2),(831,1094,3)))
b+=hatch([(870,970),(936,978),(986,1010),(998,1056)],[(872,990),(926,998),(962,1024),(972,1058)],16,5,.05,lo=.2,hi=.6)
# buco sulla punta
BU=[(866,1050),(886,1026),(918,1030),(950,1022),(972,1048),(960,1076),(930,1090),(896,1092),(874,1078)]
b+=hatch([(728,880),(740,940),(776,976)],[(694,890),(700,950),(734,996)],14,6,.05)+hatch([(360,1126),(560,1136),(760,1134),(900,1126),(980,1112)],[(362,1148),(560,1152),(760,1148),(900,1144),(990,1132)],54,6,.03,lo=.4,hi=1)
b=clip(SU,b)+brush(BO,22,.02,.02)
buco=shape(BU,'#170b14',f'stroke="{INK}" stroke-width="9" stroke-linejoin="round"')+brush([(860,1046),(884,1019),(918,1023),(950,1015),(976,1040)],7,.3,.3,'#dba878')
def funghetto(x,y,h,r,g):
    P=[(x,y),(x+g*.3,y-h*.5),(x+g,y-h)];q=f'<g transform="translate({x+g} {y-h}) rotate({g*.6})">';K=[(-r,4),(-r*.86,-r*.56),(-r*.3,-r*1.02),(r*.36,-r*.98),(r*.9,-r*.5),(r,6),(r*.4,r*.2),(-r*.4,r*.2)]
    return brush(P,24,.02,.02,mn=.9)+brush(P,12,.02,.02,GA[1],mn=.9)+brush([(a-3,b) for a,b in P],4,.1,.1,'#f1ebc8')+q+shape(K,MI[1],f'stroke="{INK}" stroke-width="9" stroke-linejoin="round"')+clip(cr(K,True),sf(-r*.4,-r*.6,r*.5,r*.4,'#f4cf78',.95,0)+sf(r*.8,0,r*.5,r*.7,'#5a2c28',.85,0)+''.join(shape([(a*r-r*.13,b_*r),(a*r,b_*r-r*.17),(a*r+r*.14,b_*r),(a*r,b_*r+r*.14)],'#2a121f') for a,b_ in((-.5,-.3),(0,-.62),(.05,-.12),(.5,-.4))))+'</g>'
mini=funghetto(930,1078,88,29,16)+funghetto(900,1080,50,20,-16)+funghetto(954,1070,34,14,16)
labbro=shape([(868,1060),(880,1074),(900,1082),(930,1078),(958,1064),(974,1050),(966,1082),(930,1096),(894,1098),(870,1082)],CU[1])+brush([(866,1052),(878,1074),(902,1083),(930,1079),(958,1064),(974,1048)],9,.2,.2)+brush([(882,1084),(902,1091),(934,1087),(960,1074)],5,.3,.3,CU[0])
# suola che si scolla
SO=[(332,1134),(420,1146),(560,1144),(760,1142),(870,1140),(944,1138),(1006,1142),(1020,1164),(1000,1186),(900,1190),(760,1188),(640,1186),(604,1170),(540,1168),(518,1190),(430,1194),(340,1190),(328,1162)]
s_=shape(SO,'#54485a')+clip(cr(SO,True),sf(440,1150,110,12,'#9a8b98',.9,0)+sf(780,1150,190,11,'#9a8b98',.85,0)+sf(960,1150,50,9,'#a596a2',.8,0)+hatch([(330,1196),(520,1196),(700,1194),(1010,1190)],[(334,1166),(520,1164),(700,1162),(1016,1164)],40,9,.02,lo=.6,hi=1))+brush(SO,19,closed=True)+brush([(340,1162),(430,1168),(530,1162),(700,1162),(860,1158),(1008,1164)],6,.1,.1)
# lacci: occhielli lungo l'apertura davanti, laccio sfatto che pende
OC=[(650,906),(658,938),(676,970),(704,998)];FR=[(712,890),(724,924),(746,958),(784,986)]
la='';lac=lambda P,w=11:brush(P,w+10,.05,.05,mn=.8)+brush(P,w,.05,.05,'#cbbd92',mn=.8)+brush([(x-1,y-w*.22) for x,y in P],w*.3,.1,.2,'#f4ecca')
la+=brush([(626,894),(634,944),(656,990),(692,1026),(736,1048)],9,.1,.4)+''.join(brush([(x,y),(x+4,y+11)],4.5,.1,.3,'#e6d4a4') for x,y in((617,910),(622,934),(631,958),(644,980),(660,1000),(680,1018)))
for k in range(4):
    (x,y),(p,q)=OC[k],FR[k];la+=f'<ellipse cx="{x}" cy="{y}" rx="10" ry="10" fill="#8f8c84" stroke="{INK}" stroke-width="7"/>'+(lac([(x,y),((x+p)/2,(y+q)/2-7),(p,q)]) if k else '')
    if k<3:la+=lac([OC[k+1],((OC[k+1][0]+FR[k][0])/2+4,(OC[k+1][1]+FR[k][1])/2),FR[k]],9) if k else ''
la+=brush([(708,878),(722,922),(744,956),(790,988)],13,.1,.3)+lac([(650,906),(616,918),(590,956),(596,990),(572,1016)],10)+lac([(652,908),(628,944),(636,990),(622,1030),(634,1052)],10)+shape([(626,1048),(642,1050),(643,1070),(630,1071)],'#8f8c84',f'stroke="{INK}" stroke-width="6"')+shape([(576,1006),(586,1016),(572,1034),(560,1026)],'#8f8c84',f'stroke="{INK}" stroke-width="6"')
bordo_=brush(el(180,0),32,.02,.02,mn=.8)+brush(el(180,0),17,.02,.02,CU[1],mn=.8)+brush([(x,y-4) for x,y in el(174,70)],6,.2,.3,'#e8b98a',.95)+''.join(brush([(x,y-3),(x+2,y+7)],4,.1,.2,'#e6d4a4') for x,y in el(168,12)[1:-1:2])
# terra smossa attorno al gambo
HT='translate(0 865) translate(542 0) scale(.92) translate(-542 -905)'
OR=[(364,870),(400,858),(446,866),(484,852),(530,861),(576,850),(622,862),(664,851),(700,864),(720,872)]
suolo=f'<g transform="{HT}"><g clip-path="url(#st)">'+sf(542,892,180,26,'#12080c',.8,1)+'</g></g>'+shape(OR+el(0,180,174,34,542,866)[2:-2:3],'#3a2318',f'stroke="{INK}" stroke-width="6" stroke-linejoin="round"')+shape([(376,876),(440,872),(520,870),(590,868),(570,890),(470,892),(400,884)],'#5e3b28','opacity=".8"')
for k in range(130):
    x=random.uniform(374,710);t=(x-542)/172;y=random.uniform(862,870+30*math.sqrt(max(0,1-t*t)));z=random.uniform(2.5,7.5);suolo+=shape([(x-z,y),(x-z*.3,y-z*.8),(x+z*.8,y-z*.4),(x+z,y+z*.4),(x-z*.2,y+z*.7)],random.choice(('#7a5034','#5e3b28','#8f6542','#24130f','#4a2c1e')))
lingua=shape(LI,CU[1])+clip(cr(LI,True),sf(706,830,36,30,'#d59a68',.9,1)+sf(770,846,40,18,CU[2],.9,0)+hatch([(796,846),(766,858),(744,900)],[(780,824),(744,838),(720,890)],14,5,.05))+brush(LI,16,.05,.05)+brush([(738,878),(744,850),(768,836),(796,838)],8,.3,.3)+''.join(brush([(x,y),(x+a,y+c)],4.5,.1,.3,'#e6d4a4') for x,y,a,c in((676,862,0,-11),(680,840,4,-10),(694,824,9,-7),(714,816,11,-3),(736,814,12,0),(758,817,11,3)))
tutto=f'<g transform="{HT}">'+fuori+'</g>'+dietro+f'<g transform="{HT}">'+''.join(o)+'</g>'+lingua+suolo+b+buco+mini+labbro+s_+la+bordo_
F_='<filter id="{}" x="-60%" y="-60%" width="220%" height="220%"><feGaussianBlur stdDeviation="{}"/></filter>'
open('strati/fungo.svg','w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 1200" width="1200" height="1200"><defs><clipPath id="st"><path d="{path(S_)}"/></clipPath>{F_.format("b0",4)}{F_.format("b1",9)}{F_.format("b2",6)}{F_.format("b3",34)}<filter id="al" x="-5%" y="-5%" width="110%" height="110%" color-interpolation-filters="sRGB"><feGaussianBlur in="SourceAlpha" stdDeviation="7" result="a"/><feComponentTransfer in="a" result="i"><feFuncA type="linear" slope="16" intercept="-2.6"/></feComponentTransfer><feFlood flood-color="{INK}"/><feComposite in2="i" operator="in" result="ne"/><feMerge><feMergeNode in="ne"/><feMergeNode in="SourceGraphic"/></feMerge></filter></defs><g transform="translate(20 -31) scale(.985)" filter="url(#al)">{tutto}</g></svg>')
print(len(C),'buchi')
