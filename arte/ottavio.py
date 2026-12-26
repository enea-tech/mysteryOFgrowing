# Ottavio Watt: l'elettricista della Palude. Una lucciola che si tiene in mano la coda accesa, come una torcia. La corrente a tutta la Palude la da' lui, da un cavo cucito nel collo: per questo e' sempre stanco
import sys
from resina import *
from resina import _n
from valvola import liscio
random.seed(909)
OT=('#b6ae88','#66624c','#1b1523');CH=('#6a5452','#2e2030','#0e0914');GU=('#c08a78','#764440','#26101e');LV=('#9a88a0','#4c3e58','#170f26')   # pelle di falena, corazza scura, carne arrossata, livido
SC_=('#d8743a','#86301f','#240c18');OR_G=('#e2ba78','#a06a3c','#3a1c22');NE=('#4c3a48','#1c1220','#08050c')   # scudo arancio, orlo chiaro, macchia nera
TU=('#7f90a8','#38475f','#0e1120');GO=('#6a6470','#262230','#0a0810');OTN=('#e0b868','#8a5a28','#26121a')   # tuta da lavoro, gomma, ottone
LC,LZ=(930,574),250.;GL=np.array([1.,.97,.36],np.float32)   # il filamento: tutta la luce viene da qui
DL=lambda:np.hypot(XX-LC[0],YY-LC[1])
def allarga(m,k):   # la sagoma m proiettata lontano dal filamento
    return np.asarray(Image.fromarray(m.astype(np.float32),'F').transform((N,N),Image.AFFINE,(1/k,0,LC[0]*(1-1/k),0,1/k,LC[1]*(1-1/k)),Image.BILINEAR))
def buio(H,zl=LZ,passi=28,fino=.5,q=3,dur=9.):   # ombre portate: da ogni punto si risale verso il filamento e si guarda se qualcosa copre
    h=np.ascontiguousarray(sfoca(H,1.4)[::q,::q].astype(np.float32));n=h.shape[0];im=Image.fromarray(h,'F');o=np.full_like(h,-1e3)
    for t in np.linspace(.012,fino,passi):o=np.maximum(o,np.asarray(im.transform((n,n),Image.AFFINE,(1-t,0,LC[0]/q*t,0,1-t,LC[1]/q*t),Image.BILINEAR))-(h+(zl-h)*t))
    return sfoca(np.asarray(Image.fromarray(1-sm(0,dur,o)).resize((N,N),Image.BILINEAR)),2.2)
def rendi(H,m,p,base=.25,forza=.44,lampo=1.,bagno=.35,luc=30,copre=None,zl=LZ,cavo=.036,scuro=None,seme=1,viola=.42,ombre=True,alb=.84,dur=9.):   # luna viola e fredda da sinistra, coda accesa da destra
    H=riempi(H,m);C=luci(H,p,base=base,forza=forza,cavo=cavo,grana=.010,seme=seme,scuro=scuro);nx,ny,nz=normali(sfoca(H,1.4));k=(np.clip((-nx*.9-ny*.15-.34)/.5,0,1)*viola)[...,None];C=C+(1-C)*k*esa('#7a5cf0')
    dx,dy=LC[0]-XX,LC[1]-YY;r=np.sqrt(dx*dx+dy*dy+zl*zl);lx,ly,lz=dx/r,dy/r,zl/r;K=np.clip(nx*lx+ny*ly+nz*lz+.03,0,1)*np.exp(-(np.maximum(0,r-190)/420)**1.5)*lampo*1.85;s=buio(H,zl,dur=dur) if ombre else 1.
    if copre is not None:s=s*(1-copre)
    K=K*(.10+.90*s);A=rampa(p,np.zeros((N,N),np.float32)+alb);C=1-(1-C)*(1-np.clip(A*GL*K[...,None]*1.12,0,1));hx,hy,hz=lx,ly,lz+1;h=np.sqrt(hx*hx+hy*hy+hz*hz);sp=np.clip((nx*hx+ny*hy+nz*hz)/h,0,1)**luc*bagno*s*np.exp(-np.maximum(0,r-150)/480)*np.clip(.7+.3*rm_(9,seme+5),.2,1);C=1-(1-C)*(1-np.clip(sp[...,None]*np.array([1.,1.,.72],np.float32),0,1))
    bo=(.55*(1-sm(.58,.985,sfoca(m,5))))[...,None];return C*(1-bo)+esa('#150a18')*bo
def posa(C,m,w=7,seme=1,omb=(8,14,10,.6)):return (ombra(m,*omb) if omb else '')+contorno(m,w,seme)+immagine(C,m,1)
spec=lambda P:[(1020-x,y) for x,y in P]
# ═══ LA TESTA
TESTA=[(510,192),(588,200),(650,236),(688,300),(700,380),(697,452),(688,516),(676,572),(656,630),(630,690),(598,742),(556,776),(510,786),(464,776),(424,742),(392,690),(366,630),(346,572),(334,516),(325,452),(322,380),(334,300),(370,236),(432,200)]
LEN=[(413,432,91),(609,430,93)];OCL=[(413,446,66,10,-1),(609,444,67,-9,1)];APRE=(.66,.40)
BOC=[(424,692),(444,672),(474,664),(510,668),(546,663),(576,671),(598,690)]
ANT=[([(458,270),(444,208),(408,130),(346,70),(272,48),(206,74),(168,132),(160,200)],1),([(562,270),(576,208),(614,124),(674,62),(744,42),(808,70),(842,122),(852,158),(836,186),(818,232)],2)]
NA=11
def w_ant(t):
    if t<.13:return 27-4*t/.13+34*math.exp(-(t/.052)**2)-9*math.exp(-((t-.128)/.012)**2)
    q=(t-.13)/.87;f=q*NA%1;return (26-11*q)*(.52+.56*f**1.25)*(1 if q<.97 else .8)
def denti(P,lato):   # a ogni articolo una punta, verso fuori: (posizione, tubo)
    Q=cr(P,False,20)
    for i in range(NA):
        t=.13+.87*(i+.80)/NA;x,y=at(Q,t);x1,y1=at(Q,min(1,t+.012));l=math.hypot(x1-x,y1-y);a,b=(x1-x)/l,(y1-y)/l;n=(-b,a) if lato==1 else (b,-a);w=(25-11*(t-.13)/.87);yield t,tubo_h([(x,y),(x+n[0]*w*.55+a*w*.10,y+n[1]*w*.55+b*w*.10),(x+n[0]*w*1.14+a*w*.72,y+n[1]*w*1.14+b*w*.72)],lambda k,w=w:w*(.74-.62*k),.9,6)
PAL=[([(488,599),(464,604),(442,626),(434,664),(442,704),(432,744)],20),([(532,599),(557,604),(580,628),(590,668),(580,710),(592,750)],20)]
RUGH=[([(396,304),(440,290),(494,295),(548,286),(588,290)],7,10,7),([(434,329),(478,319),(522,326),(572,316),(618,327)],7,10,6),([(486,268),(518,272),(552,266)],5,6,4),([(470,566),(444,584),(412,630),(398,692)],9,14,-11),([(550,566),(576,584),(608,630),(622,692)],9,14,11),([(356,566),(382,600),(386,652)],8,10,8),([(664,566),(638,600),(634,652)],8,10,-8)]
def w_ant(t):k=min(1,t/.16);return (31-18*t)*(1-.26*k+.34*k*abs(math.sin(math.pi*(t*10.5+.12)))**.7)+30*math.exp(-(t/.055)**2)
def w_pal(w):return lambda t:w*(1-.42*t)*(.80+.26*math.exp(-((t-.30)/.07)**2)+.26*math.exp(-((t-.64)/.07)**2)+.20*math.exp(-((t-.96)/.08)**2))
def scolpita():
    mt=masc(cr(TESTA,True));H=gonfia(mt,150);b=lambda *a,**q:bozza(H,*a,**q)
    b(510,286,140,62,20);b(422,350,80,24,24,8);b(598,350,80,24,24,-8);b(510,352,26,40,-10);b(414,436,74,60,-26);b(608,434,74,60,-26)
    b(510,462,25,92,44);b(510,560,32,28,38);b(484,570,17,14,17);b(537,570,17,14,17);b(510,592,30,9,-14)
    b(372,548,44,30,32,24);b(650,548,44,30,32,-24);b(392,636,34,56,-30);b(630,636,34,56,-30);b(510,648,84,40,22);b(510,748,56,30,30);b(510,712,50,12,-12)
    for q in RUGH:solco(H,*q,a=.35,b=.45)
    solco(H,[(510,196),(512,224),(508,256)],5,10,0,.2,.6)   # la sutura della muta: la fronte si e' gia' aperta una volta
    solco(H,BOC,5.5,20,0,.18,.18);b(510,686,58,11,11);b(510,652,70,9,8)
    solco(H,[(448,700),(456,740),(476,776)],4.5,11,0,.25,.35);solco(H,[(574,700),(566,740),(546,776)],4.5,11,0,.25,.35)   # la mandibola e' un pezzo solo che scende
    for x in(488,533):b(x,577,8,5.5,-13,12 if x<510 else -12)
    M=mt.copy();par=np.zeros((N,N),np.float32);nod=par.copy();Hb=sfoca(H,14)
    for P,w in PAL:   # palpi: gli fanno da baffi
        h,m,t,u=tubo_h(P,w_pal(w),1.);q=sm(.04,.36,t);h=np.where(m>0,h*1.5*sm(-.02,.30,t)+H*(1-q)+Hb*q+8*q,-1e3);H=np.where(m>0,np.maximum(H,h),H);M=np.maximum(M,m);par=np.maximum(par,m*sm(.10,.40,t));nod=np.maximum(nod,m*(np.exp(-((t-.47)/.022)**2)+np.exp(-((t-.80)/.022)**2)))
    H0=H.copy()
    for P,_l in ANT:   # antenne: nascono dalla fronte, stessa pelle
        bozza(H,P[0][0],P[0][1]+8,46,44,16);h,m,t,u=tubo_h(P,w_ant,.95,20);ba=H0[P[0][1],P[0][0]];su=lambda t:(ba-2)*(1-sm(0,.34,t))+44*sm(0,.34,t);h=np.where(m>0,h+su(t),-1e3)
        for t0,(hd,md,_,_) in denti(P,_l):h=np.maximum(h,np.where(md>0,hd+su(np.float32(t0))-1,-1e3));t=np.where((md>0)&(m<=0),t0,t);m=np.maximum(m,md)
        f=np.mod(np.clip((t-.13)/.87,0,.9999)*NA,1)*(t>.13);kk=8+34*(1-sm(.05,.22,t));H=np.where(m>0,somma(H,h-kk*.25,kk),H);M=np.maximum(M,m);par=np.maximum(par,m*sm(.09,.20,t));g_=np.minimum(f,1-f);nod=np.maximum(nod,m*sfoca(m*(np.exp(-((f-.86)/.10)**2)*(t>.13)),1.3));H-=m*(t>.12)*5*np.exp(-(g_/.07)**2)
    H=np.where(M>.02,np.maximum(H,-4),0);w_=np.clip(sum(1.5*np.exp(-(((XX-P[0][0])/66)**2+((YY-P[0][1]+18)/62)**2)**2) for P,_ in ANT),0,1)*(M>.9);H=H*(1-w_)+sfoca(H*M,7)/np.maximum(sfoca(M,7),.05)*w_;H1=H.copy();g1,i1=squame(8,417,1,1,.5);H=H+(sfoca(g1,1)-1)*1.2*(.3+.9*i1)*(1-par)+rm_(3,5)*.28+rm_(9,6)*.8-nod*2.2
    R=random.Random(12)
    for _ in range(150):   # pori e nei
        x,y=R.uniform(330,690),R.uniform(210,770);r=R.choice((1.8,2.2,2.6,3.4,4.6))
        if mt[int(y),int(x)]>.98:d=np.hypot(XX-x,YY-y)/r;H=H+np.clip(1-d*d,0,1)**.6*r*.7
    return riempi(H,M),riempi(H1,M),M,mt,par,nod,g1
def testa_o():
    H,H0,M,mt,par,nod,gr=scolpita();n1=rm_(30,331)+.5*rm_(11,332);cor=np.clip(sm(300,215,YY+n1*20)+.9*par,0,1)
    p=fondi(OT,('#857f6a','#3e3a42','#120e1c'),sm(.1,1.,n1)*.7);p=fondi(p,LV,np.clip(.5*qq(413,520,80,34)+.5*qq(609,520,80,34)+.4*qq(392,640,40,60)+.4*qq(630,640,40,60)+.25*(1-gr)*mt,0,.85));p=fondi(p,GU,np.clip(.55*qq(510,562,44,34)+.45*qq(510,674,84,16)+.18*qq(374,548,50,30)+.18*qq(648,548,50,30),0,.7));p=fondi(p,CH,cor*.90);p=fondi(p,OR_G,np.clip(nod*.62,0,.62))
    cav=np.clip(sfoca(H0,7)-H0,0,30);C=rendi(H,M,p,base=.24,forza=.46,bagno=.42,luc=26,scuro=cav*.012,seme=3,alb=.84-.30*sfoca(cor,2),dur=14.)
    for P_,w in PAL:_,m_,t_,_=tubo_h(P_,w_pal(w),1.);C=C*(1-(.40*m_*sm(.08,.42,t_))[...,None])
    n=(sfoca(H0,4)-H0-2.7)/2.4;kk=np.clip(n,0,1)[...,None]*M[...,None];C=C*(1-kk*.82)+esa('#150a18')*kk*.82;s=ombra(M,0,12,12,.62,masc(cr(SCU,True)))+contorno(np.maximum(mt,M*(YY>206)),6.4,3)+contorno(M,3.1,4)+immagine(C,M,1);R=random.Random(5)
    for (P_,*_x),w in zip(RUGH,(4.6,4.6,3.4,6.6,6.6,4.6,4.6)):s+=brush(P_,w,.45,.5,j=.12,mn=.02)
    s+=brush([(510,196),(512,224),(508,256)],3.4,.2,.7,mn=.02)+brush(BOC,8,.24,.24,j=.12,mn=.02)+brush([(478,692),(510,697),(544,691)],3.6,.5,.5,mn=.02)+brush([(448,700),(456,740),(474,772)],4,.4,.5,mn=.02)+brush([(574,700),(566,740),(548,772)],4,.4,.5,mn=.02)
    for q in(1,-1):
        X=lambda P:[(510.5+(x-510.5)*q,y) for x,y in P];s+=shape(X([(480,578),(484,572),(492,572),(498,577),(494,581),(486,582)]),'#0c0510')
    s+=brush([(500,588),(511,592),(524,587)],3.6,.5,.5,mn=.02)
    for P,w in PAL:Q=[(x+w*.52*(1-.42*i/5)+1,y+2) for i,(x,y) in enumerate(P)];s+=brush(Q[1:],4,.4,.4,j=.12,mn=.02)+brush([(2*a-c_,b_) for (a,b_),(c_,_) in zip(P,Q)][1:],3,.5,.4,j=.12,mn=.02)+brush([(P[-1][0],P[-1][1]-4),(P[-1][0]-6,P[-1][1]+9)],3.4,.05,.8,'#150a18')+brush([(P[-1][0]+1,P[-1][1]-4),(P[-1][0]+7,P[-1][1]+8)],3.4,.05,.8,'#150a18')   # finiscono in due unghiette
    # setole: barba di due giorni, e pochi peli storti sul cranio
    for _ in range(170):
        a=R.uniform(-.2,3.34);x,y=510+math.cos(a)*R.uniform(70,140)*.95,664+math.sin(a)*R.uniform(40,106)
        if mt[int(min(N-1,y)),int(x)]>.99 and par[int(y),int(x)]<.05 and not(abs(x-510)<66 and 646<y<690):g=math.pi/2+(x-510)*-.004+R.gauss(0,.35);l=R.uniform(6,14);s+=brush([(x,y),(x+math.cos(g)*l*.5,y+math.sin(g)*l*.5),(x+math.cos(g+.3)*l,y+math.sin(g+.3)*l)],2.1,.05,.9,R.choice(('#120a16','#120a16','#c8c2a4')),.8)
    for P,_l in ANT:   # setole corte, in cima a ogni articolo
        Q=cr(P,False,20)
        for i in range(NA):
            t=.13+.87*(i+.92)/NA;x,y=at(Q,min(.995,t));x1,y1=at(Q,min(.985,t)-.012);g0=math.atan2(y-y1,x-x1);w=25-11*(t-.13)/.87
            for q in(-1,1,-1,1,1):g=g0+q*R.uniform(.45,1.0);l=R.uniform(7,13);o=w*.42;xa,ya=x+math.cos(g0+q*1.57)*o,y+math.sin(g0+q*1.57)*o;s+=brush([(xa,ya),(xa+math.cos(g)*l*.5,ya+math.sin(g)*l*.5),(xa+math.cos(g+q*.25)*l,ya+math.sin(g+q*.25)*l)],1.9,.05,.9,'#150a18',.85)
    for P in([(436,196),(446,222),(444,250),(432,278)],[(474,206),(480,228),(492,246)],[(586,190),(574,216),(577,250),(590,278)],[(546,206),(540,228),(528,246)]):s+=brush(P,5,.12,.85,j=.12,mn=.02)   # la piega muore nella fronte
    # una punta s'e' spezzata: nastro da elettricista avvolto stretto, in rilievo
    Q=cr(ANT[1][0],False,20);B=[at(Q,t) for t in(.775,.80,.825,.85,.875)];h,m,t,u=tubo_h(B,lambda k:23-3*k+2*math.sin(k*19),1.);f=np.mod(t*4.6+u*.35,1);h=np.where(m>0,h+3.2*f,0)+rm_(5,271)*.5;s+=ombra(m,2,5,4,.6)+contorno(m,3.8,272)+immagine(rendi(h,m,fondi(('#5c7484','#263644','#0a0c16'),('#8a8c80','#4a4a48','#16141a'),np.clip(rm_(8,273)*.6,0,.6)),base=.28,forza=.5,bagno=.8,luc=20,seme=274,ombre=False),m,1);x,y=B[-1];s+=brush([(x-9,y+1),(x-16,y+9),(x-15,y+20)],4.6,.1,.4,INK)+brush([(x-9,y+1),(x-15,y+9),(x-14,y+17)],2.4,.1,.4,'#4a6070')
    s+=hatch([(330,470),(342,540),(362,600)],[(352,474),(362,536),(378,590)],11,3.2,.06,lo=.4,hi=.95)+hatch([(372,660),(404,716),(444,764)],[(392,650),(420,700),(454,746)],10,3,.06,lo=.4,hi=.95);return s
# ═══ GLI OCCHIALI: fondi di bottiglia, e dietro occhi troppo grandi
def esagoni(x,y,s_):   # celle dell'occhio composto: (distanza dal bordo, numero)
    r=np.array([1.,1.7320508],np.float32);X,Y=x/s_,y/s_;f=lambda X,Y:(np.mod(X,r[0])-.5*r[0],np.mod(Y,r[1])-.5*r[1]);a,b=f(X,Y);c,d=f(X-.5*r[0],Y-.5*r[1]);k=a*a+b*b<c*c+d*d;gx,gy=np.where(k,a,c),np.where(k,b,d);ix,iy=np.round((X-gx)*2),np.round((Y-gy)*2/r[1]);return .5-np.maximum(np.abs(gx)*.5+np.abs(gy)*.8660254,np.abs(gx)),np.mod(np.sin(ix*12.9898+iy*78.233)*43758.5453,1.)
def palp(o,k=1.,g=0):return occhio_q(o,[(-1.04,.16),(-.68,-.14*k+.02),(-.08,-.34*k+.05),(.50,-.26*k+.08),(1.06,.24)]),occhio_q(o,[(1.06,.24),(.62,.54-.12*g),(.02,.64-.2*g),(-.62,.50-.14*g),(-1.04,.16)])
def lente(i,k,look,g=0):
    cx,cy,rl=LEN[i];o=OCL[i];x,y,a,r_,e=o;su,gi=palp(o,k,g);E=masc(cr(su)+cr(gi));ml=np.clip(rl-np.hypot(XX-cx,YY-cy)+.5,0,1);u,v=(XX-cx)/rl,(YY-cy)/rl;rr=np.hypot(u,v)
    H=np.zeros((N,N),np.float32);bozza(H,x,y+4,70,52,44,r_);bozza(H,x,y-34,78,20,16,r_);bozza(H,x-e*6,y+50,62,20,14,-r_)
    PI=[([(-1.18,.02),(-.76,-.56),(-.05,-.74),(.72,-.56),(1.22,.02)],6,13,8*e,5),([(-.95,-.44),(-.40,-.92),(.18,-1.02),(.84,-.80)],5,8,6*e,3.2),([(-1.08,.40),(-.62,.90),(.06,1.06),(.76,.90),(1.16,.44)],6,13,-9*e,4.6),([(-.80,1.02),(-.24,1.34),(.36,1.36),(.88,1.10)],6,9,-7*e,3.4),([(-.70,-.20),(-.20,-.48),(.26,-.50),(.80,-.26)],4,5,3*e,2)]
    for P,w,h,l,_ in PI:solco(H,occhio_q(o,P),w,h,l,.4,.4)
    H+=rm_(8,901+i)*.7+rm_(3,903+i)*.25;p=fondi(OT,LV,np.clip(.55+.35*qq(x,y+44,70,26)+.3*rm_(16,905+i),0,.9));p=fondi(p,GU,.40*qq(x,y+14,76,40));C=rendi(H,np.ones((N,N),np.float32),p,base=.30,forza=.46,bagno=.25,luc=24,zl=130.,seme=31+i,viola=.2)
    # l'occhio
    ix,iy=x+look[0],y+9+look[1];ir=38.;sx,sy=x,y+10;rs=78.;un,vn=(XX-sx)/rs,(YY-sy)/rs;nz=np.sqrt(np.clip(1-un*un-vn*vn,.05,1));l=np.clip(un*.45+vn*.05+nz*.80,0,1);Yp=np.interp(XX,*zip(*sorted(cr(su))));Yg=np.interp(XX,*zip(*sorted(cr(gi))))
    B=rampa(fondi(('#d8cc9a','#94805c','#2c1a22'),('#b0584a','#6a2430','#200a16'),np.clip(sm(.50,1.05,np.abs(XX-x)/a)*.9+.35*rm_(8,911+i),0,1)),.10+.70*l);ven=np.clip(1-np.abs(rm_(10,921+i))*10,0,1)*sm(.42,.85,np.abs(XX-x)/a);B=B*(1-.62*ven[...,None])+esa('#8a1c1c')*(.62*ven)[...,None]
    d=np.hypot(XX-ix,YY-iy);t=d/ir;q=1+.35*t*t;be,num=esagoni((XX-ix)*q,(YY-iy)*q,6.4);X=[0,.34,.52,.76,.94,1.04];W=np.array([esa(c) for c in('#1a0a10','#5a2a14','#c4761e','#a8842a','#4a4a1c','#140e10')]);t2=t+(num-.5)*.16;I=np.stack([np.interp(t2,X,W[:,j]) for j in range(3)],-1).astype(np.float32)*(.62+.75*num)[...,None]*(.42+.58*sm(0,.13,be))[...,None]*(.75+.65*np.clip(un*.9+vn*.9+.2,-.3,.9))[...,None]
    pu=sm(1.10,.86,np.hypot((XX-ix)/12.5,(YY-iy)/14.));I=I*(1-pu[...,None])+esa('#06030a')*pu[...,None];mi=sm(1.04,.965,t)[...,None];B=B*(1-.55*sm(1.34,1.,t)[...,None])*(1-mi)+I*mi
    om=np.exp(-np.maximum(0,YY-Yp-2)/12.)*.84;B=B*(1-om[...,None])+esa('#12060f')*(om*.8)[...,None];B=B*(1-.40*np.exp(-np.maximum(0,Yg-YY)/6.))[...,None];bg=np.exp(-((Yg-YY-3.4)/1.7)**2)*np.clip(.5+rm_(7,941+i),0,1)*sm(.95,.6,np.abs(XX-x)/a);B=1-(1-B)*(1-bg[...,None]*.6*np.array([1,.95,.66],np.float32))
    he=sm(1.2,.6,((XX-ix+13)/6.5)**2+((YY-iy+11)/5)**2);B=1-(1-B)*(1-he[...,None]*.9);C=C*(1-E[...,None])+np.clip(B,0,1)*E[...,None]
    s=immagine(C,ml);cl=''.join(brush(occhio_q(o,P),w,.42,.42,j=.10,mn=.02) for P,_,_,_,w in PI)+brush([(q[0],q[1]+3.2) for q in gi],4.6,.3,.3,'#b87a68',.75)+brush(gi,3.4,.3,.3,'#1c0a14')+brush([(q[0],q[1]-1.5) for q in su],10,.22,.30,'#120811',j=.03)
    _n[0]+=1;s+=f'<clipPath id="ln{_n[0]}"><circle cx="{cx}" cy="{cy}" r="{rl-1}"/></clipPath><g clip-path="url(#ln{_n[0]})">{cl}</g>'
    # il vetro: spesso, verde sul bordo, con i cerchi della molatura; e la coda accesa che ci si specchia
    an=np.arctan2(v,u);s+=tinta_('#0e1c16',np.clip(.74*sm(.60,1.,rr)**1.5,0,1)*ml);an_=0
    for q,z in((.70,.5),(.80,.65),(.895,.8)):
        an_=an_+np.exp(-((rr-q)/.016)**2)*z*np.clip(.35+.85*np.cos(an-.15),.12,1);s+=tinta_('#0a0a10',.42*np.exp(-((rr-q+.026)/.014)**2)*ml)
    s+=tinta_('#e6f0a0',np.clip(an_*.62,0,.8)*ml);c_,s_=math.cos(.22),math.sin(.22);px,py=(u-.56)*c_+(v+.02)*s_,-(u-.56)*s_+(v+.02)*c_;px=px-.30*py*py;f=(px/.105)**2+(py/.33)**2;rf=sm(1.12,.62,f);s+=tinta_('#dcf06a',.40*np.exp(-np.maximum(0,f-.8)/1.6)*ml)+tinta_('#f2ff9a',.90*rf*ml)+tinta_('#fffff0',.95*np.exp(-((px-.02*np.sin(py*52))/.022)**2-(py/.15)**2)*ml)
    s+=tinta_('#c8c0ff',.55*np.exp(-((rr-.80)/.045)**2)*sm(.42,.24,np.abs(an+2.35))*ml)+tinta_('#e0f0a0',.16*sm(.3,1.,rr)*sm(.9,.3,np.abs(an-2.4))*ml);return s
def montatura():   # bachelite nera, mangiata agli angoli
    H=np.full((N,N),-1e3,np.float32);M=np.zeros((N,N),np.float32)
    for cx,cy,rl in LEN:d=np.hypot(XX-cx,YY-cy);u=(d-rl-5)/10.5;m=np.clip((1-np.abs(u))*10.5+.5,0,1);H=np.maximum(H,np.where(m>0,np.sqrt(np.clip(1-u*u,0,1))*14+16,-1e3));M=np.maximum(M,m)
    for P,w in(([(500,414),(511,404),(522,412)],20),([(318,404),(304,398),(296,392)],22),([(706,402),(722,396),(730,390)],22)):h,m,t,u=tubo_h(P,lambda t,w=w:w,.9);H=np.where(m>0,somma(H,h+16,6),H);M=np.maximum(M,m)
    H=np.where(M>.02,np.maximum(H,0),0)+rm_(5,951)*.4+rm_(16,952)*.8;p=fondi(('#5c4a4c','#1e141c','#07040a'),('#8a6448','#3c2420','#140a10'),np.clip(rm_(13,953)*.6-.2,0,.8));return M,rendi(H,M,p,base=.22,forza=.46,bagno=1.2,luc=30,zl=130.,seme=41,ombre=False,alb=.58)
def occhiali(k=1.,look=((-3,1),(3,3)),g=0):
    M,C=montatura();pi=np.maximum.reduce([np.clip(rl+15-np.hypot(XX-cx,YY-cy)+.5,0,1) for cx,cy,rl in LEN]);sh=np.max([allarga(pi,q) for q in(1.02,1.05,1.08)],0)*masc(cr(TESTA,True))
    s=tinta_('#0c0514',np.clip(sfoca(sh,4)*.55,0,.55)*(1-pi))+ombra(pi,2,9,6,.6,masc(cr(TESTA,True)))+contorno(np.maximum(M,pi),5.4,42)+''.join(lente(i,k*APRE[i],look[i],g) for i in(0,1));s+=tinta_('#07040c',np.clip(np.pad(sfoca(M,4),((6,0),(3,0)),mode='edge')[:N,:N]*.9,0,.7)*pi*(1-M))+immagine(C,M,1)
    # il ponte si e' rotto anni fa: nastro
    s+=f'<g transform="translate(511 410) rotate(-5)"><path d="M-19 -15Q0 -21 19 -15L20 11Q0 17 -20 12Z" fill="{INK}" stroke="{INK}" stroke-width="5" stroke-linejoin="round"/><path d="M-18 -14Q0 -20 18 -14L19 10Q0 16 -19 11Z" fill="#2a3a48"/><path d="M-11 -17Q-7 -2 -12 13M0 -18Q4 -2 -1 14M10 -17Q14 0 10 13" stroke="#0a0a12" stroke-width="2.2" fill="none"/><path d="M14 -13Q17 -2 15 9" stroke="#c4dc7a" stroke-width="3" fill="none" opacity=".8"/><path d="M-16 -13Q0 -18 14 -13" stroke="#7a90a4" stroke-width="2" fill="none" opacity=".7"/></g>';return s
# ═══ LO SCUDO: il cappuccio di corazza delle lucciole
SCU=[(510,66),(604,76),(690,114),(758,188),(806,290),(834,400),(852,510),(880,612),(912,706),(916,782),(884,846),(820,892),(700,940),(320,940),(200,892),(136,846),(104,782),(108,706),(140,612),(168,510),(186,400),(214,290),(262,188),(330,114),(416,76)]
CRE=[([(352,250),(300,206),(262,186)],9),([(322,340),(250,318),(192,330)],10),([(318,470),(236,480),(160,520)],10),([(338,600),(240,650),(140,720)],11),([(392,720),(290,800),(196,872)],11)]
CRE+=[(spec(P),w) for P,w in CRE]
CREPA=[(106,772),(134,764),(152,778),(178,762),(204,776),(238,764),(262,770)]
def scudo():
    m=masc(cr(SCU,True));H=gonfia(m,112);s_,d,t,z=lin(cr(SCU,True),130,liscia=False);D=np.full((N,N),130.,np.float32);D[s_]=np.minimum(d,130);D=np.where(m>.5,D,0);lar=17+3.5*rm_(60,200);or_=sm(lar+4,lar-4,D+rm_(7,201)*1.6)
    H=H-8*np.exp(-((D-lar-5)/6)**2)+5*np.exp(-((D-lar-22)/12)**2)+rm_(34,205)*2.6+rm_(4,206)*.25;R=random.Random(6);V=np.zeros((N,N),np.float32)
    for P,w in CRE:solco(H,P,w,-9,0,.35,.35);solco(H,[(x,y+w*1.9) for x,y in P],w*.7,9,0,.35,.35)   # creste
    solco(H,[(510,78),(508,130),(511,186)],9,-10,0,.3,.2)
    for _ in range(1500):   # punteggiatura fitta e irregolare
        x,y=R.uniform(112,910),R.uniform(76,900)
        if D[int(y),int(x)]<26:continue
        r_=R.choice((1.4,1.8,2,2.6));e=int(r_*3)+2;q=np.s_[max(0,int(y)-e):int(y)+e,max(0,int(x)-e):int(x)+e];g=np.hypot(XX[q]-x,YY[q]-y)/r_;H[q]-=np.exp(-g*g)*r_*.8;V[q]=np.maximum(V[q],np.exp(-g*g))
    solco(H,CREPA,4,16,5,.05,.5)
    f=rm_(26,207)*.13+rm_(8,217)*.05;mac=np.maximum(sm(1.12,.62,np.hypot((XX-262)/56,(YY-420+(XX-262)*.6)/128)+f*1.5),sm(1.12,.62,np.hypot((XX-762)/56,(YY-420-(XX-762)*.6)/128)+f*1.5));p=fondi(('#7a5a62','#33202f','#0d0714'),('#5a4a5a','#221a2c','#08060e'),sm(.0,1.,rm_(40,208)+.4*rm_(9,209)));p=fondi(p,('#c4482a','#701a1c','#1e0914'),mac*.86);p=fondi(p,('#d8b878','#8a5c3a','#2c1820'),or_*.88);p=fondi(p,('#3a2028','#180a12','#08040a'),np.clip(V*.6,0,.6))
    from_=masc(cr(TESTA,True));A=np.max([tubo_h(P,w_ant,1.)[1] for P,_ in ANT],0);om=np.max([allarga(from_,k)*(1-.5*(k-1)/.45) for k in np.linspace(1.03,1.45,12)],0);oa=np.max([allarga(A,k)*.75 for k in(1.02,1.04,1.06)],0);C=rendi(H,m,p,base=.22,forza=.44,lampo=1.0,alb=.60,bagno=1.1,luc=26,copre=np.clip(sfoca(np.maximum(om,oa),4)*.92,0,.92),seme=11,ombre=False)
    # l'orlo e' sottile: la coda ci passa attraverso
    tr=or_*np.exp(-DL()/210)*sm(700,800,XX);C=1-(1-C)*(1-(tr*.75)[...,None]*np.array([1.,.72,.26],np.float32));s=posa(C,m,7.5,12,(8,14,12,.55));R=random.Random(3);Q=cr(SCU,True)
    s+=''.join(brush([(x,y+w*1.7) for x,y in P],4.6,.45,.45,j=.12,mn=.02) for P,w in CRE)+brush(CREPA,5,.05,.5,j=.12,mn=.02)
    for k,(x,y) in enumerate(((136,767),(164,771),(194,769),(224,769))):q=(-1)**k*3;s+=brush([(x-3+q,y-15),(x+5,y),(x+2-q,y+15)],6,.12,.12,INK,.9)+brush([(x-4+q,y-14),(x+4,y),(x+1-q,y+14)],3,.12,.12,'#c08a50')+f'<circle cx="{x-3+q}" cy="{y-15}" r="2.6" fill="{INK}"/><circle cx="{x+2-q}" cy="{y+15}" r="2.6" fill="{INK}"/>'   # si e' crepato: l'ha ricucito col filo di rame
    for A,B,n in(([(128,716),(156,612),(186,510),(204,400)],[(162,724),(186,620),(214,516),(230,408)],20),([(124,800),(152,836),(206,872)],[(154,776),(180,810),(224,846)],10)):s+=hatch(A,B,n,3.4,.06,lo=.3,hi=.95)
    return s
def adesivo():   # l'ha staccato da una centralina e se l'e' messo addosso: ci stava bene
    q=[(0,-44),(5,-43),(43,24),(44,31),(38,34),(-37,35),(-44,31),(-42,24),(-5,-43)];s='<g transform="translate(240 590) rotate(-13)">'
    s+=f'<path d="{path([(a+4,b+7) for a,b in q])}" fill="#0c0514" opacity=".6" filter="url(#b1)"/><path d="{path(q)}" fill="{INK}" stroke="{INK}" stroke-width="7" stroke-linejoin="round"/><path d="{path(q)}" fill="#a8822c"/>'+sf(18,14,30,30,'#cdb24e',.6,2)+sf(-30,26,34,20,'#6a4424',.7,2)+f'<path d="M0 -31L31 25H-31Z" fill="none" stroke="#1a0e14" stroke-width="4.4" stroke-linejoin="round"/>'
    s+=shape([(3,-19),(-9,5),(-1,4),(-6,21),(10,-3),(2,-2),(8,-17)],'#1a0e14');s+=brush([(-40,28),(-22,14),(-26,2)],2.4,.3,.5,'#5a3418',.75)+brush([(20,-12),(12,8),(24,30)],2,.4,.4,'#5a3418',.55)+hatch([(-40,30),(-20,-4),(-4,-38)],[(-28,30),(-10,2),(2,-24)],9,2.4,.05,op=.55)+shape([(44,32),(26,36),(38,18)],'#e0cc8c');return s+'</g>'
# ═══ IL CORPO
SPA=[(404,868),(310,888),(214,924),(140,984),(96,1068),(72,1160),(66,1230),(956,1230),(948,1160),(926,1068),(882,984),(808,924),(712,888),(616,868)]
def telaio(m,alto,pg,seme):
    H=gonfia(m,alto)
    for q in pg:solco(H,*q)
    tw=np.sin((XX*.72+YY)*.95+rm_(30,seme+3)*.8);return H+rm_(40,seme)*1.8+rm_(12,seme+1)*1.0+tw*.20+rm_(3,seme+2)*.25
def tela(seme):p=fondi(TU,('#5e6474','#2a2f42','#0c0d18'),np.clip(rm_(30,seme+4)*.5+.15,0,.8));p=fondi(p,('#b0b4b0','#66707c','#1e2230'),np.clip(.7*(np.abs(rm_(9,seme+5))<.08)*np.clip(rm_(26,seme+6),0,1),0,.22));return fondi(p,('#5a4a3c','#2a1c22','#0c0810'),np.clip(rm_(20,seme+7)*.6-.45,0,.7))   # grasso
def cuci(P,passo=15,l=8,seme=1,c='#c8a468',w=2.4):
    Q=np.array(cr(P,False,24));u=np.r_[0,np.cumsum(np.hypot(*np.diff(Q,axis=0).T))];n=max(3,int(u[-1]/passo));q=np.linspace(0,u[-1],n);Q=np.stack([np.interp(q,u,Q[:,k]) for k in(0,1)],1);T=np.gradient(Q,axis=0);T/=np.hypot(*T.T)[:,None];R=random.Random(seme);o=''
    for a,t in zip(Q[1:-1],T[1:-1]):
        if R.random()>.08:p,r=a-t*l/2,a+t*l/2;o+=brush([(p[0]+1.2,p[1]+1.8),(r[0]+1.2,r[1]+1.8)],w+1.2,.2,.2,INK,.7)+brush([tuple(p),tuple(r)],w,.2,.2,c)
    return o
def tuta():
    m=masc(cr(SPA[:7],False)+cr(SPA[7:],False));pg=[([(214,930),(190,1020),(196,1120),(186,1220)],14,18,11),([(808,930),(832,1020),(826,1120)],14,18,-11),([(120,1030),(170,1062),(230,1110)],11,12,8),([(330,1000),(366,1090),(372,1200)],11,12,8),([(700,1000),(664,1090),(660,1200)],11,12,-8),([(110,1120),(150,1150),(178,1200)],9,10,6)];mt=masc(cr(TESTA,True));om=np.max([allarga(mt,k)*(1-.4*(k-1)/.7) for k in np.linspace(1.05,1.75,16)],0)
    H=telaio(m,96,pg,61);C=rendi(H,m,tela(61),base=.25,forza=.44,bagno=.12,luc=14,copre=np.clip(sfoca(om,7)*.8,0,.8),seme=62,ombre=False);s=posa(C,m,7.5,62,(8,14,10,.6))+''.join(brush(P,w,.35,.5,mn=.02) for (P,*_),w in zip(pg,(7,7,5,5,5,4.4)))
    # taschino col mestiere dentro
    s+='<g transform="translate(252 1084) rotate(4)">'+cose_()+f'<path d="M-66 8Q0 2 66 6L64 130Q0 138 -64 130Z" fill="#0c0514" opacity=".55" filter="url(#b1)" transform="translate(4 7)"/></g>'
    q=[(188,1092),(252,1088),(318,1097),(314,1160),(308,1230),(180,1230),(184,1160)];mq=masc(q);Hq=telaio(mq,16,[([(200,1150),(250,1166),(300,1158)],9,8,5)],65);Hq+=5*np.exp(-((YY-1103)/7)**2);s+=posa(rendi(Hq,mq,tela(65),base=.29,forza=.46,bagno=.1,luc=14,seme=66,ombre=False),mq,5.6,66,(3,6,5,.6))+cuci([(194,1112),(252,1108),(312,1116)],13,7,2)+cuci([(196,1118),(194,1170),(192,1230)],13,7,3)+cuci([(306,1122),(302,1170),(298,1230)],13,7,4)
    s+=hatch([(150,990),(104,1070),(84,1190)],[(186,1006),(146,1084),(124,1190)],20,3.8,.05,lo=.35,hi=.95);return s
def cose_():   # cacciavite cercafase, matita, un fusibile
    s=f'<g transform="translate(-34 0) rotate(-7)"><path d="M-9 14V-46Q-9 -56 0 -58Q9 -56 9 -46V14Z" fill="{INK}" stroke="{INK}" stroke-width="6"/><path d="M-9 14V-46Q-9 -56 0 -58Q9 -56 9 -46V14Z" fill="#b8882c"/><path d="M-4 12V-46" stroke="#f0dc80" stroke-width="3" opacity=".8"/><path d="M5 12V-44" stroke="#5a3a18" stroke-width="4" opacity=".7"/><rect x="-3" y="-34" width="6" height="26" rx="3" fill="#7a2418"/><path d="M-10 -40H10M-10 -44H10" stroke="{INK}" stroke-width="1.6" opacity=".6"/></g>'
    s+=f'<g transform="translate(-4 4) rotate(5)"><path d="M-7 14V-58L0 -78L7 -58V14Z" fill="{INK}" stroke="{INK}" stroke-width="5.4" stroke-linejoin="round"/><path d="M-7 14V-58H7V14Z" fill="#7a3226"/><path d="M-3 12V-56" stroke="#c8705a" stroke-width="2.6" opacity=".8"/><path d="M-7 -58L0 -78L7 -58Q0 -53 -7 -58Z" fill="#cdb084"/><path d="M-2.4 -71L0 -78L2.4 -71Z" fill="#120a14"/></g>'
    s+=f'<g transform="translate(32 0) rotate(11)"><path d="M-10 14V-34H10V14Z" fill="{INK}" stroke="{INK}" stroke-width="6" stroke-linejoin="round"/><path d="M-10 14V-18H10V14Z" fill="#8a9a8c" opacity=".9"/><path d="M-10 -18V-34H10V-18Z" fill="#a8783c"/><path d="M-6 -33V-19" stroke="#f0d490" stroke-width="3" opacity=".9"/><path d="M0 -16Q4 -8 0 0T0 14" stroke="#2a1418" stroke-width="1.8" fill="none"/><path d="M-6 -14V12" stroke="#e8f0d0" stroke-width="2.4" opacity=".8"/></g>';return s
COL=[(420,846),(362,858),(322,902),(326,962),(376,1034),(444,1096),(496,1132),(506,1084),(470,1010),(440,930)]
def colletto():
    s=''
    for Q,sd,l in((COL,71,1),(spec(COL),81,-1)):
        m=masc(cr(Q,True,10));H=telaio(m,30,[([(400,900),(372,950),(392,1010)] if l>0 else spec([(400,900),(372,950),(392,1010)]),8,10,-6*l)],sd);om=np.max([allarga(masc(cr(TESTA,True)),k) for k in np.linspace(1.03,1.3,8)],0);s+=posa(rendi(H,m,tela(sd),base=.27,forza=.46,bagno=.12,luc=14,copre=np.clip(sfoca(om,6)*.75,0,.75),seme=sd,ombre=False),m,6.6,sd,(6,12,8,.65));W=[(374,872),(340,908),(344,956),(390,1024),(452,1082),(486,1108)];s+=cuci(W if l>0 else spec(W),15,8,sd)+brush(cr([(400,900),(372,950),(392,1010)] if l>0 else spec([(400,900),(372,950),(392,1010)]))[::6],4.4,.4,.5,mn=.02)
    # cerniera
    s+=brush([(511,1096),(513,1160),(512,1236)],15,.0,.0,INK)+''.join(f'<path d="M{505 if k%2 else 512} {1112+k*7}h8v4h-8z" fill="{"#c09a58" if k%2 else "#8a6a3c"}"/>' for k in range(18))+f'<g transform="translate(512 1112)"><path d="M-11 -14H11L8 14H-8Z" fill="{INK}" stroke="{INK}" stroke-width="5" stroke-linejoin="round"/><path d="M-10 -13H10L7 13H-7Z" fill="#b08a4c"/><path d="M4 -11L3 11" stroke="#f0e08c" stroke-width="3"/><path d="M-3 10L-6 44Q0 52 6 44L3 10Z" fill="{INK}" stroke="{INK}" stroke-width="5"/><path d="M-2 12L-4 42Q0 47 4 42L2 12Z" fill="#a07c44"/></g>';return s
FER=[(468,798),(474,820),(470,842),(474,858)];BUC=(474,868)   # il taglio, e il buco da cui esce il cavo
VEN=[[(466,850),(448,836),(438,812),(424,794)],[(476,836),(500,816),(528,806),(556,788)],[(500,816),(512,800),(516,786)],[(484,868),(512,872),(544,856),(584,850)],[(544,856),(562,838),(588,828)],[(478,884),(494,912),(520,930),(552,934)],[(494,912),(496,944),(508,972)]]
def pelle_collo():
    m=masc(cr([(426,690),(424,780),(404,860),(420,950),(470,1040),(510,1100),(552,1040),(604,950),(618,860),(598,780),(594,690)],True));H=gonfia(m,70,900);bx,by=BUC
    for P,l in(([(452,770),(474,880),(500,990)],10),([(570,770),(548,880),(520,990)],-10)):solco(H,P,13,-8,0,.35,.35)
    bozza(H,520,876,22,30,16);via=1-np.exp(-(((XX-474)/40)**2+((YY-846)/46)**2)**2);K=H.copy()
    for y in(826,872,916,958,1000,1042):solco(H,[(422,y-6),(462,y+8),(511,y+12),(560,y+8),(602,y-6)],4.5,6,5,.35,.35)
    H=K+(H-K)*via;V=np.zeros((N,N),np.float32)   # attorno alla ferita gli anelli si spianano: la pelle e' tirata
    bozza(H,473,842,40,52,24);bozza(H,bx,by-2,24,19,13)
    for i,P in enumerate(VEN):s_,d,t,z=lin(P,20);w=(4.6 if i in(0,1,3,5) else 3.2)*(1-.72*t);g=np.exp(-(d/w)**2)*(1-.75*t);V[s_]=np.maximum(V[s_],g);H[s_]+=4*np.exp(-(d/(w*1.5))**2)*(1-.6*t)
    solco(H,FER,4.6,15,0,.25,.1);solco(H,[(x-9,y) for x,y in FER],5,-6,0,.3,.2);solco(H,[(x+9,y) for x,y in FER],5,-6,0,.3,.2);bozza(H,bx,by,13,10,-34,0,3)
    for g in range(9):a=g*.7+.2;solco(H,[(bx+math.cos(a)*14,by+math.sin(a)*11),(bx+math.cos(a+.08)*22,by+math.sin(a+.08)*18),(bx+math.cos(a)*32,by+math.sin(a)*27)],2.4,3.4,0,.05,.7)   # la pelle si arriccia attorno al buco
    H0=H.copy();H+=rm_(4,241)*.5+rm_(12,242)*1.2;g1,i1=squame(8,247,1,1,.5);H+=(sfoca(g1,1)-1)*1.*(.3+.7*i1);n1=rm_(22,243);inf=np.exp(-(((XX-473)/38)**2+((YY-846)/52)**2)**1.4);p=fondi(OT,LV,np.clip(.22+.35*n1+.35*np.exp(-(((XX-473)/66)**2+((YY-850)/76)**2)**2),0,.75));p=fondi(p,('#c4806c','#7c3a3a','#280c18'),np.clip(inf*.9+rm_(7,248)*.2*inf,0,.92))
    om=np.max([allarga(masc(cr(TESTA,True)),k) for k in np.linspace(1.0,1.3,10)],0);C=rendi(H,m,p,base=.24,forza=.46,bagno=.42,luc=24,copre=np.clip(sfoca(om,6)*.80,0,.80),scuro=.20*sm(880,770,YY)+.12*sm(940,1060,YY)+np.clip(sfoca(H0,5)-H0,0,24)*.010,seme=51,dur=16.)
    e=V*sm(.0,.4,V)*.62+.20*np.exp(-(((XX-474)/30)**2+((YY-852)/40)**2));C=C*(1-.35*np.clip(sfoca(V,2.5)*1.6-V,0,1)[...,None]);C=1-(1-C)*(1-np.clip(e,0,1)[...,None]*np.array([.80,.92,.26],np.float32))   # la corrente gli corre sotto pelle
    bu=np.exp(-(((XX-bx)/11)**2+((YY-by)/8.4)**2)**2)[...,None];C=C*(1-bu)+esa('#14060e')*bu;return C,m,via
def collo():
    C,m,via=pelle_collo();s=posa(C,m,7,52,None)
    for y,k in((826,8),(872,14),(916,10),(958,16),(1000,30),(1042,44)):
        P=[(422+k,y-6),(462,y+8),(511,y+12),(560,y+8),(602-k,y-6)]
        if y<900:P=[(526,y+12),(560,y+8),(602-k,y-6)]   # la piega si interrompe dov'e' la ferita
        s+=brush(P,3.4,.5,.5,mn=.02)
    s+=brush(FER,5.2,.35,.05,'#1a0610',j=.10,mn=.02);R=random.Random(14)
    for k,(t0,l,a) in enumerate(((.06,12,-.30),(.27,15,.16),(.47,13,-.08),(.68,17,.30),(.90,14,-.22))):   # punti dati in fretta: filo nero, uno e' saltato
        x,y=at(cr(FER,False,16),t0);c,q=math.cos(a)*l,math.sin(a)*l;A,B=(x-c,y-q+R.uniform(-2,2)),(x+c*R.uniform(.8,1.1),y+q);M_=(x,y-2.5)
        for X in(A,B):s+=f'<ellipse cx="{X[0]:.1f}" cy="{X[1]+.8:.1f}" rx="3.6" ry="2.8" fill="#5a1420" opacity=".75"/><circle cx="{X[0]:.1f}" cy="{X[1]:.1f}" r="1.7" fill="#14040a"/>'
        if k==3:s+=brush([A,(A[0]-7,A[1]+3),(A[0]-9,A[1]+13),(A[0]-4,A[1]+24),(A[0]-8,A[1]+34)],2.6,.1,.5,'#120a14')+brush([B,(B[0]+5,B[1]-4),(B[0]+12,B[1]-5)],2.6,.1,.6,'#120a14');continue
        s+=brush([(A[0]+1,A[1]+3),(M_[0]+1,M_[1]+4),(B[0]+1,B[1]+3)],3.6,.15,.15,'#2a0814',.55)+brush([A,M_,B],3.2,.12,.12,'#120a14')+brush([(A[0]+3,A[1]-1),(M_[0],M_[1]-1),(B[0]-3,B[1]-1)],1.1,.3,.3,'#8a8494',.8)
    return s
CAV=[(474,862),(473,884),(462,914),(438,948),(420,1002),(414,1066),(426,1132),(424,1190),(416,1252)]
def cavo():   # filo di una volta: due capi di stoffa intrecciati, escono dalla pelle tutti e due dallo stesso buco
    Q=cr(CAV,False,20);L=sum(math.dist(a,b) for a,b in zip(Q,Q[1:]));K=[[],[]]
    for i in range(141):
        t=i/140;x,y=at(Q,t);x1,y1=at(Q,min(1,t+.004)) if t<.99 else (2*x-at(Q,t-.004)[0],2*y-at(Q,t-.004)[1]);l=math.hypot(x1-x,y1-y);n=(-(y1-y)/l,(x1-x)/l);f=t*L/56*6.283+.6;am=8.2*min(1,.45+t*8)
        for k in(0,1):K[k].append((x+n[0]*math.sin(f+k*math.pi)*am,y+n[1]*math.sin(f+k*math.pi)*am))
    H=np.full((N,N),-1e3,np.float32);M=np.zeros((N,N),np.float32);ID=M.copy();T=M.copy();U=M.copy()
    for k in(0,1):
        s_,d,t,z=lin(K[k],16,liscia=False);u=d/9.2;h=np.where(u<1,np.sqrt(np.clip(1-u*u,0,1))*10+np.cos(t*L/56*6.283+.6+k*math.pi)*7*np.minimum(1,.3+t*8),-1e3);v=h>H[s_];H[s_]=np.where(v,h,H[s_]);ID[s_]=np.where(v,k,ID[s_]);T[s_]=np.where(v,t,T[s_]);U[s_]=np.where(v,u*z,U[s_]);M[s_]=np.maximum(M[s_],np.clip(9.2-d+.5,0,1))
    H=riempi(np.where(M>.02,H,0),M);a=T*L/3.1;w=np.cos(a*3.1416+U*2.4)*np.cos(a*3.1416-U*2.4);n=np.clip((sfoca(H,2.6)-H-1.4)/2.2,0,1)*M;Hc=H+w*.55+rm_(3,251)*.3
    p=fondi(('#b8705a','#6c302e','#210c16'),('#8c8878','#45403e','#130e18'),ID);p=fondi(p,('#d8b070','#8a5c34','#2a1418'),np.clip(ID*(np.abs(np.mod(T*L/9.+U*.5,1)-.5)<.16)*.75,0,1));p=fondi(p,('#3a2a2c','#1c1218','#0a060c'),np.clip(sm(.1,.8,rm_(16,252))*.6,0,.6))
    sc=(1-ID)*np.exp(-(((T-.605)*L/11)**2+(U/.8)**2)**2);p=fondi(p,('#ffd08c','#c07432','#3a1612'),np.clip(sc*1.4,0,1))   # qui la stoffa e' consumata e si vede il rame
    C=rendi(Hc,M,p,base=.27,forza=.5,bagno=.16,luc=14,seme=53,ombre=False);C=C*(1-n[...,None]*.8)+esa('#120814')*n[...,None]*.8;C=C*(1-.85*np.exp(-np.maximum(0,T*L-2)/9))[...,None]
    s=ombra(M,7,8,6,.75)+contorno(M,4.4,54)+immagine(C,M,1);R=random.Random(9)
    for _ in range(7):   # fili sfilacciati
        t=.605+R.choice((-1,1))*R.uniform(8,13)/L;x,y=at(K[0],t);g=R.uniform(0,6.28);l=R.uniform(6,12);s+=brush([(x,y),(x+math.cos(g)*l*.5,y+math.sin(g)*l*.5),(x+math.cos(g+.5)*l,y+math.sin(g+.5)*l)],1.8,.1,.8,'#8a4a3c')
    C,m,_=pelle_collo();bx,by=BUC;lab=np.clip(sfoca(np.clip(1.15-np.hypot((XX-bx)/24,(YY-by+4)/20),0,1)*6,.6),0,1)*sm(by-1.5,by-4.5,YY+.012*(XX-bx)**2)*m;return s+immagine(C,np.clip(lab,0,1))+brush([(bx-13,by+3),(bx-8,by-3),(bx,by-5),(bx+8,by-3),(bx+13,by+3)],2.6,.35,.35,'#1a0610')   # il labbro della ferita passa sopra al cavo
# ═══ LA CODA: dentro la carne c'e' un filamento vero
CO=[(884,1260),(934,1130),(968,1010),(984,890),(978,790),(964,696),(944,606),(918,520),(884,446),(838,384)]
def w_co(t):return float(np.interp(t,[0,.16,.30,.43,.548,.60,.645,.685,.75,.815,.86,.90,.93,.955,.98,1.],[176,160,138,118,132,176,192,180,206,178,170,138,112,86,54,20]))
BRV=(('#1c0b10',0.),('#54220e',.13),('#a05a10',.28),('#c8a81a',.43),('#e4e236',.60),('#f8ff86',.80),('#fffff0',1.02))
def accesa(I):X=[k for _,k in BRV];C=np.array([esa(c) for c,_ in BRV]);return np.stack([np.interp(I,X,C[:,i]) for i in range(3)],-1).astype(np.float32)
def coda():
    h,m,t,u=tubo_h(CO,w_co,.92,30);H=np.where(m>0,h,0);tl=sm(.555,.60,t+rm_(14,261)*.006)*sm(.972,.950,t+.02*u*u+rm_(9,267)*.004)*m   # tl: la parte che fa luce
    G=(.07,.165,.26,.355,.45,.548);GL_=(.685,.815,.915)
    for g in G:H+=np.where(m>0,7*np.exp(-np.clip(g-t,0,1)/.028)*(t<=g)-7*np.exp(-((t-g-.004)/.006)**2),0)
    H-=np.where(m>0,8*np.exp(-((t-.958+.02*u*u)/.006)**2),0)
    for g in GL_:H-=np.where(m>0,8*np.exp(-((t-g+.012*(1-u*u)-.006)/.010)**2),0)
    H+=rm_(5,262)*.5+rm_(20,263)*1.8;d=DL();ed=sfoca(m,20)
    p=fondi(CH,('#8a5a4a','#46242a','#160a14'),sm(.1,1.,rm_(16,264))*.7);mr=sum(np.exp(-np.clip(g-t,0,1)/.012)*(t<=g) for g in G);p=fondi(p,OR_G,np.clip(mr*.8,0,.8));C=rendi(H,m,p,base=.24,forza=.46,bagno=.5,luc=26,zl=60.,seme=71,ombre=False)
    k=np.clip(sm(.36,.56,t),0,1)*(1-tl)*(1-.55*sm(.9,.95,t));C=1-(1-C)*(1-(k*.42*np.clip(1-u*u*.6,0,1))[...,None]*GL)
    # la polpa accesa: granulosa, attraversata dalle trachee
    I=.50*np.exp(-(d/88)**2)+.44*np.exp(-(d/205)**2)+.05;I*=.34+.66*sm(.44,.95,ed);g1,i1=squame(11,265,1,1,.6);I*=.93+.10*i1-.08*(1-sfoca(g1,1));I*=.96+.07*rm_(22,266)
    for g in GL_:v=t-g+.020*(1-u*u)-.010;I*=1-.46*np.exp(-(v/.007)**2);I*=1+.22*np.exp(-((v-.014)/.007)**2);I*=1-.22*np.exp(-np.maximum(0,-v)/.030)*(v<0)   # ogni anello entra sotto il successivo
    I*=1-.55*sm(.62,.575,t)
    for g in(.630,.735,.785,.862):   # stigmi: da qui respira
        for q in(-1,1):I*=1-.75*np.exp(-(((t-g)/.0075)**2+((u-q*.74)/.055)**2)**2)
    # supporti e spirale
    A,B=(896,608),(964,540);fil=[]
    for i in range(361):   # la spirale: sei giri larghi, si contano
        q=i/360;ux,uy=B[0]-A[0],B[1]-A[1];lu=math.hypot(ux,uy);w=q*6*6.283;x,y=A[0]+ux*q,A[1]+uy*q;a=math.sin(w)*17;b=math.cos(w)*5.5-5.5;fil.append((x-uy/lu*a+ux/lu*b,y+ux/lu*a+uy/lu*b))
    su=np.zeros((N,N),np.float32)
    for P in([(948,770),(936,710),(908,660),(896,608)],[(972,764),(984,690),(982,610),(964,540)]):h_,m_,_,_=tubo_h(P,lambda t:7.5-3*t,1.);su=np.maximum(su,m_)
    I*=1-.84*sfoca(su,1.);s_,df,_,_=lin(fil,60,liscia=False);F=np.full((N,N),99.,np.float32);F[s_]=df;I=np.minimum(I,.86)*(1-.26*np.exp(-((F-6.4)/2.6)**2))+.60*np.exp(-(F/2.7)**2)
    E=accesa(I);nx,ny,nz=normali(sfoca(H,1.6));l=nx*LU[0]+ny*LU[1]+nz*LU[2];E=E*np.clip(.90+.22*(l-.5),.6,1.1)[...,None];sp=np.clip(nx*HV[0]+ny*HV[1]+nz*HV[2],0,1);E=1-(1-E)*(1-np.clip(sp**70*.55+sp**14*.04,0,1)[...,None]);C=C*(1-tl[...,None])+np.clip(E,0,1)*tl[...,None]
    s=tinta_('#e8e052',np.clip(.60*np.exp(-(d/150)**2)+.20*np.exp(-(d/270)**2)-.012+np.random.default_rng(5).uniform(-.004,.004,(N,N)),0,1))+ombra(m,2,12,9,.45)+contorno(m,6.8,72)+immagine(C,m,1);R=random.Random(23);v=''   # alone, poi la coda
    def ramo(x,y,g,w,l,n):
        nonlocal v
        P=[(x,y)]
        for _ in range(5):g+=R.gauss(0,.20);x+=math.cos(g)*l/5;y+=math.sin(g)*l/5;P.append((x,y))
        v+=brush(P,w,.05,.5,'#5a2c0a',.5)
        if n:
            for _ in range(2):q=R.randint(2,5);ramo(*P[q],g+R.choice((-1,1))*R.uniform(.4,1.),w*.6,l*R.uniform(.5,.75),n-1)
    Q=cr(CO,False,20)
    for t0 in(.64,.70,.76,.83,.89):
        x,y=at(Q,t0);x1,y1=at(Q,t0+.01);g=math.atan2(y1-y,x1-x)
        for q in(-1,1):w=w_co(t0)*.46;ramo(x+math.cos(g+q*math.pi/2)*w,y+math.sin(g+q*math.pi/2)*w,g-q*math.pi/2+R.uniform(-.5,.3)*q,4.6,R.uniform(44,66),2)
    _n[0]+=1;s+=f'<mask id="mc{_n[0]}">{immagine(np.ones((N,N,3),np.float32),tl*np.clip(d/60-.35,0,1)*sm(.5,.8,ed))}</mask><g mask="url(#mc{_n[0]})">{v}</g>'
    for g in G+GL_:   # china lungo gli anelli
        x,y=at(Q,g);x1,y1=at(Q,g+.01);a=math.atan2(y1-y,x1-x)+math.pi/2;w=w_co(g)*.47;c,s_=math.cos(a)*w,math.sin(a)*w;o=8;P=[(x-c,y-s_+4),(x-c*.5,y-s_*.5-o*.4),(x,y-o*.7),(x+c*.5,y+s_*.5-o*.4),(x+c,y+s_+4)];s+=brush(P,4.4,.3,.3,mn=.02) if g<.56 else ''
    R=random.Random(8)
    for _ in range(9):q=R.uniform(.95,.99);x,y=at(Q,q);g=math.radians(R.choice((R.uniform(120,160),R.uniform(300,330))));l=R.uniform(14,26);x+=math.cos(g)*w_co(q)*.4;y+=math.sin(g)*w_co(q)*.4;s+=brush([(x,y),(x+math.cos(g)*l*.5,y+math.sin(g)*l*.5),(x+math.cos(g+.25)*l,y+math.sin(g+.25)*l)],2.2,.05,.9,'#150a18',.9)   # setole in punta
    return s
# ═══ LA MANO: se la tiene su da solo
DIT=[([(1100,820),(1062,798),(1022,782),(986,782),(950,790),(926,802),(908,824)],45),([(1110,864),(1066,842),(1020,828),(978,830),(936,840),(912,854),(896,880)],47),([(1108,910),(1064,890),(1018,877),(978,879),(940,890),(918,904),(904,930)],44),([(1100,954),(1062,938),(1022,926),(988,929),(956,940),(938,954),(928,976)],37)]
POL=[(1124,884),(1126,836),(1114,790),(1090,752),(1062,724),(1036,700)]
def snodi(w,a=.44,b=.80):return lambda t:w*(1-.20*t)*(.80+.14*math.exp(-(t/.10)**2)+.27*math.exp(-((t-a)/.082)**2)+.17*math.exp(-((t-b)/.055)**2)-.05*math.exp(-((t-.92)/.03)**2))*(1 if t<.95 else 1-.30*((t-.95)/.05)**2)
def mano():   # presa vera: le dita si toccano, si piegano alle nocche e girano dietro la coda
    dor=masc(cr([(1052,800),(1086,780),(1126,794),(1152,842),(1163,906),(1160,976),(1146,1036),(1136,1080),(1140,1160),(1058,1160),(1062,1084),(1058,1030),(1040,972),(1040,880)],True));G=gonfia(dor,44,900)
    for (P_,w),x0 in zip(DIT,(1090,1100,1108,1114)):x,y=P_[0];solco(G,[(x0,1100),((x0+x)/2+6,(1090+y)/2),(x+8,y+10)],6.4,-10,0,.4,.12)
    for P in([(1120,1104),(1130,1050),(1122,1004),(1136,950),(1132,900)],[(1130,1050),(1108,1022),(1104,980)],[(1122,1004),(1144,976)]):solco(G,P,3.6,-5,0,.2,.35)
    bozza(G,1130,1092,16,20,12)   # l'osso del polso
    web=masc(cr([(1104,806),(1052,792),(1012,800),(1000,850),(1000,902),(1010,936),(1060,966),(1100,960)],True))
    H=np.where(dor>.02,G,-1e3);H=np.where(web>.02,somma(H,np.where(web>.02,sfoca(web,8)*16,-1e3),10),H);M=np.maximum(dor,web);dd=[]
    lp=lambda t:44*(1-.20*t)*(.80+.16*math.exp(-((t-.60)/.09)**2)+.16*math.exp(-((t-.90)/.09)**2))*(1 if t<.95 else 1-.3*((t-.95)/.05)**2)
    pw=masc(cr([(1130,800),(1104,752),(1078,752),(1066,776),(1040,786),(1090,812)],True));H=np.where(pw>.02,somma(H,np.where(pw>.02,sfoca(pw,7)*20,-1e3),12),H);M=np.maximum(M,pw)
    hp,mp,tp,up=tubo_h(POL,lp,.85);H=np.where(mp>0,somma(H,hp+10*sm(0,.3,tp)-4*sm(.8,1,tp)-5,18*(1-sm(.2,.4,tp))+3),H);M=np.maximum(M,mp)
    for i,(P_,w) in list(enumerate(DIT))[::-1]:
        h,m,t,u=tubo_h(P_,snodi(w),.92,20);h=np.where(m>0,h*(1-.10*np.exp(-((t-.62)/.10)**2))+15*np.exp(-((t-.44)/.20)**2)+(9-2*i)*sm(0,.2,t)-30*sm(.80,1.02,t),-1e3);kk=2.5+24*(1-sm(.08,.30,t));H=np.where(m>0,somma(H,np.maximum(h,-26)-kk*.25,kk),H);M=np.maximum(M,m);dd.append((i,m,t,u))
    R=random.Random(31);RU=[]
    for i,(P_,w) in enumerate(DIT):   # grinze sulle nocche: storte, ognuna diversa
        Q=cr(P_,False,20)
        for c0,L_ in((.44,((-.050,.30,-7),(-.012,.36,-3),(.030,.27,5),(.062,.17,6))),(.80,((-.018,.27,-4),(.016,.22,4)))):
            for o,l,cu in L_:   # archi attorno alla nocca: si aprono verso l'esterno, ognuno lungo a modo suo
                if R.random()<.12:continue
                t0=c0+o+R.uniform(-.006,.006);x,y=at(Q,t0);x1,y1=at(Q,t0+.02);a=math.atan2(y1-y,x1-x);g=a+math.pi/2+R.uniform(-.16,.16);l=w*l*R.uniform(.85,1.15);k1,k2=l*R.uniform(.6,1.1),l*R.uniform(.8,1.1);cu*=R.uniform(.7,1.2);P=[(x-math.cos(g)*k1+math.cos(a)*cu,y-math.sin(g)*k1+math.sin(a)*cu),(x,y),(x+math.cos(g)*k2+math.cos(a)*cu,y+math.sin(g)*k2+math.sin(a)*cu)];RU.append((P,R.uniform(1.5,2.2)));solco(H,P,3,4.4,0,.4,.4)
    for t0 in(.55,.60,.65):x,y=at(cr(POL,False,20),t0);P=[(x-9,y+9),(x,y-1),(x+9,y-9)];P=[(x-10,y+3),(x,y-2),(x+9,y-10)];RU.append((P,2.2));solco(H,P,2.4,3.2,0,.4,.4)
    H=np.where(M>.02,np.maximum(H,-26),0);v_=sm(1024,1050,XX)*sm(1128,1104,XX)*sm(790,820,YY)*(M>.9);H=H*(1-v_)+sfoca(H*M,7)/np.maximum(sfoca(M,7),.05)*v_;
    for (P_,w),q in zip(DIT,(17,18,17,14)):x,y=P_[0];H=H+(M>.02)*q*np.exp(-((np.hypot((XX-x-2)/17,(YY-y)/14.5))**2)**1.15)   # nocche
    H0=riempi(H.copy(),M);g1,i1=squame(7,707,1,1,.5);H=H+(sfoca(g1,1)-1)*1.1*(.4+.8*i1)+rm_(3,705)*.3+rm_(9,706)*.8;H=riempi(H,M)
    # cerotto di stoffa sul medio
    _,mc,tc,uc=[q for q in dd if q[0]==1][0];ce=mc*sm(.545,.555,tc+rm_(4,741)*.004)*sm(.695,.685,tc+rm_(4,742)*.004);H=H+sfoca(ce,1)*4.6+ce*.5*np.sin(tc*420+uc*1.5)-2.6*np.exp(-((tc-.61-uc*.03)/.007)**2)*ce
    noc=sum(np.exp(-(((XX-at(cr(P_,False,20),q)[0])/17)**2+((YY-at(cr(P_,False,20),q)[1])/14)**2)) for P_,_ in DIT for q in(.0,.44,.80));p=fondi(OT,('#857f6a','#3e3a42','#120e1c'),sm(.1,1.,rm_(20,711)+.4*rm_(8,712))*.7);p=fondi(p,GU,np.clip(noc*.50,0,.6))
    bru=np.zeros((N,N),np.float32)
    for i,m,t,u in dd:bru=np.maximum(bru,m*sm(.80,.98,t+rm_(8,743)*.05))
    bru=np.maximum(bru,mp*sm(.84,1.,tp+rm_(8,744)*.05));p=fondi(p,('#6a5048','#30202a','#0e0812'),np.clip(bru*.72,0,.72));p=fondi(p,LV,np.clip(.35*qq(1134,1030,34,80),0,.4));xs,ys=at(cr(DIT[1][0],False,20),.625);p=fondi(p,('#ded6c4','#8c8478','#2a2028'),ce);p=fondi(p,('#8a3a30','#54181c','#1c0810'),np.clip(ce*sm(.45,.9,qq(xs+2,ys+3,17,13)+rm_(5,745)*.16)*.85,0,.85))
    cav=np.clip(sfoca(H0,6)-H0,0,30);C=rendi(H,M,p,base=.24,forza=.48,bagno=.45,luc=26,zl=150.,scuro=cav*.015,seme=81,lampo=.86,dur=26.)
    n=np.clip((sfoca(H0,3.6)-H0-3.0)/2.2,0,1)*M;n=(n*(1-.9*v_))[...,None];C=C*(1-n*.88)+esa('#150a18')*n*.88
    ro=np.exp(-np.maximum(0,DL()-120)/70)*(1-sm(.70,1.,sfoca(M,9)))*M;C=1-(1-C)*(1-(ro*.9)[...,None]*np.array([1.,.42,.16],np.float32));s=ombra(M,3,14,9,.7)+contorno(M,5.6,82)+immagine(C,M,1)
    for P,w in RU:s+=brush(P,w,.5,.5,op=.72,mn=.02)
    for P in([(1022,806),(1052,814),(1082,832)],[(1016,853),(1050,860),(1086,878)],[(1016,902),(1050,910),(1082,926)]):s+=brush(P,4.6,.25,.75,j=.10,mn=.02)
    s+=tinta_(INK,np.clip((sfoca(ce,1.6)-.18)*3,0,1)*(1-ce)*mc*.8)
    s+=brush([(1056,966),(1070,980),(1074,1004)],4,.1,.8,j=.1,mn=.02)+brush([(1104,798),(1086,790),(1068,788)],3.6,.7,.1,j=.1,mn=.02)
    for (P_,w),(u0,l_) in zip(DIT+[(POL,38)],((.935,17),(.935,18),(.935,17),(.935,14),(.93,18))):   # unghie da insetto: scure, a punta, scheggiate
        Q0=cr(P_,False,20);x,y=at(Q0,u0);x1,y1=at(Q0,min(.999,u0+.03));a=math.atan2(y1-y,x1-x);L_=lambda q:[(x+c*l_*math.cos(a)-d*w*.36*math.sin(a),y+c*l_*math.sin(a)+d*w*.36*math.cos(a)) for c,d in q];Q=cr(L_([(-.70,-.48),(-.82,0),(-.70,.5),(0,.70),(.62,.60),(1.10,.30),(1.44,.02),(1.16,-.26),(.98,-.30),(.58,-.62),(0,-.70)]),True,6);m=masc(Q);h=gonfia(m,10,200,3);v=((XX-x)*math.cos(a)+(YY-y)*math.sin(a))/l_;q_=(XX-x)*-math.sin(a)+(YY-y)*math.cos(a)
        s+=tinta_('#2a0e18',np.clip((sfoca(m,3)-.10)*2.0,0,.7)*(1-m))+contorno(m,2.6,745)+immagine(rendi(h+np.sin(q_*1.1+rm_(6,746)*2)*.22,m,fondi(('#b8a47c','#6c5438','#20121a'),('#3a2824','#1a1014','#08050a'),np.clip(sm(-.1,.9,v)*.85+.35*rm_(5,731),0,.92)),base=.26,forza=.52,bagno=.75,luc=22,zl=90.,seme=9,ombre=False),m,1)
    s+=hatch([(1158,884),(1160,960),(1146,1036)],[(1140,890),(1142,960),(1128,1030)],11,2.8,.08,lo=.3,hi=.95);return s
def manica():
    or2=[(1030,1104),(1044,1100),(1070,1112),(1100,1116),(1130,1110),(1150,1098),(1160,1102)];m=masc(cr(or2,False)+cr([(1160,1102),(1172,1134),(1180,1180),(1184,1250)],False)+cr([(1010,1250),(1014,1180),(1020,1134),(1030,1104)],False));H=telaio(m,40,[([(1030,1142),(1070,1160),(1110,1162),(1164,1142)],8,14,8),([(1064,1166),(1072,1196),(1066,1230)],8,9,6)],95);H+=6*np.exp(-((YY-np.interp(XX,*zip(*cr(or2,False)))-7)/5)**2)
    return ombra(m,2,0,9,.8)+posa(rendi(H,m,tela(95),base=.27,forza=.46,bagno=.12,luc=14,seme=96,ombre=False),m,7,96,(4,12,9,.6))+brush([(1028,1140),(1070,1158),(1110,1160),(1164,1140)],5.4,.25,.35,mn=.02)+cuci([(1032,1128),(1070,1142),(1110,1144),(1160,1128)],14,7,97)
PEZZI=[scudo,adesivo,coda,tuta,collo,colletto,cavo,testa_o,occhiali,mano,manica]
def fai(k):random.seed(919+k);_n[0]=700000+k*1000;return PEZZI[k]()
if __name__=='__main__':
    from multiprocessing import Pool
    F=[int(q) for q in sys.argv[1:]]
    with Pool(4) as p:r=p.map(fai,F or range(len(PEZZI)),1)
    scrivi('ottavio',''.join(r))
