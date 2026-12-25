# La Palude Fluo: notte, acqua viola densa, nebbia bassa, una luna malata per lampada
from paesaggio import *
import sys
HZ=424;LX,LY,LR=378,172,84          # orizzonte; luna: centro e raggio
dl=np.hypot(XX-LX,YY-LY)
# ═══ cielo ═══
def nuvole(t,seme,y0,al,op,soglia=.25,sx=230,sy=34,scuro=0.,ds=30):   # banchi lunghi e bassi: la luce passa da dietro e accende gli orli verso la luna
    wx,wy=noise(150,70,seme,3)*24,noise(150,70,seme+1,3)*9;T=tile(1.55,seme+2,2,260);f=lambda x,y:samp(T,(x+wx)*1024/(sx*7),(y+wy)*1024/(sy*7))
    D=np.maximum(np.hypot(LX-XX,LY-YY),1);lx,ly=(LX-XX)/D,(LY-YY)/D;d0=f(XX,YY);k=np.exp(-((YY-y0-noise(400,60,seme+3,2)*al*.3)/al)**2)
    d=d0*.75+k*1.5-1.0-.9*sm(120,60,dl);a=sm(soglia,soglia+.42,d);om=sum(np.clip(f(XX+lx*u,YY+ly*u*.6)*.75+k*1.5-1.0-soglia,0,2) for u in(5,12,ds))/3   # quanta nuvola c'e' tra qui e la luna
    vic=np.exp(-dl/260);l=(.30+.85*vic)*np.exp(-om*1.55)+.05+.10*(1-a)*vic-scuro
    t.su(rampa(['#130922','#231340','#3d2857','#6b5c6c','#a5a473','#dfdf9c','#f6f5c8'],l),a*op)
    g=sfoca(d,1.2);gy,gx=np.gradient(g);r=np.hypot(gx,gy)*1;e=np.clip(1.25*Z-np.abs(g-soglia-.10)/np.maximum(r,1e-4)*1.,0,1)*sm(-.3,.9,noise(60,30,seme+5,3)+.2);t.su('#150a26',e*op*.6*sm(.75,.25,l))
def cielo(t):
    y=YY/HZ;t.C=rampa(['#140a26','#22123c','#372150','#4b3b5e','#5f6668','#7f8a68'],np.clip(y,0,1)**1.2)
    t.su('#7f8455',np.exp(-(dl/240)**1.25)*.6)
    r=np.random.default_rng(3);S=np.zeros((h,w),np.float32)
    for _ in range(70):
        x,y,s=r.uniform(0,W),r.uniform(0,300),r.uniform(.45,1.3);u=np.s_[max(0,int((y-6)*Z)):int((y+6)*Z)+1,max(0,int((x-6)*Z)):int((x+6)*Z)+1];S[u]+=np.exp(-((XX[u]-x)**2+(YY[u]-y)**2)/(s*s))
    t.luce('#e6ecc8',S*sm(110,210,dl)*.8)
    nuvole(t,301,60,60,.8,.30,300,40);nuvole(t,321,262,62,.9,.12,260,34)
def luna(t):
    t.luce('#c3cf78',np.exp(-(np.maximum(dl-LR,0)/110)**.9)*.34);t.luce('#e9edb0',np.exp(-(np.maximum(dl-LR,0)/16))*.40)
    o=noise(70,70,21,3)*.55;D=dl+o;m=sm(LR+.9,LR-.7,D);x,y=(XX-LX)/LR,(YY-LY)/LR;x_,y_=x+.05*noise(34,30,31,3),y+.05*noise(34,30,32,3)
    g=lambda cx,cy,a,b,e=2.:np.exp(-(((x_-cx)/a)**2+((y_-cy)/b)**2)**(e/2))
    mari=1.35*sm(-.05,.75,noise(46,40,41,4)*.55+1.25*g(-.30,-.26,.42,.30)+1.1*g(.34,-.02,.36,.40)+.9*g(-.48,.30,.26,.30)-.9*g(.02,.62,.42,.28)-.25)
    A=np.sqrt(np.clip(1-(x*x+y*y)*.9,0,1))*LR*.5-mari*3.6+noise(30,26,22,4)*.55
    r=np.random.default_rng(12);CR=[(-.72,-.30,.09),(.52,-.56,.11),(-.16,-.62,.06),(.74,.16,.07),(-.62,.52,.06)]+[(r.uniform(-.8,.8),r.uniform(-.8,.8),r.uniform(.02,.04)) for _ in range(14)]
    for cx,cy,q in CR:d=np.hypot((x_-cx)/q,(y_-cy)/(q*.8));A+=LR*q*.22*(-.6*np.exp(-(d/.75)**4)+.3*np.exp(-((d-1.02)/.24)**2))
    nx,ny,nz=normali(A);l=.70+.50*(nx*LU[0]+ny*LU[1])-.24*np.clip(mari,0,1.35)+.05*noise(22,18,24,4)-.22*sm(.25,1.15,x*.62+y*.78)
    C=rampa(['#34303a','#5c5a42','#8d8c50','#bcbd6c','#dfdf94','#f4f3c2','#fdfce0'],l);t.su(C,m);i=China(q=2.5,seme=4)
    for cx,cy,q in CR[:9]:i.t([(LX+(cx+q*math.cos(u))*LR,LY+(cy+q*.8*math.sin(u))*LR) for u in np.linspace(2.6,5.4,9)],1.1,.4,.5)
    for k in range(34):
        g_=math.radians(-30+k*3.9+i.r.uniform(-1,1));R=LR-.5;l_=(i.r.uniform(12,30)*math.sin(math.pi*(k+1)/36)+3);i.t([(LX+math.cos(g_)*R,LY+math.sin(g_)*R),(LX+math.cos(g_-.06)*(R-l_*.5),LY+math.sin(g_-.06)*(R-l_*.5)),(LX+math.cos(g_-.08)*(R-l_),LY+math.sin(g_-.08)*(R-l_))],1.9,.05,.9)
    t.su('#2b2038',i.a()*.82);t.su('#1a1030',np.exp(-((D-LR)/1.4)**2)*(.40+.55*sm(-.3,.9,x*.6+y*.8)))
    nuvole(t,315,LY+LR*.62,17,.92,.34,210,20,-.12,14)   # una striscia di nuvola le passa davanti
# ═══ alberi lontani ═══
def ramo(P0,g,l,s,r,gen,out,curva=.5,giu=.0,n=6):   # un ramo storto che ne fa altri: niente simmetrie
    P=[P0];S=[s];a=g;b=r.uniform(-1,1)*curva
    for i in range(n):
        a+=b*.35+r.gauss(0,.24*curva)+giu*.05;b+=r.gauss(0,.35)*curva;P.append((P[-1][0]+math.cos(a)*l/n,P[-1][1]+math.sin(a)*l/n));S.append(s*(1-.72*(i+1)/n)*r.uniform(.88,1.14))
    out.append((P,S))
    if gen>0:
        for k in range(r.choice((2,3,3))):
            i=r.randint(2,n-1);ramo(P[i],a*.35+g*.65+r.choice((-1,1))*r.uniform(.35,1.15),l*r.uniform(.42,.72),S[i]*r.uniform(.5,.72),r,gen-1,out,curva,giu,max(4,n-1))
def albero(x,base,alt,s,seme,pend=0,gen=2,chioma=5):   # cipresso di palude: piede largo, fusto storto, chioma rada e piatta
    r=random.Random(seme);P=[];S=[];g=pend;n=7;px=x
    for i in range(n+1):
        k=i/n;P.append((px,base-alt*k));S.append(s*(1+1.7*math.exp(-k*11))*(1-.62*k)*r.uniform(.92,1.1));px+=alt/n*(g+r.gauss(0,.13))
    o=[(P,S)]
    for k in range(chioma):
        i=r.uniform(.5,1);j=min(n-1,int(i*n));f=i*n-j;p=(P[j][0]+(P[j+1][0]-P[j][0])*f,P[j][1]+(P[j+1][1]-P[j][1])*f);d=r.choice((-1,1)) if k>1 else (-1,1)[k];ramo(p,-math.pi/2+d*r.uniform(.75,1.5),alt*r.uniform(.2,.42),S[j]*.6,r,gen,o,.55)
    return o,r
def barba(ch,R,r,n,lm,s=2.,dentro=None):   # muschio che pende dai rami, a ciocche
    for P,S_ in R:
        L=sum(math.dist(a,b) for a,b in zip(P,P[1:]))
        for _ in range(int(n*L/100+r.random())):
            i=r.uniform(.15,1)*(len(P)-1);j=min(len(P)-2,int(i));f=i-j;x=P[j][0]+(P[j+1][0]-P[j][0])*f;y=P[j][1]+(P[j+1][1]-P[j][1])*f;l=lm*r.uniform(.25,1)**1.5
            for q in range(r.randint(3,6)):
                a=x+r.gauss(0,s*1.5);k=l*r.uniform(.45,1);ch.t([(a,y-1),(a+r.gauss(0,s),y+k*.5),(a+r.gauss(0,s*1.4),y+k)],s*r.uniform(.6,1.3),.3,.7,j=.15)
def bosco(t,semi,base,altezze,c0,c1,fitto,spess,neb,lm,seme,rami=2):   # una quinta di alberi nella nebbia: piu' alti ai lati, radi al centro
    ch=China(q=2,seme=seme);r=random.Random(seme);R=[];x=-40
    while x<W+50:
        lato=min(1,abs(x-560)/560);a=r.uniform(*altezze)*(.50+.62*lato**1.4);o,_=albero(x,base+r.uniform(-3,4),a,spess*r.uniform(.6,1.25)*(a/altezze[1])**.5,r.random(),r.gauss(0,.07),rami,r.randint(5,8));R+=o;x+=fitto*r.uniform(.35,1.9)*(1.5-.7*lato)
    for P,S_ in R:ch.t(P,S_,0,.35,j=.05,mn=.10)
    barba(ch,R,r,semi,lm,spess*.05+.42)
    m=ch.a();m=np.maximum(m,sm(base-20,base+2,YY+noise(46,12,seme+3,4)*8))
    k=sm(base-altezze[1]*.9,base,YY+noise(200,30,seme+4,2)*12);C=mixc(c0,c1,k);t.su(C,m*(1-neb*sm(base-80,base+4,YY+noise(180,24,seme+5,3)*16)))
def nebbia(t,y,al,c,op,seme,st=260):
    n=noise(st,al*.62,seme,4);k=np.exp(-((YY-y+n*al*.22)/al)**2);t.su(c,k*op*np.clip(.72+.34*n,0,1.15))
LXO=lambda p:36+290*p
LYO=lambda p:5+40*p   # quanto e' larga e alta un'onda a quella distanza
def acqua(t,ostacoli=(),scia=1.,rifl=None):
    p=np.clip((YY-HZ)/(H-HZ),0,1);U=(XX-540)/LXO(p);V=(H-HZ)/40*np.log(LYO(p)/5);T=tile(.6,31,5,15);T2=tile(.4,33,14,40)
    U=U+.10*samp(T,U*55+400,V*30);F=samp(T,U*100+130,V*100)+.22*samp(T2,U*100,V*110)+.35*noise(420,60,37,2)
    for ox,oy,a,l in ostacoli:   # cerchi attorno a quello che affiora
        q=(oy-HZ)/(H-HZ);d=np.hypot((XX-ox)/LXO(q),(YY-oy)/(LYO(q)*1.9))*LXO(q);F=F*(1-.7*np.exp(-d/(l*2.4)))+a*np.cos(d/l*6.283-1.2)*np.exp(-d/(l*2.6))*1.3
    su=t.C if rifl is None else rifl;am=3+44*p;mx=np.clip((XX+F*am*.35)*Z,0,w-2);my=np.clip((HZ-2-(YY-HZ)*.50+F*am*.55)*Z,0,HZ*Z-3);R=samp(su,mx,my);fr=1-.50*sm(0,.85,p)
    corpo=rampa(['#14082a','#25124a','#3a1f68','#54357f','#6d5490'],.36+.13*F-.20*p+.07*noise(320,90,35,3));C=corpo*(1-.60*fr[...,None])+R*np.array([.95,.80,1.05],np.float32)*(fr*.62)[...,None]
    # scia della luna: scaglie che seguono le onde
    sc=np.exp(-np.abs((XX-LX-16*np.sin(p*6.5))/(30+118*p))**2.4)*scia;ss=np.clip(F,-1.6,1.5)*.55+sc*1.05-.95;g=sm(.0,.30,ss+.08*noise(60,20,38,2));cu=sm(.28,.62,ss);C=C*(1-(g*.62*(1-.35*p))[...,None])+esa('#8f9160')*(g*.62*(1-.35*p))[...,None];C=C*(1-(cu*.8*(1-.4*p))[...,None])+esa('#e4e79f')*(cu*.8*(1-.4*p))[...,None]
    # increspature a china: linee di livello, piu' spesse vicino, che si spezzano
    q=F*1.05+.5;b=np.abs(q-np.round(q));gy,gx=np.gradient(q);gr=np.hypot(gx,gy);om=sm(.0,1.,-gy/np.maximum(gr,1e-5));sp=(.45+1.55*p)*Z*(.35+.75*om)*sm(-1.1,.9,noise(130,30,36,3));ds=b/np.maximum(gr,1e-5);ln=np.clip(sp-ds+.5,0,1)*sm(.0,.05,p)*sm(.0,.5,sp)
    lu=np.clip(sp*1.3-np.abs(np.roll(ds,int(2.2*Z),0))+.5,0,1)*(1-ln)*om;C=C+(1-C)*esa('#a58ad0')*(lu*.16*(.35+p))[...,None];k=(ln*(.42+.36*p))[...,None];C=C*(1-k)+esa('#12071f')*k
    t.su(C,sm(HZ-1,HZ+2,YY));t.F=F;t.p=p
# ═══ cose vicine: stessa luce (la luna alle spalle), stesso inchiostro ═══
def veste(S,A,M,pal,base=.34,forza=.50,cavo=.05,orlo_=1.,tono=0,rif=.5,spes=2.2,seme=1,bagno=0):
    nx,ny,nz=normali(A);D=np.maximum(dl,1);lx,ly=(LX-XX)/D,(LY-YY)/D;nd=nx*lx+ny*ly;l=base+forza*nd+.16*(nx*LU[0]+ny*LU[1])+.16*(nz-.75)-np.clip((sfoca(A,2.4)-A)*cavo,-.08,.34)-np.clip((sfoca(A,9)-A)*cavo*.3,-.05,.2)+tono
    C=rampa(pal,l);k=sm(.30,.92,nd)*(1-sm(.80,1.0,nz))*orlo_;C=C+(1-C)*esa('#dfe39a')*(k*.62)[...,None];k=sm(.1,.95,ny)*rif;C=C+(1-C)*esa('#5a3a98')*(k*.42)[...,None]
    if bagno:g=np.clip(nd*.62+nz*.62,0,1)**26*bagno;C=C+(1-C)*esa('#f3f4cf')*g[...,None]
    S.su(C,M);S.su(INK,orlo(M,spes,seme));return nd
def pelo(yb,cx,r,al,seme):return yb+al*np.sqrt(np.clip(1-((XX-cx)/r)**2,0,1))+noise(16,8,seme,2)*1.3   # dove l'acqua gira attorno al piede
def corteccia(A,M,Lu,Tr,Sp,seme,amp=.10):   # solchi che seguono il ramo
    T=tile(1.0,seme,8,90);n=samp(T,Tr*4.2+30*samp(T,Lu*.10,Tr*.4),Lu*.62)*.7+samp(T,Tr*9+200,Lu*1.7)*.3;n=np.where(M>0,n,0);g=np.minimum(Sp,34);return A+g*amp*np.clip(n,-1.6,1.4),n
def muschio(S,R,seme,n,lm,s=1.6,pal=('#17102a','#33364a','#6d7752','#b9bf7a')):   # barbe di muschio a tre toni, luce dal lato della luna
    r=random.Random(seme);C=[China(q=2,seme=seme+i) for i in range(4)]
    for P,S_ in R:
        Q=np.array(cr(P,False,6));L=float(np.hypot(*np.diff(Q,axis=0).T).sum());V=np.interp(np.linspace(0,1,len(Q)),np.linspace(0,1,len(S_)),S_)
        for _ in range(int(n*L/100+r.random())):
            i=r.randint(int(len(Q)*.06),len(Q)-1);x,y=Q[i];y+=V[i]*.30;l=lm*(r.uniform(.22,1)**1.4);larg=s*r.uniform(2.,5.5);bx=r.gauss(0,l*.05)
            for q in range(r.randint(9,17)):
                u=r.gauss(0,.5);k=l*r.uniform(.35,1)*(1-.45*min(1,abs(u)));a=x+u*larg;f=r.uniform(0,6);P_=[(a,y-2)]+[(a+bx*(t**2)+u*larg*.4*t+math.sin(f+t*7)*s*.8,y+k*t) for t in(.25,.5,.75,1)]
                lato=(LX-x)*u;c=0 if q<6 else (1 if r.random()<.55 else 2);c=3 if c==2 and lato>0 and r.random()<.42 else c;C[c].t(P_,s*(1.7,1.15,.95,.7)[c]*r.uniform(.7,1.2),.12,.8,mn=.05)
    for c,p,o in zip(C,pal,(.96,.92,.86,.8)):S.su(p,c.a()*o)
LEG=['#0c0617','#1d1230','#34233f','#54414d','#7c6b5c','#aaa074']
def riflesso(t,S,yb,op=.62,al=1.0,seme=1):   # l'oggetto capovolto nell'acqua, mosso dalle onde
    p=t.p;am=2.5+34*p;yy=np.clip((2*yb-YY+t.F*am*.55)*Z,0,h-2);xx=np.clip((XX+t.F*am*.42)*Z,0,w-2);R=samp(sfoca(np.dstack([S.C*S.A[...,None],S.A]),1.5),xx,yy);a=R[...,3]*(YY>yb)*op*np.exp(-(YY-yb)/(260*al));t.su(R[...,:3]/np.maximum(R[...,3:],1e-4)*np.array([.62,.55,.80],np.float32)+esa('#1a0c36')*.25,a)
def mensolina(S,x,y,a,b,seme,verso=1):   # fungo a mensola: mezza luna che esce dalla corteccia, sopra a fasce, sotto fa luce
    o=noise(12,9,seme,2);u=(XX-x)/a*verso;v=(YY-y)/b;d=np.hypot(np.where(u>0,u,u*.9),(v+.10*u)*np.where(v<0,1.05,.92))+.06*o;att=-.42-.30*v+.09*noise(5,4,seme+1,2);m=sm(1.02,.95,d)*np.clip((u-att)*a*Z*.8,0,1)
    A=np.sqrt(np.clip(1-d*d,0,1))*b*1.3+np.cos(d*13)*.7
    S.ombra(np.pad(sfoca(m,3.5),((int(6*Z),0),(0,0)))[:h]*.85);S.luce('#8fe0a0',np.pad(sfoca(m,6),((int(9*Z),0),(0,0)))[:h]*.20*(S.A>.9))
    l=.36-.30*v+.10*np.cos(d*15)+.26*sm(.72,.96,d)*(v<0)-.34*np.exp(-(u-att)/.20)
    S.su(rampa(['#120a20','#2c1c38','#54414f','#8a8264','#cfd092'],l),m);or_=sm(.72,.88,d)*sm(.0,.4,v)*m;S.su(rampa(['#24503f','#7cc894','#e4ffd0'],.30+.5*sm(.82,.97,d)-.4*np.exp(-(u-att)/.25)),or_*.95)
    k=orlo(m,1.5,seme)*sm(-.02,.12,u-att);S.su(INK,k*.9);S.su(INK,np.exp(-((u-att)*a/1.5)**2)*sm(1.0,.9,d)*.8)
def vecchio(t):   # l'albero vicino, a sinistra: entra dall'alto e fa da cornice
    S=Strato();r=random.Random(8);R=[([(10,860),(20,760),(28,668),(40,590),(46,510),(30,430),(50,330),(34,230),(62,130),(50,30),(70,-60)],[330,262,196,140,114,104,96,100,92,84,80])]
    R+=[([(150,800),(104,690),(78,616),(60,530)],[110,74,48,20]),([(230,790),(150,692),(104,628),(74,560)],[80,46,30,12]),([(60,800),(52,690),(50,600),(48,520)],[70,46,30,12])]
    G=[([(44,150),(96,96),(170,84),(236,52),(322,44),(398,18),(486,30),(560,8),(640,14)],[66,46,38,33,28,24,17,12,4]),([(38,356),(96,322),(140,330),(178,300),(214,306)],[48,30,22,16,5]),([(40,250),(-10,200),(-50,190)],[50,40,30])]
    r2=random.Random(21);T=[]
    for P,s_,g,l in(((170,84),20,.5,90),((236,52),18,-.9,80),((322,44),15,.55,76),((398,18),13,.7,84),((486,30),10,.6,60),((140,330),12,.9,52),((178,300),10,-.6,56),((96,96),18,-1.2,90)):ramo(P,g,l,s_,r2,1,T,.8,.0,5)
    A,M,Lu,Tr,Sp=tubi(R+G+T,.45,40);k=(Sp>19)*(XX<230);Lu=np.where(k>0,YY*1.0+noise(60,60,67,2)*6,Lu);M=M*np.clip((pelo(664,30,190,13,60)-YY)*Z+.5,0,1);A,n=corteccia(A,M,Lu,Tr,Sp,61,.115);bu=sm(1.12,.86,np.hypot((XX-46)/12,(YY-262)/19)+noise(9,9,68,2)*.07);A=A+7*np.exp(-((np.hypot((XX-46)/12,(YY-262)/19)-1.22)/.24)**2)-bu*9   # un buco nel tronco
    veste(S,A,M,LEG,.30,.46,.030,1,rif=.6,spes=2.6,seme=62);S.su(INK,sm(-.95,-1.5,n)*M*sm(3,12,Sp)*.72);S.luce('#8d8f66',sm(1.0,1.8,n)*M*.12)
    S.su(rampa(['#07030c','#1c0f26'],sm(250,284,YY)),bu*M);S.su(INK,np.exp(-((bu-.5)/.22)**2)*.7*M)
    # muschio basso e muffa sul tronco
    k=sm(.2,1.1,noise(26,40,63,4)+gb(60,640,120,120)*1.6-.55-1.5*gb(46,262,22,30))*M*sm(8,20,Sp);F1,F2,I,dx,dy=cellule(XX/5.2+noise(26,20,64,2)*.5,YY/4.4,69);S.su(rampa(['#141726','#33402f','#66743f','#a3ad62'],.60-.62*F1+.16*(I-.5)+.10*noise(24,20,70,3)+.20*sm(60,150,XX)),np.clip(k*1.1-.35*F1,0,.86))
    for x,y in((41.5,262),(51,261.4)):S.su('#e8cf7a',sm(3.7,2.9,np.hypot(XX-x,(YY-y)*1.45)+np.maximum(0,-(YY-y+.9))*3));S.su(INK,sm(1.7,1.0,np.hypot((XX-x-.8)*1.5,YY-y-.5)))
    muschio(S,[G[0]]+T[:0],71,9,150,1.7);muschio(S,T,72,8,62,1.2);muschio(S,[G[1]],73,9,84,1.5)
    for i,(x,y,a,b) in enumerate(((100,561,31,11),(94,530,25,9),(108,592,27,9.5),(80,470,20,7.5),(20,508,24,9),(26,540,17,6.5))):mensolina(S,x,y,a,b,81+i,1 if x>50 else -1)
    return S
def telaio(t):   # rami che entrano dall'angolo in alto a destra
    S=Strato();r=random.Random(5);R=[([(1110,30),(1040,64),(968,58),(900,88),(838,78),(790,96)],[44,30,24,17,11,3])];T=[]
    for P,s_,g,l in(((1040,64),16,2.4,80),((968,58),14,3.6,84),((900,88),10,2.3,56),((968,58),12,1.9,60)):ramo(P,g,l,s_,r,1,T,.8,.0,5)
    A,M,Lu,Tr,Sp=tubi(R+T,.45);A,n=corteccia(A,M,Lu,Tr,Sp,65,.11);veste(S,A,M,LEG,.30,.46,.03,1,spes=2.4,seme=66);S.su(INK,sm(-.95,-1.5,n)*M*sm(3,12,Sp)*.7);muschio(S,R,74,10,170,1.7);muschio(S,T,75,8,80,1.3);return S
def campana(S,x,y,R,hc,rot,seme,pal=('#1b0d2b','#43264f','#7a5470','#a7a27c','#c9f0a6','#f2ffd8')):   # cappello di fungo: campana sottile che lascia passare la luce dall'orlo
    c,s_=math.cos(rot),math.sin(rot);o=noise(R*.5,R*.4,seme,3)*R*.018;u=((XX-x)*c+(YY-y)*s_)+o;v=(-(XX-x)*s_+(YY-y)*c)+o*.6;s=np.clip((v+hc)/hc,.001,1.3)
    for _ in range(8):
        Ws=R*(np.clip(s,1e-3,1.4)**.52)*(1+.10*np.clip(s-.75,0,1)*2);f=np.arcsin(np.clip(u/Ws,-1,1));s=np.clip((v+hc)/(hc+.20*R*np.cos(f)),.001,1.4)
    lim=1+.030*np.sin(f*11+seme)+.022*np.sin(f*23+seme*2);m=np.clip((Ws-np.abs(u))*Z*.9,0,1)*np.clip((lim-s)*hc*Z,0,1)*(v>-hc-2);fo=np.cos(f*34+.6*np.sin(s*5))
    A=np.where(m>0,Ws*np.cos(f)*.9+fo*R*.018*sm(.25,.8,s)+R*.05*np.exp(-((s-lim*.965)/.05)**2),0);nx,ny,nz=normali(A);D=np.maximum(dl,1);nd=nx*(LX-XX)/D+ny*(LY-YY)/D
    l=.16+.24*nd+.10*(nz-.6)+.50*sm(.30,1.02,s)**1.6+.09*fo*sm(.35,.9,s)+.035*noise(4,4,seme+3,2)-.10*sm(.6,1,np.abs(f)/1.5708)
    S.su(rampa(pal,l),m);S.luce('#dfe39a',sm(.35,.95,nd)*m*.42*sm(.9,.2,s));S.su('#f4ffdc',np.exp(-((s-lim+.025)/.022)**2)*m*.8);S.su(INK,np.maximum(orlo(m,1.5,seme)*.92,0));return m
def gambo(S,P,W_,seme):
    A,M,Lu,Tr,Sp=tubi([(P,W_)]);n=samp(tile(1.,seme,8,80),Tr*7,Lu*.5);A=A+Sp*.07*n;veste(S,A,M,['#1a0e2c','#3b2a4a','#6b5f6e','#a5a48a','#dfe2b4'],.34,.42,.05,.7,rif=.4,spes=1.5,seme=seme);S.su(INK,sm(-1.1,-1.7,n)*M*.5);return M
def bolla(S,x,y,r,seme=1):   # bolla di sapone di palude
    d=np.hypot(XX-x,YY-y)/r;m=sm(1.0,.93,d);an=np.arctan2(YY-y,XX-x);C=rampa(['#8fe0a0','#b79fdb','#d9b27c','#8fe0a0'],.5+.5*np.sin(an*1.5+d*4+seme));S.su(C,m*(.10+.62*sm(.62,1.0,d)));S.su('#f6ffe4',m*(gb(x-r*.40,y-r*.44,r*.20,r*.13)*.95+gb(x+r*.42,y+r*.46,r*.13,r*.10)*.6));S.su(INK,np.exp(-((d-1.0)*r/.75)**2)*.62)
def riva(t):   # isolotto di fango e muschio a destra, coi funghi che fanno le bolle
    S=Strato();yb=612;o=noise(60,20,91,4);top=yb-6-46*sm(880,1010,XX)-14*sm(1000,1090,XX)+o*5;m=sm(top-1,top+2,YY)*sm(yb+5+o*2,yb+1+o*2,YY)*sm(868,884,XX+o*5)
    F1,F2,I,dx,dy=cellule(XX/7+noise(30,20,92,2)*.4,YY/5,93);A=np.sqrt(np.clip((YY-top)*22,0,3200))+np.clip(1-F1*1.3,0,1)*3.2+noise(9,6,94,3)*1.2
    # gambi e cappelli, dal fondo verso avanti
    for x,y,R,hc,al,pe,se in((1066,566,30,34,150,-.06,101),(958,580,17,21,64,-.10,102),(1010,576,38,43,122,-.07,103),(1048,584,21,25,56,.08,104),(978,592,13,16,34,-.12,105),(926,600,10,12,24,-.05,106)):
        cx,cy=x+pe*al*1.3,y-al;gambo(S,[(x,y+10),(x+pe*al*.15+3,y-al*.35),(x+pe*al*.8,y-al*.72),(cx,cy-hc*.35)],[R*.50,R*.30,R*.24,R*.22],se);S.luce('#a8f0a8',gb(cx,cy+R*.25,R*.42,R*.75)*S.A*.75);campana(S,cx,cy,R,hc,pe*1.6,se)
    bolla(S,1000,398,15,2);bolla(S,1014,385,6,4);bolla(S,1053,370,9,5)
    veste(S,A,m,['#0d0718','#1d1628','#33352f','#5a6038','#8d9650','#c6cc86'],.30,.42,.05,.9,rif=.3,spes=1.8,seme=95);S.luce('#8fe0a0',m*(gb(1010,574,46,20)+gb(960,588,26,12)+gb(1054,582,34,16))*.34)
    i=[China(q=2,seme=96+k) for k in range(2)]   # ciuffi d'erba al piede dei gambi
    for k in range(230):
        x=i[0].r.uniform(876,1090);b=yb-6-46*float(sm(880,1010,x))-14*float(sm(1000,1090,x));y=b+i[0].r.uniform(0,max(2,yb-b));l=i[0].r.uniform(5,17);d=i[0].r.gauss(0,.35);i[k%3==0].t([(x,y+2),(x+d*l*.4,y-l*.6),(x+d*l*1.1,y-l)],i[0].r.uniform(1.3,2.4),.05,.9)
    S.su('#1b1a2a',i[0].a()*.92);S.su('#7d8a4c',i[1].a()*.85);return S
LEGNO=['#0f0819','#241732','#42303f','#6a5450','#968168','#c9bd8c']
def palafitta(t):
    S=Strato();r=random.Random(77);yb=486;X0,X1=676,792
    # pali: quelli dietro piu' scuri, quelli davanti storti e bagnati
    for liv,xs in((0,(692,722,752,784)),(1,(668,702,740,776,803))):
        P=[([(x+r.gauss(0,2),404),(x+r.gauss(0,2.5),446),(x+r.gauss(0,2),yb+4+liv*3)],[6+liv*1.6,5.4+liv*1.4,6.4+liv*1.6]) for x in xs]
        if liv:P+=[([(668,414),(702,470)],[3.4,3.2]),([(740,472),(776,412)],[3.4,3.2]),([(776,470),(803,424)],[3,3])]
        A,M,Lu,Tr,Sp=tubi(P,.2);M=M*np.clip((yb-3+liv*3-YY+noise(9,6,201,2)*.6)*Z+.5,0,1);A,n=corteccia(A,M,Lu,Tr,Sp,202+liv,.10);veste(S,A,M,LEGNO,.20+.10*liv,.46,.05,.8,rif=.6,spes=1.3,seme=203,tono=-.16*sm(yb-30,yb,YY));S.su('#5f7a48',M*sm(yb-26,yb-4,YY+noise(5,5,204,2)*5)*.42)
    # pontile
    P=[([(x+r.gauss(0,1.5),408),(x+r.gauss(0,2),yb+6)],[5.4,6]) for x in(566,598,634)]+[([(598,420),(634,468)],[2.8,2.8]),([(566,410),(565,372),(572,356),(584,354)],[5.4,4.6,3.6,2.6])]
    A,M,Lu,Tr,Sp=tubi(P,.2);M=M*np.clip((yb+1-YY+noise(9,6,205,2)*.6)*Z+.5,0,1);A,n=corteccia(A,M,Lu,Tr,Sp,206,.10);veste(S,A,M,LEGNO,.32,.46,.05,.9,rif=.6,spes=1.3,seme=207,tono=-.16*sm(yb-30,yb,YY));S.su('#5f7a48',M*sm(yb-24,yb-4,YY+noise(5,5,204,2)*5)*.42)
    def leg(L,seme,pal=LEGNO,base=.34,tono=.16,spes=1.4,gr=.35):
        A,M,I,Lu,Tr=assi(L,seme);n=samp(tile(1.1,seme+30,6,90),Tr*16+I*700,Lu*1.5);A=A+gr*np.where(M>0,n,0);veste(S,A,M,pal,base,.42,.09,.8,tono=(I-.5)*tono,rif=.35,spes=spes,seme=seme+31);S.su(INK,sm(-1.0,-1.8,n)*M*.55);return M
    # parete: tavole verticali, storte, di altezze diverse; le fessure lasciano passare luce
    L=[];x=X0
    while x<X1:la=r.uniform(8,12.5);L.append((x+la/2+r.gauss(0,.9)-2,336+r.uniform(-2,2),x+la/2+r.gauss(0,.9),405+r.uniform(-1.5,2.5),la+.6,1));x+=la
    ch=S.A.copy();S.su('#1a0f22',sm(X0-1,X0+1,XX)*sm(X1+1,X1-1,XX)*sm(330,334,YY)*sm(406,404,YY));leg(L,211,base=.30)
    leg([(X0-2,386,X1-6,389,5,2.4),(X0+30,344,X1,342,4.5,2.4)],213,base=.32)
    # porta socchiusa e finestra: dentro c'e' una lampada
    por=sm(757,758,XX)*sm(778,777,XX)*sm(351,352.5,YY)*sm(405,403,YY);S.su(rampa(['#3a1a12','#a8501c','#f0a23c','#ffdf8a'],.62+.4*sm(405,352,YY)*sm(757,766,XX)-.3*sm(384,404,YY)),por);leg([(764.5,352,763.5,404,13,2)],215,base=.24)
    leg([(755,349,756,406,4,3),(780,349,779.5,406,4,3),(753,349.5,782,350.5,4.6,3.3)],216,base=.36)
    fx,fy=712,364;q=np.maximum(np.abs(XX-fx-.03*(YY-fy))/13.5,np.abs(YY-fy+.05*(XX-fx))/11.5)+noise(8,8,217,2)*.015;S.su(rampa(['#8a3c16','#d9822a','#ffc65a','#fff0b0'],.72-.5*np.hypot((XX-fx+3)/20,(YY-fy-2)/16)+.06*noise(6,6,218,2)),sm(1.02,.97,q))
    S.su('#38160f',sm(1.02,.97,q)*np.maximum(gb(719,369,4.2,5),gb(719,361.5,2.7,3.0)) *1.6)   # qualcuno, dentro, di spalle
    leg([(fx-15,fy-12,fx-14,fy+13,3.4,3),(fx+14.5,fy-13,fx+15,fy+12,3.4,3),(fx-17,fy-12.5,fx+17,fy-13.5,4,3.2),(fx-18,fy+13.5,fx+18,fy+12.6,4.6,3.4),(fx-.5,fy-12,fx,fy+12,2,2.6),(fx-14,fy+.6,fx+14,fy-.4,2,2.8)],219,base=.38,spes=1.1)
    # tetto di lamiere arrugginite, stese una sull'altra
    L=[];k=0
    for f,(gy,gb_) in enumerate(((320,352),(300,332))):
        x=660-f*0;k_=f
        while x<808-f*6:la=r.uniform(17,24);c=(x-734)/74;L.append((734+(x+la/2-734)*(.80-.10*f)+r.gauss(0,.8),gy+abs(c)*3+r.uniform(-1.5,1.5)-0,734+(x+la/2-734)*(1.02-.10*f)+r.gauss(0,.8),gb_+3*abs(c)+r.uniform(-1.5,3),la*(1-.06*f)+1.5,2+f));x+=la
    A,M,I,Lu,Tr=assi(L,221);on=np.cos(Tr*2.1)*.55;ru=noise(9,16,222,4)+(I-.5)*1.6;veste(S,A+on,M,['#0f0a1c','#262238','#46465a','#6f7476','#a5a98c','#dcdfa4'],.34,.46,.09,1,tono=(I-.5)*.10,rif=.1,spes=1.6,seme=223);S.su(rampa(['#1f0f1c','#5a2c1e','#96522a','#c98a4a'],.44+.26*on+.12*noise(4,4,224,2)),sm(.35,1.2,ru)*M*.80)
    leg([(672,301,796,297,6,6)],225,base=.42)
    # comignolo col gomito
    A,M,Lu,Tr,Sp=tubi([([(774,308),(774,282),(777,275),(786,273)],[8.4,8.4,8.6,8.8])]);A=A+np.where(M>0,.9*np.exp(-((np.mod(Lu,11)-5.5)/.9)**2),0);veste(S,A,M,['#120b1c','#2c2336','#514a56','#85806f','#c5c492'],.32,.5,.05,.9,spes=1.4,seme=226);S.su('#0c0612',sm(1.1,.8,np.hypot((XX-787)/1.7,(YY-273)/3.7)))
    # piano del pontile
    L=[(556,407.5,816,405.5,6,4)];x=558
    while x<812:la=r.uniform(6.5,10);L.append((x+la/2,401.5+r.uniform(-.8,.8)-(x-556)*.006,x+la/2,406.5-(x-556)*.006,la-.5,4.4));x+=la
    leg(L,227,base=.40,tono=.22,gr=.2)
    # scaletta, cime, panni stesi
    leg([(640,404,637,478,3,5),(652,404,651,478,3,5)]+[(638,414+i*11,652,413.5+i*11,2.6,5.5) for i in range(6)],229,base=.36,spes=1.2)
    i=China(q=3,seme=9);i.t([(584,355),(584,364)],1.2,0,0);i.t([(572,357),(610,372),(646,370),(677,350)],1.0,.05,.05);i.t([(566,412),(556,440),(548,470)],1.3,.05,.05);S.su(INK,i.a()*.95)
    for x,y,l,c in((607,370.5,15,'#8d8b6c'),(620,372.5,16,'#7a4f78'),(640,371.5,14,'#a3603a')):   # calzini spaiati
        d=China(q=3,seme=int(x));d.poli([(x-2.8,y),(x+2.8,y),(x+2.6,y+l*.62),(x+7.4,y+l*.78),(x+7.2,y+l),(x+1,y+l*1.02),(x-2.9,y+l*.8)],liscia=True);m=d.a();veste(S,sfoca(m,1.4)*4,m,[mixc('#120a1c',c,.25),mixc('#120a1c',c,.7),c,mixc(c,'#e9e6b0',.55)],.42,.4,.1,1,spes=1.1,seme=int(x));S.su(mixc(c,'#1a1024',.55),m*sm(1.2,.4,np.abs(YY-y-2.6)))
    # lanterna in cima al palo
    S.luce('#ff9a3a',gb(584,371,30)*.0);S.su('#ffdc8a',sm(1.05,.9,np.hypot((XX-584)/4.2,(YY-371)/5.6)));leg([(579,365.4,589,365.4,3,3),(579.6,377.4,588.6,377.4,2.8,3),(580.4,366,580.2,377,1.2,3),(587.8,366,588,377,1.2,3)],231,base=.36,spes=.9,gr=.1)
    return S
def barca(t):   # la barchetta legata al pontile
    S=Strato();xa,xb,yb=500,566,489;k=np.clip((XX-xa)/(xb-xa),0,1);or_=yb-13+7*np.sin(k*np.pi)-3.5*(1-k)**3-2*k**4+noise(20,20,241,2)*.3;ch=yb+1.5*np.sin(k*np.pi);la=np.sqrt(np.clip(1-((k-.5)/.5)**8,0,1))
    m=np.clip((YY-or_)*Z+.5,0,1)*np.clip((ch+1-YY)*Z+.5,0,1)*(XX>xa+1.5-(YY-or_)*-.45)*(XX<xb-1-(YY-or_)*.30);v=np.clip((YY-or_)/np.maximum(ch-or_,1),0,1);A=np.where(m>0,np.sqrt(np.clip(1-(v-.15)**2,0,1))*5+.8*np.exp(-((np.mod(v*3,1)-.5)/.12)**2)*-1,0)
    dn=np.clip((or_+.5-YY)*Z,0,1)*np.clip((YY-or_+3.6*la)*Z,0,1)*(k>.05)*(k<.95);S.su('#1a0f20',dn);veste(S,A,m,LEGNO,.34,.4,.1,.9,rif=.6,spes=1.4,seme=242);S.su('#7a4a86',m*sm(.0,.1,v)*sm(.34,.26,v)*.6)
    i=China(q=3,seme=3);i.t([(xa+2,yb-17),(xa+18,yb-10.5),(xa+34,yb-7),(xb-14,yb-9.5),(xb-1,yb-15)],2.2,.1,.1);S.su('#b3a878',i.a()*.8);i=China(q=3,seme=4);i.t([(520,yb-6),(540,yb-19),(556,yb-28)],[2.6,1.6,1.4],.1,.1);S.su('#8a7356',i.a());return S
def lenticchia(t,seme=5):   # tappeto di foglioline sull'acqua, piu' grandi vicino
    S=Strato();p=np.clip((YY-HZ)/(H-HZ),0,1);l=2.6+9.5*p;U=(XX-540)/l+300;V=(H-HZ)/9.5*np.log(l/2.6)/.46+40;j=noise(40,16,seme,2)*.25;F1,F2,I,dx,dy=cellule(U+j,V+j,seme)
    z=noise(170,38,seme+1,4)*.42;zona=1.25*gb(60,708,200,34)+1.2*gb(1040,650,170,24)+1.15*gb(1020,1015,190,56)+1.15*gb(50,1100,180,56)+.95*gb(470,566,120,14)+.95*gb(880,528,90,10)+.9*gb(640,840,130,20)+.85*gb(620,1190,170,34)+.8*gb(240,520,70,7)-1.5*gb(706,560,150,62)-1.2*gb(720,452,220,34)-.7*gb(LX,760,70,120);d=zona+z-.62
    m=(d+.30*(I-.5)>.0)*sm(.0,.02,p);r=.36+.13*np.mod(I*7.3,1);f=sm(r+.10,r-.02,F1)*m;lu=.40+.34*(-dx*.45-dy*.8)/np.maximum(r,.1)+.34*(I-.5)-.14*sm(.4,1.2,p)+.28*np.exp(-((XX-LX)/190)**2)
    S.su('#0f0920',sfoca((m*1.),1.2)*.72);S.su(INK,sm(r+.24,r+.06,F1)*m*.9);S.su(rampa(['#1a2430','#33483a','#5b7440','#93a552','#d3d98c'],lu),f);S.su('#0f1a22',f*np.exp(-(dx/.05)**2)*(dy>0)*.35);return S
def tife(t):   # canne e tife ai due lati
    S=Strato();r=random.Random(31);b=[China(q=2,seme=40+i) for i in range(3)];pan=[]
    def cespo(cx,cy,n,al,la):
        for k in range(n):
            x=cx+max(-1.7,min(1.7,r.gauss(0,1)))*la;y=cy+12;l=al*r.uniform(.45,1.05);d=r.gauss(0,.16)+(x-cx)/la*.10;pi=r.random()<.55;q=l*r.uniform(.1,.3)*(1 if d>0 else -1);P=[(x,y),(x+d*l*.4,y-l*.45),(x+d*l*.95,y-l*.88),(x+d*l*1.25+(q if pi else 0),y-l*(.86 if pi else 1.08))];b[r.choice((0,0,1,1,2))].t(P,[r.uniform(4.5,7.5),r.uniform(4,6),2.2,.6],.03,.6,mn=.1)
        
    cespo(1052,822,34,150,24);cespo(1006,822,9,96,15);cespo(18,886,28,136,22);cespo(62,886,9,84,14);pan=[(1004,834,996,752),(1022,834,1026,706),(1046,834,1046,716),(1062,834,1070,668),(14,898,10,772),(36,898,40,790),(66,898,74,822)]
    st=China(q=2,seme=47);[st.t([(x,y),(x*.5+u*.5+2,y*.5+v*.5),(u,v-13)],[3.6,3,1.4],.02,.3) for x,y,u,v in pan]
    tg=np.clip((np.where(XX<500,887,823)+noise(9,6,55,3)*1.6+3*np.cos((XX-np.where(XX<500,30,1040))/40)-YY)*Z+.5,0,1);buio=lambda:S.su('#160d2c',np.clip(S.A,0,1)*sm(np.where(XX<500,846,782),np.where(XX<500,888,824),YY)*.55);m=b[0].a()*tg;S.su('#151026',m);S.su(INK,orlo(m,1.2,48)*.6*tg);S.su('#4b5a40',st.a()*tg);m=b[1].a()*tg;S.su(INK,orlo(m,1.6,49)*.85*tg);S.su(rampa(['#1b1c30','#3f4e3c','#6f7f48'],.5+.25*noise(9,30,50,2)),m);m=b[2].a()*tg;S.su(INK,orlo(m,1.6,51)*.85*tg);S.su(rampa(['#4f6240','#8d9c55','#d6da94'],.5+.25*noise(7,22,52,2)),m);q=S.A.copy();buio();S.A=q
    A,M,Lu,Tr,Sp=tubi([([(u+(x-u)*.02,v+30),(u+(x-u)*.01,v+14),(u,v)],[8.5,11,8]) for x,y,u,v in pan]);A=A+np.where(M>0,noise(1.6,1.6,53,2)*.35,0);veste(S,A,M,['#150a1c','#3a2028','#6a3d30','#9c6a42','#d8b878'],.36,.5,.05,1,spes=1.7,seme=54);return S
PIEDI=[(x,488,4.5) for x in(566,598,634,644,668,702,740,776,803)]+[(533,491,34),(30,678,176),(996,616,122),(24,888,62),(1046,824,52),(1006,824,30)]
def anelli(t):   # l'acqua che si increspa attorno a cio' che ci entra
    a,b=China(q=2,seme=60),China(q=2,seme=61);r=random.Random(62)
    for x,y,R_ in PIEDI:
        for k in range(3 if R_<10 else 9):
            q=R_+ (2.2+R_*.05)*(k+.6)*r.uniform(.9,1.2);e=q*(.20 if R_>60 else .26);g0=r.uniform(-.1,2.2 if R_>10 else .5);g1=g0+(r.uniform(.4,1.1) if R_>10 else r.uniform(1.3,2.5));P=[(x+math.cos(u)*q,y+math.sin(u)*e) for u in np.linspace(g0,min(g1,3.2),9)]
            sp=min(1.5,.7+R_*.012)*(1-.13*k)*r.uniform(.6,1.1);a.t(P,sp,.35,.35,mn=.05);b.t([(u,v+sp*1.25) for u,v in P],sp*.9,.35,.35,mn=.05)
    t.su('#a99bd0',a.a()*.34);t.su('#12071f',b.a()*.62)
def finale(t):
    r=np.random.default_rng(99);g=r.standard_normal((h,w)).astype(np.float32);b=sum(np.roll(np.roll(g,i,0),-i*2//3,1) for i in range(-7,8));b=sfoca(b,.6);b/=b.std();pig=noise(24,24,77,3)
    t.C=t.C*(1+.007*b+.028*pig)[...,None];v=np.hypot((XX-540)/760,(YY-520)/860);t.C=t.C*(1-.46*sm(.55,1.25,v))[...,None]+esa('#0d0518')*(.10*sm(.55,1.25,v))[...,None]
def sfondo():
    t=Tela();cielo(t);senza=t.C.copy();luna(t)
    def quinte(t):
        bosco(t,3,HZ-4,(60,150),'#4e5468','#74806f',34,7,.75,14,41);nebbia(t,HZ-22,26,'#93a386',.62,51)
        bosco(t,4,HZ-1,(140,280),'#2c2844','#4c5a62',80,15,.7,26,42);nebbia(t,HZ-10,24,'#8b9c80',.55,52)
    quinte(t);t2=Tela();t2.C=senza;t2.luce('#c3cf78',np.exp(-(np.maximum(dl-LR,0)/110)**.9)*.34);quinte(t2);return t,t2.C
PEZZI=dict(vecchio=vecchio,telaio=telaio,riva=riva,palafitta=palafitta,barca=barca,lenticchia=lenticchia,tife=tife)
LUCI=((60,384,1.5),(196,392,1.1),(318,402,.9),(470,378,1.2),(508,404,.8),(616,330,.9),(862,386,1.3),(910,342,.9),(842,300,.8),(250,470,1.2),(452,520,1.5),(640,566,1.3),(836,470,1.1),(296,622,1.7),(780,640,1.6))
def fai(n):
    if n=='sfondo':t,r=sfondo();np.savez('pal/sfondo.npz',C=t.C,R=r)
    else:S=PEZZI[n](None);np.savez('pal/'+n+'.npz',C=S.C,A=S.A)
if __name__=='__main__':   # python3 palude.py -> fin/palude.png; con dei nomi rifa' solo quei pezzi
    import os;from multiprocessing import Pool
    os.makedirs('pal',exist_ok=True);os.makedirs('fin',exist_ok=True)
    with Pool(4) as p:p.map(fai,sys.argv[1:] or ['vecchio','palafitta','sfondo','riva','tife','telaio','lenticchia','barca'],1)
    d=np.load('pal/sfondo.npz');t=Tela();t.C=d['C'];P={}
    for n in PEZZI:q=np.load(f'pal/{n}.npz');P[n]=Strato();P[n].C=q['C'];P[n].A=q['A']
    acqua(t,[(24,676,1.1,46),(990,614,.9,36),(735,489,.7,24),(1040,822,.8,40),(30,886,.8,42)],rifl=d['R'])
    nebbia(t,HZ+8,16,'#97a688',.5,53,200)
    for n,yb,o in(('palafitta',488,.8),('barca',490,.8),('riva',614,.75),('vecchio',676,.7),('tife',823,.6)):riflesso(t,P[n],yb,o)
    p=t.p   # la lampada della palafitta si allunga sull'acqua
    for x,la,f in((712,13,.95),(771,7,.7),(584,6,.7)):t.luce('#ff9d3c',np.exp(-((XX-x-t.F*(3+22*p))/(la+34*p))**2)*sm(490,497,YY)*np.exp(-(YY-492)/62)*sm(-.5,.5,t.F+.35)*f)
    anelli(t);t.su('#97a688',np.exp(-((YY-HZ-60)/60)**2)*sm(.4,1.8,noise(240,18,54,3))*.22)
    t.su(P['lenticchia'].C,P['lenticchia'].A*.96)
    t.luce('#b9bd8a',np.exp(-(((XX-790)-(273-YY)*.35-(4+(273-YY)*.10)*np.sin(YY*.085+1))/(5+(273-YY)*.16))**2)*sm(274,262,YY)*sm(168,250,YY)*np.clip(.5+.5*noise(16,22,57,3),0,1)*.42)
    for n in('telaio','palafitta','barca'):t.su(P[n].C,P[n].A)
    for x,y,r_,f in((712,364,46,.40),(768,378,30,.30),(584,371,34,.55)):t.luce('#ff9434',np.exp(-np.hypot(XX-x,YY-y)/r_*1.5)*f)
    t.su('#97a688',np.exp(-((YY-484-noise(90,20,58,2)*3)/9)**2)*sm(.0,1.5,noise(120,12,55,3)+.5)*sm(470,560,XX)*sm(900,820,XX)*.42)
    for n in('riva','vecchio','tife'):t.su(P[n].C,P[n].A)
    t.luce('#8fe0a0',gb(1000,470,120,90)*.13+gb(1060,440,70,80)*.10)
    for x,y,r_ in LUCI:e=np.hypot(XX-x,YY-y);t.luce('#d9e86a',np.exp(-e/(5.5*r_))*.55);t.luce('#fbffd0',sm(1.7*r_,.8*r_,e))
    finale(t);Image.fromarray((np.clip(t.C,0,1)*255).round().astype('uint8')).save('fin/palude.png')
