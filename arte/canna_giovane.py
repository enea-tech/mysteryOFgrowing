# fasi 0-3 della Canna Fosforina: stesso bidone, stessa luce; cambia chi comanda. Lo richiama canna.py
sp=lambda s,t:f'<g transform="{t}">{s}</g>'
def stelo(P,W,seme=2,nodi=(.3,.55,.8)):   # la canna quando esce dal buco del coperchio
    T=Tubo(P,W,seme=seme);d=sum(math.dist(a,b) for a,b in zip(P,P[1:]));c=T.pelle(VE,int(d/7),8)+T.tratti(int(d/13),W[1]*.15,.3,.85,.04,1)+riga(T.r(.34,.1,.9,12,.02),max(3.5,W[1]*.13),.2,.3,'#f0f4b4',-3,-2)
    for t in nodi:c+=brush([T.p(t+.008,0),T.p(t-.008,.5),T.p(t+.008,1)],max(5,W[1]*.22),.05,.05,mn=.6)+brush([T.p(t-.03,.1),T.p(t-.045,.5),T.p(t-.03,.75)],max(3,W[1]*.11),.2,.2,'#f0f4b4',.9)
    return nero(T.giro(),12)+clip(T.giro(),c)
# ═══ COPERCHIO ═══
LX,LY,LH=284,67,27
def coperchio(luce=1.):   # centro in 0,0; ritorna quel che sta dietro e davanti allo stelo
    e=lambda k,a,b,n=60,dy=0:[(math.cos(math.radians(a+(b-a)*i/n))*LX*k,dy+math.sin(math.radians(a+(b-a)*i/n))*LY*k) for i in range(n+1)]
    T=e(1,0,360,72);S_=e(1,0,180,60)+e(1,180,0,60,LH);c='';d='';R=random.Random(41);ru=lambda x,y:float(sm(.45,.55,rumore((x/LX+1)/2*.999,(y/LY+1)/2*.999)-RUG*.5))
    for i in range(90):   # fianco
        a0,a1=180*i/90,min(180,180*(i+1.4)/90);m=math.radians((a0+a1)/2);nx=math.cos(m);l=.54+.44*(nx*-.62+math.sin(m)*.08)+R.gauss(0,.02);n=rumore(abs(1-(a0/180))*.999,.33);p=lambda a,y:(math.cos(math.radians(a))*LX,math.sin(math.radians(a))*LY+y)
        for y0,y1,z in((0,10,.16),(8,20,0),(18,LH,-.20)):c+=f'<path d="{path([p(a0,y0),p(a1,y0),p(a1,y1),p(a0,y1)])}" fill="{tinta(tra(TE,RU,float(sm(.44,.52,n-RUG*.6))),max(0,min(1,l+z)))}"/>'
    c+=hatch(e(1,2,178,60,LH),e(1,2,178,60,LH-11),70,5,0,lo=.4,hi=1)+hatch(e(1,2,46,20,3),e(1,2,46,20,LH-4),18,6,.05,lo=.5,hi=1)+brush(e(1,8,172,40,12),4,.1,.1)
    for i in range(72):   # sopra: un piatto con un gradino
        for j in range(12):
            a0,a1=5*i,5*(i+1.4);k0,k1=j/12,min(1,(j+1.3)/12);k=(j+.5)/12;m=math.radians((a0+a1)/2);x,y=math.cos(m)*LX*k,math.sin(m)*LY*k;v=math.cos(m)*-.62+math.sin(m)*-.62;l=.60-.10*x/LX+.26*v*(math.exp(-((k-.90)/.04)**2)-math.exp(-((k-.78)/.05)**2))-.14*math.exp(-((k-.84)/.03)**2)+R.gauss(0,.02)
            p=lambda a,k:(math.cos(math.radians(a))*LX*k,math.sin(math.radians(a))*LY*k);d+=f'<path d="{path([p(a0,k0),p(a1,k0),p(a1,k1),p(a0,k1)])}" fill="{tinta(tra(TE,RU,ru(x,y)),max(0,min(1,l)))}"/>'
    d+=brush(e(.84,20,200),6,.3,.3)+brush(e(.84,200,380),4,.3,.3)+brush(e(.80,190,300),3.4,.3,.3,TE[0],.8)+brush(e(.955,150,290),4,.3,.3,'#e8efdc',.8)+hatch(e(.99,-40,60,30),e(.86,-40,60,30),20,4.5,.05,lo=.4,hi=1)
    for _ in range(60):
        a=R.uniform(0,6.28);k=R.uniform(.25,.95);x,y=math.cos(a)*LX*k,math.sin(a)*LY*k
        if ru(x,y)>.6:d+=f'<ellipse cx="{x:.0f}" cy="{y:.0f}" rx="{R.uniform(1.6,4.5):.1f}" ry="{R.uniform(1,2):.1f}" fill="#1c0b12"/>'
    for x,y,l in((-190,14,40),(-90,40,56),(130,30,50),(196,-12,34),(-120,-34,40)):d+=brush([(x,y),(x+l*.5,y+R.uniform(-4,4)),(x+l,y+R.uniform(-6,6))],3.6,.2,.7)+brush([(x,y+4),(x+l*.6,y+4)],2.4,.2,.6,'#e8efdc',.7)
    # il buco: la lamiera spinta da sotto, le punte in su
    O=cerchio(6,-2,44,14,24);pt=lambda g,l,w,st:[(6+math.cos(math.radians(g-w))*42,-2+math.sin(math.radians(g-w))*13),(6+math.cos(math.radians(g))*(42+st)+st*.3,-2+math.sin(math.radians(g))*13-l),(6+math.cos(math.radians(g+w))*42,-2+math.sin(math.radians(g+w))*13)]
    def punta(g,l,w,st):A,B,C_=pt(g,l,w,st);Q=[A,((A[0]+B[0])/2+R.uniform(-3,3),(A[1]+B[1])/2),B,((C_[0]+B[0])/2+R.uniform(-3,3),(C_[1]+B[1])/2),C_];return nero(Q,9)+clip(Q,volume(Q,('#e3c4a0','#9a5a3c','#2a141c'),((A[0]+C_[0]+B[0])/3,(A[1]+B[1]+C_[1])/3),(26,24),20,4,.5)+hatch([C_,B],[((A[0]+C_[0])/2,(A[1]+C_[1])/2),B],5,3.6,.05,lo=.5,hi=1))
    dietro_=f'<path d="{path([(x+LX*0,y+LH+8) for x,y in T])}" fill="#0a0610" opacity=".0"/>'+nero(T,16)+nero(S_,16)+clip(S_,c)+clip(T,d)+sf(6,0,80*luce+20,24,'#4cf0a4',.35*luce,1)+nero(O,9)+clip(O,f'<rect x="-50" y="-30" width="110" height="60" fill="#0c0612"/>'+sf(6,6,34,8,'#2fb586',.9*luce,0))+''.join(punta(*q) for q in((200,20,20,8),(236,26,18,2),(282,22,20,0),(326,28,18,6)))
    return dietro_,''.join(punta(*q) for q in((18,16,18,12),(64,13,24,6),(118,15,24,6),(162,17,18,12)))
# ═══ LUCCHETTO e bandella ═══
OT=('#ffe2a0','#b1843c','#3c2420')
def lucchetto(x,y,aperto=0):
    Q=cr([(x-25,y-18),(x+25,y-18),(x+28,y+4),(x+22,y+28),(x,y+35),(x-22,y+28),(x-28,y+4)],True);arco=[(x-15,y-12),(x-16,y-34),(x-8,y-50),(x+8,y-50),(x+16,y-34),(x+15,y-12)] if not aperto else [(x-15,y-12),(x-17,y-36),(x-10,y-54),(x+6,y-60),(x+20,y-50),(x+26,y-36)]
    return f'<path d="{path([(a+8,b+10) for a,b in Q])}" fill="#0a0610" opacity=".6" filter="url(#b0)"/>'+brush(arco,20,.02,.02,mn=.9)+brush(arco,9,.02,.02,FERRO[1],mn=.9)+brush([(a-2,b-1) for a,b in arco],3,.1,.3,FERRO[0])+nero(Q,13)+clip(Q,volume(Q,OT,(x,y+6),(32,32),36,6,.46)+hatch([(x+28,y-14),(x+26,y+10),(x+10,y+34)],[(x+12,y-10),(x+12,y+8),(x+2,y+24)],10,4.5,.05,lo=.4,hi=1)+f'<circle cx="{x}" cy="{y+4}" r="6.5" fill="{INK}"/>'+brush([(x,y+6),(x,y+20)],7,.1,.3)+brush([(x-20,y-12),(x+16,y-12)],3.4,.2,.3,OT[0]))
def occhiello(x,y):return f'<path d="{path([(x-22,y-8),(x+24,y-10),(x+25,y+12),(x-21,y+13)])}" fill="{FERRO[1]}" stroke="{INK}" stroke-width="11" stroke-linejoin="round" paint-order="stroke"/>'+brush([(x-18,y-5),(x+20,y-7)],3.4,.1,.2,FERRO[0])+hatch([(x+22,y-8),(x+23,y+10)],[(x+8,y-7),(x+8,y+10)],5,4,0,lo=.5,hi=1)
def bandella(P,w=30):T=Tubo(P,[w]*len(P),seme=5);G=T.giro();a=T.p(.86,.5);return f'<path d="{path([(x+7,y+7) for x,y in G])}" fill="#0a0610" opacity=".5" filter="url(#b0)"/>'+nero(G,12)+clip(G,T.pelle(FERRO,14,6)+T.tratti(9,4.5,.4,.9))+''.join(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="5" fill="{INK}"/><circle cx="{x-1:.0f}" cy="{y-1:.0f}" r="2.6" fill="{FERRO[0]}"/>' for x,y in(T.p(.10,.3),T.p(.10,.7)))
# ═══ TESCHIO a mascherina: dove un giorno si aprira' la bocca ═══
def teschio(op=.9,graffi=10,meta=0):
    R=random.Random(6);m=lambda L:[fr(600+a*.86,.462+b*.0021) for a,b in L];V='#e8dcae';F_=lambda L:f'<path d="{path(cr(m(L),True))}" fill="{V}" opacity="{op}"/>';om=lambda L:f'<path d="{path([(x+2,y+3) for x,y in cr(m(L),True)])}" fill="#1a1016" opacity=".5"/>'
    CR=[(-54,-6),(-50,-40),(-24,-62),(0,-66),(24,-62),(50,-40),(54,-6),(40,14),(24,20),(-24,20),(-40,14)];s=om(CR)+F_(CR) if not meta else ''
    for a in(-1,1) if not meta else():s+=f'<path d="{path(cr(m([(a*12,-18),(a*20,-32),(a*38,-30),(a*42,-12),(a*30,0),(a*15,-4)]),True))}" fill="#1f1218" opacity=".92"/>'
    s+='' if meta else f'<path d="{path(m([(0,-4),(-8,12),(8,12)]))}" fill="#1f1218" opacity=".92"/>'
    for x in(-20,-7,7,20):s+=F_([(x-5.4,25),(x+5.4,25),(x+4.8,44),(x-4.8,44)]) if not meta else ''
    for a in(-1,1):s+=brush([(x+2,y+3) for x,y in m([(a*74,64),(a*30,54),(-a*30,74),(-a*72,92)])],15,.03,.03,'#1a1016',.45,mn=.8)+brush(m([(a*74,64),(a*30,54),(-a*30,74),(-a*72,92)]),13,.03,.03,V,op,mn=.8)+brush(m([(a*70,56),(a*82,50),(a*86,64),(a*80,76)]),9,.1,.1,V,op,mn=.7)
    for _ in range(graffi):x,y=R.uniform(-80,80),R.uniform(-66,96);a,b=m([(x,y)])[0];s+=brush([(a-R.uniform(6,14),b-3),(a+R.uniform(6,14),b+R.uniform(-5,5))],R.uniform(4,9),.2,.4,mix(TE[1],RU[1],R.random()),.95)
    return s
CO,CO2=coperchio();MOL=clip(FQ,'')
if FASE==0:   # una lucina innocente
    LS=stelo([(606,694),(604,640),(612,560),(646,498),(690,490),(722,524),(728,566)],(30,26,22,19,17,15,12))
    fg=lama([(606,672),(570,634),(520,618),(470,640)],26,21,0,.5)+lama([(612,664),(650,640),(690,640),(724,668)],24,22,0,.5)
    tutto=fianco+clip(FQ,teschio(.92,9))+bordo_f+sp(CO,f'translate({BX} 690)')+LS+fg+sp(CO2+bandella([(170,26),(177,50),(180,80),(179,128)]),f'translate({BX} 690)')+occhiello(779,816)+lucchetto(779,858)+esca(728,574,.62,0)+falena(906,520,-30,.70,1)
elif FASE==1:   # il coperchio si alza: due occhi nel buio
    A='translate(598 606) rotate(-7.5)';dy=150
    buio=clip([(x,y+dy) for x,y in VQ],sf(600,690,270,70,'#0a0612',.9,1)+sf(600,722,40,60,'#0a0612',1,1))
    RC=random.Random(4);CP=[(430,.385),(448,.40),(462,.435),(484,.42),(498,.455),(520,.465),(532,.445),(556,.45),(570,.487),(598,.475),(610,.50),(634,.492),(650,.462),(674,.47),(688,.445),(712,.452),(728,.415),(748,.42),(768,.385)];N_=len(CP)-1;sa=[];sb=[]
    for i,(x,q) in enumerate(CP):a,b=fr(x,q);h=9*math.sin(math.pi*i/N_)**.7*RC.uniform(.35,1.15);sa.append((a+RC.uniform(-2,2),b-h));sb.append((a+RC.uniform(-2,2),b+h*.8))
    CQ=sa+sb[::-1];te=clip(FQ,teschio(.8,16)+f'<path d="{path([(x+2,y+6) for x,y in CQ])}" fill="#0a0610" opacity=".6" filter="url(#b0)"/>'+nero(CQ,7)+clip(CQ,sf(604,930,120,13,'#4cf0a4',.95,0)+sf(610,933,50,5,'#eaffd8',.9,0))+''.join(brush([fr(*CP[i]),(fr(*CP[i])[0]+a*.5+3,fr(*CP[i])[1]+b*.5),(fr(*CP[i])[0]+a,fr(*CP[i])[1]+b)],6.5,.05,.85) for i,a,b in((2,-10,30),(4,10,-26),(7,-14,-22),(8,8,34),(11,18,24),(13,10,-28),(15,14,24))))
    LS=stelo([(602,608),(592,520),(612,404),(680,318),(754,316),(798,370),(804,428)],(36,31,27,24,21,18,14))
    tutto=dentro+bordo_d+sp(clip([(300,470),(900,470),(900,900),(300,900)],testa),f'translate(0 {dy})')+buio+sp(OCC,f'translate(0 {dy})')+fianco+te+bordo_f+lama([(372,744),(318,716),(268,636),(244,528)],38,23,0,.35)+lama([(392,756),(352,752),(318,806),(304,900)],36,24,0,.35)
    tutto+=sp(CO,A)+LS+sp(CO2+bandella([(170,26),(178,52),(190,78),(214,92),(236,84)]),A)+occhiello(760,820)+lucchetto(760,862,1)+esca(804,436,.74,0)+falena(952,440,-18,.80,1)
elif FASE==2:   # esce, col coperchio in testa
    dy=92;A='translate(604 512) rotate(-6)'
    dietro=base(lama([(500,712),(440,520),(404,380),(410,260)],44,31,.25),500,694,24)+base(tifa([(474,714),(420,520),(376,380),(352,214)],.62,.90,46,32,(),.10),474,700,14)+base(lama([(716,712),(770,540),(800,440),(786,330)],44,33,.22),716,692,24)+base(lama([(786,716),(850,646),(930,650),(990,752)],42,8,.05,.34),786,712,24)+base(lama([(420,718),(340,630),(244,610),(166,700)],44,9,0,.34),420,712,24)
    ombra_=clip([(x,y) for x,y in VQ],sf(600,432,230,64,'#120a18',.9,1)+sf(600,512,250,34,'#120a18',.85,1))
    LS=stelo([(610,514),(604,420),(630,290),(704,196),(790,190),(844,252),(852,316)],(46,40,34,29,25,20,16))
    sorriso=clip(FQ,teschio(.55,34,1))+sf(600,922,190,40,'#1a0a12',.5,1)+lembi+nero(BO,11)+clip(BO,f'<path d="{path(BO)}" fill="#0c0612"/>'+sf(600,922,150,12,'#4cf0a4',.95,0)+sf(600,922,80,6,'#eaffd8',.9,0))
    RT=random.Random(8);su_=lambda x:min((p for p in BO if abs(p[0]-x)<12),key=lambda p:p[1])[1];giu_=lambda x:max((p for p in BO if abs(p[0]-x)<12),key=lambda p:p[1])[1]
    for i,x in enumerate((452,478,504,532,560,588,616,644,672,698,724,750)):   # denti stretti: si chiudono da fuori, come una cucitura
        l=RT.uniform(28,42);sorriso+=ago(x,su_(x)+1,x+RT.uniform(-5,5),su_(x)+l,16,RT.uniform(-3,3)) if i%2 else ago(x,giu_(x)-1,x+RT.uniform(-5,5),giu_(x)-l,16,RT.uniform(-3,3))
    tutto=dentro+bordo_d+dietro+sp(clip([(300,425),(900,425),(900,900),(300,900)],testa+ombra_),f'translate(0 {dy})')+fianco+occhiello(760,820)+sorriso+bordo_f+lama([(392,752),(340,744),(304,800),(288,900)],44,14,0,.3)
    tutto+=sp(CO,A)+LS+sp(CO2,A)+esca(852,322,.80,1)+falena(978,420,-24,.86,1)+falena(960,262,24,.56,2)
else:   # la bocca si apre: chi e' venuto a pescare non torna a casa
    G3='translate(600 806) scale(.95) translate(-600 -800)'
    dietro=base(lama([(520,712),(490,510),(470,340),(480,210)],46,3,.32),520,694,26)+base(lama([(690,712),(750,500),(772,380),(744,280)],48,4,.30),690,694,28)+base(tifa([(566,712),(552,470),(540,280),(548,150)],.66,.92,54,5,((.42,.42,56,6),),.12),566,692,16)
    dietro+=base(lama([(452,712),(376,500),(330,340),(338,220)],48,6,.12),452,700,26)+base(tifa([(474,714),(436,500),(404,340),(398,190)],.60,.88,56,7,((.42,.46,58,6),),.10),474,702,15)
    dietro+=base(lama([(786,716),(850,632),(938,632),(1008,744)],48,8,.05,.34),786,712,26)+base(lama([(420,718),(332,612),(226,580),(134,668)],50,9,0,.34),420,712,26)
    davanti=clip(FQ,sf(338,850,40,80,'#0a0610',.75,1))+lama([(392,752),(332,740),(290,800),(268,924)],48,14,0,.3)
    zanne=ago(464,936,454,872,22,-7)+ago(738,932,750,868,22,7)
    # il cappello: mezzo dentro, mezzo fuori
    hx,hy,hg=628,938,9;h=cappello(hx,hy,hg,.98);ZB=[p for p in BO];giu=[(MX-MA*.95,MY-8)]+[(MX+MA*.95,MY-8),(MX+MA+40,1100),(MX-MA-40,1100)]
    su=''.join(ago(mx(x),min(p[1] for p in BO if abs(p[0]-mx(x))<16)+11,mx(x)+d,min(p[1] for p in BO if abs(p[0]-mx(x))<16)+l,19,c) for x,l,d,c in((468,34,-4,3),(502,48,5,-4),(538,40,-3,3),(574,54,4,-4),(612,42,-5,4),(650,56,3,-3),(690,44,-4,3),(726,36,4,-3)))
    bc=sf(600,930,200,84,'#1a0a12',.55,1)+lembi+nero(BO,12)+clip(BO,g+sotto)+clip(cr([(430,1100)]+[orlo(a) for a in range(180,361,15)]+[(790,1100)],True,4),f'<g filter="url(#b0)" opacity=".7">{cappello(hx+10,hy+14,hg,.98).replace(OT[0],INK) if 0 else ""}</g>'+sf(hx+8,hy+46,112,24,'#0a0610',.7,0)+h+sf(600,874,150,20,'#0c0612',.85,1))+clip(BO,brush([orlo(a,.93) for a in range(190,351,16)],26,.1,.1,'#6e2c4a')+su)+brush([orlo(a) for a in range(186,355,12)],9,.1,.1,mn=.7)
    traboc=sfuma(colata([(796,728),(808,718),(828,713),(846,716),(858,722)],[(806,15,792),(832,20,824)],46),(0,722),(0,752),(740,690,900,920))
    tutto=dentro+bordo_d+dietro+sp(testa,G3)+fianco+bordo_f+bc+sp(naso,G3)+traboc+zanne+davanti+sp(esca(902,282,.92,1),G3)+falena(1010,420,-24,.90,1)+falena(1000,232,28,.62,2)
