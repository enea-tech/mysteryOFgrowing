# Fungo Palombaro da giovane: richiamato alla fine di palombaro.py, usa il suo casco, la sua faccia e la sua mano
RG_=random.Random(70+FASE);MUF=('#fbfaea','#a9b9a4','#2c3c44');FANGO=('#7c8a58','#38442c','#0e1612')
scala=lambda s,k,x=548,y=592,dx=0,dy=0:f'<g transform="translate({x+dx} {y+dy}) scale({k}) translate({-x} {-y})">{s}</g>'
taglia_=lambda A,B,s:clip_e(A,B,s)
def dentro_a(x,y,Q):
    c=False
    for (a,b),(d,e) in zip(Q,Q[1:]+Q[:1]):
        if (b>y)!=(e>y) and x<(d-a)*(y-b)/(e-b)+a:c=not c
    return c
bolle=lambda L:''.join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#dff2b0" fill-opacity=".14" stroke="{INK}" stroke-width="{2+r*.18:.1f}" stroke-opacity=".55"/>'+brush(el(x,y,r*.72,r*.72,180,285,8),max(1.6,r*.2),.3,.3,'#f6ffd8',.9,0) for x,y,r in L)
def ife(x,y,g,l,w,R,n=0):   # filo di muffa che cammina sul vetro
    P=[(x,y)]
    for _ in range(5):g+=R.uniform(-.26,.26);x+=math.cos(g)*l/5;y+=math.sin(g)*l/5;P.append((x,y))
    s=brush(P,w+3.4,.02,.8,INK,.6,0,mn=.12)+brush(P,w,.02,.85,'#fbffec',1,0,mn=.12)
    for t in((2,3) if n<2 else ()):s+=ife(*P[t],g+R.choice((-1,1))*R.uniform(.45,.9),l*R.uniform(.45,.62),w*.66,R,n+1)
    return s
# ═══ quel che resta di lui ═══
def fede(x,y,r,g=-.25):   # l'anello, visto di tre quarti
    E=lambda a,b,n=34:[(x+math.cos(t)*a*math.cos(g)-math.sin(t)*b*math.sin(g),y+math.cos(t)*a*math.sin(g)+math.sin(t)*b*math.cos(g)) for t in np.linspace(0,6.283,n)];O,I=E(r,r*.52),E(r*.70,r*.30)
    return ombra(O[:16],8,.6,'b0',2,5)+nero(O,7)+f'<path d="{path(O)}{path(I)}" fill="#d9982c" fill-rule="evenodd"/>'+taglia_(O,I,brush(O[14:27],r*.20,.3,.3,'#fff2a8',1,0)+brush(O[2:14],r*.18,.3,.3,'#7a4212',.9,0))+nero(I,4)+f'<path d="{path(I)}" fill="#10201a"/>'+brush(I[2:15],r*.12,.3,.3,'#f6c85a',.9,0)
def dente_oro(x,y,k,g):
    c,s_=math.cos(g),math.sin(g);L=lambda P:[(x+k*(a*c-b*s_),y+k*(a*s_+b*c)) for a,b in P];T=cr(L([(-11,-14),(-4,-17),(1,-14),(6,-17),(12,-13),(12,-2),(9,8),(7,20),(3,22),(1,10),(-2,9),(-5,21),(-9,20),(-10,6),(-13,-3)]),True,6)
    return ombra(T[:len(T)//2],8,.55,'b0',2,5)+nero(T,6.5)+clip(T,volume(T,('#fff0a0','#cc8a26','#4a2212'),(x,y),(15*k,22*k),30,6,.52)+brush(L([(-6,-10),(-8,-2),(-6,6)]),3,.3,.4,'#fffbe0',.95,0))
def occhio_perso(x,y,r,gx,gy,seme,nervo):   # col suo nervo, come una coda
    R=random.Random(seme);s=corda(nervo,[r*.34,r*.24,r*.20,r*.17,r*.11][:len(nervo)],('#f0a894','#a04454','#3a0e24'),0,1,1,4.4)
    for k in(.3,-.3):s+=brush([(a+k*r*.2,b+k*r*.16) for a,b in nervo],2.4,.1,.5,'#6a1830',.7,0)
    return s+ombra(cerchio(x,y,r,r,20,0,170),14,.6,'b0',2,8)+globo(x,y,r,('#ffc65a','#b8541c'),gx,gy,seme,18)+brush(el(x,y,r*.80,r*.80,190,255),r*.13,.35,.45,'#fffdf0',.95,0)
def peli(cx,cy,r0,l,n,seme,g0=0,g1=6.283,k=0):   # pelo di muffa: corto, fitto, tutto attorno
    R=random.Random(seme);s=''
    for i in range(n):
        g=g0+(g1-g0)*(i+R.random())/n;d=l*R.uniform(.5,1.2);a=(cx+math.cos(g)*r0,cy+math.sin(g)*r0);b=(a[0]+math.cos(g+.25)*d*.6,a[1]+math.sin(g+.25)*d*.6);c=(a[0]+math.cos(g+.5)*d,a[1]+math.sin(g+.5)*d+d*.15);s+=brush([a,b,c],3.8,.05,.8,INK,.8,0)+brush([a,b,c],2,.05,.8,mix('#fbfaea','#b4c2b0',R.random()*.8+k),1,0)
    return s
YM=-34 if FASE==0 else 0;melma=cr([(330,1000),(330,742+YM),(384,728+YM),(420,744+YM),(466,736+YM),(520,752+YM),(580,744+YM),(640,752+YM),(690,734+YM),(730,742+YM),(770,720+YM),(790,1000)],True,6)
fondo=nero(melma,9)+clip(melma,volume(melma,FANGO,(548,800),(230,76),60,10,.42)+hatch([(400,752+YM),(560,766+YM),(710,752+YM)],[(410,772+YM),(560,790+YM),(700,772+YM)],22,3.4,.05,lo=.2,hi=.8)+''.join(brush([(x,y),(x+10,y-4),(x+22,y)],3.4,.3,.4,'#aab878',.7) for x,y in((408,746+YM),(470,748+YM),(600,756+YM),(668,750+YM),(706,744+YM))))
# ═══ VETRO: verde, spesso, con dentro la luce della luna ═══
def vetro(tinta_=.22,buco_=None,om=.62):
    i=nuovo();ver=f'<clipPath id="c{i}"><path d="{path(FI_)}"/></clipPath><path clip-path="url(#c{i})" d="M300,340H800V850H300Z{path(buco_) if buco_ else ''}" fill-rule="evenodd" fill="{mix('#ffffff','#5fa868',tinta_)}" style="mix-blend-mode:multiply"/>'
    r=f'<g filter="url(#b0)"><path d="M420,392 L486,392 L376,640 L350,560Z" fill="#eaffd8" opacity=".17"/><path d="M506,392 L528,392 L392,700 L378,668Z" fill="#eaffd8" opacity=".13"/></g><path d="{path(FI_)}" fill="none" stroke="#04110d" stroke-width="46" opacity="{om}" filter="url(#b1)"/>'+brush(el(PX,PY,162,170,186,248),13,.35,.45,'#f4ffe6',.80,0)+brush(el(PX,PY,164,172,254,268),8,.4,.4,'#f4ffe6',.7,0)+brush(el(PX,PY,166,174,20,62),7,.4,.5,'#bfe89a',.45,0)
    for x,y,l,g in((640,470,34,.8),(654,476,22,.7),(450,690,26,-.5)):r+=brush([(x,y),(x+l*math.cos(g),y+l*math.sin(g))],2,.2,.6,'#f0ffe0',.55,0)
    return ver+taglia_(cr([(300,340),(800,340),(800,850),(300,850)],True,1),buco_,clip(FI_,r)) if buco_ else ver+clip(FI_,r)
cavo=nero(FI_,8)+acqua(FI_,('#5f8a3c','#6a9a48','#5a8a44','#4c7a3c')[FASE],PX,PY+30,200,190)+clip(FI_,sf(470,520,90,110,'#cfe88a',.22,2)+f'<path d="{path(FI_)}" fill="none" stroke="#04080a" stroke-width="54" opacity=".62" filter="url(#b1)"/>')
davanti_=''
if FASE==0:
    yv=546;PEL=[(330,yv+6),(420,yv-3),(520,yv+3),(620,yv-3),(770,yv+5)]   # il pelo dell'acqua, sotto un palmo d'aria appannata
    aria=[(330,360),(770,360)]+PEL[::-1];neb=clip(aria,'<path d="M330,360H770V570H330Z" fill="#132622"/>'+sf(548,470,200,86,'#c6d8bc',.62,1)+sf(470,440,100,60,'#e8f2d8',.35,2)+''.join(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{r:.1f}" fill="#eef8dc" opacity="{o:.2f}"/>' for x,y,r,o in [(RG_.uniform(370,730),RG_.uniform(404,540),RG_.uniform(.8,2.6),RG_.uniform(.3,.8)) for _ in range(170)]))
    LT={'A':[[(0,1),(.45,0),(1,1)],[(.2,.64),(.8,.62)]],'I':[[(.5,0),(.5,1)]],'U':[[(0,0),(.04,.75),(.5,1.02),(.94,.76),(1,0)]],'T':[[(0,.03),(1,0)],[(.5,.02),(.52,1)]],'O':[[(.5,0),(.05,.3),(.08,.8),(.5,1),(.95,.76),(.92,.26),(.5,0)]]};x=658;scr=''   # scritto col dito, da dentro: per noi e' al contrario
    for i,c in enumerate('AIUTO'):
        w=14 if c=='I' else 38;h=50+3*math.sin(i*2);y=460+4*math.cos(i*3)
        for S_ in LT[c]:P=[(x-a*w,y+b*h) for a,b in S_];scr+=brush(P,11,.05,.08,'#0b1a18',.93,.10,mn=.7)+brush([(a+3.4,b+3.4) for a,b in P],2.2,.1,.2,'#f4ffe4',.7,0)
        if c in 'AUT':a,b=x-w*(.98 if c=='A' else .5),y+h;l=(24,0,16,30,0)[i];scr+=brush([(a,b-4),(a+1,b+l*.5),(a,b+l)],5,.1,.2,'#0b1a18',.9,.05,mn=.5)+f'<circle cx="{a:.0f}" cy="{b+l:.0f}" r="4" fill="#0b1a18"/>'
        x-=w+13
    cose=fede(636,704,25,-.30)+dente_oro(456,708,1.05,.75)+scala(occhio_perso(532,712,42,.22,-.62,5,[(556,744),(574,762),(570,784),(546,794),(520,788)]),1.06,532,712,8,-38)+''.join(brush([(522,751),(510+a,752+b),(498+a*1.6,752+b*2.1)],4.2,.05,.7,INK,.9,0)+brush([(522,751),(510+a,752+b),(498+a*1.6,752+b*2.1)],2.2,.05,.7,'#d88a86',1,0) for a,b in((0,-6),(-4,0),(0,6)))
    MF=cr([(478,694),(490,676),(510,672),(526,680),(522,700),(506,714),(488,712)],True,6);cose+='<g transform="translate(4 -42)">'+nero(MF,6)+clip(MF,volume(MF,MUF,(502,692),(26,22),30,7,.56))+peli(502,693,18,13,44,3,1.6,6.0)+peli(500,690,6,9,20,8,2.6,5.4,.1)+'</g>'
    cose+=brush([(500,722),(540,730),(584,722)],6,.3,.3)+brush([(502,725),(540,733),(582,725)],3.4,.3,.4,'#8a9a5c',.9)+brush([(610,718),(636,725),(662,717)],5,.3,.3)+brush([(438,727),(458,732),(478,727)],5,.3,.3)
    viso_=cavo+clip(FI_,fondo+cose+bolle(((524,606,6),(538,584,9),(522,562,5),(660,664,5),(652,640,4),(430,672,4)))+''.join(f'<circle cx="{RG_.uniform(380,720):.0f}" cy="{RG_.uniform(556,700):.0f}" r="{RG_.uniform(1,2.6):.1f}" fill="#dff0a0" opacity="{RG_.uniform(.25,.7):.2f}"/>' for _ in range(60))+sf(548,640,190,60,'#0a2018',.40,2)+neb+brush(PEL,8,.02,.02,INK,.8)+brush([(a,b-4) for a,b in PEL],4,.02,.02,'#e6f8b4',.95)+scr)+vetro(.30)
elif FASE==1:
    # la muffa: un'unica nuvola che sta decidendo di essere una faccia
    BM=(330,370,780,830);Xm,Ym=campo(BM);u=(Xm-548);v=(Ym-600);gn=lambda a,b,ra,rb,h:h*np.exp(-((u-a)/ra)**2-((v-b)/rb)**2)
    LOB=[(-8,-112,88,54),(-78,-88,54,50),(66,-96,60,48),(-120,-34,38,46),(118,-40,44,56),(0,-10,44,72),(-98,42,50,42),(92,50,50,40),(0,34,48,38),(-50,102,44,42),(48,106,46,40),(-4,140,54,38),(-44,-146,34,24),(24,-148,40,22),(-138,8,22,20),(146,14,20,22),(-116,82,20,17),(108,96,22,18),(134,-92,20,17),(-122,-92,22,18),(62,150,20,16),(-62,146,18,15)]
    zm=np.zeros_like(u)
    for i,(a,b,ra,rb) in enumerate(LOB):e=((u-a)/ra)**2+((v-b)/rb)**2+.13*np.sin(np.arctan2(v-b,u-a)*5+i*1.7)+.07*np.sin(np.arctan2(v-b,u-a)*11+i);zm=np.maximum(zm,np.sqrt(np.maximum(0,1-e))*(ra+rb)*.36)
    sag=zm>1;zm=sfoca(zm.astype(np.float32),5);zm=zm-gn(-80,-34,36,28,34)-gn(82,-34,36,30,44)+gn(0,16,26,40,20)+gn(-6,40,34,20,12)-gn(2,82,50,13,34)+gn(-80,-72,54,16,16)+gn(80,-74,54,16,16)-gn(-78,74,30,34,16)-gn(78,78,30,34,18)
    zm=zm+1.9*rum(zm.shape,2.2,3)+1.5*rum(zm.shape,5,4);scu=np.clip(gn(82,-34,38,32,1)*1.35+gn(2,82,52,13,1)*1.3+gn(-80,-34,38,28,1)*.8+gn(-78,76,26,30,1)*.45+gn(78,80,28,32,1)*.6+.18*rum(zm.shape,14,6),0,1)
    MU_=pelle_unica(zm,BM,(MUF,('#8fa09a','#3c4650','#0c1218'),lambda x,y:scu),.50,.52,.014,1.0,.03*rum(zm.shape,1.6,7)-.30*np.clip(gn(82,-34,30,25,1)+gn(2,82,46,9,1),0,1))
    SAG=[]   # contorno della nuvola
    for i in range(150):
        g=i/150*6.283;r=max((r for r in range(40,215,2) if 0<=int(230+math.sin(g)*r)<sag.shape[0] and 0<=int(218+math.cos(g)*r)<sag.shape[1] and sag[int(230+math.sin(g)*r),int(218+math.cos(g)*r)]),default=60);SAG.append((548+math.cos(g)*r,600+math.sin(g)*r))
    SG_=cr(SAG[::1],True,2);fili=''.join(ife(548+math.cos(g)*104,600+math.sin(g)*120,g,l,w,RG_) for g,l,w in((-2.75,120,8),(-2.25,116,7),(-1.72,96,7),(-1.2,100,7),(-.62,124,8),(-.05,120,7),(.40,116,7),(.80,104,6),(2.35,100,6),(2.75,112,7),(3.1,110,7)))
    pel=''.join((lambda x,y,g:peli(x,y,0,13,3,i,g-.9,g+.4))(*SG_[i],math.atan2(SG_[i][1]-600,SG_[i][0]-548)) for i in range(0,len(SG_),3))
    mf=fili+pel+nero(SG_,9)+clip(SG_,MU_)+''.join((lambda x,y,g:peli(x-math.cos(g)*7,y-math.sin(g)*7,0,11,2,i+500,g-.8,g+.3))(*SG_[i],math.atan2(SG_[i][1]-600,SG_[i][0]-548)) for i in range(1,len(SG_),4))
    # l'occhio trovato sul fondo, gia' al suo posto; attorno la muffa fa da palpebra
    mf+=sf(468,566,52,40,'#1a2a30',.5,1)+globo(468,566,33,('#ffc65a','#b8541c'),.10,.12,5,18)+brush(el(468,566,26,26,190,255),4.4,.35,.45,'#fffdf0',.95,0)
    for g0,g1,n,l in((3.3,6.1,26,17),(.35,2.8,24,13)):
        for i in range(n):g=g0+(g1-g0)*(i+RG_.random())/n;a=(468+math.cos(g)*42,566+math.sin(g)*36);d=l*RG_.uniform(.7,1.3);b=(a[0]-math.cos(g+.3)*d,a[1]-math.sin(g+.3)*d*.9);mf+=brush([a,((a[0]+b[0])/2+1,(a[1]+b[1])/2),b],5.6,.05,.8,INK,.85,0)+brush([a,((a[0]+b[0])/2+1,(a[1]+b[1])/2),b],3.3,.05,.8,mix('#fbfaea','#a9b9a4',RG_.random()*.7),1,0)
    mf+=sf(630,568,30,24,'#04090c',.92,1)+peli(630,568,34,12,40,11,0,6.28,.2)+peli(630,570,20,8,14,12,0,6.28,.5)   # l'altra orbita e' ancora vuota
    BC_=cr([(494,684),(520,672),(550,678),(582,670),(610,682),(588,697),(552,694),(516,699)],True,6);mf+=nero(BC_,5)+f'<path d="{path(BC_)}" fill="#070d10"/>'+''.join(brush([(x,672+4*math.sin(x)),(x+1,684),(x+RG_.uniform(-2,2),698)],3.6,.1,.1,INK,.9,0)+brush([(x,672+4*math.sin(x)),(x+1,684),(x+RG_.uniform(-2,2),698)],1.9,.1,.1,'#e8eeda',1,0) for x in(506,518,527,541,590,599))+dente_oro(566,682,.72,-.35)
    mf+=''.join(riga([(a,b),(a+c*.5,b+d*.5-5),(a+c,b+d)],3.6,.4,.5,'#ffffff',-1,-3,op=.7) for a,b,c,d in((524,636,-8,12),(572,638,9,11),(470,676,14,18),(630,672,-12,20)))
    viso_=cavo+clip(FI_,fondo+mf+bolle(((392,520,6),(402,488,9),(394,460,5),(704,642,7),(712,610,5),(690,470,6),(560,722,5))))+vetro(.36,None,.40)
elif FASE==2:
    CUC=''
    for x,dx,su_,giu,w in((-47,9,12,13,3.6),(-33,-13,19,17,4.8),(-9,15,17,24,4.4),(4,-10,24,19,5),(29,10,17,22,4.6),(41,-15,21,16,4.2),(64,-7,12,15,3.4)):   # punti storti, tirati, ognuno diverso
        a,b=q(x,128-su_),q(x+dx,160+giu);m=q(x+dx*.6,146);CUC+=sf(a[0],a[1],8,5,'#2a1236',.65,0)+sf(b[0],b[1],8,5,'#2a1236',.65,0)+brush([a,m,b],w+3.6,.10,.10,INK,.95,0)+brush([a,m,b],w,.10,.10,'#fbfaea',1,0)
        for p,g0 in((a,-1.57),(b,1.57)):
            for d in(-.9,-.1,.8):c=(p[0]+math.cos(g0+d)*RG_.uniform(8,17),p[1]+math.sin(g0+d)*RG_.uniform(7,14));CUC+=brush([p,c],3,.05,.8,'#fbfaea',.95,0)
    viso_=cavo+clip(FI_,fondo+scala(viso+CUC,.80,dy=-4))+vetro(.42)+clip(FI_,bolle(((566,700,8),(584,676,12),(576,640,6),(596,606,9),(590,560,6),(608,520,10),(600,474,7),(392,470,5),(400,446,8),(700,690,6))))
else:
    RT=[(428,700),(452,686),(470,690),(488,660),(512,664),(532,640),(556,650),(578,638),(602,664),(624,662),(640,684),(660,704),(688,692),(700,724),(672,752),(690,800),(640,830),(450,830),(420,792),(440,756),(412,734)]   # il pezzo di vetro che manca
    G9=lambda s:scala(s,.92,dy=-6);tt=lambda x,y:(548+(x-548)*.92,586+(y-592)*.92)
    CP=[((452,686),(408,630),(424,570),(384,506)),((488,660),(478,612),(500,560),(480,488),(506,424)),((556,650),(560,600),(542,540),(566,470),(556,402)),((624,662),(656,634),(700,618),(714,580)),((688,692),(712,640),(708,590)),((478,612),(440,596),(404,590)),((560,600),(586,614),(592,640)),((656,634),(690,660)),((500,560),(540,552)),((412,734),(388,716),(372,690))]
    def scheggia(P,w,c,o,dx=0,dy=0):   # linea spezzata, che si assottiglia
        L=[];M=[];n=len(P)
        for i,(x,y) in enumerate(P):a=P[max(0,i-1)];b=P[min(n-1,i+1)];d=math.dist(a,b) or 1;h=w/2*(1-i/(n-1))**.8+.25;L.append((x+dx+(b[1]-a[1])/d*h,y+dy-(b[0]-a[0])/d*h));M.append((x+dx-(b[1]-a[1])/d*h,y+dy+(b[0]-a[0])/d*h))
        return f'<path d="M'+' L'.join(f'{x:.1f},{y:.1f}' for x,y in L+M[::-1])+f'Z" fill="{c}" opacity="{o}"/>'
    def spezza(P,R):   # ogni tratto si rompe a gomiti
        Q=[P[0]]
        for a,b in zip(P,P[1:]):
            for t in(.36,.70):Q.append((a[0]+(b[0]-a[0])*t+R.uniform(-7,7),a[1]+(b[1]-a[1])*t+R.uniform(-5,5)))
            Q.append(b)
        return Q
    CP=[spezza(P,RG_) for P in CP]+[spezza(P,RG_) for P in(((566,470),(610,440),(636,404)),((478,612),(520,626)),((424,570),(388,574)))];crp=''.join(scheggia(P,8,'#04100c',.85)+scheggia(P,4.2,'#f6ffea',.95,-1.4,-1)+scheggia(P[:-1],2.4,'#7fc890',.6,3.4,2) for P in CP)
    orlo=f'<path d="{path(RT)}" fill="none" stroke="{INK}" stroke-width="15" stroke-linejoin="round"/><path d="{path(RT)}" fill="none" stroke="#9fd8a0" stroke-width="7" stroke-linejoin="round"/><path d="{path([(a-1.5,b-2) for a,b in RT])}" fill="none" stroke="#f4ffe6" stroke-width="2.6" stroke-linejoin="round" opacity=".9"/>'
    fuori=''.join(f for x,y,f in FILI if dentro_a(*tt(x,y),[(436,700),(690,700),(694,840),(430,840)]))
    viso_=cavo+clip(FI_,G9(viso+barba+baffi))+vetro(.36,RT)+clip(FI_,crp+orlo)
    MU3=lambda P,W:corda(P,W,MU,0,1,1,5)+brush([(P[-1][0]-3,P[-1][1]-8),(P[-1][0]-3,P[-1][1]+1)],4,.3,.4,'#fbffd8',.9)
    MEN=RT[:12]+cr([(684,700),(686,744),(668,800),(624,842),(548,858),(476,842),(434,800),(418,744),(424,706)],False,6)
    davanti_=f'<path d="{path([(440,790),(664,790),(640,856),(548,884),(460,856)])}" fill="#0e0818" opacity=".7" filter="url(#b1)"/>'+brush(MEN[12:],15,.03,.03,INK,1)+clip(MEN,G9(viso))+MU3([(424,776),(412,820),(414,870),(410,902)],[24,15,11,22])+MU3([(690,776),(704,822),(700,862)],[22,13,20])+f'<path d="{path([(454,800),(640,800),(600,960),(560,990),(510,960)])}" fill="#0e0818" opacity=".55" filter="url(#b1)"/>'+G9(fuori+baffi)
    for i,(x,y,r) in enumerate(((372,800,6),(356,846,5),(734,812,6),(748,860,4.6),(338,806,3.6))):davanti_+=f'<ellipse cx="{x}" cy="{y}" rx="{r}" ry="{r*1.3}" fill="#b6d85a" stroke="{INK}" stroke-width="4"/><circle cx="{x-r*.3}" cy="{y}" r="{r*.3}" fill="#fff"/>'
# ═══ gli altri tre punti: l'oblo' in alto, quello di lato, la cima ═══
def alto_(c):return nero(TI,6)+acqua(TI,'#7fae3c' if FASE else '#4c7a34',556,296,64,34)+clip(TI,f'<path d="{path(TI)}" fill="none" stroke="#050a0c" stroke-width="16" opacity=".6" filter="url(#b0)"/>'+c+brush([(484,268),(520,273),(556,269),(596,273),(630,268)],4.4,.1,.1,'#e4f6b0',.75))+cerchione(TO,TI,556,290,92,60,24,11)+brush(el(556,290,64,36,196,246),7,.4,.5,'#f0ffe0',.75)+''.join(borchia(556+math.cos(g)*92,290+math.sin(g)*60,8) for g in(-2.9,-2.2,-1.57,-.94,-.25))
OC=[bolle(((512,300,5),(526,286,7),(600,306,4),(588,290,3))),
    ''.join(ife(x,y,g,l,5,RG_,1) for x,y,g,l in((492,322,-.7,60),(556,336,-1.5,50),(620,318,-2.4,56)))+bolle(((590,282,5),(520,284,4))),
    globo(566,330,33,('#ffc65a','#b8541c'),-.10,-.62,3)+''.join(ife(x,y,g,l,4,RG_,1) for x,y,g,l in((492,318,-.5,40),(622,322,-2.6,36)))+bolle(((510,288,5),(616,286,4))),
    globo(566,294,33,('#ffc65a','#b8541c'),.62,.30,3)+bolle(((506,292,6),(520,306,4),(616,290,5)))][FASE]
su=alto_(OC)
if FASE<3:
    vl=clip(LI_,f'<path d="{path(LI_)}" fill="#3a7048" opacity=".30"/><path d="{path(LI_)}" fill="none" stroke="#04110d" stroke-width="16" opacity=".6" filter="url(#b0)"/>'+brush(el(868,560,20,76,196,262),6,.35,.4,'#f4ffe6',.85,0)+'<path d="M846,470 L866,466 L846,640 L838,600Z" fill="#eaffd8" opacity=".16"/>')
    if FASE==0:im=bolle(((860,600,5),(872,574,7),(864,540,4)))
    elif FASE==1:   # cinque polpastrelli bianchi, appoggiati al vetro da dentro
        im=''
        for x,y,a,b,g in((854,520,8,11,.2),(868,506,8.4,12,.05),(883,514,8,11.5,-.15),(892,536,7,10,-.3),(850,588,9,11,.7)):P=[(x+math.cos(t)*a*math.cos(g)-math.sin(t)*b*math.sin(g),y+math.cos(t)*a*math.sin(g)+math.sin(t)*b*math.cos(g)) for t in np.linspace(0,6.283,20)];im+=nero(P,5)+f'<path d="{path(P)}" fill="#e4ead2"/>'+brush(P[3:9],3,.3,.3,'#a4b49a',.9,0)+peli(x,y+b,0,9,4,int(x),.9,2.4,.2)
        im=sf(870,556,26,40,'#dce8c8',.30,1)+im
    else:   # le dita sono arrivate: crosta nera, polpastrelli schiacciati
        im=sf(872,600,24,50,'#1a1428',.7,1)
        for P,W in(([(864,650),(856,600),(852,552),(853,522)],(20,19,18,17)),([(872,654),(868,596),(867,536),(868,500)],(21,20,19,18)),([(880,654),(882,600),(884,548),(884,512)],(21,20,18,17)),([(888,650),(894,606),(896,566),(896,540)],(19,17,16,15))):
            T=Tubo(P,W,nodi=.04,seme=int(P[0][0]));x,y=P[-1];pu=cerchio(x,y,W[-1]*.56,W[-1]*.74,18);im+=nero(T.giro(),7)+nero(pu,7)+clip(T.giro(),T.pelle(lambda t:tra(('#a79ab0','#443a54','#0f0918'),('#f4ead6','#c2a49a','#4a2c44'),max(0,(t-.72)*3)),26,6,.46)+''.join(riga([T.p(t,.15),T.p(t-.01,.5),T.p(t,.85)],2.8,.3,.3,'#d8c8d8',0,-2,op=.6) for t in(.40,.45,.68,.72)))+clip(pu,volume(pu,('#fff2de','#d6b4a4','#5a3448'),(x,y),(W[-1]*.6,W[-1]*.8),20,5,.56)+''.join(brush(el(x,y+1,k*W[-1],k*W[-1]*1.35,200,340,10),1.5,.2,.2,'#8a5a5a',.8,0) for k in(.18,.32,.44)))
    lato_=nero(LI_,6)+acqua(LI_,'#6f9a38',864,590,30,70)+clip(LI_,im)+vl+cerchione(LO,LI_,868,560,50,112,30,12)+''.join(borchia(868+math.cos(g)*50,560+math.sin(g)*112,8) for g in(-1.57,-2.6,2.6,1.57))
    CE=cr([(906,534),(934,528),(950,538),(952,560),(950,584),(934,594),(906,588)],True,6);lato_+=clip(HB,ombra(CE[len(CE)//4:len(CE)*3//4],12,.6,'b0',3,8))+nero(CE,9)+clip(CE,volume(CE,OT,(928,560),(28,36),34,7,.48))+galletto(930,560,1.35,.60)   # chiuso col suo galletto
else:   # socchiuso: quattro dita girano attorno allo sportello
    lato_=nero(LI_,6)+acqua(LI_,'#3c5a24',858,600,26,70)+clip(LI_,f'<path d="{path(LI_)}" fill="none" stroke="#050a0c" stroke-width="24" opacity=".7" filter="url(#b0)"/>')+cerchione(LO,LI_,868,560,50,112,30,12)+ombra(el(908,560,40,104,95,265),24,.65,'b0',-4,6)+disco(914,558,45,104,.03)
    B3=(800,430,980,720);X3,Y3=campo(B3);D3=[([(842,632),(866,624),(888,626),(902,642)],(24,25,22,13)),([(840,598),(868,588),(898,590),(916,608)],(27,28,25,14)),([(840,560),(870,548),(902,550),(922,568)],(28,30,26,15)),([(842,522),(870,508),(898,508),(916,526)],(27,28,25,14))];T3=[Tubo(P,W,seme=i+8,nodi=.03) for i,(P,W) in enumerate(D3)];Z3=np.zeros_like(X3);tp=np.zeros_like(X3);no=np.zeros_like(X3)
    U3=[cerchio(*T.p(.985,.5),W[-1]*.54,W[-1]*.54,16) for T,(P,W) in zip(T3,D3)]
    for T,(P,W),pu in zip(T3,D3,U3):v_=gonfia([T.giro(),pu],B3)*1.08;x,y=P[1];v_=np.where(v_>0,v_+bolla_(X3,Y3,x,y-2,12,11,5),v_);no=np.maximum(no,np.exp(-((X3-x)**2+(Y3-y)**2)/110));Z3=np.maximum(Z3,v_);tp=np.maximum(tp,(1-sm(6,28,np.hypot(X3-P[-1][0],Y3-P[-1][1])))*(v_>0))
    k3=crepe(X3,Y3,14,5)+1.2*rum(X3.shape,2.4,8);s3=np.exp(-(np.maximum(0,k3)/2)**2)*np.clip(.3+no,0,1)*(1-tp);P3=pelle_unica(Z3-3*s3,B3,(('#a79ab0','#443a54','#0f0918'),('#fff4dc','#cdae9e','#4a2c44'),lambda x,y:np.clip(tp*.95+s3*1.1,0,1)),.49,.60,.013,1.0,-.42*(1-sm(838,862,X3)))
    d3=''.join(ombra([T.p(t,.85) for t in(.3,.6,.85,1)],14,.6,'b0',2,9) for T in T3)
    for i,T in enumerate(T3):
        d3+=nero(T.giro(),10)+nero(U3[i],10)+artiglio(T,(15,20,21,19)[i],(11,13,13,13)[i],4)+nero(U3[i],7)+clip(U3[i],P3)+clip(T.giro(),P3+T.tratti(18,3.6,.25,.8,.12,.97))
        for t in((.52,.70) if i==1 else (.32,.38,.70)):d3+=riga([T.p(t+.012,.14),T.p(t-.012,.48),T.p(t+.012,.82)],3.4,.35,.35,'#e2d2dc',-1,-3,op=.7)
        if i==1:   # l'anulare: ha ritrovato la sua fede, e la carne ci si gonfia attorno
            AN=[T.p(.30,k) for k in(-.10,.2,.5,.8,1.10)]+[T.p(.41,k) for k in(1.10,.8,.5,.2,-.10)];AN=cr(AN,True,4);d3+=nero(AN,9)+clip(AN,volume(AN,('#ffe08a','#c88420','#4a2208'),T.p(.355,.42),(14,16),18,6,.55)+brush([T.p(.335,.08),T.p(.33,.30),T.p(.335,.52)],3.4,.3,.4,'#fffbe0',.95,0))+sf(*T.p(.45,.8),9,7,'#1a0e2c',.5,0)
    lato_+=clip([(1200,300),(868,300)]+el(868,560,31,93,-90,-270,24)+[(868,820),(1200,820)],d3)
FS={1:[([(130,500),(118,520),(112,534)],7,10,-.2,6),([(142,498),(148,524),(156,536)],9,12,.2,5)],2:[([(128,500),(110,528),(88,534),(74,520)],20,25,-.4,1),([(136,500),(134,540),(146,566),(166,560)],22,28,.2,2),([(146,496),(162,516),(176,506)],12,16,.3,4)],3:[([(126,500),(108,534),(76,542),(52,520)],30,37,-.42,1),([(148,494),(170,526),(192,526),(206,494)],20,26,.26,4),([(136,500),(130,562),(144,604),(168,608),(180,586)],33,43,.10,2),([(130,500),(114,564),(94,592),(78,582)],17,23,-.5,3)]}
tubo_=TUB0+''.join(funghetto(*a) for a in FS.get(FASE,()))+ATT
if FASE<2:   # dal taglio gocciola ancora
    for x,y,r in((134,540,7),(132,584,6),(135,636,5)) if FASE==0 else ((130,590,6),(133,640,5)):tubo_+=f'<path d="M{x},{y-r*2.2} C{x+r*.5},{y-r} {x+r},{y-r*.2} {x+r},{y+r*.4} A{r},{r} 0 1 1 {x-r},{y+r*.4} C{x-r},{y-r*.2} {x-r*.5},{y-r} {x},{y-r*2.2}Z" fill="#b6d85a" stroke="{INK}" stroke-width="4.4"/><circle cx="{x-r*.3}" cy="{y+r*.3}" r="{r*.28}" fill="#fff"/>'
cima=''
if FASE==2:   # qualcosa spinge da sotto: il rame si gonfia, si crepa e si apre a linguette
    cima=clip(HB,sf(772,330,62,40,'#ffd8a8',.34,1)+sf(836,352,34,40,'#2a1024',.30,1))
    for P in([(756,306),(738,300),(722,308),(702,304)],[(806,324),(818,338),(820,364),(834,384)],[(764,322),(752,342),(756,366)],[(738,300),(730,320)],[(818,338),(838,346)]):cima+=riga(P,7,.02,.8,RA[0],-2,-4)
    BU_=[SL(math.cos(t)*33*(1+.12*math.sin(3*t)),4+math.sin(t)*17*(1+.12*math.sin(4*t+1))) for t in np.linspace(0,6.283,26)]
    def lin(P,k,piega=()):   # lamiera strappata: bordo storto, con la piega
        Q=cr(P,True,3);x=sum(a for a,b in Q)/len(Q);y=sum(b for a,b in Q)/len(Q);return nero(Q,8)+clip(Q,volume(Q,RA,(x,y),(24,16),20,k,.50)+(sf(P[-1][0]-6,P[-1][1]+6,12,8,'#5fb09a',.55,0) if k%2 else '')+(brush(piega,3.4,.2,.4,INK,.85)+brush([(a-2,b-2) for a,b in piega],2.6,.2,.4,RA[0],.9) if piega else ''))
    cima+=lin([(798,304),(806,292),(817,281),(826,286),(822,298),(815,304),(812,318)],6,[(802,306),(811,297),(820,290)])+f'<path d="{path(BU_)}" fill="#0a0810" stroke="{INK}" stroke-width="9"/>'+clip([(690,190),(870,190),(870,324),(808,326),(794,334),(772,330),(752,312),(690,306)],coprino(779,316,.12,8,50,23,4,1))+lin([(746,302),(757,312),(772,325),(766,333),(751,338),(736,332),(728,336),(733,320),(741,316)],7,[(745,309),(747,322),(740,331)])+lin([(772,325),(784,331),(797,331),(812,318),(818,324),(811,335),(803,334),(797,343),(784,340),(775,335)],8,[(790,333),(799,336)])
elif FASE==3:
    cima=f'<path d="{path(buco)}" fill="#0a0810" stroke="{INK}" stroke-width="12"/>'+dietro+coprino(822,336,.50,18,70,27,5,1)+coprino(734,302,-.28,12,56,22,6,1)+coprino(776,314,.07,26,122,43,4,1)+davanti
S=tubo_+cors+targa+collare+elmo+su+cima+lato_+viso_+cerchione(FO,FI_,PX,PY,RX,RY,60,16,OTF)+''.join(borchia(x,y,11) for x,y in BUL)+davanti_
