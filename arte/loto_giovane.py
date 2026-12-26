# Loto Stralunato da giovane: richiamato da loto.py, usa la sua barca, la sua faccia, i suoi petali e la sua mano
muovi=lambda s,k,x,y,X1,Y1,g=0:f'<g transform="translate({X1} {Y1}) rotate({g}) scale({k}) translate({-x} {-y})">{s}</g>'
SN=('#8f86c4','#2a2350','#080614');ACQ=('#4c5a86','#141232','#05040e')
def acqua(y0,luce):   # l'acqua nera che riempie il fondo della barca, e la luna che ci si specchia
    Q=cr([(200,y0+16),(300,y0+7),(450,y0-2),(604,y0-5),(760,y0-2),(900,y0+7),(1000,y0+16),(1000,1080),(200,1080)],True,6);s=nero(Q,8)+clip(Q,f'<rect x="200" y="{y0-20}" width="820" height="240" fill="{ACQ[1]}"/>'+sf(604,y0+4,330,16,'#4a4688',.8,1)+sf(604,y0+60,360,50,ACQ[2],.75,2))
    R=random.Random(int(y0));f=''
    for i in range(46):t=R.random();y=y0+5+t*96;x=R.uniform(270,940);l=R.uniform(16,60)*(.6+t);f+=brush([(x-l/2,y),(x,y+R.uniform(1,4)),(x+l/2,y)],2.4+3*t,.35,.5,R.choice(('#5c5aa6','#38346e','#7d86b8')),.75)
    for i in range(15):   # il riflesso
        t=i/14;w=(20+52*math.sin(3.14*min(1,t*1.1))**.7)*R.uniform(.6,1.1)*(.5+luce*.6);x=604+R.uniform(-9,9)+(-70 if luce<.3 else 0);f+=brush([(x-w,y0+8+t*84),(x,y0+10+t*84),(x+w,y0+8+t*84)],3.4+3.4*t,.4,.4,R.choice(('#e8ff7a','#b8d84a')),.35+.5*luce)
    return clip(giro_,s+clip(Q,f))
def immerso(s,cx,yw,rx,ry,y0,g=0):   # quel che esce dall'acqua: taglio curvo, contatto scuro, anelli larghi attorno
    C=el(cx,yw,rx,ry,180,0,30);T_=[(cx-rx-260,-40),(cx+rx+260,-40),(cx+rx+260,yw),(cx+rx,yw)]+C[::-1]+[(cx-rx-260,yw)]
    an=lambda L:''.join(brush(el(cx,yw+3*k,rx*k,ry*k+6*(k-1),a,b,26),4.6/k,.3,.3,'#a9b2e0' if k<1.4 else '#6c70b8',o) for k,a,b,o in L);t=an(((1.10,190,350,.45),(1.52,200,330,.3)))
    t+=sf(cx,yw+ry+4,rx*1.15,ry*.9+8,'#03020a',.85,1)+clip(T_,s)+brush(C,7,.05,.05,INK,1,.04)+an(((1.10,12,168,.95),(1.30,20,150,.7),(1.52,30,140,.5)));return t
def candela_su(L):return ''.join(candela(x,y,w,h,i+5) for i,(x,y,w,h) in enumerate(L))
MU=lambda *a:tappeto(*a)
SEM=('#e0c398','#6a4540','#1a0d1c');SEV=('#c0a4c8','#533258','#170a20')
if FASE<3:   # senza fiore la barca e' un pozzo: il fondo sparisce nel buio, e davanti c'e' acqua, non fango
    assi=assi[len(fg):];barca+=clip(giro_,sf(604,(760,690,600)[FASE],230,250,'#070410',.62,3)+sf(604,900,330,130,'#070410',.7,2))+nero(HI_,7)+clip(HI_,luna+stel)   # il buio non tocca la luna
if FASE==3:
    # gia' in piedi, i petali appena aperti e ancora freschi. non guarda la luna: guarda chi arriva
    petali=lambda LL,k,y,m:muovi(''.join(petalo(P,W,c_,t,sd,scuro=sc,buchi=b,marc=m) for P,W,c_,t,sd,sc,b in LL),k,604,960,604,y)
    diet=petali([
     ([(566,930),(456,850),(392,750),(362,636),(384,552)],[60,130,150,112,66,8],1,(.2,-.5),3,.06,()),
     ([(646,930),(756,846),(818,744),(842,640),(820,562)],[60,130,150,112,62,8],1,(.2,-.5),4,.13,()),
     ([(576,940),(506,850),(466,756),(462,664),(484,610)],[60,124,136,106,60,8],1,(.2,-.4),5,.06,()),
     ([(636,940),(706,846),(746,750),(748,656),(722,602)],[60,124,138,110,60,8],1,(.2,-.4),6,.14,()),
     ([(560,944),(454,892),(376,820),(334,742),(332,676)],[60,120,134,108,58,8],1,(.3,-.4),7,.0,()),
     ([(650,946),(756,894),(836,828),(880,758),(886,698)],[60,116,130,102,52,8],1,(.3,-.4),8,.09,())],.98,962,.35)
    coll=petali([
     ([(560,968),(510,920),(480,866),(480,808),(508,770)],[70,118,124,90,46,6],-.9,(-.1,.35),11,.03,()),
     ([(652,968),(704,920),(736,868),(738,816),(716,782)],[70,114,120,84,42,6],-.9,(-.1,.35),12,.10,()),
     ([(600,972),(596,930),(590,888),(596,856),(608,836)],[84,130,128,86,44,6],-.9,(-.1,.4),13,.0,())],.98,962,.35)
    giu3=petali([
     ([(656,934),(744,914),(818,914),(874,936),(898,966),(896,988)],[20,112,130,104,56,8],-.8,(.7,-.3),22,.05,()),
     ([(552,934),(470,920),(400,926),(352,954),(340,990),(352,1012)],[20,112,130,104,56,8],-.8,(.7,-.3),21,0,()),
     ([(640,936),(704,948),(754,972),(784,1006),(784,1038),(770,1052)],[20,112,126,98,52,8],-.8,(.6,-.35),24,.04,()),
     ([(572,936),(510,948),(460,974),(434,1010),(438,1040)],[20,116,130,96,50,8],-.8,(.6,-.35),23,0,((.60,-.30,.08),)),
     ([(604,922),(608,966),(618,1004),(620,1040),(606,1066)],[26,118,138,100,48,8],-.8,(.6,-.35),25,0,())],.98,962,.4)
    ale=candela_su([(276,1000,27,76),(311,1002,25,50)])
    S_=barca+braccio+diet+muovi(testa,.90,602,600,602,620)+coll+falche+dita+assi+fluo+MUS+giu3+PIE+perla(452,934,8)+perla(700,950,6)+fune+camp+ale
if FASE==2:
    # il fiore si schiude come due mani: dentro dorme una faccia, con la moneta gia' tra le labbra
    diet=''.join(petalo(P,W,1,t,sd,scuro=sc,buchi=(),marc=.25) for P,W,t,sd,sc in(
     ([(574,980),(478,900),(420,790),(414,660),(456,566)],[70,140,150,112,64,8],(.2,-.5),31,.07),
     ([(634,980),(732,900),(788,790),(790,668),(746,580)],[70,140,150,112,64,8],(.2,-.5),32,.15)))
    dav=''.join(petalo(P,W,-.9,t,sd,scuro=sc,buchi=(),marc=.25,orlo=13) for P,W,t,sd,sc in(
     ([(560,1006),(462,952),(400,870),(386,772),(422,694)],[70,136,150,116,62,8],(-.1,.35),33,.0),
     ([(648,1006),(746,952),(806,874),(818,784),(786,712)],[70,136,150,116,62,8],(-.1,.35),34,.10),
     ([(576,1010),(516,962),(482,898),(486,832),(518,790)],[80,140,148,108,56,8],(-.1,.35),35,.02),
     ([(634,1010),(694,964),(728,902),(724,842),(694,804)],[80,140,146,104,54,8],(-.1,.35),36,.09),
     ([(604,1012),(608,966),(600,914),(598,872),(610,838)],[96,150,150,106,54,8],(-.1,.4),37,.0)))
    corpo=diet+muovi(testa,.76,602,600,604,652)+dav
    ale=candela_su([(276,1000,28,92),(312,1002,26,64)])
    S_=barca+braccio+acqua(922,.62)+immerso(corpo,604,966,150,17,922)+falche+dita+assi+fluo+MUS+PIE+perla(434,860,7)+perla(560,918,5)+fune+camp+ale
if FASE==1:
    # il bocciolo e' chiuso, ma dentro qualcuno respira: la pelle dei petali gli si e' appiccicata al viso
    BC_=(420,400,790,1010);Xb,Yb=campo(BC_);bx,by=604,716;ub=(Xb-bx);vb=(Yb-by)
    BU=cr([(612,424),(646,474),(700,546),(742,634),(756,728),(742,818),(700,894),(650,944),(606,956),(560,944),(510,894),(468,818),(454,728),(466,634),(506,546),(566,474),(596,440)],True,8)
    e_=lambda a,b,ra,rb,h:h*np.sqrt(np.maximum(0,1-((ub-a)/ra)**2-((vb-b)/rb)**2));g_=lambda a,b,ra,rb,h:h*np.exp(-((ub-a)/ra)**2-((vb-b)/rb)**2);k_=lambda L,w,h:cresta(ub,vb,L,w,h)
    zb_=gonfia([BU],BC_)*.95;zb_=zb_-g_(-56,-22,46,34,25)-g_(58,-22,46,34,26)+e_(-56,-20,36,27,20)+e_(58,-20,36,27,20)+k_([(-104,-44),(-62,-66),(-18,-60)],17,15)+k_([(20,-60),(64,-67),(108,-46)],17,15)
    zb_=zb_+k_([(1,-70),(2,-20),(4,20)],16,28)+e_(4,38,27,28,36)+e_(-17,46,17,14,14)+e_(26,46,17,14,14)+e_(-92,26,38,28,17)+e_(98,26,38,28,17)-g_(-74,86,26,40,17)-g_(80,86,26,40,17)
    zb_=zb_+k_([(-46,112),(-34,88),(0,78),(36,88),(50,112),(38,140),(2,152),(-34,140),(-46,112)],10,15)-g_(2,114,34,28,34)+e_(3,176,40,22,7)   # la bocca spalancata succhia il petalo
    CUC=[cr([(600,432),(560,500),(520,600),(506,700),(520,810),(560,900),(598,954)],False,8),cr([(618,432),(668,520),(706,626),(714,730),(694,830),(650,910),(612,954)],False,8)]   # gli orli: tre petali che si accavallano
    da=lambda P:np.sqrt(dist(Xb,Yb,P,4));dx1,dx2=da(CUC[0]),da(CUC[1]);x1=np.interp(Yb,[p[1] for p in CUC[0]],[p[0] for p in CUC[0]]);x2=np.interp(Yb,[p[1] for p in CUC[1]],[p[0] for p in CUC[1]])
    zb_=zb_-7*np.clip(1-dx1/20,0,1)*(Xb<x1)+4*np.exp(-(dx1/7)**2)*(Xb>=x1)-7*np.clip(1-dx2/20,0,1)*(Xb>x2)+4*np.exp(-(dx2/7)**2)*(Xb<=x2)
    from finitura import sfoca as sf_;gx=np.gradient(sf_(zb_.astype(np.float32),5),axis=1);kb=np.clip(sm(640,440,Yb)+.10*rum(Xb.shape,16,81)+.16*sm(110,170,np.abs(ub)),0,1)
    LB_=pelle_unica(zb_,BC_,(PA,PB,lambda x,y:kb),.43,.62,.015,1.0,.010*rum(Xb.shape,2,82)-.10*np.exp(-((ub-2)/30)**2-((vb-114)/26)**2))
    BUD=nero(BU,16)+clip(BU,LB_+sf(606,832,30,24,'#1a1030',.55,1)+sf(550,700,34,18,'#3a2a5a',.35,1)+sf(664,700,34,18,'#3a2a5a',.42,1))
    v_=''
    for i in range(17):   # nervature: seguono la pelle e si piegano dove sotto c'e' il viso
        t=(i+.5)/17*2-1;P=[]
        for j in range(24):
            y=446+j*(938-446)/23;a=[p[0] for p in BU if abs(p[1]-y)<9] or [604];xl_,xr_=min(a),max(a);x=(xl_+xr_)/2+(xr_-xl_)/2*math.sin(t*1.35)/math.sin(1.35);iy,ix=int(min(max(y-BC_[1],0),Yb.shape[0]-1)),int(min(max(x-BC_[0],0),Xb.shape[1]-1));P.append((x-9*math.tanh(float(gx[iy,ix])*1.1),y))
        v_+=brush(P[1:-1],3 if i%2 else 2.2,.25,.25,mix(PB[1],INK,.5),.6 if i%2 else .42)+(brush([(x-2.4,y) for x,y in P[2:-3]],1.7,.3,.4,'#fffdf0',.5) if i%2 else '')
    for P in CUC:v_+=brush(P,7.5,.12,.12,INK,1,.05)
    v_+=brush([(x+4,y) for x,y in CUC[0]][6:],3,.3,.3,'#fffef0',.85)+brush([(x-4,y) for x,y in CUC[1]][6:],3,.3,.3,'#fffef0',.8)
    bq=lambda L:[(bx+a,by+b) for a,b in L]
    v_+=brush(bq([(-92,-16),(-58,0),(-20,-14)]),5,.3,.3,INK,.9)+brush(bq([(24,-14),(60,0),(96,-16)]),5,.3,.3,INK,.9)   # palpebre chiuse, viste attraverso
    v_+=brush(bq([(18,-50),(16,-4),(24,18),(32,44),(20,60)]),5.4,.6,.3,INK,.85)+brush(bq([(-26,36),(-30,50),(-18,60)]),4.6,.4,.4,INK,.8)+brush(bq([(-12,64),(2,70),(16,63)]),4,.3,.3,INK,.8)
    BM_=bq(cr([(-42,113),(-30,92),(-4,84),(6,87),(18,84),(40,94),(48,114),(36,138),(4,149),(-30,138)],True,6));v_+=sf(bx+3,by+117,30,22,'#0c0618',.8,0)+sf(bx+3,by+114,44,32,'#2a1840',.5,0)+brush(BM_[2:26],6,.25,.35,INK,.9)
    RM=random.Random(12)
    for g in (.15,.62,1.0,1.62,2.05,2.7,3.25,3.7,4.35,4.9,5.45,5.9):   # pieghe che corrono dentro la bocca, mai pari
        g+=RM.uniform(-.1,.1);l=RM.uniform(.75,1.35);w=RM.uniform(-.16,.16);c0,s0=math.cos(g),math.sin(g);c1,s1=math.cos(g+w),math.sin(g+w);P=bq([(3+c0*62*l,116+s0*47*l),(3+c1*44,116+s1*33),(3+c1*RM.uniform(18,28),117+s1*RM.uniform(12,20))]);v_+=brush(P,RM.uniform(3.4,5.4),.8,.35,INK,.8)+brush([(x+2.4,y+2) for x,y in P[:2]],2,.6,.4,'#fffef0',.6)
    v_+=''.join(brush(bq(P),4,.2,.7,INK,.75) for P in([(-54,58),(-66,84),(-66,110)],[(60,58),(74,84),(74,110)],[(-74,14),(-50,20),(-32,14)],[(44,14),(64,20),(86,13)]))
    v_+=hatch([(738,560),(752,720),(736,830),(690,904)],[(712,570),(722,720),(706,820),(668,886)],46,5,.05,lo=.35,hi=1)+hatch([(462,800),(500,884),(556,944)],[(486,796),(520,872),(566,924)],18,4.4,.05,lo=.35,hi=1)
    for x,y,l,g in((590,924,60,-1.7),(560,900,44,-2.0),(650,900,46,-1.2),(612,940,30,-1.5)):v_+=brush([(x,y+14),(x+math.cos(g)*l*.5,y+math.sin(g)*l*.5),(x+math.cos(g)*l,y+math.sin(g)*l)],5,.02,.85,INK,.85)
    BUD+=clip(BU,v_)
    stelo=corda([(606,930),(600,968),(606,1010)],[92,74,80],lambda t:tra(PO,PV,.3+.2*math.sin(t*9)),0,1,1,6)
    sep=lambda L:''.join(petalo(P,W,c_,t,sd,scuro=sc,buchi=(),marc=.5,orlo=12) for P,W,c_,t,sd,sc in L)
    diet=sep([([(560,958),(474,916),(412,846),(388,760),(404,694)],[60,112,120,86,46,6],1,(.2,-.4),41,.08),([(650,958),(738,916),(800,848),(822,766),(806,702)],[60,112,120,86,46,6],1,(.2,-.4),42,.15)])
    dav=sep([([(574,952),(500,930),(446,888),(420,832),(430,788)],[40,96,104,74,40,6],-.9,(.1,.3),43,.0),([(634,952),(708,930),(762,890),(790,838),(782,796)],[40,96,104,74,40,6],-.9,(.1,.3),44,.08),([(604,980),(606,950),(599,920),(604,894),(612,876)],[50,96,92,62,34,6],-.9,(.1,.4),45,.0)])
    # il primo passeggero: sbuca da dietro l'asse. e dall'altra parte, quattro dita
    def dita_su(DT,box,un,n=3):   # dita che scavalcano l'asse da dentro
        Xd,Yd=campo(box);TD=[Tubo(P,W,seme=i+n,nodi=.03) for i,(P,W) in enumerate(DT)];CP_=[cerchio(P[0][0],P[0][1]+3,W[0]*.53,W[0]*.50,20) for P,W in DT];PM=[cerchio(*T.p(.985,.5),W[-1]*.54,W[-1]*.54,18) for T,(P,W) in zip(TD,DT)];zd=np.zeros_like(Xd);nc=np.zeros_like(Xd);w0=DT[0][1][0]/31
        for T,(P,W),a,b in zip(TD,DT,CP_,PM):
            v=gonfia([T.giro(),a,b],box)*1.08
            for j in(0,2):px,py=P[j];r=W[j]*.5;v=np.where(v>0,v+bolla_(Xd,Yd,px-2*w0,py,r,r*.8,7*w0),v);nc=np.maximum(nc,np.exp(-((Xd-px)**2+(Yd-py)**2)/(r*r*.6)))
            zd=np.maximum(zd,v)
        DITA=pelle_unica(zd,box,(PO,PV,lambda x,y:np.clip(.25+.2*rum(x.shape,10,8)+nc*.5,0,1)),.46,.60,.013,1.0,.05*nc);dt=''
        for i,(T,(P,W),a,b) in enumerate(zip(TD,DT,CP_,PM)):
            G_=T.giro();k=11*min(1,.35+.65*w0);dt+=ombra([T.p(t,.8) for t in(.2,.5,.8,1)],20*w0,.6,'b0',6*w0,9*w0)+nero(a,k)+nero(G_,k)+nero(b,k)+artiglio(T,un[i][0],un[i][1],un[i][2])+nero(b,k*.6)+clip(b,DITA)+clip(a,DITA)+clip(G_,DITA+T.tratti(int(20*w0),4,.3,.8,.05,.95))
            for t in(.0,.06,.62,.68,.74):dt+=riga([T.p(t+.012,.12),T.p(t-.012,.48),T.p(t+.012,.84)],3.8*max(.7,w0),.35,.35,PO[0],-1,-3,op=.75)
        return dt
    dt=dita_su([([(716,972),(715,996),(716,1022),(718,1046)],(31,25,30,13)),([(750,960),(750,988),(752,1020),(753,1052)],(34,26,32,13)),([(786,962),(787,988),(790,1018),(790,1048)],(33,26,31,13)),([(820,974),(822,996),(825,1020),(825,1040)],(29,22,27,12))],(690,900,880,1090),((25,13,2),(30,14,-1),(28,14,2),(23,12,3)))
    # il primo passeggero sbuca da dietro l'asse: non ha paura di noi, ha paura di quello che ha alle spalle
    x,yy,w,h=408,956,96,122;Q,PK=seme(9,x,yy,w,h,(SE,SV),lambda d,n:base(d,n)+d(-.36,-.05,.27,.17,9)+d(.36,-.05,.27,.17,9),2,.15);L=b_(x,yy,w,h);oc=''
    for s_ in(-1,1):
        ex,ey=x+s_*18,yy-5;A=cr([(ex-14,ey+1),(ex-8,ey-6),(ex+1,ey-8),(ex+10,ey-5),(ex+14,ey+2),(ex+6,ey+7),(ex-6,ey+7)],True,5);oc+=nero(A,4.6)+f'<path d="{path(A)}" fill="#efe9cf"/>'+clip(A,sf(ex+4,ey+7,14,5,'#8a7aa8',.5,0)+f'<circle cx="{ex+5}" cy="{ey-2}" r="6.4" fill="#a8b84a" stroke="{INK}" stroke-width="2.4"/><circle cx="{ex+5}" cy="{ey-2}" r="2.9" fill="{INK}"/><circle cx="{ex+3}" cy="{ey-4}" r="1.5" fill="#fff"/>')
        oc+=brush([(ex-16,ey+1),(ex-8,ey-8),(ex+1,ey-10),(ex+11,ey-7),(ex+16,ey+2)],6,.2,.2)+brush([(ex-12,ey+12),(ex,ey+16),(ex+12,ey+11)],3.2,.3,.4)+brush([(ex-11,ey+20),(ex+1,ey+24),(ex+10,ey+18)],3,.3,.5)+sf(ex,ey+13,14,6,'#4a2a5a',.5,0)+brush([(ex-14,ey-13),(ex,ey-18),(ex+14,ey-12)],2.6,.3,.4)
    oc+=''.join(brush([(x+s_*(8+t*26),yy-26-7*(1-t)+s_*0+k%2),(x+s_*(12+t*27),yy-31-5*(1-t)+k%3)],5-t*2,.1,.8) for s_ in(-1,1) for k in range(8) for t in [k/7])
    oc+=''.join(brush([(x-25,yy+v),(x-9,yy+v-4),(x+4,yy+v-1),(x+25,yy+v+1)],2.6,.3,.4,INK,.8,.2) for v in(-34,-40))+L([(-.10,.0),(-.13,.20),(-.2,.34)],4)+L([(.12,.0),(.16,.20),(.22,.34)],4)+hatch([(x+43,yy-26),(x+45,yy+6),(x+40,yy+30)],[(x+30,yy-24),(x+32,yy+6),(x+30,yy+28)],14,3,.05,lo=.4,hi=1)
    RC=random.Random(8);cap=''
    for k in range(17):   # quattro peli bagnati, tirati di lato sul cranio nudo
        t=RC.random();x0,y0_=x-30+t*20+RC.uniform(-3,3),yy-52+abs(t-.6)*14+RC.uniform(-2,3);l=RC.uniform(20,58);P=[(x0,y0_+3),(x0+l*.45,y0_-5+l*.03),(x0+l*.8,y0_+l*.10),(x0+l,y0_+l*.34)];cap+=brush(P,4.2,.05,.85)+brush([(u-.5,v-1) for u,v in P],2,.05,.8,('#a294a6','#6c5876')[k%2],.95)
    for a,l in((-43,30),(-40,22),(42,26),(39,34)):P=[(x+a*.93,yy-26),(x+a*1.05,yy-26+l*.5),(x+a*1.02+2,yy-26+l)];cap+=brush(P,4.4,.1,.85)+brush(P,2,.1,.8,'#7d6a86',.95)
    PAS=clip([(200,0),(1000,0),(1000,1002),(200,1002)],ombra(Q[6:30],16,.5,'b1',10,6)+nero(Q,11)+clip(Q,PK+sf(x-14,yy-44,16,9,'#fffbe0',.55,0)+oc+cap))
    DDS=dita_su([([(a,988+b),(a+c,1000+b),(a+c,1014+b),(a+c*1.4,1027+b)],(17,14,16.5,8)) for a,b,c in((358,3,-2),(377,-2,-1),(440,-1,1),(459,4,2))],(330,960,490,1060),((9,7,1),(11,7,0),(11,7,0),(9,7,-1)),21)
    ale=candela_su([(272,1000,28,106),(306,1002,26,82)])
    S_=barca+acqua(918,.35)+immerso(stelo+diet+BUD+dav,604,962,112,15,918)+sf(404,978,60,20,'#04030c',.6,1)+PAS+falche+assi+DDS+dt+MUS+PIE+fune+camp+ale
if FASE==0:
    # una noce di loto grossa come una testa, a mollo nell'acqua nera. qualcuno le ha gia' pagato il viaggio
    BC_=(440,560,770,1010);Xb,Yb=campo(BC_);bx,by=604,800;ub=(Xb-bx);vb=(Yb-by)
    NO=cr([(600,634),(640,640),(694,676),(734,740),(748,816),(734,892),(692,950),(640,980),(600,986),(556,978),(510,948),(470,888),(458,812),(472,738),(512,676),(562,642)],True,8)
    e_=lambda a,b,ra,rb,h:h*np.sqrt(np.maximum(0,1-((ub-a)/ra)**2-((vb-b)/rb)**2));g_=lambda a,b,ra,rb,h:h*np.exp(-((ub-a)/ra)**2-((vb-b)/rb)**2)
    CRE=[cr([(604,640),(598,672),(610,700),(600,728),(604,752)],False,6),cr([(530,822),(508,810),(494,820),(474,808)],False,6),cr([(690,822),(708,834),(724,822),(742,832)],False,6),cr([(598,700),(570,690),(552,700),(530,690)],False,6),cr([(608,716),(636,706),(654,716),(676,700)],False,6)]
    zn=gonfia([NO],BC_)*1.02;an_=ub/np.maximum(30,np.sqrt(np.maximum(1,1-(vb/178)**2))*146);zn=zn+3*np.cos(an_*26)*sm(.12,.5,np.abs(an_)+.2)+1.2*rum(Xb.shape,5,91)-g_(0,22,64,46,10)+e_(-1,26,96,68,16)
    for P,w in zip(CRE,(9,6,6,5,5)):zn=zn-13*np.exp(-dist(Xb,Yb,P,4)/(w*w))+4*np.exp(-dist(Xb-6,Yb-5,P,4)/64)
    kn=np.clip(.30+.34*rum(Xb.shape,22,92)+.2*rum(Xb.shape,7,93)+.6*np.exp(-(ub/105)**2-((vb-28)/74)**2),0,1)
    GU=pelle_unica(zn,BC_,(SEM,SEV,lambda x,y:kn),.42,.62,.014,1.0,.016*rum(Xb.shape,2,94))
    g0=GU+''.join(brush(P,w,.1,.5,INK,1,.10)+brush([(x+3.4,y+3) for x,y in P],2.4,.2,.6,SEM[0],.8) for P,w in zip(CRE,(11,7,7,6,6)))
    for i in range(20):   # striature del guscio
        a=(i+.5)/20*2-1;P=[(bx+math.sin(a*1.35)/math.sin(1.35)*140*math.sqrt(max(0,1-(v/178)**2)),by+v) for v in np.linspace(-150,150,13)]
        if abs(a)>.30:g0+=brush(P,3.2 if i%2 else 2.4,.3,.3,INK,.45,.1)
        else:g0+=brush(P[:5],2.8,.3,.6,INK,.45,.1)
    g0+=hatch([(728,740),(744,820),(728,894),(686,950)],[(696,752),(706,820),(694,884),(664,930)],40,5,.05,lo=.35,hi=1)+hatch([(470,884),(510,944),(560,974)],[(492,874),(526,926),(570,950)],15,4.4,.05,lo=.35,hi=1)+sf(530,716,34,20,'#fff6dc',.5,1)+brush([(500,748),(516,712),(548,682)],8,.4,.5,'#fff8e0',.55,0)
    BO0=q(5,140);boc=muovi(BOCCA,1.32,BO0[0],BO0[1],604,826,3)
    # il germoglio spacca il guscio dall'alto: le schegge si alzano, il gambo nasce dalla crepa
    STG=[(604,676),(598,626),(584,574),(584,520),(612,478),(656,466),(690,486),(700,516)];ge=petalo([(708,520),(748,536),(772,574),(770,616),(756,642)],[20,50,58,40,8],-.9,(.3,-.2),52,scuro=.10,marc=.5,orlo=11,n=34,m=14,vene=4)+petalo([(702,514),(722,550),(720,600),(698,644),(676,668)],[24,72,88,62,8],-.9,(.3,.1),51,marc=.35,orlo=12,n=36,m=16,vene=5)   # due petali ancora stropicciati, a testa in giu'
    GB_=lambda t:tra(PO,PV,.85-.75*t);ge+=ombra([(610,640),(604,600),(592,560)],22,.5,'b0',10,8)+ombra([(690,540),(716,540)],16,.5,'b0',2,8)+corda(STG+[(707,534)],[40,33,27,23,20,18,17,22,31],GB_,0,1,1,6.5)+hatch([(622,660),(616,622),(602,578),(600,530)],[(604,660),(600,622),(588,578),(588,530)],16,3.6,.05,lo=.4,hi=1)
    ge+=''.join(brush([(a,530),(a+d*.5,546),(a+d,562+abs(d))],6,.05,.85,PO[1])+brush([(a+3,532),(a+d*.5+3,547),(a+d+2,560+abs(d))],3,.05,.8,INK,.8) for a,d in((696,-8),(705,-2),(714,5),(721,11)))
    sch=''   # il guscio e' scoppiato: labbra di legno rovesciate attorno al gambo
    for P in([(536,672),(528,644),(540,622),(552,634),(560,612),(576,640),(592,654),(600,690),(572,688)],[(608,692),(616,654),(632,634),(640,606),(654,626),(668,618),(672,646),(664,672),(638,688)]):
        Q=cr(P,True,3);c_=(sum(a for a,b in P)/9,sum(b for a,b in P)/9);sch+=ombra(Q[12:24],10,.6,'b0',2,8)+nero(Q,9)+clip(Q,volume(Q,SEM,c_,(46,46),34,7,.50)+''.join(brush([(c_[0]+(x-c_[0])*.1,c_[1]+20),(x*.6+c_[0]*.4,y*.6+c_[1]*.4),(x*.94+c_[0]*.06,y*.94+c_[1]*.06)],3,.1,.6,INK,.65) for x,y in P[1:8]))
    NOCE=ge+nero(NO,16)+clip(NO,g0)+sch+boc+brush([(588,640),(604,650),(620,642)],6,.3,.3)
    ale=candela_su([(276,1000,29,118)])
    foglia=lambda cx,cy,rx,ry,sd:(lambda Q,I:ombra(Q[2:40],10,.6,'b0',2,6)+nero(Q,8)+clip(Q,volume(Q,('#b8cc88','#4c6e4c','#10221e'),(cx-6,cy-3),(rx*1.05,ry*1.3),44,6,.46)+''.join(brush([(cx,cy),(cx+math.cos(g)*rx,cy+math.sin(g)*ry)],3,.05,.6,INK,.7) for g in np.linspace(.4,5.9,11)))+brush(I,3,.3,.3,'#e8f6b8',.8))(cr([(cx+math.cos(g)*rx*(1+.04*math.sin(g*5+sd)),cy+math.sin(g)*ry*(1+.04*math.sin(g*4+sd))) for g in np.linspace(.18,6.1,22)]+[(cx+rx*.12,cy)],True,4),el(cx,cy,rx*.9,ry*.86,170,290,14))
    S_=barca+acqua(900,.14)+immerso(NOCE,604,936,150,24,900)+foglia(822,944,56,17,1)+foglia(388,962,44,13,2)+falche+assi+PIE+fune+camp+ale
