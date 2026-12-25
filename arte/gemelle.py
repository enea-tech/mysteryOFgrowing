# Le Gemelle Terpene: due fiamme, una ciano e una rosa, che dividono un cappotto solo. La stessa faccia allo specchio, la stessa luce vera; i capelli bruciano piano e in mezzo si intrecciano
from resina import *
from lumacosmo import _n
random.seed(808)
class Posa:   # una testa sola, due posti: la seconda e' lo specchio della prima. Si specchiano i punti, mai la luce
    def __init__(s,sp,gr,px,py,dx,dy):s.sp,s.gr,s.px,s.py,s.dx,s.dy=sp,gr,px,py,dx,dy;s.c,s.s=math.cos(math.radians(gr)),math.sin(math.radians(gr))
    def p(s,x,y):
        a,b=x-s.px,y-s.py;q=(s.px+a*s.c*1.+(-b*s.s),s.py+a*s.s+b*s.c);q=(q[0]+s.dx,q[1]+s.dy);return (1200-q[0],q[1]) if s.sp<0 else q
    def P(s,L):return [s.p(*q) for q in L]
    def g(s,r):return s.sp*(r+s.gr)
    def b(s,H,x,y,rx,ry,h,r=0,e=2.):x,y=s.p(x,y);bozza(H,x,y,rx,ry,h,s.g(r),e)
    def solco(s,H,P,w,h,lab=0,a=.3,b=.4,lw=1.5):solco(H,s.P(P),w,h,lab*s.sp,a,b,lw)
    def q(s,x,y,rx,ry,r=0,e=1):   # macchia morbida di colore, ruotata con la testa
        x,y=s.p(x,y);c,k=math.cos(math.radians(s.g(r))),math.sin(math.radians(s.g(r)));u,v=((XX-x)*c+(YY-y)*k)/rx,(-(XX-x)*k+(YY-y)*c)/ry;return np.exp(-(u*u+v*v)**e)
    def loc(s):   # le coordinate della testa dritta, per ogni pixel
        X=1200-XX if s.sp<0 else XX;a,b=X-s.dx-s.px,YY-s.dy-s.py;return s.px+a*s.c+b*s.s,s.py-a*s.s+b*s.c
A_=Posa(1,3.5,410,860,-22,52);B_=Posa(-1,8.5,410,860,-26,30)
FA=dict(pelle=('#c3e2cf','#4b8c8a','#131a3a'),alone='#6ff0e6',f=('#e6fff0','#12b0c4','#0a1c52'),pt=('#7fe6f0','#2a62d0','#1a1450'),iride=('#7a2048','#f07aa6','#ffd8dc'),bocca=('#4f8f96','#1c4a5c','#0c1430'),ombretto=('#7fc4cc','#1f6272','#0e1838'),china='#0f2342')
FB=dict(pelle=('#f2c8b6','#b05e72','#2c1030'),alone='#ff9cc4',f=('#fff0dc','#ee3f84','#480a40'),pt=('#ff9cc8','#b02a94','#320c48'),iride=('#0e4a58','#4fd0d8','#d8fff4'),bocca=('#c85a70','#84203c','#2c0a22'),ombretto=('#dc86a8','#8a2c5e','#30103a'),china='#430f34')
# ═══ LA TESTA (coordinate della prima, che guarda a sinistra)
TE=[(392,318),(456,326),(512,360),(546,420),(558,490),(554,560),(542,626),(524,690),(496,746),(456,796),(410,828),(368,841),(334,834),(306,808),(285,770),(268,730),(251,694),(237,656),(230,618),(238,584),(248,552),(243,512),(238,466),(248,412),(282,358),(336,326)]
OR=[(536,566),(552,548),(570,552),(580,578),(577,612),(566,638),(556,662),(543,664),(536,634)]
OC=[(300,578,37,9,-1),(431,576,44,-8,1)]
LS=[(288,755),(306,743),(324,734),(336,738),(348,733),(372,741),(398,757)]   # labbra: sopra, linea, sotto
LL=[(288,755),(308,752),(324,754),(337,750),(351,753),(376,753),(398,757)]
LG=[(398,757),(376,773),(352,782),(330,781),(308,772),(288,755)]
SO=[[(327,540),(310,522),(284,511),(262,517),(246,536)],[(383,540),(410,517),(448,503),(486,513),(512,536)]]
RU=[([(286,706),(277,724),(277,744)],5,7,-4),([(372,702),(394,724),(406,752)],8,13,-10),([(402,764),(408,784),(402,802)],6,8,-5),([(303,766),(300,780),(306,794)],5,6,4),
 ([(288,470),(340,478),(392,467),(452,473),(506,460)],5,6,4),([(302,440),(350,446),(400,436),(452,441),(494,430)],5,5,3),([(357,516),(352,532),(356,548)],5,8,-4),([(372,518),(376,532),(372,546)],5,7,4),
 ([(484,574),(502,568),(520,558)],4,6,3),([(485,584),(506,585),(526,580)],4,6,3),([(482,594),(502,602),(518,604)],4,5,3),([(470,690),(484,716),(476,752)],7,8,-6)]
def ap_(o,k=.6,g=0):return occhio_q(o,[(-1.04,.17),(-.64,.02-.24*k),(-.05,.08-.46*k),(.55,.06-.38*k),(1.06,.12)]),occhio_q(o,[(1.06,.12),(.62,.36-.12*g),(.02,.44-.18*g),(-.6,.36-.10*g),(-1.04,.17)])
def sopra(P,al,i):return [(x,y-al[i][0]*(1-k/4)-al[i][1]*math.sin(math.pi*k/4)*1.-al[i][2]*(k/4)) for k,(x,y) in enumerate(P)]   # sopracciglio: dentro, arco, fuori
def capo2(z,al=((0,0,0),(0,0,0)),riso=0,ap=.6):
    P=z.P;m=masc(cr(P(TE),True));H=gonfia(m,118);b=lambda *a,**k:z.b(H,*a,**k)
    b(392,430,112,80,12);b(250,520,20,46,-11);b(540,520,26,50,-14)
    b(296,532,46,15,13,16);b(438,526,66,16,15,-10)
    for x,y,a,r,e in OC:b(x,y+3,a*1.36,37,-33,r);b(x,y-1,a*1.02,26,36,r,e=2.8)
    b(262,640,30,19,28,26);b(488,632,48,20,34,-28);b(290,706,22,44,-19,8);b(478,706,32,48,-24,-16)
    b(352,584,14,58,18,8);b(340,636,16,40,24,12);b(325,672,22,18,32,8,2.4);b(303,682,12,12,14);b(357,686,16,15,20,-12)
    b(342,740,60,28,15);b(340,745,40,8,11);b(342,769,35,11,19);b(346,789,30,8,-11);b(352,817,36,22,23);b(334,717,7,13,-7);b(476,744,34,46,9)
    for q in RU:z.solco(H,*q,a=.3,b=.4)
    z.solco(H,mo(LL,riso),4,14,3,.18,.18)
    for x in(302,316,332,346,362,380):z.solco(H,[(x,739),(x+(x-342)*.04,751)],2.2,2.2,0)
    for o in OC:
        e=o[4];Q=lambda L:occhio_q(o,L)
        z.solco(H,Q([(-1.16,.02),(-.76,-.46),(-.02,-.66),(.72,-.54),(1.32,-.08)]),5,14,6*e);z.solco(H,Q([(-1.06,.34),(-.6,.70),(.1,.84),(.8,.66),(1.24,.28)]),5.5,10,-7*e);z.solco(H,Q([(-.8,.94),(-.1,1.18),(.6,1.08),(1.16,.68)]),5,6,-5*e)
    z.solco(H,[(292,690),(287,703),(295,713)],4,11,4);z.solco(H,[(364,684),(376,698),(368,713)],4,11,5)
    n=masc(cr(P(OR),True));E=gonfia(n,32,700);z.b(E,560,606,13,36,-18,8);z.solco(E,[(548,566),(561,556),(571,574),(571,610),(562,638)],4,7,-4,.1,.2);z.b(E,551,646,12,12,8)
    H=np.where(n>.02,somma(H,np.where(n>.02,E+16,-1e3),10),H);M=np.maximum(m,n)
    H=H+rm_(26,5+z.sp)*1.0+rm_(8,6)*.34+rm_(2.6,7)*.20   # la pelle non e' liscia
    S=np.zeros((N,N),np.float32)   # le sopracciglia sono due fiammelle
    for i,q in enumerate(SO):
        q=P(sopra(q,al,i));h,t,T,u=tubo_h(q,lambda t:15*(.55+.45*min(1,t/.25))*(1-t**2.4)**.8+1.5,.5);h=np.where(t>0,(h+3-1.5*(1-np.abs(np.sin(u*2.4+T*9)))**2)*sm(0,.22,T)-3*(1-sm(0,.22,T)),-1e3);H=np.where(t>0,somma(H,sfoca(H,7)+h,3),H);S=np.maximum(S,t*sm(.02,.18,T))
    return H,M,S
def mo(P,riso):return [(x,y-riso*13*min(1.2,max(0,x-346)/52)**1.6) for x,y in P] if riso else P   # sorride solo dal lato vicino
def pelle2(z,F,H,S):
    p=fondi(F['pelle'],[mix(a,b,.55) for a,b in zip(F['pelle'],('#c9c2dc','#6f6390','#1c1436'))],np.clip(.30+.30*rm_(40,3+z.sp)+.12*rm_(11,9),0,1))   # cenere sotto la pelle
    ro=.62*z.q(262,650,34,24,26)+.62*z.q(486,644,50,26,-28)+.55*z.q(325,674,24,20)+.35*z.q(352,818,34,20)+.5*z.q(566,600,20,46);p=fondi(p,[mix(a,b,.55) for a,b in zip(F['pelle'],F['ombretto'])],np.clip(ro,0,.8))
    om=sum(np.clip(1.25*z.q(x+o*3,y-15,a*1.12,17,r,1.6),0,1) for x,y,a,r,o in OC)+sum(.45*z.q(x+o*2,y+20,a*.95,9,r) for x,y,a,r,o in OC);p=fondi(p,F['ombretto'],np.clip(om,0,.88))
    return p
# ═══ I CAPELLI: lingue di fiamma che nascono dalla pelle della fronte. Dentro sono chiare, sull'orlo si spengono
GA=[[(258,530),(226,470),(204,400),(208,326),(170,256),(182,186)],[(262,474),(214,400),(202,312),(238,228),(216,146),(246,84)],[(300,412),(246,320),(262,226),(330,150),(330,76),(384,14)],[(392,408),(366,306),(372,208),(440,140),(498,84),(500,6)],[(492,424),(506,330),(480,244),(530,176),(612,136),(636,62)],[(556,520),(594,440),(566,350),(598,276),(676,232),(716,168)]]
GB=[[(258,530),(222,476),(204,410),(176,346),(186,270),(150,204)],[(262,474),(208,408),(208,324),(170,244),(196,160),(170,92)],[(300,412),(238,336),(276,244),(248,166),(300,96),(290,24)],[(392,408),(352,316),(396,224),(376,144),(430,88),(436,8)],[(492,424),(492,338),(520,256),(480,178),(530,116),(588,70)],[(556,520),(580,448),(590,366),(540,286),(578,206),(650,160)]]
def guida(G,s):i=min(len(G)-2,int(s));f=s-i;return [(a[0]*(1-f)+b[0]*f,a[1]*(1-f)+b[1]*f) for a,b in zip(G[i],G[i+1])]
def lingue(G,n,seme,w,lu,su,s0=0.,s1=5.,sparso=.3):
    R=random.Random(seme);o=[]
    for i in range(n):
        s=min(4.999,max(0,s0+(s1-s0)*(i+.5+R.uniform(-sparso,sparso))/n));Q=cr(guida(G,s),False,10);k=R.uniform(*lu);Q=Q[:max(8,int(len(Q)*k))];f=R.uniform(0,6.28);a=R.uniform(6,16);q=len(Q)
        Q=[(x+a*math.sin(f+j*.19)*(j/q),y) for j,(x,y) in enumerate(Q)];Q=[Q[int(round(v))] for v in np.linspace(0,q-1,max(4,q//4))];o.append((Q,w*R.uniform(.75,1.25)*(.52+.48*min(1,s/1.1)),su+R.uniform(-5,5),R.random()))
    R.shuffle(o);return o
class Fuoco:
    def __init__(s):s.H=np.full((N,N),-1e3,np.float32);s.T,s.U,s.W,s.E,s.M=(np.zeros((N,N),np.float32) for _ in range(5))
    def lingua(s,P_,w,su,e,k=4,base=None,radice=0,sch=.46):
        j,d,t,z=lin(P_,w*.6+4,8);L=w/2*((.05 if radice else .16)+(.95 if radice else .84)*sm(0,.40 if radice else .34,t))*np.clip(1-((t-.34).clip(0)/.66)**1.35,0,1)**1.05+.6;u=d/L;m=np.clip(L-d+.5,0,1);h=np.sqrt(np.clip(1-u*u,0,1))*L*sch-1.6*(1-np.abs(np.sin(u*z*2.6+t*5+e*6)))**3*(1-sm(.6,.95,t))+su-(9*np.clip(u,0,1)**5 if base is not None else 0)
        if base is not None:h=h+base[j];r=sm(0,radice,t);h=h*r+(base[j]-4)*(1-r)
        A=s.H[j];q=np.clip(.5+.5*(h-A)/k,0,1)*(u<1);s.H[j]=np.where(u<1,somma(A,h,k),A);W_=q*(sm(.02,radice*1.1,t) if radice else 1)
        s.T[j]=s.T[j]*(1-q)+t*q;s.U[j]=s.U[j]*(1-q)+np.clip(1-u*u,0,1)*q;s.E[j]=s.E[j]*(1-q)+e*q;s.W[j]=s.W[j]*(1-q)+W_*q;s.M[j]=np.maximum(s.M[j],m*(sm(.0,.10,t) if radice else 1))
def arde(H,T,U,E,F,seme=1,luce=0.):   # colore della fiamma: la luce viene da dentro, la direzione serve solo a dare volume
    nx,ny,nz=normali(sfoca(H,1));l=-.02+.46*U**.9+.26*(nx*LU[0]+ny*LU[1]+nz*LU[2])+.20*np.exp(-((T-.34)/.20)**2)-.10*sm(.6,1,T)+(E-.5)*.14+.05*rm_(20,seme)+luce;l=l-np.clip((sfoca(H,5)-H)*.028,-.08,.34)-np.clip((sfoca(H,18)-H)*.010,-.06,.24)-.20*(1-sm(0,.16,T))
    return np.clip(rampa(fondi(F['f'],F['pt'],np.clip(sm(.45,1,T)*.8+.10*rm_(26,seme+1),0,1)),l),0,1)
def orlo(m,w,seme,c):   # l'inchiostro del contorno prende il colore di quello che racchiude
    k=sfoca(m,w*.8);k=k+.35*(np.pad(k,((2,0),(2,0)),mode='edge')[:N,:N]-k);v=np.clip(.13+.04*rm_(26,seme),.05,.25);return immagine(np.zeros((N,N,3),np.float32)+esa(c),np.clip((k-v)*9,0,1))
LATO=[[(340,570),(262,530),(208,474),(166,424),(146,352)],[(340,500),(254,450),(200,386),(156,330),(148,250)],[(340,430),(250,370),(204,300),(166,244),(172,166)],[(350,360),(262,296),(222,222),(202,164),(226,92)]]
def dietro(z,F,G,seme):
    f=Fuoco();R=random.Random(seme+9);[f.lingua(z.P([(x+R.uniform(-9,9),y+R.uniform(-16,16)) for x,y in P_]),w,-10,R.random(),4) for P_ in LATO for w in(58,34)];[f.lingua(z.P(P_),w,su,e,5) for P_,w,su,e in lingue(G,11,seme,112,(.66,1.),-16,1.1)];[f.lingua(z.P(P_),w,su,e,3) for P_,w,su,e in lingue(G,14,seme+1,58,(.5,1.),0,.7)];[f.lingua(z.P(P_),w,su,e,3) for P_,w,su,e in lingue(G,16,seme+2,22,(.45,1.),6)]
    m=np.clip(f.M,0,1);H=riempi(np.where(m>.02,np.maximum(f.H,-40)+44,0),m,3);C=arde(H,f.T,f.U,f.E,F,seme);return ombra(m,8,14,10,.5)+orlo(m,8,seme,mix(F['china'],INK,.55))+immagine(C,m)
def riga(z,P_,w,a=.3,b=.4,c=INK,op=1,j=.08):return brush(z.P(P_),w,a,b,c,op,j)
def occ(z,F,o,k,look,i,g=0):
    x,y=z.p(o[0],o[1]);o=(x,y,o[2],z.g(o[3]),o[4]*z.sp);a,e=o[2],o[4];su,gi=ap_(o,k,g);E=cr(su)+cr(gi);cx,cy=x+look[0],y+look[1]+1;ir=15.2;R=random.Random(i+80);d,c,l=F['iride']
    s=f'<path d="{path(E)}" fill="#ddd0b4"/>'+sf(x+e*a*.85,y+6,15,16,'#84606c',.75,0)+sf(x-e*a*.85,y+5,12,14,'#a85c5c',.75,0)
    for _ in range(6):q=R.choice((-1,1));v=R.uniform(.0,.30)*a;s+=brush([(x+q*a*1.02,y+v*.7+4),(x+q*a*.84,y+v),(x+q*a*.66,y+v+R.uniform(-4,4))],1.9,.1,.8,'#a83a3a',.6)
    s+=f'<circle cx="{cx}" cy="{cy}" r="{ir+3.4}" fill="{INK}"/><circle cx="{cx}" cy="{cy}" r="{ir}" fill="{d}"/>'+sf(cx,cy+6,13.5,10,c,.95,0)+sf(cx-1,cy+11,8,4.4,l,.85,0)
    for q in range(26):h=q/26*6.283+R.uniform(-.08,.08);n=R.uniform(.44,.68);s+=brush([(cx+math.cos(h)*ir,cy+math.sin(h)*ir),(cx+math.cos(h)*ir*n,cy+math.sin(h)*ir*n)],2.2,.02,.9,'#140a1c' if q%3 else l,.75)
    s+=f'<circle cx="{cx}" cy="{cy}" r="5.4" fill="#07040e"/>';T=cr(su);s+=f'<path d="{path(T+[(p[0],p[1]+10) for p in T[::-1]])}" fill="#1c0c1c" opacity=".66" filter="url(#b5)"/><ellipse cx="{cx-6.5}" cy="{cy-2}" rx="3.4" ry="2.8" fill="#fffdf4"/><circle cx="{cx+6.5}" cy="{cy+7}" r="1.4" fill="#fff"/>'
    s=clip(E,s)+brush([(p[0],p[1]+1.5) for p in gi],3.6,.2,.2,F['ombretto'][0],.9)+brush(gi,3.6,.25,.3)
    coda=occhio_q(o,[(1.0,.10),(1.16,.0),(1.34,-.16)]);s+=brush([(p[0],p[1]-1) for p in su]+coda[1:],9.5,.22,.25,j=.04)   # la riga di matita, sempre dritta
    for t in(.50,.62,.74,.86,.96):
        p=at(cr(su),t);h=(t-.38)*17*e;s+=brush([(p[0],p[1]-1),(p[0]+h*.5,p[1]-7),(p[0]+h*1.25,p[1]-13-4*t)],4.2,.02,.9)
    return s
def testa2(z,F,G,seme,ap=(.6,.6),look=((0,2),(0,2)),al=((0,0,0),(0,0,0)),riso=0,g=0,sorella=None,interno=1):
    H,M,S=capo2(z,al,riso);mt=masc(cr(z.P([(360,800),(345,860),(340,960),(500,960),(506,850),(530,690),(440,780)]),True));Hc=gonfia(mt,52,1500)
    for q in(([(372,846),(384,890),(396,930)],7,9,6),([(478,770),(462,840),(436,910)],9,13,-8)):z.solco(Hc,*q)
    p=pelle2(z,F,H,S);X,Y=z.loc();LSm=sfoca(masc(cr(z.P(mo(LS,riso)))+cr(z.P(mo(LL,riso)))[::-1]),.8);LGm=sfoca(masc(cr(z.P(mo(LL,riso)))+cr(z.P(mo(LG,riso)))),.8);p=fondi(p,F['bocca'],np.clip(LSm*.96+LGm*.9,0,.96))
    # collo: sta nell'ombra della mascella
    k=np.clip(sm(960,850,Y)*.34+.10,0,.5);s=ombra(mt,6,10,8,.5)+orlo(mt,7,seme+3,INK)+immagine(luci(riempi(np.where(mt>.02,Hc,0),mt),fondi(F['pelle'],F['ombretto'],.35+YY*0),base=.42,forza=.56,cavo=.03,seme=seme+4,scuro=k),mt,1)+riga(z,[(372,850),(384,890),(396,934)],5)+riga(z,[(474,790),(460,846),(438,906)],6)
    # fronte -> fiamma: le ciocche davanti poggiano sulla testa e se ne staccano
    f=Fuoco();f.H=np.where(M>.02,H,-1e3).astype(np.float32);f.M=M.copy();Hb=sfoca(np.where(M>.02,H,0),13)
    CI=lingue(G,20,seme+2,50,(.45,.80),3,.35,5.)+lingue(G,26,seme+3,24,(.30,.72),9,.35,5.)
    for P_,w,su,e in lingue(G,13,seme+8,54,(.36,.56),0,.3,5.,.06)+CI:f.lingua(z.P(P_),w,su,e,6,Hb,.20)
    H=np.where(f.M>.02,np.maximum(f.H,-6),0);M=f.M;H=riempi(H,M,3);W=sfoca(f.W,1.2)
    # la fiamma illumina la fronte; quella della sorella il lato di dentro
    nx,ny,nz=normali(sfoca(H,2.4));lu=np.clip(-ny*1.15-.08,0,1)*np.exp(-np.clip(Y-380,0,900)/210)*.55;ls=np.clip(((nx if z.sp>0 else -nx)*.92-ny*.12-.52)/.40,0,1)*sm(486,548,X)*(1-.6*sm(660,840,Y))
    sc=.13*sm(470,556,X)*(z.sp>0)+.12*sm(330,250,X)*(z.sp<0)+.10*sm(740,840,Y);C=luci(leviga(H,.5),p,base=.40,forza=.62,cavo=.036,grana=.010,seme=seme+5,scuro=sc)
    C=C+(1-C)*lu[...,None]*esa(F['alone']);ls=np.clip(ls*(.62 if z.sp>0 else .40),0,.45);C=C*(1-ls[...,None])+esa(sorella['f'][1])*ls[...,None]*(.55+.6*C.max(-1,keepdims=True))
    k=np.clip(nx*HV[0]+ny*HV[1]+nz*HV[2],0,1)**34;C=C+(1-C)*(k*(.16+.55*LGm+.25*LSm)*np.clip(.7+.3*rm_(7,seme),.2,1.2))[...,None]*esa('#fff4e6')
    H0=sfoca(leviga(H),1);kk=np.clip((sfoca(H0,3.4)-H0-2.2)/2.0,0,1)[...,None]*.8*(1-W[...,None]);C=C*(1-kk)+esa(mix(F['china'],INK,.5))*kk
    Cs=arde(H,f.T*0+.35,np.clip(S*1.0,0,1)*.62,f.E,F,seme+7,-.12);S_=np.clip(S,0,1)[...,None]*.92;C=C*(1-S_)+Cs*S_;Cf=arde(H,f.T,f.U,f.E,F,seme+6,-.20*(1-sm(.10,.46,f.T)));C=C*(1-W[...,None])+Cf*W[...,None]
    kb=((1-sm(.62,.96,sfoca(M,1.8)))*(1-W*.6))[...,None]*.9;C=C*(1-kb)+esa(mix(F['china'],INK,.5))*kb
    s+=ombra(M,8,14,10,.62)+orlo(M,8,seme,mix(F['china'],INK,.5))+immagine(C,M)
    R_=random.Random(seme+11);cf=mix(F['china'],F['f'][1],.22)   # china tra le ciocche, del colore della fiamma
    for P_,w,su,e in CI:
        Q=np.array(cr(P_,False,6));d_=np.gradient(Q,axis=0);d_/=np.hypot(*d_.T)[:,None]+1e-9;n=len(Q);a_=int(n*R_.uniform(.03,.10));b_=int(n*R_.uniform(.36,.72));g_=R_.choice((-1,1));k_=np.array([w*.46*(.05+.95*float(sm(0,.40,i/n))) for i in range(n)]);Q=Q+np.stack([-d_[:,1],d_[:,0]],1)*(k_*g_)[:,None];s+=riga(z,[tuple(q) for q in Q[a_:b_:5]],R_.uniform(2.,3.6),.3,.7,cf,R_.uniform(.55,.85))
    for i,(o,l) in enumerate(zip(OC,look)):s+=occ(z,F,o,ap[i],l,i+seme,g)
    ch=mix(F['china'],INK,.55)
    for (P_,*_x),w in [q for q in zip(RU,(0,3.4,3.2,2.2,3,2.6,3.4,2.8,2.4,2.4,2,0)) if q[1]]:s+=riga(z,P_,w,.35,.45,ch,j=.12)
    for o in OC:
        for L_,w,b_ in(([(-1.16,.02),(-.76,-.46),(-.02,-.66),(.72,-.54),(1.32,-.08)],4.6,.4),([(-.94,.62),(-.3,.86),(.5,.80),(1.1,.42)],3,.45),([(-.8,.94),(-.1,1.18),(.6,1.08),(1.16,.68)],3.4,.45)):s+=riga(z,occhio_q(o,L_),w,.35,b_,ch)
    s+=riga(z,mo(LL,riso),6.5,.2,.2,INK,j=.05)+riga(z,[(316,787),(344,792),(372,786)],3.6,.45,.5,ch)+riga(z,[(288,690),(281,703),(288,714),(299,715)],3.4,.4,.45,ch)+riga(z,[(365,682),(377,697),(371,712),(360,714)],3.6,.4,.45,ch)
    s+=shape(z.P([(295,710),(302,705),(308,711),(302,715)]),INK)+shape(z.P([(341,711),(350,705),(358,709),(350,715)]),INK)+riga(z,[(311,714),(319,719),(327,720),(336,716)],2.4,.5,.5,ch,.8)
    s+=''.join(riga(z,[(x,y),(x+(x-342)*.07,y+l)],1.7,.3,.7,ch,.7) for x,y,l in((303,737,6),(314,732,6),(362,731,6),(376,736,7),(388,744,6)))
    s+=riga(z,[(548,566),(561,556),(571,574),(571,610),(562,638)],4,.3,.4,ch)+riga(z,[(549,586),(558,598),(552,624),(546,640)],4,.3,.4,ch)
    if z.sp>0:s+=hatch(z.P([(528,664),(510,704),(480,756)]),z.P([(498,656),(482,698),(456,740)]),11,3.2,.06,c=ch,lo=.4,hi=.95)+hatch(z.P([(556,500),(552,560)]),z.P([(530,506),(526,560)]),8,3,.05,c=ch,lo=.4,hi=.9)
    else:s+=hatch(z.P([(238,634),(257,690),(284,758)]),z.P([(262,640),(278,690),(300,750)]),12,3,-.06,c=ch,lo=.35,hi=.95)+hatch(z.P([(244,470),(248,540)]),z.P([(264,474),(266,536)]),7,2.8,-.05,c=ch,lo=.4,hi=.9)
    x,y=z.p(404,722);s+=sf(x+1,y+2,4.4,3.8,'#1a0c18',.6,0)+f'<circle cx="{x:.1f}" cy="{y:.1f}" r="3.4" fill="#2a1020"/><circle cx="{x-1:.1f}" cy="{y-1.2:.1f}" r="1.1" fill="#d8a0a8" opacity=".8"/>'   # il neo: dal lato di dentro, tutte e due
    return s
# ═══ I PANNI: due camicette accollate, un cappotto di velluto solo. Coordinate vere, non quelle della testa
VE=('#7f5aae','#33194f','#0c0518');RA=('#d2b468','#745626','#241020');SA=('#6f9c98','#1e4350','#0a1024');SB=('#c07884','#5e2036','#1c0818')
CO_A=[(300,962),(334,980),(390,990),(446,984),(490,962)]   # l'orlo di sopra del colletto
def tess(m,alto,seme,pal,pieghe=(),H0=None,vell=0,trama=.5,giri=2600,om=1,**k):
    H=gonfia(m,alto,giri)+(H0 if H0 is not None else 0)
    for q in pieghe:solco(H,*q)
    H=H+rm_(26,seme)*1.8+(rm_(3,seme+2)*.5 if vell else 0)+trama*(.5*np.sin((XX+YY*.95)*1.1+rm_(4,seme+1)*.5)+rm_(2,seme+2)*.4);H=riempi(H,m);u=np.clip(.55*rm_(26,seme+3)+.3*rm_(8,seme+4)-.4,0,1);p=fondi(pal,('#d8ccb0','#8c7c74','#2c2238'),u*(0 if vell else .25));C=luci(H,p,base=.42,forza=.60,cavo=.034,grana=.020,seme=seme,**k)
    if vell:nz=normali(sfoca(H,2.4))[2];r=(np.clip(1-nz,0,1)**1.5*vell*np.clip(.8+.35*rm_(16,seme+6),.2,1.4))[...,None];C=C+(1-C)*np.clip(r,0,.7)*esa('#b79ae6')   # il velluto si accende di taglio
    return (ombra(m,9,15,11,.62) if om else '')+contorno(m,8,seme)+immagine(C,m,1)
def fodera():   # il dietro del colletto, da dentro: raso scuro tra i due colli
    m=masc(cr([(440,1000),(500,978),(560,990),(612,994),(668,978),(716,956),(780,960)],False)+[(800,1200),(430,1200)]);H=gonfia(m,30,500)
    for x in(520,556,600,642,684):solco(H,[(x,985),(x+(600-x)*.1,1040),(x+(600-x)*.2,1110)],9,6,4)
    return tess(m,1,395,('#6a4478','#2a1438','#0a0412'),[],H,0,0,300,bagno=.35,luc=12,scuro=.10+.18*sm(985,1060,YY))+brush([(498,986),(560,999),(612,1003),(668,987),(712,966)],3,.2,.2,'#8a6a9c',.6)
def cappotto2():
    m=masc(cr([(330,980),(262,1000),(190,1034),(134,1086),(100,1150),(84,1220),(80,1300)],False)+[(1122,1300)]+cr([(1120,1220),(1104,1140),(1068,1070),(1012,1012),(944,972),(874,950)],False)+[(600,1060)])
    pg=[([(248,1012),(214,1080),(196,1200)],14,18,10),([(966,990),(1000,1062),(1010,1200)],14,18,-10),([(150,1100),(196,1136),(206,1190)],11,12,8),([(1070,1080),(1026,1120),(1010,1170)],11,12,-8),([(120,1160),(160,1180),(196,1176)],10,9,7),([(1094,1150),(1050,1172),(1012,1166)],10,9,-7),([(262,1130),(280,1170),(278,1210)],12,10,6)]
    s=fodera()+tess(m,96,401,VE,pg,None,.72,trama=0,scuro=.05*sm(980,1200,YY)+.07*sm(780,1090,XX))
    lu=np.clip(1-np.hypot((XX-190)/170,(YY-1030)/90),0,1);lv=np.clip(1-np.hypot((XX-1010)/170,(YY-1010)/90),0,1);s+=tinta_(FA['alone'],lu*.20*m*sm(.8,1,sfoca(m,6)))+tinta_(FB['alone'],lv*.18*m*sm(.8,1,sfoca(m,6)))
    return s+''.join(brush(P_,w,.3,.5) for P_,w in(([(246,1014),(214,1080),(198,1196)],7),([(968,992),(1000,1062),(1008,1196)],8),([(150,1100),(196,1136),(204,1184)],5),([(1070,1080),(1026,1120),(1012,1164)],5)))+hatch([(1086,1110),(1104,1200)],[(1044,1124),(1052,1200)],14,4,.05,lo=.4,hi=.95)+hatch([(110,1140),(98,1200)],[(142,1150),(134,1200)],8,3.6,.05,lo=.4,hi=.9)
def V_():return masc(cr([(296,940),(300,1010),(350,1110),(430,1200),(500,1300)],False)+cr([(720,1300),(790,1190),(862,1090),(904,990),(900,900)],False))
def camicetta(k):
    f=(lambda x:x) if k==0 else (lambda x:1204-x);pal=SA if k==0 else SB;dy=0 if k==0 else -20;P_=lambda L:[(f(x),y+dy) for x,y in L]
    m=masc(cr(P_([(312,978),(280,1010),(262,1080),(262,1320),(630,1320),(612,1130),(592,1050),(556,1002),(500,978)]),False))*V_();X=f(XX) if k else XX;Y=YY-dy
    cx=398+(Y-980)*.10;u=(X-cx)/(1+np.maximum(Y-980,-300)*.0016);t=((u/11.5)%1);pi=np.where((np.abs(u)>14)&(np.abs(u)<74),np.where(t<.72,t/.72,1-(t-.72)/.28)*4.2,0)*sm(975,1000,Y);H0=sfoca(np.nan_to_num(pi),1.4)-3*np.exp(-((np.abs(u)-13)/1.8)**2)
    pg=[([(f(x),y+dy) for x,y in q],w,h,l*(1 if k==0 else -1)) for q,w,h,l in(([(520,990),(560,1060),(570,1180)],10,13,-8),([(486,1010),(506,1090),(500,1200)],9,10,7),([(312,1000),(316,1060),(336,1130)],9,10,6))]
    s=tess(m,46,420+k*10,pal,pg,H0,0,0,1400,scuro=.22*sm(1050,985,Y)*np.exp(-(u/140)**2)+.12*sm(560,620,X),bagno=.42,luc=13)
    for j in range(5):
        x,y=f(398+j*5.2),1024+dy+j*44;s+=sf(x+3,y+5,9,8,'#05030a',.75,0)+f'<circle cx="{x}" cy="{y}" r="8.6" fill="{INK}"/>';b=np.clip(6.8-np.hypot(XX-x,YY-y)+.5,0,1);h=np.sqrt(np.clip(48-(XX-x)**2-(YY-y)**2,0,None))*.9;s+=immagine(luci(h,('#f4ecd8','#a89a94','#3a2c40'),base=.44,forza=.6,bagno=.9,luc=30,seme=3),b)
    return s
def colletto(k):   # alto e rigido, con la gala in cima: il collo ci entra dentro
    f=(lambda x:x) if k==0 else (lambda x:1204-x);pal=SA if k==0 else SB;dy=0 if k==0 else -20;P_=lambda L:[(f(x),y+dy) for x,y in L];X=f(XX) if k else XX;Y=YY-dy
    m=masc(cr(P_(CO_A),False)+cr(P_([(494,990),(504,1016),(462,1034),(398,1042),(334,1032),(292,1010),(296,988)]),False));u=np.clip((X-396)/104,-1,1);a=np.arcsin(u)/math.pi;H0=2.6*np.abs(np.sin(a*math.pi*19))
    H=np.sqrt(np.clip(1-u*u,0,1))*46+H0;s=ombra(m,8,16,10,.7)+contorno(m,7,440+k);p=fondi(pal,('#8fb4ae','#35626a','#101a30') if k==0 else ('#d8949a','#7c3048','#280c20'),.25+YY*0);s+=immagine(luci(riempi(np.where(m>.02,H+rm_(20,441)*1.2,0),m),p,base=.40,forza=.62,cavo=.05,bagno=.35,luc=16,seme=442,scuro=.26*sm(1006,966,Y)),m,1)
    for L_,n,w,sd,su in(([(290,1012),(334,1034),(398,1044),(462,1036),(506,1014)],13,15,450,-1),([(290,972),(334,990),(392,998),(448,993),(498,970)],16,25,460,1)):   # la gala: una striscia arricciata, onda dopo onda, piu' larga dove e' libera
        L_=P_(L_);j,d,t,z=lin(L_,44,10);z=z*(1 if k==0 else -1);fa=t*n+.35*np.sin(t*13+k)+.22*np.sin(t*31);on=np.sin(fa*2*math.pi);li=(z*su<0);ar=np.sqrt(np.clip(1-(2*t-1)**2,0,1));L2=np.where(li,w*(1+.26*on+.10*np.sin(fa*4*math.pi+1)),w*.30)*(.45+.55*ar)+1;g=np.zeros((N,N),np.float32);h=g.copy();uu=np.clip(d/L2,0,1);g[j]=np.clip(L2-d+.5,0,1);h[j]=(on*4.6*np.where(li,.25+.75*uu,.2)+4*np.sqrt(1-uu**4)+18*ar)*(g[j]>0)
        s+=ombra(g,5,9,5,.66)+contorno(g,6,sd)+immagine(luci(riempi(h,g,2),[mix(a_,b_,.5) for a_,b_ in zip(pal,('#f6eedc','#a898a4','#2a1c3c'))],base=.42,forza=.64,cavo=.075,bagno=.25,luc=16,seme=sd),g,1)
        Q=np.array(cr(L_,False,60));Lq=np.linspace(0,1,len(Q));nr=np.gradient(Q,axis=0);nr=nr/np.hypot(*nr.T)[:,None]
        for i in range(n):   # la china entra nelle pieghe
            for q0 in np.linspace(0,1,400):
                if abs(q0*n+.35*math.sin(q0*13+k)+.22*math.sin(q0*31)-(i+.75))<.02:
                    c=int(q0*(len(Q)-1));x,y=Q[c];nx,ny=-nr[c][1]*(1 if k==0 else -1),nr[c][0]*(1 if k==0 else -1);e=-su*w*.72*(.45+.55*math.sqrt(max(0,1-(2*q0-1)**2)));s+=brush([(x,y),(x+nx*e*.5+1,y+ny*e*.5),(x+nx*e+1.5,y+ny*e)],2.6,.1,.6,mix(pal[2],INK,.4),.85);break
    return s
def risvolti():   # collo a scialle, raso consumato: la luce ci scorre sopra per lungo
    s=''
    for k,(Q,pg) in enumerate((([(302,958),(262,980),(222,1012),(200,1060),(212,1112),(258,1166),(330,1226),(400,1310),(520,1310),(444,1214),(368,1122),(318,1040),(300,990)],[([(286,985),(262,1050),(290,1120),(350,1190)],20,6,9),([(214,1050),(244,1076),(280,1080)],8,5,6),([(236,1128),(280,1124),(322,1108)],8,4,-6),([(300,1190),(346,1170),(380,1150)],8,4,-5)]),
        ([(900,934),(944,956),(984,990),(1006,1040),(994,1092),(950,1146),(880,1210),(806,1310),(690,1310),(764,1206),(836,1108),(884,1022),(904,966)],[([(916,964),(944,1030),(918,1102),(858,1172)],20,6,-9),([(992,1030),(960,1056),(926,1058)],8,5,-6),([(968,1108),(926,1104),(884,1088)],8,4,6),([(906,1174),(862,1152),(828,1130)],8,4,5)]))):
        m=masc(cr(Q,True));s+=tess(m,32,474+k*5,RA,pg,rm_(12,480+k)*.8,0,0,1400,bagno=.62,luc=9,scuro=.05+.07*(k==1)+.05*sm(1080,1200,YY))
        q=cr(Q,True,10);c=np.array(q).mean(0);n=len(q);I=[]
        for i in range(0,n,1):
            a_,b_=np.array(q[i-2]),np.array(q[(i+2)%n]);d=b_-a_;d=d/(np.hypot(*d)+1e-9);nn=np.array((-d[1],d[0]));p=np.array(q[i]);I.append(tuple(p+nn*11*(1 if nn@(c-p)>0 else -1)))
        s+=''.join(brush(I[i:i+3],2.6,.2,.2,'#4a2c1c',.8) for i in range(0,n-3,4))+''.join(brush(P_[0][:2]+[((P_[0][1][0]+P_[0][2][0])/2,(P_[0][1][1]+P_[0][2][1])/2)],2.6,.2,.7,'#3a1c18',.7) for P_ in pg[1:])
    return s
# ═══ I GIOIELLI: un paio di orecchini in due, e una catenella sola che tiene la fialetta: ciano e rosa, che non si mescolano
def goccia_v(x,y,w,h,pal,seme):   # goccia di vetro soffiato
    X,Y=(XX-x)/w,(YY-y)/h;r=np.where(Y<0,np.clip(1+Y*.92,0,1)**1.25,np.sqrt(np.clip(1-Y*Y,0,1)));d=np.abs(X)/np.maximum(r,1e-3);m=np.clip((r-np.abs(X))*w+.5,0,1)*(np.abs(Y)<1.05);H=np.sqrt(np.clip(1-d*d,0,1))*r*w*.9*m;C=luci(riempi(H,m,2),pal,base=.42,forza=.5,bagno=1.,luc=40,seme=seme);k=(np.exp(-((X-.42*r)/.22)**2)*sm(-.4,.3,Y)*.45*m)[...,None];C=C+(1-C)*k*esa(pal[0])
    return ombra(m,5,8,4,.6)+contorno(m,5,seme)+immagine(C,m,1)+f'<ellipse cx="{x-w*.34:.1f}" cy="{y+h*.05:.1f}" rx="{w*.16:.1f}" ry="{h*.2:.1f}" fill="#fff" opacity=".9"/>'
def perlina(x,y,r):return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r+1.8:.1f}" fill="{INK}"/><circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="#8a5c22"/><circle cx="{x-r*.14:.1f}" cy="{y-r*.16:.1f}" r="{r*.74:.1f}" fill="#d6a444"/><circle cx="{x-r*.34:.1f}" cy="{y-r*.36:.1f}" r="{r*.3:.1f}" fill="#fff2c0"/>'
def orecchino(z,pal,seme):
    x,y=z.p(556,664);g=[(x-2,y-9),(x-4.4,y-2),(x-1,y+3.4),(x+3,y),(x+2.6,y-6)];return goccia_v(x+.5,y+29,8.6,17,pal,seme+2)+brush([(x-1,y+3),(x+.4,y+14)],5.4,.02,.02)+brush([(x-1,y+3),(x+.4,y+14)],2.6,.02,.02,'#d8a848')+brush(g,5,.1,.1)+brush(g,2.4,.1,.1,'#f0cc78')+perlina(x+.4,y+13.5,4)
FX,FY=604,1112
def fialetta():
    s='';a,b=(400,1024),(806,1003)
    def cat(p,q,giu,n=26):return [(p[0]+(q[0]-p[0])*t,p[1]+(q[1]-p[1])*t+giu*(1-(1-t)**2.0)*1. ) for t in np.linspace(0,1,n)]
    for (p,q,g_) in((a,(FX-9,FY-58),(0,0)),(b,(FX+9,FY-58),(0,0))):   # maglie: una di piatto, una di taglio
        P_=[(p[0]+(q[0]-p[0])*t,p[1]+(q[1]-p[1])*t+26*math.sin(math.pi*t)*(1-.35*t)) for t in np.linspace(0,1,80)];Q=np.array(P_);L=np.r_[0,np.cumsum(np.hypot(*np.diff(Q,axis=0).T))];n=int(L[-1]/8.4);u=np.linspace(0,L[-1],n+1);Q=np.stack([np.interp(u,L,Q[:,0]),np.interp(u,L,Q[:,1])],1);s+='<g filter="url(#b5)">'+brush([(x+4,y+9) for x,y in Q],8,.02,.02,'#05030a',.6)+'</g>'
        for i in range(n):
            (x0,y0),(x1,y1)=Q[i],Q[i+1];x,y,r=(x0+x1)/2,(y0+y1)/2,math.degrees(math.atan2(y1-y0,x1-x0));t=random.uniform(-6,6)
            s+=(f'<g transform="translate({x:.1f} {y:.1f}) rotate({r+t:.1f})"><ellipse rx="6.6" ry="4.4" fill="none" stroke="{INK}" stroke-width="5.4"/><ellipse rx="6.6" ry="4.4" fill="none" stroke="#a8782e" stroke-width="2.8"/><path d="M-6 -1.6A6.6 4.4 0 0 1 3 -4" fill="none" stroke="#ffe9a8" stroke-width="1.7" stroke-linecap="round"/></g>' if i%2 else f'<g transform="translate({x:.1f} {y:.1f}) rotate({r+t:.1f})"><path d="M-6 0L6 0" stroke="{INK}" stroke-width="6.4" stroke-linecap="round"/><path d="M-5.6 .2L5.6 .2" stroke="#7c5420" stroke-width="3.6" stroke-linecap="round"/><path d="M-4 -.8L3 -.8" stroke="#f4cf7c" stroke-width="1.3" stroke-linecap="round"/></g>')
    for (x,y),sd in((a,500),(b,504)):   # le spille sul colletto: piccole, d'ottone, a foglia
        s+=sf(x+3,y+6,12,10,'#05030a',.6,0)+perlina(x,y,8.4)+f'<circle cx="{x}" cy="{y}" r="4" fill="{"#e84484" if sd==500 else "#16a8bc"}" stroke="#3a1c18" stroke-width="1.4"/><circle cx="{x-1.3}" cy="{y-1.4}" r="1.2" fill="#fff"/>'
    # la boccetta
    x,y=FX,FY;c=lambda P:[(x+a_,y+b_) for a_,b_ in P];Q=cr(c([(-9,-36),(9,-36),(10,-24),(24,-14),(29,6),(25,26),(12,35),(-12,35),(-25,26),(-29,6),(-24,-14),(-10,-24)]),True);m=masc(Q);H=gonfia(m,24,300,3)
    on=XX-x+7*np.sin((YY-y)*.10+.6)+2.4*np.sin((YY-y)*.27);liv=sm(-9,-7,YY-y+on*.03);p=fondi(fondi(('#c8fff4','#16a8bc','#0a2a5c'),('#ffd8e4','#e84484','#5a0e46'),sm(-1.4,1.4,on)),('#dfe8dc','#8c9c98','#2c3040'),1-liv);C=luci(riempi(H,m,3),p,base=.44,forza=.52,bagno=.9,luc=46,seme=510);bo=np.exp(-((sfoca(m,3)-.72)/.14)**2)[...,None]*.35;C=C*(1-bo)+esa('#120a20')*bo;C=C+(1-C)*(np.exp(-((XX-x-15)/4)**2-((YY-y-12)/13)**2)*.45*m)[...,None]
    s+=ombra(m,7,13,7,.7)+contorno(m,7,511)+immagine(C,m,1)+brush([(x-17,y-8),(x-21,y+5),(x-18,y+18)],5,.3,.5,'#fffef4',.9)+brush([(x-27,y-7),(x,y-5),(x+27,y-8)],2,.2,.2,'#f4fff4',.6)
    def ott(P_,w,c='#c08c34',l='#fbe2a0'):return brush(P_,w+5,.02,.02)+brush(P_,w,.02,.02,c)+brush([(a_-w*.16,b_-w*.2) for a_,b_ in P_],w*.3,.1,.1,l,.95)
    s+=ott([(x,y-37),(x,y-50)],12,'#9a6a40','#e0b888')+''.join(brush([(x-5,y-40-i*4),(x+5,y-41-i*4)],1.3,.2,.4,'#4a2a18',.7) for i in range(3))+ott([(x-11,y-34),(x,y-32.4),(x+11,y-34)],5.5)+ott([(x-8,y-50),(x,y-49),(x+8,y-50)],5)+ott([(x-4,y-54),(x-4.6,y-60),(x,y-64),(x+4.6,y-60),(x+4,y-54)],3);return s
# ═══ L'INTRECCIO: le ciocche di dentro lasciano le due chiome, si girano attorno due volte e si aprono in punta
def treccia_p(c,k,R):   # una ciocca: k da -1 a 1 dice dove sta nel fascio
    g=1 if c==0 else -1;X0=606;j=lambda q:R.uniform(-q,q);r=lambda f,y,l:(X0-g*f+k*l+j(3),y+j(4))
    if c==0:b=[(476+k*92,392-18*abs(k)+k*14),(500+k*66,322+k*4)]
    else:b=[(742+k*92,378-18*abs(k)-k*14),(716+k*66,306-k*4)]
    P_=b+[r(34,258,26),r(-26,208,19),r(-22,168,15),r(25,122,12)]
    q=0 if k<-.3 else 1 if k<.42 else 2;m=(k-(-.65,.06,.71)[q])*3;v=[(24,92),(27,68),(14,46)] if q==0 else [(38,84),(36,52),(56,14)] if q==1 else [(50,98),(72,78),(74,50)]   # in punta si aprono in tre lingue: una lunga, due corte
    return P_+[(X0-g*(x+m*(3-i*1.2)),y+(6 if c else 0)) for i,(x,y) in enumerate(v)]
def intreccio():
    f=Fuoco();K=np.zeros((N,N),np.float32);R=random.Random(12);V=[]
    for c in(0,1):
        for i in range(9):k=-1+2*i/8;V.append((treccia_p(c,k,R),c,R.uniform(24,34)*(1.15-.35*abs(k)),R.random(),R.uniform(-2,2)))
    R.shuffle(V)
    for P_,c,w,e,su in V:
        j,d,t,z=lin(P_,w*.7,12);g=1 if c==0 else -1;L=w/2*(.55+.45*sm(0,.2,t))*np.clip(1-((t-.62).clip(0)/.38)**1.9,0,1)+.6;u=d/L;on=11*g*np.cos(math.pi*(YY[j]-233)/88)*sm(330,270,YY[j]);h=np.sqrt(np.clip(1-u*u,0,1))*L*.55+on+su-1.3*(1-np.abs(np.sin(u*z*2.4+t*7+e*6)))**3;A=f.H[j];b=np.clip(.5+.5*(h-A)/3,0,1)*(u<1);f.H[j]=np.where(u<1,somma(A,h,3),A);al=np.clip(L-d+.5,0,1)*sm(.02,.15,t)
        f.T[j]=f.T[j]*(1-b)+t*b;f.U[j]=f.U[j]*(1-b)+np.clip(1-u*u,0,1)*b;f.E[j]=f.E[j]*(1-b)+e*b;K[j]=K[j]*(1-b)+c*b;f.M[j]=np.maximum(f.M[j],al)
    m=(f.M>.01)*1.;H=riempi(np.where(m>0,np.maximum(f.H,-40)+46,0),m,3);T_=.22+.70*f.T;a=arde(H,T_,f.U,f.E,FA,610);b=arde(H,T_,f.U,f.E,FB,612);k=sfoca(K,1.4)[...,None];C=a*(1-k)+b*k;v=(4*k*(1-k))*.55;C=C*(1-v)+esa('#7a48d0')*v
    al=f.M*sm(368,322,YY);lib=sm(330,268,YY);fu=1-sm(0,.5,f.M)*(1-sm(.80,.97,al));o1=orlo_m(al,7,614)*lib*fu;c=np.where(XX[...,None]<606+0*k,esa(mix(FA['china'],INK,.5)),esa(mix(FB['china'],INK,.5)))
    return ombra(al*lib,7,12,9,.5,fu)+immagine(c.astype(np.float32),o1)+immagine(C,al)
def orlo_m(m,w,seme):k=sfoca(m,w*.8);k=k+.35*(np.pad(k,((2,0),(2,0)),mode='edge')[:N,:N]-k);v=np.clip(.13+.04*rm_(26,seme),.05,.25);return np.clip((k-v)*9,0,1)
PEZZI2=dict(fa=lambda:dietro(A_,FA,GA,300),fb=lambda:dietro(B_,FB,GB,340),ta=lambda:testa2(A_,FA,GA,320,ap=(.50,.50),look=((-4,2),(-3,2)),sorella=FB),tb=lambda:testa2(B_,FB,GB,360,ap=(.66,.62),look=((-11,2),(-12,1)),al=((-1,3,2),(2,10,5)),riso=.5,sorella=FA),
 inn=intreccio,ge=lambda:orecchino(A_,('#ffd0e0','#e0407e','#4a0c3c'),520)+orecchino(B_,('#d0fff6','#18a6bc','#0a2450'),530),fi=fialetta,ca=cappotto2,cm=lambda:camicetta(0)+camicetta(1),ri=risvolti,co=lambda:colletto(0)+colletto(1))
ORD=['fa','fb','ca','cm','ri','ta','tb','inn','co','ge','fi']
def fai2(k):random.seed(808+sum(map(ord,k)));_n[0]=(sum(map(ord,k))*37%900)*100;return PEZZI2[k]()   # ogni pezzo ha il suo seme: si possono fare insieme
if __name__=='__main__':
    from multiprocessing import Pool
    with Pool(4) as p:scrivi('gemelle',''.join(p.map(fai2,ORD,1)))
