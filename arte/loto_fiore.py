# ═══ IL FIORE: petali di luna attorno al collo, come la veste di un santo. e' marcio sugli orli ═══
PA=('#fffbe6','#c0b6bd','#392a4c')        # petalo
PB=('#aebcf4','#4a4ea4','#141138')        # punta notturna
PR=('#dcae72','#7c4a3a','#1c0c18')        # dove marcisce
def petalo(P,W,conc=1,tilt=(.35,-.25),seme=1,n=46,m=18,amb=.42,scuro=0,buchi=(),vene=7,orlo=12,marc=.5,strappo=None,filo=1):   # conc>0: si vede l'incavo; <0: il dorso
    R=random.Random(seme);T=Tubo(P,[w*R.uniform(.94,1.07) for w in W[:-1]]+W[-1:],n=12,nodi=.022,seme=seme);q_='';f1,f2=R.uniform(0,6),R.uniform(0,6);LU_=sum(math.dist(a,b) for a,b in zip(P,P[1:]))
    for i in range(n):
        for j in range(m):
            a,b,c_,d=i/n,(i+1.35)/n,j/m,min(1,(j+1.25)/m);t=(a+min(1,b))/2;s=(c_+d)-1;A,B=T.p(t,0),T.p(t,1);l=math.hypot(B[0]-A[0],B[1]-A[1]) or 1;e=((B[0]-A[0])/l,(B[1]-A[1])/l);g=(-e[1],e[0]);u,v=T.p(min(1,t+.03),.5),T.p(max(0,t-.03),.5)
            if (u[0]-v[0])*g[0]+(u[1]-v[1])*g[1]<0:g=(-g[0],-g[1])
            orl_=max(0,(abs(s)-.80)/.20);ns=-conc*(1.35*s-1.5*orl_*(1 if s>0 else -1))+.30*math.sin(math.pi*vene*s+.4+1.2*math.sin(t*4+f1))*(1-t*.4)+.55*math.exp(-(s/.09)**2)*(1 if s>0 else -1)*(1-t);nt=tilt[0]+(tilt[1]-tilt[0])*t+.18*math.sin(t*9+f1+s*2);nx,ny=e[0]*ns+g[0]*nt,e[1]*ns+g[1]*nt;h=math.sqrt(nx*nx+ny*ny+1);L=amb+.60*(nx*LUC[0]+ny*LUC[1]+LUC[2])/h-scuro-(.30*max(0,1-t*2.6))+random.gauss(0,.010)
            pal=tra(PA,PB,float(sm(.50,1.06,t+.22*s*s+.05*math.sin(s*9+f2))));pal=tra(pal,PR,marc*float(sm(.74,1.04,max(abs(s)*(.86+.14*math.sin(t*17+f1*s)),t*.98)+.10*math.sin(t*13+f2+s*3)+.07*math.sin(t*37+s*11)))*min(1,t*3.5))
            for mt,ms,r in buchi:pal=tra(pal,PR,1.1*math.exp(-(((t-mt)/r)**2+((s-ms)/(r*2.6))**2)))
            q_+=f'<path d="{path([T.p(a,c_),T.p(b,c_),T.p(b,d),T.p(a,d)])}" fill="{tinta(pal,max(0,min(1,L)))}"/>'
    G_=T.giro();om=T.B if T.ombra() else T.A;s=ombra(om[3:],30,.62,'b1',7,14)
    if strappo:   # l'orlo e' stato morso
        t,k,r=strappo;x,y=T.p(t,k);morso=[(x+math.cos(g)*r*R.uniform(.72,1.2),y+math.sin(g)*r*R.uniform(.72,1.2)) for g in np.linspace(0,5.9,11)]
    s0=nero(G_,orlo);v_=q_
    for i in range(vene*2-1):   # nervature parallele, tutte verso la punta
        k=(i+1)/(vene*2);t1=.95-.28*abs(k-.5)*R.uniform(.6,1.6);v_+=brush(T.r(k,.04,t1,9,.006),3.2 if i%2 else 2.2,.05,.7,mix(PB[1],INK,.5),.66 if i%2 else .40)
        if i%2:v_+=brush([(x-2.4,y-1.6) for x,y in T.r(k,.12,t1*.88,8)],1.8,.1,.7,'#fffdf0',.6)
    v_+=T.tratti(int(LU_/6.5),5,.08,.60,.05,.95)+''.join(brush(T.r(k,0,R.uniform(.10,.30),5),5,.02,.85,INK,.85) for k in [.06+.88*i/11+R.uniform(-.03,.03) for i in range(12)])
    l_=0 if T.ombra() else 1;v_+=brush(T.r(.05 if l_==0 else .95,.14,.95,16,.008),4.0*filo,.2,.3,'#fffef0',.9)
    x,y=T.p(.97,.5);v_+=sf(x,y,9,9,'#1a0c18',.6,0)
    for mt,ms,r in buchi:
        x,y=T.p(mt,(ms+1)/2);w=W[len(W)//2]*r*.42;B_=cr([(x+math.cos(g)*w*R.uniform(.6,1.35),y+math.sin(g)*w*R.uniform(.6,1.3)) for g in np.linspace(0,5.6,8)],True,4);v_+=nero(B_,5)+f'<path d="{path(B_)}" fill="#0c0612"/>'+brush([(a,b+2) for a,b in B_[2:15]],2.6,.2,.2,PR[0],.95)+''.join(brush([(x+math.cos(g)*w*1.2,y+math.sin(g)*w*1.2),(x+math.cos(g+.1)*w*(1.7+R.random()),y+math.sin(g+.1)*w*(1.7+R.random()))],2.4,.05,.8,INK,.7) for g in(.4,1.9,3.3,4.6))
    corpo=s0+clip(G_,v_)
    if strappo:   # il pezzo mancante: contorno a morsi, orlo bruno, solo dalla parte del petalo
        MC=cr(morso,True,3);i_=nuovo();corpo=clip(G_,v_+f'<path d="{path(MC)}" fill="none" stroke="{PR[1]}" stroke-width="26" opacity=".75"/><path d="{path(MC)}" fill="none" stroke="{INK}" stroke-width="13" stroke-linejoin="round"/>');corpo=f'<mask id="m{i_}" maskUnits="userSpaceOnUse" x="0" y="0" width="1200" height="1300"><rect x="0" y="0" width="1200" height="1300" fill="#fff"/><path d="{path(MC)}" fill="#000"/></mask><g mask="url(#m{i_})">{s0+corpo}</g>'
    return s+corpo
dietro_fiore=''.join(petalo(P,W,1,t,sd,scuro=sc,buchi=mr,marc=ma,strappo=st) for P,W,t,sd,sc,mr,ma,st in(
 ([(566,930),(448,850),(376,744),(336,628),(352,548)],[60,136,158,120,68,8],(.2,-.5),3,.06,((.60,.40,.11),),.8,None),
 ([(646,930),(764,846),(834,744),(866,650),(846,596)],[60,130,150,108,60,8],(.2,-.5),4,.13,(),.7,(.74,1.0,24)),
 ([(576,940),(506,850),(462,756),(452,668),(470,620)],[60,124,136,106,60,8],(.2,-.4),5,.06,(),.5,None),
 ([(636,940),(706,846),(752,750),(762,652),(738,596)],[60,124,138,110,60,8],(.2,-.4),6,.14,((.50,.4,.08),),.6,None),
 ([(560,944),(446,898),(356,842),(300,782),(286,722)],[60,120,134,108,58,8],(.3,-.4),7,.0,(),.6,(.80,.08,20)),
 ([(650,946),(764,902),(858,858),(912,808),(928,770)],[60,116,126,96,50,8],(.3,-.4),8,.09,((.58,-.25,.11),),.9,None)))
collare=''.join(petalo(P,W,-.9,t,sd,scuro=sc,buchi=mr,marc=ma,strappo=st) for P,W,t,sd,sc,mr,ma,st in(
 ([(560,968),(516,922),(492,874),(496,824),(520,794)],[70,118,120,86,44,6],(-.1,.35),11,.03,(),.5,None),
 ([(652,968),(698,922),(724,880),(724,838),(708,812)],[70,114,112,78,40,6],(-.1,.35),12,.10,(),.8,(.55,1.0,16)),
 ([(596,972),(590,930),(578,888),(578,858),(588,838)],[84,130,128,86,44,6],(-.1,.4),13,.0,((.52,.30,.12),),.5,None)))
giu=''.join(petalo(P,W,-.8,t,sd,scuro=sc,buchi=mr,marc=ma,strappo=st) for P,W,t,sd,sc,mr,ma,st in(
 ([(656,934),(750,918),(834,930),(896,966),(922,1010),(918,1034)],[20,116,130,106,58,8],(.7,-.3),22,.05,((.62,.30,.10),),.9,None),
 ([(552,934),(482,924),(420,938),(384,978),(386,1024),(404,1048)],[20,118,136,110,60,8],(.7,-.3),21,0,(),.6,(.72,.04,20)),
 ([(640,936),(700,956),(752,992),(782,1036),(780,1074),(766,1090)],[20,118,130,102,54,8],(.6,-.35),24,.04,(),.7,None),
 ([(572,936),(512,956),(464,992),(444,1036),(456,1068)],[20,122,134,100,52,8],(.6,-.35),23,0,((.60,-.30,.10),),.5,None),
 ([(604,922),(612,972),(630,1022),(634,1062),(618,1092)],[26,118,142,106,52,8],(.6,-.35),25,0,(),.7,(.78,1.0,18))))
# ═══ LE ASSI, il fango, la scritta ═══
def asse(Q,box,seme,k0=0,om=1):
    XX,YY=campo(box);z_=gonfia([Q],box)*.28;nn=[(box[0]+(box[2]-box[0])*a,box[1]+(box[3]-box[1])*b) for a,b in((.16,.5),(.70,.40))];vv=YY.copy()
    for x,y in nn:r_=np.hypot((XX-x)/2.6,YY-y);vv=vv+np.sign(YY-y)*14*np.exp(-(r_/16)**2)
    g_=grana(vv*9,XX/12,seme)*.6+grana(vv*20,XX/8,seme+1)*.4;z_=z_+1.9*g_;w_=np.clip(k0+.35*rum(XX.shape,16,seme+2)+.3*g_,0,1)
    s=(ombra(Q[len(Q)//2:],22,.65,'b1',4,12) if om else '')+nero(Q,13)+clip(Q,pelle_unica(z_,box,(LE,AL,lambda x,y:w_),.48,.56,.012,.9,.01*rum(XX.shape,2,seme+3)))
    R=random.Random(seme);x0,y0,x1,y1=box
    for i in range(15):   # crepe lungo la fibra, spezzate
        a=R.uniform(x0+20,x1-120);b=R.uniform(y0+14,y1-14);l=R.uniform(40,150);s+=clip(Q,riga([(a,b),(a+l*.3,b+R.uniform(-3,3)),(a+l*.7,b+R.uniform(-3,3)),(a+l,b+R.uniform(-4,4))],R.uniform(2.6,4.6),.3,.6,LE[0],0,3,op=.6))
    return s
A1=cr([(254,1006),(300,998),(420,994),(604,998),(780,990),(900,996),(958,1000),(950,1020),(966,1036),(944,1050),(950,1064),(780,1062),(604,1067),(430,1063),(300,1069),(262,1066),(270,1048),(250,1034)],True,4)
A2=cr([(266,1078),(430,1073),(604,1077),(780,1071),(944,1075),(952,1096),(936,1110),(944,1130),(912,1128),(890,1139),(780,1135),(700,1139),(604,1136),(500,1140),(420,1134),(330,1140),(306,1130),(280,1139),(258,1124),(274,1104),(256,1092)],True,4)
fango=cr([(290,1010),(300,958),(360,938),(440,948),(520,934),(600,944),(690,934),(780,948),(860,936),(916,956),(926,1010)],True,6)
fg=nero(fango,12)+clip(fango,volume(fango,('#6c7a4c','#2c3a2c','#0a0e14'),(604,980),(330,56),60,9,.44)+''.join(brush([(x,y),(x+12,y-5),(x+26,y)],4,.3,.4,'#a8b870',.75) for x,y in((330,956),(400,952),(790,958),(850,950),(880,966))))
testo='';R=random.Random(15);VER=lambda P,w:brush(P,w*1.3,.04,.05,'#241824',.7,.05,mn=.8)+brush(P,w,.04,.05,'#fffbe8',1,.05,mn=.85)
LT={'P':[[(0,1),(.02,.5),(0,0)],[(0,.03),(.6,0),(.95,.24),(.6,.52),(0,.54)]],'O':[[(.5,0),(.06,.24),(.06,.76),(.5,1),(.94,.76),(.94,.24),(.5,0)]],'S':[[(.92,.14),(.5,0),(.08,.20),(.3,.44),(.76,.58),(.94,.82),(.5,1),(.04,.86)]],'T':[[(0,.02),(1,0)],[(.5,.02),(.52,1)]],'I':[[(.5,0),(.5,1)]],'8':[[(.5,.48),(.1,.26),(.5,0),(.9,.24),(.5,.48),(.04,.76),(.5,1),(.96,.74),(.5,.48)]]}
x=302
for i,c_ in enumerate('POSTI 8'):
    if c_==' ':x+=16;continue
    w=8 if c_=='I' else 28
    for P in LT[c_]:testo+=VER([(x+a*w,1088+b*37+2*math.sin(i*2)) for a,b in P],8.6)
    x+=w+13
testo+=''.join(brush([(a,b),(a+c,b+1)],3.4,.2,.3,LE[1],.9) for a,b,c in [(R.uniform(300,560),R.uniform(1090,1124),R.uniform(8,26)) for _ in range(20)])   # la vernice si e' scrostata
tac='';xt=800   # sette tacche: il conto dei saliti
for i in range((0,1,3,5,7)[FASE]):
    if i==4:P=[(xt-14*4-7,1122),(xt-7,1088)];xt+=8
    else:P=[(xt+R.uniform(-2,2),1086+R.uniform(-3,3)),(xt+R.uniform(-2,2),1124+R.uniform(-4,3))];xt+=14
    tac+=brush([(a+3.4,b+1) for a,b in P],4,.1,.2,'#f4e4b8',.9)+brush(P,6.6,.1,.2)
FLU=('#f2ffa0','#b4d83c','#3c5a1a')
assi=fg+asse(A2,(240,1060,976,1146),31,.18,0)+testo+tac+asse(A1,(236,980,976,1080),33,.02)+''.join(nero(cerchio(a,b,7,7,16),5)+f'<circle cx="{a-1}" cy="{b-1}" r="5.6" fill="#a8623c"/><circle cx="{a-2.6}" cy="{b-2.6}" r="1.9" fill="#ffd8a0"/>'+brush([(a+1,b+8),(a+2,b+24)],5,.1,.8,'#6a2c20',.55) for a,b in((284,1016),(286,1050),(926,1014),(924,1048),(280,1108),(924,1108)))
davanti_fiore=collare
# ═══ muschio, acqua fluo, candele: qualcuno viene ancora a pregarlo ═══
def perla(x,y,g):   # una lacrima caduta sul petalo
    B_=cerchio(x,y,g,g*.8,18);return ombra(B_[2:9],5,.6,'b0',1,4)+sf(x,y,g*2,g*1.6,'#dcf860',.35,0)+nero(B_,4)+clip(B_,volume(B_,FLU,(x,y),(g*1.2,g),18,5,.62))+f'<circle cx="{x-g*.32:.1f}" cy="{y-g*.3:.1f}" r="{g*.24:.1f}" fill="#fff"/>'
def candela(x,y,w,h,seme,sp=0):   # mozzicone di cera, colata sull'asse
    R=random.Random(seme);CE=('#ffe9b8','#b98a5c','#3c1c2c');C=cr([(x-w*.5,y-h+3),(x-w*.2,y-h-3),(x+w*.25,y-h),(x+w*.5,y-h+6),(x+w*.52,y-h*.4),(x+w*.60,y-3),(x+w*.8,y+4),(x+w*.3,y+7),(x-w*.35,y+6),(x-w*.8,y+4),(x-w*.58,y-4),(x-w*.52,y-h*.4)],True,5)
    s=ombra([(x+w*.5,y),(x+w*1.3,y+3)],10,.6,'b0',2,2)+nero(C,9)+clip(C,volume(C,CE,(x,y-h*.4),(w*.75,h*.8),36,7,.52)+hatch([(x+w*.55,y-h),(x+w*.55,y)],[(x+w*.15,y-h+3),(x+w*.15,y)],int(h/7),3,.04,lo=.4,hi=1))
    for a,l in((-.42,.5),(.05,.32),(.40,.62)):s+=corda([(x+a*w,y-h+2),(x+a*w*1.1,y-h+h*l*.6),(x+a*w*1.05,y-h+h*l)],[w*.18,w*.15,w*.26],CE,0,1,1,2.6)
    if not sp:F=cr([(x,y-h-4),(x-7,y-h-14),(x-5,y-h-26),(x+2,y-h-44),(x+7,y-h-24),(x+7,y-h-12)],True,6);s+=brush([(x,y-h+1),(x,y-h-10)],3.4,.1,.1)+nero(F,6)+f'<path d="{path(F)}" fill="#ffb43c"/>'+brush([(x,y-h-8),(x-1,y-h-18),(x+1,y-h-32)],7,.3,.7,'#fff6c0',1)
    else:s+=brush([(x,y-h+1),(x+1,y-h-9),(x+5,y-h-12)],3.6,.1,.2)+''.join(brush([(x+4,y-h-14),(x+9+k*3,y-h-30),(x+2-k*2,y-h-46),(x+8+k*4,y-h-64)],3,.1,.8,'#c8c0d8',.40) for k in(0,1))
    return s
BS=(536,1050,776,1150);Xs,Ys=campo(BS)   # l'acqua fluo trasuda dalla fessura, cola e si allarga ai piedi: una sagoma sola
CO1=cr([(640,1064),(690,1062),(730,1064),(752,1069),(736,1075),(716,1077),(711,1088),(714,1102),(706,1112),(697,1103),(700,1088),(695,1078),(684,1077),(678,1088),(676,1106),(682,1120),(700,1127),(738,1131),(752,1137),(730,1142),(640,1144),(566,1142),(548,1137),(566,1131),(610,1128),(640,1125),(652,1116),(655,1098),(652,1080),(642,1074),(628,1069)],True,6)
fluo=ombra(CO1[60:130],8,.6,'b0',3,4)+nero(CO1,8)+clip(CO1,pelle_unica(gonfia([CO1],BS)*1.5,BS,(FLU,('#d8ec70','#7fa02c','#24380f'),lambda x,y:np.clip(.3+.35*rum(x.shape,9,61),0,1)),.52,.56,.012,.8))+''.join(brush(P,3,.3,.4,'#fdffe0',.95) for P in([(648,1068),(690,1066),(728,1068)],[(660,1084),(662,1100)],[(704,1092),(705,1104)],[(580,1134),(630,1132),(680,1133)]))
MUS=tappeto(934,1000,54,16,26,42);PIE=tappeto(284,1072,54,14,24,43)+tappeto(952,1112,46,16,18,44)
altare=candela(276,1000,26,58,5)+candela(310,1002,24,34,6)
davanti_barca=assi+fluo+MUS+giu+PIE+perla(446,944,9)+perla(462,958,5)+perla(706,952,8)+perla(836,972,6)
