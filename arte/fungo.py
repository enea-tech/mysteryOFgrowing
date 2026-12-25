# Fungo Ronzante: spugnola aliena col cappello ad alveare, gli inquilini fanno baccano e lui ha i tappi nelle orecchie. Sta in uno stivale sfondato
from china import *
from china import occhio
FASE=globals().get('FASE',4)   # 0 bottone chiuso, 1 dorme in silenzio, 2 primi buchi e primo inquilino, 3 condominio senza tappi, 4 maturo (vedi fungo_fasi.py)
S0=(.5,.68,.82,.93,1)[FASE];KK=.92*S0;Y0=(528,900,905,905,905)[FASE]   # grandezza della testa e quota (locale) a cui entra nella terra
KX,KY=((1,1),(.74,.92),(.85,.95),(.95,.98),(1,1))[FASE];TC='' if KX==1 else f'translate(570 520) scale({KX} {KY}) translate(-570 -520) '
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
# zolle: ogni zolla ha luce, ombra e un filo d'inchiostro solo se e' grossa
def zolla(x,y,z,col=None):
    n=7;P=[(x+math.cos(k/n*6.283)*z*random.uniform(.6,1.3),y+math.sin(k/n*6.283)*z*random.uniform(.4,.95)) for k in range(n)];col=col or random.choice(('#6b4630','#5a3a28','#7a5236','#4a2f22'))
    s=(shape([(a+z*.06,b+z*.2) for a,b in P],'#160b0c','opacity=".85"') if z>4 else '')+shape(P,col)
    return s+shape([(x-z*.6,y-z*.1),(x-z*.3,y-z*.5),(x+z*.25,y-z*.5),(x+z*.1,y-z*.2)],'#a87a50','opacity=".85"')+(shape([(x-z*.4,y+z*.35),(x+z*.5,y+z*.1),(x+z*.6,y+z*.4),(x,y+z*.6)],'#2a1712','opacity=".7"') if z>5 else '')
def terra(f,x0,x1,n,z0,z1):   # f(x)=(alto,basso) della striscia di terra; dietro piccole e scure, davanti piu' grosse
    L=[]
    for _ in range(n):x=random.uniform(x0,x1);a,b=f(x);t=random.random();L.append((a+(b-a)*t,x,t))
    return ''.join(zolla(x,y,random.uniform(z0,z0+(z1-z0)*(.35+.65*t))) for y,x,t in sorted(L))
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
PR=cr([(-.02,170),(.0,168),(.1,160),(.2,156),(.32,160),(.5,168),(1.04,170)] if FASE==0 else [(a,min(b,322*KX-24-a*60) if FASE<4 and a<.2 else b) for a,b in((-.02,262),(.0,260),(.1,246),(.17,212),(.24,170),(.32,146),(.46,156),(.64,164),(.8,154),(.94,138),(1.04,132))],False,12)
def W(v):
    for a,b in zip(PR,PR[1:]):
        if a[0]<=v<=b[0]:return a[1]+(b[1]-a[1])*(v-a[0])/(b[0]-a[0]+1e-9)
    return PR[-1][1] if v>.5 else PR[0][1]
cx=lambda v:572-34*v+12*math.sin(v*4.2)
def M(u,v):k=math.sin(max(-1,min(1,u))*1.5708);return (cx(v)+k*W(v)*(1+.018*math.sin(v*13+u*4)),455+v*480+6*math.sin(u*5+v*3))
mer=lambda u,a,b,du=0,n=8:[M(u+du*(i/(n-1))**1.4+.014*math.sin(i*1.4+u*17),a+(b-a)*i/(n-1)) for i in range(n)]
SIL=[M(-1,i/16) for i in range(17)]+[M(1,1-i/16) for i in range(17)]
# orecchie: escono dal gambo, stessa pelle e stessa luce. d = distanza dalla testa verso fuori
def ore(jx,jy,fl,k=1):
    f=lambda L:[(jx-fl*d*k,jy+y*k) for d,y in L]
    return f([(-34,-74),(-4,-80),(34,-92),(74,-88),(104,-60),(114,-18),(104,24),(80,58),(48,82),(18,92),(-4,112),(-34,120)]),f
OS,fs=ore(430,628,1);OD,fd=ore(716,622,-1,.97)
def orecchio(f,P,sc):
    # conca: buio sfumato che gira attorno al condotto, poi le pieghe della cartilagine
    r=clip(cr(P,True),sf(*f([(40,4)])[0],44,50,'#4a3a48' if sc else '#6a5a5c',.85,1)+sf(*f([(34,8)])[0],30,34,'#2c1c2c',.8,1)+sf(*f([(92,-46)])[0],16,34,GA[2] if sc else '#efe8c4',.6 if sc else .95,1)+sf(*f([(60,66)])[0],40,16,'#3d3148' if sc else '#8a7d78',.7,1)+sf(*f([(26,74)])[0],20,16,GA[1] if sc else '#d9d0a8',.7,1))
    r+=brush(f([(6,-62),(40,-72),(74,-62),(90,-30),(90,8),(74,38),(54,54)]),9,.15,.6)+brush(f([(18,-40),(44,-50),(66,-36),(72,-8),(64,22)]),7,.35,.6)
    r+=hatch(f([(38,-88),(76,-84),(102,-56),(111,-16),(101,24),(78,56)]),f([(38,-74),(70,-70),(90,-48),(97,-14),(89,18),(70,44)]),22,4.5,.05,lo=.3,hi=.85)
    # tappo di sughero: cono corto infilato nel condotto, si vede la faccia tonda
    F=f([(74,-29),(86,-12),(88,9),(79,30),(63,35),(50,21),(48,-5),(57,-27)]);B=f([(69,-30),(42,-28),(12,-26),(2,4),(12,34),(40,37),(67,36)])
    if FASE==4:
        r+=sf(*f([(46,42)])[0],36,10,'#2a1824',.75,0)
        r+=shape(B,'#9c6d43')+clip(cr(B,True),sf(*f([(40,-16)])[0],30,9,'#cf9f6a',.9,0)+sf(*f([(34,24)])[0],36,12,'#472a24',.9,0)+sf(*f([(10,4)])[0],16,32,'#2a1720',.95,0)+dots(*f([(38,4)])[0],26,20,12,1.6,3.6,'#50301f',.85))+brush(f([(66,-31),(40,-29),(14,-27)]),7,.1,.6)+brush(f([(64,37),(40,38),(14,35)]),8,.1,.6)
        x,y=f([(68,3)])[0];r+=shape(F,'#c4915a' if sc else '#d2a068',f'stroke="{INK}" stroke-width="7" stroke-linejoin="round"')+clip(cr(F,True),sf(x-8,y-14,14,12,'#edca92' if not sc else '#d9ab74',.9,0)+sf(x+9,y+20,18,12,'#76492f',.8,0)+''.join(shape([(x+a-z,y+b),(x+a,y+b-z*.8),(x+a+z,y+b+z*.3),(x+a-z*.2,y+b+z*.8)],'#5d3822') for a,b,z in((-6,-8,3.4),(5,-13,2.4),(7,4,3.6),(-5,9,2.6),(2,18,3),(-9,1,1.8))))
    else:r+=shape(f([(10,-22),(30,-26),(46,-12),(48,10),(36,26),(12,28)]),'#160b14','filter="url(#b0)"')
    # trago: la pelle del viso passa davanti al tappo e lo stringe
    T=f([(-30,-36),(-6,-34),(12,-22),(22,-6),(23,8),(15,22),(0,34),(-30,40)]);i=nuovo();q=path(cr(T,True))
    r+=sf(*f([(24,4)])[0],9,26,'#160b14',.75,0)
    r+=f'<clipPath id="c{i}"><path d="{q}"/></clipPath><g clip-path="url(#c{i})" mask="url(#mt{"d" if sc else "s"})"><path d="{q}" fill="{"#8c8288" if sc else "#cfc69e"}"/>'+sf(*f([(6,-14)])[0],13,14,'#a89c9c' if sc else '#f0e9c6',.9,0)+sf(*f([(14,24)])[0],16,12,'#4f435a' if sc else '#8f8478',.8,0)+'</g>'
    r+=brush(f([(-2,-37),(12,-24),(22,-7),(23,8),(15,22),(2,34)]),10,.5,.5)
    # la pelle stretta dal tappo fa le grinze
    for P2 in() if FASE<4 else([(48,38),(46,48),(38,56)],[(28,36),(22,46),(12,50)]):r+=brush(f(P2),6,.1,.7)
    return r+brush(P[1:11],15,.35,.35)
S_=cr(SIL,True,4);UN=nuovo();o.append(f'<clipPath id="c{UN}">'+''.join(f'<path d="{path(q)}"/>' for q in((S_,cr(OS,True),cr(OD,True)) if FASE else (S_,)))+'</clipPath>')
c=f'<rect x="250" y="400" width="640" height="620" fill="{GA[1]}"/>'+sf(480,680,86,230,'#f1ebc8',.85)+sf(400,600,70,60,'#e4dcb6',.7)+sf(738,720,86,300,'#4d4358',.9)+sf(560,930,200,54,'#4a3a44',.6)
for _ in range(150):
    u=random.uniform(-1,1);a=random.uniform(0,.75);e=min(1.02,a+random.uniform(.1,.35))
    if abs(u)>.72 and e>.2 and a<.56:continue
    c+=brush(mer(u,a,e,random.uniform(-.05,.05)),random.uniform(3,7),.3,.6,random.choice((GA[0],GA[2],'#857c68') if u<.2 else (GA[2],'#3f3548','#857c68')),.7)
for _ in range(26):x,y=M(random.uniform(-.9,.9),random.uniform(.1,.98));c+=sf(x,y,random.uniform(8,20),random.uniform(6,14),random.choice(('#8f7f5c','#9aa067','#75657a')),.5,0)
c+=hatch([M(.98,.54+i*.052) for i in range(10)],[M(.55,.56+i*.052) for i in range(10)],24,7,.06,lo=.3,hi=.95)+hatch([M(-.99,.56+i*.05) for i in range(10)],[M(-.72,.58+i*.05) for i in range(10)],16,5,-.06,lo=.3,hi=.8)
# base sporca di terra: la pelle si scurisce a chiazze verso il basso, senza riga
for _ in range(34):u=random.uniform(-1,1);x,y=M(u,(1 if FASE else .33)-abs(random.gauss(0,.05 if FASE else .02)));c+=sf(x,y,random.uniform(12,30),random.uniform(8,22),random.choice(('#6b4a34','#543826','#7d5a3e')),.5,1)
o.append(f'<g clip-path="url(#c{UN})">{c}</g>'+brush(SIL[:3],17,.02,.7)+brush(SIL[9:17],19,.6,.02)+brush(SIL[17:25],23,.02,.6)+brush(SIL[31:],19,.7,.02))
if FASE:o.append(orecchio(fs,OS,0)+orecchio(fd,OD,1))
o.append(clip(S_,''.join(brush(mer(u,.08,random.uniform(.17,.22)+(1-abs(u))*random.uniform(0,.05)),random.uniform(6,10),.05,.85,INK,.9)+brush([(x-7,y) for x,y in mer(u,.08,.2)],5,.05,.8,'#efe6bf' if u<.3 else '#9d93a0',.7) for u in[-.8+k*.084 for k in range(20)])))
# ── faccia ──
F=[]
PAL=('#a39a74','#d2caa0')
def chiuso(cx_,cy,a,h,rot,fl,pal,strizza=0):
    f=lambda L:[(x*a*fl,y*h) for x,y in L];li=f([(-1.02,.08),(-.55,.2),(0,.22),(.5,.14),(1.04,-.06)] if strizza else [(-1.02,.08),(-.6,.4),(0,.54),(.6,.4),(1.04,.02)]);cre=f([(-1.12,-.18),(-.66,-.82),(-.05,-1.0),(.56,-.86),(1.18,-.3)])
    q=f'<g transform="translate({cx_} {cy}) rotate({rot})"><path d="{path(cr(cre)+cr(li)[::-1])}" fill="{pal[0]}"/>'+sf(0,-h*.3,a*.62,h*.3,pal[1],.95,1)+hatch(li,[(x*.96,y-h*.3) for x,y in li],16,4,.05,lo=.3,hi=.9)+brush(li,16,.15,.15)+brush(cre,9,.3,.3)+brush([(x*.8,y*.62-h*.02) for x,y in cre],5,.4,.45)
    for k in range(6):x,y=at(cr(li),.14+k*.145);q+=brush([(x,y),(x+x*.05,y+7),(x+x*.13,y+14)],7,.05,.8)
    if strizza:
        for P in([(1.02,-.02),(1.24,-.1),(1.42,-.3)],[(1.02,.06),(1.26,.08),(1.46,.0)],[(.98,.16),(1.2,.28),(1.4,.3)]):q+=brush(f(P),7,.05,.7)
        q+=brush(f([(-.7,.5),(0,.62),(.7,.42)]),7,.35,.4)
    return q+brush(f([(-.7,.86),(0,1.02),(.66,.84)]),5,.4,.45)+'</g>'
PD=('#8f8568','#b9b08c')
if FASE==4:
    F.append(sf(500,668,70,30,'#6d4f66',.55,1)+sf(640,664,70,30,'#57405a',.6,1))
    F.append(occhio(498,628,62,48,8,26,'#7fc4b4','#235a62',(14,-9),1,1,1,PAL)+occhio(640,622,62,48,-8,26,'#7fc4b4','#235a62',(16,-9),-1,1,2,('#8f8568','#b9b08c')))
    # borse e rughe
    for P,w in(([(446,672),(492,690),(546,676)],7),([(456,694),(496,710),(538,698)],6),([(594,672),(646,688),(692,666)],7),([(604,694),(646,706),(684,688)],6)):F.append(brush(P,w,.3,.5))
    # fronte aggrottata: due pieghe pesanti che scendono verso il naso
    for P,w in(([(440,574),(486,560),(528,572),(552,596)],13),([(698,564),(654,552),(612,566),(588,592)],13),([(462,548),(506,538),(548,552)],8),([(676,540),(636,532),(596,546)],8),([(560,560),(566,586),(560,604)],9),([(580,558),(578,582),(584,600)],8)):F.append(brush(P,w,.3,.45))
elif FASE==1:   # silenzio: dorme
    F.append(chiuso(498,628,62,48,6,1,PAL)+chiuso(640,622,62,48,-6,-1,PD))
    for P,w in(([(438,584),(472,556),(520,552),(556,572)],10),([(700,574),(664,548),(616,550),(586,570)],10)):F.append(brush(P,w,.35,.45))
elif FASE==2:   # il primo ronzio: un occhio aperto, sopracciglio su
    F.append(sf(500,664,64,24,'#6d4f66',.35,1)+occhio(496,626,63,58,4,27,'#7fc4b4','#235a62',(-17,-4),1,1,1,PAL)+chiuso(642,626,60,44,-10,-1,PD,1))
    for P,w in(([(430,572),(466,540),(520,536),(560,562)],13),([(698,570),(654,556),(612,568),(588,592)],13),([(676,544),(636,536),(598,548)],7),([(578,562),(577,584),(583,602)],8),([(446,674),(492,692),(546,678)],6)):F.append(brush(P,w,.3,.45))
else:   # condominio pieno: sguardo torvo di lato, fronte tutta giu'
    F.append(sf(500,668,70,30,'#6d4f66',.45,1)+sf(640,664,70,30,'#57405a',.5,1)+occhio(498,630,62,50,12,26,'#7fc4b4','#235a62',(-17,-5),1,1,1,PAL)+occhio(640,624,62,50,-12,26,'#7fc4b4','#235a62',(-13,-5),-1,1,2,PD))
    for P,w in(([(434,566),(482,560),(530,580),(558,608)],16),([(702,556),(656,554),(608,574),(584,604)],16),([(458,542),(506,540),(548,560)],8),([(680,534),(636,534),(594,554)],8),([(558,560),(566,590),(562,612)],9),([(582,558),(578,586),(582,608)],9),([(446,674),(492,692),(546,678)],7),([(594,674),(646,690),(692,668)],7)):F.append(brush(P,w,.3,.45))
# naso lungo e pesante, che cresce dalla fronte
N=[(556,600),(546,650),(528,700),(514,738),(530,764),(556,762),(576,772),(600,760),(626,758),(638,730),(620,694),(600,648),(590,600)]
F.append(shape([(520,756),(576,790),(640,752),(650,790),(580,812),(516,790)],'#5f5262','opacity=".6" filter="url(#b1)"')+shape(N,'#bdb38a')+clip(cr(N,True),sf(552,700,24,60,'#f3ecc8',.95,1)+sf(618,710,26,70,'#75667a',.85,1)+sf(570,772,60,16,'#6d5a66',.8,1)+hatch([(626,640),(640,700),(640,760)],[(590,650),(598,710),(600,760)],13,6,.05)))
F.append(brush([(550,612),(544,654),(526,700),(512,738),(528,766),(552,762)],12,.4,.2)+brush([(552,760),(576,774),(602,760)],10,.2,.2)+brush([(600,760),(628,760),(640,730),(622,694),(604,652),(598,620)],12,.2,.45)+shape([(534,748),(546,740),(556,748),(546,758)],INK)+shape([(604,746),(616,738),(624,746),(614,756)],INK)+brush([(536,724),(552,716),(566,726)],6,.4,.5)+brush([(610,726),(620,716),(632,724)],5,.4,.5))
# bocca: smorfia all'ingiu', labbro di sotto che sporge
if FASE==4:
    F.append(shape([(478,846),(520,824),(576,818),(634,822),(676,840),(650,868),(580,876),(508,870)],'#a8867e')+clip(cr([(478,846),(520,824),(576,818),(634,822),(676,840),(650,868),(580,876),(508,870)],True),sf(530,852,50,10,'#dcbda6',.9,0)+sf(640,860,40,20,'#5b3f50',.8,0)+hatch([(500,846),(580,838),(664,842)],[(506,872),(580,880),(652,870)],20,4,.04,lo=.4,hi=.9)))
    F.append(brush([(462,862),(484,838),(524,820),(576,814),(632,818),(672,832),(696,854)],15,.2,.2)+brush([(504,870),(580,882),(652,870)],8,.35,.35)+brush([(520,898),(580,906),(636,896)],7,.4,.4)+brush([(448,770),(456,806),(446,846),(456,876)],10,.4,.6)+brush([(694,758),(690,796),(704,836),(698,866)],10,.4,.6)+brush([(470,760),(476,790)],6,.3,.6)+brush([(530,800),(576,794),(624,798)],6,.4,.4))
else:
    LB=[[(504,846),(576,856),(652,842),(578,878)],[(504,846),(576,856),(652,842),(632,868),(578,878),(526,870)],[(500,850),(580,850),(664,842),(640,866),(580,874),(522,870)],[(484,866),(550,848),(610,850),(652,846),(640,868),(576,882),(510,882)]][FASE]
    F.append(shape(LB,'#a8867e')+clip(cr(LB,True),sf(540,856,44,9,'#dcbda6',.9,0)+sf(640,866,36,16,'#5b3f50',.7,0)+hatch([(506,850),(580,852),(656,844)],[(512,874),(580,880),(648,866)],16,4,.04,lo=.3,hi=.8)))
    if FASE==3:   # ringhio storto: da un lato si vedono i denti
        BD=[(600,840),(640,818),(692,796),(700,806),(684,832),(648,848),(608,852)];F.append(shape(BD,'#1a0c14')+clip(cr(BD,True),''.join(shape([(x,y),(x+15,y-6),(x+18,y+h),(x+9,y+h+4),(x+2,y+h)],c,f'stroke="{INK}" stroke-width="4" stroke-linejoin="round"') for x,y,h,c in((616,832,16,'#cdbb82'),(634,823,20,'#d9ca94'),(653,814,20,'#cdbb82'),(671,806,17,'#b3a271'))))+brush(BD,9,closed=True))
    F.append(brush([[(482,824),(518,840),(678,818)],[(482,824),(518,840),(576,848),(634,838),(678,818)],[(480,850),(524,838),(580,842),(634,834),(682,842)],[(466,876),(490,852),(540,836),(596,838),(640,818),(694,794)]][FASE],(0,12,13,15)[FASE],.2,.2)+brush([(506,870+4*(FASE==3)),(580,882),(648,868)],7,.35,.4)+brush([(530,804),(576,798),(624,802)],5,.4,.4)+brush([(520,900),(580,908),(636,898)],6,.4,.4))
    w=(0,6,8,10)[FASE];F.append(brush([(454,776),(460,808),(452,842)],w,.4,.6)+brush([(690,762),(688,792),(698,822)],w,.4,.6))
if FASE:o.append('<g transform="translate(0 28) scale(1 .95)">'+''.join(F)+'</g>')
# ── cappello ad alveare ──
CAP=[(250,484),(228,398),(252,300),(318,196),(420,120),(548,82),(676,98),(790,166),(872,274),(912,392),(894,482),(846,526),(786,506),(716,534),(640,508),(560,530),(486,508),(414,538),(344,512),(292,528)]
if FASE==0:CAP=[(398,506),(352,428),(350,316),(404,196),(502,118),(592,102),(690,136),(772,228),(806,344),(792,448),(752,512),(664,546),(572,532),(474,550)]
Q=cr(CAP,True);dn=dentro(Q);CX,CY,RX,RY=570,330,345,262
o.append(clip(S_,f'<path d="{path(Q)}" fill="#1c1020" opacity=".5" transform="{TC}translate(10 26)" filter="url(#b1)"/>'))
k0=len(o)
def met(x,y):return max(.34,math.sqrt(max(0,1-((x-CX)/RX)**2*.92))),max(.42,math.sqrt(max(0,1-max(0,(CY+30-y)/RY)**2*.8)))
G=[(438,300,1.7),(690,372,1.55),(596,196,1.35)];D=lambda x,y:58*max([1]+[1+(g-1)*math.exp(-((x-a)**2+(y-b)**2)/70**2) for a,b,g in G])
dist=lambda a,b,p,q:(lambda s:math.hypot((a-p)/s[0],(b-q)/s[1]/1.22))(met((a+p)/2,(b+q)/2))
random.seed(77)
C=[(438, 300),(690, 372),(596, 196),(550, 450),(357, 162),(831, 448),(888, 380),(737, 128),(310, 353),(330, 482),(812, 378),(706, 226),(380, 401),(789, 286),(231, 366),(268, 270),(529, 101),(645, 90),(484, 390),(510, 193),(384, 222),(642, 461),(573, 336),(831, 240),(632, 130),(857, 340),(720, 457),(875, 468),(431, 499),(283, 431),(486, 469),(331, 271),(307, 214),(792, 188),(486, 138),(403, 134),(431, 186),(613, 273),(530, 280),(255, 339),(787, 465),(584, 87),(679, 171),(380, 476),(252, 458),(735, 295),(762, 395),(911, 394)]
OCC=[3, 5, 8, 10, 12, 13, 18, 22, 36, 38, 43, 46]
pozzi=[]
for i,(x,y) in enumerate(C):
    if FASE==0 and not dn(x,y):continue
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
    if FASE<4:   # da giovane i buchi sono fossette chiuse, poi si aprono uno alla volta sempre negli stessi punti
        n_=C.index((x,y));g=n_*7%48;ap=(0,0,(.8 if g<15 or n_<3 else 0),(.94 if g<41 or n_<3 else .62))[FASE]
        if not ap:
            if FASE<2 and g>27:continue
            z=.5 if FASE<2 else .42;P2=[(x+(a-x)*z,y+(b-y)*z) for a,b in P]
            c+=sf(x-r*.02,y-r*.02,r*.44,r*.4,'#7a3f1e',.7,0)+shape([(x+(a-x)*z*.72,y+(b-y)*z*.72) for a,b in P],'#7d431f' if x+y<960 else '#4a2230','opacity=".85" filter="url(#b0)"')+brush([P2[k] for k in(8,9,10,11,12,13,14,15,16)],max(5,r*.15),.35,.35)+brush([P2[k] for k in(0,1,2,3,4,5,6)],max(4,r*.1),.35,.35,'#f6dc97' if x+y<960 else '#a8683a',.85);continue
        P=[(x+(a-x)*ap,y+(b-y)*ap) for a,b in P];r*=ap
    q=cr(P,True,5);lu=x+y<960
    # orlo rialzato, parete interna in luce in basso a destra, fondo buio spostato verso la luce
    c+=brush([(x+(a-x)*1.13,y+(b-y)*1.13) for a,b in P],max(4,r*.15),closed=True,c='#f4d389' if lu else '#a8683a',op=.7)
    fondo=[(x-r*.1+(a-x)*.8,y-r*.12+(b-y)*.8) for a,b in P]
    s=f'<path d="{path(q)}" fill="{"#a4622f" if lu else "#6d3a2c"}"/>'+sf(x+r*.6,y+r*.65,r*.6,r*.55,'#e3a552' if lu else '#8f5434',.95,0)+shape(fondo,'#2a121f',f'filter="url(#b0)"')+shape([(x-r*.16+(a-x)*.6,y-r*.2+(b-y)*.6) for a,b in P],'#12080f')
    s+=hatch([P[k] for k in(16,17,0,1,2,3,4,5,6)],[(x+(P[k][0]-x)*.5,y+(P[k][1]-y)*.5) for k in(16,17,0,1,2,3,4,5,6)],int(6+r/4),max(3,r*.09),.05,lo=.4,hi=.95)
    c+=clip(q,s)+brush(P,max(6,r*.2),closed=True)
    if (x,y) in[C[k] for k in((),(),(8,22,36),OCC[:9],OCC)[FASE]]:occ.append((x,y,r))
if FASE==0:c+=''.join(sf(random.uniform(400,760),random.uniform(500,540),random.uniform(20,46),random.uniform(12,24),random.choice(('#6b4a34','#4a3020','#5a3a28')),.6,1) for _ in range(26))
o.append(clip(Q,c))
# occhietti nel buio
for x,y,r in occ:
    for d in(-1,1):o.append(f'<ellipse cx="{x-r*.12+d*r*.2:.1f}" cy="{y-r*.1:.1f}" rx="{r*.13:.1f}" ry="{r*.15:.1f}" fill="#d9e27a"/><circle cx="{x-r*.09+d*r*.2:.1f}" cy="{y-r*.07:.1f}" r="{r*.055:.1f}" fill="{INK}"/>')
o.append(brush(CAP,24,closed=True)+hatch(CAP[10:],[(x,y-26) for x,y in CAP[10:]],52,5,.03,lo=.4,hi=1))
# inquilini: due che escono dai buchi grandi, uno sul naso, tre in volo
if FASE>2:o.append(clip([(300,60),(560,60),(560,322),(300,330)],moscerino(432,296,46,-38,-1))+brush([(396,318),(420,334),(452,332),(476,314)],10,.3,.3))
if FASE>3:o.append(clip([(560,240),(840,240),(840,398),(560,392)],moscerino(700,372,44,-52,1))+brush([(664,390),(692,404),(722,396),(738,380)],10,.3,.3))
if TC:o[k0:]=[f'<g transform="{TC}">'+''.join(o[k0:])+'</g>']
if FASE>3:o.append(moscerino(574,676,27,4,1))
fuori=[lambda:'',lambda:'',lambda:moscerino(166,430,60,-8,1),lambda:moscerino(172,232,55,-14,1)+moscerino(1010,420,56,10,-1),lambda:moscerino(168,214,50,-14,1)+moscerino(980,196,54,12,-1)+moscerino(966,560,42,-20,-1)][FASE]()
# ── stivale ──
random.seed(5)
BO=[(358,870),(352,930),(366,1000),(352,1060),(344,1116),(352,1146),(460,1152),(600,1148),(760,1146),(900,1144),(974,1134),(1004,1092),(990,1022),(938,976),(872,968),(816,982),(768,964),(738,924),(728,870)]
el=lambda a0,a1,rx=184,ry=50,cx_=542,cy=868,n=26:[(cx_+math.cos(math.radians(a0+(a1-a0)*k/n))*rx,cy+math.sin(math.radians(a0+(a1-a0)*k/n))*ry) for k in range(n+1)]
LI=[(660,890),(664,842),(686,812),(726,800),(772,806),(800,826),(796,848),(768,858),(750,876),(738,904)]
dietro=f'<path d="{path(el(0,360))}" fill="#170d14"/>'+brush(el(180,360),30,.02,.02,mn=.8)+brush(el(180,360),15,.02,.02,CU[1],mn=.8)+brush([(x,y-3) for x,y in el(190,300)],5,.3,.3,'#dba878',.9)+shape(el(0,360,168,40,542,872)[::3],'#2c1a14')+dots(542,866,154,28,90,2,7,'#5e3b28',.9)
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
BU=[(852,1062),(858,1036),(876,1026),(892,1012),(916,1020),(938,1008),(962,1018),(978,1040),(980,1066),(966,1090),(936,1102),(900,1104),(870,1092)]
b=clip(SU,b)+brush(BO,22,.02,.02)
def baby(x,y,h,g,z,sc=0,e=1.0):   # x,y piede; h altezza del gambo; g pendenza; z mezza larghezza del cappello
    tx,ty=x+g,y-h;an=math.degrees(math.atan2(g*1.5,h));w=z*.4
    L=[(x-w*1.5,y+4),(x-w*1.15,y-h*.22),(x+g*.35-w*.95,y-h*.5),(tx-w,ty+2)];R=[(tx+w,ty+2),(x+g*.35+w*.95,y-h*.5),(x+w*1.2,y-h*.22),(x+w*1.55,y+4)];S=L+R
    r=shape(S,GA[1],f'stroke="{INK}" stroke-width="8" stroke-linejoin="round"')+clip(cr(S,True),sf(x+g*.4-w*.6,y-h*.5,w*.5,h*.5,'#f1ebc8',.95,0)+sf(x+g*.5+w*.9,y-h*.45,w*.6,h*.6,'#5a4c62',.9,0)+sf(x,y+2,w*2,h*.2,'#5a3d2a',.8,0)+sf(tx,ty+z*.16,w*1.6,z*.2,'#2a1822',.8,0)+''.join(brush([(x+w*1.3*t,y),(x+g*.35+w*.8*t,y-h*.5),(tx+w*.8*t,ty)],3,.3,.5,'#75695f' if t<.3 else '#3f3344',.8) for t in(-.55,-.1,.3,.7)))
    K=[(-.62,.34),(-.94,.12),(-1.02,-.36),(-.82,-.92),(-.42,-1.36),(.04,-1.5),(.48,-1.32),(.86,-.9),(1.02,-.36),(.92,.12),(.6,.36),(.28,.26),(0,.38),(-.3,.27)];K=[(a*z,b*z*e+random.uniform(-.04,.04)*z) for a,b in K];Q_=cr(K,True)
    q=f'<path d="{path(Q_)}" fill="{MI[1]}" stroke="{INK}" stroke-width="9" stroke-linejoin="round"/>';d=sf(-z*.45,-z*.85,z*.5,z*.6,'#f6d283',.95,0)+sf(z*.9,-z*.2,z*.5,z*1.0,'#54263a',.9,0)+sf(0,z*.36,z,z*.16,'#5a2c28',.8,0)
    for a,b,p,t in((-.3,-1.04,.15,.17),(.34,-1.0,.15,.18),(-.7,-.5,.13,.22),(-.04,-.5,.21,.24),(.64,-.46,.14,.22),(-.4,.02,.18,.15),(.26,.04,.19,.15)):
        P=[(a*z+math.cos(k/9*6.283)*p*z*random.uniform(.86,1.12),b*z*e+math.sin(k/9*6.283)*t*z*e*random.uniform(.86,1.12)) for k in range(9)];cx_,cy_=a*z,b*z*e
        d+=brush([(cx_+(u-cx_)*1.2+1.5,cy_+(v-cy_)*1.2+1.5) for u,v in P],3.5,closed=True,c='#f4d389' if a<.2 else '#a8683a',op=.7)+clip(cr(P,True),f'<path d="{path(cr(P,True))}" fill="{"#a4622f" if a<.3 else "#6d3a2c"}"/>'+shape([(cx_-z*.03+(u-cx_)*.72,cy_-z*.05+(v-cy_)*.72) for u,v in P],'#1a0b14'))+brush(P,max(3.5,z*.11),closed=True)
    return r+f'<g transform="translate({tx:.1f} {ty:.1f}) rotate({an:.1f})">'+q+clip(Q_,d)+'</g>'
random.seed(12);fondo=lambda x:1076-16*math.sqrt(max(0,1-((x-916)/66)**2))
# ombra dei cappelli sul cuoio, buio del buco, terra dentro
buco=clip(SU,sf(936,1002,46,34,'#2a1218',.65,1)+sf(866,1044,30,30,'#2a1218',.55,1)+sf(1000,1050,24,30,'#2a1218',.55,1))+shape(BU,'#170b14',f'stroke="{INK}" stroke-width="9" stroke-linejoin="round"')+clip(cr(BU,True),sf(916,1090,64,18,'#4a2f22',1,0)+sf(916,1078,70,16,'#4a2f22',1,0)+(shape([(846,1110)]+[(846+i*14,fondo(846+i*14)-5) for i in range(11)]+[(988,1110)],'#4a2f22') if FASE<3 else '')+terra(lambda x:(fondo(x)-4,1100),852,982,80,2.5,6))+brush([(850,1056),(856,1032),(874,1021),(892,1009),(916,1016),(938,1004),(962,1013),(980,1034),(985,1056)],7,.3,.4,'#dba878')
mini=[lambda:baby(922,1090,20,5,17,0,.95),lambda:baby(922,1088,32,7,21,0,1.02)+baby(892,1091,13,-4,12,0,.9),lambda:baby(893,1086,28,-12,18,0,.95)+baby(924,1088,52,10,26,0,1.08),lambda:baby(894,1082,52,-26,25,0,.98)+baby(956,1086,26,18,17,1,1.05)+baby(926,1088,66,12,30,0,1.12),lambda:baby(894,1080,62,-32,28,0,.98)+baby(960,1084,34,24,20,1,1.12)+baby(926,1088,84,16,36,0,1.2)+baby(898,1092,16,-7,13,0,.9)][FASE]()
mini+=clip(cr(BU,True),''.join(sf(x,1090,20,6,'#160b0c',.7,0) for x in(896,926,958))+terra(lambda x:(fondo(x)+15,1108),850,984,60,3,8.5))
# cuoio strappato: spessore chiaro del taglio e due lembi
labbro=brush([(850,1066),(866,1092),(900,1106),(936,1104),(968,1092),(982,1066)],13,.2,.2)+brush([(851,1072),(866,1097),(900,1111),(937,1109),(970,1096),(984,1070)],7,.3,.3,'#dba878')+brush([(868,1096),(858,1110),(862,1122)],8,.05,.8)+brush([(966,1094),(976,1106)],7,.05,.8)
# suola che si scolla
SO=[(332,1134),(420,1146),(560,1144),(760,1142),(870,1140),(944,1138),(1006,1142),(1020,1164),(1000,1186),(900,1190),(760,1188),(640,1186),(604,1170),(540,1168),(518,1190),(430,1194),(340,1190),(328,1162)]
s_=shape(SO,'#54485a')+clip(cr(SO,True),sf(440,1150,110,12,'#9a8b98',.9,0)+sf(780,1150,190,11,'#9a8b98',.85,0)+sf(960,1150,50,9,'#a596a2',.8,0)+hatch([(330,1196),(520,1196),(700,1194),(1010,1190)],[(334,1166),(520,1164),(700,1162),(1016,1164)],40,9,.02,lo=.6,hi=1))+brush(SO,19,closed=True)+brush([(340,1162),(430,1168),(530,1162),(700,1162),(860,1158),(1008,1164)],6,.1,.1)
# lacci: occhielli lungo l'apertura davanti, laccio sfatto che pende
OC=[(648,926),(658,950),(676,975),(704,1000)];FR=[(716,904),(726,930),(746,958),(784,986)]
la='';lac=lambda P,w=11:brush(P,w+10,.05,.05,mn=.8)+brush(P,w,.05,.05,'#cbbd92',mn=.8)+brush([(x-1,y-w*.22) for x,y in P],w*.3,.1,.2,'#f4ecca')
la+=brush([(626,894),(634,944),(656,990),(692,1026),(736,1048)],9,.1,.4)+''.join(brush([(x,y),(x+4,y+11)],4.5,.1,.3,'#e6d4a4') for x,y in((617,910),(622,934),(631,958),(644,980),(660,1000),(680,1018)))
for k in range(4):
    (x,y),(p,q)=OC[k],FR[k];la+=f'<ellipse cx="{x}" cy="{y}" rx="10" ry="10" fill="#8f8c84" stroke="{INK}" stroke-width="7"/>'+(lac([(x,y),((x+p)/2,(y+q)/2-7),(p,q)]) if k else '')
    if k<3:la+=lac([OC[k+1],((OC[k+1][0]+FR[k][0])/2+4,(OC[k+1][1]+FR[k][1])/2),FR[k]],9) if k else ''
la+=brush([(708,878),(722,922),(744,956),(790,988)],13,.1,.3)+lac([(648,926),(616,934),(590,964),(596,990),(572,1016)],10)+lac([(650,928),(628,956),(636,990),(622,1030),(634,1052)],10)+shape([(626,1048),(642,1050),(643,1070),(630,1071)],'#8f8c84',f'stroke="{INK}" stroke-width="6"')+shape([(576,1006),(586,1016),(572,1034),(560,1026)],'#8f8c84',f'stroke="{INK}" stroke-width="6"')
bordo_=brush(el(180,0),32,.02,.02,mn=.8)+brush(el(180,0),17,.02,.02,CU[1],mn=.8)+brush([(x,y-4) for x,y in el(174,70)],6,.2,.3,'#e8b98a',.95)+''.join(brush([(x,y-3),(x+2,y+7)],4,.1,.2,'#e6d4a4') for x,y in el(168,12)[1:-1:2])
# terra smossa attorno al gambo
HT=f'translate(0 865) translate(542 0) scale({KK}) translate(-542 {-Y0})'
def pari(x):t=max(0,1-((x-542)/170)**2);return 868-math.sqrt(t)*40,872+math.sqrt(t)*33
# il gambo e' tondo: la terra gli gira attorno in curva, piu' bassa davanti, e fa un montarozzo ai lati
XC,HW,YL,DP=((548,94,857,24),(534,91,856,20),(532,109,853,25),(530,123,851,28),(528,132,850,30))[FASE]
def attacco(x):t=max(0,1-((x-XC)/HW)**2);return max(875-41*math.sqrt(max(0,1-((x-542)/172)**2)),YL)+DP*math.sqrt(t)+3*math.sin(x*.09)+2.5*math.sin(x*.23+1)
bocca_t=clip(el(0,360,171,40,542,872),sf(542,880,170,40,'#3a2318',1,0)+terra(pari,374,712,190,3,8))
FT=[(372+i*8.5,attacco(372+i*8.5)) for i in range(41)]
davanti=clip(el(0,360,172,41,542,872)[:14]+[(370,872),(370,820),(714,820),(714,872)],
    shape(FT+[(714,930),(370,930)],'#3a2318')+sf(528,884,120,8,'#160b0c',.75,0)+terra(lambda x:(attacco(x)+5,pari(x)[1]),374,712,170,3,10)
    +''.join(zolla(x,attacco(x)+random.uniform(-3,5),random.uniform(4,11)) for x in[388+k*8.4+random.uniform(-4,4) for k in range(35)]))
# briciole rimaste attaccate alla pelle
briciole=''.join(zolla(x,attacco(x)-abs(random.gauss(0,16*S0))-5*S0,random.uniform(1.6,4)) for x in[random.uniform(XC-HW*120/132,XC+HW*120/132) for _ in range(int(34*S0))])
ombra_g=f'<g transform="{{HT}}"><g clip-path="url(#st)">'+''.join(sf(542+(x-542)/KK,Y0+(attacco(x)-865)/KK-4,26/S0,13/S0,'#1d1014',.55,1) for x in range(XC-HW+4,XC+HW,22))+'</g></g>'
HT=f'translate(0 865) translate(542 0) scale({KK}) translate(-542 {-Y0})'
suolo=ombra_g.replace('{HT}',HT)+briciole+davanti
lingua=shape(LI,CU[1])+clip(cr(LI,True),sf(706,830,36,30,'#d59a68',.9,1)+sf(770,846,40,18,CU[2],.9,0)+hatch([(796,846),(766,858),(744,900)],[(780,824),(744,838),(720,890)],14,5,.05))+brush(LI,16,.05,.05)+brush([(738,878),(744,850),(768,836),(796,838)],8,.3,.3)+''.join(brush([(x,y),(x+a,y+c)],4.5,.1,.3,'#e6d4a4') for x,y,a,c in((676,862,0,-11),(680,840,4,-10),(694,824,9,-7),(714,816,11,-3),(736,814,12,0),(758,817,11,3)))
tutto=f'<g transform="{HT}">'+fuori+'</g>'+dietro+bocca_t+f'<g transform="{HT}">'+''.join(o)+'</g>'+lingua+suolo+b+buco+mini+labbro+s_+la+bordo_
F_='<filter id="{}" x="-60%" y="-60%" width="220%" height="220%"><feGaussianBlur stdDeviation="{}"/></filter>'
open('strati/fungo'+('' if FASE==4 else f'-{FASE}')+'.svg','w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 1200" width="1200" height="1200"><defs><linearGradient id="gs" gradientUnits="userSpaceOnUse" x1="452" y1="0" x2="428" y2="0"><stop offset="0" stop-color="#000"/><stop offset="1" stop-color="#fff"/></linearGradient><mask id="mts" maskUnits="userSpaceOnUse" x="0" y="0" width="1200" height="1200"><rect width="1200" height="1200" fill="url(#gs)"/></mask><linearGradient id="gd" gradientUnits="userSpaceOnUse" x1="694" y1="0" x2="718" y2="0"><stop offset="0" stop-color="#000"/><stop offset="1" stop-color="#fff"/></linearGradient><mask id="mtd" maskUnits="userSpaceOnUse" x="0" y="0" width="1200" height="1200"><rect width="1200" height="1200" fill="url(#gd)"/></mask><clipPath id="st"><path d="{path(S_ if FASE else Q)}"/></clipPath>{F_.format("b0",4)}{F_.format("b1",9)}{F_.format("b2",6)}{F_.format("b3",34)}<filter id="al" x="-5%" y="-5%" width="110%" height="110%" color-interpolation-filters="sRGB"><feGaussianBlur in="SourceAlpha" stdDeviation="7" result="a"/><feComponentTransfer in="a" result="i"><feFuncA type="linear" slope="16" intercept="-2.6"/></feComponentTransfer><feFlood flood-color="{INK}"/><feComposite in2="i" operator="in" result="ne"/><feMerge><feMergeNode in="ne"/><feMergeNode in="SourceGraphic"/></feMerge></filter></defs><g transform="translate(20 -31) scale(.985)" filter="url(#al)">{tutto}</g></svg>')
print(len(C),'buchi')
