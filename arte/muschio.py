# Il Muschio Grigio Topo (Luna Storta): uno di pietra, con la valigia gia' pronta. Doveva partire domani, ma e' fermo da cosi' tanto che il muschio se l'e' preso.
# Il topo gli abita in testa: guarda fuori dall'orbita vuota, e la coda gli esce di bocca. python3 muschio.py -> strati/muschio.svg
import sys
from crateria import *
import luna_pezzi
luna_pezzi.LET['A']=[[(0,1),(.42,0),(.58,0),(1,1)],[(.18,.64),(.84,.60)]];luna_pezzi.LET['M']=[[(0,1),(.10,0),(.50,.62),(.90,0),(1,1)]]
MUS=('#cdd8b0','#66785a','#141c24');TOPO=('#d2cace','#6e6770','#1b1624');ROSA=('#e8b4b0','#96596a','#2c1220');CUOIO=('#c49a80','#6a4240','#1d0f1a');OTTONE=('#f0d49a','#96703e','#2c1a16')
nero=lambda a,c=INK:immagine(np.zeros((N,N,3),np.float32)+esa(c),np.clip(a,0,1))
# ═══ IL MUSCHIO: cuscinetti tondi di tutte le misure, uno addosso all'altro. Una sola massa, la china sta solo nelle pieghe e nel lato in ombra
def cuscini(reg,seme,rmin=15,rmax=44,asp=1.,extra=(),fitto=.64):
    R=random.Random(seme);P=cr(reg,True,6);m0=masc(P);x0,x1,y0,y1=min(p[0] for p in P),max(p[0] for p in P),min(p[1] for p in P),max(p[1] for p in P);D=[tuple(e) for e in extra]
    for _ in range(9000):
        x,y=R.uniform(x0,x1),R.uniform(y0,y1)
        if m0[min(N-1,int(y)),min(N-1,int(x))]<.5:continue
        d=min(math.hypot(x-a,y-b) for a,b in P);r=min(rmax,max(rmin,d*1.02+7))*R.uniform(.62,1.08);r=max(rmin*.8,r)
        if all(math.hypot(x-a,(y-b)/asp)>fitto*(r+c) for a,b,c in D):D.append((x,y,r))
    return D,m0
def muschio(reg,seme,rmin=15,rmax=44,asp=1.,extra=(),su=0.,verde=.35,omb=(7,13,10,.62),fitto=.64,w=7,sotto=None):
    D,m0=cuscini(reg,seme,rmin,rmax,asp,extra,fitto);A=np.where(m0>.5,-9.-su*YY,-1e3).astype(np.float32);B=np.full((N,N),-1e3,np.float32);O=np.full((N,N),-1);n1=rm_(9,seme+1);n2=rm_(2.6,seme+2);R=random.Random(seme+3)
    for i,(x,y,r) in enumerate(D):
        g=int(r*max(1,asp)*1.25)+3;s=np.s_[max(0,int(y)-g):min(N,int(y)+g),max(0,int(x)-g):min(N,int(x)+g)];q=np.hypot((XX[s]-x)/r,(YY[s]-y)/(r*asp))+.055*n1[s]+.045*n2[s];h=np.where(q<1,r*.80*np.sqrt(np.clip(1-q*q,0,1))-su*y+R.uniform(-3,3),-1e3)
        a=A[s];v=h>a;B[s]=np.where(v,a,np.maximum(B[s],h));A[s]=np.where(v,h,a);O[s]=np.where(v,i,O[s])
    M=(A>-500).astype(np.float32);M=np.clip(sfoca(M,1.1)*1.6-.3,0,1)
    if sotto is not None:M=M*sotto
    base=np.where(A>-500,A+su*YY,0);H=sfoca(base,2.4)+n2*.6+rm_(5,seme+5)*1.2+sfoca(gonfia(np.clip(M,0,1),64,1200),6);t=np.random.default_rng(seme).random(len(D)+1).astype(np.float32);tono=sfoca(t[O],2)
    p=fondi(TOPO,MUS,np.clip(.66+.42*rm_(44,seme+6)+.5*(tono-.5),0,1));p=fondi(p,('#d2cf9c','#7c7a4c','#1e1c22'),np.clip(verde*.6+.26*rm_(26,seme+7),0,.7));C=luci(H,p,base=.27,forza=.66,cavo=.040,seme=seme+8,viola=.24,bagno=.05,luc=14);C=C*(.90+.22*tono)[...,None];C=C*(1-.30*sm(720,860,XX+rm_(20,seme+9)*8))[...,None]
    s=posa(np.clip(C,0,1),M,w,seme+10,omb);gap=A-B;pi=np.where((B>-500)&(A>-500),sm(4.2,.6,gap),0)*np.clip(.62+.55*rm_(15,seme+11),0,1);s+=nero(sfoca(pi.astype(np.float32),.7)*M*1.15)
    ok=lambda x,y,i:0<=x<N and 0<=y<N and O[int(y),int(x)]==i and M[int(y),int(x)]>.6;ink=[];lu=[];nx,ny,nz=normali(sfoca(H,2));LL=nx*LU[0]+ny*LU[1]+nz*LU[2]
    for i,(x,y,r) in enumerate(D):   # ciuffetti corti: seguono il cuscinetto e pendono un poco. chiari dove batte la luce, inchiostro nel lato in ombra
        for k in range(max(9,int(r*r/15))):
            a=R.uniform(0,6.283);u=R.random()**.55*.97;q=(x+r*u*math.cos(a),y+r*asp*u*math.sin(a))
            if not ok(*q,i):continue
            v=float(LL[int(q[1]),int(q[0])])+R.gauss(0,.07);e=math.atan2(math.sin(a)*(.35+u)+.42,math.cos(a)*(.35+u));l=R.uniform(6,12)*(.75+r/90);f=[q,(q[0]+math.cos(e+.12)*l*.55,q[1]+math.sin(e+.12)*l*.55),(q[0]+math.cos(e)*l,q[1]+math.sin(e)*l)]
            if v<.36:ink.append(brush(f,R.uniform(2.6,3.8),.05,.85,INK,.92))
            elif v<.56:(ink if R.random()<.45 else lu).append(brush(f,R.uniform(2.,2.8),.08,.8,INK if R.random()<.5 else '#7f8f6c',.75))
            else:lu.append(brush(f,R.uniform(1.8,2.6),.1,.8,('#dbe3bc','#bccb9c','#a3ad92')[R.randrange(3)],.72))
        for k in range(int(5+r*.45)):
            a=math.radians(-24+150*(k+R.uniform(-.4,.4))/int(5+r*.45));u=R.uniform(.88,.98);l=r*R.uniform(.16,.40);f=lambda z,e=0:(x+r*z*math.cos(a+e),y+r*asp*z*math.sin(a+e));p0=f(u)
            if ok(*p0,i):ink.append(brush([p0,f(u-l/r*.5,.10),f(u-l/r,.16)],R.uniform(2.6,3.8),.04,.9,INK,.95))
    C_=cr(reg,True,6)
    return s+''.join(lu)+''.join(ink)
CAPPA=[(440,306),(462,262),(516,232),(580,214),(652,214),(724,232),(788,270),(836,326),(858,396),(856,462),(884,520),(888,590),(862,640),(880,700),(892,770),(868,850),(800,862),(770,806),(752,752),(764,706),(788,672),(800,620),(794,560),(782,502),(756,458),(722,440),(692,412),(660,376),(622,352),(588,344),(556,308),(516,314),(480,330)]
BARBA=[(414,786),(450,820),(500,842),(556,852),(612,855),(664,850),(716,830),(760,802),(800,772),(850,775),(872,840),(896,884),(930,905),(940,938),(880,956),(800,964),(716,974),(660,992),(604,1002),(548,990),(490,968),(400,958),(300,954),(264,934),(284,898),(330,870),(366,834),(388,798)]
ISOLE=([(382,404),(396,372),(420,380),(426,404),(450,414),(462,440),(442,456),(446,480),(420,486),(410,512),(390,494),(384,452)],[(384,664),(402,650),(418,668),(442,682),(438,706),(458,726),(448,752),(422,748),(406,726),(386,706)],[(486,314),(506,318),(512,338),(500,352),(484,344)],[(470,500),(492,494),(500,506),(484,516)])
def cappa():return muschio(CAPPA,1100,16,50,1.,((716,462,30),(764,492,28),(676,418,24)),verde=.26)
def isole():return ''.join(muschio(P,1420+i*20,6,(15,15,9,7)[i],1.,verde=.40,omb=(3,7,6,.6),w=3.4,fitto=.60) for i,P in enumerate(ISOLE[:3]))
def assaggio():return muschio([(236,1118),(231,1092),(241,1064),(258,1048),(276,1062),(284,1082),(312,1088),(334,1102),(350,1120),(296,1123)],1520,7,17,1.,verde=.40,omb=(4,7,6,.6),w=4,fitto=.60)
def barba():return muschio(BARBA,1200,14,42,1.16,su=.06,verde=.30,fitto=.62)
def ciglio():return muschio([(430,532),(430,512),(452,494),(488,484),(528,486),(562,500),(584,522),(570,532),(540,518),(500,510),(462,516)],1400,6,13,.95,verde=.22,omb=(3,8,6,.6),w=3.4,fitto=.60)+ciglia_()
def ciglia_():   # peli lunghi del sopracciglio, uno diverso dall'altro
    R=random.Random(1410);s=''
    for k in range(46):
        u=(k*33/45+R.uniform(-.8,.8))/33;u=min(1,max(0,u));x,y=at(cr([(436,520),(470,498),(516,492),(556,504),(580,524)],False),u);a=math.radians(-204+108*u)+R.uniform(-.28,.28);l=R.uniform(12,30);y+=R.uniform(-3,15);q=[(x,y),(x+math.cos(a)*l*.5,y+math.sin(a)*l*.5),(x+math.cos(a+.3)*l,y+math.sin(a+.3)*l)];s+=brush(q,R.uniform(3.4,4.6),.05,.85)
        if k%2:s+=brush([(a_-.8,b_-.6) for a_,b_ in q],1.8,.1,.8,'#c4cab4',.85)
    return s
# ═══ GLI STELI: pochi, grossi, con la capsula che pende. Nascono dentro il muschio
STELI=[([(500,270),(480,196),(430,152),(378,160),(350,206)],15,33,1),([(594,240),(582,150),(608,86),(666,72),(706,108)],16,37,2),([(744,262),(772,202),(824,180),(868,208),(880,252)],15,31,3),([(552,250),(540,198),(522,158)],10,19,4),([(872,520),(904,472),(944,470),(962,506)],12,25,5)]
def steli():
    s=''
    for P,w,g,q in [STELI[i] for i in(3,0,4,2,1) if STELI[i]]:
        H,m,t,u=tubo_h(P,lambda t:w*(1-.34*t),.95);H=np.maximum(H,0)+rm_(5,1500+q)*.9;C=luci(H,fondi(('#e8a07c','#a04a38','#2e1018'),OLIVA,sm(.35,.0,t)*.6),base=.34,forza=.62,cavo=.04,seme=1505+q,bagno=.2,luc=22,viola=.22);s+=posa(C,m,6.4,1510+q,(6,10,8,.45));C_=cr(P,False,12)
        for k in range(9):a=at(C_,.10+k*.085);s+=brush([(a[0]+w*.36,a[1]+2),(a[0]+1,a[1]+3),(a[0]-w*.22,a[1]+2)],2.6,.04,.9,INK,.85)
        a,b=P[-2],P[-1];an=math.atan2(b[1]-a[1],b[0]-a[0]);an=an if q==4 else an*.55+math.pi/2*.45 if b[0]>a[0] else (an if an>0 else an+2*math.pi)*.6+math.pi/2*.4
        f=lambda z,v:(b[0]+math.cos(an)*z*g-math.sin(an)*v*g,b[1]+math.sin(an)*z*g+math.cos(an)*v*g)
        R=random.Random(q)
        for j in range(8):v=-.42+.84*j/7;s+=shape([f(1.52,v-.09),f(1.98+R.uniform(-.12,.12),v*1.25),f(1.52,v+.09)],'#efe0b4',f'stroke="{INK}" stroke-width="2.400"')
        c=[f(-.30,-.20),f(.05,-.46),f(.55,-.68),f(1.1,-.66),f(1.52,-.50),f(1.60,0),f(1.52,.50),f(1.1,.66),f(.55,.68),f(.05,.46),f(-.30,.20)];m=masc(cr(c,True,5));H=gonfia(m,g*.9,260)+rm_(4,1520+q)*1.0+rm_(2,1525+q)*.5;solco(H,[f(1.30,-.62),f(1.40,0),f(1.30,.62)],3,6,3,0,0);s+=posa(luci(H,fondi(('#e0c890','#8c6838','#2a1a1a'),('#d08860','#803a2a','#281018'),np.clip(.45+.4*rm_(14,1530+q),0,1)),base=.32,forza=.66,cavo=.04,seme=1535+q,bagno=.28,luc=22,viola=.22),m,6.4,1540+q,(5,9,7,.5))+brush([f(1.30,-.60),f(1.40,0),f(1.30,.60)],3,.15,.15,INK,.9)
        d=1 if math.cos(an)*.62-math.sin(an)*(-.5)>0 else -1
        for k in range(8):   # il lato in ombra della capsula
            z=.02+k*.17;v=.62*math.sin(min(1,(z+.35)/1.0)*1.5)*(1 if f(.5,1)[0]*.5+f(.5,1)[1]>f(.5,-1)[0]*.5+f(.5,-1)[1] else -1);s+=brush([f(z,v),f(z+.03,v*.70),f(z+.02,v*.36)],3,.04,.9,INK,.9)
    return s
# ═══ LA TESTA: pietra di Luna, stanca
TE_=[(396,430),(404,352),(446,290),(520,256),(606,250),(672,276),(738,300),(786,352),(800,420),(802,500),(790,548),(806,600),(812,660),(796,720),(776,770),(760,830),(716,884),(660,916),(602,924),(544,916),(490,884),(446,830),(430,770),(410,716),(392,656),(396,600),(412,548),(404,500)]
OX,OY=506.,566.;TX,TY=698.,560.   # l'occhio e la tana
TANA=[(622,570),(630,548),(626,532),(646,516),(656,500),(682,500),(698,490),(722,500),(744,502),(756,524),(772,536),(766,560),(774,582),(752,596),(748,614),(718,616),(702,628),(676,618),(654,620),(644,600),(628,594)]
QT=np.hypot((XX-TX)/74,(YY-TY)/64)
PIEG=(([(548,700),(510,728),(486,768),(478,812)],8),([(666,700),(700,724),(724,762),(732,800)],8),([(450,590),(474,614),(512,624),(552,610)],6),([(456,612),(486,636),(524,642),(550,630)],5),([(472,638),(500,656),(530,656)],4),([(440,548),(422,538),(404,542)],4.6),([(442,570),(422,570),(404,580)],4.6),([(452,470),(510,452),(566,456),(596,466)],5.4),([(624,466),(664,456),(704,466)],5.2),([(466,436),(524,418),(584,424)],5),([(496,398),(544,386),(582,392)],4.4),([(622,436),(652,430),(684,438)],4.6),([(584,516),(590,538),(583,560)],5.4),([(622,518),(616,540),(623,560)],5.4),([(550,694),(544,716),(557,733),(575,731)],5.6),([(664,694),(671,714),(658,733),(640,731)],5.6),([(724,634),(746,660),(750,704)],4.4),([(704,642),(722,676),(724,716)],4.4),([(512,802),(500,814),(498,832)],5.4),([(702,802),(714,812),(716,828)],5.4))
CREPA=(([(634,600),(624,626),(632,646),(620,670)],5),([(432,640),(446,664),(436,690),(450,716),(444,742)],5.4),([(436,690),(418,700)],3.4),([(446,664),(466,674)],3),([(520,300),(504,326),(516,350),(496,378),(502,402)],5),([(516,350),(536,362),(548,358)],3.2),([(504,326),(482,332)],3))
BUC=[(424,626,8),(456,724,10),(474,776,7),(536,668,6),(690,694,7),(752,748,9),(460,352,13),(548,340,8),(478,392,6),(430,500,7),(414,592,6),(496,700,5),(748,452,6)]
CAVA,PIU,SCR=1,None,None   # per le fasi: c'e' gia' l'orbita vuota? altre gobbe della faccia; che cosa c'e' scritto
@__import__('functools').lru_cache(1)
def forma():
    m=masc(cr(TE_,True,4));H=sfoca(gonfia(m,112,2400),7);H+=(rm_(26,1600)*3+rm_(9,1601)*1.8+rm_(3.2,1602)*1.0)*m
    bozza(H,504,520,70,18,24,8,2.4);bozza(H,694,494,76,18,20,-4,2.4);bozza(H,602,536,30,26,10);bozza(H,OX,OY,68,40,-38,0,2.6);bozza(H,OX+2,OY-20,52,16,18,0,2.4)   # la palpebra pesa
    bozza(H,440,672,56,40,26,-20);bozza(H,734,676,46,62,36,-14,2.4)   # lo zigomo; e il topo, che gonfia la guancia da dentro
    bozza(H,462,770,38,54,-20,14)
    Hn,mn,tn,un=tubo_h([(602,520),(592,580),(607,640),(608,716)],lambda t:46+52*min(1,t*1.3),1.);H+=np.where(mn>.01,np.clip(1-un*un,0,1)**1.6*(26+30*np.clip(tn*1.3,0,1))*sm(0,.26,tn)*sm(.98,.74,tn),0)
    bozza(H,608,712,42,32,44,0,2.4);bozza(H,564,712,19,18,26,0,2.4);bozza(H,652,712,19,18,26,0,2.4);bozza(H,600,596,24,20,10,0,2.4)
    for i,(q,w) in enumerate(PIEG):solco(H,q,w,20 if w>7 else 13,(10 if w>7 else 5.5)*(1 if q[0][0]<604 else -1),.15,.25)
    bozza(H,606,800,110,26,14,0,3.)
    for q,w in CREPA:solco(H,q,w,22,3,.03,.6)
    for x,y,a in BUC:q=np.hypot((XX-x)/a,(YY-y)/(a*.8));H+=-a*.85*np.clip(1-q**2.4,0,1)+a*.36*np.exp(-((q-1.14)/.2)**2)
    if CAVA:H+=-46*np.clip(1.05-QT,0,1)**.7+13*np.exp(-((QT-1.14)/.13)**2)
    if PIU:PIU(H)
    return riempi(H,m),m
def testa():
    H,m=forma();p=fondi(SASSO,OLIVA,np.clip(.26+.40*rm_(58,1603)+.25*sm(700,880,YY)+.30*sm(690,800,XX)+.25*sm(470,400,YY),0,1));p=fondi(p,CARNE,np.clip(.60*np.exp(-((XX-608)/50)**2-((YY-718)/34)**2)+.46*np.exp(-((XX-OX)/72)**2-((YY-OY-14)/44)**2)+.55*np.exp(-((QT-1.05)/.22)**2)+.45*np.exp(-((XX-606)/110)**2-((YY-796)/32)**2),0,.62));C=luci(H,p,base=.31,forza=.68,cavo=.034,seme=1604,viola=.26,bagno=.10,luc=18)
    bu=.44*np.exp(-(((XX-OX)/74)**2+((YY-OY+20)/32)**2)**1.3)+.30*sm(690,830,XX+rm_(20,1605)*8)+.32*np.exp(-((XX-450)/40)**2-((YY-780)/60)**2)+.34*np.exp(-((XX-740)/46)**2-((YY-776)/50)**2)+.34*np.exp(-((XX-606)/110)**2-((YY-748)/16)**2)+.4*sm(820,900,YY);C=C*(1-np.clip(bu,0,.75)[...,None]*(1-.25*esa('#5a4ab0')));return posa(C,m,10,1606,(10,18,16,.6))
def segni():
    s=''
    for q,w in PIEG:s+=brush(q,w,.2,.45,INK,.95)
    for q,w in CREPA:
        for i in range(len(q)-1):s+=brush([q[i],((q[i][0]+q[i+1][0])/2,(q[i][1]+q[i+1][1])/2),q[i+1]],w*(1-.5*i/len(q)),.10,.10)
    s+=shape([(572,722),(582,713),(597,719),(593,731),(580,733)],'#0c050c')+shape([(620,719),(634,712),(646,721),(637,732),(624,730)],'#0c050c')+brush([(588,734),(608,743),(627,733)],5,.2,.2)+brush([(598,752),(596,764)],3.6,.1,.7)+brush([(617,751),(620,763)],3.6,.1,.7)
    for x,y,a in BUC:
        el=lambda g,z=1.:(x+a*z*math.cos(g),y+a*.8*z*math.sin(g));s+=brush([el(g) for g in np.linspace(-3.3,.25,9)],min(5,2.2+a*.13),.3,.3)+brush([el(g,1.02) for g in np.linspace(.5,2.6,7)],2.,.3,.3,'#eef0ff',.7)
        for j in range(int(a/3)):g=-2.9+j*2.7/max(1,int(a/3));s+=brush([el(g,.95),el(g,.70),el(g+.1,.42)],2.4,.03,.9)
    R=random.Random(3)
    for k in range(20):t=k/19;y=560+t*230;x=float(np.interp(y,[500,548,600,656,716,770,830],[404,412,396,392,410,430,446]))+4;l=R.uniform(10,26);s+=brush([(x,y),(x+l*.5,y+3),(x+l,y+7)],3.8,.03,.9,INK,.85)
    for k in range(9):y=620+k*12;x=780-k*1.2;l=R.uniform(16,34);s+=brush([(x,y),(x-l*.5,y+4),(x-l,y+9)],4.2,.03,.9)   # la guancia tesa dal topo
    for k in range(7):x=572+k*3;y=600+k*13;l=R.uniform(10,20);s+=brush([(640+k*2,y),(640+k*2-l*.5,y+3),(640+k*2-l,y+5)],3.6,.03,.9,INK,.85)   # il lato in ombra del naso
    return clip(cr(TE_,True,4),s)
# ═══ L'OCCHIO: pesante, guarda di lato chi gli sta in casa
def occhio():
    x,y=OX,OY;A=[(x-56,y+7),(x-34,y-9),(x-4,y-15),(x+28,y-12),(x+53,y+5),(x+34,y+22),(x+2,y+27),(x-30,y+21)];D=cr(A,True,8);m=masc(D);r=np.hypot((XX-x)/60,(YY-y+2)/52);H=np.sqrt(np.clip(1-r*r,0,1))*46;ix,iy,ri=x+21,y+2,21;d=np.hypot(XX-ix,(YY-iy)*1.03);an=np.arctan2(YY-iy,XX-ix);iri=sm(ri+1.5,ri-1.5,d+np.sin(an*9)*.5);pu=sm(9.5,7.6,d);fib=.5+.5*np.sin(an*30+d*.5)
    p=fondi(('#f4eede','#b9a9a4','#4c3448'),('#d89088','#8a3c48','#2c1020'),np.clip(sm(24,62,d)*.8+.2*rm_(9,1620),0,1));p=fondi(p,('#e2ecc4','#8a9a62','#262f1c'),iri*(.6+.4*fib));p=fondi(p,('#0a0a14',)*3,pu);C=luci(H,p,base=.44,forza=.5,cavo=0,seme=1621);om=sfoca(np.roll(1-m,10,0),7);C=C*(1-np.clip(om*1.35,0,.82))[...,None];s=immagine(C,m);R=random.Random(21);v=''
    for k in range(15):g=R.uniform(0,6.28);e=[(x+math.cos(g)*55,y+math.sin(g)*25),(ix+math.cos(g+.2)*36,iy+math.sin(g+.2)*24),(ix+math.cos(g+.05)*26,iy+math.sin(g+.05)*22)];v+=brush(e,2.6,.02,.8,'#a02434',.8)
    s+=clip(D,v+brush([(ix+ri*math.cos(g),iy+ri*.97*math.sin(g)) for g in np.linspace(0,6.6,24)],3.8,.05,.05,INK,.9)+f'<ellipse cx="{ix-8}" cy="{iy-3}" rx="5" ry="4" fill="#fff" opacity=".95"/>')+brush(A[:5],14,.10,.10)+brush(A[4:]+[A[0]],5.5,.15,.15)+brush([(a+1,b+5) for a,b in A[4:]+[A[0]]],3,.25,.25,'#e8b0a8',.8)
    s+=brush([(x-54,y-8),(x-30,y-28),(x,y-35),(x+32,y-30),(x+56,y-8)],5.4,.2,.25)
    for k in range(8):t=(k+1)/9;q=at(cr(A[:5],False),t);s+=brush([(q[0],q[1]-5),(q[0]+(t-.5)*6,q[1]-10),(q[0]+(t-.5)*12,q[1]-15)],3,.05,.9,INK,.85)
    return s
# ═══ IL TOPO, visto di faccia, e la sua zampa
def ratto():
    b=''
    # il ratto, nell'ombra: magro, un orecchio mangiato, gli incisivi fuori
    for i,E in enumerate(([(664,556),(646,546),(636,528),(644,510),(662,508),(676,520),(682,538)],[(722,538),(728,518),(738,508),(744,516),(752,508),(762,522),(756,534),(764,544),(744,558)])):
        e=masc(cr(E,True,4));x,y=((660,530),(744,532))[i];H=gonfia(e,10,140);bozza(H,x,y+3,13,14,-13,0,2.4);r=np.hypot(XX-x,YY-y-3)/19;b+=posa(luci(H,fondi(('#c08a88','#6e3c4a','#200c18'),TOPO,sm(.55,1.0,r)),base=.20,forza=.50,seme=1631,viola=.2),e,4.4,1632,(2,5,5,.7))
    h=masc(cr([(658,564),(664,544),(682,530),(702,527),(724,530),(740,544),(744,564),(732,580),(722,596),(712,608),(700,611),(688,608),(678,596),(668,580)],True,5));H=gonfia(h,34,420)+rm_(3,1633)*1.2+rm_(6,1634)*1.0;bozza(H,700,594,17,17,20,0,2.4);bozza(H,680,560,12,9,-12,16,2.4);bozza(H,722,560,12,9,-12,-16,2.4);bozza(H,680,548,16,6,8,18,2.4);bozza(H,722,548,16,6,8,-18,2.4);solco(H,[(700,534),(701,552),(700,574)],3,5,3,.2,.3)
    b+=posa(luci(H,fondi(('#b4aab0','#5a5260','#120e1a'),MUS,.15),base=.14,forza=.62,cavo=.06,seme=1635,viola=.35),h,4.6,1636,(3,6,6,.7));R=random.Random(1637)
    for k in range(150):   # pelo ispido, dal naso all'indietro
        a=R.uniform(0,6.28);u=R.uniform(.2,.96);x,y=701+42*u*math.cos(a),566+38*u*math.sin(a);e=math.atan2(y-600,x-701);l=R.uniform(6,13)
        if math.hypot((x-680)/1.2,y-560)>10 and math.hypot((x-722)/1.2,y-560)>10 and y<592:b+=brush([(x,y),(x+math.cos(e)*l*.5,y+math.sin(e)*l*.5),(x+math.cos(e)*l,y+math.sin(e)*l)],2.2,.05,.9,(INK,INK,'#9890a0')[k%3],.85)
    for v,(x,y) in((1,(680,560)),(-1,(722,560))):   # occhi: piccoli, gialli, sotto un ciglio basso
        g=lambda a,c:(x+v*a,y+c);b+=sf(x,y,15,11,'#ffb52e',.42,3)+shape([g(-13,-5),g(-3,-6),g(8,-1),g(13,5),g(4,8),g(-7,6)],INK)+shape([g(-9.5,-2.5),g(-2,-3.6),g(6,.6),g(9.5,4),g(3,5.6),g(-5.5,4)],'#ffcf3c')+shape([g(-6,0),g(0,-.6),g(5,2.4),g(1,4)],'#fff2a8','opacity=".8"')+f'<ellipse cx="{x-.5}" cy="{y+1.2}" rx="2" ry="3.400" fill="{INK}"/><circle cx="{x-3.4}" cy="{y-.6}" r="1.300" fill="#fff"/>'+brush([g(-17,-11),g(-4,-10),g(9,-4),g(16,3)],5,.2,.35)+brush([g(-11,9),g(0,12),g(10,9)],2.2,.3,.4,INK,.9)
    for x0 in(694.5,700.5):b+=shape([(x0,607),(x0+5.4,607),(x0+4.8,620),(x0+2.6,622),(x0+.4,619)],'#e8c878',f'stroke="{INK}" stroke-width="1.900"')
    b+=shape([(691,599),(696,595),(701,597),(706,595),(711,599),(708,606),(701,609),(694,606)],'#a85868',f'stroke="{INK}" stroke-width="2.400"')+f'<ellipse cx="698" cy="599" rx="3" ry="1.500" fill="#f0b8bc"/><circle cx="696.400" cy="603.500" r="1.500" fill="{INK}"/><circle cx="705.600" cy="603.500" r="1.500" fill="{INK}"/>'+brush([(701,608),(701,612),(694,615)],2.2,.1,.5)+brush([(701,612),(708,615)],2.2,.1,.5)
    for a,l in((-.34,34),(-.05,44),(.24,38)):
        for v in(-1,1):b+=brush([(701+v*10,604),(701+v*(10+l*.5),602+math.sin(a)*l*.5-4),(701+v*(10+l),605+math.sin(a)*l)],1.8,.05,.6,'#cfc6d4',.8)
    return b
def zampa():
    s=''
    # la zampa sull'orlo: dita d'osso e pelle, unghie piantate nella pietra
    for k,(x,y,l,d) in enumerate(((634,590,25,-7),(647,600,29,-4),(661,607,28,0),(674,609,23,4))):
        P=[(x+7-d*.3,y-7),(x+2,y+2),(x+d*.35,y+l*.55),(x+d,y+l)];H,mm,t,u=tubo_h(P,lambda t:10.6*(1-.24*t+.34*math.exp(-((t-.30)/.10)**2)+.22*math.exp(-((t-.66)/.08)**2)),1.);H=np.maximum(H,0)+rm_(2.4,1650+k)*.5;e=d*.05
        s+=shape([(x+d-4.4,y+l-3),(x+d+4.4,y+l-3),(x+d*1.25+3,y+l+6),(x+d*1.6,y+l+15),(x+d*1.25-3,y+l+6)],'#e8dab8',f'stroke="{INK}" stroke-width="2.600"')+posa(luci(H,fondi(ROSA,TOPO,.25),base=.33,forza=.62,cavo=.05,seme=1640+k,bagno=.15,luc=20),mm,4,1645+k,(4,6,5,.65))
        for z in(.24,.36,.62,.70):q=at(cr(P,False),z);s+=brush([(q[0]-4.6,q[1]-.6),(q[0],q[1]+1.2),(q[0]+4.6,q[1]-.6)],2,.2,.2,INK,.85)
    return s
# ═══ LA TANA: l'orbita vuota, e chi ci abita
def tana():
    D=cr(TANA,True,3);m=masc(D);s=nero((sfoca(m,4)-.16)*6);C=rampa(('#5c4668','#22162e','#07040c'),np.clip(.62-.55*(1-QT)-.25*sm(TY+20,TY-50,YY)+.05*rm_(6,1630),0,1));s+=immagine(C,m)
    b=ratto()
    om=np.clip(sfoca(np.roll(1-m,10,0),9)*1.35,0,.90)*m;s+=clip(D,b)+nero(om,'#06030a')
    # lo spessore della pietra: prende luce in basso a destra, dove guarda la lampada
    sp=np.clip(m-np.roll(np.roll(m,-7,0),-6,1),0,1);H,_=forma();s+=immagine(luci(rm_(5,1638)*3+rm_(2.4,1639)*1.2,SASSO,base=.44,forza=.42,seme=1639),sfoca(sp,.8))
    im=np.roll(np.roll(m,-7,0),-6,1)*m;s+=nero(np.clip((sfoca(im,1.4)*(1-sfoca(im,1.4))*4-.45)*2.4,0,1)*sfoca(sp,3)*3)
    for i in range(len(TANA)):   # l'orlo, a tratti di forza diversa
        a,c=TANA[i],TANA[(i+1)%len(TANA)];lu=(c[0]+a[0])/2<TX and (c[1]+a[1])/2<TY+20;s+=brush([a,((a[0]+c[0])/2,(a[1]+c[1])/2),c],8.5 if lu else 5,.0,.0,mn=.7)
    for q,w in(([(626,532),(612,520),(604,524),(592,514)],5),([(748,614),(760,628),(756,644),(766,656)],5),([(702,628),(706,642),(698,654),(702,668)],4.6),([(646,516),(638,500),(642,488)],4)):s+=brush(q[:2],w,.0,.1,mn=.5)+brush(q[1:],w*.7,.05,.8)
    return s+zampa()
# ═══ LA BOCCA chiusa, con la coda che esce
LS=[(508,800),(544,785),(584,778),(607,783),(632,778),(668,785),(706,803)];LG=[(512,803),(552,808),(606,806),(656,808),(702,806)]
def labbro(P,W,q):
    H,m,t,u=tubo_h(P,W,.8);H=np.maximum(H,0)+np.sin(t*92+u*2)*1.2+rm_(5,q)*1.2;s=posa(luci(H,fondi(CARNE,SASSO,np.clip(.52+.3*rm_(16,q+1),0,1)),base=.34,forza=.62,cavo=.03,seme=q+2,bagno=.18,luc=22,viola=.15),m,4.6,q+1,(3,6,6,.5));C_=cr(P,False);R=random.Random(q)
    for k in range(13):g=.10+k*.066;a=at(C_,g);w=W(g)*.46;s+=brush([(a[0],a[1]-w),(a[0]+R.uniform(-3,3),a[1]),(a[0]+R.uniform(-3,3),a[1]+w*.8)],3,.1,.6,INK,.75)
    return s
def sotto():return labbro([(x,y+6) for x,y in LG],lambda t:6+19*math.sin(math.pi*t)**.8,1650)+brush([(504,806),(540,798),(582,793),(607,797),(636,793),(672,797),(710,810)],9,.12,.12)+shape([(640,792),(660,787),(684,792),(690,803),(676,812),(652,812),(640,803)],'#0a0409')
def sopra():return labbro(LS,lambda t:6+13*math.sin(math.pi*t)**.7,1655)
CODA=[(660,784),(668,812),(700,852),(712,900),(684,944),(630,962),(588,950),(576,920),(598,902)]
def coda():
    W=lambda t:27*(1-t*.80)+3;H,m,t,u=tubo_h(CODA,W,.95);H=np.maximum(H,0);H=H+np.sin(t*142+u*1.2)*1.5*m+rm_(4,1660)*.7;C=luci(H,fondi(ROSA,TOPO,np.clip(.10+.25*rm_(14,1661)+.25*t,0,1)),base=.36,forza=.64,cavo=.05,seme=1662,bagno=.2,luc=22,viola=.22);C=C*(1-(.6*sm(.05,.0,t))[...,None]);s=posa(C,m,7,1663,(8,14,8,.75));C_=cr(CODA,False,16)
    for k in range(38):g=.04+k*.0245;a=at(C_,g);b=at(C_,min(1,g+.01));dx,dy=b[0]-a[0],b[1]-a[1];n=math.hypot(dx,dy) or 1;w=W(g)*.5;s+=brush([(a[0]-dy/n*w,a[1]+dx/n*w),(a[0]+dx/n*w*.35,a[1]+dy/n*w*.35),(a[0]+dy/n*w,a[1]-dx/n*w)],2.6,.1,.7,INK,.8)
    return s
# ═══ LA VALIGIA
VAL=[(240,946),(300,940),(600,944),(900,939),(958,945),(964,970),(958,1044),(950,1100),(932,1126),(600,1131),(268,1127),(250,1102),(242,1044),(236,970)]
def dietro():   # il fondo e l'orlo di dietro
    m=masc(cr([(262,950),(266,922),(288,902),(340,892),(600,889),(862,892),(914,902),(934,922),(940,950)],False,6));s=immagine(np.zeros((N,N,3),np.float32)+esa('#1a1018'),m);H,mm,t,u=tubo_h([(246,948),(262,900),(330,884),(600,880),(872,884),(942,900),(956,948)],lambda t:24,.85);H=np.maximum(H,0)+rm_(7,1700)*1.4;return posa(luci(H,CUOIO,base=.26,forza=.6,cavo=.04,seme=1701,viola=.2),mm,8,1702,(6,12,12,.5))+s
luna_pezzi.LET['C']=[[(.95,.16),(.5,0),(.05,.3),(.05,.7),(.5,1),(.95,.84)]]
def parole(t):   # centrate tra le due cinghie, ogni lettera col suo spazio
    L=[.62 if c==' ' else .55 if c=='I' else 1.12 if c=='M' else 1. for c in t];u=min(33.8,404/(sum(L)-.3));x0=603-u*(sum(L)-.3)/2;cu=[sum(L[:i]) for i in range(len(L)+1)]
    def f(a,b):i=min(len(t)-1,max(0,int(a+.06)));z=a-i;return (x0+u*(cu[i]+z-(.20 if t[i]=='I' else 0)),1064+b*36+math.sin(a*.9)*2)
    return scritta(t,f,7.2*min(1,u/31),1).replace('#efe4cc','#f0e2c0')
def valigia():
    m=masc(cr(VAL,True,4));H=gonfia(m,46,800)+rm_(34,1710)*4+rm_(9,1711)*.8+rm_(2.8,1712)*.7;pi=(([(420,962),(448,1000),(438,1046)],5),([(700,966),(720,1010),(760,1030)],5),([(470,1118),(500,1086),(560,1078)],4.4),([(890,980),(912,1030),(900,1080)],5),([(262,1010),(300,1030),(330,1024)],5))
    for q,w in pi:solco(H,q,w,8,5,.2,.6)
    us=np.clip(.10+.42*rm_(22,1713)+.55*sm(1086,1128,YY)*0+.5*np.exp(-((YY-960)/14)**2),0,1);C=luci(H,fondi(CUOIO,('#dcc0a4','#94705c','#2e1c20'),us*.7),base=.31,forza=.62,cavo=.030,seme=1714,bagno=.16,luc=18,viola=.24);C=C*(1-(.40*sm(1066,1128,YY)+.22*sm(780,960,XX))[...,None]);s=posa(C,m,10,1715,(8,12,12,.5))
    for q,w in pi:s+=brush(q,w*.8,.1,.7,INK,.85)
    R=random.Random(1716)
    for k in range(38):x=950-k*2.2;y=970+R.uniform(0,150);l=R.uniform(16,46);s+=clip(cr(VAL,True,4),brush([(958,y),(958-l*.5,y+3),(958-l,y+4)],4.4,.03,.9))
    for k in range(34):x=R.uniform(300,920);y=1124-R.uniform(0,22)*R.random();l=R.uniform(14,40);s+=brush([(x-l,y-1),(x,y),(x+l,y-1)],3.4,.4,.4,INK,.9)
    for k in range(16):x=R.uniform(270,930);y=R.uniform(980,1110);l=R.uniform(5,16);s+=brush([(x,y),(x+l*.5,y+R.uniform(-3,3)),(x+l,y+R.uniform(-5,5))],2.4,.2,.6,'#e0b898',.55)   # graffi
    # angoli di ferro
    for i,P in enumerate(([(238,1050),(262,1046),(290,1064),(306,1096),(308,1130),(266,1128),(248,1102)],[(964,1046),(938,1044),(912,1062),(896,1094),(892,1129),(934,1127),(952,1100)],[(236,964),(238,944),(300,939),(304,960),(284,984),(258,996),(238,996)],[(964,966),(960,943),(900,938),(896,960),(918,986),(944,996),(964,994)])):
        a=masc(cr(P,True,4));h=gonfia(a,12,130)+rm_(8,1720+i)*2+rm_(3,1724+i);s+=posa(luci(h,fondi(FERRO,RUGG,np.clip(.10+.5*rm_(14,1728+i),0,1)),base=.30-.05*(i%2),forza=.64,seme=1732+i,bagno=.3,luc=20,viola=.2),a,6,1736+i,(3,7,6,.6));cx,cy=sum(p[0] for p in P)/len(P),sum(p[1] for p in P)/len(P)
        for u,v in((-.36,-.2),(.34,.30)):x,y=cx+u*44,cy+v*52;s+=f'<circle cx="{x:.1f}" cy="{y:.1f}" r="5.600" fill="{INK}"/><circle cx="{x-1:.1f}" cy="{y-1.2:.1f}" r="3.400" fill="#c8b0a8"/>'
    # le cinghie, con le fibbie
    for i,(x0,x1) in enumerate(((344,384),(822,862))):
        P=[(x0,938),(x1,937),(x1+2,1000),(x1,1064),(x1-1,1130),(x0+1,1130),(x0-2,1064),(x0+1,1000)];a=masc(cr(P,True,4));h=gonfia(a,9,110)+rm_(9,1740+i)*1.8+rm_(3,1742+i)*.8;s+=posa(luci(h,('#a88478','#4a2c34','#150a14'),base=.33-.05*i,forza=.62,seme=1744+i,bagno=.2,luc=18,viola=.2),a,6,1746+i,(4,8,7,.65))
        for k in range(12):
            for e in(5,-5):x=(x0 if e>0 else x1)+e;y=952+k*15;s+=brush([(x,y),(x+.6,y+4),(x,y+8)],2.6,.2,.2,'#d8b898',.8)
        for y in(1046,1070,1094):s+=f'<ellipse cx="{(x0+x1)/2}" cy="{y}" rx="3.600" ry="3" fill="{INK}"/>'
        F=[(x0-11,980),(x1+11,979),(x1+12,1022),(x0-10,1023)];h=np.full((N,N),-1.,np.float32);a=np.zeros((N,N),np.float32)
        for j in range(4):hh,mm,_,_=tubo_h([F[j],((F[j][0]+F[(j+1)%4][0])/2,(F[j][1]+F[(j+1)%4][1])/2),F[(j+1)%4]],lambda t:9.5,.9);h=np.maximum(h,hh);a=np.maximum(a,mm)
        s+=posa(luci(np.maximum(h,0)+rm_(4,1750+i)*.7,fondi(OTTONE,RUGG,np.clip(.1+.5*rm_(12,1752+i),0,1)),base=.34,forza=.64,seme=1754+i,bagno=.45,luc=20,viola=.1),a,5,1756+i,(3,6,5,.7));hh,mm,_,_=tubo_h([(x0-6,1001),((x0+x1)/2,997),(x1+8,1001)],lambda t:7*(1-.3*t),.9);s+=posa(luci(np.maximum(hh,0),OTTONE,base=.36,forza=.6,seme=1758,bagno=.4,luc=20),mm,4,1759,(2,5,4,.7))
    # l'orlo
    H,mm,t,u=tubo_h([(240,950),(420,945),(600,949),(780,944),(960,949)],lambda t:23,.8);H=np.maximum(H,0)+rm_(8,1760)*1.4+rm_(3,1761)*.6;s+=posa(luci(H,fondi(FERRO,RUGG,np.clip(.02+.55*rm_(20,1762),0,1)),base=.38,forza=.60,seme=1763,bagno=.32,luc=20,viola=.2),mm,7,1764,(3,9,7,.6))
    # la maniglia, consumata dalle mani
    P=[(528,984),(534,1016),(562,1034),(606,1037),(650,1034),(676,1016),(682,983)];H,mm,t,u=tubo_h(P,lambda t:17+7*math.sin(math.pi*t),.9);H=np.maximum(H,0)+rm_(5,1770)*1.0;s+=posa(luci(H,fondi(('#a88478','#4a2c34','#150a14'),('#dcc0a4','#94705c','#2e1c20'),np.exp(-((t-.5)/.2)**2)*.8),base=.34,forza=.64,seme=1771,bagno=.25,luc=20,viola=.2),mm,6.4,1772,(4,10,7,.7))
    for k in range(17):a=at(cr(P,False),.14+k*.045);s+=brush([(a[0],a[1]+9),(a[0]-2,a[1]+4),(a[0]-3,a[1]-1)],2.6,.04,.9,INK,.85)
    for x in(528,682):a=masc(cr([(x-17,974),(x+17,973),(x+15,996),(x,1002),(x-15,996)],True,4));s+=posa(luci(gonfia(a,8,70)+rm_(4,1775)*.8,fondi(OTTONE,RUGG,.3),base=.34,forza=.62,seme=1776,bagno=.35,luc=20),a,5,1777,(3,6,5,.6))+f'<circle cx="{x}" cy="984" r="5" fill="{INK}"/><circle cx="{x-1}" cy="982.800" r="3" fill="#e8c890"/>'
    f=lambda a,b:(404+(a if a<5 else a-.35 if a<11 else a-.55)*33.8,1064+b*36+math.sin(a*.9)*2);random.seed(77)
    if SCR:s+=parole(SCR)
    else:s+=scritta('PARTO DOMANI',f,7.2,1).replace('#efe4cc','#f0e2c0')
    
    return s
PARTI=[dietro,steli,testa,segni,isole,occhio,ciglio,tana,sotto,cappa,valigia,assaggio,barba,coda,sopra]
def fai(k):
    import pezzi;pezzi.nid[0]=5000000+k*3000;random.seed(1900+k);return PARTI[k]()
if __name__=='__main__':
    from multiprocessing import Pool
    with Pool(4) as p:salva('strati/muschio.svg',1200,1200,''.join(p.map(fai,range(len(PARTI)),chunksize=1)))
