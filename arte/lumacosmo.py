# Lumacosmo: il postino piu' vecchio del palazzo. Consegna sempre, prima o poi. Il guscio e' consumato, e dove si e' rotto si vede che dentro c'e' il cielo
from rilievo import *
import sys
T_=open('micelio.py').read();DEF=T_[T_.index("DEF='")+5:];DEF=DEF[:DEF.index("<linearGradient")];random.seed(909)
_n=[0]
def clip(D,c):_n[0]+=1;i=f'k{_n[0]}';return f'<clipPath id="{i}"><path d="{path(D)}"/></clipPath><g clip-path="url(#{i})">{c}</g>'
def sf(x,y,rx,ry,c,op=1,b=1):return f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="{c}" opacity="{op}" filter="url(#b{b})"/>'
# ═══ IL GUSCIO: una spirale che cresce di W a ogni giro; l'altezza e' il tubo piu' la cupola
CX,CY,RM,WG,AE,SX=796,456,440,1.84,132,.93
def raggio(th):return RM*WG**((th-AE)/360)   # th in gradi, cresce in senso orario fino ad AE
def spirale():
    x,y=(XX-CX)/SX,YY-CY;x=x+rumore((N,N),60,3)*3;y=y+rumore((N,N),60,4)*3;ro=np.hypot(x,y)+1e-3;a=np.degrees(np.arctan2(y,x));tn=AE+360*np.log(ro/RM)/math.log(WG)   # angolo totale a cui l'orlo passa per questo raggio
    k=np.ceil((tn-a)/360);th=a+360*k;fuori=raggio(th)-ro;Ro=raggio(th);Ri=raggio(th-360);u=((ro-Ri)/(Ro-Ri))*2-1   # -1 = sutura interna, 1 = orlo
    dentro=np.clip((AE-th)/.4+.5,0,1);return ro,a,th,u,(Ro-Ri)/2,dentro
def P(th,u):   # punto sul guscio
    Ro,Ri=raggio(th),raggio(th-360);r=Ri+(Ro-Ri)*(u+1)/2;return (CX+SX*r*math.cos(math.radians(th)),CY+r*math.sin(math.radians(th)))
OC,PE,GE=('#f4dfa8','#a5813f','#38202c'),('#94606a','#4e2c46','#1c0f22'),('#fbf3dc','#b9ab90','#4a3a4c')
MU=('#b4bd5c','#5f6d2c','#1c2018')
def _pb(a,k,q):r=raggio(a)*k+raggio(a-360)*q;return (CX+SX*r*math.cos(math.radians(a)),CY+r*math.sin(math.radians(a)))
BUCO=[_pb(*q) for q in((-88,.80,0),(-79,.90,0),(-72,.84,0),(-62,.93,0),(-53,.91,0),(-46,.955,0),(-37,.90,0),(-29,.93,0),(-21,.86,0),(-15,.89,0),(-7,.78,0),(-3,.70,0),(-9,0,1.10),(-17,0,1.14),(-23,0,.92),(-31,0,.84),(-38,0,.66),(-47,0,.70),(-52,0,.90),(-60,0,.96),(-66,0,1.16),(-75,0,1.10),(-83,0,1.24))]
def guscio():
    ro,a,th,u,b,D=spirale();sag=D*np.clip((1-u)*b*.9,0,1);sag=np.where(ro<6,1,sag);sag=sfoca(sag,1)
    cv=th+16*u+20*u*u;rn=np.random.default_rng(5)   # linee di crescita, curvate come l'orlo
    H=np.clip(1-u*u,0,1)**.62*b*.98+150*(1-np.clip(ro/RM,0,1.05)**1.5);r1=rumore((N,N),5,8);am=np.clip(b/70,.10,1.2)
    H+=am*(1.5*np.sin(np.radians(cv*31)+r1*.5)+1.1*np.sin(np.radians(cv*53+40*np.sin(np.radians(cv*3)))+r1)+1.6*np.sin(np.radians(cv*11+60*np.sin(np.radians(cv*2)))))*(1-np.abs(u)**4)
    so=[]   # arresti di crescita: gli anni brutti
    for t0 in(118,96,61,33,12,-22,-41,-83,-118,-160,-197,-246,-300,-352,-410,-470):
        t0+=rn.uniform(-4,4);d=(cv-t0)*b/57*1.4;H-=am*5*np.exp(-(d/4.5)**2);H+=am*4*np.exp(-((d+9)/6)**2);so.append(t0)
    for _ in range(70):   # ammaccature e scheggiature
        t0,u0=rn.uniform(-330,128),rn.uniform(-.8,.8);x,y=P(t0,u0);r=rn.uniform(4,15)*(.5+raggio(t0)/RM);bozza(H,x,y,r,r*rn.uniform(.5,1),-rn.uniform(1.5,5),rn.uniform(0,180),4)
    H+=rumore((N,N),14,21)*1.6+rumore((N,N),3,22)*.35;H=sfoca(np.where(sag>.02,H,0),1)
    m=lambda s,q:rumore((N,N),s,q)
    fa=np.exp(-(((u+.40+.03*m(20,31))/.13)**2)**1.6)+.95*np.exp(-(((u-.36+.04*m(20,32))/.20)**2)**1.6)+.55*np.exp(-(((u-.03)/.035)**2)**1.4)
    fa=fa*np.clip(.86+.35*np.sin(np.radians(cv*17)+m(8,33)*.8)+.25*m(12,34),0,1)   # fasce a trattini, come nelle chiocciole vere
    chi=np.clip(.75*m(34,41)+.45*m(9,42)-.62+.7*np.clip((ro-300)/160,-.6,1),0,1);chi=np.clip(chi*2.2,0,1)   # dove la pellicola e' saltata resta il gesso
    mus=np.clip((np.abs(u)-.70)/.24,0,1)*np.clip(.55+.7*m(16,51),0,1)*np.clip((YY-250)/300,.15,1)
    pal=fondi(fondi(fondi(OC,('#e8b878','#8a5638','#33182a'),np.clip(.5+.5*m(40,61),0,1)*.7),PE,np.clip(fa,0,1)*.92),GE,chi*.86);pal=fondi(pal,MU,mus*.85)
    C=luci(H,pal,base=.40,forza=.60,cavo=.034,bagno=.34,luc=30,verde=.75,scuro=.16*np.clip((YY-640)/260,0,1)+.10*np.clip((520-XX)/160,0,1))
    s=immagine(np.zeros((N,N,3),np.float32)+esa(INK),np.clip(sfoca(sag,7)*7-.9,0,1))+immagine(C,sag,1)
    # china: sutura che si assottiglia verso il centro, tratteggio che segue la crescita
    def curva(t0,t1,u_,n=60):return [P(t0+(t1-t0)*k/n,u_) for k in range(n+1)]
    for i,t0 in enumerate(range(-560,AE-360,40)):   # la sutura: la si disegna a tratti, ognuno col suo spessore
        w=2.2+8.5*raggio(t0)/raggio(AE-360);s+=brush(curva(t0-4,t0+44,1.0,12),w,.10,.10,mn=.8)
    R=random.Random(4)
    for t0 in so:
        for q in range(2):u0,u1=R.uniform(-.92,-.5),R.uniform(.3,.95);s+=brush([P(t0+q*3-16*v-20*v*v,v) for v in np.linspace(u0,u1,9)],R.uniform(2.4,4.8)*(.45+.6*raggio(t0)/RM),.3,.5,INK,.72)
    for _ in range(230):   # ombra a tratti sotto ogni giro
        t0=R.uniform(-500,130);r=raggio(t0)/RM;sc=math.sin(math.radians(t0+35));
        if sc<.05 and R.random()<.8:continue
        u1=1-R.uniform(.02,.06);u0=u1-R.uniform(.16,.55)*(.5+.5*max(0,sc));s+=brush([P(t0-16*v-20*v*v+30,v) for v in np.linspace(u1,u0,6)],R.uniform(2.6,5)*(.4+.7*r),.05,.8,INK,.8)
    return s,sag
def cielo():   # quello che c'e' dentro: scuro, profondo, con una galassia di taglio e due calzini in orbita
    x,y=XX-958,YY-300;f=lambda s,q:rumore((N,N),s,q);neb=np.clip(.5+.42*f(46,71)+.25*f(18,72)+.12*f(7,73),0,1);n2=np.clip(.5+.5*f(38,74)+.2*f(12,75),0,1)
    C=np.zeros((N,N,3),np.float32)+esa('#0b0720');C+=(.30+.70*neb[...,None])**2*esa('#5a28b8')*1.0+np.clip(n2-.45,0,1)[...,None]*esa('#c0449a')*.85+np.clip(.45-n2,0,1)[...,None]*esa('#1a6a8c')*.5
    g=math.radians(46);X=x*math.cos(g)+y*math.sin(g);Y=(-x*math.sin(g)+y*math.cos(g))/.44;r=np.hypot(X,Y);an=np.arctan2(Y,X);br=np.cos(2*(an-3.1*np.log(r/16+.35)));pol=np.clip(.62+.30*f(5,81)+.25*f(12,82),0,1.4)
    I=np.exp(-r/52)*(.35+.95*np.clip(br,0,1)**1.3)*pol+1.5*np.exp(-(r/13)**2)+.5*np.exp(-(r/28)**2);I=I*np.clip((150-r)/50,0,1);ca=np.clip(1-r/70,0,1)[...,None];C=C*(1-np.clip(I*.4,0,.7))[...,None]+I[...,None]*(esa('#ffe2a8')*ca+esa('#a890ff')*(1-ca))*1.25
    rn=np.random.default_rng(12)
    for _ in range(700):
        a,b=int(rn.uniform(800,1130)),int(rn.uniform(150,470));k=rn.random()**5;e=rn.uniform(.6,1.0)+k*1.7;q=np.s_[b-9:b+10,a-9:a+10];d=np.exp(-((XX[q]-a)**2+(YY[q]-b)**2)/(2*e*e))[...,None]*(.35+k*1.2);C[q]+=d*esa(('#ffffff','#ffe8c0','#c8d0ff','#ffc8e8')[int(rn.integers(4))])
    return np.clip(C,0,1)
def stella(x,y,r,c='#fff6dc'):return sf(x,y,r*.9,r*.9,'#b89cff',.6,0)+f'<path d="M{x} {y-r}Q{x+r*.09} {y-r*.09} {x+r} {y}Q{x+r*.09} {y+r*.09} {x} {y+r}Q{x-r*.09} {y+r*.09} {x-r} {y}Q{x-r*.09} {y-r*.09} {x} {y-r}Z" fill="{c}"/>'
def calzino(x,y,r,z,c1,c2,c3):   # calzino spaiato alla deriva
    G=[(-13,-34),(12,-35),(13,-8),(16,6),(36,12),(45,22),(39,33),(18,34),(-4,28),(-15,12),(-14,-10)];Q=cr(G,True,8);b=''
    for k in range(5):b+=brush([(-18,-20+k*13),(0,-18+k*13),(20,-21+k*13)],6,.05,.05,c2,mn=.8)
    b+=shape([(24,8),(50,16),(46,38),(26,36)],c3)+shape([(-18,10),(-4,14),(2,30),(-14,30)],c3)+brush([(-8,-32),(-9,-6),(-5,14)],5,.2,.5,'#ffffff',.35)+brush([(12,-28),(12,-4),(20,14),(40,24)],8,.2,.3,'#14081e',.55)
    b+=''.join(brush([(-12+i*4.4,-35),(-12+i*4.4,-25)],1.8,.1,.1,'#1a0c22',.7) for i in range(6))
    return f'<g transform="translate({x} {y}) rotate({r}) scale({z})"><path d="{path(Q)}" fill="{INK}" stroke="{INK}" stroke-width="9" stroke-linejoin="round"/>'+clip(Q,f'<path d="{path(Q)}" fill="{c1}"/>'+b)+'</g>'
def apre():
    R=random.Random(8);J=[]   # orlo scheggiato
    for (x,y),(x1,y1) in zip(BUCO,BUCO[1:]+BUCO[:1]):
        for k in range(3):t=k/3;J.append((x+(x1-x)*t+R.uniform(-3.4,3.4),y+(y1-y)*t+R.uniform(-3.4,3.4)))
    m=masc(J);dx,dy=-9,-13;fo=np.roll(np.roll(m,dy,0),dx,1)*m;fo=fo*np.roll(np.roll(m,dy//2,0),dx//2,1);sp=m-fo   # spessore del guscio: si vede dalla parte illuminata, in basso a destra
    return J,m,fo,sp,dx,dy
def buco():
    J,m,fo,sp,dx,dy=apre()
    s=immagine(cielo()*(1-.75*np.clip(sfoca(1-fo,11)*1.5-.05,0,1))[...,None],m);v=''.join((stella(930,214,15),stella(1040,300,13),stella(912,322,12),stella(996,392,10),stella(846,206,9),stella(990,226,8)))
    v+=calzino(884,238,-30,.66,'#b8483a','#e8c070','#2f7f78')+calzino(1024,366,140,.66,'#5c7f86','#d8e0d0','#c8a040');s+=clip([tuple(q) for q in J],v)
    st=np.clip(.62+.22*rumore((N,N),5,91)+.20*np.sin((XX*.5+YY)*.55),0,1);s+=immagine(rampa(('#fff4d6','#c9a878','#5a3a48'),st),np.clip(sp,0,1)*m)
    A=[(x,y) for x,y in J];n=len(A)
    s+=''.join(brush(A[i:i+7],5.5,.05,.05,mn=.7) for i in range(0,n,5))+brush(A[-4:]+A[:4],5.5,.1,.1)
    I=[(x+dx,y+dy) for x,y in J];s+=''.join(brush([I[(i+j)%n] for j in range(5)],3,.1,.1,INK,.8) for i in range(int(n*.40),int(n*.80),3))
    B=[tuple(q) for q in BUCO];v=lambda i,*d:[B[i]]+[(B[i][0]+a,B[i][1]+b) for a,b in d]
    for P_,w in((v(0,(-24,-10),(-40,14),(-66,18),(-88,44)),6.5),([(B[0][0]-40,B[0][1]+14),(B[0][0]-50,B[0][1]-8),(B[0][0]-72,B[0][1]-14)],4),(v(12,(12,22),(4,50),(22,78),(14,112),(26,140)),7.5),([(B[12][0]+22,B[12][1]+78),(B[12][0]+44,B[12][1]+88),(B[12][0]+52,B[12][1]+112)],4.5),(v(16,(-20,14),(-24,40),(-50,52),(-58,80)),6.5),([(B[16][0]-24,B[16][1]+40),(B[16][0]-6,B[16][1]+58),(B[16][0]-10,B[16][1]+78)],4),(v(8,(10,10),(8,26)),4)):
        s+=brush([(x+2,y+4) for x,y in P_],w*.8,.05,.6,'#fff0c8',.55)+brush(P_,w,.03,.7,j=.2)
    return s,m
GOCCE=((398,[(1004,388),(1008,440),(1016,500),(1012,560),(1018,612)],lambda t:72-52*min(1,t/.50)**.62+17*float(sm(.72,.95,t))),(396,[(1040,382),(1044,420),(1052,462),(1050,496)],lambda t:58-40*min(1,t/.55)**.62+13*float(sm(.7,.95,t))),(374,[(968,366),(970,416),(966,458),(968,476)],lambda t:60-41*min(1,t/.55)**.62+9*float(sm(.7,.95,t))))   # riga dell'orlo da cui parte, curva, larghezza
def colata():   # dal buco cola un po' di cielo: denso, lucido, con le stelle dentro. E' la sua scia
    H=np.full((N,N),-1e3,np.float32);M=np.zeros((N,N),np.float32);V,F=M.copy(),M.copy()
    for y0,P,w in GOCCE:
        h,m,t,u=tubo_h(P,w,.8);H=somma(H,np.where(m>0,h+6,-1e3),9);M=np.maximum(M,m);V=np.maximum(V,m);F=np.maximum(F,np.clip(sfoca(m,5)*7-.9,0,1))
    dn=sm(.45,.98,sfoca(apre()[2],5));V=V*(1-dn);F=F*(1-sm(.10,.5,dn))   # dentro il buco la goccia e' ancora cielo: diventa goccia scavalcando l'orlo
    H=riempi(np.where(M>.02,np.maximum(H,0),0),M);C=np.roll(cielo(),(196,40),(0,1));l=normali(H);k=np.clip(l[0]*HV[0]+l[1]*HV[1]+l[2]*HV[2],0,1);d=np.clip(.62+.62*(l[0]*LU[0]+l[1]*LU[1]+l[2]*LU[2]-.55),.2,1.4)[...,None]
    C=(C*.8+esa('#5a34c0')*.55)*d;C=C+(1-C)*(np.clip(k,0,1)**44*.95)[...,None];C=C+(1-C)*(np.clip(l[0]*.7+l[1]*.7-.35,0,1)*.55)[...,None]*esa('#d08aff');rn=np.random.default_rng(3)
    s=ombra(V,6,10,6,.7)+immagine(np.zeros((N,N,3),np.float32)+esa(INK),F*(1-M))+immagine(C,V);v=''   # in alto e' ancora cielo: nessun bordo
    for x,y,r in((1010,452,1.8),(1016,482,1.3),(1010,520,1.6),(1018,592,2.2),(1008,602,1.3),(1050,470,1.7),(1046,486,1.2),(966,452,1.4)):v+=f'<circle cx="{x}" cy="{y}" r="{r+2}" fill="#c8a8ff" opacity=".5"/><circle cx="{x}" cy="{y}" r="{r}" fill="#fff8e8"/>'
    return s+v+stella(1016,566,7)
def maschera():   # il cielo: la finitura non lo tocca, le stelle restano puntini
    M=masc(BUCO)
    for y0,P,w in GOCCE:M=np.maximum(M,tubo_h(P,w,.8)[1])
    return np.clip(sfoca(M,2)*5-3.6,0,1)
def scrivi(n,s):open(f'strati/{n}.svg','w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 1200" width="1200" height="1200"><defs>{DEF}</defs>{s}</svg>');print(n,len(s)//1000,'KB')
# ═══ LA CARNE: testa, antenne e barbigli sono un volume solo
def riempi(H,m,s=6):
    k=sfoca(m,s);return np.where(m>.5,H,sfoca(H*m,s)/np.maximum(k,.02)*np.clip(k*9,0,1))
TESTA=[(486,298),(544,306),(596,334),(632,380),(646,440),(648,500),(662,556),(676,610),(672,660),(676,712),(694,764),(688,812),(664,850),(630,880),(586,902),(538,914),(486,918),(434,914),(384,902),(338,882),(302,854),(280,814),(276,766),(294,712),(300,660),(296,610),(312,556),(326,500),(328,440),(342,380),(378,334),(430,306)]
AN1=[(400,452),(388,360),(362,274),(312,200),(290,104)];AN2=[(566,452),(588,356),(636,280),(702,240),(752,276)]
w_an=lambda b,f,g:lambda t:b+(f-b)*min(1,t/.80)**.62+g*float(sm(.72,.95,t))
OCC=[(408,580,53,-4,-1),(566,578,52,5,1)]   # centro, mezza larghezza, inclinazione, da che parte sta l'angolo esterno
FRONTE=[([(350,414),(388,440),(428,432),(470,447),(520,434),(552,441)],8,15,9),([(338,462),(376,484),(430,468),(480,486),(534,464),(592,481),(638,452)],9,18,11),([(352,512),(396,510),(446,498)],7,13,7),([(474,516),(520,499),(580,511),(640,494)],8,16,8),([(562,420),(592,437),(618,414)],7,12,6),([(436,396),(486,405),(528,392)],6,9,6)]
VOLTO=[([(382,858),(370,874),(368,892)],8,9,-6),([(592,856),(604,870),(604,888)],8,9,6),([(466,520),(475,548),(462,582)],8,16,5),([(507,526),(499,550),(506,574)],7,13,-5),([(420,722),(394,752),(378,796),(377,840)],9,22,14),([(553,724),(580,752),(596,794),(594,836)],9,22,-14),([(318,640),(346,690),(350,750),(336,812)],9,20,-13),([(656,652),(630,694),(620,742),(634,800)],9,20,13),([(352,632),(376,676),(384,724)],6,9,-6),([(618,622),(600,668),(596,706)],6,9,6),([(330,668),(356,708),(362,760)],5,7,-4)]
def occhio_q(o,L):x,y,a,r,e=o;c,s=math.cos(math.radians(r)),math.sin(math.radians(r));return [(x+u*e*a*c-v*a*s,y+u*e*a*s+v*a*c) for u,v in L]   # u=+1 verso l'esterno
def aperto(o,k=1.,g=0,ira=0):   # l'apertura: la palpebra di sopra pesa, l'angolo esterno cade. g = quella di sotto che sale, ira = il sopracciglio che la schiaccia verso il naso
    su=[(-1.04,.12),(-.62,-.13*k+.05+.13*ira),(-.05,-.22*k+.08+.05*ira),(.55,-.10*k+.10-.03*ira),(1.08,.30)];gi=[(1.08,.30),(.6,.50-.10*g),(0,.52-.18*g),(-.62,.38-.12*g),(-1.04,.12)];return occhio_q(o,su),occhio_q(o,gi)
LAB=[(397,846),(424,830),(455,820),(486,824),(521,820),(550,830),(578,847)]   # la bocca chiusa
GIU_=[(550,830),(536,842),(512,851),(486,854),(461,851),(438,842),(424,830)]   # labbro di sotto a bocca aperta, da destra a sinistra
def muso(P,riso=0,giu=0):return [(x,y-riso*27*min(1.15,abs(x-486)/92)**1.7+riso*5+giu*max(0,1-((x-486)/86)**2)) for x,y in P]   # riso alza gli angoli, giu abbassa il labbro di sotto
def carne(ap=1.,bocca=0,g=0,riso=0,ira=0,chiusi=0,an=None):
    A_,B_=an or (AN1,AN2);m=masc(cr(TESTA,True));H=gonfia(m,136);b=lambda *a,**k:bozza(H,*a,**k)
    # ossa: arcata, zigomi, naso lungo, mento; poi il grasso che cade
    b(404,536,84,26,26,-8);b(570,534,84,26,26,8);b(486,480,40,60,8)
    for x,y,a,r,e in OCC:b(x,y+4,70,44,-38,r)
    b(360,652,56,34,30,28);b(612,650,56,34,30,-28);b(384,734,34,40,-20);b(590,732,34,40,-20);b(322,786,46,58,30,14);b(652,784,46,58,30,-14);b(486,628,25,100,40);b(486,576,17,46,8);b(486,662,30,26,8);b(484,722,46,42,52,e=2.6);b(438,738,25,24,32);b(532,737,25,24,32);b(486,790,92,28,16);b(486,884+bocca*10,58,30,26);b(404,838,34,26,-8);b(566,838,34,26,-8)
    for x,y,a,r,e in OCC:b(x,y,a,33,40,r,e=2.8)   # il globo sotto le palpebre
    for q in FRONTE+VOLTO:solco(H,*q,a=.25,b=.3)
    if riso>0:b(352,664,52,26,20*riso,24);b(620,662,52,26,20*riso,-24)   # le guance salgono
    if ira:b(438,548,44,15,22*ira,22);b(534,546,44,15,22*ira,-22);solco(H,[(456,506),(470,540),(466,580)],7,14*ira,6);solco(H,[(516,506),(504,540),(508,578)],7,14*ira,-6)
    for o in OCC:
        l=o[4];solco(H,occhio_q(o,[(-1.18,.20),(-.7,.70),(.05,.92),(.8,.80),(1.26,.40)]),7,14,-10*l);solco(H,occhio_q(o,[(-1.06,.66),(-.5,1.16),(.2,1.32),(.9,1.12),(1.24,.74)]),7,13,-10*l);solco(H,occhio_q(o,[(-.7,1.34),(0,1.62),(.8,1.46)]),6,8,-6*l);solco(H,occhio_q(o,[(-1.22,-.04),(-.8,-.48),(-.05,-.64),(.7,-.46),(1.36,.20)]),7,18,7*l)
        su,gi=aperto(o,ap*(1 if l<0 else .62),g,ira)
        if chiusi:solco(H,gi,5,15,-6*l,.15,.15)
        else:e=masc(cr(su)+cr(gi));H-=sfoca(e,2)*15
        for f in(.34,.56):solco(H,occhio_q(o,[(1.16,.34),(1.42,f),(1.66,f*1.5+.1)]),4,7,0,.1,.7)
    b(486,824,72,9,-14);solco(H,muso([(400,843),(426,829),(455,819),(486,823),(521,819),(549,829),(575,844)],riso),6,20,0,.18,.18);b(486,842+bocca*25,54,12,22);b(486,806,60,10,9);solco(H,muso([(444,868),(482,876),(526,869)],0,bocca*22),7,12,7)
    if riso:solco(H,[(388,800),(380,822),(386,846)],6,9*abs(riso),5);solco(H,[(586,800),(594,822),(588,846)],6,9*abs(riso),-5)
    if bocca:H-=sfoca(masc(cr(LAB[1:-1])+cr(GIU_)),2)*26
    for x in(452,470,488,506,524):solco(H,[(x-(486-x)*.05,770),(x,790),(x+(486-x)*.1,808)],4,5,0,.4,.3)   # labbro di vecchio
    A1,m1,t1,_=tubo_h(A_,w_an(112,42,16));A2,m2,t2,_=tubo_h(B_,w_an(112,40,16))
    for A,T,L in((A1,t1,370),(A2,t2,330)):   # grinze ad anello, sempre piu' fitte verso la punta
        A-=np.where(A>0,2.6*np.clip(np.sin(T**.8*L/4.1+rumore((N,N),12,17)*1.1),0,1)**2*sm(.12,.3,T)*(1-sm(.74,.86,T)),0)
    H=somma(H,np.where(m1>0,A1*.95+64-30*t1,-1e3),30);H=somma(H,np.where(m2>0,A2*.95+64-30*t2,-1e3),30)
    M=np.max([m,m1,m2],0);H=np.where(M>.02,np.maximum(H,-5),0);H0=H.copy()
    # granelli: file irregolari su antenne, cranio e guance basse, quasi niente su palpebre, naso e labbra
    ox=XX+.10*(YY-600)*np.sign(XX-486)*np.clip(np.abs(XX-486)/160,0,1);g,idg=squame(12.5,7,.86,1.22,.30,ox,YY);g=sfoca(g,1);z=np.ones((N,N),np.float32)
    for x,y,rx,ry in((408,586,92,62),(566,584,92,62),(486,706,72,78),(486,832,104,38),(486,620,36,90)):z*=1-.96*np.exp(-(((XX-x)/rx)**2+((YY-y)/ry)**2)**1.6)
    z*=1-.55*np.exp(-(((XX-486)/170)**2+((YY-690)/110)**2)**2);pu=np.maximum(m1*sm(.86,.93,t1),m2*sm(.86,.93,t2));z=z*(1-.8*pu)
    H=H+(g-1)*3.1*z*(.6+.7*idg)+rumore((N,N),3,5)*.25+rumore((N,N),9,6)*.9;an=np.maximum(m1*sm(.35,.95,t1),m2*sm(.35,.95,t2))
    return riempi(H,M),riempi(H0,M),M,g,idg,z,an
PC=('#e0d2a2','#857a52','#2b1f34');PR=('#ecc0a4','#a4675a','#401b36');PV=('#b6a2c8','#66507c','#21143a');PO=('#c6cb7c','#6a7236','#1f1f36')
def iride(o,k,look,i,g=0,ira=0):   # il cielo ce l'ha anche negli occhi
    x,y,a,r,e=o;su,gi=aperto(o,k,g,ira);E=cr(su)+cr(gi);cx,cy=x+look[0],y+look[1];ir=22.;R=random.Random(i);s=f'<path d="{path(E)}" fill="#d6c79c"/>'+sf(x+e*a*.8,y+10,20,22,'#8a5a5c',.75,0)+sf(x-e*a*.85,y+4,14,16,'#a8605c',.7,0)
    for _ in range(9):
        q=R.choice((-1,1));v=R.uniform(-.05,.42)*a;s+=brush([(x+q*a*1.02,y+v*.7+4),(x+q*a*.82,y+v),(x+q*a*.62,y+v+R.uniform(-5,5))],2.6,.1,.8,'#a83a32',.75)
    s+=f'<circle cx="{cx}" cy="{cy}" r="{ir+5}" fill="{INK}"/><circle cx="{cx}" cy="{cy}" r="{ir}" fill="#2c2076"/>'+sf(cx,cy+9,17,11,'#8f6cf2',.95,0)+sf(cx-2,cy+14,9,5,'#d9b8ff',.8,5)
    for q in range(26):g=q/26*6.283+R.uniform(-.08,.08);s+=brush([(cx+math.cos(g)*ir,cy+math.sin(g)*ir),(cx+math.cos(g)*ir*R.uniform(.5,.68),cy+math.sin(g)*ir*R.uniform(.5,.68))],2.8,.02,.9,'#160c3a' if q%3 else '#c4a4ff',.8)
    for _ in range(9):g,d=R.uniform(0,6.28),R.uniform(.52,.88)*ir;s+=f'<circle cx="{cx+math.cos(g)*d:.1f}" cy="{cy+math.sin(g)*d:.1f}" r="{R.uniform(.8,1.7):.1f}" fill="#fff8e4"/>'
    s+=f'<ellipse cx="{cx}" cy="{cy}" rx="8.4" ry="9.6" fill="#07040e"/>';T=cr(su);s+=f'<path d="{path(T+[(p[0],p[1]+13) for p in T[::-1]])}" fill="#140a1c" opacity=".62" filter="url(#b5)"/><ellipse cx="{cx-8}" cy="{cy-1}" rx="4" ry="3.2" fill="#fffdf0"/><circle cx="{cx+8}" cy="{cy+8}" r="1.7" fill="#fff"/>'
    f=clip(E,s)+brush([(p[0],p[1]+1.5) for p in gi],5,.2,.2,'#d98f80',.8)+brush(gi,4.5,.25,.25)+brush([(p[0],p[1]-1) for p in su],11,.14,.14)
    return f
def testa(ap=.55,look=((3,8),(1,8)),bocca=0,gi_=0,riso=0,ira=0,chiusi=0,ante=None):
    A_,B_=ante or (AN1,AN2);H,H0,M,g,idg,z,an=carne(ap,bocca,gi_,riso,ira,chiusi,ante);q=lambda x,y,rx,ry,e=1:np.exp(-(((XX-x)/rx)**2+((YY-y)/ry)**2)**e)
    pal=fondi(PC,PO,np.clip(.42+.45*rumore((N,N),36,3)+.7*(idg-.5)*z,0,1)*.85)
    pal=fondi(pal,PR,np.clip(.85*q(484,724,62,44)+.62*q(352,680,54,46)+.62*q(620,678,54,46)+.6*q(408,618,62,26)+.6*q(566,616,62,26)+.9*q(486,834,74,20)+.35*q(486,440,110,50),0,.9))
    pal=fondi(pal,PV,np.clip(.80*q(408,560,76,36)+.80*q(566,558,76,36)+.9*an+.5*q(670,800,50,90)+.45*q(290,810,46,70)+.3*(1-g)*z,0,.92))
    ma=sum(q(x,y,a,b_,2)*k for x,y,a,b_,k in((372,436,15,11,.8),(352,470,8,7,.7),(612,532,9,8,.6),(600,462,16,12,.75),(546,360,13,9,.7),(478,342,9,7,.6),(322,706,11,9,.6),(668,738,14,11,.6),(306,770,8,7,.6),(396,286,11,8,.6),(632,296,9,8,.6)))*np.clip(1.3+.5*rumore((N,N),4,77),0,1.4);pal=fondi(pal,('#b08a5a','#5e3f38','#22142a'),np.clip(ma,0,.8))
    cav=np.clip(sfoca(H0,7)-H0,0,30)
    C=luci(H,pal,base=.41,forza=.62,cavo=.036,bagno=.66,luc=38,viola=.5,scuro=.15*sm(560,700,XX)*sm(480,800,YY)+.10*sm(850,930,YY)+cav*.012)
    k=np.clip((sfoca(H0,4)-H0-2.6)/2.0,0,1)[...,None]*M[...,None];C=C*(1-k*.9)+esa(INK)*k*.9   # dove la piega e' profonda c'e' gia' la china
    s=ombra(M,10,18,12,.66)+contorno(M,8,3)+immagine(C,M,1)
    if chiusi:   # palpebre abbassate: una riga pesante, ciglia rade e una grinza sotto
        for o in OCC:q_=aperto(o)[1];s+=brush([(x,y+3) for x,y in q_],5,.2,.2,'#e8c0a8',.6)+brush(q_,10,.16,.16)+''.join(brush(occhio_q(o,[(u,v),(u*1.03,v+.12),(u*1.10,v+.20)]),3.4,.05,.8) for u,v in((-.72,.36),(-.42,.44),(.36,.51),(.68,.47)))
    else:s+=''.join(iride(o,ap*(1 if o[4]<0 else .62),l,i,gi_,ira) for i,(o,l) in enumerate(zip(OCC,look)))
    if bocca:   # la bocca aperta: buio, due denti superstiti, la lingua
        Q=cr(LAB[1:-1])+cr(GIU_);yb=822+bocca*30;s+=clip(Q,f'<path d="{path(Q)}" fill="#160610"/>'+shape([(450,806),(472,806),(471,834),(466,841),(457,840),(452,832)],'#d9c890')+sf(465,834,5,7,'#8a6a3c',.6,0)+shape([(507,806),(525,806),(523,829),(517,834),(509,831)],'#c4ae78')+brush([(460,824),(459,836)],2,.2,.5,'#5a3a24',.6)+sf(486,yb+5,40,10,'#8a3a4c',.9,0)+sf(480,yb+1,20,4,'#c87880',.7,0))+brush(GIU_,5.5,.25,.25)
    if ira:s+=brush([(456,508),(470,540),(466,578)],7,.3,.4)+brush([(516,508),(504,540),(508,576)],7,.3,.4)
    if riso>0:s+=brush([(388,802),(380,822),(387,846)],5,.4,.4)+brush([(586,802),(594,822),(587,846)],5,.4,.4)+''.join(brush(occhio_q(o,[(1.22,.40),(1.5,v),(1.72,v*1.7)]),3.6,.1,.7) for o in OCC for v in(.10,.78))
    # china a mano sulle pieghe maestre
    for (P,*_x),w in zip(FRONTE+VOLTO,(6,8,5,6,5,4,3.6,3.2,8,6,9,9,8,7,5,5,3.5)):s+=brush(P,w,.35,.45,j=.12)
    for o in OCC:s+=brush(occhio_q(o,[(-1.22,-.04),(-.8,-.48),(-.05,-.64),(.7,-.46),(1.36,.20)]),8,.3,.35)+brush(occhio_q(o,[(-1.18,.20),(-.7,.70),(.05,.92),(.8,.80),(1.26,.40)]),6,.35,.4)+brush(occhio_q(o,[(-1.06,.66),(-.5,1.16),(.2,1.32),(.9,1.12),(1.24,.74)]),5,.4,.4)+''.join(brush(occhio_q(o,[(1.16,.34),(1.42,f),(1.66,f*1.5+.1)]),4,.1,.7) for f in(.34,.56))
    s+=brush(muso(LAB,riso),10,.22,.22)+brush(muso([(446,868),(480,876),(522,870)],0,bocca*22),5,.45,.5)
    s+=brush([(431,722),(425,741),(431,758),(446,763)],8,.4,.3)+brush([(542,720),(548,739),(542,758),(526,763)],8,.4,.3)+shape([(436,752),(452,744),(468,754),(454,764)],INK)+shape([(504,754),(518,744),(534,752),(520,764)],INK)+brush([(462,760),(474,770),(486,773),(498,770),(510,760)],6,.3,.3)
    s+=hatch([(644,440),(648,500),(656,548)],[(612,456),(616,506),(628,548)],13,4.2,.06,lo=.4,hi=.95)+hatch([(676,636),(674,690)],[(650,640),(650,690)],8,4,.06,lo=.4,hi=.9)+hatch([(690,740),(692,800),(640,850)],[(652,744),(650,790),(610,822)],20,4.4,.06,lo=.4,hi=.95)+hatch([(534,628),(540,664),(546,700)],[(502,622),(508,660),(512,694)],10,3.4,.10,lo=.35,hi=1)
    s+=perla(A_[-1][0]-3,A_[-1][1]-2,13.5,-20)+perla(B_[-1][0]+4,B_[-1][1]+5,13.5,60)
    return s
def perla(x,y,r,rt):   # l'occhio in punta all'antenna: una goccia nera sotto la pelle tesa
    L=lambda P:[(x+a*r*math.cos(math.radians(rt))-b*r*math.sin(math.radians(rt)),y+a*r*math.sin(math.radians(rt))+b*r*math.cos(math.radians(rt))) for a,b in P]
    return sf(x+2,y+3,r*1.5,r*1.4,'#2c1638',.8,0)+f'<ellipse cx="{x}" cy="{y}" rx="{r}" ry="{r*.94}" fill="#080410"/><path d="{path(cr(L([(-.7,.3),(-.2,.78),(.4,.70),(.8,.2),(.3,.46),(-.3,.46)]),True))}" fill="#5a3aa8"/><ellipse cx="{x-r*.34}" cy="{y-r*.34}" rx="{r*.28}" ry="{r*.2}" fill="#fff8e8" transform="rotate(-30 {x-r*.34} {y-r*.34})"/><circle cx="{x+r*.34}" cy="{y+r*.3}" r="1.6" fill="#e8d8ff"/>'+brush(L([(-1.16,.3),(-.86,-.66),(0,-1.06),(.86,-.66),(1.16,.3)]),5.5,.3,.3)+brush(L([(-.9,.86),(0,1.18),(.9,.86)]),3.4,.4,.4)
# ═══ I PANNI: cappotto di servizio, sciarpa di lana, tracolla con la placca
CAP=[(330,900),(262,922),(190,962),(140,1024),(112,1100),(98,1180),(92,1290),(1066,1290),(1058,1180),(1042,1090),(1010,1006),(962,940),(890,892),(800,868),(720,862),(640,880),(500,930)]
PT=('#9db2b0','#3f5c68','#101426');CO=('#f2cf7c','#b27c30','#3c1c26');LA=('#f0cf8a','#a9722f','#34172a');LP=('#c79ac0','#6e4070','#221030');CU=('#c98f5c','#74432c','#241018');OTT=('#fff0b4','#bf8d38','#3a1c20')
def panno(m,alto,pieghe=(),seme=1,pal=PT,trama=1,**k):
    H=gonfia(m,alto) if alto else np.zeros((N,N),np.float32)
    for q in pieghe:solco(H,*q)
    H+=rumore((N,N),26,seme)*2.2+trama*(.5*np.sin((XX+YY*1.05)*.92+rumore((N,N),4,seme+1)*.5)+rumore((N,N),2,seme+2)*.45);H=riempi(H,m)
    usura=np.clip(.55*rumore((N,N),22,seme+3)+.4*rumore((N,N),7,seme+4)-.55,0,1);p=fondi(pal,('#d2c8ac','#8d8676','#3a3440'),usura*.45)
    return ombra(m,9,15,10,.6)+contorno(m,8,seme)+immagine(luci(H,p,base=.42,forza=.60,cavo=.034,verde=k.pop('verde',0),grana=.03,seme=seme,**k),m,1)
def cordino(P,w=9,pal=CO,seme=1):   # profilo di cotone ritorto
    Q=np.array(cr(P,False,24));d=np.r_[0,np.cumsum(np.hypot(*np.diff(Q,axis=0).T))];n=int(d[-1]/4);u=np.linspace(0,d[-1],n);Q=np.stack([np.interp(u,d,Q[:,0]),np.interp(u,d,Q[:,1])],1);T=np.gradient(Q,axis=0);T/=np.hypot(*T.T)[:,None];o=brush([tuple(q) for q in Q[::3]],w+7,.02,.02,mn=.8)
    for i in range(0,n-2,2):nx,ny=-T[i][1],T[i][0];a=Q[i]+np.array([nx,ny])*w*.46;b=Q[i+2]-np.array([nx,ny])*w*.46;l=.55-.3*(nx*LU[0]+ny*LU[1])*0+random.gauss(0,.07);o+=f'<path d="M{a[0]:.1f} {a[1]:.1f}L{b[0]:.1f} {b[1]:.1f}" stroke="{tinta(pal,l)}" stroke-width="7" stroke-linecap="round"/><path d="M{a[0]:.1f} {a[1]:.1f}L{(a[0]+b[0])/2:.1f} {(a[1]+b[1])/2:.1f}" stroke="{tinta(pal,.9)}" stroke-width="2.4" stroke-linecap="round" opacity=".7"/>'
    return o
def maglia(P,W,seme,righe,zo=0,sch=.62):   # lana lavorata a maglia, seguendo la curva
    H,m,t,u=tubo_h(P,W,sch,20);L=float(np.hypot(*np.diff(np.array(cr(P,False,20)),axis=0).T).sum());c=(np.arcsin(np.clip(u,-1,1))/math.pi+.5)*9;f=c-np.floor(c)-.5;v=t*L/12.5+np.abs(f)*1.5+rumore((N,N),9,seme)*.10;v=v-np.floor(v)
    st=np.sqrt(np.clip(1-(2*v-1)**2,0,1))*np.clip(1-(np.abs(np.abs(f)-.25)/.25)**2.4,0,1);H=np.where(m>0,H+st*5.2,0)+rumore((N,N),22,seme+1)*2.4+rumore((N,N),2,seme+2)*.5
    r=np.zeros((N,N),np.float32)
    for a,b in righe:r=np.maximum(r,sm(a-.006,a+.006,t+.004*np.abs(f))*(1-sm(b-.006,b+.006,t+.004*np.abs(f))))
    return riempi(H,m),m,fondi(LA,LP,r),st
def sciarpa_giro(P,W,seme,righe,extra=(),**k):
    H,m,pal,st=maglia(P,W,seme,righe)
    for q in extra:solco(H,*q)
    R=random.Random(seme);C=luci(H,pal,base=.40,forza=.60,cavo=.038,grana=.03,seme=seme,**k);p=''
    y,x=np.where((m>.4)&(m<.95))
    for _ in range(260):   # pelucchi sul bordo
        i=R.randrange(len(x));g=R.uniform(0,6.28);p+=brush([(x[i],y[i]),(x[i]+math.cos(g)*6,y[i]+math.sin(g)*6),(x[i]+math.cos(g+.5)*R.uniform(8,15),y[i]+math.sin(g+.5)*R.uniform(8,15))],1.8,.1,.7,R.choice(('#f0cf8a','#a9722f','#34172a')),.8)
    return ombra(m,9,16,11,.66)+contorno(m,8,seme)+immagine(C,m,1)+p
def bottone(x,y,r=21):
    s=sf(x+5,y+8,r*1.15,r*1.1,'#070410',.75,0)+f'<circle cx="{x}" cy="{y}" r="{r+5}" fill="{INK}"/>';m=np.clip(r-np.hypot(XX-x,YY-y)+.5,0,1);d=np.hypot(XX-x,YY-y)/r;H=np.sqrt(np.clip(1.05-d*d,0,2))*r*.42-4*np.exp(-((d-.74)/.09)**2)
    a=np.arctan2(YY-y,XX-x);H+=2.6*np.exp(-(np.hypot(XX-x+3,YY-y+3)/(r*.26))**2)+1.6*np.clip(np.cos(a*1-.8),0,1)**6*(d<.62)*np.sin(d*20);H=np.where(d<1.3,H,0);p=fondi(OTT,('#8fb09a','#4a6a5c','#1a2024'),np.clip(rumore((N,N),6,int(x))*.35-.25,0,1)*.7)
    return s+immagine(luci(H,p,base=.42,forza=.6,cavo=.05,bagno=.4,luc=26),m,1)
def cappotto():
    m=masc(cr(CAP[:6],False)+CAP[6:8]+cr(CAP[8:],False));pg=[([(250,960),(226,1030),(214,1110),(206,1200)],14,16,10),([(950,980),(972,1060),(982,1140),(984,1210)],14,16,-10),([(180,1010),(230,1040),(300,1050)],12,12,8),([(1000,1040),(930,1070),(850,1075)],12,12,-8),([(300,1000),(330,1080),(360,1200)],12,9,7),([(860,930),(880,980),(930,1020)],10,10,6),([(700,960),(720,1040),(716,1120)],12,8,6)]
    s=panno(m,96,pg,11,verde=.7,scuro=.10*sm(980,1190,YY)+.08*sm(700,1040,XX))
    s+=''.join(brush(P,w,.3,.5) for P,w in(([(252,964),(228,1030),(216,1110),(210,1210)],8),([(950,980),(972,1060),(982,1140),(984,1210)],9),([(180,1010),(230,1040),(296,1050)],6),([(1000,1040),(930,1070),(860,1075)],6)))
    s+=hatch([(1030,1060),(1050,1200)],[(984,1080),(996,1200)],16,4.6,.05,lo=.4,hi=.95)+hatch([(120,1090),(104,1200)],[(150,1100),(140,1200)],10,4,.05,lo=.4,hi=.9)
    D=[(640,980),(664,1060),(676,1140),(678,1230)];s+=brush([(x+7,y+3) for x,y in D],14,.1,.1,'#070510',.55)+brush(D,9,.1,.05)+brush([(x-7,y) for x,y in D],3,.1,.1,'#b4c8c4',.5)   # sormonto
    s+=''.join(brush([(x-16,y-8+k*17),(x-17,y+1+k*17)],3,.2,.2,'#d2b070',.8) for x,y in((656,1000),) for k in range(0))
    return s
def bavero():
    A=masc(cr([(326,862),(272,884),(222,936),(214,990),(258,1036),(322,1098),(372,1128),(396,1060),(388,980),(350,920)],True,8));B=masc(cr([(668,850),(716,862),(768,900),(790,952),(768,1014),(706,1072),(642,1112),(606,1050),(622,970),(650,910)],True,8));s=''
    for m,sd,PF in((A,21,[(300,874),(248,912),(219,964),(232,1012),(290,1070),(368,1124)]),(B,22,[(690,856),(746,884),(784,940),(772,1004),(712,1064),(644,1108)])):
        s+=panno(m,30,[],sd)+cordino([((x*11+cx)/12,(y*11+cy)/12) for (x,y),(cx,cy) in zip(PF,[(320,990)]*6 if sd==21 else [(690,980)]*6)],8,CO,sd)
    return s
def CM():return masc(cr(CAP[:6],False)+CAP[6:8]+cr(CAP[8:],False))
def tracolla():
    P=[(120,870),(214,950),(320,1020),(430,1074),(560,1130),(700,1184),(820,1240)];H,m,t,u=tubo_h(P,lambda t:60,.16);m=m*np.clip(sfoca(CM(),3)*3-.6,0,1);H=H+rumore((N,N),12,51)*1.3+rumore((N,N),3,52)*.5-5*np.exp(-((np.abs(u)-.80)/.05)**2)
    for k in range(9):x=.10+k*.1;H-=2.2*np.exp(-((t-x+.02*np.sin(u*3+k))/.0035)**2)*(np.abs(u)<.7)*(.3+.7*((k*7)%3)/2)
    H=riempi(H,m);s=ombra(m,8,15,9,.66)+contorno(m,8,5)+immagine(luci(H,fondi(CU,('#e6bd8c','#a06c48','#3a1c20'),np.clip(rumore((N,N),10,53)*.6-.2,0,1)*np.clip(np.abs(u)*1.2,.2,1)),base=.41,forza=.6,cavo=.05,bagno=.25,luc=16,seme=6),m,1)
    Q=np.array(cr(P,False,30));T=np.gradient(Q,axis=0);T/=np.hypot(*T.T)[:,None]
    for sg in(-1,1):
        for i in range(38,len(Q)-3,3):n=np.array([-T[i][1],T[i][0]])*25*sg;a=Q[i]+n-T[i]*4;b=Q[i]+n+T[i]*4;s+=brush([tuple(a),tuple(b)],4,.2,.2,'#1a0a10')+brush([tuple(a-1),tuple(b-1)],2.6,.2,.2,'#ecd8a4')
    # placca d'ottone col numero di giro e una cometa
    x,y,r=566,1131,24;s+=f'<g transform="translate({x} {y}) rotate({r})">'
    return s,(x,y,r)
def placca(x,y,r):
    c,s_=math.cos(math.radians(r)),math.sin(math.radians(r));X=(XX-x)*c+(YY-y)*s_;Y=-(XX-x)*s_+(YY-y)*c;d=((np.abs(X)/66)**2.6+(np.abs(Y)/43)**2.6)**(1/2.6);m=np.clip((1-d)*40+.5,0,1);H=9*np.clip(1-d**6,0,1)-3.4*np.exp(-((d-.84)/.035)**2)+rumore((N,N),14,61)*.8
    for a,b in((-54,0),(54,0)):H-=5*np.exp(-(np.hypot(X-a,Y-b)/5)**2)
    p=fondi(OTT,('#8fb09a','#4a6a5c','#1a2024'),np.clip(.45*rumore((N,N),9,62)+.5*sm(.8,.98,d)-.3,0,1)*.8);H=riempi(np.where(m>0,H,0),m)
    return ombra(m,5,9,5,.7)+contorno(m,7,9)+immagine(luci(H,p,base=.38,forza=.62,cavo=.09,bagno=.35,luc=26,seme=8),m,1)+f'<g transform="translate({x} {y}) rotate({r})">'+''.join(brush([(a+1.6,b+2) for a,b in P],w,.05,.75,'#ffe9a8',.8)+brush(P,w,.05,.75,'#3a1c20') for P,w in(([(-18,-9),(8,-16),(40,-14)],5),([(-15,-3),(12,-7),(47,-3)],6),([(-15,4),(10,3),(44,9)],5),([(-19,10),(0,13),(26,18)],4)))+f'<path d="M-27 -17L-23 -6L-12 -4L-21 3L-18 14L-28 8L-38 13L-34 2L-42 -5L-31 -6Z" fill="#3a1c20"/><path d="M-28 -10L-25 -3L-18 -2L-24 2L-22 9L-28 5L-34 8L-32 1L-37 -3L-30 -4Z" fill="#ffe08a"/></g>'
def busta(x,y,w,h,r,seme,tipo=0):   # una lettera: carta vecchia, angoli pesti, francobollo, timbro e indirizzo illeggibile
    R=random.Random(seme);B=[(-w,-h),(-w*.3,-h-2),(w*.4,-h+1),(w-7,-h),(w,-h+8),(w+1,0),(w,h),(-w,h),(-w-1,0)];p=[('#f4e6c0','#d8bf90'),('#e6d2d8','#b897a8'),('#dfe4cc','#a9b48c'),('#f6eedc','#cdbda0')][seme%4]
    c=f'<path d="{path(B)}" fill="{p[0]}"/>'+sf(w*.5,h*.4,w*.8,h*.9,p[1],.8,1)+sf(-w*.4,-h*.6,w*.6,h*.3,'#fffbe8',.7,1)+dots(0,0,w,h,30,.8,2.4,'#8a6a4a',.35)+dots(R.uniform(-w*.5,w*.5),-h*.5,14,10,3,5,9,'#b08a58',.25)+sf(-w,0,16,h,p[1],.9,1)+sf(w,-h*.2,14,h,'#8a6a5a',.45,1)+sf(0,h*.62,w*1.1,h*.45,'#5a3a4a',.62,1)+brush([(-w*.8,-h*.1),(-w*.1,-h*.02),(w*.6,-h*.14)],2.4,.4,.5,'#8a6a5a',.6)+brush([(w-26,-h),(w-14,-h+13),(w,-h+22)],2.6,.1,.3,'#7a5a4a',.7)
    if tipo==0:
        fx=w-30;c+=f'<path d="M{fx-20} {-h+12}H{fx+18}V{-h+58}H{fx-20}Z" fill="#fff6e0" stroke="{INK}" stroke-width="3" stroke-dasharray="3 3.4"/><path d="M{fx-15} {-h+17}H{fx+13}V{-h+53}H{fx-15}Z" fill="#33246e"/><circle cx="{fx-1}" cy="{-h+35}" r="8" fill="#e08a3c"/><circle cx="{fx-3}" cy="{-h+33}" r="3.4" fill="#ffd890"/><ellipse cx="{fx-1}" cy="{-h+35}" rx="14" ry="3.6" fill="none" stroke="#f4dca0" stroke-width="2.4" transform="rotate(-18 {fx-1} {-h+35})"/>'
        for q in range(3):c+=f'<circle cx="{fx-34}" cy="{-h+36}" r="{19-q*7}" fill="none" stroke="#5a2a4a" stroke-width="2.2" opacity=".75"/>'
        c+=''.join(brush([(fx-22+0,-h+24+q*8),(fx-6,-h+21+q*8),(fx+10,-h+25+q*8)],2.2,.2,.2,'#5a2a4a',.7) for q in range(4))
        for q in range(4):yy=-h+30+q*17;c+=brush([(-w+16+k*7,yy+R.uniform(-4.5,4.5)) for k in range(int((w*1.0-10)/7)-q%2*3)],3,.05,.2,'#2c2348',.85)
    elif tipo==1:c+=brush([(-w,-h),(-w*.1,-h+46),(w*.05,-h+47),(w,-h)],5,.02,.02,'#5a3a38',.9)+brush([(-w,-h+5),(-w*.1,-h+52),(w*.05,-h+53),(w,-h+5)],3,.02,.02,'#fff8e0',.7)+f'<circle cx="0" cy="{-h+46}" r="15" fill="{INK}"/><circle cx="0" cy="{-h+45}" r="12" fill="#8a2434"/><path d="M-7 {-h+41}Q0 {-h+34} 7 {-h+41}" fill="none" stroke="#e07a78" stroke-width="3" stroke-linecap="round"/><path d="M-5 {-h+48}L0 {-h+42}L5 {-h+48}L0 {-h+52}Z" fill="#5a1024"/>'
    else:c+=''.join(f'<path d="M{-w+k*22-10} {-h-4}l11 0l-9 13l-11 0Z" fill="{"#b8483a" if k%2 else "#33568a"}"/>' for k in range(int(w/11)+2))+brush([(-w+14+k*8,-h+34+R.uniform(-4,4)) for k in range(int(w/5))],3,.05,.2,'#2c2348',.8)
    return f'<g transform="translate({x} {y}) rotate({r})"><path d="{path([(a+6,b+9) for a,b in B])}" fill="#0a0614" opacity=".6" filter="url(#b0)"/><path d="{path(B)}" fill="{INK}" stroke="{INK}" stroke-width="11" stroke-linejoin="round"/>'+clip(B,c)+'</g>'
def tasca():
    s=busta(858,1040,74,86,-15,3,2)+busta(920,1046,72,84,14,1,1)+busta(886,1062,82,84,-3,4,0)
    T=[(780,1098),(830,1106),(886,1108),(942,1102),(990,1090),(1000,1160),(1002,1290),(772,1290),(774,1180)];m=masc(T);s+=immagine(np.zeros((N,N,3),np.float32)+esa('#060410'),np.clip(np.roll(sfoca(m,8),-7,0),0,1)*.6*(1-m)*sm(1040,1090,YY))
    s+=panno(m,34,[([(800,1130),(816,1180),(812,1240)],10,7,5),([(960,1124),(950,1180),(962,1240)],10,7,-5)],31,scuro=.06*sm(1100,1200,YY))+cordino([(781,1108),(830,1116),(886,1118),(942,1112),(989,1100)],9,CO,3)
    s+=''.join(brush([(x,y),(x+a,y+b)],3.4,.2,.2,'#d2b070',.85) for x,y,a,b in[(790,1134+k*17,0,9) for k in range(5)]+[(984,1126+k*17,0,9) for k in range(5)]);return s
def tr_():s,q=tracolla();return s[:s.rindex('<g transform')]+placca(*q)
GIRO=([(440,820),(330,824),(262,880),(312,962),(410,1010),(510,1018),(616,984),(702,908),(706,846),(620,800),(520,800)],lambda t:92+30*math.sin(t*math.pi)**2,42,((.16,.20),(.27,.30),(.40,.44),(.53,.57),(.69,.73)),(([(330,944),(420,985),(520,992)],9,9,6),([(660,910),(600,960),(520,984)],9,9,-6)))
PEZZI=[lambda:guscio()[0],lambda:buco()[0],colata,lambda:cappotto()+bavero(),lambda:bottone(716,1108)+tasca(),tr_,
 lambda:sciarpa_giro([(420,1000),(404,1060),(410,1130),(398,1200),(404,1290)],lambda t:104+16*t,43,((.40,.52),(.60,.66))),
 lambda:sciarpa_giro([(430,800),(330,812),(286,850),(330,900),(486,934),(630,900),(704,836),(660,790),(560,790)],lambda t:96,41,((.32,.37),(.47,.52),(.60,.65)),scuro=.12),
 lambda:sciarpa_giro(*GIRO),
 testa]
def fai(k):   # ogni pezzo ha il suo seme: si possono fare insieme, e vengono sempre uguali
    random.seed(909+k);_n[0]=k*1000;return PEZZI[k]()
# ═══ LE ESPRESSIONI: cambia solo la testa. "guscio" = ha sentito fretta e si ritira nella sciarpa
VOLTI={'':{},'-chiusi':dict(chiusi=1),'-parla':dict(bocca=1),'-contento':dict(ap=.62,gi_=.85,riso=1.7,look=((2,3),(0,4))),'-duro':dict(ap=.40,ira=1,riso=-.55,look=((9,7),(8,8)))}
def ritirata():   # la testa scende dietro il giro davanti della sciarpa: restano fuori il cranio, gli occhi e le antenne corte
    D=296;A=([(400,452),(388,380),(374,322),(356,280),(344,252)],[(566,452),(588,384),(610,330),(636,296),(660,282)]);t=testa(ap=.34,look=((8,6),(7,7)),ira=.35,ante=A)
    P,W,sd,rg,ex=GIRO;H,m,pal,st=maglia(P,W,sd,rg)
    for q in ex:solco(H,*q)
    T=tubo_h(P,W,.62,20)[2];sel=sm(.155,.19,T)*(1-sm(.735,.77,T))*m;C=luci(H,pal,base=.40,forza=.60,cavo=.038,grana=.03,seme=sd)
    tm=np.pad(np.max([masc(cr(TESTA,True)),tubo_h(A[0],w_an(112,42,16))[1],tubo_h(A[1],w_an(112,40,16))[1]],0),((D,0),(0,0)),mode='constant')[:N,:N];TG=[(180,300),(860,300),(860,870),(700,900),(620,975),(512,1000),(400,990),(300,945),(180,870)];tm=tm*masc(TG)*(1-sel)
    nero=lambda c,k:immagine(np.zeros((N,N,3),np.float32)+esa(c),np.clip(k,0,1))
    return clip(TG,f'<g transform="translate(0 {D})">{t}</g>')+nero('#0c0514',np.pad(sfoca(sel,16),((0,18),(0,0)),mode='edge')[18:,:]*1.6*tm)+nero(INK,np.clip(sfoca(sel,7)*7-.9,0,1)*tm)+immagine(C,sel)   # l'ombra e la china della sciarpa cadono solo sulla testa
def volto(n):random.seed(909+9);_n[0]=9000;return ritirata() if n=='-guscio' else testa(**VOLTI[n])
def lavoro(j):return fai(j) if isinstance(j,int) else volto(j)
if __name__=='__main__':
    from multiprocessing import Pool
    F=sys.argv[1:] or [*VOLTI,'-guscio'];F=['' if f=='.' else f for f in F]
    with Pool(4) as p:r=p.map(lavoro,[*range(len(PEZZI)-1),*F],1)
    for f,t in zip(F,r[len(PEZZI)-1:]):scrivi('lumacosmo'+f,''.join(r[:len(PEZZI)-1])+t)
