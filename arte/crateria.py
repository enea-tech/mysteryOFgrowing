# La Crateria (Luna Storta): le e' caduto in testa un meteorite, e l'impatto si e' fermato a meta'. Il cranio aperto fa da corolla: schegge di roccia come petali, pelle tesa tra l'una e l'altra.
# Il meteorite e' ancora rovente: tutta la luce calda parte da li'. Il vaso e' una parabola piena di polvere, con su scritto NON E' NIENTE. python3 crateria.py -> strati/crateria.svg
import sys
from rilievo import *
from foglia import *
from lumacosmo import riempi
from fumetto import salva,nuovo
from luna_pezzi import scritta,LET,RUGG,FERRO
rm_=lambda s,q:rumore((N,N),s,q)
LET=dict(LET);random.seed(41);Q=random.Random(17)
def posa(C,m,w=9,seme=1,omb=(8,14,10,.6)):return (ombra(m,*omb) if omb else '')+contorno(m,w,seme)+immagine(C,m,1)
CX,CY,RX,RY=600.,436.,222.,84.   # la bocca del cratere
MX,MY=604.,440.                  # il meteorite: da qui viene il caldo
SASSO=('#cdd0e6','#767a9e','#1d1b36');OLIVA=('#bcbf9c','#686c58','#1b1b28');CARNE=('#c89aa0','#744858','#240f20');OSSO_=('#f2e6cc','#a48c78','#33222e');CALDO=('#ffd890','#e0601c','#5a140c')
BRACE=esa('#ff8a2c')
def calore(d,k):   # quanto caldo arriva a distanza d dal meteorite
    return 1/(1+(np.maximum(0,d-70)/k)**2)
def accendi(C,e,forte=1.):   # luce calda che si somma: piu' forte e' piu' diventa gialla
    e=np.clip(e*forte,0,1.6)[...,None];col=esa('#ff5a14')*np.clip(1-e,0,1)+esa('#ffb840')*np.clip(e,0,1);return 1-(1-C)*(1-np.clip(col*np.clip(e,0,1),0,1))
DM=np.hypot((XX-MX)*.92,(YY-MY)*1.12)
# ═══ LE SCHEGGE: cocci larghi e rotti, non punte. (angolo sull'orlo, lunghezza, larghezza, quanto pende in fuori, forma)
FO=([(-.52,0),(-.60,.32),(-.80,.68),(-.52,.95),(.10,1.07),(.60,.88),(.74,.50),(.52,0)],
    [(-.52,0),(-.72,.40),(-.60,.80),(-.16,1.10),(.30,1.00),(.80,.66),(.62,.28),(.52,0)],
    [(-.52,0),(-.78,.38),(-.82,.74),(-.30,1.0),(.08,.87),(.50,.95),(.70,.55),(.52,0)],
    [(-.52,0),(-.62,.42),(-.50,.72),(-.68,.90),(.02,1.08),(.58,.86),(.82,.52),(.62,.22),(.52,0)])
SCH=[(197,150,92,1.42,2),(163,262,104,1.06,3),(131,178,84,.74,0),(100,292,106,.12,1),(68,196,86,.50,2),(35,272,104,.98,0),(-15,148,90,1.42,3)]
ORD=(2,4,3,1,5,0,6)
def asse(i):
    a,L,W,p,_=SCH[i];g=math.radians(a);b=(CX+RX*.96*math.cos(g),CY-RY*.96*math.sin(g));lato=math.copysign(1,math.cos(g)) if abs(math.cos(g))>.09 else -.3;fu=lambda t:(b[0]+lato*p*L*(.50*t+.16*t*t),b[1]-L*(1.0-.36*min(p,1.6))*(t-.06*p*t*t));return b,fu,L,W
def dentro_s(i,v,t):   # (di traverso, lungo) -> foglio
    b,fu,L,W=asse(i);p,q=fu(t),fu(t+.02);dx,dy=q[0]-p[0],q[1]-p[1];l=math.hypot(dx,dy);return (p[0]-dy/l*v*W,p[1]+dx/l*v*W)
def scheggia(i):   # orlo a spigoli, coi dentini della rottura
    R=random.Random(50+i);P=[dentro_s(i,v+R.uniform(-.03,.03),t) for v,t in FO[SCH[i][4]]];o=[]
    for a,b in zip(P,P[1:]):
        n=max(1,int(math.dist(a,b)/13));o+=[(a[0]+(b[0]-a[0])*k/n+(R.uniform(-4,4) if k else 0),a[1]+(b[1]-a[1])*k/n+(R.uniform(-4,4) if k else 0)) for k in range(n)]
    return o+[P[-1]]
def facce(i):   # il coccio diviso in facce piane: i vertici dell'orlo, due punti dentro, ognuno con la sua altezza
    R=random.Random(70+i);F=FO[SCH[i][4]];P=[(dentro_s(i,v,t),R.uniform(-26,4) if t>.1 else 0,t) for v,t in F];I=[(dentro_s(i,R.uniform(-.16,.10),.30),R.uniform(6,20),.30),(dentro_s(i,R.uniform(-.14,.16),.66),R.uniform(10,30),.66)];o=[]
    vic=lambda t:0 if t<.48 else 1
    for a,b in zip(P,P[1:]):
        k,j=vic(a[2]),vic(b[2]);o.append((a,b,I[j]))
        if k!=j:o.append((a,I[k],I[j]))
    return o,I,P
def alt_facce(i):   # altezza a piani
    H=np.zeros((N,N),np.float32);o,I,P=facce(i)
    for a,b,c in o:
        (x0,y0),z0,_=a;(x1,y1),z1,_=b;(x2,y2),z2,_=c;d=(y1-y2)*(x0-x2)+(x2-x1)*(y0-y2)
        if abs(d)<1:continue
        u=((y1-y2)*(XX-x2)+(x2-x1)*(YY-y2))/d;v=((y2-y0)*(XX-x2)+(x0-x2)*(YY-y2))/d;w=1-u-v;m=(u>-.03)&(v>-.03)&(w>-.03);H=np.where(m,u*z0+v*z1+w*z2,H)
    return sfoca(H,1.6)*1.15
def china_s(i):   # contorno, spigoli, tratteggio sulle facce in ombra
    P=scheggia(i);R=random.Random(200+i);s=brush(P,6.6,.06,.06,INK,.95);z='';o,I,V=facce(i);cx=asse(i)[1](.5)[0]
    for k,(q,_,t) in enumerate(V):   # spigoli dai vertici ai punti interni, non tutti e non fino in fondo
        c=I[0 if t<.48 else 1][0]
        if t<.1 or R.random()<.38:continue
        e=R.uniform(.45,1.);m=(q[0]+(c[0]-q[0])*e*.5+R.uniform(-4,4),q[1]+(c[1]-q[1])*e*.5+R.uniform(-4,4));f=(q[0]+(c[0]-q[0])*e,q[1]+(c[1]-q[1])*e);z+=brush([q,m,f],R.uniform(4.2,6.6),.03,.8)+brush([(q[0]-2.6,q[1]+1.6),(m[0]-2.6,m[1]+1.6)],2.2,.2,.6,'#f0f0ff',.6)
    z+=brush([I[1][0],((I[0][0][0]+I[1][0][0])/2+R.uniform(-5,5),(I[0][0][1]+I[1][0][1])/2),I[0][0]],6,.05,.6)
    for a,b,c in o:
        (x0,y0),z0,_=a;(x1,y1),z1,_=b;(x2,y2),z2,_=c;d=(y1-y2)*(x0-x2)+(x2-x1)*(y0-y2)
        if abs(d)<900:continue
        gx=((y1-y2)*(z0-z2)+(y2-y0)*(z1-z2))/d;gy=((x2-x1)*(z0-z2)+(x0-x2)*(z1-z2))/d;l=(gx*.5+gy*.62)   # luce della faccia
        if l<.02:   # in ombra: tratti paralleli, piu' fitti dove e' piu' scura
            T=[(x0,y0),(x1,y1),(x2,y2)];n=int(7+min(12,-l*40));g=R.uniform(-.5,-.2);ux,uy=math.cos(g),math.sin(g);mx,my=(x0+x1+x2)/3,(y0+y1+y2)/3;t=''
            for k in range(-n,n+1):
                y=my+k*7.5;L_=R.uniform(16,46);x=mx+R.uniform(-8,26);t+=brush([(x+ux*L_,y+uy*L_),(x,y),(x-ux*L_*.8,y-uy*L_*.8)],3.9,.04,.9)
            z+=clip(T,t)
    for _ in range(12):a=dentro_s(i,R.uniform(-.4,.4),R.uniform(.35,.85));z+=f'<circle cx="{a[0]:.0f}" cy="{a[1]:.0f}" r="{R.uniform(1.4,3):.1f}" fill="{INK}" opacity=".8"/>'
    return s+clip(P,z)
def spessore(M,seme):   # la roccia rotta si vede di taglio, in alto a destra
    sp=np.zeros((N,N),np.float32)
    for dx,dy in((4,-3),(8,-6),(12,-9),(16,-12)):sp=np.maximum(sp,np.roll(np.roll(M,dy,0),dx,1))
    return sp*np.clip((CY+30-YY)/8,0,1),posa
def fuoco(H,su=70.,lar=190.,z0=26.):   # luce di un punto: parte dal meteorite, cala con la distanza, prende le facce girate verso di lui
    nx,ny,nz=normali(sfoca(H,5));lx,ly,lz=MX-XX,MY+6-YY,su;l=np.sqrt(lx*lx+ly*ly+lz*lz);d=np.hypot(lx,ly*1.08);return np.clip((nx*lx+ny*ly+nz*lz)/l+.10,0,1)/(1+(np.maximum(0,d-80)/lar)**2)
def coccio(H,M,seme):   # pittura della roccia: fredda di suo, rossa dove prende il fuoco
    freddo=fondi(SASSO,OLIVA,np.clip(.26+.4*rm_(40,seme),0,1));cc=calore(DM,110);p=fondi(freddo,('#d88a62','#7a3222','#220a12'),np.clip(cc*1.15-.05,0,1));HH=riempi(H,M);C=luci(HH,p,base=.22,forza=.60,cavo=.030,seme=seme+1,viola=.22);f=fuoco(HH);return accendi(accendi(C,cc**1.6*.42),f*1.12)
def corona():
    r=np.hypot((XX-CX)/RX,(YY-CY)/RY);con=np.clip((1.02-r)*RY+.5,0,1);s=''
    # la pelle tesa tra un coccio e l'altro, controluce
    We=np.zeros((N,N),np.float32);orli=[]
    for i in range(6):
        R=random.Random(80+i);A,B=dentro_s(i,.40,(.78,.66,.80,.62,.80,.68)[i]),dentro_s(i+1,-.40,(.62,.80,.58,.78,.62,.78)[i]);a0,b0=dentro_s(i,.10,.0),dentro_s(i+1,-.10,.0);mz=((A[0]+B[0])/2*.74+(a0[0]+b0[0])/2*.26+R.uniform(-6,6),(A[1]+B[1])/2*.74+(a0[1]+b0[1])/2*.26);o=cr([A,((A[0]+mz[0])/2,(A[1]+mz[1])/2+8),mz,((B[0]+mz[0])/2,(B[1]+mz[1])/2+8),B],False,7);o=[(x+R.uniform(-2,2),y+R.uniform(-4,4)*(1 if k%4 else 3)) for k,(x,y) in enumerate(o)];orli.append(o);We=np.maximum(We,masc([(CX,CY),a0]+o+[b0]))
    an=np.arctan2(YY-MY,XX-MX);cal=calore(DM,150);Hw=np.sin(an*52+rm_(24,81)*1.3)*3+rm_(12,82)*3+rm_(4,83)*.8;C=luci(Hw,fondi(('#9a6e80','#4c2640','#150818'),CALDO,np.clip(cal*1.05,0,1)),base=.34,forza=.55,seme=186,cavo=.02);C=accendi(C,cal**1.2*.95);C=accendi(C,np.exp(-(np.abs(np.sin(an*26+rm_(40,84)*1.6))/.10)**2)*.35*cal**.5);s+=posa(C,We,8,187,(8,14,14,.5))
    for o in orli:   # grinze e strappi
        for k in range(2,len(o)-2,3):x,y=o[k];f_=.34+.24*((k*7)%5)/5;s+=brush([(x,y),(x+(MX-x)*f_*.5+3,y+(MY-y)*f_*.5),(x+(MX-x)*f_,y+(MY-y)*f_)],4.2,.05,.85,INK,.9)
        s+=brush([(x-1,y+5) for x,y in o],2.6,.2,.2,'#ffb060',.75)
    # i cocci, uno alla volta: ognuno fa ombra su quello che ha dietro
    for i in ORD:
        P=scheggia(i);m=masc(P);sp,_=spessore(m,i);s+=posa(luci(rm_(6,180+i)*5+rm_(2.5,190+i)*2.6,fondi(OSSO_,SASSO,np.clip(.35+.3*rm_(18,200+i),0,1)),base=.20,forza=.45,seme=183),sp,8,184,(9,14,12,.6));H=alt_facce(i)+rm_(9,150+i)*1.7+rm_(3,160+i)*1.2+np.cos(np.hypot((XX-MX)/1.06,(YY-MY-10)/.84)*.098+rm_(30,170)*.7)*1.0;H-=(1-np.clip(sfoca(m,4)*2-1,0,1))*8*sm(1.0,1.2,r);s+=(brush([(828,378),(852,368),(880,352)],22,.2,.2,INK) if i==6 else '')+posa(coccio(H,m,210+i*5),m,6,212+i,(5,10,9,.6))+china_s(i)
    # la conca: la parete copre la radice dei cocci, senza stacco
    H=np.cos(r*24+rm_(18,171)*1.2)*4-(1-r)*36+rm_(7,172)*3+rm_(3,173)*1.2;C=luci(H,('#c07850','#6a2418','#1a070c'),base=.30,forza=.60,cavo=.03,seme=260);C=accendi(C,calore(DM,120)**1.2*(.80+.10*rm_(6,190)));C=accendi(C,fuoco(H,60,150)*.6);k=con*np.clip((sm(1.04,.86,r+.035*rm_(12,261))+sm(CY-6,CY+22,YY)),0,1);s+=immagine(C,k)
    for z,a,b,w in((.90,1.08,1.40,5),(.92,1.60,1.93,5),(.72,1.14,1.45,4),(.74,1.60,1.87,4),(.55,1.2,1.43,3.4),(.56,1.62,1.82,3.4)):s+=brush([(CX+RX*z*math.cos(g),CY+4+RY*z*math.sin(g)*.98) for g in np.linspace(math.pi*a,math.pi*b,16)],w,.3,.3,'#2a0a0c',.85)
    R=random.Random(33)
    for k in range(6):   # spaccature del fondo, irregolari
        g=math.pi*(1.05+.90*(k+R.uniform(.1,.9))/6);z0,z1=R.uniform(.90,1.0),R.uniform(.50,.72);P=[(CX+RX*z*math.cos(g+d),CY+RY*z*math.sin(g+d)) for z,d in((z0,0),((z0+z1)/2,R.uniform(-.06,.06)),(z1,R.uniform(-.05,.05)))];s+=brush(P,R.uniform(2.6,4.2),.03,.85,'#3a1010',.85)
    for k in range(30):   # tratti che seguono la parete, piu' fitti vicino all'orlo
        g=math.pi*R.uniform(1.05,1.95);z=.99-.34*R.random()**1.6;e=R.uniform(.05,.13)*(1 if abs(g-1.5*math.pi)>.5 else .6);s+=brush([(CX+RX*z*math.cos(g+d),CY+RY*z*math.sin(g+d)) for d in np.linspace(-e,e,6)],3,.4,.5,'#3a1010',.7)
    return s
# ═══ IL METEORITE
def meteorite():   # piantato nel fondo: di sotto non ha bordo, solo fuoco
    Rm=random.Random(12);V=[(508,470),(516,436),(510,408),(536,384),(538,352),(566,334),(580,304),(614,312),(634,300),(660,328),(658,356),(692,372),(700,404),(690,432),(708,468),(680,500),(600,508),(536,500)];P=[]
    for a,b in zip(V,V[1:]+V[:1]):
        n=max(1,int(math.dist(a,b)/12));P+=[(a[0]+(b[0]-a[0])*k/n+(Rm.uniform(-2.6,2.6) if k else 0),a[1]+(b[1]-a[1])*k/n+(Rm.uniform(-2.6,2.6) if k else 0)) for k in range(n)]
    P=cr(P,True,3);m=masc(P);H=gonfia(m,50,900);R=random.Random(8)
    for k in range(7):a=R.uniform(0,3.14);n=(math.cos(a),math.sin(a));z=(XX-MX+R.uniform(-34,34))*n[0]+(YY-415+R.uniform(-34,34))*n[1]+rm_(12,240+k)*3;H+=np.abs(z)*(-1)**k*.30*np.exp(-(np.abs(z)/46)**2)
    H+=rm_(5,231)*2.6+rm_(2.4,232)*1.4
    for x,y,a in BM:q=np.hypot((XX-x)/a,(YY-y)/(a*.80));H+=-a*1.2*np.clip(1-q**2.2,0,1)+a*.34*np.exp(-((q-1.12)/.2)**2)
    cre=np.zeros((N,N),np.float32)
    for L,w in(([(590,322),(602,350),(590,380),(608,408),(598,440),(612,476),(606,500)],4.6),([(602,350),(630,362),(646,356),(662,364)],3.0),([(608,408),(640,420),(656,444),(684,452)],3.8),([(590,380),(562,390),(546,418),(524,428)],3.4),([(562,390),(554,368)],2.4),([(598,440),(570,456),(556,480)],3.6)):
        sg,d,t,z=lin([(x+R.uniform(-3,3),y) for x,y in L],w*9,5);solco(H,L,w*1.3,12,3,.05,.4);cre[sg]=np.maximum(cre[sg],np.exp(-(d/w)**2)*(.75+.35*sm(380,470,YY[sg])));
    basso=sm(428,478,YY+rm_(14,245)*9);C=luci(riempi(H,m),('#9a8088','#3a2230','#0e070d'),base=.28,forza=.70,cavo=.035,seme=234);C=accendi(C,sfoca(cre,6)*.8+basso*.75);C=accendi(C,cre,1.2);w=np.clip(cre*1.2-.70,0,1)[...,None];C=C*(1-w)+esa('#fff2b8')*w
    r=np.hypot((XX-CX)/RX,(YY-CY)/RY);dd=np.hypot((XX-MX)/100,(YY-MY-26)/44)+.10*rm_(10,248);al=np.exp(-(np.maximum(0,dd-.92)/.55)**2)*np.clip((1-r)*7,0,1);s=immagine(rampa(('#fff0b0','#ff9a28','#c03a0c'),np.clip(1.25-dd*.62,0,1)),al*.96)
    k=sfoca(m,7);z=np.clip((k-.13)*9,0,1)*sm(462,424,YY);s+=immagine(np.zeros((N,N,3),np.float32)+esa(INK),z)+immagine(C,np.clip(sfoca(m,1.6)*2-1,0,1)*sm(488,462,YY+rm_(16,246)*12+rm_(6,247)*4+np.abs(XX-MX)*.12))
    for x,y,a in BM:s+=brush([(x+a*math.cos(g),y+a*.8*math.sin(g)) for g in np.linspace(-3.3,.3,8)],3.6,.3,.3)
    for k in range(20):t=k/19;y=330+t*112;x=float(np.interp(y,[300,328,356,372,404,432,468],[640,660,658,692,700,690,706]))-3;l=R.uniform(12,34);s+=brush([(x,y),(x-l*.5,y+2),(x-l,y+6)],4,.03,.9)
    for k in range(7):x=536+k*8;y=352-k*6+R.uniform(-3,3);s+=brush([(x-3,y+16),(x+3,y+6),(x+12,y)],2.2,.3,.6,'#e8dcf0',.55)
    fr=''   # scaglie incandescenti attorno alla base
    for k in range(15):g=math.pi*(.02+.96*k/14);x,y=MX+(118+22*math.sin(k*3))*math.cos(g),MY+14+(46+9*math.cos(k*2))*math.sin(g);a=R.uniform(4,9);fr+=shape([(x-a,y),(x-a*.4,y-a*.8),(x+a*.5,y-a*.7),(x+a,y+a*.1),(x+a*.2,y+a*.5)],('#4a1c14','#6a2a18','#2c0f10')[k%3],f'stroke="#ffb040" stroke-width="1.600"')
    return s+fr
BM=((566,362,12),(646,398,18),(620,334,10),(546,446,12),(676,424,7),(572,418,7))
# ═══ LA TESTA: un volume solo, dal bordo rotto al collo
TE=[(379,458),(394,500),(400,548),(384,596),(376,644),(386,694),(408,738),(414,786),(436,842),(484,888),(524,910),(520,950),(514,978),(694,978),(688,950),(686,910),(728,884),(770,838),(790,784),(800,736),(824,690),(830,640),(818,594),(804,546),(810,500),(821,458)]
def bordo(k,z=1.):   # orlo davanti: g da pi (sinistra) a 2pi (destra), rotto a scalini
    g=math.pi-math.pi*k;R=random.Random(int(k*1000)+7);return (CX+RX*z*math.cos(g),CY+RY*z*math.sin(g)+R.uniform(-6,6))
FR=[bordo(k/26) for k in range(27)]
OC=((506,640),(698,644))
APR=[[(-56,8),(-36,-18),(-4,-31),(28,-26),(52,2),(32,18),(2,23),(-30,20)],[(-50,4),(-26,-23),(6,-29),(36,-17),(54,8),(30,20),(-2,22),(-32,17)]]
CREPE=[([(598,520),(590,548),(604,572),(592,598),(578,618),(566,650),(572,680)],6.),([(604,572),(622,590),(630,614)],3.6),([(712,500),(722,534),(708,562),(720,592),(708,620)],6.),([(708,672),(720,702),(710,732),(730,762),(724,786)],5),([(720,702),(746,714),(758,736)],3.4),([(470,506),(456,534),(468,560),(452,588)],5),([(456,534),(436,546)],3.2),([(566,650),(542,684),(534,708)],3.4)]
BUCHE=[(424,706,20),(446,756,12),(770,704,15),(782,664,9),(760,776,17),(414,634,10),(474,806,9),(788,592,12),(636,872,10),(556,868,13),(738,824,9),(414,562,11),(660,520,9),(528,528,11),(436,668,6),(748,742,6),(500,844,7),(690,848,7),(646,560,5),(778,520,8),(470,726,6)]
def testa():
    s='';m=masc(cr(FR[1:-1]+TE[::-1][:0]+[(821,458)]+TE[::-1][1:]+[],True,4));H=gonfia(m,118,2400);H+=(rm_(26,300)*3+rm_(9,301)*1.8+rm_(3.2,302)*1.0)*m
    r=np.hypot((XX-CX)/RX,(YY-CY)/RY);u=np.hypot((XX-CX)/RX,(YY-CY)/(RY*1.0))
    for k,(z,h) in enumerate(((1.40,15),(1.78,15),(2.16,12))):   # la fronte fa le onde, come l'acqua quando ci cade un sasso
        P=[(CX+RX*(.93-.03*k)*math.cos(g),CY+RY*z*math.sin(g)+4*math.sin(g*9+k)) for g in np.linspace(math.pi*(.93-.05*k),math.pi*(.07+.05*k),17)];solco(H,P,6.5,h,9,.10,.10)
    # sopracciglia e orbite
    bozza(H,504,596,66,17,26,12,2.4);bozza(H,700,598,66,17,26,-10,2.4);bozza(H,602,612,30,26,10)
    for (x,y) in OC:bozza(H,x,y,66,42,-44,0,2.6)
    bozza(H,434,706,58,40,26,-24);bozza(H,776,704,56,40,26,22)   # zigomi
    bozza(H,466,790,40,56,-20,14);bozza(H,744,788,40,56,-20,-14)
    # naso: rotto e aggiustato male
    Hn,mn,tn,un=tubo_h([(598,590),(588,640),(609,684),(606,752)],lambda t:60+48*min(1,t*1.4),1.);H+=np.where(mn>.01,np.clip(1-un*un,0,1)**1.7*(30+20*np.clip(tn*1.4,0,1))*sm(0,.26,tn)*sm(.98,.74,tn),0)   # nasce dalla faccia, senza bordo
    bozza(H,606,708,40,27,40,0,2.4);bozza(H,562,718,20,18,26,0,2.4);bozza(H,651,716,20,18,26,0,2.4)
    for q in([(542,700),(536,720),(550,737),(568,735)],[(670,698),(676,718),(663,735),(645,733)]):solco(H,q,4.5,15,0,.2,.2)
    # pieghe
    for q,w,h,l in(([(540,712),(504,742),(482,786),(480,838)],7,20,11),([(672,710),(708,738),(732,782),(734,832)],7,20,-11),([(452,664),(476,684),(510,690),(546,682)],5,13,7),([(460,680),(486,702),(520,706)],4.5,9,5),([(652,684),(690,694),(728,686),(750,664)],5,13,7),([(676,704),(708,706),(738,690)],4.5,9,5),([(440,612),(420,602),(402,606)],4.5,10,5),([(442,634),(420,634),(400,644)],4.5,10,5),([(764,614),(786,602),(804,606)],4.5,10,5),([(762,638),(784,638),(804,648)],4.5,10,5),([(584,596),(590,616),(584,634)],5,13,4),([(620,598),(616,618),(622,634)],5,13,-4),([(546,872),(602,862),(658,872)],7,16,7),([(604,884),(602,906)],6,12,0)):solco(H,q,w,h,l,.15,.25)
    bozza(H,602,892,66,24,22)
    # il labbro di sopra e' tirato, quello di sotto pende
    bozza(H,604,806,118,40,-26,0,3.)
    for q in([(536,880),(540,930),(532,990)],[(584,912),(588,950),(582,996)],[(652,908),(646,950),(654,996)],[(676,884),(668,930),(678,990)]):solco(H,q,7,18,9,.1,.1)
    for x,y,a in BUCHE:   # la pelle e' piena di crateri piccoli
        q=np.hypot((XX-x)/a,(YY-y)/(a*.80));H+=-a*.85*np.clip(1-q**2.4,0,1)+a*.36*np.exp(-((q-1.14)/.2)**2)
    E=np.zeros((N,N),np.float32);A=np.zeros((N,N),np.float32)
    for P,w in CREPE:
        solco(H,P,w*1.15,26,4,.02,.6);sg,d,t,z=lin(P,w*9);k=punta(t,.02,.55);c=calore(np.hypot(XX[sg]-MX,YY[sg]-MY),190);E[sg]=np.maximum(E[sg],np.exp(-(d/(w*.50))**2)*k*(.55+.75*c));A[sg]=np.maximum(A[sg],np.exp(-(d/(w*2.6))**2)*k*(.34+.95*c))
    ver=np.clip(.34+.42*rm_(58,303)+.25*sm(700,900,YY),0,1);p=fondi(SASSO,OLIVA,ver);p=fondi(p,CARNE,np.clip(.55*np.exp(-((XX-606)/50)**2-((YY-726)/34)**2)+.42*sum(np.exp(-((XX-x)/70)**2-((YY-y-8)/42)**2) for x,y in OC)+.5*np.exp(-((XX-602)/110)**2-((YY-806)/40)**2),0,.62))
    p=fondi(p,('#d8906c','#7a3428','#260d14'),np.clip(1.15*sm(1.55,1.0,r)*(YY>CY)+.2*rm_(12,304)*sm(1.6,1.0,r),0,1));C=luci(riempi(H,m),p,base=.30,forza=.68,cavo=.034,seme=305,viola=.26,bagno=.10,luc=18)
    bu=.55*sm(890,985,YY)+.46*sum(np.exp(-(((XX-x)/72)**2+((YY-y+20)/34)**2)**1.3) for x,y in OC)+.34*sm(690,840,XX+rm_(20,308)*8)+.30*np.exp(-((XX-452)/40)**2-((YY-790)/62)**2)+.36*np.exp(-((XX-752)/44)**2-((YY-786)/66)**2)+.30*np.exp(-((XX-604)/120)**2-((YY-868)/22)**2);C=C*(1-np.clip(bu,0,.78)[...,None]*(1-.25*esa('#5a4ab0')));C=accendi(C,A,.90);C=accendi(C,E,1.2);w=np.clip(E*1.5-.75,0,1)[...,None];C=C*(1-w)+esa('#fff0b0')*w;C=accendi(C,sm(1.20,1.0,r)*(YY>CY)*.45)
    s+=posa(C,m,10,306,(10,18,16,.6));return s
def orlo():   # il taglio dell'osso, davanti: spugnoso, acceso dal lato del fuoco
    G=[(x,y-3) for x,y in FR[1:-1]];Ho,mo,t,u=tubo_h(G,lambda t:5+22*min(1,t/.12,(1-t)/.12)**.7+3*math.sin(t*31),.7,5);H=np.maximum(Ho,0)+rm_(6,320)*3.4+rm_(2.6,321)*2.6;C=luci(H,OSSO_,base=.36,forza=.58,cavo=.05,seme=322);C=accendi(C,np.clip(.15-u,0,1)*.0+np.clip(-u*.9+.1,0,1)*calore(DM,150)*.95)
    s=posa(C,mo,7,323,(2,9,7,.7));R=random.Random(5)
    for k in range(26):q=cr(G,False,4)[int(4+k*3.45)];s+=f'<ellipse cx="{q[0]+R.uniform(-3,3):.1f}" cy="{q[1]+R.uniform(-5,5):.1f}" rx="{R.uniform(1.6,3.6):.1f}" ry="{R.uniform(1.2,2.4):.1f}" fill="#3a1418" opacity=".85"/>'
    return s
# ═══ GLI OCCHI guardano in su: che cosa mi e' caduto?
def occhi():
    s=''
    for i,(x,y) in enumerate(OC):
        A=[(x+a,y+b) for a,b in APR[i]];D=cr(A,True,8);m=masc(D);r=np.hypot((XX-x)/60,(YY-y+2)/52);H=np.sqrt(np.clip(1-r*r,0,1))*46;ix,iy=((516,627),(690,630))[i];ri=20;d=np.hypot(XX-ix,(YY-iy)*1.03);an=np.arctan2(YY-iy,XX-ix);iri=sm(ri+1.5,ri-1.5,d+np.sin(an*9)*.5);pu=sm(9,7.2,d) if i==0 else sm(5.2,3.8,np.abs(XX-ix)*1.6+np.abs(YY-iy)*.42)
        fib=.5+.5*np.sin(an*30+d*.5);p=fondi(('#f4eede','#b9a9a4','#4c3448'),('#d89088','#8a3c48','#2c1020'),np.clip(sm(24,58,d)*.75+.2*rm_(9,330+i),0,1));q=(('#d6ecff','#6a9ac8','#17305a'),('#ffe08a','#f07818','#7a1c08'))[i];p=fondi(p,(q[0],q[1],q[2]),iri*(.6+.4*fib));p=fondi(p,('#0a0a14',)*3,pu)
        C=luci(H,p,base=.44,forza=.5,cavo=0,seme=332+i);om=sfoca(np.roll(1-m,9,0),7);C=C*(1-np.clip(om*1.25,0,.78))[...,None]
        if i:C=accendi(C,iri*(1-pu)*.85);C=accendi(C,np.exp(-(d/34)**2)*.42*(1-pu))
        s+=immagine(C,m)
        R=random.Random(9+i);v=''
        for k in range(13):   # capillari
            g=R.uniform(0,6.28);e=[(x+math.cos(g)*54,y+math.sin(g)*24),(ix+math.cos(g+.2)*33,iy+math.sin(g+.2)*24),(ix+math.cos(g+.05)*25,iy+math.sin(g+.05)*22)];v+=brush(e,2.4,.02,.8,'#a02434',.8)
        s+=clip(D,v)+brush([(ix+ri*math.cos(g),iy+ri*.97*math.sin(g)) for g in np.linspace(0,6.6,24)],3.6,.05,.05,INK,.9)+f'<ellipse cx="{ix-7}" cy="{iy-8}" rx="5" ry="4" fill="#fff" opacity=".95"/>'
        up=[A[0],A[1],A[2],A[3],A[4]];dn=[A[4],A[5],A[6],A[7],A[0]];s+=brush(up,13,.10,.10)+brush(dn,5.5,.15,.15)+brush([(a+1,b+5) for a,b in dn],3,.25,.25,'#e8b0a8',.8)
        s+=brush([(a+(a-x)*.08,b-13) for a,b in up[:3]],4,.3,.7)+brush([(a+(a-x)*.08,b-12) for a,b in up[3:]],3.6,.5,.4)
    return s
# ═══ LA BOCCA: stringe i denti, e dalle fessure esce il caldo
BO=[(496,822),(522,792),(560,776),(600,782),(642,774),(684,788),(714,816),(694,834),(648,842),(602,838),(556,844),(516,836)]
def bocca():
    D=cr(BO,True,8);m=masc(D);c=calore(np.hypot((XX-604)/1.0,(YY-808)*2.2)+70,76);s=immagine(rampa(('#ffc048','#c23c10','#26060a'),np.clip(c*.95,0,1)),m);t='';R=random.Random(12)
    X=[500,522,545,567,592,617,641,665,688,710]
    for r_ in(1,0):   # sotto, poi sopra
        for i in range(9):
            if (r_,i) in((0,6),(1,1)):continue
            a,b=X[i]+2+(4 if r_ else 0),X[i+1]-2+(4 if r_ else 0);e=abs(i-4)/4.;y0,y1=((766+10*e,809+R.uniform(-3,3)+3*e) if not r_ else (852-6*e,813+R.uniform(-3,3)+4*e));k=1 if not r_ else -1
            P=[(a+1,y0),(b-1,y0),(b+1,(y0+y1)/2),(b-2,y1-3*k),((a+b)/2+R.uniform(-3,3),y1+1.5*k),(a+2,y1-2*k),(a-1,(y0+y1)/2)]
            if (r_,i)==(0,3):P=[(a+1,y0),(b-1,y0),(b,y0+16),((a+b)/2+3,y0+25),((a+b)/2-2,y0+18),(a,y0+22)]
            mt=masc(cr(P,True,5));H=gonfia(mt,13,90)+rm_(4,340+i)*.6;p=fondi(('#f6ecd0','#b6a07c','#4a3230'),('#c8a060','#74502c','#2a1414'),np.clip(.35+.3*rm_(12,341+i+r_*9)+.5*sm(794-30*k,752 if not r_ else 838,YY)*0,0,1));t+=posa(luci(H,p,base=.40,forza=.58,seme=342+i,cavo=.03,bagno=.3,luc=26),mt,5,343+i,(2,5,4,.5))+brush([((a+b)/2+4,y0+8*k),((a+b)/2+5,(y0+y1)/2)],2.4,.2,.6,INK,.7)
    s+=clip(D,t+immagine(np.zeros((N,N,3),np.float32)+esa('#14060c'),np.clip(sfoca(1-m,8)*1.5-.35,0,.8)*m))
    # gengive e labbra, spaccate
    for P,W,q in(([(490,826),(518,788),(558,771),(601,777),(643,769),(688,783),(720,820)],lambda t:7+10*math.sin(math.pi*t)**.7,350),([(492,824),(516,840),(556,850),(602,845),(648,848),(694,838),(718,818)],lambda t:7+13*math.sin(math.pi*t)**.8,353)):
        H,ml,tt,u=tubo_h(P,W,.8);H=np.maximum(H,0)+np.sin(tt*92+u*2)*1.3+rm_(5,q)*1.2;s+=posa(luci(H,fondi(CARNE,SASSO,np.clip(.58+.3*rm_(16,q+1),0,1)),base=.36,forza=.62,cavo=.03,seme=q+2,bagno=.18,luc=22,viola=.15),ml,4.4,q+1,(3,6,6,.5));C_=cr(P,False)
        for k in range(13):g=.10+k*.066;a=at(C_,g);w=W(g)*.46;s+=brush([(a[0],a[1]-w),(a[0]+R.uniform(-3,3),a[1]),(a[0]+R.uniform(-3,3),a[1]+w*.8)],3,.1,.6,INK,.75)
    return s
def cerotto():   # basta questo
    x,y,g=664,548,math.radians(-24);f=lambda a,b:(x+a*math.cos(g)-b*math.sin(g),y+a*math.sin(g)+b*math.cos(g));P=[f(*q) for q in((-44,-9),(-38,-14),(0,-14.5),(38,-14),(44,-9),(44,9),(38,14),(0,14.5),(-38,14),(-44,9))];m=masc(cr(P,True,4));u=((XX-x)*math.cos(g)+(YY-y)*math.sin(g));v=(-(XX-x)*math.sin(g)+(YY-y)*math.cos(g));H=4*np.exp(-(np.abs(u)/16)**6)*np.exp(-(np.abs(v)/12)**8)+rm_(7,360)*1.1-3*np.exp(-((np.abs(u)-17)/2.)**2)
    s=posa(luci(H,('#f0c8a0','#b87c58','#4a2820'),base=.46,forza=.55,seme=361),m,6,362,(4,7,5,.6))
    for a in(-32,-26,26,32):
        for b in(-6,0,6):q=f(a,b);s+=f'<circle cx="{q[0]:.1f}" cy="{q[1]:.1f}" r="1.700" fill="#5a2c22"/>'
    q=f(0,0);return s+sf(q[0]+3,q[1]+2,8,5,'#a02a24',.75,0)+brush([f(-16,-11),f(-17,0),f(-16,11)],2.6,.1,.1,INK,.8)+brush([f(16,-11),f(17,0),f(16,11)],2.6,.1,.1,INK,.8)
PIE=(([(540,712),(504,742),(482,786),(480,838)],7),([(672,710),(708,738),(732,782),(734,832)],7),([(452,664),(476,684),(510,690),(546,682)],5),([(652,684),(690,694),(728,686),(750,664)],5),([(464,682),(488,703),(520,707)],4),([(678,706),(708,707),(736,692)],4),([(440,612),(420,602),(402,606)],4.4),([(442,634),(420,634),(400,644)],4.4),([(764,614),(786,602),(804,606)],4.4),([(762,638),(784,638),(804,648)],4.4),([(542,700),(536,720),(550,737),(568,735)],5.4),([(670,698),(676,718),(663,735),(645,733)],5.4),([(548,874),(602,864),(656,874)],6),([(604,886),(602,906)],5),([(536,880),(540,930),(532,980)],6),([(584,912),(588,950),(582,990)],5),([(652,908),(646,950),(654,990)],5),([(676,884),(668,930),(678,980)],6),([(442,588),(486,578),(530,594),(560,612)],8),([(764,588),(716,578),(670,592),(640,612)],8))
def segni():   # la china sulla faccia, dentro la sagoma
    s=''
    for k,z in enumerate((1.40,1.78,2.16)):
        P=[(CX+RX*(.93-.03*k)*math.cos(g),CY+RY*z*math.sin(g)+4*math.sin(g*9+k)) for g in np.linspace(math.pi*(.93-.05*k),math.pi*(.07+.05*k),17)];s+=brush(P[:8],5.4,.25,.35,INK,.9)+brush(P[9:],5.4,.3,.2,INK,.9)
    for P,w in CREPE:   # bordi delle crepe
        for o in(-1,1):s+=brush([(x+o*(w*.92)*(1-i/(len(P)+1))+1,y+1) for i,(x,y) in enumerate(P)],2.8,.05,.5,INK,.9)
    for q,w in PIE:s+=brush(q,w,.2,.45,INK,.95)
    s+=shape([(572,728),(582,719),(596,725),(592,736),(580,738)],'#0c050c')+shape([(618,725),(631,718),(643,727),(634,737),(622,735)],'#0c050c')+brush([(590,738),(607,745),(624,737)],4.6,.2,.2)+brush([(598,752),(596,766)],3.6,.1,.7)+brush([(616,751),(619,765)],3.6,.1,.7)
    for x,y,a in BUCHE:
        el=lambda g,z=1.:(x+a*z*math.cos(g),y+a*.8*z*math.sin(g));s+=brush([el(g) for g in np.linspace(-3.3,.25,9)],min(5,2.2+a*.13),.3,.3)
        for j in range(int(a/3)):g=-2.9+j*2.7/max(1,int(a/3));s+=brush([el(g,.95),el(g,.70),el(g+.1,.42)],2.6,.03,.9)
        s+=brush([el(g,1.02) for g in np.linspace(.5,2.6,7)],2.,.3,.3,'#eef0ff',.7)
    # tratteggio nel lato in ombra: segue la guancia
    R=random.Random(3)
    for k in range(38):
        t=k/37;y=470+t*380;x=float(np.interp(y,[436,498,556,608,660,712,764,820,868],[820,810,804,824,830,808,790,770,724]))-4;l=R.uniform(18,46)*(1 if k%3 else 1.35);s+=brush([(x,y),(x-l*.5,y+3+t*3),(x-l,y+8+t*7)],4.6,.03,.9)
    for k in range(20):t=k/19;y=600+t*230;x=float(np.interp(y,[560,614,664,716,770,826],[398,378,382,408,414,432]))+4;l=R.uniform(9,22);s+=brush([(x,y),(x+l*.5,y+3),(x+l,y+7)],3.8,.03,.9,INK,.85)
    for k in range(11):   # l'ombra del mento gira attorno al collo
        y=908+k*5.6;l=R.uniform(34,74)*(1-.03*k);s+=brush([(690,y-6),(690-l*.45,y+1),(690-l,y+3)],4.4,.03,.9)
        if k%2:l=R.uniform(12,28);s+=brush([(522,y-4),(522+l*.5,y+1),(522+l,y+3)],3.6,.03,.9,INK,.85)
    for k in range(3):s+=brush([(560+k*9,908+k*5),(604,916+k*5.4),(648-k*8,908+k*5)],4.2-k*.7,.3,.3,INK,.85)
    return clip(cr(FR[1:-1]+[(821,458)]+TE[::-1][1:],True,4),s)
# ═══ LE FOGLIE: grasse, coi crateri anche loro. Nascono dal collo, dentro la polvere
FOG=[([(548,948),(482,884),(396,862),(306,888),(222,972)],84,1),([(654,950),(722,872),(806,846),(884,872),(930,940)],76,-1),([(560,964),(500,936),(436,944),(388,984),(362,1046)],62,1),([(644,962),(724,944),(806,966),(866,1012),(884,1066)],66,-1)]
def foglia(i):
    P,W,l=FOG[i];w=lambda t:W*(.34+.70*math.sin(min(1,t*1.12+.06)*math.pi)**.8)*(1-t**5*.75) if t<.97 else W*.16;H,m,t,u=tubo_h(P,w,.62);H=np.maximum(H,0);solco(H,P,4,9,4,.05,.2);C_=cr(P,False);s='';B=[]
    for k in range(9):
        g=.24+k*.075;a=at(C_,g);v=((-1)**k)*.46*w(g)*.5;b=at(C_,g+.02);dx,dy=b[0]-a[0],b[1]-a[1];n=math.hypot(dx,dy);B.append((a[0]-dy/n*v,a[1]+dx/n*v,Q.uniform(5,10)*W/80))
    for x,y,a in B:q=np.hypot((XX-x)/a,(YY-y)/(a*.8));H+=-a*.8*np.clip(1-q**2.4,0,1)+a*.34*np.exp(-((q-1.15)/.22)**2)
    H+=rm_(9,400+i)*1.6+rm_(3,410+i)*.7;p=fondi(('#b0c4a0','#4c6e62','#12202c'),('#8fa0c0','#46507c','#161630'),np.clip(.35+.4*rm_(30,420+i)+.4*sm(.45,1.,t),0,1));p=fondi(p,CARNE,sm(.86,.99,t)*.8);C=luci(riempi(H,m),p,base=.36,forza=.60,cavo=.03,seme=430+i,bagno=.22,luc=20,viola=.22);C=C*(1-(.55*sm(.20,.02,t))[...,None]);s+=posa(C,m,8,440+i,(8,16,11,.6))+brush(P[:-1]+[at(C_,.93)],5.4,.05,.5)
    for x,y,a in B:s+=brush([(x+a*math.cos(g),y+a*.8*math.sin(g)) for g in np.linspace(-3.3,.3,8)],2.8,.3,.3)
    zf=min(1,W/62)
    for k in range(24):   # tratteggio sul lato sotto, piu' rado e fine sulle foglie piccole
        if zf<1 and (k%2 or k>19):continue
        g=.10+k*.034;a=at(C_,g);b=at(C_,g+.02);dx,dy=b[0]-a[0],b[1]-a[1];n=math.hypot(dx,dy);nx,ny=-dy/n,dx/n
        if ny<0:nx,ny=-nx,-ny
        v=w(g)*(.49-.12*(k%3));e=Q.uniform(16,34)*zf;s+=brush([(a[0]+nx*v,a[1]+ny*v),(a[0]+nx*(v-5)+dx/n*e*.5,a[1]+ny*(v-5)+dy/n*e*.5),(a[0]+nx*(v-8)+dx/n*e,a[1]+ny*(v-8)+dy/n*e)],3.6*zf*zf,.25,.7)
    return s
# ═══ LA PARABOLA, piena di polvere
PX,PY,PRX,PRY=600.,972.,338.,62.;SCRITTO=12;LUCE=('#ffb090','#d42e1c','#4a0a12')   # quante lettere ha gia' scritto; la spia del ricevitore
SMAL=('#dfe0e4','#8c8a9c','#262238')
def dietro():   # l'orlo di dietro e il braccio
    s='';r=np.hypot((XX-PX)/PRX,(YY-PY)/PRY);m=np.clip((1-r)*PRY+.5,0,1);s+=posa(luci(rm_(10,500)*2+(YY-PY)*.2,fondi(SMAL,RUGG,np.clip(.2+.4*rm_(24,501),0,1)),base=.22,forza=.5,seme=502),m,9,503,None);return s
def polvere():
    r=np.hypot((XX-PX)/(PRX-20),(YY-PY-4)/(PRY-9));an=np.arctan2(YY-PY,XX-PX);m=np.clip((1-r)*(PRY-9)+.5,0,1);H=26*np.exp(-((XX-602)/150)**2-((YY-962)/36)**2)+rm_(14,510)*4+rm_(5,511)*2.4+rm_(2,512)*1.4;B=[(382,976,22),(452,1002,15),(776,1000,24),(838,970,14),(330,962,9),(700,1012,9),(536,1012,10)]
    for x,y,a in B:q=np.hypot((XX-x)/a,(YY-y)/(a*.42));H+=-a*.7*np.clip(1-q**2.4,0,1)+a*.34*np.exp(-((q-1.15)/.22)**2)
    C=luci(H,fondi(('#c8cce0','#6c7094','#1c1c36'),('#c8bcb8','#786a80','#241c34'),np.clip(.4+.4*rm_(40,513),0,1)),base=.36,forza=.62,cavo=.03,seme=514);C=C*(1-(.62*np.exp(-((XX-612)/130)**2-((YY-968)/26)**2)+.45*sm(.72,1.,r)*sm(PY+16,PY-26,YY))[...,None]);s=immagine(C,m)
    for x,y,a in B:s+=brush([(x+a*math.cos(g),y+a*.42*math.sin(g)) for g in np.linspace(-3.3,.3,8)],3.6,.3,.3)
    for _ in range(80):g=Q.uniform(0,6.28);z=Q.uniform(.45,.97)**.6;x,y=PX+(PRX-26)*z*math.cos(g),PY+4+(PRY-14)*z*math.sin(g);s+=f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{Q.uniform(1.2,2.8):.1f}" fill="{INK}" opacity=".8"/>'
    return s
def cumulo():   # la polvere che risale attorno al collo e alle foglie: gli attacchi stanno sotto
    P=[(420,1000),(462,986),(498,968),(528,954),(556,961),(584,950),(612,957),(642,949),(672,959),(702,966),(740,984),(786,1000)];m=masc(cr(P,False,6)+[(786,1040),(420,1040)]);cima=np.interp(XX,[x for x,_ in cr(P,False,6)],[y for _,y in cr(P,False,6)]).astype(np.float32);z=np.clip(YY-cima,0,80);H=22*(1-np.exp(-z/9))-z*.30+rm_(12,520)*3.4+rm_(5,523)*2.2+rm_(2.2,521)*1.4
    C=luci(H,fondi(('#c8cce0','#6c7094','#1c1c36'),('#c8bcb8','#786a80','#241c34'),np.clip(.4+.4*rm_(40,513),0,1)),base=.34,forza=.62,cavo=.03,seme=522);s=immagine(C,m*sm(46,16,z)*np.clip((XX-424)/34,0,1)*np.clip((782-XX)/34,0,1))+brush(P[1:-1],5.4,.30,.30,INK,.92)
    for k in range(16):x=478+k*17+5*math.sin(k*3);y=float(np.interp(x,[a for a,_ in P],[b for _,b in P]))+12+9*abs(math.sin(k*1.7));l=9+9*abs(math.sin(k*2.2));s+=brush([(x-l,y+2),(x,y),(x+l,y+3)],3,.3,.7,INK,.75)
    for k in range(26):x=Q.uniform(470,744);y=float(np.interp(x,[a for a,_ in P],[b for _,b in P]))+Q.uniform(8,34);s+=f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{Q.uniform(1.2,2.6):.1f}" fill="{INK}" opacity=".8"/>'
    for x,y,a in((506,1004,8),(694,1002,10),(478,998,5),(724,996,5)):s+=sf(x+3,y+5,a*1.4,a*.6,'#0c0818',.7,0)+shape([(x-a,y),(x-a*.6,y-a*.8),(x+a*.2,y-a),(x+a,y-a*.3),(x+a*.8,y+a*.4),(x-a*.5,y+a*.4)],'#8f94b8',f'stroke="{INK}" stroke-width="3.500"')+brush([(x-a*.5,y-a*.5),(x+a*.2,y-a*.7)],2.4,.2,.4,'#eef0ff',.9)
    return s
def parabola():
    s='';n=40;top=[(PX+PRX*math.cos(g),PY+PRY*math.sin(g)) for g in np.linspace(math.pi,0,n)];f=lambda k:(PX+PRX*(1-abs(k))**.0*k,0);giu=[(PX+PRX*math.cos(g),PY+8+150*math.sin(g)**.85) for g in np.linspace(0,math.pi,n)]
    giu=[(x,min(y,1122+1.5*math.sin(x*.05))) for x,y in giu];m=masc(top+giu);u=(XX-PX)/PRX;v=np.clip((YY-PY)/150,0,1.1);H=np.sqrt(np.clip(1-u*u*.98,0,1))*150-v*v*90+rm_(30,530)*5+rm_(5,531)*1.1
    for k in range(-4,5):   # le costole della parabola, che convergono sotto
        a=k*.235;P=[(PX+PRX*math.sin(a*1.5)*(1-.0*t)*(1-.55*t),PY+PRY*math.cos(a*1.5)+t*(150-PRY*math.cos(a*1.5)+10)) for t in np.linspace(.02,1,6)];solco(H,P,4,9,4,.05,.05)
    for x,y,a in((388,1046,34),(842,1064,28)):bozza(H,x,y,a,a*.7,-15)
    ru=np.clip(-.05+.55*rm_(36,532)+.75*sm(1070,1124,YY)+.4*np.exp(-((YY-PY-PRY*np.sqrt(np.clip(1-u*u,0,1))-12)/14)**2),0,1);C=luci(riempi(H,m),fondi(SMAL,RUGG,ru),base=.35,forza=.60,cavo=.020,seme=533,bagno=.22,luc=18,viola=.26);s+=posa(C,m,10,534,(8,12,12,.5))
    for k in range(-4,5):a=k*.235;P=[(PX+PRX*math.sin(a*1.5)*(1-.55*t),PY+PRY*math.cos(a*1.5)+t*(150-PRY*math.cos(a*1.5)+10)) for t in np.linspace(.12,.92,6)];s+=brush(P,3.6,.3,.5,INK,.75) if abs(k)>2 else ''
    H2,m2,t,u2=tubo_h(top,lambda t:25,.8,3);s+=posa(luci(np.maximum(H2,0)+rm_(8,540)*1.4,fondi(SMAL,RUGG,np.clip(.1+.6*rm_(20,541),0,1)),base=.42,forza=.60,seme=542,bagno=.35,luc=20,viola=.2),m2,7,543,(3,9,6,.6))   # il bordo
    for k in range(9):g=math.pi*(.07+.1075*k);x,y=PX+PRX*math.cos(g),PY+PRY*math.sin(g);s+=f'<circle cx="{x:.1f}" cy="{y:.1f}" r="7" fill="{INK}"/><circle cx="{x-1:.1f}" cy="{y-1.4:.1f}" r="4.400" fill="#c8a48a"/>'
    # la scritta, sulla curva
    w=22.5;t='NON E NIENTE';x0=PX-w*len(t)/2+4
    def dove(a,b):x=x0+a*w;q=(x-PX)/PRX;return (x,PY+PRY*math.sqrt(max(0,1-q*q))+30+b*31)
    L=scritta(t[:SCRITTO],dove,6.4,1);q=dove(4.62,-.42);s+=L.replace('#efe4cc','#c8442c')+(brush([(q[0]+1,q[1]+2),(q[0]-9,q[1]-6)],12,.05,.05)+brush([(q[0],q[1]+1),(q[0]-8,q[1]-5)],6,.05,.1,'#c8442c') if SCRITTO>4 else '')   # E con l'accento
    for x,y,l in((452,1080,26),(470,1086,18),(716,1090,30),(772,1072,20),(350,1040,16)):s+=brush([(x,y),(x+1,y+l*.5),(x,y+l)],5,.05,.8,'#7a3a20',.8)
    R=random.Random(6)
    for k in range(34):   # tratteggio a destra e sotto
        g=.10+k*.028;x,y=PX+PRX*math.cos(g)*.985,PY+12+146*math.sin(g)**.85;y=min(y,1118);l=R.uniform(18,52);s+=brush([(x,y),(x-l*.5,y-1),(x-l,y-5)],4.6,.03,.9)
    for k in range(30):x=R.uniform(400,790);y=1117-R.uniform(0,16)*R.random();l=R.uniform(14,40);s+=brush([(x-l,y-1),(x,y),(x+l,y-1)],3.4,.4,.4,INK,.9)
    return s
def braccio():   # il ricevitore, storto: ascolta ancora, ma nessuno chiama
    f=lambda x,y:(1040+x*.88-y*.47,800+x*.47+y*.88)   # inclinato verso di lei
    filo=[f(40,6),(1102,850),(1096,908),(1050,946),(1036,980),(990,1004),(930,1016)];s=brush(filo,11,.5,.5,INK)+brush(filo,5.5,.5,.5,'#5a3048')+brush([(x-1,y-1.5) for x,y in filo],1.8,.3,.3,'#c890a0',.8)
    H,m,t,u=tubo_h([(912,1000),(980,976),(1036,908),(1046,826)],lambda t:23-4*t+(5 if abs(t-.55)<.05 else 0),.9);H=np.maximum(H,0);solco(H,[(1020,936),(1040,948)],4,9,4,.05,.05);s+=posa(luci(H+rm_(6,550)*1.6+rm_(2.4,554)*.8,fondi(FERRO,RUGG,np.clip(.35+.55*rm_(18,551),0,1)),base=.30,forza=.66,seme=552,viola=.24),m,8,553,(6,12,10,.5))
    for k in range(15):q=at(cr([(912,1000),(980,976),(1036,908),(1046,826)],False),.16+k*.052);s+=brush([(q[0]+10,q[1]+3),(q[0]+3,q[1]+5),(q[0]-6,q[1]+4)],3.4,.03,.9)
    P=[f(*q) for q in((-28,-24),(6,-22),(38,-24),(46,-14),(46,16),(36,25),(4,23),(-28,25))];m=masc(cr(P,True,4));H=gonfia(m,28,260)+rm_(6,555)*1.4
    for x in(4,15,26):solco(H,[f(x,-26),f(x+3,0),f(x,26)],3,8,3,0,0)
    s+=posa(luci(H,fondi(SMAL,RUGG,np.clip(.16+.55*rm_(16,556),0,1)),base=.32,forza=.64,seme=557,bagno=.26,luc=20,viola=.24),m,8,558,(6,10,8,.5))
    for x in(4,15,26):s+=brush([f(x,-22),f(x+3,0),f(x,23)],3.4,.2,.2,INK,.85)
    for k in range(9):s+=brush([f(40-k*7,23),f(37-k*7,16),f(36-k*7,8+3*(k%2))],3.4,.03,.9)
    P=[f(*q) for q in((-26,-22),(-52,-36),(-60,-14),(-60,14),(-52,37),(-26,23))];m=masc(cr(P,True,4));s+=posa(luci(gonfia(m,22,200)+rm_(5,560)*1.4,fondi(SMAL,RUGG,np.clip(.3+.5*rm_(14,561),0,1)),base=.30,forza=.64,seme=562,viola=.22),m,7,563,(4,8,7,.5))   # la tromba
    a=math.atan2(.47,.88);X,Y=XX-f(-55,0)[0],YY-f(-55,0)[1];u,v=X*math.cos(a)+Y*math.sin(a),-X*math.sin(a)+Y*math.cos(a);r=np.hypot(u/12,v/33);m=np.clip((1-r)*12+.5,0,1);s+=posa(rampa(('#6a5468','#2a1c34','#08060e'),np.clip(.15+.7*r*(v>0)-.2*r*(v<0),0,1)),m,6,564,None)
    for z in(-18,-6,6,18):s+=brush([f(-63,z),f(-55,z+1),f(-46,z)],2.8,.2,.2,'#a890a8',.8)   # la griglia
    c=f(18,-31);r=np.hypot((XX-c[0])/12,(YY-c[1])/11);m=np.clip((1-r)*11+.5,0,1);s+=posa(rampa(LUCE,np.clip(1-r*.75,0,1)),m,6,559,None)+sf(c[0]-3.5,c[1]-3.5,4,2.6,'#fff',.85,0)
    for x,y in((-34,-24),(-34,24)):q=f(x,y*.8);s+=f'<circle cx="{q[0]:.1f}" cy="{q[1]:.1f}" r="4.600" fill="{INK}"/><circle cx="{q[0]-.8:.1f}" cy="{q[1]-1:.1f}" r="2.600" fill="#c8a48a"/>'
    return s
PARTI=[dietro,polvere,braccio,corona,meteorite,testa,occhi,bocca,segni,orlo,cerotto,lambda:foglia(0),lambda:foglia(1),lambda:foglia(2),lambda:foglia(3),cumulo,parabola]
def fai(k):
    import pezzi;pezzi.nid[0]=4000000+k*3000;random.seed(900+k);Q.seed(950+k);return PARTI[k]()
if __name__=='__main__':
    from multiprocessing import Pool
    with Pool(4) as p:salva('strati/crateria.svg',1200,1200,''.join(p.map(fai,range(len(PARTI)),chunksize=1)))
