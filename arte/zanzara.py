# Madama Zanzara: nobile decaduta della Palude, elegante e velenosa. Beve con il naso, da un calice sbeccato, e il rosso le sale dentro fin sotto la cipria.
# La gorgiera e' cucita con le ali dei mariti. Le bande bianche sulle dita e la lira ricamata sul corpetto sono quelle della zanzara tigre
import sys
from capelvenere import *
from resina import *
from resina import _n
from valvola import liscio
random.seed(808)
PO=('#e9dfca','#a5978a','#2b1d2d');PEV=('#aaa87c','#646046','#1c1522');GU=('#c08a78','#764440','#26101e');LV=('#9a88a0','#4c3e58','#170f26')   # cipria, pelle vera sotto, carne, livido
CHN=('#6a586c','#251a2c','#09060d');BI=('#ece4d2','#9c8f8e','#2f2338');VEL=('#70485f','#2e1932','#0c0613');GR=('#e8505a','#86142a','#1e050e')   # chitina, bande, velluto, granato
def rendi(H,m,p,base=.36,forza=.60,cavo=.036,bagno=.3,luc=30,viola=.36,scuro=None,seme=1,bo=.55,verde=.10,):   # luce della finestra da sinistra, viola da destra, un filo di palude da sotto
    H=riempi(H,m);C=luci(H,p,base=base,forza=forza,cavo=cavo,bagno=bagno,luc=luc,viola=viola,scuro=scuro,seme=seme,grana=.010);nx,ny,nz=normali(sfoca(H,1.4));k=(np.clip((ny*.95-.38)/.5,0,1)*verde)[...,None];C=1-(1-C)*(1-k*esa('#a4cc50'));b=(bo*(1-sm(.58,.985,sfoca(m,5))))[...,None];return C*(1-b)+esa('#150a18')*b
def posa(C,m,w=7,seme=1,omb=(8,14,10,.6)):return (ombra(m,*omb) if omb else '')+contorno(m,w,seme)+immagine(C,m,1)
def china(C,H0,M,s=3.8,a=2.8,b=2.4,k=.82):n=np.clip((sfoca(H0,s)-H0-a)/b,0,1)[...,None]*(M[...,None]*k);return C*(1-n)+esa('#150a18')*n
CX=606
spec=lambda P:[(2*CX-x,y) for x,y in P]
# ═══ LA GORGIERA: ali vere, trasparenti, ognuna di un marito
AS_=[0,.05,.14,.30,.50,.70,.85,.94,1.];AL=[.08,.13,.26,.50,.78,.97,.96,.90,.84];AT_=[.08,.18,.38,.68,.94,1.,.88,.72,.62]
XS_=np.linspace(0,1,401)
def profilo(Y):y=np.interp(XS_,AS_,Y);g=np.exp(-(np.arange(-40,41)/15.)**2);y=np.convolve(np.pad(y,40,mode='edge'),g/g.sum(),'valid');return y*np.sqrt(np.clip(1-(np.clip((XS_-.78)/.22,0,1))**2.2,0,1))
PL,PT=profilo(AL),profilo(AT_)
VENE=[[(0,-.4),(.30,-.74),(.60,-.95),(.68,-1)],[(0,-.25),(.35,-.57),(.70,-.82),(.90,-.98)],[(.26,-.42),(.50,-.48),(.66,-.52)],[(.66,-.52),(.82,-.64),(.96,-.86)],[(.66,-.52),(.84,-.42),(.99,-.40)],[(.33,-.38),(.60,-.18),(1,-.06)],[(0,-.05),(.35,.06),(.62,.10)],[(.62,.10),(.82,.13),(.99,.34)],[(.62,.10),(.80,.32),(.93,.70)],[(0,.1),(.25,.26),(.42,.36)],[(.42,.36),(.62,.46),(.82,.92)],[(.42,.36),(.52,.62),(.58,.97)],[(0,.2),(.18,.52),(.34,.96)]]
TRAV=[(.37,-.36,.06),(.57,-.20,.10),(.46,.08,.38),(.24,-.43,-.2)]
def ala(bx,by,ang,L,W,seme,rotta=0,curva=.04,buio=0.):
    c,s=math.cos(math.radians(ang)),math.sin(math.radians(ang));R=random.Random(seme);sg=1 if c>=0 else -1   # il bordo dritto sta sempre verso l'alto
    X=((XX-bx)*c+(YY-by)*s)/L;Y=(-(XX-bx)*s+(YY-by)*c)*sg+curva*L*np.sin(np.clip(X,0,1)*math.pi);Xc=np.clip(X,0,1);le=np.interp(Xc,XS_,PL)*W*.44;tr=np.interp(Xc,XS_,PT)*W*.56*(1+.02*np.sin(X*34+seme)*(Y>0));w=np.where(Y<0,le,tr);v=Y/np.maximum(w,.5);m=np.clip((w-np.abs(Y))+.5,0,1)*(X>0)*(X<1)
    q=rm_(30,seme+1)+.5*rm_(9,seme+2);fori=0
    if rotta:   # morsi e strappi lungo l'orlo
        for _ in range(rotta):a=R.uniform(.45,.95);d=np.hypot((X-a)*L,(v-R.choice((-1.02,1.02,1.0)))*W*.5)+q*6;fori=np.maximum(fori,sm(R.uniform(16,30),8,d))
        m=m*(1-sm(.35,.65,fori))
    V=np.zeros((N,N),np.float32);sq=.78+.30*rm_(3,seme+6)
    for j,P in enumerate(VENE):xs=[p[0] for p in P];K=np.array(cr([(a*400,b*100) for a,b in P],False,10));vj=np.interp(X,K[:,0]/400,K[:,1]/100);t=(X-xs[0])/(xs[-1]-xs[0]);g=(2.3-1.0*X)*(1.1 if j<2 else .9);V=np.maximum(V,np.exp(-((Y-vj*np.where(vj<0,le,tr))/g)**2)*sm(-.02,.02,t)*sm(1.03,.96,t)*(1-.35*t.clip(0,1)))
    Vh=V.copy()
    for a,b,d in TRAV:V=np.maximum(V,.75*np.exp(-((X-a-(v-b)*.03)*L/1.3)**2)*sm(b-.04,b+.04,v)*sm(d+.04,d-.04,v))
    V=V*sq;or_=np.exp(-(w-np.abs(Y))/2.2)*(m>0);on=np.cos(v*7.2+X*2)*sm(0,.25,X)*sm(1.,.6,np.abs(v));H=2.4*on+rm_(34,seme+3)*2.2+Vh*sq*1.0+or_*.9
    f=(X*1.35+np.abs(v+.12)*.62+q*.13+R.random())%1.;IR=[(0,'#d9b878'),(.17,'#c98a72'),(.34,'#b9789c'),(.52,'#8a7ec6'),(.70,'#6fb0ae'),(.86,'#b8c49a'),(1.,'#d9b878')];F=np.stack([np.interp(f,[a for a,_ in IR],[esa(b)[j] for _,b in IR]) for j in range(3)],-1).astype(np.float32);b_=np.array([esa('#d2cfc2')],np.float32)
    G=F*.62+b_*.38;p=[np.clip(G*1.22,0,1),G*.58,G*.15+esa('#150c20')*.7];p=fondi(p,('#5a3e42','#2a1722','#0c0610'),np.clip(V*.95+or_*.9+sm(.20,.02,X)*.8,0,1));p=fondi(p,('#fff6dc','#b8ac9c','#3a2c40'),np.clip(.42*sm(.55,1.,on)*sm(.1,.5,X)*(1-V),0,1))
    C=rendi(H,m,p,base=.48,forza=.60,cavo=.03,bagno=.60,luc=16,viola=.20,seme=seme,bo=.22,scuro=.32*sm(.50,.10,X)+buio)
    sp=np.clip(C.mean(-1)-.60,0,1)*1.5;al=np.clip(.36+.64*np.maximum(V,or_)+.42*sm(.40,.05,X)+sp,0,1);o=ombra(m,4,8,6,.24)+contorno(m,1.8,seme+5)+immagine(C,m*al)
    P_=lambda a,b:(bx+(a*L)*c-(b*sg)*s,by+(a*L)*s+(b*sg)*c);fr=''
    dn=lambda x,y:0<x<N-1 and 0<y<N-1 and m[int(y),int(x)]>.2
    for k in range(int(L/2.7)):   # la frangia: squame fini come peli, che si sfoltiscono
        a=.16+.835*k/(L/2.7)+R.uniform(-.002,.002);w_=float(np.interp(a,XS_,PT))*W*.56*(1+.02*math.sin(a*34+seme));y_=w_-curva*L*math.sin(a*math.pi);x0,y0=P_(a,y_-1.5)
        if R.random()<.06 or not(dn(x0,y0) or dn(*P_(a,y_-5))):continue
        l=R.uniform(7,13)*(1.15-.35*a);g=.35+1.1*sm(.80,1.,a);x1,y1=P_(a+l*g*.55/L,y_+l*.62);x2,y2=P_(a+l*g*1.35/L,y_+l*(1-.45*sm(.9,1.,a)));fr+=brush([(x0,y0),(x1,y1),(x2,y2)],1.75,.02,.85,R.choice(('#160b1a','#160b1a','#2a1a2c','#2a1a2c','#5c4650','#a08c78')),.92,mn=.03)
    return o+fr
_a=lambda A,L,W,b:[q for k,(a,l,w) in enumerate(zip(A,L,W)) for q in((-180+a,l,w,(b>>k)&1 and 2),(-a,l+(-14,10,-6)[k%3],w,(b>>(k+6))&1 and 2))]
ALI=_a((1,16,31,46,61,76),(505,548,588,622,640,640),(124,130,134,134,130,126),0b010010000101);AL2=_a((9,24,39,54),(405,446,486,512),(108,114,118,116),0b01000010)
def ali_(L,k0,buio):return ''.join(ala(CX,836,a,l,w,8100+40*(k0+i),r,buio=buio) for i,(a,l,w,r) in enumerate(L))
def ali0():return ali_(ALI[:4],0,.10)
def ali1():return ali_(ALI[4:8],4,.10)
def ali2():return ali_(ALI[8:],8,.10)
def ali3():return ali_(AL2[:4],12,0.)
def ali4():return ali_(AL2[4:],16,0.)
# ═══ I CAPELLI: parrucca incipriata, avorio e cenere, che un giorno era dritta
class Parrucca(Chioma):
    dove=1
    def dipingi(s,seme,w=6.4,scuro=0.,omb=(6,10,9,.5)):
        H,M=np.where(s.M>.4,s.H,0),np.clip(sfoca(s.M,.6)*1.5-.20,0,1);H=np.where(H<-900,0,H);H=np.where(s.M>.4,sfoca(riempi(H,s.M,3),.8),0);s.F,s.G,s.K,s.Lu,s.Bu,s.To=(sfoca(q,.8) for q in(s.F,s.G,s.K,s.Lu,s.Bu,s.To));Hr=riempi(H,s.M,3);cav=np.clip((sfoca(Hr,10)-H)/24,0,1)
        p=fondi(('#e2d6c0','#94867f','#281b2c'),('#a593a0','#54445c','#160e20'),np.clip(.24-.12*s.G-.08*s.F+.22*s.To+.72*cav+s.Bu+.10*rm_(40,518),0,1));p=fondi(p,('#d8b27c','#8c6648','#2c1a22'),np.clip(.34*sm(.1,1.2,rm_(46,519))+.25*s.K,0,1));p=fondi(p,('#fffaf0','#d8ccba','#56445a'),np.clip(s.Lu*(.62+.34*s.F+.18*s.G),0,1))
        ch=np.clip(sm(.55,1.40,-s.F)*.40+sm(.95,1.75,-s.G)*.70,0,1);p=fondi(p,('#5c4a58','#291c30','#0c0712'),np.clip(ch,0,1));p=fondi(p,('#fff6e6','#cbbcac','#4a3a4c'),np.clip(s.Ch*.80*(1-.6*cav),0,1));p=fondi(p,('#3c2c40','#1c1222','#0c0712'),np.clip(s.Sc*.80,0,1));p=fondi(p,('#150a18',)*3,s.orli())
        return pezzo(H,M,p,seme,w,omb,s.dove,q=2,fino=.7,base=.42,forza=.58,bagno=.20,luc=22,viola=.30,cavo=.050,scuro=.24*cav+scuro)+s.fini
def ricciolo(C,x,y,n,r,seme,storto=0,z0=0):   # un boccolo: un nastro di capelli che gira a vite, si stringe e finisce a uncino
    R=random.Random(seme);Y=y;g=1 if storto>0 else -1
    for i in range(n):
        k=1-.46*(i/n)**1.2;q=r*k*R.uniform(.92,1.08);dy=q*.98;x_=x+storto*i+3.4*math.sin(i*1.1+seme)
        C.metti(Riga([(x_+q*.94,Y+dy*.30),(x_+q*.35,Y+dy*.56),(x_-q*.40,Y+dy*.70),(x_-q*.94,Y+dy*.88)],[4,q*.62,q*.62,5],.5),lambda t:z0-16,seme*10+i,cupo=.42,fg=(1.5,4.4))   # il giro di dietro, in ombra
        P=[(x_-q*.98,Y-dy*.62),(x_-q*.86,Y-dy*.20),(x_-q*.34,Y+dy*.16),(x_+q*.40,Y+dy*.34),(x_+q*.90,Y+dy*.38),(x_+q*1.0,Y+dy*.16)]
        for j,(o,wk,zz) in enumerate(((0,1.14,0),(-.24,.44,3),(.20,.40,4))):C.metti(Riga([(a,b+o*q*(1-abs(2*h/5-1)**2)) for h,(a,b) in enumerate(P)],[3,q*wk*.62,q*wk*.98,q*wk*.92,q*wk*.50,2],.60),lambda t,i=i,zz=zz:z0+i*.8+zz+10*math.sin(math.pi*t),seme*10+i*3+j+100,luce=((R.uniform(.34,.46),.10,1.),(.66,.05,.35)),cupo=.12*(i/n)+R.uniform(-.06,.10),fg=(1.5,4.4))
        Y+=dy
    q=r*.46
    for j in range(4):a=j/3-.5;C.metti(Riga([(x_-q*(.9-.3*j),Y-q*.7),(x_-q*.3+a*q,Y+q*.35),(x_+g*q*(.2+.3*a),Y+q*(1.1+.3*a)),(x_+g*q*(.9+.4*a),Y+q*(1.5+.5*a)),(x_+g*q*(1.3+.5*a),Y+q*(1.15+.5*a))],[q*.5,q*.62,q*.44,q*.22,1.2],.62),lambda t,j=j:z0+3+j+5*math.sin(math.pi*t),seme*10+200+j,luce=((.36,.12,1.),),fg=(1.5,4.4))
    for _ in range(12):a=R.uniform(-1,1);x0=x_+a*r*.8;y0=y+R.uniform(.25,1.)*(Y-y);l=R.uniform(14,34);C.fini+=brush([(x0,y0),(x0+a*l*.35,y0+l*.45),(x0+a*l*.30+R.uniform(-5,5),y0+l)],1.5,.1,.85,R.choice(('#e0d4c2','#a8989a','#2a1c30','#6a5868')),.9,mn=.03)
def riccioli():
    C=Parrucca();ricciolo(C,404,452,5,25,73,-3.,-14);ricciolo(C,814,458,5,26,74,2.4,-14);ricciolo(C,434,436,7,33,71,-1.8);ricciolo(C,782,440,6,33,72,1.6);return C.dipingi(75,4.6,scuro=.05)
CIL=[[(456,402),(410,334),(396,240),(438,142),(530,78),(640,60)],[(464,356),(436,280),(442,190),(500,120),(584,84),(664,74)],[(486,318),(474,248),(498,176),(556,126),(626,100),(684,92)],[(522,297),(520,234),(550,174),(604,138),(658,118),(700,112)],[(562,286),(570,228),(604,178),(650,148),(696,136)]]
CIR=[[(752,402),(806,336),(824,242),(796,150),(742,88),(676,60)],[(744,356),(778,282),(784,200),(752,136),(710,98),(666,80)],[(720,318),(742,252),(740,188),(714,138),(682,108)],[(686,299),(702,240),(702,184),(688,142)],[(646,287),(662,234),(676,188),(690,152)]]
CIC=[[(604,283),(622,226),(652,182),(686,154),(716,142)]]
CIO=CIL+CIR+CIC
def acconciatura():
    C=Parrucca();C.metti(Riga([(436,370),(424,230),(530,126),(650,104),(752,170),(786,350)],[60,110,120,120,110,60],.40),lambda t:-46,601,cupo=.5)
    mez=[[((a+c)/2,(b+d)/2) for (a,b),(c,d) in zip(P,Q+[Q[-1]]*3)] for S in(CIL+CIC,CIR+CIC) for P,Q in zip(S,S[1:])]
    for i,P in enumerate(mez):n=len(P);C.metti(Riga(P,[3]+[30]*(n-2)+[8],.5),lambda t:-26+16*float(sm(0,.3,t))-30*float(sm(.8,1,t)),580+i,cupo=.34,fg=(1.7,5.))
    for i,P in enumerate(CIO):n=len(P);k=i%5 if i<10 else 5;W=[4,36,58,64,54,20] if n==6 else [4,34,48,44,16] if n==5 else [4,34,42,14];C.metti(Riga(P,W,.56),lambda t,k=k:-14+22*float(sm(0,.3,t))+k*2.6-40*float(sm(.74,1,t)),610+i,luce=((.32+.02*(i%3),.10,1.),(.60,.05,.5)),cupo=.06*(4<i<10)+.04*(i%2),fg=(1.9,7.))
    for i,P in enumerate(CIO):   # ciocche sottili sopra le grandi: rompono la regolarita'
        R=random.Random(640+i);k=i%5 if i<10 else 5
        for j in(0,1):o=R.uniform(-17,17);Q=[(P[0][0]+R.uniform(-12,12),P[0][1]-3)]+[(x+o*R.uniform(.7,1.3),y+R.uniform(-9,9)) for x,y in P[1:-1]]+[(P[-1][0]+R.uniform(-14,14),P[-1][1]+R.uniform(4,20))];C.metti(Riga(Q,[2]+[R.uniform(9,18) for _ in Q[1:-1]]+[4],.6),lambda t,k=k:9+18*float(sm(0,.3,t))+k*2.6-30*float(sm(.7,1,t)),660+i*2+j,luce=((R.uniform(.3,.5),.08,1.),),fg=(1.6,5.))
    for j,(P,W) in enumerate((([(560,112),(600,64),(664,44),(728,58),(764,100)],[10,34,42,36,8]),([(590,132),(628,92),(684,78),(738,98),(766,138)],[8,30,38,32,8]),([(620,148),(656,116),(704,110),(744,134)],[8,28,32,8]))):C.metti(Riga(P,W,.66),lambda t,j=j:30+j*7-30*abs(2*t-1)**3,700+j,luce=((.42,.12,1.),),fg=(1.8,6.))   # i rotoli in cima
    R=random.Random(33);w=''
    for _ in range(230):   # la peluria dell'attaccatura: capelli corti che nascono dalla fronte
        a=R.uniform(-1,1);k=abs(a);x=606+a*154;y=float(np.interp(k,[0,.3,.6,.85,1],[284,288,304,350,402]))+R.uniform(-3,9);g=-math.pi/2+a*(.35+.25*k)+R.uniform(-.22,.22);l=R.uniform(26,58);c=R.uniform(-.3,.3);Q=[(x,y),(x+math.cos(g)*l*.5,y+math.sin(g)*l*.5),(x+math.cos(g+c)*l,y+math.sin(g+c)*l)];w+=brush(Q,R.uniform(1.1,2.1),.6,.4,R.choice(('#e8dcc8','#b8a8a4','#8a7a84','#4a3a4e','#2a1c30','#d0c0ac')),.92)
    for _ in range(24):   # capelli scappati
        P=R.choice(CIO);t=R.uniform(.15,.95);x,y=at(cr(P,False,14),t);x1,y1=at(cr(P,False,14),min(1,t+.03));g=math.atan2(y1-y,x1-x)+R.uniform(-.9,.5);l=R.uniform(26,64);c=R.uniform(-.6,.6);Q=[(x,y),(x+math.cos(g)*l*.5,y+math.sin(g)*l*.5),(x+math.cos(g+c)*l,y+math.sin(g+c)*l)];w+=brush([(a+1,b+1.4) for a,b in Q],2.6,.1,.8,INK,.5)+brush(Q,1.7,.1,.8,R.choice(('#e8dcc8','#8a7a80','#c8b8a4')),.9)
    C.fini+=w;C.dove=1-.95*sfoca(masc(cr([(606+(x-606)*.99,y+2) for x,y in TESTA],True)),2);return C.dipingi(602,5.6)
def ragnatela():   # nessuno le pettina la parrucca da un pezzo
    A=[(806,196),(902,150),(948,214),(930,300),(846,336),(800,292)];c=(866,244);s=''
    for x,y in A:s+=brush([c,((c[0]+x)/2,(c[1]+y)/2+2),(x,y)],1.7,.1,.1,'#d8d0d8',.62)
    for k in(.24,.42,.60,.80):
        for (x0,y0),(x1,y1) in zip(A,A[1:]+A[:1]):a=(c[0]+(x0-c[0])*k,c[1]+(y0-c[1])*k);b=(c[0]+(x1-c[0])*k,c[1]+(y1-c[1])*k);m=((a[0]+b[0])/2*.90+c[0]*.10,(a[1]+b[1])/2*.90+c[1]*.10);s+=brush([a,m,b],1.3,.1,.1,'#d8d0d8',.55)
    return s
# ═══ IL CORPO
SPA=[(552,884),(522,904),(474,922),(424,948),(388,1000),(376,1100),(384,1260),(832,1260),(838,1100),(826,1000),(790,948),(738,922),(690,904),(660,884),(606,892)]
SBU=[(796,944),(858,950),(914,996),(938,1066),(922,1136),(886,1180),(884,1260),(800,1260),(790,1180),(752,1120),(744,1020)]
LIRA=[[(548,908),(520,960),(500,1030),(506,1110),(530,1190),(540,1260)],[(500,922),(462,968),(438,1040),(440,1120)]]
def velluto(H,m,p,seme,**k):   # il velluto e' scuro di fronte e chiaro di taglio
    H=riempi(H,m);nx,ny,nz=normali(sfoca(H,2));r=np.clip(1-nz,0,1);p=fondi(p,('#a07e92','#583a52','#20112a'),np.clip(sm(.10,.55,r)*.75+.10*rm_(14,seme),0,.85));p=fondi(p,('#5c4a4c','#2c2028','#100a12'),np.clip(sm(.55,1.2,rm_(30,seme+1)+.4*rm_(9,seme+2))*.7,0,.7));return rendi(H,m,p,base=.33,forza=.50,bagno=.05,luc=12,viola=.42,seme=seme,**k)
AV=('#e2d6bc','#978a7c','#2c1f30')   # pizzo ingiallito
def merletto(P,h,passo,seme,lato=1,omb=(3,6,5,.55),pieg=1.6,rete=5.,pal=AV,w=2.2,scuro=0.):   # pizzo vero: rete a losanghe, un fiore in ogni smerlo, l'orlo pieno
    f_,d,t,z=lin(P,h+8,18);L=float(np.sum(np.hypot(*np.diff(np.array(cr(P,False,18)),axis=0).T)));n=max(2,round(L/passo));a=t*n;D=d*z*lato;f=np.mod(a,1)-.5;p_=L/n;orl=h*(.74+.26*np.sqrt(np.clip(1-(2*f)**2,0,1)))*(1+.05*np.sin(np.floor(a)*2.4+seme));e_=sm(0,.35,a)*sm(0,.35,n-a)
    m=np.clip(orl*e_-D+.5,0,1)*np.clip(D+1.5,0,1)*(t>.0005)*(t<.9995);x=t*L;l=np.minimum(np.abs(np.sin(np.pi*(x+D)/rete)),np.abs(np.sin(np.pi*(x-D)/rete)));bu=sm(.38,.66,l)*sm(h*.14,h*.20,D)*sm(2.2,3.6,orl-D)
    cy=h*.60;r_=np.hypot(f*p_,D-cy);an=np.arctan2(D-cy,f*p_);k=min(p_*.36,h*.24);bu=np.where(r_<k+1.6,0,bu);bu=np.maximum(bu,sm(.05,.45,np.cos(an*5))*sm(k,k-1.4,r_)*sm(k*.28,k*.28+1.2,r_))
    H=(1-bu)*1.7+pieg*np.cos(a*2*np.pi)*sm(0,h*.7,D)+.5*np.exp(-((orl-D-2)/1.6)**2);A=[np.zeros((N,N),np.float32) for _ in range(3)]
    for o,v in zip(A,(H,m,bu)):o[f_]=v
    H,m,bu=A;p=fondi(pal,('#b09a78','#66543f','#1e131e'),np.clip(.30+.5*rm_(20,seme+1),0,1));C=rendi(H,m,p,base=.36+0.,forza=.56,bagno=.05,cavo=.05,seme=seme+2,bo=.25,scuro=scuro);return ombra(m,*omb)+contorno(m,w,seme+3)+immagine(C,m*(1-bu*.93))
def pieghe(A,B,passo,seme):   # stoffa arricciata in due punti: le pieghe sono gli archi che vanno dall'uno all'altro
    a=np.mod(np.arctan2(YY-A[1],XX-A[0])-np.arctan2(YY-B[1],XX-B[0]),2*np.pi);u=a/passo+rm_(70,seme)*.42+rm_(26,seme+1)*.13;f=np.abs(np.sin(u*np.pi))**.75;dA,dB=np.hypot(XX-A[0],YY-A[1]),np.hypot(XX-B[0],YY-B[1]);i=np.floor(u);k=.72+.42*np.sin(i*2.3+seme);return f*k,np.exp(-(dA/105)**2),np.exp(-(dB/95)**2)
def raso(P,w,seme):   # ricamo a punto raso: filo accanto a filo, consumato
    s_,d,t,z=lin(P,w+3,18);L=float(np.sum(np.hypot(*np.diff(np.array(cr(P,False,18)),axis=0).T)));g=w*np.sin(np.pi*np.clip(t*.94+.03,0,1))**.45;m=np.clip(g-d+.5,0,1);u=np.clip(d/np.maximum(g,1),0,1);fi=np.cos(2*np.pi*(t*L+d*z*.55)/3.3+.6*rm_(9,seme)[s_]);A=[np.zeros((N,N),np.float32) for _ in range(3)]
    for o,v in zip(A,(m,np.sqrt(1-u*u)*w*.5+fi*.55,fi)):o[s_]=v
    return A
PLA=[(568,890),(644,890),(637,1000),(629,1120),(626,1262),(586,1262),(583,1120),(575,1000)]
FORI=[(454,1022,10),(716,1050,9),(668,1172,12),(546,1168,7),(690,952,6)]
def corpo():
    m=masc(cr(SPA,True));H=gonfia(m,84,1400);SE=[[(552,898),(526,1000),(534,1120),(556,1262)],[(404,1010),(432,1100),(426,1230)]]
    for P,w,h,l in((SE[0],9,10,-6),(spec(SE[0]),9,10,6),(SE[1],12,11,8),(spec(SE[1]),12,11,-8),([(434,968),(478,990),(512,1030)],15,9,8),(spec([(434,968),(478,990),(512,1030)]),15,9,-8),([(470,1200),(508,1176),(536,1132)],13,7,-6),(spec([(470,1200),(508,1176),(536,1132)]),13,7,6),([(466,1062),(500,1078),(526,1070)],11,5,5),(spec([(466,1062),(500,1078),(526,1070)]),11,5,-5)):solco(H,P,w,h,l,.4,.5)
    H0=H.copy();H+=rm_(16,820)*.9+rm_(3,823)*.35;p=[np.zeros((N,N,3),np.float32)+esa(c) for c in VEL];liso=rm_(18,822)+.5*rm_(6,826);R=np.zeros((N,N),np.float32)
    for j,P in enumerate(LIRA+[spec(P) for P in LIRA]):a,h,fi=raso(P,7.2 if j%2==0 else 5.4,830+j);a=a*sm(1.12,.86,liso+.25*fi);R=np.maximum(R,a);H=H+h*a;p=fondi(p,('#efe8d6','#a99c98','#382a40'),a*(.80+.20*fi))
    # la pettorina di broccato avorio: la riga bianca della zanzara tigre
    q=masc(cr(PLA,True));y_=YY-896;x_=XX-CX;c1=np.cos(np.pi*x_/17.);c2=np.cos(np.pi*y_/23.);dm=c1*c2;fo=np.abs(np.sin(np.arctan2(((y_+11.5)%23-11.5)*1.,((x_+8.5)%17-8.5))*3));mo=np.maximum(sm(.30,.42,np.abs(dm))*(1-sm(.62,.70,np.abs(dm))),sm(.80,.86,np.abs(dm)));mo=np.maximum(mo,sm(.055,.02,np.abs(dm))*.9);tr=.5+.5*np.cos(2*np.pi*(x_+y_)/2.9);dq=sfoca(q,1.6)*(1-q)*2;H=H*(1-q)+(H+3.4+mo*1.1+tr*.22)*q;p=fondi(p,('#e4dac4','#9f9288','#33263a'),q);p=fondi(p,('#c2b193','#75664f','#231825'),q*mo*.85);p=fondi(p,('#8c7a5c','#4a3b34','#170f1a'),q*np.clip(.65*sm(.4,1.2,rm_(30,827)+.4*rm_(8,828)),0,.65))
    for x,y,a,b,o in((597,944,5,6.5,.9),(601,958,3,4,.85),(616,1006,4.4,6,.9),(612,1018,2.4,3,.8),(594,1078,3.4,4.4,.85),(619,936,2,2.4,.8)):e=np.hypot((XX-x)/a,(YY-y)/b)+rm_(5,829)*.12;p=fondi(p,('#a03038','#5a1420','#1a060e'),q*np.clip(sm(1.12,.86,e)*o*(.62+.38*np.exp(-((e-.92)/.16)**2)),0,1))   # gocce cadute dal calice, seccate con l'orlo scuro
    BO=[(CX+.8*math.sin(k*2),922+k*40) for k in range(7)];bt=0
    for k,(x,y) in enumerate(BO):
        if k!=4:bozza(H,x,y,8.4,8.4,9,0,3);bt=np.maximum(bt,np.clip(9.2-np.hypot(XX-x,YY-y)+.5,0,1))
    p=fondi(p,('#8a7a90','#1c1422','#050308'),bt);fo_=0
    for j,(x,y,a) in enumerate(FORI):e=np.hypot(XX-x,(YY-y)*1.15)/a+rm_(5,840+j)*.22+rm_(14,850+j)*.18;fo_=np.maximum(fo_,sm(1.06,.90,e));H+=2.2*np.exp(-((e-1.18)/.16)**2)
    H=H-7*fo_;C=velluto(H,m,p,824,scuro=.24*sm(970,880,YY)+.10*q*sm(960,900,YY));C=C*(1-.88*fo_[...,None])+esa('#0a0510')*(.88*fo_[...,None]);C=china(C,H0,m*(1-q),4.2,3.,2.6,.7);s=posa(C,m,6,825,(8,14,10,.6));Rn=random.Random(5)
    for j,(x,y,a) in enumerate(FORI):   # i fili tirati attorno ai buchi delle tarme
        for k in range(int(a*2.2)):g=Rn.uniform(0,6.283);l=Rn.uniform(.25,.75)*a;x0,y0=x+math.cos(g)*a*1.02,y+math.sin(g)*a*.90;g2=g+math.pi+Rn.uniform(-.8,.8);s+=brush([(x0,y0),(x0+math.cos(g2)*l*.6,y0+math.sin(g2)*l*.6),(x0+math.cos(g2+.5)*l,y0+math.sin(g2+.5)*l)],1.3,.05,.8,Rn.choice(('#8a6480','#5a3a56','#b090a4')),.9,mn=.05)
    for P,w in((SE[0],2.8),(SE[1],3.6)):s+=brush(P,w,.4,.5,mn=.02)+brush(spec(P),w,.4,.5,mn=.02)
    for k in range(26):y=912+k*13.4;x=float(np.interp(y,[898,1000,1120,1262],[552,526,534,556]));s+=''.join(brush([(X_-3,y-2.6),(X_+3,y+2.6)],1.3,.2,.2,'#a98aa0',.55) for X_ in(x+7,2*CX-x-7))   # i punti della cucitura
    sx=[(568,888),(575,1000),(583,1120),(586,1262)];s+=merletto(sx,11,13,861,1,(2,4,4,.5),1.,4.2,w=1.8,scuro=.05)+merletto(spec(sx),11,13,871,-1,(2,4,4,.5),1.,4.2,w=1.8,scuro=.05)
    for k,(x,y) in enumerate(BO):   # bottoni di giaietto con l'asola; uno e' perso, resta il filo
        if k==4:s+=brush([(x-3,y-4),(x+4,y+3),(x-1,y+10),(x+7,y+17),(x+4,y+24)],1.7,.1,.5,'#cdbb9c')+brush([(x-2,y+2),(x-8,y+9),(x-6,y+15)],1.4,.1,.6,'#8a7860');continue
        s+=f'<ellipse cx="{x+2:.1f}" cy="{y+4.5}" rx="9.6" ry="9" fill="#0c0612" opacity=".5" filter="url(#b1)"/>'+immagine(C,np.clip(9.2-np.hypot(XX-x,YY-y)+.5,0,1))+f'<circle cx="{x:.1f}" cy="{y}" r="9.3" fill="none" stroke="{INK}" stroke-width="1.9"/><path d="M{x-5.6:.1f} {y+4.2:.1f}A7.2 7.2 0 0 0 {x+6.4:.1f} {y+2.6:.1f}" fill="none" stroke="#8f7fb4" stroke-width="1.2" opacity=".7"/><ellipse cx="{x-2.8:.1f}" cy="{y-3.6}" rx="2.7" ry="1.8" fill="#fff" opacity=".92" transform="rotate(-28 {x-2.8:.1f} {y-3.6})"/>'+brush([(x+8.6,y-2),(x+14,y-4),(x+18,y),(x+14,y+4),(x+8.6,y+2)],1.8,.1,.1,'#2a1c30')
    return s
def manica(sx):   # a sbuffo: velluto arricciato sulla spalla e sotto, chiuso da un nastro con il pizzo
    yz=lambda y:936+(y-936)*.80;f=lambda P:[((2*CX-x if sx else x),yz(y)) for x,y in P];l=-1 if sx else 1;X=lambda x:2*CX-x if sx else x;sd=841 if sx else 831
    q=masc(cr(f([(760,958),(800,936),(850,938),(904,966),(944,1022),(954,1090),(934,1144),(890,1174),(846,1182),(804,1176),(764,1150),(742,1100),(736,1036),(744,990)]),True));br=masc(cr(f([(806,1160),(802,1200),(800,1300),(890,1300),(890,1200),(888,1160)]),True));Hb=gonfia(br,40,700)+rm_(12,sd+9)*.8;solco(Hb,f([(806,1226),(846,1236),(888,1222)]),7,6,-4,.3,.3)
    ban=np.exp(-((YY-yz(1254)+.0022*(X(846)-XX)**2)/8.5)**4);tr=.5+.5*np.cos(2*np.pi*(XX+YY)/2.9);pb=fondi(VEL,('#e4dac4','#9f9288','#33263a'),ban*(.8+.2*tr)*sm(1.2,.9,rm_(12,sd+8)));s=posa(velluto(Hb,br,pb,sd+10,scuro=.30*sm(1180,1140,YY)),br,5,sd+11,(4,10,9,.6))
    s+=merletto(f([(792,1176),(846,1190),(900,1172)]),26,17,sd+20,1 if not sx else -1,(3,8,7,.6),2.2,5.)
    Hq=gonfia(q,78,1500);p1,a1,b1=pieghe((X(752),926),(X(846),yz(1216)),.235,sd);Hq+=(p1-.6)*(4.+15*a1+13*b1)+rm_(3,sd)*.3+rm_(18,sd+1)*1.2
    for P,w,h,lb in(([(880,1010),(906,1052),(902,1096)],13,8,-7),([(800,1064),(826,1096),(866,1108)],14,7,7),([(772,1040),(784,1078),(806,1104)],11,6,6)):solco(Hq,f(P),w,h,lb*l,.5,.5)
    H0=Hq.copy();pq=[np.zeros((N,N,3),np.float32)+esa(c) for c in VEL];C=china(velluto(Hq,q,pq,sd+2),H0,q,3.4,2.0,2.4,.86);e=np.hypot(XX-X(896),(YY-yz(1068))*1.2)/7.5+rm_(6,sd+3)*.30+rm_(14,sd+4)*.25;bu=(0 if sx else .85)*sm(1.06,.9,e)[...,None];C=C*(1-bu)+esa('#0a0510')*bu;s+=posa(C,q,5.6,sd+3,(5,12,10,.62))
    na=f([(794,1160),(846,1176),(898,1156),(900,1176),(846,1196),(792,1180)]);nm=masc(cr(na,True,8));s+=posa(rendi(gonfia(nm,9,300)+tr*.25,nm,('#8a6a8a','#3a2040','#0e0614'),base=.36,forza=.52,bagno=.25,luc=18,seme=sd+12),nm,3.2,sd+13,(2,6,5,.6))
    # fiocchetto di raso, con le code
    bx,by=X(846),yz(1186)+3
    for P,W in(([(0,0),(l*12,16),(l*10,34),(l*18,50)],[6,10,11,2]),([(0,0),(-l*10,14),(-l*14,30),(-l*8,44)],[6,9,10,2])):hh,mm,tt,uu=tubo_h([(bx+a,by+b) for a,b in P],lambda t,W=W:float(np.interp(t,np.linspace(0,1,4),W)),.35,14);s+=posa(rendi(hh*(mm>0)+tr*.2,mm,('#8a6a8a','#3a2040','#0e0614'),base=.38,forza=.54,bagno=.3,luc=18,seme=sd+14),mm,2.8,sd+15,(3,6,5,.6))
    for q_ in(1,-1):fm=masc(cr([(bx,by),(bx+q_*10,by-9),(bx+q_*24,by-11),(bx+q_*29,by),(bx+q_*23,by+10),(bx+q_*10,by+7)],True,8));hf=gonfia(fm,10,300,3);solco(hf,[(bx+q_*3,by-1),(bx+q_*12,by-1),(bx+q_*20,by)],2.6,5,0,.1,.7);s+=posa(rendi(hf,fm,('#8a6a8a','#3a2040','#0e0614'),base=.38,forza=.56,bagno=.3,luc=18,seme=sd+16),fm,2.8,sd+17,(2,5,4,.6))
    km=np.clip(6-np.hypot(XX-bx,(YY-by)*1.1)+.5,0,1);return s+posa(rendi(np.sqrt(np.clip(36-(XX-bx)**2-(YY-by)**2,0,99)),km,GR,base=.34,forza=.6,bagno=1.,luc=26,seme=sd+18,verde=0),km,2.4,sd+19,(1,3,3,.6))+f'<ellipse cx="{bx-1.8}" cy="{by-2.2}" rx="1.7" ry="1.2" fill="#fff" opacity=".9"/>'
def manica_d():return manica(0)
def manica_s():return manica(1)
def collo():
    P=[(552,740),(556,800),(550,850),(530,900),(520,940),(692,940),(682,900),(662,850),(656,800),(660,740)];m=masc(cr(P,True));H=gonfia(m,58,900)
    for q in(1,-1):X=lambda P:[(CX+(x-CX)*q,y) for x,y in P];solco(H,X([(566,780),(578,850),(598,920)]),9,-11,0,.2,.3);solco(H,X([(584,800),(590,860),(602,910)]),6,8,0,.3,.3)
    for y in(806,826,892):solco(H,[(556,y-6),(580,y+3),(CX,y+6),(632,y+3),(656,y-6)],3.4,4,3,.4,.4)
    n1=rm_(24,851);cip=sm(-.15,.25,.9-(YY-800)/70+rm_(16,852)*.7+rm_(5,853)*.3);H0=H.copy();g1,i1=squame(8,854,1,1,.5);H+=cip*1.6+(sfoca(g1,1)-1)*.9*(1-cip)+rm_(4,855)*.4;p=fondi(PEV,LV,np.clip(.30+.4*n1,0,.8));p=fondi(p,PO,cip*.92);C=rendi(H,m,p,base=.34,forza=.56,bagno=.22,luc=26,seme=856,scuro=.34*sm(860,770,YY)+np.clip(sfoca(H0,6)-H0,0,24)*.012);C=china(C,H0,m);s=posa(C,m,6,857,None)
    s+=''.join(brush([(556+k,y-6),(580,y+3),(CX,y+6),(632,y+3),(656-k,y-6)],2.6,.5,.5,mn=.02) for y,k in((806,10),(826,4),(892,10)))
    return s
def nastro():   # gorgierina di pizzo, nastro di velluto, e una goccia di granato
    na=[(546,846),(576,856),(CX,860),(636,856),(666,846),(670,868),(638,880),(CX,884),(574,880),(542,868)];q=masc(cr(na,True,8));s=merletto([(532,872),(570,886),(CX,890),(642,886),(680,872)],24,16,861+1000,1,(4,9,7,.6),2.,4.6)+merletto([(545,852),(576,860),(CX,864),(636,860),(667,852)],15,13,1871,-1,(2,4,4,.45),1.2,4.2,w=1.8)
    Hn=gonfia(q,12,300)+rm_(3,864)*.4;s+=posa(rendi(Hn,q,('#8a6888','#30183a','#0a0510'),base=.34,forza=.54,bagno=.10,seme=865),q,3.6,866,(2,6,5,.55))
    for a in(-1,1):s+=''.join(f'<circle cx="{CX+a*x:.1f}" cy="{869-(x/62)**2*9:.1f}" r="2.5" fill="{INK}"/><circle cx="{CX+a*x-.4:.1f}" cy="{868.4-(x/62)**2*9:.1f}" r="1.9" fill="#cfc4b4"/><circle cx="{CX+a*x-.9:.1f}" cy="{867.8-(x/62)**2*9:.1f}" r=".7" fill="#fff"/>' for x in range(18,60,7))   # perline
    cs=masc(cr([(CX,856),(CX+12,864),(CX+15,880),(CX+10,897),(CX,908),(CX-10,897),(CX-15,880),(CX-12,864)],True,8));Hc=gonfia(cs,9,250,3)+np.cos(np.arctan2(YY-881,XX-CX)*14)*.9;s+=posa(rendi(Hc,cs,('#c8a468','#6a4a34','#1c1018'),base=.34,forza=.60,bagno=.8,luc=24,seme=869,verde=0),cs,3.,870,(3,6,5,.65))   # il castone d'oro vecchio
    d=masc(cr([(CX,862),(CX+8,874),(CX+10,888),(CX+6,898),(CX,902),(CX-6,898),(CX-10,888),(CX-8,874)],True,8));hd=gonfia(d,14,300,3);C=rendi(hd,d,GR,base=.30,forza=.6,bagno=1.,luc=26,seme=867,verde=0);C=1-(1-C)*(1-np.exp(-((XX-CX-3)/6)**2-((YY-892)/5)**2)[...,None]*.6*esa('#ff8a7a'));return s+posa(C,d,2.2,868,None)+f'<ellipse cx="{CX-3.2}" cy="876" rx="1.9" ry="3.8" fill="#fff" opacity=".9"/>'
# ═══ LA TESTA: cipria, e sotto la cipria la pelle vera. Naso non ne ha: tra gli occhi la pelle si tende e diventa proboscide, come nelle zanzare
TESTA=[(606,278),(696,289),(752,344),(772,421),(767,498),(750,560),(724,628),(690,704),(650,766),(606,790),(562,766),(522,704),(488,628),(462,560),(445,498),(440,421),(460,344),(516,289)]
OCZ=[(524,476,60,-5,-1),(688,470,60,6,1)];APZ=(.62,.80)
NAS=[(607,546),(606,571),(600,598),(584,624),(556,652),(524,682),(490,714),(458,744)]
ANZ=[[(572,356),(556,306),(518,252),(458,208),(390,186),(322,192),(272,226),(250,276)],[(642,354),(662,302),(706,248),(768,208),(838,190),(902,202),(944,240),(958,290)]]
AGO=[(474,729),(458,744),(420,780),(386,812),(357,840),(342,854)]   # lo stiletto che esce dalla guaina e va nel calice
BOZ=[(580,707),(592,701),(603,694),(612,697),(622,693),(634,699),(648,706)]
RUZ=[([(516,346),(560,338),(606,342),(654,336),(698,342)],6,7,5),([(536,316),(576,311),(606,314),(640,309),(676,314)],5,5,4),([(590,402),(594,422),(591,442)],5,8,4),([(622,400),(618,421),(622,440)],5,8,-4),([(664,614),(680,640),(686,672)],8,10,-8),([(546,606),(531,626),(523,650)],7,8,6),([(732,566),(718,602),(714,638)],9,8,7),([(482,566),(495,600),(499,630)],9,8,-7),([(576,742),(608,748),(638,742)],6,8,0),
     ]
for a_,r0,l_,c_ in((176,48,26,.10),(156,46,24,-.06),(-4,48,26,-.10),(16,46,30,.0),(38,46,26,.10)):   # attorno alla proboscide la pelle e' tirata a raggiera
    a_=math.radians(a_);r0-=2;RUZ.append(([(604+math.cos(a_)*r0,574+math.sin(a_)*r0*.9),(604+math.cos(a_+c_*.5)*(r0+l_*.5),574+math.sin(a_+c_*.5)*(r0+l_*.5)*.9),(604+math.cos(a_+c_)*(r0+l_),574+math.sin(a_+c_)*(r0+l_)*.9)],4.,4.5,0))
def w_na(t):return float(np.interp(t,[0,.10,.20,.28,.36,.475,.65,.83,.91,.955,1.],[46,64,60,47,35,27,22.5,19,18,21,11]))
def w_an(t):return 9.6-5.6*t+27*math.exp(-(t/.05)**2)+1.9*abs(math.cos(t*math.pi*17))**10*sm(.10,.18,t)
def palz(o,k=1.):return occhio_q(o,[(-1.03,.20),(-.66,-.14*k+.02),(-.06,-.34*k+.03),(.54,-.28*k+.02),(1.12,.02)]),occhio_q(o,[(1.12,.02),(.64,.34),(.02,.46),(-.62,.36),(-1.03,.20)])
def scolpita():
    mt=masc(cr(TESTA,True));H=gonfia(mt,140);b=lambda *a,**q:bozza(H,*a,**q)
    b(606,330,120,50,14);b(524,420,66,16,17,-8);b(688,414,66,16,17,8);b(524,474,66,40,-24);b(688,470,66,40,-24);b(520,486,48,28,15);b(690,482,48,28,15)   # arcate, orbite, palpebre
    b(492,566,38,26,32,26);b(722,564,38,26,32,-26);b(508,644,26,54,-26,-8);b(704,644,26,54,-26,8);b(612,676,74,44,12);b(608,762,46,24,24)   # zigomi alti, guance scavate, mento
    for q in RUZ:solco(H,*q,a=.35,b=.45)
    bozza(H,612,738,34,8,-7)
    b(607,500,17,64,-7)   # tra gli occhi un canaletto, non un dorso
    for o in OCZ:
        for P,w,h,l in(([(-1.16,.10),(-.70,-.52),(-.02,-.78),(.66,-.64),(1.26,-.16)],5,11,8*o[4]),([(-1.02,.40),(-.56,.72),(.06,.84),(.72,.66),(1.16,.24)],5,10,-7*o[4]),([(-.74,.80),(-.2,1.04),(.36,1.02),(.86,.76)],5,7,-5*o[4])):solco(H,occhio_q(o,P),w,h,l,.4,.4)
    M=mt.copy();Hs=H.copy();hn,mn_,tn,un=tubo_h(NAS,w_na,1.05,20);q=sm(.22,.46,tn);h=np.where(mn_>0,hn*(.80+.40*q)*sm(.0,.30,tn)+Hs*(1-q)+(84+Hs*.35)*q-10*(1-sm(0,.16,tn)),-1e3);kk=4+30*(1-sm(.12,.34,tn));H=np.where(mn_>0,somma(H,h-kk*.25,kk),H);M=np.maximum(M,mn_)
    for c,a in((-.62,2.2),(-.30,3.),(.04,2.4),(.36,3.),(.66,2.2)):H-=a*np.exp(-((un-c-.10*np.sin(tn*9+c*7))/.085)**2)*sm(.10,.26,tn)*sm(.46,.32,tn)*mn_   # la pelle si raccoglie in grinze e si stringe
    an=np.zeros((N,N),np.float32);ta=an.copy()
    for P in ANZ:h,m,t,u=tubo_h(P,w_an,1.,20);ba=Hs[P[0][1],P[0][0]];kk=3+26*(1-sm(.03,.16,t));h=np.where(m>0,h+ba-6+26*sm(0,.2,t),-1e3);bozza(H,P[0][0],P[0][1]+4,24,24,10);H=np.where(m>0,somma(H,h-kk*.25,kk),H);M=np.maximum(M,m);an=np.maximum(an,m);ta=np.where(m>0,t,ta)
    H=np.where(M>.02,np.maximum(H,-4),0);w_=np.clip(sum(np.exp(-(((XX-P[0][0])/44)**2+((YY-P[0][1]+14)/44)**2)**2) for P in ANZ),0,1)*mt+np.exp(-(((XX-606)/50)**2+((YY-470)/70)**2)**2)*mt;w_=np.clip(w_,0,1);H=H*(1-w_)+sfoca(H*M,5)/np.maximum(sfoca(M,5),.05)*w_;k_=np.clip(np.exp(-(((XX-606)/62)**2+((YY-548)/38)**2)**2),0,1);H=H*(1-k_)+sfoca(H,9)*k_;return H,M,mt,mn_,tn,un,an,ta
def cipria(mt):   # dove il bianco tiene e dove e' caduto
    n=rm_(26,871)+.95*rm_(11,872)+.60*rm_(5,873);via=np.max([a*np.exp(-(((XX-x)/rx)**2+((YY-y)/ry)**2)) for x,y,rx,ry,a in((718,620,22,42,.86),(480,430,40,46,.75),(538,712,22,26,.74),(650,752,20,16,.62),(690,330,60,34,.85),(498,606,30,40,.7),(750,500,26,60,.8),(560,320,34,20,.5))],0);k=.62-via*1.25+n*.34;k=k+1.1*np.exp(-(((XX-612)/64)**2+((YY-712)/42)**2)**2);g_,i_=squame(9,890,1,1,.8);return np.clip(sm(-.12,.12,k+(i_-.5)*.46),0,1)*mt,n
def testa_z():
    H0,M,mt,mn_,tn,un,an,ta=scolpita();cip,n=cipria(mt);cn=np.maximum(cip,0)*(1-an*sm(.02,.10,ta));g4,i4=squame(5.,889,1,1,.5);gu=mn_*sfoca(sm(-.06,.06,tn-.33+(i4-.5)*.08+rm_(9,888)*.018),.7);cn=cn*(1-gu)
    g1,_=squame(30,874,1,1.25,.9);g2,_=squame(12,875,1,1,.7);cre=np.clip(sm(.20,.02,g1)*sm(0.,.8,rm_(34,876))+sm(.20,.04,g2)*sm(.55,1.1,np.exp(-((cip-.5)/.42)**2)+.5*rm_(18,877)),0,1)*cn*(1-.72*np.exp(-(((XX-612)/66)**2+((YY-722)/44)**2)**2))   # la cipria si crepa in placche
    g3,i3=squame(8,878,1,1,.5);H=H0+cn*2.6-cre*2.2+(sfoca(g3,1)-1)*1.0*(1-cn)*(1-an)+rm_(4,879)*.35
    V=np.zeros((N,N),np.float32)   # il rosso che sale: si dirama sotto la pelle, dal naso verso gli occhi e le tempie
    for P,w in(([(588,566),(560,556),(534,560),(506,548),(478,556)],5),([(534,560),(520,578),(500,588)],3.4),([(598,548),(580,520),(574,486),(584,444),(576,410)],4.),([(624,566),(650,556),(676,560),(706,546),(734,552)],4.6),([(676,560),(690,576),(712,584)],3.2),([(616,546),(632,518),(637,480),(626,440)],3.6),([(506,548),(486,532),(466,530)],2.8),([(706,546),(728,530),(748,524)],2.8)):s_,d,t,z=lin(P,18);V[s_]=np.maximum(V[s_],np.exp(-(d/(w*(1-.72*t)))**2)*(1-.6*t));H[s_]+=2.6*np.exp(-(d/(w*1.4))**2)*(1-.6*t)
    n1=rm_(30,881)+.5*rm_(11,882);p=fondi(PEV,LV,np.clip(.30+.35*n1+.5*qq(508,644,30,50)+.12*qq(704,644,30,50),0,.85));p=fondi(p,GU,np.clip(.45*qq(604,590,34,26),0,.45));p=fondi(p,PO,cn*.94)
    ro=np.clip(sum(np.exp(-(((XX-x)/40)**2+((YY-y)/30)**2)**2) for x,y in((496,578),(718,576)))*(.8+.3*n),0,1);p=fondi(p,('#d88a7c','#8c4244','#2c1020'),ro*cn*.62)   # belletto a tondi, fuori moda da cent'anni
    ov=np.clip(sum(np.exp(-(((XX-x)*.98)/58)**2-((YY-y)/26)**2) for x,y in((520,452),(694,446)))*1.1+.35*sum(np.exp(-((XX-x)/46)**2-((YY-y)/12)**2) for x,y in((524,512),(688,506))),0,1);p=fondi(p,('#8a6a94','#46284e','#170a1e'),np.clip(ov*(.82+.22*rm_(8,883)),0,.88))   # ombretto sbavato
    p=fondi(p,('#c84450','#7c1a2c','#24070f'),np.clip(V*(.50+.4*(1-cn)),0,.80));lb=masc(cr([(572,704),(586,697),(600,687),(612,692),(624,686),(640,696),(656,703),(642,716),(626,724),(608,725),(588,716)],True));st=rm_(5,884);lm=lb;lb=np.clip(sfoca(lb,.6),0,1);bd=np.clip((sfoca(lm,.8)-sfoca(lm,3.2))*2.6,0,1)*lm;H+=lb*(1.6+.45*np.cos(XX*1.15+st*1.5))+5*np.exp(-((XX-612)/26)**2-((YY-715)/7)**2)+4*np.exp(-((XX-612)/30)**2-((YY-697)/6)**2);p=fondi(p,('#d24256','#7c172b','#22060f'),lb*.96);p=fondi(p,('#5e1020','#360912','#12040a'),bd*.75);p=fondi(p,('#ffb0a8','#d8606a','#5a1626'),lb*np.clip(.55*np.exp(-((XX-600-.2*(YY-712))/15)**2-((YY-713)/3.2)**2)+.35*np.exp(-((XX-594)/10)**2-((YY-696)/2.4)**2),0,1)*(.75+.35*np.cos(XX*1.15+st*1.5)));p=fondi(p,('#6a1222','#3c0a16','#14040a'),lb*np.exp(-((YY-705-2*np.cos((XX-613)/12.))/1.7)**2)*sm(572,588,XX)*sm(656,640,XX)*.9);p=fondi(p,('#c45060','#7c2434','#26101a'),np.clip(.42*np.exp(-((YY-704-(XX-652)*.30)/4.5)**2)*sm(646,656,XX)*sm(690,658,XX)*(.7+.5*st),0,.5))   # la bocca e' solo dipinta: sotto il rossetto non c'e' niente
    # le antenne e la proboscide: chitina nera a bande chiare; dentro la proboscide si vede salire il rosso
    p=fondi(p,CHN,np.clip(an*sm(.02,.12,ta),0,1));co=mn_*sfoca(sm(.06,.34,tn+rm_(14,893)*.03)*mn_,1.5);p=fondi(p,('#b07a78','#5c2c40','#1c0a1a'),np.clip(co*.86,0,1));p=fondi(p,CHN,gu);ba=np.max([np.exp(-((tn-a)/.020)**4) for a in(.56,.74)],0)*gu;ba=ba*(1-.5*(i4<.14));p=fondi(p,BI,ba*.94);nu=np.exp(-((un-.05)/.24)**2)*sm(.36,.52,tn)*sm(.955,.93,tn)*mn_;p=fondi(p,('#ff6a5c','#b01c30','#3c0814'),np.clip(nu*(1-ba)*.95,0,1));p=fondi(p,('#b84a50','#6c1c2c','#220812'),np.clip(np.exp(-(un/.6)**2)*sm(.12,.32,tn)*(1-sm(.36,.5,tn))*mn_*.50,0,.5))
    q_=mn_*sm(.12,.30,tn);omb=np.clip(sfoca(np.pad(q_,((17,0),(10,0)),mode='edge')[:N,:N],6)*1.5-q_*1.5,0,1)*mt   # l'ombra della proboscide sulla guancia
    cav=np.clip(sfoca(H0,7)-H0,0,30);C=rendi(H,M,p,base=.37,forza=.60,bagno=.26+.55*gu,luc=30,scuro=cav*.012+.10*sm(330,290,YY)*mt+omb*.44,seme=885,viola=.13);C=china(C,H0,M*(1-an*sm(.05,.15,ta)))
    C=1-(1-C)*(1-(nu*(1-ba)*(.22+.18*np.sin(tn*60)))[...,None]*esa('#ff5a48'));ck=(cre*.72)[...,None];C=C*(1-ck)+esa('#2a1824')*ck
    base_=np.maximum(mt,mn_);s=ombra(M*(YY>250),8,16,13,.62)
    s+=brush([(x+3,y+5) for x,y in AGO],6,0,.2,'#0c0514',.45)+brush(AGO,8.4,0,.10,INK,mn=.5)+brush(AGO,5.4,0,.10,'#8c1626',mn=.5)+brush([(x-.9,y-.9) for x,y in AGO],2.6,0,.10,'#e2404a',mn=.5)+brush([(x-1.7,y-1.7) for x,y in AGO],1.1,.1,.2,'#ffc4b4',.95)   # lo stiletto, pieno
    s+=contorno(base_,6.2,886)+immagine(C,np.maximum(base_,M*(YY>300)),1)
    s+=''.join(occhio_z(i) for i in(0,1))
    for (P_,*_x),w in zip(RUZ,(3.2,2.4,3.4,3.4,4.,3.4,3.,3.,3.)+(1.3,)*5):s+=brush(P_,w,.45,.5,j=.12,mn=.02)
    def orlo(P,wf,l,t0,t1,w,a,b):   # l'orlo di un tubo che nasce dalla pelle: comincia dal niente
        Q=cr(P,False,20);E_=[]
        for t in np.linspace(t0,t1,14):x,y=at(Q,t);x1,y1=at(Q,t+.01);d=math.hypot(x1-x,y1-y);h=wf(t)/2*.98;E_.append((x-(y1-y)/d*h*l,y+(x1-x)/d*h*l))
        return brush(E_,w,a,b,j=.10,mn=.02)
    s+=orlo(NAS,w_na,1,.15,.72,4.4,.45,.10)+orlo(NAS,w_na,-1,.15,.70,4.4,.45,.10)
    R=random.Random(17);x,y=at(cr(NAS,False,20),.985);s+=brush([(474,734),(466,741),(456,749)],2.2,.6,.1,mn=.02)   # la guaina si apre in due labbri
    for P,wf,t0,t1,n_,l0 in((NAS,w_na,.42,.93,60,6.5),):   # setole sulla proboscide
        Q=cr(P,False,20)
        for k in range(n_):t=R.uniform(t0,t1);l=R.choice((-1,1));x,y=at(Q,t);x1,y1=at(Q,min(.999,t+.01));g=math.atan2(y1-y,x1-x);h=wf(t)/2*.92;x-=math.sin(g)*h*l;y+=math.cos(g)*h*l;a=g+l*R.uniform(.35,.75);q=R.uniform(.6,1.2)*l0;s+=brush([(x,y),(x+math.cos(a)*q*.5,y+math.sin(a)*q*.5),(x+math.cos(a-l*.3)*q,y+math.sin(a-l*.3)*q)],1.4,.05,.85,'#140a18',.9,mn=.03)
    for l,x,y,P in((-1,560,424,[(0,0),(26,-22),(62,-34),(104,-20),(128,4)]),(1,652,418,[(0,4),(24,-24),(60,-44),(104,-38),(134,-10)])):   # sopracciglia rasate e ridisegnate a matita, una piu' su dell'altra; sotto ricrescono i peli
        E_=[(x+l*a,y+b) for a,b in P];Q=cr(E_,False,20);s+=brush([(a+1,b+2) for a,b in E_],9.5,.15,.75,'#3a2030',.28)+brush(E_,6.6,.10,.75,'#140a18',j=.05,mn=.02)+brush([(a,b-1.5) for a,b in E_],1.3,.2,.7,'#8a6a7a',.5,mn=.02)
        for k in range(38):t=R.uniform(.02,.90);a,b=at(Q,t);a1,b1=at(Q,min(.999,t+.02));g=math.atan2(b1-b,a1-a)-l*R.uniform(.25,.75);q=R.uniform(5,10.5);o=R.uniform(-1.5,6);s+=brush([(a,b+o),(a+math.cos(g)*q*.5,b+o+math.sin(g)*q*.5),(a+math.cos(g+l*.35)*q,b+o+math.sin(g+l*.35)*q)],1.3,.1,.8,R.choice(('#1a0e1c','#1a0e1c','#4a3444')),.8,mn=.03)
    x,y=668,652;s+=f'<ellipse cx="{x+1.5}" cy="{y+2.5}" rx="8" ry="6.4" fill="#0c0514" opacity=".5" filter="url(#b1)"/>'+''.join(brush([(x+a*4,y+b*3),(x+a*9,y+b*5-2),(x+a*12,y+b*8)],2,.1,.6) for a,b in((-1,-1),(-1.05,.1),(-.9,1),(1,-1),(1.05,.1),(.9,1)))+f'<ellipse cx="{x}" cy="{y}" rx="6.6" ry="5.6" fill="{INK}"/><ellipse cx="{x-1}" cy="{y-1}" rx="4.4" ry="3.6" fill="#5a2030"/><ellipse cx="{x-2.2}" cy="{y-2.4}" rx="1.6" ry="1.1" fill="#f0c8c0" opacity=".9"/>'   # il neo e' una zecca
    for A,B,n_,w in(([(452,520),(470,588),(498,648)],[(482,520),(498,582),(522,634)],26,1.5),([(764,520),(744,588),(716,650)],[(734,520),(716,584),(692,636)],26,1.5),([(690,700),(668,742),(640,772)],[(676,688),(656,728),(630,756)],18,1.2)):s+=hatch(A,B,n_,w,.07,lo=.30,hi=1.,op=.8)
    s+=acconciatura()
    a_=an*sm(338,322,YY);s+=ombra(a_,4,8,5,.6)+contorno(a_*sm(330,316,YY),3.4,887)+immagine(C,a_)   # le antenne passano davanti ai capelli, ma nascono dalla fronte
    for i,P in enumerate(ANZ):   # piume: filamenti lunghi in mezzo, corti in punta; qualcuno s'e' perso
        Q=cr(P,False,20);n_=17;su,gi='',''
        for k in range(n_*6):   # a ogni nodo un ciuffo di peli, come nelle zanzare
            t=.15+.84*((k//6)+.16*(k%6)*R.uniform(.7,1.2))/n_;x,y=at(Q,min(.995,t));x1,y1=at(Q,min(.985,t)-.015);g0=math.atan2(y-y1,x-x1);L=(70*math.sin(math.pi*min(1,(t-.08)/.98))**.60+7)*R.uniform(.62,1.12)
            for q in(-1,1):
                if R.random()<.10:continue
                a=g0+q*(1.05-.35*t)+R.uniform(-.20,.20);c=-q*R.uniform(.30,.75);l=L*(.90 if q==(1 if i else -1) else 1);F=[(x,y),(x+math.cos(a)*l*.5,y+math.sin(a)*l*.5),(x+math.cos(a+c)*l,y+math.sin(a+c)*l)];gi+=brush([(u+1.2,v+1.8) for u,v in F],2.4,.05,.9,INK,.6,mn=.03);su+=brush(F,1.7,.05,.9,R.choice(('#2c1e34','#2c1e34','#4a3850','#8a7690','#c4b0b4')),mn=.03)
        s+=gi+su
    return s+immagine(C,a_)
def occhio_z(i):
    o=OCZ[i];x,y,a,r_,e=o;su,gi=palz(o,APZ[i]);E=masc(cr(su)+cr(gi));ix,iy=x+(-3,-9)[i],y+8;ir=26.;sx,sy=x,y+6;rs=66.;u,v=(XX-sx)/rs,(YY-sy)/rs;nz=np.sqrt(np.clip(1-u*u-v*v,.05,1));l=np.clip(u*LU[0]+v*LU[1]+nz*LU[2],0,1);Yp=np.interp(XX,*zip(*sorted(cr(su))));Yg=np.interp(XX,*zip(*sorted(cr(gi))))
    B=rampa(fondi(('#e4d8b8','#a08c74','#2c1a26'),('#b06a62','#6a2c38','#200a16'),np.clip(sm(.50,1.05,np.abs(XX-x)/a)*.9+.35*rm_(8,911+i),0,1)),.12+.72*l);ven=np.clip(1-np.abs(rm_(9,921+i))*11,0,1)*sm(.38,.85,np.abs(XX-x)/a);B=B*(1-.6*ven[...,None])+esa('#8a1c24')*(.6*ven)[...,None]
    t=np.hypot(XX-ix,YY-iy)/ir;an=np.arctan2(YY-iy,XX-ix);R=random.Random(i+50);f=0
    for q in(5,9,15,24,38):f=f+np.sin(an*q+R.uniform(0,6.28)+R.uniform(-1.4,1.4)*t*2.2)/(q**.32)
    f=np.clip(.5+f*.25,0,1);X=[0,.40,.56,.74,.92,1.02];W=np.array([esa(c) for c in('#f08c68','#cc4a40','#981c2a','#5e0c1e','#2a060e','#10040a')]);I=np.stack([np.interp(t+(.5-f)*.22,X,W[:,j]) for j in range(3)],-1).astype(np.float32)*(.52+.62*f)[...,None]*(1+.5*np.clip(v*1.6+u*.6+.1,-.5,.7))[...,None];mi=sm(1.045,.965,t)[...,None];B=B*(1-.55*sm(1.35,1.,t)[...,None])*(1-mi)+I*mi
    pu=sm(1.12,.84,np.hypot((XX-ix)/6.8,(YY-iy)/11.));bo=np.clip(sm(1.7,1.1,np.hypot((XX-ix)/6.8,(YY-iy)/11.))-pu,0,1);B=B*(1-.4*bo[...,None])+esa('#ffb48c')*(.4*bo)[...,None];B=B*(1-pu[...,None])+esa('#07030a')*pu[...,None]
    om=np.exp(-np.maximum(0,YY-Yp-2)/10.)*.84;B=B*(1-om[...,None])+esa('#12060f')*(om*.8)[...,None];B=B*(1-.4*np.exp(-np.maximum(0,Yg-YY)/5.))[...,None];he=sm(1.2,.6,((XX-ix+9)/5.2)**2+((YY-iy+7)/4)**2);B=1-(1-B)*(1-he[...,None]*.95);bg=np.exp(-((Yg-YY-3)/1.5)**2)*np.clip(.5+rm_(7,941+i),0,1)*sm(.95,.6,np.abs(XX-x)/a);B=1-(1-B)*(1-bg[...,None]*.6*np.array([1,.86,.76],np.float32))
    s=tinta_('#1a0a16',np.clip(sfoca(E,4)*1.4,0,.7)*(1-E))+immagine(np.clip(B,0,1),E)+brush([(p[0],p[1]+3) for p in gi],4,.3,.3,'#b86a60',.8)+brush(gi,3.,.3,.3,'#1c0a14')+brush([(p[0],p[1]-1.5) for p in su],9.5,.16,.10,'#0c060e',j=.03)
    for P,w in(([(-1.16,.10),(-.70,-.52),(-.02,-.78),(.66,-.64),(1.26,-.16)],4.2),([(-1.02,.40),(-.56,.72),(.06,.84),(.72,.66),(1.16,.24)],3.4),([(-.74,.80),(-.2,1.04),(.36,1.02),(.86,.76)],2.6)):s+=brush(occhio_q(o,P),w,.42,.42,j=.10,mn=.02)
    Q=cr(su,False,20)
    for k in range(17):   # ciglia: a ciuffi, incollate dal rimmel, piu' lunghe verso l'esterno
        t=.16+.84*k/16;px,py=at(Q,min(1,t));L=(12+30*t**1.5)*R.uniform(.8,1.12);g=-math.pi/2+e*(-.55+1.55*t)+R.uniform(-.10,.10);c=e*-.45;F=[(px,py),(px+math.cos(g)*L*.5,py+math.sin(g)*L*.5),(px+math.cos(g+c)*L,py+math.sin(g+c)*L)];s+=brush(F,4.2,.05,.9,'#0c060e')
    Q=cr(gi[::-1],False,20)
    for k in range(9):t=.30+.66*k/8;px,py=at(Q,t);L=R.uniform(7,13);g=math.pi/2-e*(-.35+1.0*t);s+=brush([(px,py),(px+math.cos(g)*L,py+math.sin(g)*L)],2.4,.05,.9,'#0c060e',.9)
    for dx,l_ in((-20,54),(4,78),(24,40)):   # il rimmel colato e poi asciugato
        px=x+e*dx;py=float(np.interp(px,*zip(*sorted(cr(gi)))))+3;s+=brush([(px,py),(px+R.uniform(-3,3),py+l_*.35),(px+R.uniform(-5,5),py+l_*.7),(px+R.uniform(-6,6),py+l_)],4.4,.1,.8,'#1a0e1c',.42)
    return s
# ═══ IL CALICE
CA=(352,792);BOW=[(286,792),(288,828),(298,864),(320,894),(352,906),(384,894),(406,864),(416,828),(418,792)]
def hw(y):return np.interp(y,[792,828,864,894,906],[66,64,54,32,6])
def coppa_():return masc(cr(BOW[:5],False)+cr(BOW[4:],False))*(YY>791)
SUP=836.
def coppa_dietro():
    g=coppa_();e=np.hypot((XX-352)/66,(YY-792)/15);s=tinta_('#a8b8b0',.20*np.maximum(g,(e<1)*1.))+tinta_(INK,.75*np.exp(-((e-1)*15/1.8)**2)*(YY<793))
    li=g*(YY>SUP);C=rampa(GR,np.clip(.34+.10*((XX-352)/-60)+.0*XX,0,1));s+=immagine(C,li)
    es=np.hypot((XX-352)/(hw(np.float32(SUP))*.97),(YY-SUP)/12.5);k=sm(1.02,.96,es);u=(XX-352)/64;C=rampa(('#ff8c7c','#c02a3a','#4a0a18'),np.clip(.52-.35*u+.5*np.exp(-((es-.93)/.05)**2),0,1));on=np.exp(-((np.hypot((XX-361)/11,(YY-SUP)/3.3)-1.2)/.22)**2)*.7;C=1-(1-C)*(1-on[...,None]*esa('#ffb0a0'));return s+immagine(C,k)+tinta_(INK,.6*np.exp(-((es-1)*12/1.6)**2)*(YY<SUP))
def coppa_davanti():
    g=coppa_();u=(XX-352)/np.maximum(hw(YY),3);nz=np.sqrt(np.clip(1-u*u,0,1));es=np.hypot((XX-352)/(hw(np.float32(SUP))*.97),(YY-SUP)/12.5);li=g*np.maximum((YY>SUP)*(es>1),0);l=.24+.40*np.clip(-u*.6+.35,0,1)+.34*np.exp(-((YY-884)/14)**2-((XX-368)/22)**2);C=rampa(GR,np.clip(l,0,1));s=immagine(C,li*.90)+tinta_('#ff7a6a',li*.30*np.exp(-((u-.62)/.18)**2)*sm(840,870,YY))
    s+=tinta_('#141018',g*.62*sm(.80,1.,np.abs(u))**2)+tinta_(INK,np.clip(sfoca(g,1.6)*(1-g)*3.4,0,1)*(YY>793))+tinta_('#f4fff4',g*np.clip(.85*np.exp(-((u+.64)/.075)**2)*sm(806,818,YY)*sm(884,850,YY)*(1-.9*np.exp(-((YY-842)/3)**2))+.45*np.exp(-((u+.44)/.03)**2)*sm(812,820,YY)*sm(862,840,YY)+.40*np.exp(-((u-.80)/.04)**2)*sm(806,830,YY)*sm(890,862,YY),0,1))
    e=np.hypot((XX-352)/66,(YY-792)/15);sb=sm(9,4,np.hypot((XX-396),(YY-801)*1.2)+rm_(4,951)*2);s+=tinta_(INK,np.clip(np.exp(-((e-1)*15/1.9)**2)*(YY>=792)*(1-sb),0,1))+tinta_('#e8f4ec',np.exp(-((e-.93)*15/1.1)**2)*(YY>=792)*.75*(1-sb))   # l'orlo, e dov'e' sbeccato
    s+=brush([(386,803),(391,810),(398,808),(405,798)],3,.2,.2)+brush([(394,809),(391,824),(396,838),(390,852)],1.8,.1,.8,'#f0fff4',.8)+brush([(395,810),(392.5,825),(397.5,839)],1.4,.1,.8,INK,.8)
    # gambo con il nodo, e il piede
    P=masc(cr([(346,902),(347,924),(340,936),(341,948),(347,956),(348,1000),(345,1030),(314,1043),(304,1049),(352,1060),(400,1049),(390,1043),(359,1030),(356,1000),(357,956),(363,948),(364,936),(357,924),(358,902)],True,8));hp=sfoca(gonfia(P,14,400,3),2.2);C=rendi(hp,P,('#e4f0e0','#7c8c86','#1a1a26'),base=.30,forza=.62,bagno=1.,luc=18,seme=952,verde=.3);return s+ombra(P,4,8,6,.5)+contorno(P,3.6,953)+immagine(C,P*.92)+tinta_(INK,np.clip((1-sfoca(P,1.5))*2.6-.55,0,1)*P)
# ═══ LA MANO: dita da zanzara tigre, nere a bande bianche; il mignolo su, per educazione
DIZ=[([(256,986),(262,950),(276,920),(298,902),(322,901),(352,908),(373,916),(392,931)],29),([(274,1004),(286,972),(304,948),(326,938),(350,941),(382,950),(402,960),(419,977)],30),([(286,1032),(303,1004),(324,985),(346,979),(368,982),(396,992),(413,1003),(426,1021)],28),([(290,1064),(314,1078),(344,1086),(374,1083),(402,1070),(426,1050),(442,1026)],23)]
POZ=[(240,1014),(234,966),(244,924),(262,892),(282,872)]
def snodi(w,a=.45,b=.79):return lambda t:w*(1-.24*t)*(.78+.12*math.exp(-(t/.10)**2)+.30*math.exp(-((t-a)/.07)**2)+.20*math.exp(-((t-b)/.05)**2))*(1 if t<.95 else 1-.35*((t-.95)/.05)**2)
def scaglie(H,M,seme):g,i=squame(4.6,seme,1.4,.9,.25);return H+(sfoca(g,.8)-1)*1.3*(.5+.8*i),i
def bande(t,A=((.40,.50),(.745,.82))):return np.max([sm(a-.012,a+.012,t)*sm(b+.012,b-.012,t) for a,b in A],0)
def unghia(P_,w,l_,u0,seme):   # laccate di granato, lunghe, una scheggiata
    Q0=cr(P_,False,20);x,y=at(Q0,u0);x1,y1=at(Q0,min(.999,u0+.03));a=math.atan2(y1-y,x1-x);L_=lambda q:[(x+c*l_*math.cos(a)-d*w*.36*math.sin(a),y+c*l_*math.sin(a)+d*w*.36*math.cos(a)) for c,d in q];q=[(-.50,-.50),(-.60,0),(-.50,.5),(0,.70),(.7,.56),(1.3,.32),(1.9,.02),(1.35,-.30),(.7,-.56),(0,-.70)]
    if seme%3==1:q=q[:5]+[(1.12,.36),(1.24,.10),(1.10,-.02),(1.2,-.34)]+q[8:]
    m=masc(cr(L_(q),True,6));h=gonfia(m,10,200,3);c_=((XX-x)*math.cos(a)+(YY-y)*math.sin(a))/l_;p=fondi(GR,BI,np.clip(sm(-.18,-.34,c_)*.7,0,.7));p=fondi(p,('#c8b08c','#7a6048','#241420'),np.clip(sm(1.25,1.6,rm_(5,seme)+1.1*sm(1.,1.8,c_))*.85,0,.85));return tinta_('#0c0514',np.clip((sfoca(m,3)-.1)*2,0,.7)*(1-m))+contorno(m,2.6,seme)+immagine(rendi(h,m,p,base=.30,forza=.6,bagno=1.,luc=26,seme=seme,verde=0),m,1)
def pollice():
    h,m,t,u=tubo_h(POZ,snodi(34,.52,.86),.9,20);H,i=scaglie(h*(m>0),m,961);p=fondi(CHN,BI,bande(t,((.46,.56),))*.95);return posa(rendi(H,m,p,base=.34,forza=.6,bagno=.5,luc=22,seme=962),m,5,963,(4,8,7,.6))+unghia(POZ,30,17,.93,970)
def mano_z():
    dor=masc(cr([(220,1036),(230,996),(248,972),(270,980),(288,1006),(298,1040),(298,1074),(288,1108),(281,1140),(284,1230),(232,1230),(236,1140),(230,1106),(220,1072)],True));H=np.where(dor>.02,gonfia(dor,30,900),-1e3);M=dor.copy();dd=[];T=np.zeros((N,N),np.float32);ID=T-1
    for (P_,w),x0 in zip(DIZ,(244,254,264,272)):x,y=P_[0];solco(H,[(x0*.6+103,1160),((x0+x)/2-2,(1140+y)/2),(x+2,y+14)],4.6,-6,0,.5,.12)
    for i,(P_,w) in list(enumerate(DIZ))[::-1]:h,m,t,u=tubo_h(P_,snodi(w),.95,20);h=np.where(m>0,h+10*np.exp(-((t-.45)/.2)**2)+(10-2*i)*sm(0,.2,t)-16*sm(.82,1.02,t),-1e3);kk=2.5+18*(1-sm(.06,.26,t));v=(m>0)&(h>H);T=np.where(v,t,T);ID=np.where(v,i,ID);H=np.where(m>0,somma(H,np.maximum(h,-22)-kk*.25,kk),H);M=np.maximum(M,m)
    H=np.where(M>.02,np.maximum(H,-22),0)
    v_=np.exp(-(((XX-262)/40)**2+((YY-1016)/62)**2)**2)*(M>.9);H=H*(1-v_)+sfoca(H*M,5)/np.maximum(sfoca(M,5),.05)*v_
    for (P_,w),q in zip(DIZ,(12,13,12,9)):x,y=P_[0];H+=(M>.02)*q*np.exp(-((XX-x)/12)**2-((YY-y)/12)**2)
    R=random.Random(3);RU=[]
    for P_,w in DIZ:
        Q=cr(P_,False,20)
        for c0,o_ in((.45,(-.050,.0,.052)),(.79,(-.022,.024))):
            for o in o_:x,y=at(Q,c0+o);x1,y1=at(Q,c0+o+.02);a=math.atan2(y1-y,x1-x);g=a+math.pi/2+R.uniform(-.15,.15);l=w*R.uniform(.24,.34);cu=(-4 if o<0 else 4)*R.uniform(.6,1.1);P=[(x-math.cos(g)*l+math.cos(a)*cu,y-math.sin(g)*l+math.sin(a)*cu),(x,y),(x+math.cos(g)*l+math.cos(a)*cu,y+math.sin(g)*l+math.sin(a)*cu)];RU.append(P);solco(H,P,2.4,3.4,0,.4,.4)
    H0=riempi(H.copy(),M);H,i1=scaglie(H0,M,971);b=np.where(ID>=0,bande(T),0)+np.exp(-((YY-1122-.10*(XX-256))/8.)**4)*(ID<0);b=np.clip(sfoca(b.astype(np.float32),.8),0,1)*(1-.35*(i1<.12));p=fondi(CHN,BI,b*.95);p=fondi(p,('#8a6a78','#4a2c40','#160a18'),np.clip(.4*sm(.2,1.,rm_(22,972))*(1-b),0,.5));cav=np.clip(sfoca(H0,6)-H0,0,30);C=rendi(H,M,p,base=.35,forza=.62,bagno=.5,luc=22,scuro=cav*.012,seme=973);C=china(C,H0,M,3.4,2.6,2.2,.88);s=posa(C,M,5.4,974,(5,10,9,.65))+''.join(brush(P,1.5,.5,.5,op=.55,mn=.02) for P in RU)
    for k,((P_,w),l_) in enumerate(zip(DIZ,(18,19,18,17))):s+=unghia(P_,w*.92,l_,.935,981+k)
    for P_,w in DIZ:   # setole rade
        Q=cr(P_,False,20)
        for _ in range(7):t=R.uniform(.1,.72);x,y=at(Q,t);x1,y1=at(Q,t+.02);a=math.atan2(y1-y,x1-x);x+=math.sin(a)*w*.40;y-=math.cos(a)*w*.40;g=a-R.uniform(.5,1.);l=R.uniform(7,13);s+=brush([(x,y),(x+math.cos(g)*l*.5,y+math.sin(g)*l*.5),(x+math.cos(g+.3)*l,y+math.sin(g+.3)*l)],1.9,.05,.9,'#120a16')
    return s
def pizzo(dietro):   # polsino: pizzo ingiallito che si apre a corolla attorno al polso; dietro sale, davanti ricade
    cx,cy=258,1158;s=''
    for r1,sd,k in(((100,991,1.),(76,997,1.05)) if dietro else ((106,1003,.92),(80,1009,1.))):
        dx,dy=XX-cx,(YY-cy)*(1.05 if dietro else 1.5);r=np.hypot(dx,dy);a=np.arctan2(dy,dx);f=a*5.5*k+rm_(34,sd)*.35;P=np.cos(f*2);n=round(r1*.36);sf_=np.mod(a*n/2/math.pi,1)-.5;orl=r1*(1+.06*P)*(.93+.07*np.sqrt(np.clip(1-(2*sf_)**2,0,1)));q=r/orl;ll=r1*2*math.pi/n
        m=np.clip(orl-r+.5,0,1);m=m*np.clip(4-dy+.5,0,1) if dietro else m*np.clip(YY-cy-9*np.sqrt(np.clip(1-(dx/40)**2,0,1))+2.2*P*(np.abs(dx)>26)+.5,0,1)
        x=a*r1*.62;l=np.minimum(np.abs(np.sin(np.pi*(x+r)/5.4)),np.abs(np.sin(np.pi*(x-r)/5.4)));bu=sm(.40,.68,l)*sm(.26,.32,q)*sm(.965,.935,q);fa=np.maximum(np.exp(-((q-.56)/.022)**4),np.exp(-((q-.80)/.016)**4));bu=bu*(1-np.clip(fa,0,1));rr=np.hypot(sf_*ll*q,(q-.875)*r1);an=np.arctan2((q-.875)*r1,sf_*ll);kr=ll*.36;bu=np.where(rr<kr+1.3,0,bu);bu=np.maximum(bu,sm(.05,.45,np.cos(an*5))*sm(kr,kr-1.2,rr)*sm(kr*.26,kr*.26+1.1,rr))
        H=10*P*sm(16,r1*.8,r)+20*np.sqrt(np.clip(1-(r/r1/1.1)**2,0,1))+(1-bu)*1.5+np.clip(fa,0,1)*.8;p=fondi(AV,('#b09a78','#66543f','#1e131e'),np.clip(.35+.5*rm_(24,sd+4)+.35*sm(.2,-.8,P),0,1));p=fondi(p,('#4a3844','#20142a','#08050c'),bu*.90);s+=posa(rendi(H,m,p,base=.36,forza=.60,bagno=.05,cavo=.05,seme=sd+5,bo=.35,scuro=(.34*sm(56,22,r)+.10 if dietro else .10*sm(40,10,r))),m,3.4,sd+6,(4,8,7,.6))
    return s
def pizzo_d():return pizzo(1)
def pizzo_a():return pizzo(0)
PEZZI=[ali0,ali1,ali2,ali3,ali4,ragnatela,riccioli,collo,corpo,manica_d,manica_s,nastro,pollice,coppa_dietro,testa_z,coppa_davanti,pizzo_d,mano_z,pizzo_a]
ORDINE=[14,6,8,0,1,2,17,9,10,3,4,11,7,16,18,12,13,15,5]   # prima i pezzi lunghi: i quattro processi finiscono insieme
def fai(k):random.seed(1019+k);_n[0]=800000+k*1000;return PEZZI[k]()
if __name__=='__main__':
    from multiprocessing import Pool
    F=[int(q) for q in sys.argv[1:]];O=[k for k in ORDINE if not F or k in F]
    with Pool(4) as p:r=dict(zip(O,p.map(fai,O,1)))
    scrivi('zanzara',''.join(r[k] for k in sorted(r)))
