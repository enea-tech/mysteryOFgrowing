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
AS_=[0,.05,.14,.30,.50,.70,.85,.94,.985,1.];AL=[.08,.13,.26,.50,.78,.97,.90,.62,.32,0];AT_=[.08,.18,.38,.68,.94,1.,.80,.50,.24,0]
VENE=[[(0,-.4),(.30,-.74),(.60,-.95),(.68,-1)],[(0,-.25),(.35,-.57),(.70,-.82),(.90,-.98)],[(.26,-.42),(.50,-.48),(.66,-.52)],[(.66,-.52),(.82,-.64),(.96,-.86)],[(.66,-.52),(.84,-.42),(.99,-.40)],[(.33,-.38),(.60,-.18),(1,-.06)],[(0,-.05),(.35,.06),(.62,.10)],[(.62,.10),(.82,.13),(.99,.34)],[(.62,.10),(.80,.32),(.93,.70)],[(0,.1),(.25,.26),(.42,.36)],[(.42,.36),(.62,.46),(.82,.92)],[(.42,.36),(.52,.62),(.58,.97)],[(0,.2),(.18,.52),(.34,.96)]]
TRAV=[(.37,-.36,.06),(.57,-.20,.10),(.46,.08,.38),(.24,-.43,-.2)]
def ala(bx,by,ang,L,W,seme,rotta=0,curva=.04,buio=0.):
    c,s=math.cos(math.radians(ang)),math.sin(math.radians(ang));R=random.Random(seme);sg=1 if c>=0 else -1   # il bordo dritto sta sempre verso l'alto
    X=((XX-bx)*c+(YY-by)*s)/L;Y=(-(XX-bx)*s+(YY-by)*c)*sg+curva*L*np.sin(np.clip(X,0,1)*math.pi);Xc=np.clip(X,0,1);le=np.interp(Xc,AS_,AL)*W*.44;tr=np.interp(Xc,AS_,AT_)*W*.56*(1+.03*np.sin(X*34+seme)*(Y>0));w=np.where(Y<0,le,tr);v=Y/np.maximum(w,.5);m=np.clip((w-np.abs(Y))+.5,0,1)*(X>0)*(X<1)
    q=rm_(30,seme+1)+.5*rm_(9,seme+2);fori=0
    if rotta:   # morsi e strappi lungo l'orlo
        for _ in range(rotta):a=R.uniform(.45,.97);d=np.hypot((X-a)*L,(v-R.choice((-1.02,1.02,1.0)))*W*.5)+q*5;fori=np.maximum(fori,sm(R.uniform(16,34),8,d))
        m=m*(1-sm(.35,.65,fori))
    V=np.zeros((N,N),np.float32)
    for j,P in enumerate(VENE):xs,ys=[p[0] for p in P],[p[1] for p in P];K=np.array(cr([(a*400,b*100) for a,b in P],False,10));vj=np.interp(X,K[:,0]/400,K[:,1]/100);t=(X-xs[0])/(xs[-1]-xs[0]);g=(2.5-.9*X)*(1 if j<2 else .85);V=np.maximum(V,np.exp(-((Y-vj*np.where(vj<0,le,tr))/g)**2)*(t>=-.004)*(t<=1.004))
    for a,b,d in TRAV:V=np.maximum(V,.8*np.exp(-((X-a-(v-b)*.03)*L/1.7)**2)*(v>b)*(v<d))
    or_=np.exp(-(w-np.abs(Y))/3.2)*(m>0);H=2.2*np.cos(v*7.2+X*2)*sm(0,.25,X)*sm(1.,.6,np.abs(v))+rm_(24,seme+3)*2.6+rm_(6,seme+4)*.5+V*3.4+or_*2.4
    f=(X*2.6+np.abs(v)*1.1+q*.55+R.random()*2)%1.;IR=[(0,'#c7b48a'),(.2,'#d99a5a'),(.4,'#b0708a'),(.6,'#8a78b8'),(.8,'#7fae92'),(1.,'#c7b48a')];F=np.stack([np.interp(f,[a for a,_ in IR],[esa(b)[j] for _,b in IR]) for j in range(3)],-1).astype(np.float32);b_=np.array([esa('#d6d2c0')],np.float32)
    G=F*.55+b_*.45;p=[np.clip(G*1.22,0,1),G*.60,G*.16+esa('#150c20')*.7];p=fondi(p,('#6a4c4a','#2e1a26','#0c0610'),np.clip(V*.95+or_*.95+sm(.22,.02,X)*.8,0,1))
    C=rendi(H,m,p,base=.50,forza=.62,cavo=.03,bagno=.95,luc=20,viola=.22,seme=seme,bo=.25,scuro=.30*sm(.50,.10,X)+buio)
    sp=np.clip(C.mean(-1)-.62,0,1)*1.6;al=np.clip(.36+.64*np.maximum(V,or_)+.40*sm(.40,.05,X)+sp,0,1);o=ombra(m,4,8,6,.22)+contorno(m,2.2,seme+5)+immagine(C,m*al)
    P_=lambda a,b:(bx+(a*L)*c-(b*sg)*s,by+(a*L)*s+(b*sg)*c);fr=''
    for k in range(int(L/6)):   # frangia di squame sull'orlo di sotto e in punta
        a=.20+.79*k/(L/6);w_=float(np.interp(a,AS_,AT_))*W*.56*(1+.03*math.sin(a*34+seme));y_=w_-curva*L*math.sin(a*math.pi);x0,y0=P_(a,y_-1)
        if not(0<x0<N-1 and 0<y0<N-1) or m[int(y0),int(x0)]<.2 and m[int(min(N-1,max(0,P_(a,y_-6)[1]))),int(min(N-1,max(0,P_(a,y_-6)[0])))]<.2:continue
        l=R.uniform(6,12);x1,y1=P_(a+l*.55/L,y_+l);fr+=brush([(x0,y0),((x0+x1)/2+R.uniform(-1,1),(y0+y1)/2),(x1,y1)],2.6,.05,.7,R.choice(('#1a0e1c','#1a0e1c','#5c4448','#a8957c')),.95)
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
def ricciolo(C,x,y,n,r,seme,storto=0,z0=0):   # un boccolo: nastri che scendono a vite, sempre piu' stretti
    R=random.Random(seme);Y=y
    for i in range(n):
        k=1-.42*i/n;q=r*k*R.uniform(.92,1.08);dy=q*1.12;x_=x+storto*i+3*math.sin(i*1.3+seme);C.metti(Riga([(x_+q*.98,Y+dy*.02),(x_+q*.40,Y+dy*.62),(x_-q*.45,Y+dy*.98),(x_-q*.98,Y+dy*1.22)],[5,q*.72,q*.72,6],.5),lambda t:z0-24,seme*10+i,cupo=.62,fg=(1.7,5.))
        C.metti(Riga([(x_-q*1.0,Y-dy*.40),(x_-q*.72,Y+dy*.06),(x_-q*.05,Y+dy*.44),(x_+q*.66,Y+dy*.52),(x_+q*1.0,Y+dy*.18)],[6,q*.96,q*1.12,q*.80,4],.62),lambda t,i=i:z0+i*.6+11*math.sin(math.pi*t),seme*10+i+100,luce=((.36,.11,1.),(.62,.05,.4)),cupo=.16*(i/n)+R.uniform(-.05,.08),fg=(1.7,5.));Y+=dy
    g=1 if storto>0 else -1;q=r*.50;C.metti(Riga([(x_-g*q*.9,Y-q*.9),(x_-g*q*.35,Y+q*.25),(x_+g*q*.25,Y+q*1.0),(x_+g*q*.95,Y+q*1.35),(x_+g*q*1.35,Y+q*.95)],[q*1.0,q*1.15,q*.80,q*.42,1.5],.62),lambda t:z0+3+6*math.sin(math.pi*t),seme*10+200,luce=((.40,.12,1.),),fg=(1.6,5.))   # l'ultimo giro si chiude a uncino
    for _ in range(9):a=R.uniform(-1,1);x0=x_-g*q*.2+a*q*.6;l=R.uniform(12,26);C.fini+=brush([(x0,Y+q*.3),(x0+g*l*.25,Y+q*.3+l*.6),(x0+g*l*(.5+.3*a),Y+q*.3+l)],1.9,.1,.85,R.choice(('#e0d4c2','#a8989a','#2a1c30','#6a5868')),.92)
def riccioli():
    C=Parrucca();ricciolo(C,404,452,5,25,73,-3.,-14);ricciolo(C,814,458,5,26,74,2.4,-14);ricciolo(C,434,436,7,33,71,-1.8);ricciolo(C,782,440,6,33,72,1.6);return C.dipingi(75,6.,scuro=.05)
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
    C.fini+=w;C.dove=1-.92*sfoca(masc(cr([(606+(x-606)*.99,y+2) for x,y in TESTA],True)),2);return C.dipingi(602,7.)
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
def corpo():
    m=masc(cr(SPA,True));H=gonfia(m,84,1400)
    for P,w,h,l in(([(560,900),(530,1000),(540,1120),(560,1240)],12,10,-6),(spec([(560,900),(530,1000),(540,1120),(560,1240)]),12,10,6),([(400,1010),(430,1100),(424,1220)],14,12,8),(spec([(400,1010),(430,1100),(424,1220)]),14,12,-8)):solco(H,P,w,h,l,.3,.4)
    L=np.zeros((N,N),np.float32)
    for P in LIRA+[spec(P) for P in LIRA]:s_,d,t,z=lin(P,16);L[s_]=np.maximum(L[s_],np.clip(6.4*np.sin(np.pi*np.clip(t*.92+.06,0,1))**.5-d+.5,0,1))
    fa=np.clip(20-np.abs(XX-CX-rm_(40,820)*1.2)-.012*(YY-900)+.5,0,1);g1,i1=squame(4.4,821,1,1.5,.3);R=np.maximum(L,fa)*sfoca((i1>.05+.62*sm(.55,1.3,rm_(16,822)))*1.,.5);H=H+rm_(3,823)*.3+R*(2.2+1.6*(sfoca(g1,.8)-.5));p=fondi(VEL,BI,R*(.62+.38*i1))
    for k in range(9):bozza(H,CX+.6*math.sin(k*2),918+k*42,8.5,8.5,9,0,3)
    bt=np.max([np.clip(9.5-np.hypot(XX-CX-.6*math.sin(k*2),YY-918-k*42)+.5,0,1) for k in range(9) if k!=4],0);p=fondi(p,('#8a7a90','#1c1422','#050308'),bt);C=velluto(H,m,p,824,scuro=.26*sm(960,880,YY));sp=0
    s=posa(C,m,7,825,(8,14,10,.6))+''.join(f'<circle cx="{CX+.6*math.sin(k*2):.1f}" cy="{918+k*42}" r="9.6" fill="none" stroke="{INK}" stroke-width="2.6"/><ellipse cx="{CX-3}" cy="{914+k*42}" rx="2.8" ry="2" fill="#fff" opacity=".85"/>' for k in range(9) if k!=4)+brush([(CX-2,1084),(CX+5,1092),(CX+2,1104),(CX+9,1112)],2.2,.1,.6,'#c8b89c')   # manca un bottone, resta il filo
    for P,w in(([(560,900),(530,1000),(540,1120),(560,1240)],3.6),([(400,1010),(430,1100),(424,1220)],5)):s+=brush(P,w,.4,.5,mn=.02)+brush(spec(P),w,.4,.5,mn=.02)
    for Q,x0,sd in((SBU,786,831),(spec(SBU),426,841)):   # maniche a sbuffo, arricciate sulla spalla
        q=masc(cr(Q,True));Hq=gonfia(q,74,1400);l=1 if x0>CX else -1;br=''
        for k,(a,b,w) in enumerate(((.10,150,7),(.42,190,9),(.74,215,10),(1.06,210,10),(1.36,190,9),(1.62,170,7))):
            P=[(x0+l*math.cos(a)*22,950+math.sin(a)*18),(x0+l*math.cos(a+.05)*b*.45,952+math.sin(a+.05)*b*.42),(x0+l*math.cos(a+.16)*b*.84,956+math.sin(a+.16)*b*.90)];solco(Hq,P,w,11,-5*l,.05,.6);br+=brush(P,w*.50,.05,.75,mn=.02)
        solco(Hq,[(x0-l*20,1150),(x0+l*50,1172),(x0+l*104,1166)],10,14,6,.2,.2);Hq+=rm_(3,sd)*.3;ban=np.exp(-(((YY-1196-.02*(XX-x0)**2*.2)/10)**2)**2);pq=fondi(VEL,BI,ban*(i1>.12)*.9);s+=posa(velluto(Hq,q,pq,sd+2),q,7,sd+3,(-0,12,10,.6) if l<0 else (6,12,10,.6))+br+brush([(x0-l*16,1156),(x0+l*50,1174),(x0+l*100,1168)],4.6,.2,.3,mn=.02)
    return s
def collo():
    P=[(552,740),(556,800),(550,850),(530,900),(520,940),(692,940),(682,900),(662,850),(656,800),(660,740)];m=masc(cr(P,True));H=gonfia(m,58,900)
    for q in(1,-1):X=lambda P:[(CX+(x-CX)*q,y) for x,y in P];solco(H,X([(566,780),(578,850),(598,920)]),9,-11,0,.2,.3);solco(H,X([(584,800),(590,860),(602,910)]),6,8,0,.3,.3)
    for y in(806,826,892):solco(H,[(556,y-6),(580,y+3),(CX,y+6),(632,y+3),(656,y-6)],3.4,4,3,.4,.4)
    n1=rm_(24,851);cip=sm(-.15,.25,.9-(YY-800)/70+rm_(16,852)*.7+rm_(5,853)*.3);H0=H.copy();g1,i1=squame(8,854,1,1,.5);H+=cip*1.6+(sfoca(g1,1)-1)*.9*(1-cip)+rm_(4,855)*.4;p=fondi(PEV,LV,np.clip(.30+.4*n1,0,.8));p=fondi(p,PO,cip*.92);C=rendi(H,m,p,base=.34,forza=.56,bagno=.22,luc=26,seme=856,scuro=.34*sm(860,770,YY)+np.clip(sfoca(H0,6)-H0,0,24)*.012);C=china(C,H0,m);s=posa(C,m,6,857,None)
    s+=''.join(brush([(556+k,y-6),(580,y+3),(CX,y+6),(632,y+3),(656-k,y-6)],2.6,.5,.5,mn=.02) for y,k in((806,10),(826,4),(892,10)))
    return s
def nastro():   # velluto con il pizzo, e una goccia di granato
    s='';na=[(546,846),(576,856),(CX,860),(636,856),(666,846),(670,868),(638,880),(CX,884),(574,880),(542,868)];q=masc(cr(na,True,8));yb=np.interp(XX,*zip(*sorted(cr([(542,868),(574,880),(CX,884),(638,880),(670,868)],False))));f=np.mod((XX-540)/13.,1)-.5;pz=np.clip(9*np.sqrt(np.clip(1-(f*2.05)**2,0,1))-(YY-yb)+.5,0,1)*(YY>yb-3)*(XX>543)*(XX<669);bu=np.clip(2.6-np.hypot(f*13,YY-yb-3.4),0,1)
    s+=ombra(np.maximum(q,pz),3,7,5,.6)+contorno(pz,2.2,861)+immagine(rendi(pz*4+rm_(3,862)*.3,pz,('#5c4a62','#241828','#0a060e'),base=.4,forza=.5,seme=863,bo=.2),pz*(1-bu))+posa(rendi(gonfia(q,12,300)+rm_(3,864)*.4,q,('#7a5a78','#2a1630','#0a0510'),base=.34,forza=.5,bagno=.05,seme=865),q,4.4,866,None)
    d=masc(cr([(CX,862),(CX+9,876),(CX+11,890),(CX+6,901),(CX,904),(CX-6,901),(CX-11,890),(CX-9,876)],True,8));hd=gonfia(d,15,300,3);C=rendi(hd,d,GR,base=.30,forza=.6,bagno=1.,luc=26,seme=867,verde=0);C=1-(1-C)*(1-np.exp(-((XX-CX-3)/6)**2-((YY-894)/5)**2)[...,None]*.6*esa('#ff8a7a'));return s+posa(C,d,3.6,868,(3,5,4,.7))+f'<ellipse cx="{CX-3.5}" cy="882" rx="2" ry="4" fill="#fff" opacity=".9"/>'
# ═══ LA TESTA: cipria, e sotto la cipria la pelle vera. Fronte, antenne e naso sono una pelle sola
TESTA=[(606,278),(696,289),(752,344),(772,421),(767,498),(750,560),(724,628),(690,704),(650,766),(606,790),(562,766),(522,704),(488,628),(462,560),(445,498),(440,421),(460,344),(516,289)]
OCZ=[(524,476,60,-5,-1),(688,470,60,6,1)];APZ=(.62,.80)
NAS=[(606,416),(606,490),(605,560),(595,612),(562,656),(512,694),(458,726),(408,764),(372,810),(354,866)]
ANZ=[[(572,356),(556,306),(518,252),(458,208),(390,186),(322,192),(272,226),(250,276)],[(642,354),(662,302),(706,248),(768,208),(838,190),(902,202),(944,240),(958,290)]]
BOZ=[(584,707),(600,698),(617,692),(631,696),(645,691),(663,698),(682,712)]
RUZ=[([(516,346),(560,338),(606,342),(654,336),(698,342)],6,7,5),([(536,316),(576,311),(606,314),(640,309),(676,314)],5,5,4),([(588,404),(592,424),(588,440)],5,8,4),([(624,402),(621,422),(625,438)],5,8,-4),([(642,590),(668,616),(690,656),(698,694)],8,12,-9),([(560,596),(542,616),(528,640)],7,10,8),([(726,566),(706,606),(698,650)],9,9,7),([(486,566),(504,602),(512,640)],9,9,-7),([(600,738),(632,744),(664,738)],6,8,0)]
def w_na(t):return float(np.interp(t,[0,.10,.22,.29,.34,.40,.48,.60,.75,.90,1.],[24,30,42,54,48,34,25,19,15,12,9]))
def w_an(t):return 11-6.5*t+26*math.exp(-(t/.05)**2)
def palz(o,k=1.):return occhio_q(o,[(-1.03,.20),(-.66,-.14*k+.02),(-.06,-.34*k+.03),(.54,-.28*k+.02),(1.12,.02)]),occhio_q(o,[(1.12,.02),(.64,.34),(.02,.46),(-.62,.36),(-1.03,.20)])
def scolpita():
    mt=masc(cr(TESTA,True));H=gonfia(mt,140);b=lambda *a,**q:bozza(H,*a,**q)
    b(606,330,120,50,14);b(524,420,66,16,17,-8);b(688,414,66,16,17,8);b(524,474,66,40,-24);b(688,470,66,40,-24);b(520,486,48,28,15);b(690,482,48,28,15)   # arcate, orbite, palpebre
    b(492,566,38,26,32,26);b(722,564,38,26,32,-26);b(508,644,26,54,-26,-8);b(704,644,26,54,-26,8);b(626,668,70,34,16);b(610,762,46,24,26);b(622,734,40,9,-9)   # zigomi alti, guance scavate, mento
    for q in RUZ:solco(H,*q,a=.35,b=.45)
    solco(H,BOZ,4.6,16,0,.18,.18);b(600,694,20,8,11);b(648,692,24,8,11);b(630,716,36,10,17);b(630,726,26,5,-7)
    for o in OCZ:
        for P,w,h,l in(([(-1.16,.10),(-.70,-.52),(-.02,-.78),(.66,-.64),(1.26,-.16)],5,11,8*o[4]),([(-1.02,.40),(-.56,.72),(.06,.84),(.72,.66),(1.16,.24)],5,10,-7*o[4]),([(-.74,.80),(-.2,1.04),(.36,1.02),(.86,.76)],5,7,-5*o[4])):solco(H,occhio_q(o,P),w,h,l,.4,.4)
    M=mt.copy();Hs=H.copy();hn,mn_,tn,un=tubo_h(NAS,w_na,1.05,20);q=sm(.28,.50,tn);h=np.where(mn_>0,hn*(.62+.58*q)+Hs*(1-q)*.985+(78+Hs*.35)*q-6*(1-sm(0,.10,tn)),-1e3);kk=4+30*(1-sm(.16,.40,tn));H=np.where(mn_>0,somma(H,h-kk*.25,kk),H);M=np.maximum(M,mn_)
    for l in(-1,1):bozza(H,604+l*27,578,15,17,17,-16*l);bozza(H,604+l*24,592,8,4.6,-15,-14*l)   # pinne del naso, narici
    an=np.zeros((N,N),np.float32);ta=an.copy()
    for P in ANZ:h,m,t,u=tubo_h(P,w_an,1.,20);ba=Hs[P[0][1],P[0][0]];kk=3+26*(1-sm(.03,.16,t));h=np.where(m>0,h+ba-6+26*sm(0,.2,t),-1e3);bozza(H,P[0][0],P[0][1]+4,24,24,10);H=np.where(m>0,somma(H,h-kk*.25,kk),H);M=np.maximum(M,m);an=np.maximum(an,m);ta=np.where(m>0,t,ta)
    H=np.where(M>.02,np.maximum(H,-4),0);w_=np.clip(sum(np.exp(-(((XX-P[0][0])/44)**2+((YY-P[0][1]+14)/44)**2)**2) for P in ANZ),0,1)*mt+np.exp(-(((XX-606)/50)**2+((YY-486)/88)**2)**2)*mt;w_=np.clip(w_,0,1);H=H*(1-w_)+sfoca(H*M,5)/np.maximum(sfoca(M,5),.05)*w_;return H,M,mt,mn_,tn,un,an,ta
def cipria(mt):   # dove il bianco tiene e dove e' caduto
    n=rm_(26,871)+.95*rm_(11,872)+.60*rm_(5,873);via=np.max([a*np.exp(-(((XX-x)/rx)**2+((YY-y)/ry)**2)) for x,y,rx,ry,a in((708,634,30,46,.92),(480,430,40,46,.75),(560,744,60,36,.9),(690,330,60,34,.85),(498,606,30,40,.7),(600,630,40,30,.6),(750,500,26,60,.8),(560,320,34,20,.5))],0);k=.62-via*1.25+n*.34;g_,i_=squame(9,890,1,1,.8);return np.clip(sm(-.12,.12,k+(i_-.5)*.46),0,1)*mt,n
def testa_z():
    H0,M,mt,mn_,tn,un,an,ta=scolpita();cip,n=cipria(mt);cn=np.maximum(cip,0)*(1-an*sm(.02,.10,ta));gu=mn_*sm(.33,.52,tn+rm_(12,888)*.02);cn=cn*(1-gu)
    g1,_=squame(30,874,1,1.25,.9);g2,_=squame(12,875,1,1,.7);cre=np.clip(sm(.20,.02,g1)*sm(0.,.8,rm_(34,876))+sm(.20,.04,g2)*sm(.55,1.1,np.exp(-((cip-.5)/.42)**2)+.5*rm_(18,877)),0,1)*cn   # la cipria si crepa in placche
    g3,i3=squame(8,878,1,1,.5);H=H0+cn*2.6-cre*2.2+(sfoca(g3,1)-1)*1.0*(1-cn)*(1-an)+rm_(4,879)*.35
    V=np.zeros((N,N),np.float32)   # il rosso che sale: si dirama sotto la pelle, dal naso verso gli occhi e le tempie
    for P,w in(([(588,566),(560,556),(534,560),(506,548),(478,556)],5),([(534,560),(520,578),(500,588)],3.4),([(596,520),(580,500),(576,470),(584,440),(576,410)],4.2),([(624,566),(650,556),(676,560),(706,546),(734,552)],4.6),([(676,560),(690,576),(712,584)],3.2),([(616,516),(630,496),(634,466),(626,436)],3.8),([(506,548),(486,532),(466,530)],2.8),([(706,546),(728,530),(748,524)],2.8)):s_,d,t,z=lin(P,18);V[s_]=np.maximum(V[s_],np.exp(-(d/(w*(1-.72*t)))**2)*(1-.6*t));H[s_]+=2.6*np.exp(-(d/(w*1.4))**2)*(1-.6*t)
    n1=rm_(30,881)+.5*rm_(11,882);p=fondi(PEV,LV,np.clip(.30+.35*n1+.5*qq(508,644,30,50)+.12*qq(704,644,30,50),0,.85));p=fondi(p,GU,np.clip(.6*qq(604,586,40,24),0,.6));p=fondi(p,PO,cn*.94)
    ro=np.clip(sum(np.exp(-(((XX-x)/40)**2+((YY-y)/30)**2)**2) for x,y in((496,578),(718,576)))*(.8+.3*n),0,1);p=fondi(p,('#d88a7c','#8c4244','#2c1020'),ro*cn*.62)   # belletto a tondi, fuori moda da cent'anni
    ov=np.clip(sum(np.exp(-(((XX-x)*.98)/58)**2-((YY-y)/26)**2) for x,y in((520,452),(694,446)))*1.1+.35*sum(np.exp(-((XX-x)/46)**2-((YY-y)/12)**2) for x,y in((524,512),(688,506))),0,1);p=fondi(p,('#8a6a94','#46284e','#170a1e'),np.clip(ov*(.82+.22*rm_(8,883)),0,.88))   # ombretto sbavato
    p=fondi(p,('#c84450','#7c1a2c','#24070f'),np.clip(V*(.50+.4*(1-cn)),0,.80));lb=masc(cr([(590,706),(602,696),(617,690),(631,695),(645,690),(660,697),(674,709),(658,717),(632,722),(606,717)],True));p=fondi(p,('#c43a4c','#701426','#20060f'),sfoca(lb,.8)*(.88+.1*rm_(5,884)))
    # le antenne e la proboscide: chitina nera a bande chiare; dentro la proboscide si vede salire il rosso
    p=fondi(p,CHN,np.clip(an*sm(.02,.12,ta),0,1));p=fondi(p,CHN,gu);ba=np.max([np.exp(-((tn-a)/.016)**4) for a in(.655,.80,.925)],0)*gu;p=fondi(p,BI,ba*.92);nu=np.exp(-((un-.06)/.34)**2)*sm(.38,.56,tn)*mn_;p=fondi(p,('#ff6a5c','#b01c30','#3c0814'),np.clip(nu*(1-ba)*.95,0,1));p=fondi(p,('#b84a50','#6c1c2c','#220812'),np.clip(np.exp(-(un/.6)**2)*sm(.10,.34,tn)*(1-sm(.36,.5,tn))*mn_*.50,0,.5))
    q_=mn_*sm(.26,.40,tn);omb=np.clip(sfoca(np.pad(q_,((15,0),(9,0)),mode='edge')[:N,:N],6)*1.3-q_*1.3,0,1)*mt   # l'ombra della proboscide sulla guancia
    cav=np.clip(sfoca(H0,7)-H0,0,30);C=rendi(H,M,p,base=.37,forza=.60,bagno=.26+.5*gu,luc=30,scuro=cav*.012+.10*sm(330,290,YY)*mt+omb*.26,seme=885,viola=.13);C=china(C,H0,M*(1-an*sm(.05,.15,ta)))
    C=1-(1-C)*(1-(nu*(1-ba)*(.22+.18*np.sin(tn*60)))[...,None]*esa('#ff5a48'));ck=(cre*.72)[...,None];C=C*(1-ck)+esa('#2a1824')*ck
    base_=np.maximum(mt,mn_);s=ombra(M*(YY>250),8,16,13,.62)+contorno(base_,6.2,886)+immagine(C,np.maximum(base_,M*(YY>300)),1)
    s+=''.join(occhio_z(i) for i in(0,1))
    for (P_,*_x),w in zip(RUZ,(3.4,2.6,3.6,3.6,5.,4.4,3.6,3.6,3.4)):s+=brush(P_,w,.45,.5,j=.12,mn=.02)
    Q=cr(NAS,False,20)   # gli orli del naso che si allunga
    for l,t0,t1 in((1,.300,.66),(-1,.315,.60)):
        E_=[]
        for t in np.linspace(t0,t1,12):x,y=at(Q,t);x1,y1=at(Q,t+.01);d=math.hypot(x1-x,y1-y);h=w_na(t)/2*.98;E_.append((x-(y1-y)/d*h*l,y+(x1-x)/d*h*l))
        s+=brush(E_,5.2,.35,.10,j=.10,mn=.02)
    s+=brush(BOZ,6.4,.20,.24,j=.12,mn=.02)+brush([(BOZ[-1][0]-2,BOZ[-1][1]),(690,720),(692,734)],3,.2,.8,'#6a1424',.75)+brush([(608,725),(632,730),(656,724)],3,.5,.5,mn=.02)
    R=random.Random(17)
    for k in range(12):x=592+k*7.4;y=float(np.interp(x,[p_[0] for p_ in BOZ],[p_[1] for p_ in BOZ]));s+=brush([(x,y-R.uniform(3,7)),(x+(x-630)*.03,y-R.uniform(12,19))],1.6,.3,.7,'#3a1420',.55)+(brush([(x,y+3),(x+(x-630)*.02,y+R.uniform(9,14))],1.4,.3,.7,'#2a0810',.6) if 1<k<11 else '')   # rughette da chi ha succhiato tutta la vita
    for l in(-1,1):s+=shape([(604+l*x,y) for x,y in((15,596),(19,589),(27,586),(33,589),(30,594),(22,597))],'#0e0510')+brush([(604+l*x,y) for x,y in((38,566),(43,580),(38,594),(30,599))],3.8,.4,.4,mn=.02)
    s+=''.join(brush([(x+l*a,y+b) for a,b in P],w,.10,.75,j=.05,mn=.02) for l,x,y,w,P in((-1,560,424,8.5,[(0,0),(26,-22),(62,-34),(104,-20),(128,4)]),(1,652,418,8.5,[(0,4),(24,-24),(60,-44),(104,-38),(134,-10)])))   # sopracciglia disegnate, una piu' su dell'altra
    x,y=668,652;s+=f'<ellipse cx="{x+1.5}" cy="{y+2.5}" rx="8" ry="6.4" fill="#0c0514" opacity=".5" filter="url(#b1)"/>'+''.join(brush([(x+a*4,y+b*3),(x+a*9,y+b*5-2),(x+a*12,y+b*8)],2,.1,.6) for a,b in((-1,-1),(-1.05,.1),(-.9,1),(1,-1),(1.05,.1),(.9,1)))+f'<ellipse cx="{x}" cy="{y}" rx="6.6" ry="5.6" fill="{INK}"/><ellipse cx="{x-1}" cy="{y-1}" rx="4.4" ry="3.6" fill="#5a2030"/><ellipse cx="{x-2.2}" cy="{y-2.4}" rx="1.6" ry="1.1" fill="#f0c8c0" opacity=".9"/>'   # il neo e' una zecca
    for A,B,n_,w in(([(452,520),(470,588),(498,648)],[(474,520),(490,582),(514,636)],13,3),([(764,520),(744,588),(716,650)],[(744,520),(726,584),(702,638)],13,3),([(530,712),(562,758),(596,782)],[(546,704),(574,742),(602,766)],11,2.8)):s+=hatch(A,B,n_,w,.07,lo=.35,hi=.95)
    s+=acconciatura()
    a_=an*sm(338,322,YY);s+=ombra(a_,4,8,5,.6)+contorno(a_*sm(330,316,YY),3.4,887)+immagine(C,a_)   # le antenne passano davanti ai capelli, ma nascono dalla fronte
    for i,P in enumerate(ANZ):   # piume: filamenti lunghi in mezzo, corti in punta; qualcuno s'e' perso
        Q=cr(P,False,20);n_=44;su,gi='',''
        for k in range(n_):
            t=.16+.83*k/(n_-1);x,y=at(Q,min(.995,t));x1,y1=at(Q,min(.985,t)-.015);g0=math.atan2(y-y1,x-x1);L=(66*math.sin(math.pi*min(1,(t-.08)/.98))**.62+6)*R.uniform(.86,1.1)
            for q in(-1,1):
                if R.random()<.10:continue
                a=g0+q*(1.02-.35*t)+R.uniform(-.10,.10);c=-q*R.uniform(.35,.62);l=L*(.92 if q==(1 if i else -1) else 1);F=[(x,y),(x+math.cos(a)*l*.5,y+math.sin(a)*l*.5),(x+math.cos(a+c)*l,y+math.sin(a+c)*l)];gi+=brush([(u+1.6,v+2.2) for u,v in F],3.4,.05,.85,INK,.8);su+=brush(F,2.3,.05,.85,R.choice(('#3a2a40','#3a2a40','#8a7690','#b8a4ac')))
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
    es=np.hypot((XX-352)/(hw(np.float32(SUP))*.97),(YY-SUP)/12.5);k=sm(1.02,.96,es);u=(XX-352)/64;C=rampa(('#ff8c7c','#c02a3a','#4a0a18'),np.clip(.52-.35*u+.5*np.exp(-((es-.93)/.05)**2),0,1));on=np.exp(-((np.hypot((XX-355)/12,(YY-SUP)/3.6)-1.2)/.22)**2)*.7;C=1-(1-C)*(1-on[...,None]*esa('#ffb0a0'));return s+immagine(C,k)+tinta_(INK,.6*np.exp(-((es-1)*12/1.6)**2)*(YY<SUP))
def coppa_davanti():
    g=coppa_();u=(XX-352)/np.maximum(hw(YY),3);nz=np.sqrt(np.clip(1-u*u,0,1));es=np.hypot((XX-352)/(hw(np.float32(SUP))*.97),(YY-SUP)/12.5);li=g*np.maximum((YY>SUP)*(es>1),0);l=.24+.40*np.clip(-u*.6+.35,0,1)+.34*np.exp(-((YY-884)/14)**2-((XX-368)/22)**2);C=rampa(GR,np.clip(l,0,1));s=immagine(C,li*.90)+tinta_('#ff7a6a',li*.30*np.exp(-((u-.62)/.18)**2)*sm(840,870,YY))
    s+=tinta_('#141018',g*.62*sm(.80,1.,np.abs(u))**2)+tinta_(INK,np.clip(sfoca(g,1.6)*(1-g)*3.4,0,1)*(YY>793))+tinta_('#f4fff4',g*np.clip(.85*np.exp(-((u+.64)/.075)**2)*sm(806,818,YY)*sm(884,850,YY)*(1-.9*np.exp(-((YY-842)/3)**2))+.45*np.exp(-((u+.44)/.03)**2)*sm(812,820,YY)*sm(862,840,YY)+.40*np.exp(-((u-.80)/.04)**2)*sm(806,830,YY)*sm(890,862,YY),0,1))
    e=np.hypot((XX-352)/66,(YY-792)/15);sb=sm(9,4,np.hypot((XX-396),(YY-801)*1.2)+rm_(4,951)*2);s+=tinta_(INK,np.clip(np.exp(-((e-1)*15/1.9)**2)*(YY>=792)*(1-sb),0,1))+tinta_('#e8f4ec',np.exp(-((e-.93)*15/1.1)**2)*(YY>=792)*.75*(1-sb))   # l'orlo, e dov'e' sbeccato
    s+=brush([(386,803),(391,810),(398,808),(405,798)],3,.2,.2)+brush([(394,809),(391,824),(396,838),(390,852)],1.8,.1,.8,'#f0fff4',.8)+brush([(395,810),(392.5,825),(397.5,839)],1.4,.1,.8,INK,.8)
    # gambo con il nodo, e il piede
    P=masc(cr([(346,902),(347,924),(340,936),(341,948),(347,956),(348,990),(344,1008),(312,1018),(304,1024),(352,1034),(400,1024),(392,1018),(360,1008),(356,990),(357,956),(363,948),(364,936),(357,924),(358,902)],True,8));hp=gonfia(P,14,400,3);C=rendi(hp,P,('#e4f0e0','#7c8c86','#1a1a26'),base=.30,forza=.62,bagno=1.,luc=18,seme=952,verde=.3);return s+ombra(P,4,8,6,.5)+contorno(P,3.6,953)+immagine(C,P*.92)
# ═══ LA MANO: dita da zanzara tigre, nere a bande bianche; il mignolo su, per educazione
DIZ=[([(256,986),(266,950),(284,924),(312,911),(342,907),(368,911),(390,922)],30),([(274,1004),(290,972),(312,948),(342,939),(374,940),(400,946),(422,958)],31),([(286,1032),(306,1002),(330,982),(360,975),(390,977),(414,984),(434,998)],29),([(290,1064),(322,1076),(356,1083),(394,1076),(430,1054),(456,1024),(472,988)],24)]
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
    for r1,sd,k in(((98,991,1.),(78,997,1.05)) if dietro else ((104,1003,.92),(80,1009,1.))):
        dx,dy=XX-cx,(YY-cy)*(1.05 if dietro else 1.5);r=np.hypot(dx,dy);a=np.arctan2(dy,dx);f=a*5.5*k+rm_(34,sd)*.35;P=np.cos(f*2);orl=r1*(1+.07*P+.04*np.abs(np.sin(a*24)))+rm_(16,sd+1)*3
        m=np.clip(orl-r+.5,0,1);m=m*np.clip(4-dy+.5,0,1) if dietro else m*np.clip(YY-cy-9*np.sqrt(np.clip(1-(dx/40)**2,0,1))+2.2*P*(np.abs(dx)>26)+.5,0,1)
        H=10*P*sm(16,r1*.8,r)+20*np.sqrt(np.clip(1-(r/r1)**2,0,1))+rm_(3,sd+3)*.3;h=np.zeros((N,N),np.float32)
        for q in(.46,.64,.80):K=r1*q;w=np.mod(a*K/11.,1)-.5;h=np.maximum(h,np.clip(3.4-np.hypot(w*11.,r-K-3*P)+.5,0,1))
        z=np.mod(a*24/math.pi,1)-.5;h=np.maximum(h,np.clip(2.4-np.hypot(z*r1*math.pi/24,r-orl+7)+.5,0,1));H-=h*3;p=fondi(('#d2c4a8','#8a7a6a','#281b28'),('#a08e74','#5c4c3e','#1c121c'),np.clip(.4+.5*rm_(24,sd+4)+.35*sm(.2,-.8,P),0,1));p=fondi(p,('#3a2a34','#180e1a','#07040a'),h*.92);s+=posa(rendi(H,m,p,base=.35,forza=.60,bagno=.05,cavo=.05,seme=sd+5,scuro=(.34*sm(56,22,r)+.10 if dietro else .10*sm(40,10,r))),m,4.2,sd+6,(4,8,7,.6))
    return s
def pizzo_d():return pizzo(1)
def pizzo_a():return pizzo(0)
PEZZI=[ali0,ali1,ali2,ali3,ali4,ragnatela,riccioli,collo,corpo,nastro,pollice,coppa_dietro,testa_z,coppa_davanti,pizzo_d,mano_z,pizzo_a]
ORDINE=[12,6,0,1,2,8,3,4,15,7,14,16,9,10,11,13,5]   # prima i pezzi lunghi: i quattro processi finiscono insieme
def fai(k):random.seed(1019+k);_n[0]=800000+k*1000;return PEZZI[k]()
if __name__=='__main__':
    from multiprocessing import Pool
    F=[int(q) for q in sys.argv[1:]];O=[k for k in ORDINE if not F or k in F]
    with Pool(4) as p:r=dict(zip(O,p.map(fai,O,1)))
    scrivi('zanzara',''.join(r[k] for k in sorted(r)))
