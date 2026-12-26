# L'interno della palafitta. Da fuori e' una capanna; dentro e' una carcassa ancora viva: le travi sono costole, la stufa e' il cuore, il bancone e' una mandibola.
# 1 = disegno, 2 = luci. Foglio 1080x1920, stessa impaginazione del garage della Tana (nel gioco se ne vedono i primi 1722)
import sys
from fumetto import *
W,H=1080,1920;CX=540
ARCHI=((536,-86,1650,108),(484,66,1462,78),(434,190,1330,56),(640,-230,1900,120))   # mezza larghezza, cima, fondo, spessore: davanti, in mezzo, in fondo
LEG=(('#b88e78','#735058','#2c1a2e'),('#a88478','#6a4a5a','#281830'),('#bf9470','#7c5548','#30192a'),('#9c8680','#625060','#261a2e'))
FON=tuple(tuple(mix(c,'#4a3458',.30) for c in p) for p in LEG)   # in fondo le assi sono piu' spente
def curva(k):
    w,a,b,_=ARCHI[k];h=b-a;Q=cr([(.05*w,a+4),(.30*w,a+h*.004),(.58*w,a+h*.034),(.82*w,a+h*.105),(.955*w,a+h*.225),(w,a+h*.40),(.995*w,a+h*.58),(.96*w,a+h*.78),(.90*w,a+h)],False,14);D=[0]
    for p,q in zip(Q,Q[1:]):D.append(D[-1]+math.dist(p,q))
    return Q,D
CU=[curva(k) for k in range(4)]
def arco(k,t,sg):   # t 0 = spina, 1 = pavimento, a passo uguale
    Q,D=CU[k];d=max(0,min(1,t))*D[-1];i=min(len(Q)-2,max(0,int(np.searchsorted(D,d))-1));f=(d-D[i])/((D[i+1]-D[i]) or 1);return (CX+sg*(Q[i][0]+(Q[i+1][0]-Q[i][0])*f),Q[i][1]+(Q[i+1][1]-Q[i][1])*f)
def asse(A,B,C,D,seme,pal,w=11,vene=4,chiodi=(.04,.96),nodi=.6,su=0,tr=1,spacchi=1):   # asse qualunque: A-B un capo, D-C l'altro; la vena corre da un capo all'altro
    R=random.Random(seme);L=(math.dist(A,D)+math.dist(B,C))/2;l=(math.dist(A,B)+math.dist(D,C))/2;f=[R.uniform(0,6.3) for _ in range(4)];a0,a1=R.uniform(.012,.035),R.uniform(.012,.035);kk=max(2,L/170)
    def p(u,v):
        u+=(1-u)*a0*math.sin(v*kk+f[0])+u*a1*math.sin(v*kk*1.3+f[1]);x0,y0,x1,y1=A[0]+(B[0]-A[0])*u,A[1]+(B[1]-A[1])*u,D[0]+(C[0]-D[0])*u,D[1]+(C[1]-D[1])*u;return (x0+(x1-x0)*v,y0+(y1-y0)*v)
    n=max(6,int(L/26));Q=[p(0,i/n) for i in range(n+1)]+[p(1,1-i/n) for i in range(n+1)];s=nero(Q,w);c=f'<path d="{path(Q)}" fill="{pal[1]}"/>';t0=R.uniform(-.07,.07)+su;nv=max(4,int(L/34));nu=5
    for a in range(nu):
        for b in range(nv):
            u,v=(a+.5)/nu,(b+.5)/nv;q=.60+t0-.34*abs(u-.36)**1.5*2+R.gauss(0,.022);c+=f'<path d="{path([p(a/nu,b/nv),p(min(1,(a+1.3)/nu),b/nv),p(min(1,(a+1.3)/nu),min(1,(b+1.4)/nv)),p(a/nu,min(1,(b+1.4)/nv))])}" fill="{tinta(pal,max(0,min(1,q)))}"/>'
    N=[(R.uniform(.3,.7),R.uniform(.06,.94)) for _ in range(int(L/260+R.random()*nodi*2))] if nodi else [];hv=l/L
    def g(u,v):
        for a,b in N:u+=(1 if u>=a else -1)*.17*math.exp(-((v-b)/(hv*.7))**2)*max(0,1-abs(u-a)*1.8)
        return p(max(.03,min(.97,u)),v)
    m=max(8,int(L/40))
    for k in range(vene):
        u=(k+.6)/(vene+.2);a=R.uniform(0,.25);b=R.uniform(.55,1);z=R.uniform(.01,.03);q=[g(u+z*math.sin(t*1.1+k),a+(b-a)*t/m) for t in range(m+1)];c+=riga(q,R.uniform(3.4,5.6)*min(1,l/60+.25),.12,.4,pal[0],-3,0,.4,.6)
    for a,b in N:x,y=p(a,b);r=l*.10;c+=f'<ellipse cx="{x:.1f}" cy="{y:.1f}" rx="{r+2.5:.1f}" ry="{r*1.25+2.5:.1f}" fill="{INK}"/><ellipse cx="{x:.1f}" cy="{y:.1f}" rx="{r:.1f}" ry="{r*1.25:.1f}" fill="{pal[2]}"/>'+brush([(x-r*.5,y-r*.5),(x-r*.1,y-r*.8),(x+r*.5,y-r*.4)],2.4,.2,.3,pal[0],.8)
    for v0,sg in((0,1),(1,-1)) if spacchi else ():
        for _ in range(R.choice((0,1,1))):u=R.uniform(.2,.8);h=R.uniform(.5,1.6)*hv;c+=brush([p(u,v0-sg*.01),p(u+R.uniform(-.04,.04),v0+sg*h*.5),p(u+R.uniform(-.07,.07),v0+sg*h)],R.uniform(6,9),.0,.9)
    for v in chiodi:
        for u in(.26,.74):x,y=p(u,v);r=min(5.4,l*.08+1.6);c+=brush([(x,y),(x+1,y+9),(x,y+20)],5.5,.05,.85,'#8a3f24',.7)+f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r+1.6:.1f}" fill="{INK}"/><circle cx="{x-.7:.1f}" cy="{y-.7:.1f}" r="{r*.55:.1f}" fill="#a59cac"/>'
    if tr:h=int(L/15*tr);c+=hatch([p(1,v/m) for v in range(m+1)],[p(.70,v/m) for v in range(m+1)],h,4,.04,lo=.3,hi=1)
    return s+clip(Q,c)
def volta(k,n,v=None):   # v = arcata vicina, se non e' quella prima
    v=k if v is None else v;kk=k
    return volta_(v,k+1 if v==k else k,n)
def volta_(k,k2,n):   # assi inchiodate fra un'arcata e l'altra
    s='';R=random.Random(9+k)
    for sg in(-1,1):
        t=[0]
        while t[-1]<.97:t.append(min(1,t[-1]+R.uniform(.7,1.3)/n))
        for i,(a,b) in enumerate(zip(t,t[1:])):
            if b-a<.01:continue
            A,B,C,D=arco(k,a,sg),arco(k,b,sg),arco(k2,b,sg),arco(k2,a,sg)
            if sg<0:A,B,C,D=B,A,D,C
            s+=asse(A,B,C,D,k*100+i*2+(sg>0),(LEG if k!=1 else FON)[R.randrange(4)],9,3,(),.3,-.10-(.06 if k==1 else 0)+(.06 if sg<0 else 0),1.2,0)
    return s
def fondo_():   # parete in fondo: assi in piedi, qualcuna mancante
    s='';R=random.Random(4);x=96;i=0;Q=[arco(2,t/40,-1) for t in range(41)][::-1]+[arco(2,t/40,1) for t in range(41)]
    while x<984:
        w=R.uniform(50,78);d=R.uniform(-5,5);s+=asse((x,180),(x+w,180),(x+w+d,1336),(x+d,1336),300+i,FON[R.randrange(4)],10,4,(.17,.52,.975),.7,-.10);x+=w+R.choice((0,0,2));i+=1
    # due travi di traverso, tenute coi chiodi
    return clip(Q,f'<path d="{path(Q)}" fill="#140b1c"/>'+s)
def pavimento():
    s='';R=random.Random(12);y0,y1=1318,1600;P=[-210]
    while P[-1]<1290:P.append(P[-1]+R.uniform(84,132))
    pr=lambda x:CX+(x-CX)*.70
    for i,(a,b) in enumerate(zip(P,P[1:])):s+=asse((a+3,y1),(b-3,y1),(pr(b)-2,y0),(pr(a)+2,y0),500+i,LEG[R.randrange(4)],11,5,(.95,),.8,-.04,1.1)
    return f'<rect x="-10" y="{y0}" width="1100" height="{y1-y0+20}" fill="#1c0f2a"/>'+s
def costola(k,sg):   # una trave che era una costola
    _,_,_,w=ARCHI[k];N=9;P=[arco(k,t/N,sg) for t in range(N+1)];WW=[w*v for v in(.72,.86,.98,1,.97,.92,.88,.84,.86,1.0)];pal=OSSO if k<2 else tuple(mix(c,'#5a4468',.30) for c in OSSO)
    def segni(T):
        a=''.join(riga(T.r(u,t0,t1,16,.03),w*.075,.2,.5,pal[0],-3 if sg<0 else -4,-1) for u,t0,t1 in((.30,.04,.30),(.44,.20,.55),(.62,.42,.78),(.36,.60,.93),(.70,.08,.36),(.56,.78,.99),(.22,.34,.60)));R=random.Random(k*7+sg)
        for _ in range(16):   # pori
            t,u=R.uniform(.03,.98),R.uniform(.18,.86);x,y=T.p(t,u);r=R.uniform(1.6,4.6)*w/80;a+=f'<ellipse cx="{x:.1f}" cy="{y:.1f}" rx="{r:.1f}" ry="{r*1.7:.1f}" fill="{INK}" opacity=".9"/>'+brush([(x-r,y-r),(x-r*1.3,y),(x-r,y+r*1.5)],2.2,.3,.3,pal[0],.7)
        return a
    if k:x,y=P[-1];P[-1]=(x-sg*w*.12,y+w*.5);rx,ry=w*.86,w*.36;x-=sg*w*.05;R=random.Random(k+sg);bu=cr([(x+math.cos(g/14*6.283)*rx*R.uniform(.94,1.16),y+math.sin(g/14*6.283)*ry*R.uniform(.9,1.2)) for g in range(14)],True,4)
    z=tubo(P,WW,pal,15 if k<2 else 12,k*2+(sg>0),150,5.6 if k<2 else 4.4,.02,110,segni,lo=.25,hi=.85)
    return z if not k else nero(bu,8)+f'<path d="{path(bu)}" fill="#0c0612"/>'+clip([(x-400,-200),(x+400,-200),(x+400,y)]+[(x+rx*.9*math.cos(g/12*3.1416),y+ry*.72*math.sin(g/12*3.1416)) for g in range(13)]+[(x-400,y)],z)+hatch([(x-rx,y-2),(x,y-4),(x+rx,y-2)],[(x-rx*.8,y-ry*2.4),(x,y-ry*2.8),(x+rx*.8,y-ry*2.4)],16,5,.05,lo=.3,hi=.9)
def legatura(k,t,sg,n=5,c=('#c9a878','#7a5a44','#30202a')):   # corda che stringe l'osso alle assi
    x,y=arco(k,t,sg);a,b=arco(k,t-.02,sg),arco(k,t+.02,sg);d=math.hypot(b[0]-a[0],b[1]-a[1]);T=((b[0]-a[0])/d,(b[1]-a[1])/d);N=(-T[1],T[0]);w=ARCHI[k][3]*.60;h=w*.24;s=''
    for i in range(n):
        o=(i-(n-1)/2)*h*.92;q=lambda u,z=0:(x+T[0]*(o+z)+N[0]*w*u,y+T[1]*(o+z)+N[1]*w*u);s+=tubo([q(-1.02,h*.5),q(-.4,-h*.1),q(.4,-h*.25),q(1.02,h*.35)],(h*.7,h,h,h*.7),c,7,i,0,nt=16,extra=lambda T_:''.join(brush([T_.p(.08+.1*j,.05),T_.p(.13+.1*j,.95)],3,.15,.15) for j in range(9)))
    return s
def spina():   # il colmo del tetto: vertebre viste da sotto, dalla piu' vicina alla piu' lontana
    s='';L=[];y,z=214,.52
    while y>-60:L.append((y,z));y-=50*z;z*=1.17
    for y,z in L:
        f=lambda P:[(CX+a*z,y+b*z) for a,b in P]
        for sg in(-1,1):   # apofisi: dove si attaccano le costole
            q=cr(f([(sg*18,-10),(sg*50,-22),(sg*82,-14),(sg*92,4),(sg*74,14),(sg*46,10),(sg*20,16)]),True,6);s+=nero(q,11)+clip(q,volume(q,OSSO,f([(sg*52,-4)])[0],(44*z,22*z),30,5,.40)+hatch(f([(sg*20,16),(sg*46,10),(sg*74,14)]),f([(sg*20,-6),(sg*46,-10),(sg*74,-6)]),10,3.8,.05,lo=.4,hi=1))
        q=cr(f([(-30,-20),(-12,-27),(12,-27),(30,-20),(35,4),(26,24),(0,30),(-26,24),(-35,4)]),True,7);s+=nero(q,12)+clip(q,volume(q,OSSO,(CX,y),(38*z,34*z),36,7,.44)+brush(f([(-24,16),(0,22),(24,16)]),5*z+1,.3,.3)+brush(f([(-20,-16),(0,-20),(20,-16)]),4*z+1,.3,.3)+hatch(f([(34,2),(26,24),(0,30)]),f([(16,0),(12,12),(0,16)]),10,3.8,.05,lo=.4,hi=1)+f'<ellipse cx="{CX-9*z:.1f}" cy="{y+4*z:.1f}" rx="{3.6*z:.1f}" ry="{5*z:.1f}" fill="{INK}"/><ellipse cx="{CX+11*z:.1f}" cy="{y-3*z:.1f}" rx="{2.8*z:.1f}" ry="{4*z:.1f}" fill="{INK}"/>')
    return s
def dietro():return f'<rect width="{W}" height="{H}" fill="#160c1e"/>'+fondo_()+pavimento()+costola(2,-1)+costola(2,1)
def davanti():return volta(1,17)+costola(1,-1)+costola(1,1)+volta(0,19)+legatura(1,.30,-1)+legatura(1,.34,1)+legatura(1,.80,1)+volta(0,19,3)+spina()+costola(0,-1)+costola(0,1)+legatura(0,.42,-1)+legatura(0,.50,1)
def clipU(PP,s):   # ritaglio sull'unione di piu' sagome
    i=nuovo();return f'<clipPath id="c{i}">'+''.join(f'<path d="{path(Q)}"/>' for Q in PP)+f'</clipPath><g clip-path="url(#c{i})">{s}</g>'
def rum(sh,p,sd):
    from finitura import sfoca;g=sfoca(np.random.default_rng(sd).normal(0,1,sh).astype(np.float32),p);return g/g.std()
FERRO=('#b9b2bc','#5a5162','#1c1526');RUG=('#d08a58','#7a4434','#2a1620')
CARNE=('#f49c8c','#ac3b46','#34102a');GRASSO=('#f8e0a6','#bd8e5c','#4c2636');AZZ=('#b9b4e0','#5e5596','#241a44');ROS=('#ff9c86','#b52e3a','#3e0d24')
def vaso_(P,W,pal,o=5):return corda(P,W,pal,1,1,1,o)
def cuore():   # la stufa: batte ancora
    BX=(90,660,500,1270);CO=cr([(150,905),(168,858),(214,832),(280,822),(346,826),(404,846),(440,896),(448,972),(434,1052),(404,1126),(364,1190),(326,1232),(290,1236),(246,1212),(196,1160),(158,1090),(140,1000)],True,12)
    oreccia=lambda P,n,h,f0:[(x+(math.cos(a*n+f0)*.6+math.cos(a*(n*2-3)+f0*2)*.5+math.sin(a*2+f0)*.6)*h*math.cos(a),y+(math.cos(a*n+f0)*.6+math.cos(a*(n*2-3)+f0*2)*.5+math.sin(a*2+f0)*.6)*h*math.sin(a)) for Q_ in(cr(P,True,12),) for i,(x,y) in enumerate(Q_) for a in(i/len(Q_)*6.283,)]
    AD=oreccia([(120,892),(126,836),(160,806),(206,806),(232,842),(222,900),(184,938),(142,934)],5,5,2);AS=oreccia([(388,866),(402,828),(434,812),(466,826),(478,858),(470,892),(440,916),(400,902)],6,5,1)
    TB={'cava':Tubo([(176,850),(170,796),(176,744),(172,716)],(74,64,58,62)),'polm':Tubo([(262,872),(252,806),(262,762),(292,742),(300,712)],(84,74,66,60,58)),'aorta':Tubo([(330,872),(336,806),(352,760),(384,732),(393,682)],(96,88,82,82,70))}
    PP=[CO,AD,AS]+[T.giro() for T in TB.values()];z=gonfia(PP,BX);Y,X=np.mgrid[BX[1]:BX[3],BX[0]:BX[2]].astype(np.float32);sh=z.shape
    fib=np.sin((X*.62-Y*.36+9*rum(sh,26,1))/5.2)*.5+np.sin((X*.5-Y*.42+7*rum(sh,20,2))/8.5)*.7   # fasci di muscolo che girano attorno alla punta
    m=sm(880,960,Y);solco=np.exp(-((X-(236+(Y-840)*.30))/9)**2)*sm(850,900,Y)*(1-sm(1150,1215,Y));cor=np.exp(-((Y-(884+.05*(X-280)))/13)**2)*sm(170,215,X)*(1-sm(400,440,X))
    z=z*.80+1.5*fib*m*np.minimum(1,z/10)-6*solco*np.minimum(1,z/20)-7*cor*np.minimum(1,z/20);n=.6*rum(sh,20,5)+.5*rum(sh,7,6);gr=np.clip(sm(.55,1.0,.9*np.exp(-((Y-894)/26)**2)*sm(150,200,X)*(1-sm(420,460,X))+.7*np.exp(-((X-(236+(Y-840)*.30))/20)**2)*(1-sm(1040,1160,Y))*sm(840,900,Y)+.5*n),0,1)
    s=''.join(nero(Q,17) for Q in PP)+clipU(PP,pelle_unica(z+2.2*gr,BX,(CARNE,GRASSO,lambda x,y:gr*.92),.45,.56,.012,1.5,-.05*np.clip(n,0,2)*(1-gr)))
    c=''   # pieghe tra i vasi, buio negli incastri
    for q,w in(([(222,836),(228,872),(214,914)],9),([(300,828),(296,856),(304,884)],8),([(384,838),(388,868),(402,892)],8),([(150,926),(190,934),(226,908)],6),([(212,800),(222,812),(222,842)],6)):c+=brush([(x+3,y+3) for x,y in q],w*1.8,.3,.5,'#2a0a20',.55)+riga(q,w,.25,.5,'#ffc2ac',-4,-2)
    R=random.Random(6)
    for k in range(64):   # fibre: tratti corti, non tutti uguali
        x,y=R.uniform(156,436),R.uniform(930,1218);l=R.uniform(18,54);c+=brush([(x,y),(x+l*.44,y+l*.30),(x+l*.8,y+l*.70)],R.uniform(2.6,4.6),.2,.7,INK if R.random()<.6 else '#ffb09c',.5 if y<1100 else .75)
    c+=hatch([(452,920),(446,1030),(404,1140),(330,1236)],[(400,930),(396,1030),(356,1120),(300,1190)],46,5.6,.06,lo=.3,hi=1)+hatch([(300,1238),(230,1206),(170,1120)],[(300,1206),(244,1172),(196,1100)],22,5,.06,lo=.3,hi=.9)
    c=sf(172,770,50,70,'#5c3f90',.55,2)+sf(270,790,60,60,'#5c4a9c',.42,2)+sf(300,722,40,36,'#5c4a9c',.40,2)+sf(384,740,60,80,'#c8403c',.30,2)+sf(440,866,40,46,'#7a2a50',.35,1)+sf(170,870,50,56,'#6a2450',.35,2)+c
    for n_,T in TB.items():   # anelli e grinze: non sono tubi di gomma
        for i in range(17):
            t=.10+.055*i+R.uniform(-.012,.012);a,b=sorted((R.uniform(.02,.55),R.uniform(.5,.98)));q=[T.p(t+.030*math.sin(3.14*k/6)*(1 if n_!='cava' else -1),a+(b-a)*k/6) for k in range(7)];c+=brush([(x+2,y+3) for x,y in q],R.uniform(4,7),.3,.6,'#3a1030',.55)+brush(q,R.uniform(2.4,4),.3,.6)+brush([(x-2,y-3) for x,y in q],2.6,.3,.6,'#ffd0bc',.75)
        c+=T.tratti(30,5,.3,.8,.05,.98)
        for u in(.3,.55):c+=brush(T.r(u,.15,.8,14,.10),3,.2,.7,'#8a2a48',.8)
    for P in([(126,862),(146,868),(158,884),(154,904)],[(150,818),(164,836),(184,842)],[(222,858),(204,868),(196,886),(204,902)],[(140,914),(158,906),(174,912)],[(400,850),(420,856),(430,872),(424,888)],[(440,818),(438,836),(448,850)],[(474,856),(458,864),(450,880),(456,898)],[(416,900),(428,892),(440,898)]):c+=brush([(x+3,y+3) for x,y in P],9,.2,.6,'#3a1030',.5)+brush(P,5,.1,.7)+brush([(x-3,y-3) for x,y in P[:3]],2.8,.2,.6,'#ffc2ac',.8)
    s+=clipU(PP,c)
    # coronarie: nascono sotto l'aorta e si dividono scendendo
    for P,W_,pal in(([(336,872),(300,884),(262,906),(244,948),(262,1010),(286,1080),(300,1150),(306,1206)],(3,11,14,14,13,11,8,3),ROS),([(262,1010),(228,1056),(214,1110),(222,1160)],(11,10,7,2),ROS),([(286,1080),(330,1112),(346,1160),(340,1196)],(10,9,6,2),ROS),([(246,944),(206,966),(184,1012),(176,1064)],(12,10,7,2),ROS),([(330,874),(362,886),(396,906),(420,948),(424,1002),(404,1060)],(3,10,13,12,9,2),ROS),([(418,944),(386,972),(372,1000)],(9,7,2),ROS),([(146,934),(168,948),(200,948),(236,972),(248,1030),(246,1100),(268,1160)],(2,8,11,11,10,7,2),AZZ),([(248,1030),(210,1080),(190,1120)],(8,6,2),AZZ),([(396,884),(420,904),(442,936),(438,990),(420,1030)],(2,8,10,8,2),AZZ)):s+=clip(CO+[],vaso_(P,W_,pal,3.6))
    # vena cava: legata con lo spago; polmonare: tappata col sughero
    for y,k in((736,1),(744,-1)):s+=tubo([(138,y+4*k),(172,y+9),(208,y-3*k)],(8,9,8),('#dcc49c','#8c6c50','#33212a'),7,int(y),0)
    s+=brush([(206,738),(222,748),(218,772)],7,.1,.3)+brush([(206,738),(221,748),(217,768)],3.4,.1,.3,'#dcc49c')+brush([(204,742),(230,740),(238,756)],7,.1,.3)+brush([(204,742),(229,740),(236,754)],3.4,.1,.3,'#dcc49c')
    q=cr([(150,722),(158,700),(170,708),(182,694),(194,712),(200,726),(176,734)],True,6);s+=nero(q,10)+clip(q,volume(q,CARNE,(176,714),(28,22),24,4,.42))+brush([(166,726),(170,708)],4,.1,.5)+brush([(184,726),(182,706)],4,.1,.5)
    q=[(274,716),(278,684),(322,682),(328,714)];s+=nero(q,12)+clip(q,f'<path d="{path(q)}" fill="#b88a5e"/>'+hatch([(328,690),(328,716)],[(300,688),(300,716)],7,4,0)+''.join(f'<ellipse cx="{R.uniform(280,322):.0f}" cy="{R.uniform(690,714):.0f}" rx="3" ry="2" fill="#5a3a30"/>' for _ in range(9)))+f'<ellipse cx="300" cy="684" rx="23" ry="6.5" fill="#d9b080" stroke="{INK}" stroke-width="6"/>'
    s+=brush([(270,722),(300,731),(332,718)],9,.15,.15)+brush([(272,716),(300,725),(330,712)],4,.15,.15,'#ffc2ac',.9)
    return s
def tubo_ferro():   # l'aorta diventa canna fumaria
    s=tubo([(392,690),(393,520),(390,340),(393,110)],(58,58,57,58),FERRO,14,4,70,5,nt=60,lo=.25,hi=.8,extra=lambda T:''.join(sf(*T.p(t,u),16,34,'#a8542e',.75,1) for t,u in((.08,.6),(.22,.3),(.40,.75),(.63,.4),(.86,.7)))+''.join(riga(T.r(u,a,b,8,.02),4,.2,.5,'#e6e0ea',-3,0) for u,a,b in((.22,.05,.28),(.2,.36,.62),(.24,.7,.96))))
    for y in(536,398,256):s+=collare(y)
    return s
def collare(y):
    s=''
    if 1:
        q=[(356,y-13),(430,y-15),(431,y+11),(357,y+13)];s+=nero(q,12)+clip(q,f'<path d="{path(q)}" fill="#6e6474"/>'+brush([(356,y-8),(392,y-6),(430,y-10)],6,.1,.1,'#cfc8d6')+brush([(356,y+8),(392,y+10),(430,y+7)],7,.1,.1,'#2a2034')+sf(410,y,14,9,'#a8542e',.8,0))+''.join(f'<circle cx="{x}" cy="{y}" r="5.4" fill="{INK}"/><circle cx="{x-1}" cy="{y-1}" r="3" fill="#cfc8d6"/>' for x in(368,393,418))
    return s
def aggancio():   # la fascetta strozza l'aorta; la carne trabocca e si aggrappa al ferro
    s=''
    for P,W_ in(([(366,702),(362,676),(369,650),(362,628),(366,606)],(15,10,8,6,1.5)),([(362,676),(372,662),(374,640)],(6,5,1.5)),([(398,706),(401,682),(394,664),(399,648)],(13,8,5,1.5)),([(420,704),(424,674),(417,644),(424,612),(417,582),(421,556)],(17,12,10,8,5,1.5)),([(417,644),(406,628),(404,604)],(7,5,1.5)),([(424,612),(431,594),(428,578)],(6,4,1.5))):s+=vaso_(P,W_,CARNE,4)
    return collare(690)+s.replace('','')+brush([(352,708),(372,714),(394,716),(416,714),(434,706)],10,.2,.2,'#2a0a20',.8)+brush([(350,716),(372,724),(396,725),(420,722),(438,712)],5,.2,.2,'#ffc2ac',.9)
def fuoco(x,y,s0):
    R=random.Random(3);s='';f=lambda P:[(x+a*s0,y+b*s0) for a,b in P]
    for c,k,n in(('#e0461c',1,9),('#ff8a24',.74,8),('#ffd04a',.48,7),('#fff4b8',.24,5)):
        P=[(-62*k-6,46)]
        for i in range(n):a=-62*k+124*k*i/(n-1);P+=[(a-5*k,20-8*k),(a+R.uniform(-9,9),20-70*k*R.uniform(.6,1.15)*(1-abs(a)/150))]
        s+=f'<path d="{path(cr(f(P+[(62*k+6,46)]),True,5))}" fill="{c}"/>'
    return s
def sportello():   # la bocca della stufa: ferro imbullonato nella carne, denti di ghisa
    x,y=296,1012;f=lambda P:[(x+a,y+b) for a,b in P];ES=cr(f([(-88,-44),(-66,-72),(0,-80),(66,-72),(90,-42),(92,30),(72,62),(0,68),(-72,64),(-92,32)]),True,8);IN=cr(f([(-62,-28),(-42,-50),(0,-56),(42,-50),(64,-26),(64,22),(46,40),(0,44),(-46,41),(-64,22)]),True,8)
    s=''.join(brush([(x+math.cos(g)*100,y+math.sin(g)*78),(x+math.cos(g+.05)*114,y+math.sin(g+.05)*92),(x+math.cos(g+.02)*(124+9*math.sin(g*7)),y+math.sin(g+.02)*(104+9*math.sin(g*5)))],8,.05,.8)+brush([(x-3+math.cos(g+.09)*98,y-3+math.sin(g+.09)*76),(x-3+math.cos(g+.1)*116,y-3+math.sin(g+.1)*94)],4.4,.1,.7,'#ffc2ac',.85) for g in[k/19*6.283+.1*math.sin(k*2.3) for k in range(19)])   # la pelle tira attorno al ferro
    s+=nero(cr(f([(-96,-46),(-70,-80),(0,-88),(72,-80),(99,-44),(100,34),(78,70),(0,76),(-78,72),(-100,36)]),True,8),6,'#4a1024')+nero(ES,12)+clip(ES,volume(ES,FERRO,(x-4,y-8),(104,86),50,7,.40,.6)+sf(x+58,y+48,34,16,'#a8542e',.85,1)+sf(x-70,y-40,18,24,'#a8542e',.6,1)+hatch(f([(90,-42),(92,30),(72,62),(0,68)]),f([(68,-30),(68,22),(50,44),(0,48)]),24,4.4,.04,lo=.4,hi=1)+brush(f([(-84,-38),(-62,-66),(0,-74),(60,-66)]),5,.2,.4,'#eae4ee',.9))
    for a,b in((-77,-52),(0,-68),(78,-50),(80,40),(2,56),(-80,42)):s+=f'<circle cx="{x+a}" cy="{y+b}" r="8.4" fill="{INK}"/><circle cx="{x+a-.6}" cy="{y+b-.6}" r="5.6" fill="#8d8496"/><circle cx="{x+a-2}" cy="{y+b-2}" r="2.2" fill="#eee8f2"/>'
    s+=nero(IN,11)+clip(IN,f'<path d="{path(IN)}" fill="#7a1a12"/>'+fuoco(x,y,1.02))
    c=''
    for i,a in enumerate((-50,-31,-11,10,30,50)):   # denti: sopra e sotto, non combaciano
        h=(24,34,29,36,27,20)[i];w=9.5;P=f([(a-w,-64),(a-w*.8,-54+h*.4),(a+(-2,2,1,-2,2,-1)[i],-50+h),(a+w*.8,-54+h*.4),(a+w,-64)]);c+=nero(P,7)+f'<path d="{path(P)}" fill="#51485a"/>'+brush([(P[0][0]+4,P[0][1]),(P[1][0]+3,P[1][1]),(P[2][0]-1,P[2][1]-4)],3.6,.1,.5,'#b9b2bc')
        h=(18,27,22,30,24,17)[i];a+=7;P=f([(a-w,54),(a-w*.8,44-h*.4),(a+(2,-1,-2,2,-2,1)[i],40-h),(a+w*.8,44-h*.4),(a+w,54)]);c+=nero(P,7)+f'<path d="{path(P)}" fill="#3e3648"/>'+brush([(P[4][0]-4,P[4][1]),(P[3][0]-3,P[3][1]),(P[2][0]+1,P[2][1]+4)],3.4,.1,.5,'#ff9a4a')
    s+=clip(IN,c)+brush(IN[::6],6,closed=True)
    # maniglia: un'altra falange
    return s+osso((x+82,y-14),(x+116,y+8),13,12,FERRO,9)
def treppiede():
    s=f'<ellipse cx="292" cy="1352" rx="150" ry="20" fill="#0c0612" opacity=".7" filter="url(#b1)"/>'
    s+=tubo([(172,1160),(184,1142),(230,1128),(297,1124),(364,1128),(410,1142),(422,1160)],(18,17,16,15,16,17,18),tuple(mix(c,'#1c1526',.4) for c in FERRO),12,3,0)
    for P,W_ in(([(296,1206),(300,1262),(292,1316),(296,1338)],(20,17,16,22)),):s+=tubo(P,W_,tuple(mix(c,'#1c1526',.35) for c in FERRO),12,1,18,4)
    for sg in(-1,1):
        P=[(296+sg*106,1186),(296+sg*118,1236),(296+sg*92,1288),(296+sg*112,1338),(296+sg*140,1352)];s+=tubo(P,(24,22,18,20,12),FERRO,13,sg+3,34,4.6,extra=lambda T:sf(*T.p(.3,.5),12,16,'#a8542e',.7,0)+sf(*T.p(.8,.5),14,10,'#a8542e',.7,0))
        for k in(-1,0,1):a=296+sg*(118+k*13);s+=tubo([(a-sg*8,1340),(a+sg*4,1346),(a+sg*(12+k*3),1357)],(13,13,3),FERRO,9,k+3,4,3)
    return s
def anello():   # la punta affonda nel cerchio di ferro
    s=brush([(196,1160),(240,1180),(300,1190),(356,1180),(398,1156)],16,.2,.2,'#2a0a20',.7);T=Tubo([(172,1158),(180,1178),(214,1200),(258,1212),(297,1215),(338,1212),(382,1200),(414,1178),(422,1158)],(18,23,26,27,27,27,26,23,18));s+=nero(T.giro(),13)+clip(T.giro(),T.pelle(FERRO,40,6)+T.tratti(34,4.4)+sf(250,1206,20,8,'#a8542e',.8,0)+sf(372,1196,16,8,'#a8542e',.8,0))
    return s+''.join(f'<circle cx="{x}" cy="{y}" r="5.6" fill="{INK}"/><circle cx="{x-1}" cy="{y-1}" r="3" fill="#cfc8d6"/>' for x,y in((202,1191),(262,1212),(334,1212),(394,1190)))
def vene():   # il cuore e' attaccato alla casa: le vene salgono sulle assi
    s='';R=random.Random(21)
    def ramo(x,y,g,l,w,n):
        P=[(x,y)];a=g
        for i in range(5):a+=R.uniform(-.38,.38);P.append((P[-1][0]+math.cos(a)*l/5,P[-1][1]+math.sin(a)*l/5))
        z=vaso_(P,[w,w*.95,w*.8,w*.6,w*.4,1.5],('#c86a72','#702c48','#2a0f2a'),4 if w>7 else 3) if w>4.5 else brush(P,w+3.5,.05,.8)+brush([(a-1,b-1) for a,b in P],w*.6,.05,.8,'#a8485a')
        if n:
            for k in(2,3,4):z=ramo(*P[k],a+R.choice((-1,1))*R.uniform(.5,1.0),l*R.uniform(.42,.62),w*.58,n-1)+z
        return z
    for a in((142,860,-2.2,210,13,2),(150,1090,2.7,120,10,2),(452,868,-.95,190,12,2),(440,1020,.35,90,9,1),(214,816,-1.9,170,10,2),(170,930,-2.75,90,9,1)):s+=ramo(*a)
    return s
PEL=('#b9b4c8','#6c6388','#251c3a')
def fuori(P,seme,luna_=0):   # la notte della Palude, vista da dentro
    x0,y0,x1,y1=min(p[0] for p in P),min(p[1] for p in P),max(p[0] for p in P),max(p[1] for p in P);h=y1-y0;w=x1-x0;i=nuovo();R=random.Random(seme)
    s=f'<linearGradient id="g{i}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#3a2a70"/><stop offset=".5" stop-color="#6a62a0"/><stop offset="1" stop-color="#b8d068"/></linearGradient><path d="{path(P)}" fill="url(#g{i})"/>'
    for _ in range(int(w*h/1500)):s+=f'<circle cx="{R.uniform(x0,x1):.0f}" cy="{R.uniform(y0,y0+h*.6):.0f}" r="{R.uniform(1.2,2.6):.1f}" fill="#f0f6c8"/>'
    return s
def finestra(x0,y0,x1,y1,seme,croce=1,dentro_=''):
    R=random.Random(seme);P=[(x0+R.uniform(-4,4),y0+R.uniform(-4,4)),(x1+R.uniform(-4,4),y0+R.uniform(-4,4)),(x1+R.uniform(-4,4),y1+R.uniform(-4,4)),(x0+R.uniform(-4,4),y1+R.uniform(-4,4))];s=nero([(x0-20,y0-20),(x1+20,y0-20),(x1+20,y1+20),(x0-20,y1+20)],10)+clip(P,fuori(P,seme)+dentro_)
    m=lambda a,b,t=.5:(a[0]+(b[0]-a[0])*t,a[1]+(b[1]-a[1])*t);q=9
    if croce:
        a,b=m(P[0],P[1],.52),m(P[3],P[2],.48);s+=asse((a[0]-q,a[1]),(a[0]+q,a[1]),(b[0]+q,b[1]),(b[0]-q,b[1]),seme+1,LEG[2],9,1,(),0,-.05,1,0);a,b=m(P[0],P[3],.46),m(P[1],P[2],.50);s+=asse((a[0],a[1]+q),(a[0],a[1]-q),(b[0],b[1]-q),(b[0],b[1]+q),seme+2,LEG[2],9,1,(),0,-.02,1,0)
        x,y=m(P[0],P[2]);s+=f'<circle cx="{x:.0f}" cy="{y-4:.0f}" r="6" fill="{INK}"/><circle cx="{x-1:.0f}" cy="{y-5:.0f}" r="3.4" fill="#a59cac"/>'
    # telaio: quattro legni storti, incastrati
    d=20
    for A,B,C,D,k in(((x0-d-4,y0-d),(x0+3,y0-d+3),(x0+2,y1+d-2),(x0-d,y1+d),0),((x1-3,y0-d),(x1+d,y0-d-2),(x1+d+3,y1+d),(x1-2,y1+d),1),((x0-d-10,y0+3),(x0-d-10,y0-d-3),(x1+d+8,y0-d+1),(x1+d+8,y0+4),2),((x0-d-14,y1+d+6),(x0-d-12,y1-3),(x1+d+12,y1-1),(x1+d+14,y1+d+8),3)):s+=asse(A,B,C,D,seme*5+k,LEG[(k+seme)%4],11,3,(.05,.95) if k>1 else (),.6,.04 if k!=1 else -.06)
    return s
def luna_mano(x,y,r):   # la nuvola strizza ancora la luna: da qui si vede dal retro
    L=('#fbffb4','#c8da4c','#5c7a2a');q=cerchio(x,y,r);s=''.join(brush(cerchio(x,y,r*k,None,6,a,a+50),4,.4,.4,'#d9e0a0',.6) for k,a in((1.25,20),(1.3,110),(1.28,200),(1.45,60),(1.42,280),(1.6,150)))+nero(q,12)+clip(q,volume(q,L,(x,y),(r*1.05,r*1.05),40,8,.5,.5)+''.join(nero(cerchio(x+a*r,y+b*r,c*r,c*r*.8),4)+f'<ellipse cx="{x+a*r:.0f}" cy="{y+b*r:.0f}" rx="{c*r:.0f}" ry="{c*r*.8:.0f}" fill="#4c661e"/>'+brush([(x+(a-c*.7)*r,y+(b+c*.7)*r),(x+a*r,y+(b+c*1.0)*r),(x+(a+c*.7)*r,y+(b+c*.6)*r)],3,.3,.3,'#f6ffb0') for a,b,c in((-.3,-.2,.2),(.2,.35,.14),(-.45,.4,.1),(.05,-.55,.1)))+hatch(cerchio(x,y,r,None,10,-20,110),cerchio(x,y,r*.7,None,10,-20,110),18,4,.05))
    for a,l in((0,38),(-22,66),(18,24)):s+=brush([(x+a,y+r-4),(x+a+1,y+r+l*.5),(x+a,y+r+l)],15,.02,.4,mn=.4)+brush([(x+a-.5,y+r-6),(x+a+.5,y+r+l*.5),(x+a-.5,y+r+l-3)],8,.02,.4,'#cfe254',mn=.4)
    for k,(a,b) in enumerate(((-.62,.10),(-.30,-.30),(.05,-.42),(.42,-.34))):T=Tubo([(x+(a+.95)*r*1.0,y-r*1.55),(x+(a+.55)*r,y-r*1.12),(x+(a+.20)*r,y-r*.72),(x+a*r,y+b*r)],(26,22,19,10));s+=nero(T.giro(),10)+dito(T,PEL,(.45,.74),9,nt=18)+unghia(T,13,w=6)
    return s
def porta():
    T0,T1,B0,B1=596,584,1318,1352;xa,xb,xc=486,668,732   # cerniere a sinistra: il battente viene verso di noi
    V=[(xb-30,T0-8),(xc+4,T0-8),(xc+4,1326),(xb-30,1326)];s=nero([(xa-6,T0-8),(xc+4,T0-8),(xc+4,1326),(xa-6,1326)],10,'#120a1a')+clip(V,fuori([(xb-60,T0-10),(xc+10,T0-10),(xc+10,1330),(xb-60,1330)],8)+brush([(690,600),(700,700),(694,820),(704,900)],10,.2,.6,'#1c1236')+brush([(700,700),(716,660),(730,640)],6,.2,.6,'#1c1236')+f'<rect x="640" y="1010" width="100" height="330" fill="#3a2478"/>'+''.join(brush([(664,1030+k*24),(700,1026+k*24+R_),(738,1032+k*24)],4,.3,.3,c) for k,R_,c in((0,3,'#1a1040'),(1,-3,'#8a78c8'),(2,4,'#1a1040'),(4,-4,'#1a1040'),(5,3,'#8a78c8')))+shape([(676,1010),(702,1006),(724,1020),(716,1060),(730,1100),(722,1150),(690,1160),(700,1110),(682,1060)],'#b4dc3c')+sf(700,1080,20,60,'#f0ff9c',.6,1))
    s+=clip(V,asse((600,1240),(600,1190),(760,1190),(760,1240),71,LEG[1],10,3,(),0,-.1)+asse((600,1296),(600,1244),(760,1244),(760,1296),72,LEG[0],10,3,(),0,-.05)+asse((600,1350),(600,1300),(760,1300),(760,1350),73,LEG[3],10,3,(),0,-.02))
    # quello che sta fuori e' piu' alto della porta
    TS=cr([(664,650),(690,634),(722,636),(748,660),(752,760),(750,900),(752,1000),(738,1090),(700,1104),(676,1080),(660,900)],True,8);s+=clip(V,f'<path d="{path(TS)}" fill="#0e0818" opacity=".93"/>'+''.join(sf(x,752,15,13,'#d8f04a',.55,1)+nero(cr([(x-13,754),(x-3,746),(x+11,749),(x+12,757),(x,761)],True,5),4)+f'<path d="{path(cr([(x-13,754),(x-3,746),(x+11,749),(x+12,757),(x,761)],True,5))}" fill="#e8f65e"/><ellipse cx="{x-1}" cy="754" rx="2.4" ry="6.4" fill="{INK}"/>' for x in(690,719)))
    # stipiti e architrave
    s+=asse((452,560),(488,562),(486,1330),(450,1332),81,LEG[2],13,4,(.03,.5,.97),.8,.0)+asse((728,562),(776,560),(778,1332),(732,1330),82,LEG[0],13,4,(.03,.5,.97),.8,-.03)+asse((434,592),(436,544),(796,540),(798,590),83,LEG[2],13,4,(.05,.95),.8,.05)
    # battente: quattro assi in fuga, due traverse
    f=lambda u,v:(xa+(xb-xa)*u,(T0+(T1-T0)*u)*(1-v)+(B0+(B1-B0)*u)*v)
    b=nero([f(0,0),f(1,0),f(1,1),f(0,1)],15)
    for i,(u0,u1) in enumerate(((0,.22),(.22,.47),(.47,.74),(.74,1))):b+=asse(f(u0,0),f(u1,0),f(u1,1),f(u0,1),90+i,LEG[(3,0,2,1)[i]],10,4,(),.8,(-.10,-.05,-.01,.05)[i])
    for v in(.13,.80):b+=asse(f(-.0,v+.075),f(0,v),f(1,v-.004),f(1,v+.078),96+int(v*10),LEG[2],12,3,(.08,.36,.63,.92),.5,.03)
    # spessore del battente
    b+=nero([f(1,0),(xb+13,T1+4),(xb+13,B1-6),f(1,1)],10)+f'<path d="{path([f(1,0),(xb+13,T1+4),(xb+13,B1-6),f(1,1)])}" fill="#8f6a62"/>'+hatch([(xb+13,T1+10),(xb+13,B1-10)],[(xb+2,T1+10),(xb+2,B1-10)],46,3.6,0,lo=.4,hi=1)
    s+=b
    # graffi dall'interno e i giorni contati
    for k in range(4):
        P=[f(.20+.15*k,.625+.010*k),f(.17+.15*k,.69),f(.19+.15*k,.765-.012*k)];s+=brush(P,(10,13,12,9)[k],.12,.8)+brush([(x+5,y+3) for x,y in P[:2]]+[(P[2][0]+3,P[2][1]-14)],3,.2,.6,'#f0d0b0',.95)
    for r_ in range(3):
        for g in range(3 if r_<2 else 2):
            for k in range(4):x,y=f(.12+.29*g+.045*k,.905+.030*r_);s+=brush([(x,y-8),(x+1,y),(x-1,y+9)],4.6,.1,.4)+brush([(x+2.4,y-7),(x+2.6,y+7)],1.8,.1,.4,'#f0d0b0',.9)
            x,y=f(.10+.29*g,.915+.030*r_);x1,y1=f(.29+.29*g,.900+.030*r_);s+=brush([(x,y),(x1,y1)],4.6,.1,.4)
    # catenacci aperti, lucchetto che penzola
    for v,o in((.27,1),(.34,0)):
        x,y=f(.80,v);s+=nero([(x-26,y-9),(x+30,y-10),(x+30,y+9),(x-26,y+10)],9)+f'<path d="{path([(x-26,y-9),(x+30,y-10),(x+30,y+9),(x-26,y+10)])}" fill="#6a6070"/>'+sf(x+10,y+4,18,6,'#a8542e',.8,0)+tubo([(x-44,y),(x,y),(x+20,y)],(8,8,8),FERRO,7,2,8,3)+brush([(x-40,y),(x-42,y+10)],7,.1,.1)
    # rampino e corda appesi al chiodo
    x,y=f(.36,.235);R=random.Random(5)
    for k in range(6):a,b_=30+k*3.4,52+k*5;s+=vaso_([(x+math.sin(g/16*6.283)*a*(1+.05*math.sin(g+k)),y+b_-math.cos(g/16*6.283)*b_) for g in range(17)],[11]*17,('#dcc08c','#8a6648','#33202a'),4)
    s+=brush([(x-22,y+4),(x,y-9),(x+22,y+4)],13,.1,.1,'#2a1a24')+brush([(x-20,y+3),(x,y-8),(x+20,y+3)],6,.1,.1,'#dcc08c')+f'<circle cx="{x:.0f}" cy="{y-6:.0f}" r="8" fill="{INK}"/><circle cx="{x-1:.0f}" cy="{y-7:.0f}" r="4.6" fill="#cfc8d6"/>'
    hx,hy=x+4,y+92;s+=tubo([(hx,hy),(hx+1,hy+40),(hx,hy+78)],(11,12,14),FERRO,10,5,12,3.6)+nero(cerchio(hx,hy-4,11,12),7)+f'<circle cx="{hx}" cy="{hy-4}" r="5" fill="{INK}"/>'+brush(cerchio(hx,hy-4,9,10),5,closed=True,c='#8d8496')
    for sg in(-1,1,.12):s+=tubo([(hx,hy+70),(hx+sg*14,hy+98),(hx+sg*42,hy+98),(hx+sg*56,hy+66),(hx+sg*58,hy+46)],(13,14,13,10,2),FERRO if abs(sg)==1 else tuple(mix(c,'#1c1526',.3) for c in FERRO),10,int(sg*3)+4,16,3.8,extra=lambda T:sf(*T.p(.5,.5),16,10,'#a8542e',.7,0))
    return s
def dita_porta():   # chi sta fuori tiene la porta
    s='';PE=('#ccd0b4','#76807c','#2a2840')
    for y,l,w,g in((930,84,23,-7),(972,108,25,-1),(1016,102,24,4),(1058,72,20,11)):
        T=Tubo([(728,y+22),(704,y+4),(684,y-5),(664,y-3),(682-l*.62,y+g*.4),(682-l,y+14+g)],(w*1.1,w*1.12,w*1.2,w*.86,w*1.02,w*.5));s+=clip([(560,y-80),(690,y-80),(690,y+90),(560,y+90)],f'<path d="{path([(a+6,b+13) for a,b in T.giro()])}" fill="#120a1c" opacity=".65" filter="url(#b0)"/>')
        s+=nero(T.giro(),11)+dito(T,PE,(.50,.76),18,nt=44)+unghia(T,23,('#3a2c30','#b8a88c'),6)+clip(T.giro(),''.join(f'<rect x="{x}" y="{y-40}" width="60" height="100" fill="#0e0818" opacity=".20"/>' for x in(686,692,698,704,710,716,721)))+brush([T.p(.34,.22),T.p(.5,.26),T.p(.62,.22)],3,.4,.4,'#f0f2d8',.8)
    return clip([(500,840),(727,840),(729,1130),(500,1130)],s)
CER=('#8fc0b4','#3c6468','#161a30')
def mantella():   # la sagoma col cappello che da fuori si vedeva alla finestra: dentro non c'e' nessuno. Il cappello pero' e' cresciuto da solo
    s='';X=858
    s+=nero([(X-6,398),(X+7,398),(X+7,430),(X-6,430)],8)+osso((X,404),(X+2,440),13,12,FERRO,9)
    CO=cr([(828,574),(858,566),(892,574),(918,594),(930,640),(934,760),(944,900),(954,1010),(936,1020),(918,1008),(898,1024),(872,1012),(850,1028),(826,1014),(800,1026),(776,1012),(764,1018),(768,900),(778,760),(784,640),(800,592)],True,8)
    MS=Tubo([(800,600),(778,680),(764,770),(760,858),(766,892)],(54,54,50,52,58));MD=Tubo([(918,602),(938,690),(948,780),(944,862),(934,898)],(50,52,48,50,54))
    gan=s
    s=''.join(nero(Q,15) for Q in(CO,));BX=(730,540,984,1050);z=gonfia([CO],BX);Y,X_=np.mgrid[BX[1]:BX[3],BX[0]:BX[2]].astype(np.float32);n=rum(z.shape,16,3)
    pie=sum(a*np.exp(-((X_-(x+(Y-600)*d))/w)**2)*sm(y,y+90,Y) for x,d,w,a,y in((812,-.05,9,9,620),(836,-.01,7,-8,660),(858,.0,6,8,600),(884,.03,8,-9,640),(906,.06,9,8,700),(826,-.03,6,7,800),(872,.02,6,-7,820),(896,.05,6,7,860)));z=np.minimum(z*.7,34)+pie*np.minimum(1,z/14)
    sp=np.clip(.55*n+.9*sm(860,1020,Y)-.35,0,1)   # l'orlo e' stato a mollo
    s+=clip(CO,pelle_unica(z,BX,(CER,('#b4b46a','#5c5a3c','#221c2c'),lambda x,y:sp*.85),.46,.52,.010,1.6))
    c=brush([(858,590),(860,700),(856,840),(860,1010)],9,.05,.1)+brush([(853,596),(855,700),(851,840),(855,1000)],3.4,.1,.2,'#d2f0dc',.8)
    for y in(640,720,800,884):c+=f'<ellipse cx="872" cy="{y}" rx="9" ry="9.4" fill="{INK}"/><ellipse cx="871" cy="{y-1}" rx="6" ry="6.4" fill="#d8d0b0"/><circle cx="869" cy="{y-1}" r="1.4" fill="{INK}"/><circle cx="873" cy="{y}" r="1.4" fill="{INK}"/>'
    for P in([(806,640),(816,720),(808,800)],[(832,700),(838,790),(830,880),(836,960)],[(900,660),(894,740),(904,830)],[(916,790),(908,880),(922,980)],[(800,860),(794,940),(800,1000)],[(884,900),(890,960),(882,1008)]):c+=riga(P,7,.2,.7,'#d2f0dc',-4,0)
    c+=hatch([(934,620),(938,800),(952,1000)],[(896,620),(894,800),(900,1000)],54,5,.04,lo=.3,hi=1)+hatch([(780,1016),(860,1022),(944,1014)],[(786,960),(860,970),(938,960)],34,4.4,.04,lo=.3,hi=1)
    # tasca con dentro qualcosa che spunta: tre dita di fungo
    c+=shape([(886,812),(934,806),(938,868),(910,880),(890,872)],'#34585c',f'stroke="{INK}" stroke-width="7" stroke-linejoin="round"')+brush([(886,816),(912,820),(936,810)],8,.1,.1)+''.join(brush([(890+k*8,874-(k%2)*2),(894+k*8,868-(k%2)*2)],3,.1,.1,'#d2f0dc') for k in range(5))
    s+=clip(CO,c)
    for T,k in((MS,-1),(MD,1)):
        s+=nero(T.giro(),14)+clip(T.giro(),T.pelle(CER,56,8,.45)+T.tratti(34,4.6)+''.join(riga([T.p(t,a),T.p(t+d*.35,a+(b-a)*.4),T.p(t+d,b)],w,.12,.75,'#d2f0dc',0,-4) for t,a,b,d,w in((.05,.62,.20,.20,6),(.10,.80,.55,.24,5),(.37,.04,.60,.09,8),(.43,.02,.78,.03,9),(.49,.05,.55,-.03,7),(.55,.98,.50,-.08,7),(.62,.95,.62,.16,5),(.72,.18,.34,.20,6),(.90,.05,.55,.03,6)))+sf(*T.p(.97,.5),34,22,'#3c4a38',.6,1))
        x,y=T.p(1,.5);E=cr([T.p(1,-.02),T.p(1.0,.5),T.p(1,1.02)]+[(x+k*14,y+13),(x-k*2,y+15),(x-k*18,y+10)],True,6);s+=nero(cerchio(x,y,26,9),10)+f'<ellipse cx="{x:.0f}" cy="{y:.0f}" rx="25" ry="8.4" fill="#0c0612"/>'+brush([(x-25,y+2),(x,y+10),(x+25,y+2)],4,.2,.2,'#d2f0dc',.8)
    for sg,x0 in((-1,828),(1,892)):s+=shape([(858,612),(858+sg*30,570),(858+sg*52,590),(858+sg*44,628),(858+sg*18,640)],CER[1],f'stroke="{INK}" stroke-width="9" stroke-linejoin="round"')+hatch([(858+sg*8,620),(858+sg*46,622)],[(858+sg*26,588),(858+sg*46,596)],9,4,.05,lo=.4,hi=1)+brush([(858+sg*12,618),(858+sg*30,580),(858+sg*46,590)],4,.2,.3,'#d2f0dc',.85)
    # il vuoto sotto il cappello
    VU=cr([(826,520),(890,520),(896,560),(888,596),(858,624),(830,598),(820,560)],True,8);s+=nero(VU,10)+f'<path d="{path(VU)}" fill="#0a0510"/>'+''.join(f'<ellipse cx="{x}" cy="{y}" rx="{a}" ry="{a*.7}" fill="#cbb8ff"/>' for x,y,a in((844,566,2.6),(871,560,3.4)))
    # cappello-fungo: lamelle sotto, macchie, un morso
    GI=cr([(766,520),(800,536),(856,544),(916,534),(950,516),(900,506),(812,506)],True,8);s+=nero(GI,12)+clip(GI,f'<path d="{path(GI)}" fill="#5a4868"/>'+''.join(brush([(858+(k-14)*3.0,508),(858+(k-14)*7.2,548)],3.4,.1,.1) for k in range(29))+f'<ellipse cx="858" cy="512" rx="46" ry="12" fill="#2a1428" opacity=".8" filter="url(#b0)"/>')
    KA=cr([(750,526),(760,496),(782,462),(806,424),(832,390),(856,376),(884,388),(910,420),(934,458),(956,494),(966,524),(936,530),(900,533),(858,536),(812,533),(776,532)],True,9);FU=('#e2d6e6','#8a749a','#2c1c42');SC=('#4a3a5c','#241a34','#0c0714');bk=(724,356,992,560);z=gonfia([KA],bk);Y,X_=np.mgrid[bk[1]:bk[3],bk[0]:bk[2]].astype(np.float32);n=rum(z.shape,8,5);z=z+1.4*n*np.minimum(1,z/12);k=np.clip(sm(478,520,Y+7*n+6*np.sin(X_/11)),0,1)
    # l'orlo si scioglie in inchiostro e gocciola
    CO_G=''
    for x,l,w in((770,30,12),(792,58,15),(814,24,11),(838,40,12),(882,34,12),(904,74,16),(926,30,12),(948,48,14)):q=cr([(x-w*.6,522),(x-w*.35,528+l*.4),(x-w*.5,528+l*.8),(x,530+l),(x+w*.5,528+l*.8),(x+w*.35,528+l*.4),(x+w*.6,522)],True,6);CO_G+=nero(q,8)+f'<path d="{path(q)}" fill="#1c1228"/>'+brush([(x-w*.2,528),(x-w*.22,528+l*.7)],3.4,.2,.3,'#8a78a8',.9)
    s+=CO_G+nero(KA,16)+clip(KA,pelle_unica(z,bk,(FU,SC,lambda x,y:k),.46,.54,.010,1.4)+hatch([(964,520),(934,452),(884,390)],[(920,516),(902,466),(866,410)],26,5,.05,lo=.3,hi=1))
    R=random.Random(8);c=''
    for g in range(7):   # squame sollevate, a giri, sempre piu' grandi verso l'orlo
        y=398+g*17;h=(y-380)*.62+10
        for x in np.arange(858-h+R.uniform(0,8),858+h,13+g*1.6):
            d=(x-858)/max(h,1);yy=y+14*d*d+R.uniform(-4,4);w=(6+g*1.1)*R.uniform(.8,1.2);c+=brush([(x-w,yy-1),(x-w*.2+d*3,yy+w*.8),(x+w,yy-2)],4.6,.2,.2)+brush([(x-w*.8,yy-5),(x,yy-1),(x+w*.7,yy-6)],2.6,.2,.3,'#fbf2ff',.8 if g<5 else .35)
    return gan+s+clip(KA,c)
def stivali():   # stivali di gomma, dritti sotto l'orlo: come se qualcuno ci stesse dentro
    s=f'<ellipse cx="862" cy="1372" rx="104" ry="16" fill="#0c0612" opacity=".75" filter="url(#b1)"/>';GO=('#a07c78','#4c343e','#170f1c')
    for x,k,y0 in((820,-1,0),(902,1,-8)):
        Q=cr([(x-24,1212+y0),(x+24,1210+y0),(x+23,1262+y0),(x+25,1310+y0),(x+27+(16 if k>0 else 0),1334+y0),(x+26+(24 if k>0 else 2),1362+y0),(x,1370+y0),(x-26-(24 if k<0 else 2),1362+y0),(x-27-(16 if k<0 else 0),1334+y0),(x-25,1310+y0),(x-22,1262+y0)],True,8);bx=(x-70,1190,x+70,1384);z=gonfia([Q],bx);Y,X_=np.mgrid[bx[1]:bx[3],bx[0]:bx[2]].astype(np.float32);z=z+3*np.sin((Y+6*np.sin(X_/9))/5.5)*np.exp(-((Y-1306-y0)/22)**2)*np.minimum(1,z/10)
        s+=nero(Q,14)+clip(Q,pelle_unica(z,bx,(GO,GO,lambda a,b:0*a),.42,.6,.010,1.3)+brush([(x-15,1226+y0),(x-14,1270+y0),(x-17,1320+y0)],6,.2,.4,'#ecd0c4',.85)+hatch([(x+26,1226+y0),(x+30,1350+y0)],[(x+4,1226+y0),(x+6,1350+y0)],22,4.6,.04,lo=.3,hi=1)+brush([(x-60,1354+y0),(x,1360+y0),(x+60,1353+y0)],6,.05,.05)+sf(x+k*6,1364+y0,40,9,'#5a6a34',.7,0))
        s+=nero(cerchio(x,1212+y0,25,8),10)+f'<ellipse cx="{x}" cy="{1212+y0}" rx="24" ry="7.4" fill="#0a0510"/>'+brush([(x-24,1214+y0),(x,1221+y0),(x+24,1213+y0)],4,.2,.2,'#d8b4a8',.9)
    # da uno esce una mano di fungo
    for a,h,w,d in((811,44,15,-9),(822,74,17,-3),(836,58,15,7)):T=Tubo([(a,1218),(a+d*.1,1210-h*.3),(a+d*.7,1210-h*.62),(a+d*.5,1210-h)],(w,w*1.05,w*1.1,w*.62));s+=nero(T.giro(),10)+dito(T,('#d4c8dc','#7c6c94','#261c3a'),(.40,.70),9,nt=20)+unghia(T,9,('#3a2c30','#b8a88c'),5)
    s+=clip([(790,1206),(850,1206),(850,1216),(845,1218),(820,1222),(796,1218),(790,1216)],'')+brush([(797,1213),(820,1220),(844,1212)],9,.1,.1)+brush([(797,1216),(820,1223),(844,1215)],4,.1,.1,'#d8b4a8')
    return s
def pesce():   # la lampada: una rana pescatrice appesa a un gancio. La lanterna l'aveva gia'
    s='';PZ=('#d2a884','#6c4652','#22122c');s+=''.join(nero(cerchio(596+2*math.sin(k),238+k*13,5 if k%2 else 8,9),7)+brush(cerchio(596+2*math.sin(k),238+k*13,4 if k%2 else 7,8),4.4,closed=True,c='#a59cac') for k in range(4))
    CO=cr([(452,346),(462,318),(488,296),(528,284),(574,282),(622,292),(664,312),(700,326),(706,344),(694,358),(658,374),(616,396),(566,412),(512,414),(472,404),(448,388),(462,374),(470,362)],True,8)
    CD=cr([(694,334),(720,304),(752,282),(746,306),(762,316),(744,332),(766,350),(742,356),(748,384),(722,370),(696,352)],True,6);DO=cr([(560,286),(572,254),(590,266),(604,244),(620,268),(640,262),(648,290),(664,314),(600,300)],True,6);VE=cr([(600,398),(606,424),(624,418),(636,434),(646,408),(664,404),(660,372)],True,6)
    for Q,(ax,ay),(bx,by) in((CD,(694,344),(764,332)),(DO,(610,300),(604,246)),(VE,(630,388),(634,432))):s+=nero(Q,12)+clip(Q,f'<path d="{path(Q)}" fill="#7c4a58"/>'+sf((ax+bx)/2-6,(ay+by)/2-6,30,24,'#d49a7c',.7,0)+''.join(brush([(ax+(k-3)*3,ay+(k-3)*2),(bx+(k-3)*(16 if Q is DO else 6),by+(k-3)*(4 if Q is DO else 18))],3.4,.05,.6) for k in range(7)))
    BX=(436,262,722,430);z=gonfia([CO],BX);Y,X=np.mgrid[BX[1]:BX[3],BX[0]:BX[2]].astype(np.float32);n=rum(z.shape,6,4);z=z+2.2*np.clip(n,-.4,2.5)*np.minimum(1,z/14);v=np.clip(sm(360,400,Y)+.25*n,0,1);s+=nero(CO,16)+clip(CO,pelle_unica(z,BX,(PZ,('#f0cfa0','#a06a58','#3c1c30'),lambda x,y:v),.46,.56,.012,1.3))
    # bocca piena di aghi
    BO=cr([(448,362),(474,344),(512,338),(552,346),(574,366),(556,388),(516,402),(476,400),(450,386)],True,8);c=nero(BO,9,'#3a1024')+f'<path d="{path(BO)}" fill="#14060e"/>'+sf(520,374,34,14,'#8a2a3a',.9,0)
    U,L_=cr([(448,362),(474,344),(512,338),(552,346),(574,366)]),cr([(450,384),(476,400),(516,402),(556,388),(574,366)]);R=random.Random(2)
    for Q,g,m in((U,1,11),(L_,-1,10)):
        for k in range(m):t=(k+.6)/(m+.6);x,y=at(Q,t);h=R.uniform(14,34)*(1-.5*t);st=R.uniform(-5,3);P=[(x-4.6,y-g*3),(x-2.6+st*.4,y+g*h*.5),(x+st,y+g*h),(x+2.8+st*.4,y+g*h*.45),(x+4.6,y-g*3)];c+=nero(P,5)+f'<path d="{path(P)}" fill="#efe6c0"/>'+brush([(x+2.4,y),(x+1.6+st*.4,y+g*h*.5),(x+st,y+g*h)],2,.1,.3,'#8a7048')
    c+=brush(U,8,.1,.1)+brush([(x,y-7) for x,y in U],3.4,.2,.2,'#ffdcb4',.9)+brush(L_,8,.1,.1)+brush([(x,y+7) for x,y in L_[:-8]],3.4,.2,.2,'#ffdcb4',.8)
    c+=hatch([(700,350),(640,384),(560,412),(490,412)],[(690,332),(632,352),(560,386),(500,396)],36,4.4,.05,lo=.3,hi=1)
    for x,y,a in((600,312,7),(636,328,6),(570,300,5),(612,350,8),(650,350,5),(584,332,5),(664,334,4)):q=cerchio(x,y,a,a*.8,8);c+=nero(q,4)+f'<path d="{path(q)}" fill="#a8786a"/>'+sf(x-a*.3,y-a*.3,a*.5,a*.4,'#ffe0c0',.95,0)
    # occhio morto, cucito male
    c+=nero(cerchio(518,316,17,15),8)+f'<ellipse cx="518" cy="316" rx="16" ry="14" fill="#d8dcc0"/>'+sf(522,320,12,9,'#8a94a0',.9,0)+f'<circle cx="514" cy="314" r="5" fill="#3a4454"/>'+''.join(brush([(505+k*9,304-(k%2)*2),(503+k*10,329+(k%2)*2)],3.4,.1,.1) for k in range(4))+brush([(498,308),(516,297),(538,308)],6,.2,.2)
    s+=clip(CO,c)
    PI=cr([(590,350),(612,344),(640,354),(652,376),(634,372),(628,388),(612,376),(598,384)],True,6);s+=nero(PI,10)+clip(PI,f'<path d="{path(PI)}" fill="#8a5460"/>'+sf(608,356,18,10,'#e0ac8c',.8,0)+''.join(brush([(596,356),(614+k*8,384-k*6)],3,.05,.5) for k in range(4)))
    # il gancio che le passa la schiena
    s+=tubo([(596,284),(597,306),(608,318),(622,310),(622,296)],(8,9,9,8,2),FERRO,9,1,6,3)+brush([(586,302),(598,308),(610,300)],5,.2,.2,'#4a1024')
    # la canna con l'esca: vetro, dentro qualcosa che nuota
    A=[(498,298),(482,262),(452,244),(420,254),(402,288),(400,322)];s+=vaso_(A,(15,11,9,8,7,8),PZ,5)
    x,y=400,362;q=cr([(x-9,y-38),(x+10,y-38),(x+26,y-16),(x+30,y+6),(x+18,y+30),(x,y+37),(x-18,y+30),(x-30,y+6),(x-26,y-16)],True,8);s+=nero(q,12)+clip(q,f'<path d="{path(q)}" fill="#ff9a30"/>'+sf(x,y+4,26,28,'#ffcf5a',1,0)+sf(x-2,y+6,15,17,'#fff8d0',1,0)+hatch([(x+28,y-18),(x+30,y+10),(x+10,y+36)],[(x+16,y-12),(x+18,y+8),(x+4,y+24)],14,3.4,.05,'#9a3a14',lo=.4,hi=1)+brush([(x-19,y-14),(x-22,y+4),(x-14,y+20)],5,.3,.4,'#fffbe6',.95))
    s+=nero(cr([(x-4,y+12),(x+6,y+4),(x+14,y+8),(x+8,y+16)],True,5),2,'#7a2a10')+brush([(x-4,y+12),(x-12,y+18),(x-15,y+10)],4,.1,.6,'#7a2a10')
    return s+tubo([(x-14,y-38),(x,y-42),(x+14,y-38)],(12,14,12),FERRO,9,2,6,3)
def barattolo(x,y,w,h,c,dentro_,tappo='#8a5a3c',et=''):
    Q=cr([(x-w*.40,y-h),(x+w*.40,y-h),(x+w*.5,y-h*.86),(x+w*.5,y-h*.1),(x+w*.42,y),(x-w*.42,y),(x-w*.5,y-h*.1),(x-w*.5,y-h*.86)],True,6);s=nero(Q,11)+clip(Q,f'<path d="{path(Q)}" fill="{c}"/>'+dentro_+f'<path d="{path(Q)}" fill="#a8c8c0" opacity=".14"/>'+brush([(x-w*.36,y-h*.82),(x-w*.38,y-h*.45),(x-w*.34,y-h*.14)],w*.10,.2,.3,'#f6fff4',.8)+brush([(x+w*.36,y-h*.7),(x+w*.37,y-h*.35)],w*.05,.2,.3,'#f6fff4',.55)+hatch([(x+w*.5,y-h*.9),(x+w*.5,y)],[(x+w*.3,y-h*.9),(x+w*.3,y)],int(h/7),3.4,0,lo=.3,hi=1))+et
    T=[(x-w*.46,y-h-15),(x+w*.45,y-h-16),(x+w*.47,y-h+3),(x-w*.47,y-h+3)];return s+nero(T,10)+clip(T,f'<path d="{path(T)}" fill="{tappo}"/>'+brush([(x-w*.4,y-h-10),(x+w*.4,y-h-11)],4,.1,.1,'#e8c49c',.8)+hatch([(x+w*.5,y-h-14),(x+w*.5,y-h+2)],[(x,y-h-14),(x,y-h+2)],4,3.4,0))
def mensola_():
    s=asse((452,546),(452,520),(786,516),(786,542),61,LEG[2],12,3,(.06,.94),.6,.04);R=random.Random(14);b=''
    # lucciole
    b+=barattolo(502,522,58,70,'#3c5a34',sf(502,494,28,30,'#8cc030',.85,0)+''.join(sf(x,y,11,10,'#f4ff9c',.95,0)+brush([(x-1,y-2),(x+d*5,y-8),(x+d*9,y-9)],3.6,.2,.6,'#e6f4c8')+brush([(x+d*2,y+1),(x-d*1,y-4),(x-d*3,y-8)],5,.2,.4)+f'<ellipse cx="{x+d*2.4}" cy="{y+3}" rx="3.6" ry="4.6" fill="#fdffd8"/>' for x,y,d in((489,503,1),(514,486,-1),(497,474,1),(516,511,1),(499,515,-1))),'#8a5a3c')
    # denti di chi non ha pagato
    d=''
    for k in range(17):x,y=580+R.uniform(-22,22),516-k*2.1+R.uniform(-3,3);a=R.uniform(-.8,.8);q=[(x+math.cos(a)*u-math.sin(a)*v,y+math.sin(a)*u+math.cos(a)*v) for u,v in((-7,-6),(0,-8),(7,-6),(6,2),(4,11),(1,4),(-3,11),(-6,2))];d+=nero(q,5)+f'<path d="{path(cr(q,True,4))}" fill="#e8dcae"/>'+sf(q[0][0]+4,q[0][1]+3,4,3,'#fffbe6',.9,0)
    b+=barattolo(580,522,60,58,'#6a5a68',d,'#5a6a74')
    # un occhio che segue chi entra
    b+=barattolo(660,522,64,78,'#4a7a70',sf(660,520,40,30,'#2a4a54',.8,0)+nero(cerchio(660,488,23,22),6)+f'<circle cx="660" cy="488" r="22" fill="#efe8cc"/>'+''.join(brush([(660+math.cos(g)*22,488+math.sin(g)*21),(660+math.cos(g+.15)*15,488+math.sin(g+.15)*14)],2.6,.05,.8,'#b83a3a') for g in(.2,.9,1.7,2.5,3.6,4.4,5.5))+f'<circle cx="652" cy="492" r="11.4" fill="{INK}"/><circle cx="652" cy="492" r="9" fill="#e08a2a"/><circle cx="651" cy="493" r="4.4" fill="{INK}"/><circle cx="647" cy="488" r="2.4" fill="#fff"/>'+brush([(672,508),(676,520),(668,530)],5,.1,.7,'#c85a5a'),'#8a5a3c')
    # due posti vuoti nella polvere, per quello che porteranno gli ospiti
    return s+b+f'<ellipse cx="742" cy="523" rx="24" ry="4" fill="#1a0e20" opacity=".7"/>'+brush([(718,526),(742,530),(766,525)],3,.2,.2,'#e8c49c',.6)
def botola():   # sotto le assi qualcuno conta i giorni
    A,B,C,D=(532,1380),(742,1380),(790,1520),(520,1520);s=nero([(A[0]-8,A[1]-6),(B[0]+8,B[1]-6),(C[0]+10,C[1]+8),(D[0]-10,D[1]+8)],10,'#1a0e20')+f'<path d="{path([A,B,C,D])}" fill="#0a0512"/>'
    s+=clip([A,B,C,D],sf(655,1508,130,30,'#6a4ac0',.8,1)+sf(655,1518,90,16,'#9be03a',.6,1)+''.join(f'<ellipse cx="{x}" cy="1505" rx="12" ry="7.6" fill="{INK}"/><ellipse cx="{x}" cy="1505" rx="9.6" ry="5.6" fill="#eafc6a"/><ellipse cx="{x}" cy="1503" rx="2.2" ry="4.6" fill="{INK}"/>' for x in(645,674)))
    f=lambda u,v:(A[0]+(B[0]-A[0])*u+((D[0]-A[0])*(1-u)+(C[0]-B[0])*u)*v,A[1]-4+(1484-A[1]+4)*v-6*u*v);l=nero([f(0,0),f(1,0),f(1,1),f(0,1)],13)
    for i,(a,b) in enumerate(((0,.27),(.27,.52),(.52,.78),(.78,1))):l+=asse(f(a,1),f(b,1),f(b,0),f(a,0),140+i,LEG[(2,0,3,2)[i]],10,1,(.12,.9),0,.08,.7)
    l+=nero([f(0,1),f(1,1),(f(1,1)[0],f(1,1)[1]+11),(f(0,1)[0],f(0,1)[1]+11)],9)+f'<path d="{path([f(0,1),f(1,1),(f(1,1)[0],f(1,1)[1]+11),(f(0,1)[0],f(0,1)[1]+11)])}" fill="#8f6a62"/>'
    R=random.Random(4)
    for r_ in range(2):   # tacche: ventiquattro giorni
        for g in range(3):
            h=15+4*r_;v0=.30+.36*r_;m=4
            for k in range(m):x,y=f(.09+.28*g+.048*k+R.uniform(-.006,.006),v0+R.uniform(-.02,.02));l+=brush([(x,y-h),(x+1.5,y),(x-1,y+h)],8,.1,.4)+brush([(x+4.5,y-h+2),(x+4.6,y+h-5)],2.8,.1,.4,'#ffe0bc',.95)
            if r_==1 and g==2:continue
            x,y=f(.055+.28*g,v0+.09);x1,y1=f(.265+.28*g,v0-.09);l+=brush([(x,y),(x1,y1)],8,.1,.4)+brush([(x+4,y+3),(x1-6,y1+5)],2.8,.1,.4,'#ffe0bc',.95)
    s+=l
    x,y=f(.93,.55);s+=nero(cerchio(x,y,15,10),8)+brush(cerchio(x,y,14,9),5.4,closed=True,c='#a59cac')+f'<circle cx="{x:.0f}" cy="{y-10:.0f}" r="5" fill="{INK}"/><circle cx="{x-1:.0f}" cy="{y-11:.0f}" r="3" fill="#cfc8d6"/>'
    for x,l_,w in((566,26,19),(592,44,21),(617,36,19),(698,33,19),(722,46,21),(748,24,18)):   # le dita che la spingono su
        d=(x-655)*.10+(3 if l_>40 else -2);T=Tubo([(x-d*.6,1528),(x-d*.2,1508),(x+d*.5,1488-l_*.18),(x+d*1.2,1490-l_)],(w*.96,w*1.10,w*1.04,w*.56));s+=clip([(500,1370),(800,1370),(800,1492),(500,1492)],f'<path d="{path([(a+6,b+7) for a,b in T.giro()])}" fill="#120a1c" opacity=".6" filter="url(#b0)"/>')+nero(T.giro(),9)+dito(T,('#c9c4d4','#74698a','#251c3a'),((.30,.62) if l_>40 else (.44,) if x<700 else (.36,)),int(x),nt=16)+unghia(T,8,('#3a2c30','#b8a88c'),5)
    return s
def dente_(x,y,w,h,seme,pal,gambo=1):   # molare di mandibola: corona larga, colletto stretto nella gengiva
    R=random.Random(seme);a=w/2;Q=cr([(x-a*.86,y+4),(x-a*.4,y-5),(x-a*.02,y+5),(x+a*.42,y-6),(x+a*.88,y+3),(x+a*1.0,y+h*.24),(x+a*.93,y+h*.52),(x+a*.74,y+h*.82),(x+a*.70,y+h*1.06),(x-a*.70,y+h*1.06),(x-a*.76,y+h*.82),(x-a*.95,y+h*.52),(x-a*1.0,y+h*.24)],True,8);bx=(int(x-a-8),int(y-16),int(x+a+10),int(y+h*1.06+8));z=gonfia([Q],bx);Y,X=np.mgrid[bx[1]:bx[3],bx[0]:bx[2]].astype(np.float32)
    z=z*.8-5*np.exp(-((X-x-3*np.sin(Y/14))/6)**2)*(1-sm(y+h*.3,y+h*.7,Y))+1.0*rum(z.shape,5,seme);n=rum(z.shape,11,seme+3);t=np.clip(sm(y+h*.55,y+h*1.0,Y)*.9+.35*np.clip(n,0,2)+.5*(1-sm(y,y+h*.16,Y)),0,1)
    s=nero(Q,14)+clip(Q,pelle_unica(z,bx,(pal,('#a88a4c','#5e4634','#241624'),lambda u,v:t*.85),.48,.56,.010,1.3)+hatch([(x+a,y+h*.1),(x+a*.8,y+h)],[(x+a*.3,y+h*.1),(x+a*.3,y+h)],int(h/6.5),4.8,.05,lo=.3,hi=1)+''.join(riga([(x+u*a,y+h*.10),(x+u*a+R.uniform(-4,4),y+h*.35),(x+u*a*.9,y+h*R.uniform(.5,.75))],4.4,.2,.7,'#fffbe0',-4,0) for u in(-.52,.10,.46)))
    return Q,s
def banco():   # il bancone: un'asse posata sui denti di sotto
    s=f'<rect x="-10" y="1600" width="1100" height="330" fill="#10060f"/>';AV=('#fbf0c4','#bfa26e','#4a3040');OR_=('#ffe07a','#c0842a','#4a2418');x=-34;i=0;L=[];R=random.Random(17);ll=(104,92,112,86,106,98,116,88,102,94,110,96)
    while x<1100:w=ll[i%12];L.append((x+w/2,1650+R.uniform(-3,4),w-3,R.uniform(150,172),i));x+=w;i+=1
    D=[]
    for x,y,w,h,i in L:
        if i==8:D.append((None,x,y,w,h,i));continue
        Q,z=dente_(x,y,w,h,i,OR_ if i==3 else AV);s+=z;D.append((Q,x,y,w,h,i))
    for Q,x,y,w,h,i in D:
        if i==8:   # quello che manca: al suo posto una candela
            s+=sf(x,y+90,w*.6,80,'#ff8a24',.75,2)+tubo([(x-2,y+150),(x,y+110),(x-1,y+74)],(38,36,34),('#fff0c8','#c8a878','#5a3a48'),11,3,14,4)+f'<ellipse cx="{x-1}" cy="{y+73}" rx="17" ry="5" fill="#fff6d8" stroke="{INK}" stroke-width="5"/>'+brush([(x-15,y+78),(x-16,y+104),(x-14,y+120)],9,.05,.3)+brush([(x-15,y+76),(x-16,y+102),(x-14,y+116)],5,.05,.3,'#fff6d8')+brush([(x-1,y+74),(x,y+62)],5,.1,.1)+shape([(x,y+20),(x+13,y+48),(x,y+68),(x-13,y+48)],'#ff9a2a',f'stroke="{INK}" stroke-width="7" stroke-linejoin="round"')+shape([(x,y+36),(x+6,y+52),(x,y+64),(x-6,y+52)],'#fff6c0')
        if i==5:   # carie: ci abita qualcuno
            q=cr([(x-22,y+62),(x-6,y+46),(x+18,y+52),(x+24,y+74),(x+8,y+92),(x-16,y+88)],True,7);s+=shape([(a*1.12-x*.12,b*1.12-(y+70)*.12) for a,b in q[::7]],'#7a5230','opacity=".8"')+nero(q,9)+f'<path d="{path(q)}" fill="#0c0610"/>'+''.join(f'<ellipse cx="{x+e}" cy="{y+70}" rx="7.4" ry="5" fill="#ffb43a"/><ellipse cx="{x+e}" cy="{y+70}" rx="2" ry="4.8" fill="{INK}"/>' for e in(-8,11))
        if i==6:   # conti in sospeso
            for g in range(2):
                for k in range(4):u=x-28+g*32+k*6.4;v=y+66+g*22;s+=brush([(u,v-14),(u+1,v),(u-1,v+13)],5.4,.1,.4)+brush([(u+3,v-12),(u+3,v+9)],2,.1,.4,'#fffbe0',.9)
                s+=brush([(x-32+g*32,y+72+g*22),(x-4+g*32,y+58+g*22)],5.4,.1,.4)
        if i==2:P=[(x+8,y),(x-2,y+30),(x+10,y+56),(x-3,y+88),(x+5,y+120)];s+=brush(P,8,.05,.5)+brush([(a-4,b) for a,b in P[:4]],3,.1,.5,'#fffbe0',.8)+''.join(brush([(x-16,v),(x+4,v-5),(x+22,v+1)],6,.1,.1)+brush([(x-15,v-1),(x+4,v-6),(x+21,v)],2.8,.1,.1,'#d89a5a') for v in(y+36,y+62,y+88))   # crepa cucita col filo di rame
        if i==3:s+=sf(x-22,y+44,12,22,'#fff8c8',.9,0)+brush([(x+14,y+30),(x+26,y+22),(x+20,y+36),(x+34,y+34)],4,.3,.3,'#fffbe0',.95)
        if i==9:s+=brush([(x-20,y+110),(x-14,y+60),(x-24,y+30)],5,.05,.7)+brush([(x-14,y+72),(x+2,y+58)],4,.05,.7)
    # gengiva: sale fra un dente e l'altro, con una sola pelle
    G=[(-40,1800)]
    for Q,x,y,w,h,i in D:G+=[(x-w*.5,y+h*.70),(x-w*.30,y+h*.90),(x,y+h*.985+(-16 if i==8 else 0)),(x+w*.30,y+h*.90)]
    G+=[(1124,1770)];GQ=cr(G,False,7)+[(1124,1990),(-40,1990)];bx=(-40,1740,1124,1960);z=np.minimum(gonfia([GQ],bx),44);Y,X=np.mgrid[bx[1]:bx[3],bx[0]:bx[2]].astype(np.float32);n=rum(z.shape,14,6);z=z+2.2*rum(z.shape,5,7)*np.minimum(1,z/10);k=np.clip(sm(1850,1900,Y+10*n),0,1);GE=('#e88a94','#8c3452','#2e0f2c')
    s+=''.join(brush([(a,b-5) for a,b in cr(G,False,7)][q*28:(q+1)*28+2],14,.2,.2,'#2a0a20',.5) for q in range(len(D)))+nero(GQ,14)+clip(GQ,pelle_unica(z,bx,(GE,OSSO,lambda x,y:k),.46,.54,.010,1.5)+brush([(-20,1868),(260,1878),(540,1872),(820,1880),(1100,1866)],9,.02,.02,'#5a2a3c',.8)+hatch([(-20,1925),(540,1925),(1100,1925)],[(-20,1890),(540,1894),(1100,1890)],90,4.6,.2,lo=.2,hi=1)+''.join(riga([(x-w*.1,1836),(x+R.uniform(-8,8),1860),(x+R.uniform(-10,10),1888)],5,.2,.6,'#ffc2c0',-4,-1) for Q,x,y,w,h,i in D)+''.join(f'<ellipse cx="{x}" cy="{y}" rx="{a}" ry="{a*.7}" fill="{INK}"/>'+brush([(x-a,y+a*.7),(x,y+a*1.05),(x+a,y+a*.6)],4,.3,.3,OSSO[0],.8) for x,y,a in((210,1900,13),(640,1894,10),(910,1904,14))))
    # l'asse sopra: due tavole larghe consumate, un capo spaccato
    s+=f'<rect x="-10" y="1640" width="1100" height="34" fill="#10060f" opacity=".62" filter="url(#b1)"/>';s+=asse((-30,1590),(-30,1540),(1110,1544),(1110,1592),161,LEG[0],13,4,(.05,.5,.96),.9,.06,.8)+asse((-30,1640),(-30,1588),(1110,1590),(1110,1638),162,LEG[2],13,4,(.04,.47,.95),.9,.10,.8)
    F=[(-30,1634),(300,1637),(700,1633),(1110,1636),(1110,1662),(820,1665),(560,1660),(280,1666),(-30,1661)];FQ=cr(F[:4])+cr(F[4:]);s+=nero(FQ,13)+clip(FQ,f'<path d="{path(FQ)}" fill="#7c4e44"/>'+brush([(-30,1640),(300,1643),(700,1639),(1110,1642)],5,.02,.02,'#e0b088',.9)+''.join(brush([(R.uniform(-20,1080),1650),(R.uniform(-20,1080),1654)],3,.3,.3) for _ in range(0))+hatch([(-30,1664),(540,1664),(1110,1664)],[(-30,1642),(540,1642),(1110,1642)],110,4.4,.04,lo=.3,hi=1))
    # coltellate, cerchi di bicchiere, melma
    for a,b,l in((180,1566,60),(214,1574,44),(700,1612,70),(742,1604,50),(410,1610,56)):s+=brush([(a,b),(a+l*.5,b-5),(a+l,b-14)],7,.1,.6)+brush([(a+4,b+3),(a+l*.5,b-1),(a+l*.9,b-9)],2.8,.1,.6,'#f4d0a8',.9)
    for x,y,a in((330,1576,34),(880,1608,38)):s+=brush(cerchio(x,y,a,a*.34,18,20,330),4.4,.2,.2,'#4a2030',.7)
    s+=nero(cr([(560,1568),(600,1558),(652,1562),(668,1576),(640,1590),(622,1592),(619,1622),(616,1650),(611,1676),(605,1652),(603,1622),(598,1594),(566,1586)],True,7),12)+clip(cr([(560,1568),(600,1558),(652,1562),(668,1576),(640,1590),(622,1592),(619,1622),(616,1650),(611,1676),(605,1652),(603,1622),(598,1594),(566,1586)],True,7),f'<rect x="540" y="1540" width="160" height="150" fill="#a4cc3a"/>'+sf(606,1568,38,7,'#f8ffb0',.95,0)+brush([(609,1590),(608,1630),(610,1666)],5,.2,.4,'#f0ff9c',.95)+sf(652,1580,18,7,'#5c8a2c',.8,0))
    return s
def marea():   # tacche rosse sulla costola: fin dove arriva l'acqua. L'ultima vuol dire scappa
    s='';RO='#a8242e';X=1022
    R=random.Random(12)
    for k in range(26):
        x=972+k*4.6+R.uniform(-3,3);h=R.uniform(60,128)*(1-.25*abs(k-13)/13);d=R.uniform(-12,12);w=R.uniform(9,15);P=[(x,1560),(x+d*.2,1552-h*.5),(x+d,1550-h)];c=R.choice(('#7c9a3c','#5e7c34','#8fae48','#4c6630'));s+=brush(P,w+6,.02,.75)+brush(P,w,.02,.75,c)+brush([(a-w*.16,b) for a,b in P],w*.24,.1,.7,'#d2e486',.7)
    for x,y in((990,1476),(1024,1462),(1052,1470)):s+=nero(cerchio(x,y,8,7),4)+clip(cerchio(x,y,8,7),volume(cerchio(x,y,8,7),('#e8f6a0','#93b044','#37502a'),(x,y),(9,8),10,3,.5))
    def tacca(y,n):
        z=brush([(996,y+2),(1020,y-2),(1066,y+1)],12,.1,.25,'#3a0c18')+brush([(998,y),(1020,y-4),(1062,y-1)],8,.1,.25,RO)
        if n<5:
            for k in range(n):x=1022+k*11;z+=brush([(x,y-34),(x+1,y-14)],8,.1,.2,'#3a0c18')+brush([(x-1,y-35),(x,y-15)],5,.1,.2,RO)
        return z+brush([(1004+n*7,y+2),(1004+n*7,y+14),(1004.6+n*7,y+22+n*5)],5,.05,.5,RO)
    for y,n in((1392,1),(1262,2),(1128,3),(985,4),(850,5)):s+=tacca(y,n)
    x,y=1034,812;s+=brush(cerchio(x,y,20,18,14,140,400),7,.1,.1,RO)+brush([(x-10,y+16),(x-9,y+28),(x+9,y+28),(x+11,y+16)],6,.1,.1,RO)+''.join(f'<ellipse cx="{x+e}" cy="{y+1}" rx="5" ry="6" fill="{RO}"/>' for e in(-7,8))+brush([(x-1,y+20),(x-1,y+28)],4,.1,.1,RO)
    return s
def ganci():   # due ganci vuoti e una chiave: posto per quello che porteranno gli ospiti
    s=''
    for x,y,k in((40,872,0),(48,1016,1),(56,1236,0)):
        s+=f'<ellipse cx="{x+8}" cy="{y+22}" rx="20" ry="30" fill="#3a2838" opacity=".45" filter="url(#b0)"/>'+tubo([(x,y-6),(x+2,y+20),(x+8,y+40),(x+24,y+38),(x+28,y+22)],(10,10,10,9,3),FERRO,9,x,8,3)+nero(cerchio(x,y-10,11,8),7)+clip(cerchio(x,y-10,11,8),volume(cerchio(x,y-10,11,8),FERRO,(x,y-10),(12,9),14,3,.5))+f'<circle cx="{x-2}" cy="{y-12}" r="2.4" fill="#efeaf2"/>'
        if k:s+=brush([(x+12,y+38),(x+15,y+58),(x+13,y+74)],8,.05,.05)+brush([(x+12,y+38),(x+15,y+58),(x+13,y+74)],4,.05,.05,'#dcc08c')+nero(cerchio(x+13,y+88,15,14),8)+brush(cerchio(x+13,y+88,13,12),7,closed=True,c='#c08a3a')+tubo([(x+13,y+101),(x+14,y+130),(x+13,y+156)],(9,8,9),('#f0c868','#9a6a2c','#38202a'),8,3,6,3)+''.join(nero([(x+14,y+a),(x+30,y+a-1),(x+30,y+a+7),(x+14,y+a+8)],6)+f'<path d="{path([(x+14,y+a),(x+30,y+a-1),(x+30,y+a+7),(x+14,y+a+8)])}" fill="#c08a3a"/>' for a in(132,147))
    return s
def ragnatela():
    c=(1010,262);s='';A=[(1012,120),(960,176),(930,232),(934,300),(968,352),(1020,380)];R=random.Random(3)
    for a in A:s+=brush([c,((a[0]+c[0])/2,(a[1]+c[1])/2+3),a],3.4,.05,.05,'#d8d0e4',.8)
    for k in(.28,.46,.64,.84):
        for a,b in zip(A,A[1:]):p,q=[(c[0]+(z[0]-c[0])*k,c[1]+(z[1]-c[1])*k) for z in(a,b)];s+=brush([p,((p[0]+q[0])/2+(c[0]-(p[0]+q[0])/2)*.16,(p[1]+q[1])/2+(c[1]-(p[1]+q[1])/2)*.16),q],2.8,.1,.1,'#d8d0e4',.7)
    return s
def tutto():
    s=dietro()+finestra(168,408,312,612,3,1,luna_mano(232,500,52))+finestra(792,410,914,640,6,0)
    s+=vene()+tubo_ferro()+porta()+dita_porta()+mensola_()+treppiede()+cuore()+aggancio()+anello()+sportello()+stivali()+mantella()+botola()+davanti()+ragnatela()+ciocca(150,300,96,64,3)+ciocca(700,84,60,56,5)+marea()+ganci()+pesce()+banco()
    return s
if __name__=='__main__':
    if sys.argv[1]=='1':
        random.seed(52);salva('palafitta_base.svg',W,H,tutto())
    else:   # le luci: fuoco del cuore, esca del pesce, notte della Palude dalle fessure
        from PIL import Image
        from finitura import rumore,lum,sfoca
        im=np.asarray(Image.open('fin/palafitta_base.png').convert('RGB'),np.float32)/255;h,w=im.shape[:2];Z=w/W;Y,X=np.mgrid[0:h,0:w].astype(np.float32)/Z;esa=lambda c:np.array([int(c[i:i+2],16) for i in(1,3,5)],np.float32)/255
        G=lambda x,y,a,b:np.exp(-(((X-x)/a)**2+((Y-y)/b)**2));SM=lambda a,b,x:(lambda k:k*k*(3-2*k))(np.clip((x-a)/(b-a),0,1));L=lum(im)
        Q=lambda x0,x1,y0,y1,m=10:SM(x0-m,x0+m,X)*(1-SM(x1-m,x1+m,X))*SM(y0-m,y0+m,Y)*(1-SM(y1-m,y1+m,Y))
        # buio di base, freddo, piu' fitto in alto, a destra e lontano dal fuoco
        T=np.stack([np.interp(Y,[0,300,700,1200,1540,1700,1920],[esa(c)[k] for c in('#6a5c94','#9484b2','#a492b8','#9c8cb6','#a292ae','#b8a4ac','#7c5c80')]) for k in range(3)],-1)
        cald=np.clip(1.05*G(400,372,330,280)+1.15*G(296,1010,330,330)+.75*G(330,1370,300,130)+.55*G(818,1716,150,90),0,1)[...,None]
        T=T*(1-cald*.75)+esa('#ffeed8')*cald*.75+0*T;T*=(1-.10*SM(560,1000,X)*(1-SM(1480,1560,Y))+.16*SM(.60,.80,L)*SM(.0,.10,im[...,0]-im[...,2]))[...,None]
        # le cose che fanno luce restano accese
        fuoco_=np.clip((im[...,0]-im[...,2])*1.7,0,1)*SM(.30,.6,L);verde=np.clip((np.minimum(im[...,0]*1.2,im[...,1])-im[...,2])*2.4,0,1)*SM(.34,.6,L)
        acc=np.clip(np.maximum.reduce([fuoco_*np.clip(G(300,1010,90,60)*1.8,0,1),np.clip(1.7*G(400,364,30,38),0,1),.9*verde*np.clip(Q(676,734,590,1330)+Q(168,312,408,612)+1.4*G(606,1610,90,90),0,1),np.clip(1.5*G(705,754,34,14),0,1)*SM(.3,.6,L),verde*Q(612,712,1488,1520,4),np.clip(1.6*G(502,494,28,36),0,1)*.9,fuoco_*np.clip(1.6*G(818,1700,26,40),0,1),fuoco_*np.clip(1.6*G(516,1722,30,16),0,1)]),0,1)[...,None]
        o=im*(T*(1-acc)+acc*1.03);n=rumore((h,w),60*Z/1.5,3);o*=(1-.10*np.clip(n,-1,2)*(1-acc[...,0]))[...,None]
        su=(.07+.93*SM(.09,.34,L))[...,None];luce=lambda o,c,m:o+(1-o)*esa(c)*np.clip(m,0,1)[...,None]*su
        # il cappotto e il cappello stanno davanti alla finestra: la luce verde passa solo ai bordi
        o=luce(o,'#ff7a22',.50*G(300,1010,190,150)+.30*G(296,1330,210,60)+.24*G(110,1010,90,260)+.24*G(440,1080,70,240)+.16*G(330,1450,260,60))
        o=luce(o,'#ffb040',.46*G(398,372,120,110)+.24*G(420,330,260,190)+.18*G(560,500,190,60))
        o=luce(o,'#a8dc3a',.52*G(704,1000,76,340)+.40*G(712,1372,120,56)+.30*G(240,520,120,150)+.16*G(130,640,90,200)+.30*G(778,520,40,150)+.24*G(944,500,36,150)+.14*G(1010,1460,90,80))
        o=luce(o,'#7a5cff',.22*G(655,1512,150,40)+.10*G(1040,760,90,620)+.16*G(560,60,560,120)+.08*G(860,800,150,320))
        o=luce(o,'#ff9a30',.40*G(818,1716,90,80)+.18*G(818,1650,190,50))
        # fumo sottile che sale dal cuore e ristagna sotto la volta
        neb=rumore((h//4+1,w//4+1),30,8);neb=np.asarray(Image.fromarray(neb).resize((w,h),Image.BICUBIC));o=o+(1-o)*esa('#b8a4c8')*np.clip(G(560,210,520,90)*(.12+.09*neb)+G(620,1330,460,46)*(.13+.10*neb),0,.4)[...,None]*(.5+.5*su)
        o=np.clip(o,0,1);l=lum(o)[...,None];o=l+(o-l)*1.20;v=np.hypot((X-W*.48)/(W*.86),(Y-H*.46)/(H*.74));o*=(1-.52*SM(.50,1.04,v))[...,None];o+=.012*np.random.default_rng(4).standard_normal((h,w)).astype(np.float32)[...,None]
        Image.fromarray((np.clip(o,0,1)*255).round().astype('uint8')).save('fin/palafitta.png')
