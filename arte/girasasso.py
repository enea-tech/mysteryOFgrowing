# Il Girasasso (Luna Storta): ha seguito il Sole tutta la vita girando sempre dalla stessa parte. Il collo di pietra si e' attorcigliato come uno straccio,
# e a ogni giro il macinacaffe' in cui e' piantato se ne mangia un pezzo. Nel cassetto c'e' lui, in polvere. python3 girasasso.py -> strati/girasasso.svg
import sys
from crateria import *
import luna_pezzi,muschio
nero=muschio.nero;TOPO=muschio.TOPO;OTTONE=muschio.OTTONE
OCRA=('#f8dc8c','#bf8834','#321a20');SEME_=('#a89890','#40303c','#0c0812');LATTA=('#b4ccba','#527a72','#13242c');LEGNO=('#cda27a','#744a38','#1f1019')
CX0,CY0,RD=600.,362.,200.   # il disco del fiore, con la faccia dentro
XD,YD=XX-CX0,YY-CY0;RR=np.hypot(XD,YD/1.03)/RD;EF=np.hypot((XX-601)/156,(YY-376)/190)   # EF<1: faccia; oltre: semi
# ═══ I PETALI: lame di pietra ocra, tutte piegate dalla parte in cui gira
LUN=((306,332),(270,300));LAR=((84,100),(66,82));CUR=.30;ELL=1.01;KH=1.;ROTTI=((0,4),(1,9));CREPATI=((0,1),(0,8),(1,3),(1,11));TINTA=[OCRA,OCRA];FINE=0;XP,YP=XX,YY   # le fasi di crescita cambiano queste
def petalo(i,strato):
    n=(15,13)[strato];R=random.Random(500+i*7+strato*131);a=2*math.pi*(i+.5*strato+R.uniform(-.16,.16))/n-math.pi/2;L=(R.uniform(*LUN[0]),R.uniform(*LUN[1]))[strato];W=(R.uniform(*LAR[0]),R.uniform(*LAR[1]))[strato];rotto=(strato,i) in ROTTI
    if rotto:L=L*.80
    v=CUR+R.uniform(-.06,.08);f=lambda r,g:(CX0+r*math.cos(a+g),CY0+r*ELL*math.sin(a+g));C_=[f(150,-.10),f(150+(L-150)*.40,.02),f(150+(L-150)*.74,v*.50),f(L,v)];Q_=cr(C_,False,12);w=lambda t:W*(.52+.62*math.sin(math.pi*min(1,t*1.02+.10))**.9)*(1-t**4) if not rotto else W*(.62+.52*math.sin(math.pi*min(1,t*.8+.10)))
    A,B=[],[]
    for k in range(15):   # orlo a schegge
        t=k/14*(.985 if not rotto else 1);p,q=at(Q_,max(0,t-.01)),at(Q_,min(1,t+.01));dx,dy=q[0]-p[0],q[1]-p[1];l=math.hypot(dx,dy);nx,ny=-dy/l,dx/l;p=at(Q_,t);z=w(t)/2;j=min(1,max(0,z-2)/FINE) if FINE else 1
        A.append((p[0]+nx*(z+R.uniform(-8,2)*j*(k%2)),p[1]+ny*(z+R.uniform(-8,2)*j*(k%2))));B.append((p[0]-nx*(z+R.uniform(-8,2)*j*((k+1)%2)),p[1]-ny*(z+R.uniform(-8,2)*j*((k+1)%2))))
    if rotto:   # troncato di netto, coi denti della rottura
        a0,b0=A[-1],B[-1];T_=[(a0[0]+(b0[0]-a0[0])*k/6+math.cos(a+v)*R.uniform(-16,14),a0[1]+(b0[1]-a0[1])*k/6+math.sin(a+v)*R.uniform(-16,14)) for k in range(1,6)]
    else:T_=[]
    P=A+T_+B[::-1];return P,Q_,w,a,rotto
def petali(strato,quali):
    s=''
    for i in quali:
        P,Q_,w,a,rotto=petalo(i,strato);m=masc(P);sg,d,t,z=lin(Q_,64,liscia=False);H=np.full((N,N),0.,np.float32);u=np.zeros((N,N),np.float32);T=np.zeros((N,N),np.float32);ww=np.interp(t,np.linspace(0,1,40),[max(6,w(g)/2) for g in np.linspace(0,1,40)]);u[sg]=np.clip(d/ww,0,1.3)*z;T[sg]=t
        sd=600+i*9+strato*200;H=(1-np.abs(u))*(26-4*strato)-np.abs(rm_(17,sd))*7-np.abs(rm_(9,sd+1))*2.6+rm_(3.2,sd+2)*1.3-7*np.exp(-(u/.09)**2)*sm(1.,.6,T);H=H*KH
        # la rottura si vede di taglio
        sp=np.clip(np.roll(np.roll(m,5,1),7,0),0,1);s+=posa(luci(rm_(5,sd+3)*4,fondi(OSSO_,SASSO,.55),base=.26,forza=.5,seme=sd),sp,4.6,sd,(8,12,10,.42))
        k_=np.clip(.02+.26*rm_(30,sd+4)+.40*sm(.62,1.,T)+.10*(1-strato),0,1);p=fondi(TINTA[strato],SASSO,k_);p=fondi(p,('#f0a458','#a04622','#30101a'),np.clip(sm(.42,.0,T)*.55+.25*rm_(18,sd+5)*sm(.8,.3,T),0,.7));C=luci(H,p,base=(.28,.35)[strato],forza=.62,cavo=.05,seme=sd+6,viola=.24,bagno=.08,luc=18);C=C*(1-(.60*sm(.34,.10,T)+.22*sm(560,860,XP+.4*YP-200)*1)[...,None]*(1-.2*esa('#5a4ab0')));s+=posa(C,m,(5.8,5.8)[strato],sd+7,(3,6,6,.5))
        R=random.Random(sd);s+=brush([at(Q_,g) for g in(.10,.35,.6,.86 if not rotto else .95)],4,.1,.7,INK,.9)
        for v in(1,-1):   # le nervature del petalo, e il tratteggio nel lato in ombra
            for q in(.34,.62):
                g0,g1=.12+R.uniform(0,.1),R.uniform(.55,.8);pt=[]
                for g in np.linspace(g0,g1,5):p1,p2=at(Q_,max(0,g-.01)),at(Q_,min(1,g+.01));l=math.hypot(p2[0]-p1[0],p2[1]-p1[1]);c_=at(Q_,g);z=w(g)/2*q*v;pt.append((c_[0]-(p2[1]-p1[1])/l*z,c_[1]+(p2[0]-p1[0])/l*z))
                s+=brush(pt,R.uniform(1.8,3),.1,.7,INK,.72)
            for k in range(11):
                g=.24+k*.062;p1,p2=at(Q_,max(0,g-.01)),at(Q_,min(1,g+.01));l=math.hypot(p2[0]-p1[0],p2[1]-p1[1]);nx,ny=-(p2[1]-p1[1])/l*v,(p2[0]-p1[0])/l*v
                if nx*LU[0]+ny*LU[1]>-.05:continue
                c_=at(Q_,g);z=w(g)/2;e=R.uniform(.30,.62);s+=brush([(c_[0]+nx*z*.97,c_[1]+ny*z*.97),(c_[0]+nx*z*(1-e*.5)+(p2[0]-p1[0])/l*4,c_[1]+ny*z*(1-e*.5)+(p2[1]-p1[1])/l*4),(c_[0]+nx*z*(1-e)+(p2[0]-p1[0])/l*9,c_[1]+ny*z*(1-e)+(p2[1]-p1[1])/l*9)],3.2,.03,.9,INK,.9)
        if (strato,i) in CREPATI:   # crepa
            g=.5;c_=at(Q_,g);b=at(Q_,g+.02);l=math.hypot(b[0]-c_[0],b[1]-c_[1]);nx,ny=-(b[1]-c_[1])/l,(b[0]-c_[0])/l;z=w(g)/2;P_=[(c_[0]+nx*z*q+ny*o,c_[1]+ny*z*q-nx*o) for q,o in((1,0),(.62,5),(.30,2),(-.05,8),(-.38,7))];s+=''.join(brush([P_[j],P_[j+1]],4.6-.7*j,.1,.1) for j in range(4))
    return s
# ═══ IL COLLO, strizzato
COL=[(606,470),(604,556),(588,632),(610,712),(604,790),(600,872)]
CW=lambda t:float(np.interp(t,[0,.14,.27,.40,.54,.68,.84,1],[204,212,176,130,106,112,146,200]))
_c=None
CAPI,GIRI=5,46.   # trefoli, e quanto e' stretta la torsione
TMIN=.25;TIN,VT=1.15,(.20,.36)
def collo():
    global _c
    if _c is None:
        H,M,T,S=tubo_h(COL,CW,.86,26);k=(M>.01).astype(np.float32);T=np.where(k>0,sfoca(T*k,5)/np.maximum(sfoca(k,5),1e-3),T);v=sm(*VT,T);tr=np.sqrt(np.abs(np.cos((CAPI*np.sign(S)*1.5708+GIRI*T**1.15)/2)));lim=1-.17*v*(1-tr);u=np.abs(S);H=np.where(M>0,H*np.sqrt(np.clip(1-(u/lim)**2,0,1))/np.sqrt(np.clip(1-u*u,1e-3,1)),H);M=np.minimum(M,np.clip((lim-u)*60+.5,0,1));_c=(H,M,T,np.clip(S/lim,-1,1))
    return _c
def fase(T,S):return CAPI*np.arcsin(np.clip(S,-.999,.999))+GIRI*(T**1.15)*1.0
OC2=((534,342),(668,334))
PIEG=(([(566,452),(536,474),(512,510),(520,556)],7),([(640,446),(672,466),(698,508),(690,560)],7),([(486,372),(506,388),(536,392),(570,382)],5),([(494,390),(518,406),(550,404)],4.2),([(632,374),(664,384),(696,380),(716,362)],5),([(650,398),(684,400),(708,384)],4.2),([(500,286),(546,272),(590,280)],5),([(612,276),(656,266),(704,276)],5),([(520,258),(566,244),(604,250),(650,240),(688,248)],4.6),([(546,228),(600,220),(652,222)],4),([(584,298),(592,316),(586,334)],5),([(616,296),(610,314),(618,332)],5),([(464,338),(474,350),(466,364)],4),([(734,330),(725,343),(734,356)],4),([(556,428),(550,446),(561,461),(577,459)],5),([(660,426),(666,444),(656,460),(641,458)],5),([(562,562),(588,572),(618,572),(640,564)],4.6),([(512,520),(500,540),(508,566)],4.4))
BUC2=[(478,430,8),(490,470,6),(714,424,9),(722,468,6),(560,214,7),(640,206,9),(566,520,5),(706,300,5),(498,308,6)]
SPACCO=(([(640,196),(628,218),(640,238),(622,262),(632,286)],5),([(640,238),(660,246)],3.2),([(482,398),(500,420),(492,446),(510,462)],4.6),([(500,420),(518,424)],3))
SE=[]
def semi():
    if SE:return SE
    R=random.Random(77)
    for n in range(20,340):
        r=11.4*math.sqrt(n);g=n*2.399963+.4
        if r>RD-6:break
        x,y=CX0+r*math.cos(g),CY0+r*1.03*math.sin(g);e=math.hypot((x-601)/156,(y-376)/190)+.03*math.sin(g*7)
        if e<1.03 or (y>500 and abs(x-604)<118):continue
        SE.append((x,y,g,min(1.,.62+.9*(e-1.0)),R.random()))
    return SE
def viso(H):
    # la faccia
    bozza(H,532,300,62,16,24,8,2.4);bozza(H,670,294,62,16,24,-8,2.4);bozza(H,601,304,24,22,10)
    for x,y in OC2:bozza(H,x,y,60,37,-40,0,2.6)
    bozza(H,496,424,42,30,24,-24);bozza(H,706,418,42,30,24,24);bozza(H,520,506,32,40,-14,12);bozza(H,688,504,32,40,-14,-12)
    Hq,mq,tq,uq=tubo_h([(600,300),(592,346),(606,396),(608,448)],lambda t:42+50*min(1,t*1.35),1.);H+=np.where(mq>.01,np.clip(1-uq*uq,0,1)**1.6*(26+24*np.clip(tq*1.3,0,1))*sm(0,.26,tq)*sm(.98,.74,tq),0)
    bozza(H,608,438,37,27,40,0,2.4);bozza(H,570,442,17,16,24,0,2.4);bozza(H,646,440,17,16,24,0,2.4);bozza(H,604,512,84,38,14,6,3.);bozza(H,604,572,56,22,20,0,2.4)
    for q,w in PIEG:solco(H,q,w,18 if w>6 else 12,(9 if w>6 else 0 if w==4 else 5)*(1 if q[0][0]<604 else -1),.15,.25)
    for q,w in SPACCO:solco(H,q,w,18,3,.03,.6)
    for x,y,a in BUC2:q=np.hypot((XX-x)/a,(YY-y)/(a*.8));H+=-a*.85*np.clip(1-q**2.4,0,1)+a*.36*np.exp(-((q-1.14)/.2)**2)
_f=None
def forma():
    global _f
    if _f is not None:return _f
    Hn,mn,T,S=collo();orlo=1+.012*np.sin(np.arctan2(YD,XD)*23)+.010*np.sin(np.arctan2(YD,XD)*41+1);md=np.clip((orlo-RR)*RD+.5,0,1);m=np.maximum(md,mn);Hd=np.where(RR<orlo,84*np.sqrt(np.clip(1-(RR/orlo)**2*.93,0,1)),-1e3).astype(np.float32);v=sm(.20,.36,T)
    tw=fase(T,S);tre=np.sqrt(np.abs(np.cos(tw/2))+1e-4);Hc=np.where(mn>0,Hn+v*(tre*38-22)*(1-.35*np.abs(S)),-1e3);H=somma(Hd,Hc,16);H+=(rm_(26,700)*3+rm_(9,701)*1.7+rm_(3.2,702)*1.1)*m
    se=sm(1.0,1.03,EF+.022*rm_(14,703)+.012*rm_(5,704))*(1-mn*sm(490,520,YY));H-=13*se;H+=5*np.exp(-((EF-.975)/.03)**2)*(1-mn*sm(500,540,YY))
    for x,y,g,k,q in semi():
        a=int(18*k)+3;w=np.s_[int(y)-a:int(y)+a,int(x)-a:int(x)+a];X,Y=XX[w]-x,YY[w]-y;u,z=(X*math.cos(g)+Y*math.sin(g))/(13.6*k),(-X*math.sin(g)+Y*math.cos(g))/(8.6*k);e=u*u+z*z+.25*u*z*z
        H[w]+=np.where(e<1,(np.clip(1-e,0,1)**.62*11.5*k if q>.12 else -15*np.clip(1-e,0,1)**.8),0)
    viso(H)
    _f=(riempi(H,m),m,mn,T,S,se,tw);return _f
def testa():
    H,m,mn,T,S,se,tw=forma();p=fondi(SASSO,OLIVA,np.clip(.30+.42*rm_(54,705)+.25*sm(380,520,YY)+.2*sm(700,560,XX),0,1))
    p=fondi(p,CARNE,np.clip(.70*np.exp(-((XX-608)/46)**2-((YY-440)/32)**2)+.50*sum(np.exp(-((XX-x)/66)**2-((YY-y-8)/40)**2) for x,y in OC2)+.45*np.exp(-((XX-604)/90)**2-((YY-512)/30)**2)+.35*np.exp(-((XX-600)/90)**2-((YY-240)/30)**2),0,.70))
    p=fondi(p,('#94786a','#463038','#120a14'),np.clip(se*.95,0,1));Sm=np.zeros((N,N),np.float32);Cr=np.zeros((N,N),np.float32)
    for x,y,g,k,q in semi():
        a=int(18*k)+3;w=np.s_[int(y)-a:int(y)+a,int(x)-a:int(x)+a];X,Y=XX[w]-x,YY[w]-y;u,z=(X*math.cos(g)+Y*math.sin(g))/(13.6*k),(-X*math.sin(g)+Y*math.cos(g))/(8.6*k);e=u*u+z*z+.25*u*z*z;Sm[w]=np.maximum(Sm[w],np.clip((1-e)*6,0,1));Cr[w]=np.maximum(Cr[w],np.clip((1-e)*3,0,1)*(np.exp(-((np.abs(z)-.46)/.15)**2)+.55*np.exp(-(z/.10)**2)) if q>.12 else 0)
    p=fondi(p,SEME_,Sm);p=fondi(p,('#f0dcb0','#a8885c','#3a2424'),Cr*.8)
    C=luci(H,p,base=.31,forza=.67,cavo=.036,seme=706,viola=.26,bagno=.10+.16*Sm,luc=18)
    bu=.55*sm(.24,.40,T)*mn*np.clip(1-np.sqrt(np.abs(np.cos(tw/2))+1e-4)*1.25,0,1)+.42*sum(np.exp(-(((XX-x)/66)**2+((YY-y+18)/30)**2)**1.3) for x,y in OC2)+.34*sm(690,800,XX+rm_(20,707)*8)*(YY<560)+.30*np.exp(-((XX-514)/34)**2-((YY-512)/46)**2)+.32*np.exp(-((XX-694)/36)**2-((YY-512)/46)**2)+.34*np.exp(-((XX-606)/90)**2-((YY-466)/12)**2)+.62*np.exp(-((YY-606)/34)**2)*mn+.30*sm(.2,.9,S)*mn*sm(570,600,YY)+.62*sm(800,866,YY)
    C=C*(1-np.clip(bu,0,.80)[...,None]*(1-.25*esa('#5a4ab0')));return posa(C,m,9,708,(12,20,18,.65))
def segni():R=random.Random(3);return clip([(300,100),(900,100),(900,900),(300,900)],china_viso()+china_torsione(R)+china_disco(R))
def china_viso():
    s=''
    for q,w in PIEG:s+=brush(q,w,.2,.45,INK,.95)
    for q,w in SPACCO:
        for i in range(len(q)-1):s+=brush([q[i],((q[i][0]+q[i+1][0])/2,(q[i][1]+q[i+1][1])/2),q[i+1]],w*(1-.5*i/len(q)),.10,.10)
    s+=shape([(576,450),(586,441),(600,446),(596,457),(584,459)],'#0c050c')+shape([(620,446),(633,439),(645,447),(636,457),(624,456)],'#0c050c')+brush([(592,460),(609,467),(627,459)],4.6,.2,.2)+brush([(602,472),(600,482)],3.2,.1,.7)+brush([(618,471),(621,481)],3.2,.1,.7)
    for x,y,a in BUC2:
        el=lambda g,z=1.:(x+a*z*math.cos(g),y+a*.8*z*math.sin(g));s+=brush([el(g) for g in np.linspace(-3.3,.25,9)],min(5,2.2+a*.13),.3,.3)+brush([el(g,1.02) for g in np.linspace(.5,2.6,7)],2.,.3,.3,'#eef0ff',.7)
    return s
def china_torsione(R,y0=610):
    s='';C_=cr(COL,False,16)
    def pt(t,u):
        p1,p2=at(C_,max(0,t-.01)),at(C_,min(1,t+.01));l=math.hypot(p2[0]-p1[0],p2[1]-p1[1]);c_=at(C_,t);z=-CW(t)/2*u;return (c_[0]+(p2[1]-p1[1])/l*z,c_[1]-(p2[0]-p1[0])/l*z)
    for j in range(-6,20):   # le pieghe della torsione: dove i trefoli si stringono uno sull'altro
        c0=math.pi*(2*j+1);q=[]
        for u in np.linspace(-.97,.97,23):
            v=(c0-CAPI*math.asin(u))/GIRI
            if 0<v<1:
                t=v**(1/1.15)
                if TMIN<t<.99:q.append(pt(t,u))
        if len(q)>6:
            s+=brush(q[::2] if len(q)>8 else q,R.uniform(5.4,8.4)*(1 if q[0][1]>y0 else .75),.22,.30,INK,.96)
            for k in range(1,len(q)-1):   # tratti corti che partono dalla piega
                if R.random()<.55:a,b=q[k],q[k+1];dx,dy=b[0]-a[0],b[1]-a[1];l=math.hypot(dx,dy) or 1;e=R.uniform(7,17);sg=1 if dx>0 else -1;s+=brush([a,(a[0]+dx/l*e*.35-dy/l*e*.4*sg,a[1]+dy/l*e*.35+dx/l*e*.4*sg),(a[0]+dx/l*e*.6-dy/l*e*sg*.8,a[1]+dy/l*e*.6+dx/l*e*sg*.8)],3.2,.03,.9,INK,.88)
    return s
def china_disco(R):
    s=''
    for k in range(13):y=392+k*11;x=float(np.interp(y,[380,440,500,540],[744,742,722,704]));l=R.uniform(12,28);s+=brush([(x,y),(x-l*.5,y+4),(x-l,y+8)],3.8,.03,.9)   # la guancia in ombra
    lem=[(601+156*(1.012+R.uniform(-.018,.018))*math.cos(g),376+190*(1.012+R.uniform(-.018,.018))*math.sin(g)) for g in np.linspace(math.pi*.80,math.pi*2.20,58)]
    for k in range(0,55,3):s+=brush(lem[k:k+4],R.uniform(2.6,5),.2,.3,INK,.9)
    for x,y,g,k,q in semi():   # ogni seme: una virgola d'ombra
        if q>.12 and R.random()<.8:s+=brush([(x+13*k*math.cos(g+.3),y+13*k*math.sin(g+.3)),(x+9*k*math.cos(g+1.3)+2,y+9*k*math.sin(g+1.3)+2),(x-13*k*math.cos(g-.4)+1,y-13*k*math.sin(g-.4)+2)],2.2,.2,.4,INK,.85)
    return s
# ═══ GLI OCCHI: a furia di guardarlo, dentro c'e' rimasta un'eclisse
def occhi():
    s=''
    for i,(x,y) in enumerate(OC2):
        v=1 if i==0 else -1;ap=(1.25,1.05)[i];A=[(x+v*a,y+(b*ap if b<0 else b)) for a,b in((-49,6),(-31,-12),(-4,-19),(25,-14),(46,5),(30,19),(2,23),(-27,18))];D=cr(A,True,8);m=masc(D);r=np.hypot((XX-x)/53,(YY-y+2)/46);H=np.sqrt(np.clip(1-r*r,0,1))*42;ix,iy,ri=x-6,y-5,22;d=np.hypot(XX-ix,(YY-iy)*1.02);an=np.arctan2(YY-iy,XX-ix)
        p=fondi(('#f4eede','#b9a9a4','#4c3448'),('#dc8a80','#90363e','#2c1020'),np.clip(sm(20,50,d)*.85+.2*rm_(9,720+i),0,1));fib=.5+.5*np.sin(an*26+d*.6);p=fondi(p,('#582a3a','#280f24','#0a040e'),sm(ri+1.5,ri-1.5,d)*(.8+.2*fib));C=luci(H,p,base=.42,forza=.5,cavo=0,seme=722+i)
        co=np.exp(-np.clip(d-11.5,0,99)/(1.5+3.2*np.sin(an*3.5+1+i)**6))*sm(10.6,11.8,d)*.95;C=C+(1-C)*np.clip(co*1.3,0,1)[...,None]*esa('#ffb63c');C=C+(1-C)*np.clip(np.exp(-((d-11.9)/1.5)**2)*(.90+.25*np.cos(an+2.2))+np.exp(-((XX-ix+7)**2+(YY-iy+9)**2)/7.5),0,1)[...,None]*esa('#fff6d0');C=C*(1-sm(11.4,10.4,d)[...,None]*.98);om=sfoca(np.roll(1-m,8,0),6);C=C*(1-np.clip(om*1.2,0,.75))[...,None];s+=immagine(C,m);R=random.Random(9+i);w=''
        for k in range(13):g=(k+R.uniform(.05,.8))*6.283/13;w+=brush([(x+math.cos(g)*49,y+math.sin(g)*22),(ix+math.cos(g+.2)*32,iy+math.sin(g+.2)*22),(ix+math.cos(g+.05)*(ri+4),iy+math.sin(g+.05)*(ri+1))],2.4,.02,.8,'#a02434',.85)
        s+=clip(D,w+brush([(ix+ri*math.cos(g),iy+ri*.98*math.sin(g)) for g in np.linspace(0,6.6,24)],3.6,.05,.05,INK,.9))+brush(A[:5],11.5,.10,.10)+brush(A[4:]+[A[0]],5.2,.15,.15)+brush([(a+1,b+5) for a,b in A[4:]+[A[0]]],3.4,.25,.25,'#e89a90',.85)
        s+=brush([(x-v*47,y-9),(x-v*26,y-29),(x,y-36),(x+v*28,y-31),(x+v*50,y-8)],4.8,.2,.25)
        for k in range(7):t=(k+1)/8;a=at(cr(A[:5],False),t);s+=brush([(a[0],a[1]-5),(a[0]+v*(t-.5)*5,a[1]-9),(a[0]+v*(t-.5)*10,a[1]-13)],2.8,.05,.9,INK,.85)
    return s
# ═══ LA BOCCA: arsa, storta, tirata dalla torsione
def labbro(P,W,q):
    s=''
    H,ml,tt,u=tubo_h(P,W,.85);H=np.maximum(H,0)+np.sin(tt*46+u*2.4+rm_(30,q+5)*4)*.7+rm_(7,q)*2.2+rm_(2.8,q+6)*.7;s+=posa(luci(H,fondi(('#c08e92','#6c4050','#220e1c'),SASSO,np.clip(.56+.26*rm_(26,q+1)+.18*sm(604,660,XX),0,1)),base=.34,forza=.62,cavo=.05,seme=q+2,bagno=.12,luc=22,viola=.15),ml,4.4,q+1,(3,6,6,.5));C_=cr(P,False)
    for g,l,d,z in(((.17,.34,2,1),(.29,.62,-3,-1),(.40,.40,3,1),(.52,.95,-2,-1),(.60,.36,4,1),(.73,.66,-4,-1),(.85,.34,2,1)) if q==740 else ((.16,.36,-2,-1),(.30,.60,3,1),(.38,.34,-3,-1),(.60,.88,3,-1),(.71,.40,-3,1),(.84,.36,2,-1))):   # spaccature secche, poche e storte
        a=at(C_,g);w=W(g)*.5;s+=brush([(a[0],a[1]-z*w),(a[0]+d,a[1]-z*w*(1-l)),(a[0]+d*.3,a[1]-z*w*(1-2*l))],2.4+2.4*l,.06,.8,INK,.88)
    return s
MANCA=(1,4)   # quelli che mancano sono nel cassetto
def bocca():
    BU=[(544,499),(566,487),(598,490),(632,495),(660,512),(668,530),(642,539),(604,535),(570,525),(550,513)];D=cr(BU,True,8);m=masc(D);r=np.hypot((XX-604)/62,(YY-512)/24);s=immagine(rampa(('#6a2430','#2c0e1a','#0e040a'),np.clip(.6-.5*r+.12*rm_(12,731),0,1)),m);t='';R=random.Random(5);X=[552,570,588,607,626,644,660]
    for i in range(6):
        if i in MANCA:continue
        a,b=X[i]+1,X[i+1]-1;q=(a+b)/2;k=(q-544)/120;y0=486+k*12;y1=y0+R.uniform(27,33);mt=masc(cr([(a,y0),(b,y0),(b+.5,(y0+y1)/2),(b-2,y1-2),(q+R.uniform(-2,2),y1+1.5),(a+2,y1-2),(a-.5,(y0+y1)/2)],True,5));t+=posa(luci(gonfia(mt,11,80)+rm_(4,732+i)*.6,fondi(('#f0e4c4','#a89670','#42302c'),('#b89058','#684628','#2a1414'),np.clip(.35+.3*rm_(12,733+i),0,1)),base=.38,forza=.58,seme=734+i,cavo=.03,bagno=.3,luc=26),mt,4.2,735+i,(2,5,4,.5))
    s+=clip(D,t+nero(np.clip(sfoca(1-m,6)*1.5-.35,0,.8)*m,'#14060c'))
    for P,W,q in(([(543,509),(568,525),(604,536),(644,539),(674,530)],lambda t:5+14*math.sin(math.pi*t)**.8,740),([(539,506),(565,489),(595,486),(608,491),(622,489),(652,503),(677,529)],lambda t:5+9*math.sin(math.pi*t)**.7,745)):
        s+=labbro(P,W,q)
    return s
# ═══ IL MACINACAFFE'
IX,IY,IRX,IRY=600.,842.,196.,34.
def imbuto_dietro():
    r=np.hypot((XX-IX)/IRX,(YY-IY)/IRY);m=np.clip((1-r)*IRY+.5,0,1);s=posa(rampa(('#6a5468','#2a1c34','#0a0610'),np.clip(.5-.6*sm(IY-34,IY+20,YY)+.2*r,0,1)),m,9,800,(6,12,12,.5));q=np.clip((1-np.abs(r-.95)/.06)*2,0,1)*m;return s+immagine(luci(rm_(8,801)*2+np.sqrt(np.clip(1-((r-.95)/.06)**2,0,1))*7,fondi(OTTONE,RUGG,np.clip(.2+.5*rm_(18,802),0,1)),base=.28,forza=.6,seme=803),q)
GHI=[(414,852),(436,838),(474,834),(508,822),(532,828),(560,846),(600,852),(646,846),(676,824),(706,820),(736,834),(768,838),(788,852),(760,880),(600,890),(440,880)]
def ghiaia():   # quello che resta del collo, appena sotto: pietrisco che gira
    m=masc(cr(GHI,True,5));b,k=squame(17,810,1.2,.8,.5);H=np.sqrt(b)*9+k*7+rm_(3,811)*1.4;C=luci(H,fondi(SASSO,OLIVA,np.clip(.3+.6*(k-.4)+.3*rm_(20,812),0,1)),base=.30,forza=.62,cavo=.05,seme=813,viola=.2);C=C*(.62+.5*k)[...,None];C=C*(1-.5*np.exp(-((XX-600)/90)**2-((YY-842)/16)**2))[...,None];s=posa(C,m,6,814,(0,2,8,.5));return s+nero(sfoca((b<.24).astype(np.float32),.9)*1.1*m)
def imbuto():
    P=[(IX+IRX*math.cos(g),IY+IRY*math.sin(g)) for g in np.linspace(math.pi,0,30)];Q_=P[::-1]+[(770,872),(724,898),(700,926),(500,926),(476,898),(430,872)];Q_=[(IX-IRX,IY)]+P[1:-1]+[(IX+IRX,IY),(780,870),(732,896),(706,926),(494,926),(468,896),(420,870)];m=masc(cr(Q_,True,3));xx=(XX-IX)/IRX;H=np.sqrt(np.clip(1-(xx*(1+.9*sm(860,920,YY)))**2,0,1))*90+rm_(16,820)*3+rm_(5,821)*1.2-30*sm(866,920,YY)
    for x,y,a in((500,884,26),(690,876,20),(610,898,22)):bozza(H,x,y,a,a*.6,-9)
    s=posa(luci(H,fondi(OTTONE,RUGG,np.clip(.05+.5*rm_(22,822)+.35*sm(896,922,YY),0,1)),base=.27,forza=.66,cavo=.04,seme=823,bagno=.40,luc=22,viola=.22),m,9,824,(6,12,10,.55))
    L=[(IX+IRX*1.0*math.cos(g),IY+IRY*math.sin(g)) for g in np.linspace(math.pi*1.02,-math.pi*.02,15)];Hh,mm,t,u=tubo_h(L,lambda t:19,.9);s+=posa(luci(np.maximum(Hh,0)+rm_(6,825)*1.2,fondi(OTTONE,RUGG,np.clip(.0+.5*rm_(16,826),0,1)),base=.36,forza=.62,seme=827,bagno=.45,luc=20,viola=.15),mm,6.4,828,(3,8,7,.6));R=random.Random(8)
    for k in range(26):g=math.pi*(.04+.44*k/25);x,y=IX+IRX*math.cos(g)*.98,IY+IRY*math.sin(g)+13;l=R.uniform(10,30);s+=brush([(x,y),(x-3-l*.15,y+l*.5),(x-7-l*.35,y+l)],3.6,.03,.9,INK,.9)
    return s
def vena(P,seme,amp=6):   # venatura del legno: righe lunghe, storte
    r=np.random.default_rng(seme).random(N*2);k=np.exp(-np.linspace(-2,2,9)**2);r=np.convolve(r,k/k.sum(),'same');y=np.clip(YY+rm_(90,seme+1)*16+rm_(30,seme+2)*3+XX*.012,0,N*2-1);return (np.interp(y.ravel(),np.arange(N*2),r).reshape(N,N).astype(np.float32)-.5)*amp*2
def cassa():
    s=''
    P=[(354,912),(846,910),(849,980),(848,1050),(846,1112),(354,1114),(350,1050),(351,980)];m=masc(P);H=gonfia(m,30,500)+rm_(34,840)*4+rm_(9,841)*1.2+rm_(2.8,842)*.6;scr=np.clip((rm_(15,843)+.6*rm_(5,844)-.62)*5,0,1)*np.clip(.35+sm(120,30,np.minimum(XX-348,848-XX))+sm(60,10,YY-912)+sm(60,10,1112-YY),0,1);H-=2.5*scr;C=luci(H,fondi(fondi(LATTA,SASSO,np.clip(.2+.3*rm_(40,845),0,1)),RUGG,scr*.95),base=.31,forza=.62,cavo=.035,seme=846,bagno=.18*(1-scr),luc=18,viola=.24);C=C*(1-(.34*sm(700,850,XX)+.30*sm(960,905,YY))[...,None]);s+=posa(C,m,9,847,(8,12,12,.5));or_=np.clip(sfoca(scr,1.2)*(1-sfoca(scr,1.2))*4-.35,0,1)*m;s+=nero(or_*.75);R=random.Random(841)
    for k in range(34):x=842;y=930+k*5.2+R.uniform(-2,2);l=R.uniform(6,40)*(1-.5*R.random());s+=brush([(x+4,y),(x-l*.5,y+3),(x-l,y+4)],4,.03,.9,INK,.92)
    for x,y in((372,932),(828,930),(370,1092),(830,1090)):s+=f'<circle cx="{x}" cy="{y}" r="7" fill="{INK}"/><circle cx="{x-1}" cy="{y-1.5}" r="4.400" fill="#c8b8a0"/>'+brush([(x-3,y+1),(x+2,y-3)],1.6,.1,.1)
    for P,sd in(([(336,897),(470,899),(600,897),(740,899),(864,898),(869,904),(868,921),(862,927),(740,928),(600,926),(460,929),(338,927),(331,920),(330,903)],850),([(326,1104),(460,1106),(600,1103),(740,1105),(874,1104),(880,1110),(879,1127),(873,1133),(740,1132),(600,1135),(470,1133),(328,1133),(321,1127),(320,1111)],860)):   # le due cornici di legno
        a=masc(P);h=gonfia(a,13,120)+vena(P,sd,2.4)+rm_(6,sd+1)*1.2;s+=posa(luci(h,fondi(LEGNO,TOPO,np.clip(.1+.35*rm_(26,sd+2),0,1)),base=.33,forza=.64,cavo=.05,seme=sd+3,bagno=.12,luc=18,viola=.2),a,7.4,sd+4,(5,10,8,.6));R=random.Random(sd)
        y=(P[0][1]+P[7][1])/2
        for k in range(16):x=R.uniform(346,836);l=R.uniform(14,46);yy=y+R.uniform(-6,9);s+=brush([(x,yy),(x+l*.5,yy+R.uniform(-1.5,1.5)),(x+l,yy)],2.2,.3,.6,INK,.75)
    return s
# ═══ IL CASSETTO, aperto: dentro c'e' lui
def parole(t,cx,y,h,largo,w):
    L=[.62 if c==' ' else .55 if c=='I' else 1.12 if c=='M' else (.62 if t[i+1:i+2] in('T',"'") else .84) if c=='L' else .42 if c=="'" else 1. for i,c in enumerate(t)];u=largo/(sum(L)-.3);x0=cx-largo/2;cu=[sum(L[:i]) for i in range(len(L)+1)]
    def f(a,b):i=min(len(t)-1,max(0,int(a+.06)));z=a-i;return (x0+u*(cu[i]+z-(.20 if t[i]=='I' else 0)),y+b*h+math.sin(a*.9)*2)
    return scritta(t,f,w,1).replace('#efe4cc','#f0e2c0')
POL=[(392,1016),(398,992),(430,976),(480,968),(530,948),(580,938),(630,946),(676,962),(730,972),(770,984),(796,998),(800,1016)];GIU=0;DENTI=((474,960,-.5,1.),(508,952,.4,.82));SEMI_=((448,978,.2),(504,986,-.3),(432,990,.5))
def cassetto():return vano()+dito()+denti()
def vano():
    s='';m=masc([(404,950),(796,949),(812,1012),(388,1012)]);s+=posa(rampa(('#4a3440','#1c1018','#07030a'),np.clip(.35+.3*rm_(20,870),0,1)),m,8,871,None)
    q=masc(cr(POL,True,5));H=gonfia(q,34,500)+rm_(24,872)*4+rm_(6,873)*2+rm_(2.2,874)*1.4;s+=posa(luci(H,fondi(SASSO,OSSO_,np.clip(.25+.3*rm_(30,875),0,1)),base=.33,forza=.60,cavo=.05,seme=876,viola=.2,luc=12),q,6.4,877,(4,4,8,.5));R=random.Random(878)
    for k in range(40):x=R.uniform(410,790);y=R.uniform(974,1000)+GIU;s+=brush([(x,y),(x+R.uniform(3,8),y+2),(x+R.uniform(8,17),y+1)],R.uniform(1.8,3),.2,.6,INK,.75)
    return s
def dito():return piede()+cartellino()+mucchio()
def piede():   # il macinino mangia dal basso: i piedi sono passati per primi. Uno ha gia' il cartellino
    s='';DI=((648,908,21,30,-.16),(683,893,14.5,23,-.05),(709,896,13.5,21,.05),(732,906,12.5,19,.16),(752,922,11.5,17,.30));H=np.full((N,N),-1e3,np.float32);q=masc(cr([(622,1010),(624,966),(626,936),(640,922),(664,916),(690,914),(714,916),(738,924),(760,936),(766,964),(768,1010)],True,6));H=np.where(q>.02,gonfia(q,40,700),-1e3)
    for x,y,a,b,g in DI:X,Y=(XX-x)*math.cos(g)+(YY-y)*math.sin(g),-(XX-x)*math.sin(g)+(YY-y)*math.cos(g);e=(X/a)**2+(np.where(Y>0,Y/(b*1.55),Y/b))**2;H=somma(H,np.where(e<1,np.sqrt(np.clip(1-e,0,1))*a*1.25+14,-1e3),7)
    m=np.clip(sfoca((H>-100).astype(np.float32),1.1)*1.6-.3,0,1);H=riempi(H,m)+rm_(9,890)*1.5+rm_(2.8,891)*.9
    for k,(x0,y0,x1,y1) in enumerate(((672,986,664,938),(696,988,692,932),(716,988,716,934),(736,988,740,944))):solco(H,[(x0,y0),((x0+x1)/2+2,(y0+y1)/2),(x1,y1)],4,-5,0,.3,.4)   # i tendini
    for x,y,a in((640,962,6),(742,968,5)):e=np.hypot((XX-x)/a,(YY-y)/(a*.8));H+=-a*.85*np.clip(1-e**2.4,0,1)+a*.36*np.exp(-((e-1.14)/.2)**2)
    C=luci(H,fondi(SASSO,CARNE,np.clip(.20+.28*rm_(16,892)+.45*sum(np.exp(-((XX-x)/a)**2-((YY-y+b*.4)/b)**2) for x,y,a,b,g in DI),0,.75)),base=.31,forza=.66,cavo=.045,seme=893,viola=.24,bagno=.10,luc=20);C=C*(1-(.5*sm(950,992,YY)+.2*sm(716,766,XX))[...,None]);s+=posa(C,m,6.4,894,(9,8,9,.65));R=random.Random(88)
    for k,(x,y,a,b,g) in enumerate(DI):
        f=lambda u,v:(x+u*a*math.cos(g)-v*b*math.sin(g),y+u*a*math.sin(g)+v*b*math.cos(g));U=[f(-.56,-.22),f(-.52,-.62),f(-.22,-.84),f(.22,-.84),f(.52,-.60),f(.56,-.20),f(.30,-.02),f(-.28,-.02)];n=masc(cr(U,True,5));s+=posa(luci(gonfia(n,a*.4,60)+rm_(4,895+k)*.5,('#e4d6bc','#94806e','#34242c'),base=.34,forza=.6,seme=896+k,bagno=.3,luc=20),n,2.8,897+k,(1,2,2,.4))+brush([f(-.56,-.14),f(-.28,.06),f(.30,.06),f(.56,-.14)],2.2,.2,.3,INK,.8)
        for v in((.34,.50,.66) if k==0 else (.36,.56)):s+=brush([f(-.50,v+.05),f(0,v-.05),f(.52,v+.03)],2.5 if k==0 else 2,.25,.4,INK,.85)
        if k:s+=brush([f(-1.02,.10),f(-1.0,.55),f(-.95,1.05)],4,.15,.5,INK,.95)   # tra un dito e l'altro
        for j in range(4):v=-.3+j*.26;s+=brush([f(.98,v),f(.72,v+.08),f(.48,v+.10)],2.2,.03,.9,INK,.85)
    x,y,a,b,g=DI[0];s+=brush([(x-15,y-22),(x-9,y-12),(x-13,y-3),(x-6,y+2)],2.4,.05,.5,INK,.95)   # l'unghia spaccata
    for k in range(9):yy=940+k*5.4;l=R.uniform(10,26);s+=brush([(766,yy),(766-l*.5,yy+3),(766-l,yy+4)],3,.03,.9,INK,.88)
    return s
def cartellino():   # lo spago, e sul cartellino c'e' scritto IO
    s=brush([(624,926),(646,934),(671,928)],6.4,.1,.1,INK)+brush([(625,925),(646,932.5),(670,927)],2.8,.1,.1,'#d8c49a')+brush([(630,930),(612,940),(598,948),(588,959)],5.4,.1,.1,INK)+brush([(630,930),(612,940),(598,948),(588,959)],2.2,.1,.1,'#d8c49a')
    K=[(588,944),(596,958),(590,984),(530,978),(534,944),(574,938)];q=masc(K);s+=posa(luci(gonfia(q,5,60)+rm_(14,905)*2+rm_(3,906)*.5,('#f0e2bc','#b89c72','#4a3230'),base=.42,forza=.5,seme=907,bagno=.1),q,4.6,908,(4,7,6,.65))+f'<circle cx="587" cy="960" r="2.600" fill="{INK}"/>';random.seed(5);cc=lambda a_,b_:(542+a_*15.5+b_*-1.5,950+b_*20+a_*1.6);s+=''.join(brush([cc(*a_),cc((a_[0]+b_[0])/2,(a_[1]+b_[1])/2),cc(*b_)],3.4,.05,.1,INK) for a_,b_ in(((-.32,0),(.34,-.03)),((.01,0),(0,1)),((-.32,1),(.34,.98))))+brush([cc(1.45+.50*math.cos(g),.5+.52*math.sin(g)) for g in np.linspace(-1.4,5.1,14)],3.6,.08,.12,INK)
    return s
def mucchio():   # la polvere risale attorno al piede, senza bordo
    s='';R=random.Random(88);[R.random() for _ in range(9)]
    q=masc(cr([(610,1012),(622,984),(648,976),(676,980),(702,974),(724,970),(748,978),(772,984),(792,994),(798,1012)],True,5));H=gonfia(q,20,200)+rm_(9,898)*2+rm_(2.4,899)*1.4;s+=immagine(luci(H,fondi(SASSO,OSSO_,.35),base=.35,forza=.6,cavo=.05,seme=876,viola=.2),np.clip(sfoca(q,1.6)*1.3-.2+.10*rm_(3,900),0,1)*(q>.02))
    for k in range(20):x=R.uniform(622,790);y=float(np.interp(x,[610,648,702,748,806],[996,977,974,979,998]))+R.uniform(0,3);s+=brush([(x-R.uniform(4,10),y+1.5),(x,y),(x+R.uniform(4,10),y+2)],R.uniform(2,3.6),.3,.4,INK,.85)
    return s
def denti():   # due denti e qualche seme, mezzi sepolti
    s=''
    for x,y,a,k in DENTI:
        f=lambda u,v:(x+k*(u*math.cos(a)-v*math.sin(a)),y+k*(u*math.sin(a)+v*math.cos(a)));m=masc(cr([f(-9,-13),f(-3,-16),f(3,-13),f(9,-15),f(11,-4),f(8,6),f(5,17),f(1,8),f(-4,17),f(-8,6),f(-11,-3)],True,5));s+=posa(luci(gonfia(m,10,90)+rm_(4,895)*.7,('#f4e8c8','#b09c74','#42302c'),base=.38,forza=.6,seme=896,bagno=.3,luc=24),m,4.4,897,(3,5,5,.6))+brush([f(-2,-13),f(0,-4)],2.2,.1,.7,INK,.7)
    for x,y,a in SEMI_:
        f=lambda u,v:(x+u*math.cos(a)-v*math.sin(a),y+u*math.sin(a)+v*math.cos(a));m=masc(cr([f(-10,0),f(-3,-6),f(6,-5),f(11,0),f(6,5),f(-3,6)],True,5));s+=posa(luci(gonfia(m,7,60),SEME_,base=.36,forza=.6,seme=898,bagno=.3,luc=20),m,3.6,899,(2,4,4,.5))+brush([f(-7,-1),f(0,-2.4),f(8,-1)],1.8,.3,.3,'#e8d4a8',.85)
    return s
SCR,LARGO='NON MI CONSUMO',376
def fronte():
    P=[(384,1007),(500,1009),(600,1006),(710,1008),(816,1006),(821,1012),(820,1050),(821,1092),(815,1099),(700,1100),(600,1102),(480,1099),(385,1100),(379,1094),(381,1050),(379,1013)];m=masc(P);H=gonfia(m,20,240)+vena(P,900,3.4)+rm_(30,901)*2.4+rm_(3,902)*.6;q=((468,1088,11),(752,1024,9))
    C=luci(H,fondi(LEGNO,('#e0c09a','#94684c','#2e1a1c'),np.clip(.15+.4*rm_(26,903)+.5*np.exp(-((XX-600)/60)**2-((YY-1080)/22)**2),0,1)),base=.33,forza=.62,cavo=.045,seme=904,bagno=.14,luc=18,viola=.22);C=C*(1-(.28*sm(1066,1100,YY)+.22*sm(690,820,XX))[...,None]);s=posa(C,m,9,905,(8,14,12,.65));R=random.Random(906)
    for k in range(46):x=R.uniform(392,780);y=R.uniform(1014,1094);l=R.uniform(20,70);s+=brush([(x,y),(x+l*.5,y+R.uniform(-1.5,1.5)),(min(812,x+l),y+R.uniform(-1,1))],R.uniform(1.6,2.8),.3,.6,INK,.55)
    for k in range(17):y=1014+k*4.8+R.uniform(-2,2);l=R.uniform(6,34)*(1-.4*R.random());s+=brush([(818,y),(818-l*.5,y+2),(818-l,y+3)],3.6,.03,.9,INK,.9)
    random.seed(78);s+=parole(SCR,600,1022,38,LARGO,7.)
    c=(600,1083);r=np.hypot((XX-c[0])/15,(YY-c[1])/12);m=np.clip((1-r)*13+.5,0,1);return s+posa(luci(np.sqrt(np.clip(1-r*r,0,1))*13+rm_(4,907)*.6,fondi(OTTONE,RUGG,.25),base=.36,forza=.64,seme=908,bagno=.5,luc=18),m,5,909,(4,9,6,.7))
# ═══ LA MANOVELLA
ANG=1.   # 1: in alto; -1: in basso
av=lambda P:[(x,968+(y-968)*ANG) for x,y in P]
def manovella():
    s=''
    for P,W,p,sd in(([(846,968),(872,967),(900,968)],lambda t:26,FERRO,920),([(898,982)]+av([(902,930),(916,872),(926,826)]),lambda t:23-3*t,FERRO,925)):
        H,m,t,u=tubo_h(P,W,.75);H=np.maximum(H,0)+rm_(6,sd)*1.5+rm_(2.4,sd+1)*.7;s+=posa(luci(H,fondi(p,RUGG,np.clip(.25+.55*rm_(16,sd+2),0,1)),base=.30,forza=.66,seme=sd+3,viola=.24,bagno=.2,luc=18),m,7.4,sd+4,(6,12,9,.55))
    r=np.hypot(XX-899,YY-968)/17;m=np.clip((1-r)*17+.5,0,1);s+=posa(luci(np.sqrt(np.clip(1-r*r*.8,0,1))*13+rm_(4,930),fondi(OTTONE,RUGG,.3),base=.32,forza=.64,seme=931,bagno=.35,luc=18),m,6,932,(3,6,5,.6))+brush([(891,972),(907,963)],3.6,.1,.1)
    dy=142*(1-ANG);P=[(918,826+dy),(946,825+dy),(978,823+dy),(1010,822+dy)];W=lambda t:float(np.interp(t,[0,.12,.40,.75,.94,1],[20,26,37,41,32,18]));H,m,t,u=tubo_h(P,W,.95);H=np.maximum(H,0)+vena(P,935,2.4);s+=posa(luci(H,fondi(LEGNO,('#e0c09a','#94684c','#2e1a1c'),np.clip(.2+.6*np.exp(-((t-.55)/.25)**2),0,1)),base=.33,forza=.64,seme=936,bagno=.22,luc=18,viola=.2),m,7.4,937,(6,12,9,.55));R=random.Random(938)
    for k in range(9):x=936+k*8;s+=brush([(x,840+dy+3*math.sin(k)),(x-3,834+dy),(x-4,828+dy)],3,.03,.9,INK,.9)
    for k in range(10):a=at(cr([(898,982)]+av([(902,930),(916,872),(926,826)]),False),.12+k*.08);s+=brush([(a[0]+10,a[1]+2),(a[0]+3,a[1]+3),(a[0]-4,a[1]+2)],3,.03,.9,INK,.9)
    return s
# ═══ LE FOGLIE, di pietra verde, nate dal collo
FO2=[([(600,790),(528,742),(448,748),(378,806),(338,898)],122,1),([(616,800),(684,748),(748,764),(796,834)],92,-1)]
def foglie(i):
    P,W,v=FO2[i];w=lambda t:float(np.interp(t,[0,.18,.30,.48,.72,.90,1],[.17,.19,.60,1.,.74,.32,.05]))*W;H,m0,t,u=tubo_h(P,lambda t:w(t)*1.16,.42);C_=cr(P,False,14);R=random.Random(950+i);A,B=[],[]
    for k in range(27):   # orlo dentellato
        g=k/26;p1,p2=at(C_,max(0,g-.01)),at(C_,min(1,g+.01));l=math.hypot(p2[0]-p1[0],p2[1]-p1[1]);nx,ny=-(p2[1]-p1[1])/l,(p2[0]-p1[0])/l;c_=at(C_,g);z=w(g)/2;e=(1+(.10 if k%2 else -.08)*(.16<g<.95));A.append((c_[0]+nx*z*e,c_[1]+ny*z*e));B.append((c_[0]-nx*z*e,c_[1]-ny*z*e))
    m=masc(A+B[::-1])*(1-np.clip(sfoca(collo()[1],2.4)*4,0,1));H=riempi(np.maximum(H,0),m0)+rm_(16,951+i)*3+rm_(5,952+i)*1.3;solco(H,P,4,10,5,.02,.2);ve=[]
    for k in range(6):
        g=.32+k*.095;a=at(C_,g);b=at(C_,min(1,g+.13));p1,p2=at(C_,g),at(C_,g+.02);l=math.hypot(p2[0]-p1[0],p2[1]-p1[1]);nx,ny=-(p2[1]-p1[1])/l,(p2[0]-p1[0])/l
        for sg in(1,-1):q=[a,((a[0]+b[0])/2+nx*sg*w(g)*.20,(a[1]+b[1])/2+ny*sg*w(g)*.20),(b[0]+nx*sg*w(g+.13)*.40,b[1]+ny*sg*w(g+.13)*.40)];ve.append(q);solco(H,q,3,6,3,.05,.5)
    p=fondi(('#b0c4a0','#4c6e62','#12202c'),('#c8b888','#7c6440','#22161e'),np.clip(.15+.4*rm_(26,953+i)+.6*sm(.66,1.,t),0,1));C=luci(H,p,base=.33,forza=.62,cavo=.04,seme=954+i,bagno=.18,luc=20,viola=.22);C=C*(1-(.62*sm(.30,.10,t))[...,None]);s=posa(C,m,7.4,955+i,(8,16,11,.62))+brush([at(C_,g) for g in(.30,.46,.62,.78,.95)],5,.02,.6)
    for q in ve:s+=brush(q,3.4,.05,.7,INK,.88)
    for k in range(30):
        g=.16+k*.027;p1,p2=at(C_,max(0,g-.01)),at(C_,min(1,g+.01));l=math.hypot(p2[0]-p1[0],p2[1]-p1[1]);nx,ny=-(p2[1]-p1[1])/l,(p2[0]-p1[0])/l
        if ny<0:nx,ny=-nx,-ny
        c_=at(C_,g);z=w(g)/2;e=R.uniform(.2,.5);s+=brush([(c_[0]+nx*z*.93,c_[1]+ny*z*.93),(c_[0]+nx*z*(1-e*.5),c_[1]+ny*z*(1-e*.5)),(c_[0]+nx*z*(1-e),c_[1]+ny*z*(1-e))],3.2,.03,.9,INK,.85)
    return s
PARTI=[lambda a=a:petali(*a) for a in((0,(0,1,2,3)),(0,(4,5,6,7)),(0,(8,9,10,11)),(0,(12,13,14)),(1,(0,1,2,3)),(1,(4,5,6)),(1,(7,8,9)),(1,(10,11,12)))]+[imbuto_dietro,testa,segni,occhi,bocca,manovella,cassa,ghiaia,imbuto,lambda:foglie(0),lambda:foglie(1),cassetto,fronte]
def fai(k):
    import pezzi;pezzi.nid[0]=7000000+k*3000;random.seed(3900+k);Q.seed(3950+k);return PARTI[k]()
if __name__=='__main__':
    from multiprocessing import Pool
    with Pool(4) as p:salva('strati/girasasso.svg',1200,1200,''.join(p.map(fai,range(len(PARTI)),chunksize=1)))
