# La Sarta della Luna (Luna Storta): ogni notte taglia via uno spicchio di Luna e poi lo ricuce, per questo ci sono le fasi. Il campione e' lei: il viso e' fatto di spicchi cuciti, e quello di stanotte e' ancora aperto
# e acceso, appeso in cima e tenuto da pochi punti. Il filo e' un suo capello: lo chignon e' il gomitolo. python3 sarta.py [pezzi] -> strati/sarta.svg
import sys
from crateria import *
import ilpalombaro as pb,capelvenere as K
from cosimo import scur,ga_
from palpebre import palp,ciglio
from eclissi import ombra,posa
random.seed(61);Q.seed(67)
INC=-4.;PV=(595,760);_c,_s=math.cos(math.radians(INC)),math.sin(math.radians(INC))
gir=lambda P:[(PV[0]+(x-PV[0])*_c-(y-PV[1])*_s,PV[1]+(x-PV[0])*_s+(y-PV[1])*_c) for x,y in P]   # dalla testa dritta al foglio
rig=lambda P:[(PV[0]+(x-PV[0])*_c+(y-PV[1])*_s,PV[1]-(x-PV[0])*_s+(y-PV[1])*_c) for x,y in P]
gira=lambda s:f'<g transform="rotate({INC} {PV[0]} {PV[1]})">{s}</g>'
PEL=('#d8d5c6','#8d8889','#2a2236');FILO=('#a59cb4','#3e3652','#0e0a18');GRIG=('#f2f0f6','#a9a5b8','#3c3850');CARNE=('#b06a68','#5a2838','#1a0a18');SCURO=('#5c5676','#1c1830','#060410');AVO=('#ece0b8','#a8906c','#3a2a32');ACC=('#f0f2f8','#8a8ea4','#1c1a30')
# ═══ GLI SPICCHI: meridiani da un polo all'altro, come sulla Luna
P0,P1=(694,226),(606,724);UC=.79;CUCI=(.16,.36)
RD=cr([P0,(746,264),(780,328),(792,404),(786,484),(764,560),(724,630),(668,694),P1]);RS=cr([P0,(652,208),(596,202),(530,208),(472,236),(430,286),(408,350),(403,424),(412,500),(434,570),(472,636),(528,696),P1])
def arco(C,n=81):
    D=[0];o=[];j=0
    for a,b in zip(C,C[1:]):D.append(D[-1]+math.dist(a,b))
    for i in range(n):
        q=D[-1]*i/(n-1)
        while j<len(D)-2 and D[j+1]<q:j+=1
        k=(q-D[j])/max(1e-9,D[j+1]-D[j]);o.append((C[j][0]+(C[j+1][0]-C[j][0])*k,C[j][1]+(C[j+1][1]-C[j][1])*k))
    return o
AS,AD=arco(RS),arco(RD)
def mer(u):f=.5+.5*math.sin((u-.5)*math.pi);return [(a*(1-f)+c*f,b*(1-f)+d*f) for (a,b),(c,d) in zip(AS,AD)]
def apri(P,g=-10.,dx=8):a=math.radians(g);return [(P0[0]+dx+(x-P0[0])*math.cos(a)-(y-P0[1])*math.sin(a),P0[1]+(x-P0[0])*math.sin(a)+(y-P0[1])*math.cos(a)) for x,y in P]   # lo spicchio si apre come uno sportello, incernierato in cima
TAG=mer(UC);INT=apri(TAG);EST=apri([(x+(38*math.sin(math.pi*i/80)**.9)*c,y+(38*math.sin(math.pi*i/80)**.9)*s) for i,((x,y),(c,s)) in enumerate(zip(AD,[(math.cos(g),math.sin(g)) for g in np.linspace(-1.0,1.05,81)]))])
# ═══ LA LUCE: lo spicchio di stanotte. E' lungo, quindi illumina da tutta la sua lunghezza
LT=[((INT[i][0]+EST[i][0])/2,(INT[i][1]+EST[i][1])/2,w) for i,w in((12,.12),(24,.19),(34,.23),(44,.22),(56,.16),(68,.10))];LF=[(*gir([(x,y)])[0],w) for x,y,w in LT]
def cala(D,r0=40.,l=260.,e=1.2):return np.exp(-(np.maximum(0,D-r0)/l)**e)
def scalda(C,e,v):
    e=np.clip(e,0,1.7)[...,None];v=v[...,None];col=esa('#e0a860')*(1-v)+esa('#ffe6a4')*v;col=col*(1-np.clip(e-.75,0,.6))+esa('#fffae2')*np.clip(e-.75,0,.6);return 1-(1-C)*(1-np.clip(col*np.clip(e,0,1),0,1))
def rendi(H,m,p,base=.27,forza=.62,lampo=1.3,zl=80.,r0=40.,l=250.,bagno=.08,luc=20,cavo=.040,viola=.26,seme=1,copre=None,alb=.80,scuro=None,L=None):
    H=riempi(H,m);C=luci(H,p,base=base,forza=forza,cavo=cavo,seme=seme,viola=viola,bagno=bagno,luc=luc,scuro=scuro);nx,ny,nz=normali(sfoca(H,1.6));K_=0;v=0
    for x,y,w in L or LF:lx,ly=x-XX,y-YY;D=np.hypot(lx,ly);K_=K_+w*np.clip((nx*lx+ny*ly+nz*zl)/np.sqrt(D*D+zl*zl)+.02,0,1)*cala(D,r0,l);v=v+w*cala(D,20,190)
    K_=K_*lampo*(1-np.clip((sfoca(H,6)-H)*.05,0,.6))
    if copre is not None:K_=K_*(1-copre)
    A=rampa(p,np.zeros((N,N),np.float32)+alb);lm=A.max(-1,keepdims=True);A=(.30+.70*A/np.maximum(lm,.2))*(.22+.78*np.clip((lm-.18)/.50,0,1));C2=scalda(C,K_*1.2,v);return np.clip(C+(C2-C)*A,0,1)
_LM=None
def luna_m():
    global _LM
    if _LM is None:_LM=masc(gir(INT+EST[::-1]))
    return _LM
def alone(f=1.,lar=1.):   # l'aria attorno allo spicchio
    m=luna_m();a=np.zeros((N,N),np.float32)
    for s,k in((12,.34),(34,.46),(84,.62)):q=sfoca(m,s*lar);a=1-(1-a)*(1-np.clip(q*k*f,0,1))
    bo=np.clip(np.minimum(np.minimum(XX,N-1-XX),np.minimum(YY,N-1-YY))/60,0,1);v=np.clip(a*1.4,0,1)[...,None];return immagine(esa('#d89a58')*(1-v)+esa('#fff0c0')*v,np.where(a*bo>.004,a*bo,0))
# ═══ IL VISO: pietra lunare di un colore solo, un'eta' che ha smesso di contare. Gli spicchi piu' vecchi stanno lontani dalla luce
OC=((515,425),(671,425));X_=lambda a,v:a if v>0 else 1186-a
PIEG=[(q if v>0 else [(1186-x,y) for x,y in q],w,h,l*v) for q,w,h,l in(([(560,462),(534,475),(502,474),(476,461)],4.6,8,-5),([(557,538),(537,566),(525,602)],5.4,9,7),([(530,636),(524,656),(530,676)],3.8,5,4),([(456,424),(446,419),(438,411)],3.,4,-3),([(457,434),(447,435),(438,432)],2.8,4,-3)) for v in(1,-1)]+[([(500,320),(550,311),(602,316),(656,309),(694,318)],4.4,5,4),([(536,292),(566,288),(606,292)],3.4,3,3),([(577,376),(574,396)],3.8,6,-4),([(574,655),(593,652),(614,655)],4.,5,-4)]
CRA=((652,284,12,.78),(676,300,5,.8),(464,520,10,.9),(480,540,4.5,.9),(714,520,7,.95),(566,700,6,.7))
BOC=[(537,620),(558,614),(580,609),(593,612),(606,609),(628,613),(650,619)]
_f=None
def forma():
    global _f
    if _f is not None:return _f
    mt=masc(AS+AD[::-1]);H=np.where(mt>.02,gonfia(mt,140,2400),0).astype(np.float32);V=np.zeros((N,N),np.float32)
    for v,(x,y) in zip((1,-1),OC):
        X=lambda a:X_(a,v)
        bozza(V,X(508),374,66,14,20,-7*v,2.4);bozza(V,x,y-8,60,40,-54,0,2.4);bozza(V,x,y-3,47,31,38,0,2.6);bozza(V,X(474),498,54,30,5,-24*v,2.2);bozza(V,X(494),578,30,56,-13,17*v,2.1);bozza(V,X(446),344,18,48,-20);bozza(V,X(552),290,58,40,8);bozza(V,X(534),622,13,18,-9);bozza(V,X(520),668,20,22,9)
        bozza(V,X(572),528,12,11,20,0,2.4)
    Hq,mq,tq,uq=tubo_h([(593,352),(596,398),(590,444),(594,492),(592,536)],lambda t:float(np.interp(t,[0,.25,.45,.72,1],[56,27,33,34,38])),1.)
    V+=sfoca(np.where(mq>.01,np.clip(1-uq*uq,0,1)**1.2*np.interp(tq,[0,.12,.26,.46,.62,.85,1],[0,6,24,46,46,54,32]),0).astype(np.float32),2.2);bozza(V,592,531,17,16,44,0,2.4)
    bozza(V,593,692,34,22,26,0,2.3);bozza(V,593,650,34,9,-11);bozza(V,593,575,8,16,-6)
    for q,w,h in(([(541,614),(562,605),(581,600),(593,603),(605,600),(624,604),(646,613)],16,10),([(552,621),(572,626),(593,628),(614,626),(636,621)],19,16)):s,d,t,z=lin(q,30);V[s]+=h*np.exp(-(d/(w*.52))**2)*punta(t,.3,.3)
    G=np.zeros((N,N),np.float32)
    for q,w,h,l in PIEG:solco(G,q,w,h,l,.30,.45)
    V+=sfoca(G,2.4);solco(V,BOC,4.,18,0,.25,.25);H=H+V*sm(.3,1,sfoca(mt,5))
    for x,y,a,k in CRA:q=np.hypot((XX-x)/a,(YY-y)/(a*k));H+=-a*.55*np.clip(1-q**2.4,0,1)+a*.30*np.exp(-((q-1.14)/.20)**2)
    for j,u in enumerate(CUCI):   # le cuciture tirano la pelle: un solco, e ai lati i cuscinetti tra un punto e l'altro
        P=mer(u);s,d,t,z=lin(P[4:77],26,1,False);L_=440.;k=punta(t,.06,.05);H[s]+=(-9*np.exp(-(d/2.6)**2)+6.5*np.exp(-((d-8)/6.)**2)*(.62+.38*np.cos(t*L_/17.*2*np.pi)))*k
    s,d,t,z=lin(TAG,30,1,False);H[s]+=(7*np.exp(-((d-5)/5.)**2)-9*np.exp(-(d/3.)**2))*punta(t,.05,.05)
    mv=masc(AS+TAG[::-1]);_f=(riempi(H,mt)+(rm_(9,8012)*.05+rm_(3.2,8013)*.34)*mt,mv);return _f
def volto():
    H,m=forma();p=fondi(PEL,OLIVA,np.clip(.24+.05*rm_(120,8020),0,1))
    for x,y in OC:p=fondi(p,('#6e5a74','#2e2240','#0c0716'),np.clip(.74*ga_(x,y-20,52,20,1.3)+.42*ga_(x,y+22,42,13,1.2),0,.8))
    s0,s1=sfoca(masc(AS+mer(CUCI[0])[::-1]),1.2),sfoca(np.clip(masc(mer(CUCI[0])+mer(CUCI[1])[::-1]),0,1),1.2);p=fondi(p,('#8e8ca6','#4e4a68','#17132a'),np.clip(.62*s0+.30*s1,0,1))
    lb=np.zeros((N,N),np.float32)
    for P,w in(([(540,618),(562,607),(581,602),(593,606),(605,602),(624,606),(648,617)],15),([(548,620),(572,625),(593,627),(614,625),(638,620)],19)):s,d,t,z=lin(P,20);lb[s]=np.maximum(lb[s],np.clip(w*.5*punta(t,.35,.35)**.7-d+.6,0,1))
    p=fondi(p,('#8c5a66','#4a2838','#180a16'),sfoca(lb,.8)*np.clip(.90+.10*rm_(3,8024),0,1))
    sp=.50*s0+.24*s1
    bu=sp+.38*(ga_(515,400,58,18,1.3)+ga_(671,400,56,18,1.3))+.24*ga_(494,584,20,50)+.16*ga_(692,584,20,46)+.30*ga_(593,574,36,8)+.16*sm(290,226,YY)
    C=rendi(H,m,p,base=.34,forza=.62,seme=8029,bagno=0,scuro=-.10*sm(455,500,YY)-.07*(ga_(478,510,46,26)+ga_(706,510,46,26)+ga_(652,512,40,22)+ga_(536,512,40,22)),lampo=2.3,l=190,zl=125,L=LT,copre=np.clip(.45*(ga_(515,400,54,16,1.4)+ga_(671,400,50,15,1.4)),0,.8));C=C+(1-C)*(.16*ga_(591,452,7,50)+.08*ga_(552,300,60,24)+.10*ga_(470,492,30,12))[...,None]*esa('#e6e2ee');C=scur(C,bu,.80);return posa(C,m,7,8030,(8,12,12,.6))
def spessore(k=11):o=[(x+k*math.sin(math.pi*i/80)**.5+1.5*math.sin(i*1.9),y) for i,(x,y) in enumerate(TAG)];return o
def cavita():   # dentro non c'e' niente: buio, le costole della buccia e il retro dei punti
    m=masc(TAG+AD[::-1]);H=-gonfia(m,40,700)+rm_(14,8100)*1.2;p=fondi(('#4a3040','#22121e','#08040c'),CARNE,.35);C=rendi(H,m,p,base=.16,forza=.40,cavo=0,seme=8101,L=LT,lampo=.50,l=120,zl=50);bo=np.clip(1-sfoca(m,5)*1.0,0,1);C=scur(C,.75*sm(.30,.02,1-sfoca(m,9))+.6*sm(270,230,YY),.9)
    s=posa(C,m,8,8102,(8,12,12,.55))
    for u,w in((.855,2.6),(.92,2.2)):s+=brush(mer(u)[8:74:6],w,.3,.3,'#6a3a48',.8)
    q=spessore();mk=masc(TAG+q[::-1]);H=gonfia(mk,7,120,3)+rm_(2.6,8103)*1.4+rm_(6,8104)*1.2;C=rendi(H,mk,fondi(CARNE,PEL,np.clip(.35+.4*rm_(4,8105),0,.8)),base=.26,forza=.5,seme=8106,L=LT,lampo=1.6,l=170,zl=60);return s+contorno(mk,3.4,8107)+immagine(C,mk,1)
def segni():
    R=random.Random(7);s=''
    for (q,w,h,l),k in zip(PIEG,(.72,.72,.86,.86,.7,.7,.7,.7,.62,.62,.66,.5,.8,.66)):s+=brush(q,w*k,.35,.55,INK,.86)
    for v in(1,-1):
        X=lambda a:X_(a,v);s+=shape([(X(584),541),(X(576),536),(X(569),539),(X(573),546),(X(582),546)],'#0c050c')+brush([(X(563),518),(X(557),529),(X(561),540),(X(570),546)],4.2,.2,.35)+brush([(X(590),565),(X(589),578)],2.,.1,.7,INK,.6)
        for j in range(11):t=j/10;x,y=476+30*t,548+62*t;l=22*(.55+.7*math.sin(math.pi*t))*R.uniform(.8,1.15);s+=brush([(X(x),y),(X(x+l*.5),y+l*.30),(X(x+l),y+l*.44)],2.7,.05,.85,INK,.76)   # sotto gli zigomi
    s+=brush([(576,542),(584,552),(593,556),(602,552),(610,542)],3.8,.3,.3)+brush([(604,394),(606,424),(603,452),(609,484)],3.2,.6,.25,INK,.7)
    s+=brush(BOC,5.2,.12,.12,INK,.97)+brush([(538,619),(532,623),(529,629)],3.2,.05,.7)+brush([(649,618),(655,622),(657,628)],3.2,.05,.7)+brush([(574,642),(593,644),(612,642)],3.,.3,.3,INK,.7)
    for x in(553,566,578,590,604,617,630):y=float(np.interp(x,*zip(*BOC)));e=(x-593)*.09;s+=brush([(x,y-2),(x+e*.5,y-7),(x+e*.9,y-R.uniform(13,19))],1.8,.05,.85,INK,.7)+brush([(x,y+3),(x+e*.4,y+8),(x+e*.8,y+R.uniform(11,15))],1.6,.05,.85,INK,.65)   # le labbra di chi tiene gli spilli in bocca da sempre
    for x,y,a,k in CRA:s+=brush([(x+a*math.cos(g),y+a*k*math.sin(g)) for g in np.linspace(-3.4,.2,10)],2.2,.3,.3,INK,.8)
    for v,(x,y) in zip((1,-1),OC):
        s+=brush([(x-47*v,y-16),(x-18*v,y-29),(x+16*v,y-28),(x+45*v,y-6)],3.2,.3,.5,INK,.85)+brush([(x-38*v,y-36),(x-8*v,y-45),(x+24*v,y-39)],2.2,.4,.6,INK,.6)
        E_=[(X_(560,v),362),(X_(532,v),353),(X_(500,v),353),(X_(466,v),371)];B=cr(E_,False)
        for j in range(120):   # sopracciglia rade, grigie e rosse
            t=(j+.3)/120;a=at(B,min(.97,t));a1=at(B,min(1,t+.03));l=R.uniform(10,17)*(1-.35*t);g=math.atan2(a1[1]-a[1],a1[0]-a[0])+(.55*(1-t)+R.uniform(-.14,.14))*v;o=(a[0],a[1]+R.uniform(-3.6,3.6)*(1-.7*t));s+=brush([o,(o[0]+l*.5*math.cos(g),o[1]+l*.5*math.sin(g)),(o[0]+l*math.cos(g-.1*v),o[1]+l*math.sin(g-.1*v))],R.uniform(1.1,1.7),.15,.85,R.choice((INK,INK,'#3a3048','#a8a0b0')),.9)
    return s
def occhio(i):
    x,y=OC[i];v=1-2*i;A=[(x+a*v,y+b) for a,b in((-46,5),(-32,-5),(-8,-9.5),(20,-7),(45,9),(28,16),(1,19),(-28,14))];A=palp(A);D=cr(A,True,8);m=masc(D);ix,iy=x+5,y+1;d=np.hypot((XX-ix)*1.02,YY-iy);r=np.hypot((XX-x)/56,(YY-y-1)/46);ri=19.5;an=np.arctan2(YY-iy,XX-ix);H=np.sqrt(np.clip(1-r*r,0,1))*46+rm_(6,8200)*.7;cu=(XX-x)*v
    p=fondi(('#ebe4d6','#aaa0a4','#40304c'),('#c8685c','#84302e','#2a0a18'),np.clip(sm(28,60,d)*.62+.2*rm_(9,8202),0,1));ra=.5+.5*np.sin(an*23+2*np.sin(an*5+i)+rm_(3,8203+i));q=np.clip(d/ri,0,1);pi=fondi(('#e8ecf2','#8e9cb4','#2a3048'),('#f4e6b4','#b49a68','#3c2c34'),np.clip(sm(.62,.36,q)*.9,0,1));pi=fondi(pi,('#3a4058','#181a2c','#06060e'),np.clip(.55*ra*sm(.35,.7,q)+sm(.80,.98,q),0,1));pi=fondi(pi,('#08060c',)*3,sm(8.6,7.4,d));p=fondi(p,pi,sm(ri+1,ri-1,d))
    C=rendi(H,m,p,base=.44,forza=.42,cavo=0,seme=8206+i,bagno=.12,luc=30,L=LT,lampo=.7,l=170);C=C*(1-np.clip(sfoca(np.roll(1-m,11,0),7)*1.02,0,.78))[...,None];s=immagine(C,m);R=random.Random(9+i);w=''
    for k in range(11):h=(k+R.uniform(0,1.))*.571;z=R.uniform(-.24,.24);n_=R.uniform(5,13);w+=brush([(x+math.cos(h)*54,y+math.sin(h)*27),(ix+math.cos(h+z)*(ri+n_+13),iy+math.sin(h+z)*(ri+n_+5)),(ix+math.cos(h-z)*(ri+n_+4),iy+math.sin(h-z)*(ri+n_+1))],R.uniform(1.5,2.4),.02,.8,'#a02a24',.8)
    G=np.linspace(-1.15,1.15,12);sp=[(ix+3+9.6*math.cos(g),iy-1+9.6*math.sin(g)) for g in G]+[(ix+.2+8.4*math.cos(g),iy-1+9.*math.sin(g)*.98) for g in G[::-1]];s+=clip(D,w+f'<path d="{path(sp)}" fill="#fff8dc"/><ellipse cx="{ix-7}" cy="{iy-7}" rx="2.600" ry="2.100" fill="#eceeff" opacity=".85"/>')   # nell'occhio, lo spicchio
    P=A[:5];s+=brush(P,8.2,.14,.16)+brush([(x-41*v,y+1),(x-50*v,y+2),(x-57*v,y-1)],3.6,.1,.75)+brush(A[4:]+[A[0]],5.4,.15,.15)+brush([(a+1,b+5) for a,b in A[4:]+[A[0]]],3.4,.25,.25,'#c89080',.85);L=cr(P,False)
    for j in range(12):t=(j+.3)/12.2;a=at(L,t);k=(t-.42)*v;g=ciglio(-math.pi/2+k*1.7);l=5+6*(1-t)**1.2+R.uniform(-1.5,1.5);s+=brush([(a[0],a[1]),(a[0]+l*.55*math.cos(g),a[1]+l*.55*math.sin(g)),(a[0]+l*math.cos(g+.5*(1 if k>0 else -1)),a[1]+l*math.sin(g+.5*(1 if k>0 else -1)))],2.8,.02,.85,INK,.92)
    L=cr(A[4:]+[A[0]],False)
    for j in range(8):t=(j+.8)/8.6;a=at(L,t);g=math.pi/2+(t-.5)*1.3*v;l=R.uniform(5,9);s+=brush([a,(a[0]+l*.5*math.cos(g),a[1]+l*.5*math.sin(g)),(a[0]+l*math.cos(g+.3*v),a[1]+l*math.sin(g+.3*v))],2.,.02,.85,INK,.8)
    return s
# ═══ I PUNTI
def filo(P,w=4.2,luce=.5,omb=True):   # un filo di capelli: inchiostro, colore, e il riflesso
    c=lambda a,b:'#'+''.join(f'{int(round((x*(1-luce)+y*luce)*255)):02x}' for x,y in zip(esa(a),esa(b)));return (brush([(x+2,y+3.4) for x,y in P],w+1.4,.04,.04,'#0c0514',.45,j=.03) if omb else '')+brush(P,w+2.4,.03,.03,INK,.97,j=.04,mn=.5)+brush(P,w,.03,.03,c('#2c2238','#e2b26a'),1,j=.04,mn=.5)+brush([(x-w*.16,y-w*.18) for x,y in P],w*.30,.12,.12,c('#a298b6','#fff2cc'),.9,j=.05)
def buco(x,y,r=2.7):return f'<ellipse cx="{x:.1f}" cy="{y:.1f}" rx="{r+1.5:.1f}" ry="{r+1.2:.1f}" fill="#5a2a38" opacity=".55"/><ellipse cx="{x:.1f}" cy="{y:.1f}" rx="{r:.1f}" ry="{r*.85:.1f}" fill="#0a0410"/>'
def punti():
    R=random.Random(21);s=''
    for j,u in enumerate(CUCI):
        P=mer(u);k=[i for i in range(5,77) if P[i][1]<409];h=[i for i in range(5,77) if P[i][1]>445];s+=brush(P[5:76:3],3.,.1,.1,INK,.95) if j==0 else brush(P[k[0]:k[-1]:3],3.,.1,.3,INK,.95)+brush(P[h[0]:h[-1]:3],3.,.3,.1,INK,.95);D=[0]
        for a,b in zip(P,P[1:]):D.append(D[-1]+math.dist(a,b))
        x=62.
        while x<D[-1]-(74 if j==0 else 30):
            i=int(np.searchsorted(D,x));a,b=P[i-1],P[min(80,i+1)];g=math.atan2(b[1]-a[1],b[0]-a[0])+math.pi/2+R.uniform(-.16,.16)+.30;c=P[i];x+=R.uniform(18.5,23.5)
            if j==1 and abs(c[1]-424)<27:continue   # sull'occhio non si cuce
            l=R.uniform(8,10.5)*min(1,(D[-1]-x)/90+.35);A,B=(c[0]-l*math.cos(g),c[1]-l*math.sin(g)),(c[0]+l*math.cos(g),c[1]+l*math.sin(g));s+=buco(*A,2.1)+buco(*B,2.1)+filo([A,(c[0]+R.uniform(-.6,.6),c[1]-1.6),B],3.1,.10+.18*j)
    return s
def laccio():   # i primi punti tirati, gli altri ancora larghi: l'ultimo filo va all'ago
    s='';R=random.Random(5);T_=(17,23,29,35,41,47)
    fa=lambda i:(TAG[i][0]-9,TAG[i][1]);sp=lambda i:(INT[i][0]+9,INT[i][1]+1)
    for i in(53,59,65,70):s+=buco(*fa(i))+f'<ellipse cx="{sp(i)[0]-2:.1f}" cy="{sp(i)[1]:.1f}" rx="2.6" ry="2.3" fill="#6a3c1c"/>'
    for k,i in enumerate(T_):
        a,b=fa(i),sp(i+2)
        if k:q=sp(T_[k-1]+2);z=6+2.5*k;s+=brush([(TAG[i][0]+6,TAG[i][1]+2),((a[0]+q[0])/2+4,(a[1]+q[1])/2+z*.4),(INT[T_[k-1]+2][0]-3,INT[T_[k-1]+2][1]+3)],3.6,.05,.05,'#5a4a58',.95)   # il ritorno, dietro
    for k,i in enumerate(T_):a,b=fa(i),sp(i+2);z=1.5+2.6*k;s+=buco(*a)+f'<ellipse cx="{b[0]:.1f}" cy="{b[1]:.1f}" rx="2.8" ry="2.4" fill="#6a3c1c"/>'+filo([a,((a[0]+b[0])/2,(a[1]+b[1])/2+z),b],3.9,.55)
    a=sp(T_[-1]+8);c=rig([CRUNA])[0];s+=f'<ellipse cx="{a[0]:.1f}" cy="{a[1]:.1f}" rx="2.8" ry="2.4" fill="#6a3c1c"/>'
    return s
def ultimo():   # dallo spicchio all'ago, sul foglio
    a=gir([(INT[55][0]+9,INT[55][1]+1)])[0];return filo([a,(a[0]-16,a[1]+40),(a[0]-8,a[1]+92),(CRUNA[0]-14,CRUNA[1]-30),CRUNA],3.6,.5)
def spicchio():   # il punto piu' chiaro del disegno
    m=masc(INT+EST[::-1]);R=random.Random(3);H=gonfia(m,34,900,3)+rm_(5,8300)*.45+rm_(2.4,8303)*.3
    for k in range(46):
        i=R.randint(8,72);f=R.uniform(.16,.86);a=(R.uniform(8,14) if k<7 else R.uniform(2.2,5.5))*(.45+.55*math.sin(math.pi*i/80));x=INT[i][0]*(1-f)+EST[i][0]*f;y=INT[i][1]*(1-f)+EST[i][1]*f;q=np.hypot((XX-x)/(a*.86),(YY-y)/a);H+=-a*.50*np.clip(1-q**2.4,0,1)+a*.30*np.exp(-((q-1.14)/.20)**2)
    ma=np.clip(sm(-.1,1.0,rm_(22,8301)+.35*rm_(6,8304)),0,1);z=np.clip(sfoca(m,10)*1.3-.30,0,1);nx,ny,nz=normali(H);C=esa('#e8a858')*(1-z[...,None])+esa('#fffaea')*z[...,None];C=C*(1-ma[...,None]*(1-esa('#e2d8c6')))*(np.clip(1.+.50*(nx*-.5+ny*-.62),.66,1.10))[...,None]
    s=contorno(m,3.4,8302)+immagine(np.clip(C,0,1),m);s+=brush([(x+2.2,y) for x,y in INT[6:76:5]],4.4,.2,.2,'#c8843c',.75)+brush([(x+5.5,y) for x,y in INT[10:72:5]],1.6,.2,.2,'#fffdf0',.9)
    return s
# ═══ I CAPELLI: tutti tirati su, verso il gomitolo
HL=[(384,470),(402,424),(424,392),(430,350),(438,312),(460,274),(494,242),(530,231),(562,243),(588,266),(614,244),(650,228),(698,232),(744,262)]   # l'attaccatura dei capelli
def orecchio():
    m=masc(cr([(430,404),(408,394),(388,400),(378,424),(382,456),(391,482),(401,501),(414,505),(432,492)],True,8));H=gonfia(m,20,400,3);solco(H,[(418,414),(403,408),(392,422),(394,450),(402,472)],4,7,-5,.2,.3);bozza(H,404,450,9,20,-9);solco(H,[(412,470),(402,480),(404,490)],3,4,0,.3,.4);p=fondi(PEL,CARNE,.16+.06*rm_(20,8390));C=scur(rendi(H+rm_(5,8391)*.3,m,p,base=.30,forza=.6,seme=8392,L=LT,lampo=.7),.24+.3*ga_(404,448,10,22),.8)
    return posa(C,m,6,8393,None)+brush([(418,414),(403,408),(392,422),(394,450),(402,472)],3.,.3,.5,INK,.85)+brush([(416,436),(407,444),(406,460),(413,470)],2.8,.4,.5,INK,.8)+bottone(403,505,8396,10.)
class Fili(K.Chioma):
    def dipingi(s,seme,w=5.4):
        H,M=np.where(s.M>.4,s.H,0),np.clip(sfoca(s.M,.6)*1.5-.20,0,1);H=np.where(H<-900,0,H);H=np.where(s.M>.4,sfoca(K.riempi(H,s.M,3),.8),0);s.F,s.G,s.K,s.Lu,s.Bu,s.To=(sfoca(q,.8) for q in(s.F,s.G,s.K,s.Lu,s.Bu,s.To));Hr=K.riempi(H,s.M,3);cav=np.clip((sfoca(Hr,10)-H)/24,0,1)
        fd=masc(cr(HL,False)+[(800,262),(800,0),(300,0),(300,470)]);fa=np.clip(sfoca(fd,11)*1.0+.13*s.G+.08*s.F,0,1);fa=sm(.46,1.0,fa);M=M*fa;s.Lu=s.Lu*fa;s.Bu=s.Bu+.30*(1-sfoca(fd,20))*2*(YY<440);p=fondi(FILO,('#5a5070','#241d34','#0a0712'),np.clip(.30-.12*s.G-.08*s.F+.22*s.To+.30*cav+s.Bu,0,1));p=fondi(p,GRIG,np.clip(sm(.8,1.6,s.G+.5*s.To)*.75,0,.8));p=fondi(p,('#f4f0f8','#a39cb6','#403854'),np.clip(s.Lu*(.72+.30*s.F)*(1-.45*cav),0,1));p=fondi(p,('#fdfbff','#c4bed0','#504862'),np.clip(s.Ch*.75*(1-.6*cav),0,1));p=fondi(p,('#241c34','#100c1a','#06040c'),np.clip(s.Sc*.85,0,1))
        e=np.zeros((N,N),np.float32)
        for d,ax in((1,0),(1,1),(-1,0),(-1,1)):e=np.maximum(e,(np.roll(s.I,d,ax)!=s.I)*(np.roll(s.I,d,ax)>=0)*(s.H>-900)*(.45+.55*sm(.5,2.4,np.abs(np.roll(s.H0,d,ax)-s.H0))))
        p=fondi(p,('#0c0510',)*3,np.clip(sfoca(e,1.1)*2.3-.10,0,1)*(s.M>.4));C=rendi(H,M,p,base=.36,forza=.54,bagno=.16,luc=22,cavo=.012,zl=60,lampo=1.5,l=230,seme=seme,scuro=.09*cav,L=LT);return ombra(M,2,7,8,.42)+contorno_(np.clip(sfoca(s.MP,.6)*1.5-.20,0,1),w,seme,1-sm(.5,.9,sfoca(masc(AS+TAG[::-1]),4)))+immagine(C,M)+s.fini
def contorno_(m,w,seme,dove):k=sfoca(m,w*.8);k=k+.35*(np.pad(k,((2,0),(2,0)),mode='edge')[:N,:N]-k);v=np.clip(.13+.04*rumore((N,N),26,seme),.05,.25);return immagine(np.zeros((N,N,3),np.float32)+esa(INK),np.clip((k-v)*9,0,1)*dove)
def ciocca(C,P,W,n,seme,z0):
    R=random.Random(seme);A=K.Riga(P,W);S=np.linspace(0,1,2*len(P)+1)
    for j in sorted(range(n),key=lambda j:-abs(j-(n-1)/2)+R.uniform(-1.2,1.2)):
        o=(j-(n-1)/2)/max(1,(n-1)/2);f=R.uniform(0,6.28);a0=R.uniform(0,.07);of=lambda q:o*.66+.06*math.sin(q*4+f);Q_=[A.p(a0+(1-a0)*q,of(q)) for q in S];wz=[max(1.,A.w(a0+(1-a0)*q)*(1.5/n+.14)*(.10+.90*float(sm(0,.22,q)))) for q in S];zz=z0-5*abs(o)
        C.metti(K.Riga(Q_,wz,.62),lambda t,zz=zz,f=f:zz+3*math.sin(t*4+f)-10*float(sm(.12,0,t)),seme*7+j,luce=((.30+.03*o,.12,.6),(.62+.05*o,.10,.5)),cupo=R.uniform(-.04,.14)+.0,fg=(1.6,5.),punte=True)
def capelli():
    C=Fili();R=random.Random(44)
    for i,(P,W,n,z) in enumerate((([(396,462),(394,398),(402,330),(438,262),(500,206),(560,168)],[10,26,38,48,48,36],5,-14),([(752,276),(716,232),(670,200),(608,168)],[3,24,34,32],3,-14),([(420,420),(418,356),(444,286),(502,218),(564,170)],[10,34,46,48,36],5,-4),([(436,346),(458,290),(510,228),(568,172)],[12,44,46,36],5,2),([(712,254),(670,218),(630,194),(592,170)],[10,34,38,32],3,2),([(470,290),(504,244),(542,206),(574,172)],[14,46,46,34],5,8),([(668,258),(640,226),(612,200),(586,170)],[14,40,40,32],4,8),([(520,268),(542,232),(560,202),(576,170)],[14,44,42,32],4,13),([(622,262),(606,230),(592,202),(582,170)],[14,44,42,32],4,13),([(570,264),(574,232),(576,202),(578,170)],[14,46,42,32],4,17))):ciocca(C,P,W,n,70+i,z)
    B=cr(HL,False,20);V=np.array([(0,-96),(.18,-94),(.34,-78),(.48,-60),(.60,-70),(.70,-90),(.78,-112),(.90,-134),(1,-144)])
    for j in range(620):   # l'attaccatura: un capello alla volta
        t=(j+R.random())/620;x,y=at(B,min(.999,t));g=math.radians(float(np.interp(t,V[:,0],V[:,1]))+R.uniform(-9,9));o=R.uniform(-26,8);x-=o*math.cos(g);y-=o*math.sin(g);l=R.uniform(26,62);cu=R.uniform(-.12,.12);C.fini+=brush([(x,y),(x+l*.5*math.cos(g),y+l*.5*math.sin(g)),(x+l*math.cos(g+cu),y+l*math.sin(g+cu))],R.uniform(1.,1.7),.6,.6,R.choice((INK,INK,'#2a2238','#2a2238','#6a607e','#a8a0ba')),R.uniform(.55,.9))
    for P in([(432,372),(420,404),(425,440),(417,470)],[(556,250),(542,270),(547,290),(540,306)],[(500,214),(456,212),(420,240),(404,280)],[(408,300),(388,330),(382,366),(372,386)]):C.fini+=brush(P,2.6,.3,.8,INK,.8)+brush(P,1.4,.3,.8,R.choice(('#e4e0ec','#9a92ac','#f6f4fa')),.95)   # quelli scappati
    return C.dipingi(8402)
GO=(570,118,80)
def gomitolo():   # filo su filo: ogni giro e' una fascia che passa sopra le altre
    gx,gy,r=GO;x,y=(XX-gx)/r,(YY-gy)/r;d2=x*x+y*y;m=np.clip((1-np.sqrt(d2))*r+.5+rm_(9,8500)*.8,0,1)*(d2<1.06);z=np.sqrt(np.clip(1-d2,0,1));H=z*r*.86;I=np.zeros((N,N),np.float32);F=np.ones((N,N),np.float32);S=np.zeros((N,N),np.float32);G=np.zeros((N,N),np.float32);R=random.Random(15);pas=5.6;w1=rm_(40,8501)*.012
    for k,(a,b,w) in enumerate(((.2,.3,1.),(1.3,.5,.62),(2.3,.35,.5),(.75,.55,.42),(2.85,.25,.34),(1.8,.2,.36),(.35,-.15,.26),(2.45,-.30,.24),(1.15,-.45,.20),(1.62,.62,.13),(2.98,.55,.12))):
        ax,ay,az=math.cos(a)*math.cos(b),math.sin(a)*math.cos(b),math.sin(b);c=x*ax+y*ay+z*az+w1*(1+k%3);v=np.clip((w-np.abs(c))*r+.5,0,1)*(d2<1.02);S=S*(1-v)+np.clip(1-(np.abs(c)-w)*r/11,0,1)*(1-v)*.55*(np.abs(c)>w)*1.+S*v*0
        q=c*r/pas+k*.37;u=(q-np.floor(q))*2-1;s_=(x*-ay+y*ax)*r;h=np.sqrt(np.clip(1-u*u,0,1))*pas*.46+np.sin((s_/5.2+u*1.1)*2*np.pi*.5)*.35+2.2*(k+1)**.6;H=np.where(v>.5,z*r*.86+h,H);F=np.where(v>.5,np.abs(u),F);I=np.where(v>.5,(np.floor(q)*7.13+k*31.7)%10,I);G=np.where(v>.5,k,G)
    id_=(np.sin(I*12.9)*43758.5)%1;p=fondi(FILO,('#6c6284','#2a2240','#0c0816'),np.clip(id_*1.1,0,1));p=fondi(p,GRIG,(id_>.66)*.9);p=fondi(p,('#1c0812','#10050c','#080308'),np.clip(sm(.74,1.,F)*.92+S*.9,0,.95));C=rendi(sfoca(H,.5),m,p,base=.33,forza=.58,bagno=.12,luc=20,cavo=.03,zl=70,lampo=1.6,l=260,seme=8502,L=LT);C=scur(C,.55*sm(.62,1.02,np.sqrt(d2))*sm(-.4,.7,y-x*.5),.7);s=posa(C,m,7,8503,(6,12,12,.7));R=random.Random(4)
    for P in([(gx-79,gy+18),(gx-95,gy+4),(gx-93,gy-18),(gx-77,gy-29)],[(gx+51,gy-64),(gx+71,gy-71),(gx+85,gy-56),(gx+79,gy-33)]):s+=brush(P,3.8,.1,.1,INK,.9)+brush(P,2.2,.1,.1,'#b8b0c8',1)
    for a,l,l0,c in((-2.55,20,.80,'#efe6c8'),(-2.05,25,.74,'#b8b4c8'),(-1.62,18,.78,'#c8505a'),(-.72,23,.78,'#efe6c8'),(-.28,18,.84,'#9a94b4')):   # e' anche il puntaspilli
        A=(gx+r*l0*math.cos(a),gy+r*l0*math.sin(a));a+=R.uniform(-.2,.2);B=(A[0]+(l+r*(1-l0))*math.cos(a),A[1]+(l+r*(1-l0))*math.sin(a));s+=spillo(A,B,c,5.4)
    return s
def spillo(A,B,c,r=5.):   # B = la capocchia
    x,y=B;return buco(*A,1.8)+brush([A,B],4.2,.02,.02,INK,.95,j=0,mn=.6)+brush([A,B],1.9,.02,.02,'#d8dae8',1,j=0,mn=.8)+f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r+1.6:.1f}" fill="{INK}"/><circle cx="{x:.1f}" cy="{y:.1f}" r="{r:.1f}" fill="{c}"/><path d="M{x-r*.8:.1f} {y+r*.55:.1f}A{r:.1f} {r:.1f} 0 0 0 {x+r*.95:.1f} {y-r*.2:.1f}Q{x+r*.4:.1f} {y+r*.55:.1f} {x-r*.8:.1f} {y+r*.55:.1f}Z" fill="#1a0c1c" opacity=".45"/><ellipse cx="{x-r*.32:.1f}" cy="{y-r*.36:.1f}" rx="{r*.30:.1f}" ry="{r*.24:.1f}" fill="#ffffff" opacity=".95"/>'
def spilli():   # tra le labbra, come fanno le sarte
    s=''
    for (a,b),(c,d),k in(((560,615),(530,655),'#efe6c8'),((571,613),(552,664),'#c8505a'),((582,612),(574,660),'#b8b4c8')):s+=brush([(a+3,b+5),(c+4,d+7)],4.,.1,.1,'#0c0514',.4)+spillo((a,b),(c,d),k,4.6)
    return s+brush([(552,616),(566,612),(580,609),(590,611)],3.6,.2,.2,INK,.95)
# ═══ IL VESTITO: non finito, ancora imbastito
def collo():
    m=masc(cr([(536,640),(544,720),(536,770),(520,800),(560,828),(650,826),(684,796),(668,768),(660,720),(664,640)],True));H=gonfia(m,44,800)
    for P,w,h,l in(([(556,730),(572,770),(596,822)],7,10,6),([(650,730),(634,770),(612,822)],7,10,-6),([(604,790),(605,822)],8,-7,0)):solco(H,P,w,h,l,.2,.3)
    p=fondi(PEL,OLIVA,.26+.1*rm_(60,8600));C=rendi(H+rm_(8,8601)*.5,m,p,base=.24,forza=.58,seme=8602,lampo=2.2,l=190,zl=90,copre=np.clip(sm(750,712,YY)*.6*sm(660,630,XX),0,1));C=scur(C,.75*sm(775,715,YY-.10*(XX-600)),.85);s=posa(C,m,7,8603,None)
    return s+''.join(brush(P,w,.3,.6,INK,.85) for P,w in(([(557,734),(571,768),(592,808)],4.4),([(649,734),(635,768),(616,808)],4.4)))
VES=[(516,792),(470,822),(392,846),(306,880),(244,940),(210,1030),(196,1130),(190,1260),(1030,1260),(1018,1130),(996,1020),(958,938),(892,880),(806,846),(734,824),(690,790),(606,836)]
def tessuto(H,m,seme,**k):
    tr=np.cos(2*np.pi*(XX+rm_(60,seme)*3)/3.4)*np.cos(2*np.pi*(YY+rm_(60,seme+1)*3)/3.4);v=sfoca(H,2)-sfoca(H,13);p=fondi(SCURO,('#8c84ac','#3c3458','#12101e'),np.clip(v*.10+.12*rm_(30,seme+2)+.06*rm_(5,seme+3),0,.7));return rendi(H+tr*.35+rm_(24,seme+4)*.8,m,p,base=.30,forza=.60,seme=seme+5,bagno=.06,luc=16,alb=.72,**{**dict(lampo=3.1,l=250,zl=170,r0=70),**k})
def imbasto(P,seme,c='#d8d0d6',w=2.7):   # punti lunghi di cotone bianco, da togliere dopo
    R=random.Random(seme);Q_=cr(P,False,20);D=[0];s='';x=6.
    for a,b in zip(Q_,Q_[1:]):D.append(D[-1]+math.dist(a,b))
    g=lambda q:Q_[min(len(Q_)-1,int(np.searchsorted(D,q)))]
    while x<D[-1]-20:l=R.uniform(15,21);a,b=g(x),g(x+l);o=R.uniform(-1.4,1.4);b=(b[0]+o,b[1]);x+=l+R.uniform(8,12);c_=((a[0]+b[0])/2-1,(a[1]+b[1])/2-1);s+=buco(*a,1.4)+buco(*b,1.4)+brush([a,c_,b],w+2.,.05,.05,INK,.9,mn=.5)+brush([a,c_,b],w,.05,.05,c,.95,mn=.5)
    return s
def bottone(x,y,seme,r=15.,L=None):
    d=np.hypot(XX-x,YY-y);b=np.clip(r-d+.5,0,1);H=np.sqrt(np.clip(1-(d/r)**2,0,1))*r*.66+3*np.exp(-((d-r*.68)/2.)**2);C=rendi(H,b,PEL,base=.24,forza=.6,bagno=.3,luc=22,seme=seme,lampo=1.2,l=300,L=L);e=r*.24
    return posa(C,b,3,seme+5,(3,5,4,.5))+''.join(buco(x+a*e,y+c*e*.9,r*.09) for a,c in((-1,-1),(1,-1),(-1,1),(1,1)))+filo([(x-e,y-e*.9),(x+e,y+e*.9)],1.7,.2,False)+filo([(x+e,y-e*.9),(x-e,y+e*.9)],1.7,.2,False)
def vestito():
    m=masc(cr(VES[:-1],False)+[VES[-1]]);H=gonfia(m,70,1200);PG=(([(336,872),(300,960),(292,1070),(306,1240)],15,20,1),([(884,876),(920,960),(930,1070),(920,1240)],15,20,-1),([(470,870),(440,960),(452,1080),(436,1240)],14,13,1),([(738,870),(766,960),(752,1080),(770,1240)],14,13,-1),([(560,900),(548,1000),(560,1120),(552,1240)],14,8,1),([(664,900),(676,1000),(660,1120),(672,1240)],14,8,-1),([(238,980),(260,1050),(254,1130)],12,14,1),([(980,980),(960,1050),(966,1130)],12,14,-1))
    for P,w,h,l in PG:pb.piega(H,P,w,h,l)
    C=tessuto(H,m,8620);C=scur(C,.35*sm(1080,1240,YY)+.45*sm(400,240,XX)*sm(860,1000,YY),.7);s=posa(C,m,8,8630,(6,12,12,.6))+''.join(pb.segna(P,5.2,l,8640+j) for j,(P,w,h,l) in enumerate(PG[:4]))
    for P,q in(([(330,888),(292,972),(284,1080),(298,1230)],11),([(892,890),(930,974),(940,1080),(930,1230)],12),([(520,850),(506,960),(516,1090),(506,1230)],13),([(694,850),(708,960),(696,1090),(708,1230)],14)):s+=imbasto(P,q)
    s+=brush([(606,858),(604,960),(607,1080),(604,1240)],3.4,.05,.05,INK,.9)
    for i,y in enumerate((902,972,1042,1112,1182)):   # bottoni foderati; il terzo pende
        x=606+(9 if i==2 else 0);y+=10*(i==2);s+=(filo([(602,1032),(604,1042),(x-2,y-2)],2.4,.3) if i==2 else '')+bottone(x,y,8660+i)
    for A,B,k in(((346,896),(300,872),'#efe6c8'),((322,934),(272,918),'#c8505a'),((306,980),(254,972),'#b8b4c8')):s+=spillo(A,B,k,5.4)
    return s
def colletto():
    c=masc(cr([(506,760),(520,812),(556,846),(606,856),(656,844),(694,808),(702,756),(652,790),(604,799),(552,790)],True,6));H=gonfia(c,24,500);C=tessuto(H,c,8650);return posa(C,c,7,8656,(4,9,9,.6))+imbasto([(520,798),(558,829),(606,838),(654,827),(690,794)],3,w=2.2)
METRO=(([(552,744),(488,826),(440,920),(444,1030),(424,1130),(430,1260)],1),([(654,740),(724,824),(778,920),(772,1030),(794,1130),(786,1260)],-1))
def metro():   # il metro da sarta: al posto dei numeri, le fasi
    s=''
    for k,(P,v) in enumerate(METRO):
        w=48;H=np.zeros((N,N),np.float32);M=H.copy();p=fondi(AVO,('#8c7450','#4a3430','#1c1018'),np.clip(.18+.22*rm_(18,8700+k)+.14*rm_(4,8702+k),0,.7));sl,d,t,z=lin(P,w/2+6,20);L_=sum(math.dist(a,b) for a,b in zip(cr(P),cr(P)[1:]));u=d*z/(w/2)*v;a=t*L_;M[sl]=np.clip(w/2-d+.5,0,1)*(t>.0005)*(t<.9995);H[sl]=10*np.sqrt(np.clip(1-(d/(w/2))**6,0,1))+5*np.sin(a/70+k)+3*u
        i=np.floor(a/12.5);f=np.abs(a/12.5-i-.5)*12.5;lu=np.where(i%5==2,.62,.36);tk=np.clip(1.5-f,0,1)*sm(1-lu-.03,1-lu+.03,u)*(u<.97);q=np.floor(a/62.5);da=(a-q*62.5-31.25);dv=(u+.22)*w/2;rr=np.hypot(da,dv);fa=np.cos((q%8)/8*2*np.pi);se=np.where((q%8)<4,1,-1);buio=(dv*se>fa*np.sqrt(np.clip(100-da*da,0,100)))*1.;ne=np.clip(10.5-rr,0,1)*buio;an_=np.clip(1.4-np.abs(rr-10.5),0,1);bd=np.clip(1.3-np.abs(np.abs(u)*w/2-w/2+4.5),0,1)*.6
        S=np.zeros((N,N),np.float32);S[sl]=np.clip(np.maximum.reduce([tk,ne,an_,bd]),0,1);p=fondi(p,('#3a2634','#221420','#0c060e'),sfoca(S,.45)*.92);C=rendi(H+rm_(3,8704)*.25,M,p,base=.29,forza=.60,seme=8705+k,lampo=2.1,l=230,zl=170,r0=60,bagno=.08,luc=18);C=scur(C,.35*sm(1100,1240,YY),.6);s+=posa(C,M,6,8707+k,(7,12,9,.62))
    return s
# ═══ LA MANO: tiene l'ago. La linea della vita se l'e' ricucita da sola
CRUNA=(806,776);PUN=(930,884)
DIT=[([(984,952),(977,890),(960,828),(938,804),(904,800),(878,818),(866,842)],39),([(1012,944),(1011,870),(998,800),(978,764),(944,744),(906,752)],38),([(1040,948),(1054,872),(1058,802),(1046,748),(1014,706)],36),([(1062,972),(1092,900),(1116,842),(1122,792),(1108,748)],31)]
POL=[(1000,1046),(948,996),(898,936),(868,884),(858,842)]
def snodi(w,a=.47,b=.74):return lambda t:w*(1-.16*t)*(.80+.12*math.exp(-(t/.12)**2)+.25*math.exp(-((t-a)/.07)**2)+.18*math.exp(-((t-b)/.05)**2)+.06*math.exp(-((t-.92)/.05)**2))*(1 if t<.94 else 1-.30*((t-.94)/.06)**2)
PALMO=[(998,1112),(978,1064),(956,1012),(956,962),(968,924),(996,908),(1030,908),(1060,922),(1080,952),(1090,1000),(1090,1056),(1084,1112)]
VITA=[(962,962),(990,968),(1010,996),(1018,1034),(1016,1076)]
def pelle_mano(H,M,seme,**k):
    H0=riempi(H.copy(),M);H=H0+(rm_(9,seme)*.16+rm_(3.2,seme+1)*.4+rm_(24,seme+2)*.2)*M;p=fondi(PEL,OLIVA,np.clip(.28+.14*rm_(40,seme+3),0,1));cav=np.clip(sfoca(H0,6)-H0,0,30);C=rendi(H,M,p,seme=seme+4,scuro=cav*.012,**{**dict(base=.27,forza=.62,zl=90,lampo=2.3,l=210,r0=90),**k});n=(np.clip((sfoca(H0,3.6)-H0-3.0)/2.2,0,1)*M)[...,None];return C*(1-n*.86)+esa('#0e0712')*n*.86
def grinze(P_,w,dove,seme):   # le pieghe dal lato del palmo
    R=random.Random(seme);Q_=cr(P_,False,20);s=''
    for c0,L_ in dove:
        for o,l in L_:x,y=at(Q_,c0+o);x1,y1=at(Q_,min(1,c0+o+.02));g=math.atan2(y1-y,x1-x)+math.pi/2+R.uniform(-.12,.12);l=w*l*R.uniform(.9,1.1);b=R.uniform(2,4);s+=brush([(x-math.cos(g)*l,y-math.sin(g)*l),(x+b*math.sin(g),y-b*math.cos(g)),(x+math.cos(g)*l,y+math.sin(g)*l)],R.uniform(2.2,3.),.4,.5,INK,.82,mn=.02)
    return s
def mano():
    dor=masc(cr(PALMO,True));H=np.where(dor>.5,gonfia(dor,38,900)*(.22+.78*sm(902,985,YY)),-(.5-np.minimum(.5,sfoca(dor,10)))*34);M=dor.copy()
    bozza(H,1062,1030,26,56,12,-6);bozza(H,1020,946,44,16,8,6);bozza(H,1024,986,20,34,-10)
    for i,(P_,w) in list(enumerate(DIT))[::-1]:
        h,m,t,u=tubo_h(P_,snodi(w),.90,20);ok=h>-500;h=np.where(ok,h+4*np.exp(-((t-.30)/.10)**2)+4*np.exp(-((t-.62)/.08)**2)+4*np.exp(-((t-.88)/.08)**2)-16*(1-sm(0,.16,t)),-1e3);kk=2.5+18*(1-sm(.12,.32,t));H=np.where(ok,somma(H,h-kk*.25,kk),H);M=np.maximum(M,m*sm(0,.10,t))
    va=(M>.5)*1.;H=riempi(np.where(va>0,np.maximum(H,-26),0),va);w=np.exp(-((sfoca(dor,7)-.5)/.30)**2)*sm(985,950,YY)*sfoca(np.clip(1-sfoca(1-va,4)*2.2,0,1),3);H=H*(1-w)+sfoca(H,7)*w
    for P in([(966,1000),(994,948),(1036,938),(1078,950)],[(962,970),(1006,966),(1050,984),(1086,1012)]):solco(H,P,3.6,6,3,.2,.4)
    s=posa(pelle_mano(H,M,8800),M,7,8805,(7,12,10,.66))+''.join(brush(P,3.4,.3,.5,INK,.85) for P in([(966,1000),(994,948),(1036,938),(1078,950)],[(966,968),(1006,966),(1050,984),(1084,1010)]))
    for i,(P_,w) in enumerate(DIT):s+=grinze(P_,w,((.19,((0,.34),(.025,.24))),((.44,.48,.47,.46)[i],((-.015,.36),(.02,.30))),((.74,.74,.74,.74)[i],((0,.32),))),50+i)
    for j in range(13):t=j/12;x,y=1086-6*t,1020+80*t;l=R_.uniform(14,26);s+=brush([(x,y),(x-l*.6,y+l*.2),(x-l,y+l*.5)],3.,.05,.9,INK,.8)
    return s
R_=random.Random(12)
def ditale():   # argento, con le fossette
    P_=DIT[1][0];Q_=cr(P_,False,20);A=[at(Q_,t) for t in(.81,.88,.95,1.)];e=A[-1];d=(e[0]-A[-2][0],e[1]-A[-2][1]);l=math.hypot(*d);A.append((e[0]+d[0]/l*9,e[1]+d[1]/l*9));H,m,t,u=tubo_h(A,lambda t:float(np.interp(t,[0,.06,.14,.6,.85,1],[37,37,33,31,27,18])),.95,20);g=np.arcsin(np.clip(u,-1,1));a=t*62/5.4;b=g*9/2.6+(np.floor(a)%2)*.5;f=np.hypot(a-np.floor(a)-.5,b-np.floor(b)-.5);H=np.where(m>0,H-1.7*np.clip(1-(f/.36)**2,0,1)*(t>.24)+2.2*np.exp(-((t-.05)/.05)**2),0);C=rendi(H,m,ACC,base=.30,forza=.70,bagno=.7,luc=30,seme=8820,lampo=1.7,l=260,zl=40);return posa(C,m,3.6,8821,(4,7,6,.6))
def ago():
    A,B=CRUNA,PUN;p=lambda t,o=0:(A[0]+(B[0]-A[0])*t+o*.66,A[1]+(B[1]-A[1])*t-o*.75);P=[p(-.06),p(.25),p(.6),p(1.04)];g=math.degrees(math.atan2(B[1]-A[1],B[0]-A[0]));x,y=p(.05)
    return brush([(a+4,b+8) for a,b in P],6,.05,.6,'#0c0514',.45,j=0)+brush(P,10.4,.05,.75,INK,1,j=0,mn=.35)+brush(P,6.4,.05,.75,'#a6aac0',1,j=0,mn=.3)+brush([p(0,1.2),p(.3,1.2),p(.92,.6)],2.4,.1,.7,'#fff4d8',1,j=0)+brush([p(.1,-1.8),p(.4,-1.7),p(.9,-.8)],1.8,.1,.7,'#4a4864',1,j=0)+f'<ellipse cx="{x:.1f}" cy="{y:.1f}" rx="6.5" ry="1.7" fill="#120a1c" transform="rotate({g:.1f} {x:.1f} {y:.1f})"/>'
def pollice():
    lp=lambda t:44*(1-.10*t)*(.84+.20*math.exp(-(t/.22)**2)+.14*math.exp(-((t-.60)/.09)**2))*(1 if t<.93 else 1-.34*((t-.93)/.07)**2);h,m,t,u=tubo_h(POL,lp,.88,20);H=np.where(h>-500,h+10*np.exp(-((t-.18)/.18)**2)+5*np.exp(-((t-.84)/.10)**2),0);sf=sm(0,.20,t);C=pelle_mano(H,(h>-500)*1.,8840);k_=((1-sm(.62,.97,sfoca(m,2)))*sm(.10,.26,t))[...,None];C=C*(1-k_)+esa(INK)*k_;s=ombra(m*sf,6,9,8,.6)+contorno(m*sm(.05,.24,t),6.4,8845)+immagine(C,m*sm(.0,.16,t));s+=grinze(POL,44,((.60,((-.02,.34),(.02,.28))),(.30,((0,.20),))),70)
    Q0=cr(POL,False,20);x,y=at(Q0,.90);x1,y1=at(Q0,.94);a=math.atan2(y1-y,x1-x);f=lambda q:[(x+c*16*math.cos(a)-d*15*math.sin(a),y+c*16*math.sin(a)+d*15*math.cos(a)) for c,d in q];n=masc(cr(f([(-.7,-1.12),(-.95,-.70),(-.70,-.28),(.1,-.18),(.9,-.26),(1.25,-.62),(.95,-1.02),(.1,-1.16)]),True,6))*m;Hn=gonfia(n,7,160,3);return s+contorno(n,2.6,8846)+immagine(rendi(Hn,n,('#efe4c8','#a89080','#3a2834'),base=.34,forza=.5,bagno=.5,luc=24,seme=8847,lampo=1.4),n,1)
def vita():   # la linea della vita, ricucita
    s=brush(VITA,4.,.2,.2,INK,.9);Q_=cr(VITA,False,20);R=random.Random(8)
    for t in(.10,.24,.38,.52,.66,.80,.92):x,y=at(Q_,t);x1,y1=at(Q_,min(1,t+.03));x0,y0=at(Q_,max(0,t-.03));g=math.atan2(y1-y0,x1-x0)+math.pi/2+.25+R.uniform(-.15,.15);l=R.uniform(7,9);A,B=(x-l*math.cos(g),y-l*math.sin(g)),(x+l*math.cos(g),y+l*math.sin(g));s+=buco(*A,1.8)+buco(*B,1.8)+filo([A,(x,y-1),B],2.7,.35)
    return s
MAN=[(966,1100),(1000,1084),(1044,1078),(1090,1084),(1116,1100),(1150,1160),(1176,1250),(930,1250),(944,1170)]
def manica():
    e=masc(cr([(980,1098),(1040,1076),(1104,1096),(1096,1120),(1040,1128),(986,1120)],True,8));m=masc(cr(MAN,True,8));H=gonfia(m,46,800)
    for P,w,h,l in(([(1000,1120),(990,1180),(1000,1240)],12,14,1),([(1080,1116),(1100,1180),(1096,1240)],12,14,-1),([(1040,1130),(1046,1190),(1036,1240)],11,9,1)):pb.piega(H,P,w,h,l)
    C=tessuto(H,m,8860);s=posa(C,m,8,8866,(6,12,10,.62));return s+imbasto([(958,1138),(1000,1122),(1044,1117),(1088,1122),(1128,1138)],31)
def raggi():return alone(.34,.9)
PEZZI=dict(alone=alone,vestito=vestito,metro=metro,collo=collo,colletto=colletto,orecchio=lambda:gira(orecchio()),cavita=lambda:gira(cavita()),volto=lambda:gira(volto()),segni=lambda:gira(segni()),occhio_s=lambda:gira(occhio(0)),occhio_d=lambda:gira(occhio(1)),punti=lambda:gira(punti()),spilli=lambda:gira(spilli()),spicchio=lambda:gira(spicchio()),laccio=lambda:gira(laccio()),capelli=lambda:gira(capelli()),gomitolo=lambda:gira(gomitolo()),mano=mano,manica=manica,ditale=ditale,ago=ago,pollice=pollice,vita=vita,ultimo=ultimo,raggi=raggi)
def fai(k):
    import pezzi;j=list(PEZZI).index(k);pezzi.nid[0]=6400000+j*3000;random.seed(1800+j);Q.seed(1850+j);return PEZZI[k]()
if __name__=='__main__':   # senza nomi li rifa' tutti; coi nomi rifa' quelli e tiene gli altri da sarta.pk
    from multiprocessing import Pool
    import pickle,os
    F=sorted(sys.argv[1:] or list(PEZZI),key=lambda k:k[:7]!='capelli');C=pickle.load(open('sarta.pk','rb')) if sys.argv[1:] and os.path.exists('sarta.pk') else {};F+=[k for k in PEZZI if k not in C and k not in F]
    with Pool(4) as p:C.update(zip(F,p.map(fai,F,chunksize=1)))
    pickle.dump(C,open('sarta.pk','wb'));salva('strati/sarta.svg',1200,1200,''.join(C[k] for k in PEZZI))
