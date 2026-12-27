# Il Muschio Grigio Topo (Luna Storta): la trappola e' scattata secoli fa, e lui non ha mai mollato il formaggio, che e' una fetta di Luna. E' rimasto fermo cosi' a lungo da diventare muschio.
# Vaso = la trappola, con su scritto GRATIS. I baffi e gli steli in testa sono gli sporofiti del muschio. La luce calda parte solo dalla fetta. python3 muschio.py -> strati/muschio.svg
import sys
from crateria import *
import luna_pezzi
luna_pezzi.LET['A']=[[(0,1),(.42,0),(.58,0),(1,1)],[(.18,.64),(.84,.60)]]
GRIGIO=('#d6d8e0','#7d8090','#201e2e');MUFFA=('#c2cda0','#66735a','#1a2028');PELLE=('#e2b6b4','#92606c','#2c1422');LEGNO=('#cdbfae','#776760','#211823');LUNA=('#fff6cc','#e2c878','#6e5030')
FX,FY=606.,902.   # la fetta: da qui viene la luce
DF=np.hypot((XX-FX)*.72,(YY-FY)*1.05)
def bagliore(H=None,k=95.,su=46.):   # luce della fetta: piena vicino, poi cala; prende le facce girate verso di lei
    g=1/(1+(np.maximum(0,DF-62)/k)**2)
    if H is None:return g
    nx,ny,nz=normali(sfoca(H,3));lx,ly=FX-XX,FY-YY;l=np.sqrt(lx*lx+ly*ly+su*su);return g*np.clip((nx*lx+ny*ly+nz*su)/l+.12,0,1)
def schiara(C,e):e=np.clip(e,0,1.4)[...,None];return np.clip(C*(1+e*1.5*np.array([1,.86,.46],np.float32))+e*np.array([.20,.15,.04],np.float32),0,1)
def luce_s(H,base=.34,forza=.62):   # la luce della scena in un numero solo, per i peli
    nx,ny,nz=normali(sfoca(H,5));l=base+forza*(nx*LU[0]+ny*LU[1]+nz*LU[2]);return l-np.clip((sfoca(H,16)-H)*.014,-.10,.30)
# ═══ I PELI: lame sottili, a ciuffi che si stringono in punta; sotto ogni ciuffo il suo inchiostro
def lama(x,y,a,l,w,b,c):   # una fogliolina: a punta da tutte e due le parti, cosi' la base sparisce nel ciuffo
    dx,dy=math.cos(a),math.sin(a);x-=dx*l*.10;y-=dy*l*.10;px,py=-dy*w,dx*w;mx,my=x+dx*l*.42-dy*b,y+dy*l*.42+dx*b;ex,ey=x+dx*l*1.1-dy*b*.4,y+dy*l*1.1+dx*b*.4;return f'<path d="M{x:.1f} {y:.1f}Q{mx+px:.1f} {my+py:.1f} {ex:.1f} {ey:.1f}Q{mx-px:.1f} {my-py:.1f} {x:.1f} {y:.1f}Z" fill="{c}"/>'
def hexa(c):return '#%02x%02x%02x'%tuple(int(255*min(1,max(0,v))) for v in c)
def tinta_p(P,Q,k,l,g):   # colore di un pelo: due tavolozze, luce, bagliore
    c=[]
    for i in range(3):a=[esa(P[j])[i]*(1-k)+esa(Q[j])[i]*k for j in range(3)];l_=min(1,max(0,l));q=min(1,l_*2);r=max(0,l_*2-1);v=(a[2]*(1-q)+a[1]*q)*(1-r)+a[0]*r;c.append(v*(1+g*1.5*(1,.86,.46)[i])+g*(.20,.15,.04)[i])
    return hexa(c)
def pelo(pos,verso,lung,l,g,k,seme,n=9,largo=13,w=2.7,ink=1.7,apri=.62):   # pos gia' in ordine: prima chi sta sotto
    R=random.Random(seme);s=[]
    for x,y in pos:
        xi,yi=min(N-1,max(0,int(x))),min(N-1,max(0,int(y)));a=verso(x,y)+R.gauss(0,.16);L=lung(x,y)*R.uniform(.72,1.25);v=l[yi,xi]+R.gauss(0,.05);e=g[yi,xi];kk=min(1,max(0,k[yi,xi]));b0=R.uniform(-.16,.16)*L;T=[]
        for j in range(n):
            u=(j+.5)/n-.5+R.uniform(-.06,.06);da=-u*apri+R.uniform(-.07,.07);f_=R.uniform(-.32,.22)*L;x0,y0=x-math.sin(a)*u*largo+math.cos(a)*f_,y+math.cos(a)*u*largo+math.sin(a)*f_;T.append((x0,y0,a+da,L*(1-abs(u)*.55)*R.uniform(.78,1.14),b0+R.uniform(-2,2)))
        if ink:s+=[lama(x0,y0,q,m+3.5,w+ink*2,b,INK) for x0,y0,q,m,b in T]
        R.shuffle(T)
        for x0,y0,q,m,b in T:s.append(lama(x0,y0,q,m,w*R.uniform(.7,1.2),b,tinta_p(GRIGIO,MUFFA,kk,v+R.gauss(.0,.12),e*R.uniform(.7,1.1))))
    return ''.join(s)
def semina(m,passo,seme,soglia=.5):   # punti sparsi ma regolari dentro una maschera
    R=random.Random(seme);o=[];y=0;r=0
    while y<N:
        x=(r%2)*passo/2
        while x<N:
            a,b=x+R.uniform(-.38,.38)*passo,y+R.uniform(-.38,.38)*passo;i,j=int(b),int(a)
            if 0<=i<N and 0<=j<N and m[i,j]>soglia:o.append((a,b))
            x+=passo
        y+=passo*.86;r+=1
    return o
def rosetta(x,y,r,l,g,k,seme):   # una piantina di muschio vista da sopra: foglioline a stella
    R=random.Random(seme);xi,yi=int(x),int(y);n=R.randint(7,9);a0=R.uniform(0,6);A=[(a0+6.283*i/n+R.uniform(-.15,.15),r*R.uniform(.8,1.15)) for i in range(n)];s=''.join(lama(x,y,a,q+3,9,R.uniform(-2,2),INK) for a,q in A)
    for a,q in A:
        v=l[yi,xi]+.04-.20*(math.cos(a)*.5+math.sin(a)*.6);s+=lama(x,y,a,q,5.4,0,tinta_p(GRIGIO,MUFFA,.95,v,g[yi,xi]))+lama(x,y,a,q*.8,1.1,0,INK)
    return s+f'<circle cx="{x:.1f}" cy="{y:.1f}" r="2.400" fill="#b8c498"/>'
SC=(768,768,-.32)
def loc(u,v):c,s=math.cos(SC[2]),math.sin(SC[2]);return SC[0]+u*c-v*s,SC[1]+u*s+v*c
UU=(XX-SC[0])*math.cos(SC[2])+(YY-SC[1])*math.sin(SC[2]);VV=-(XX-SC[0])*math.sin(SC[2])+(YY-SC[1])*math.cos(SC[2]);STR=np.hypot(UU/74,VV/48)
# ═══ LA TESTA, schiacciata dalla sbarra
TESTA=[(376,436),(386,384),(430,330),(512,294),(608,281),(704,294),(780,330),(822,384),(832,436),(846,466),(874,522),(896,610),(882,710),(848,800),(804,884),(742,934),(604,952),(462,934),(400,884),(354,800),(324,710),(312,610),(332,522),(360,462)]
OS=(474,598);OD=(740,592)
SBARRA=[(300,690),(306,600),(318,514),(346,458),(400,446),(500,462),(606,470),(712,462),(806,444),(862,454),(892,508),(904,600),(910,690)]
@__import__('functools').lru_cache(1)
def forma():   # altezza della testa intera, con la fossa della sbarra e il muso
    m=masc(cr(TESTA,True,5));H=sfoca(gonfia(m,190,2400),5);H+=rm_(24,700)*3*m;s,d,t,z=lin(SBARRA[3:10],120);H[s]-=40*np.exp(-(d/26)**2);H[s]+=5*np.exp(-((d-62)/34)**2)
    bozza(H,604,690,112,120,74,0,2.6);bozza(H,548,752,64,50,34,0,2.4);bozza(H,660,750,64,50,34,0,2.4);bozza(H,604,664,46,34,22,0,2.4)   # il muso
    bozza(H,420,744,92,100,34);bozza(H,790,740,92,100,34);bozza(H,476,532,92,30,26,10,2.4);bozza(H,734,526,92,30,26,-10,2.4);bozza(H,*OS,66,52,-34,0,2.6);bozza(H,*OD,78,68,-24,0,2.6);bozza(H,604,566,34,80,18);return H,m
def mus(x,y):return math.hypot((x-604)*.95,y-690)
def verso_t(x,y):
    dx,dy=x-604,y-690;n=math.hypot(dx,dy)+1e-6;dx,dy=dx/n,dy/n+.10
    if y<470:u=(470-y)/180;dx,dy=(x-604)/(230+60*(1-u)),-.75-.35*u
    return math.atan2(dy,dx)
ktesta=lambda:np.clip(.10+.40*rm_(46,702)+.16*sm(400,300,YY)+.22*sm(780,900,YY),0,1)
def testa():
    H,m=forma();l=luce_s(H);g=bagliore(H)*1.0;k=ktesta();l=l-.10*sm(740,900,XX)-.05+.05*np.exp(-((YY-400)/40)**2)-.05*np.exp(-((YY-500)/30)**2)
    C=schiara(luci(H,('#5c5c70','#2c2a3c','#0c0a14'),base=.30,forza=.6,seme=703),g*.5);s=immagine(np.zeros((N,N,3),np.float32)+esa(INK),np.clip(sfoca(m,5)*3-.4,0,1))+immagine(C,np.clip(sfoca(m,3)*2-1,0,1))
    oc=np.minimum(np.hypot((XX-OS[0])/62,(YY-OS[1])/44),np.hypot((XX-OD[0])/72,(YY-OD[1])/62));P=[(x,y) for x,y in semina(m,14,704) if oc[int(y),int(x)]>1 and mus(x,y)>70 and STR[int(y),int(x)]>1.05];P.sort(key=lambda p:-mus(*p))
    lu=lambda x,y:15+34*float(sm(70,250,np.float32(mus(x,y))))-(10 if 440<y<500 else 0)-8*max(0,1-abs(float(oc[int(y),int(x)])-1)/.5);s+=pelo(P,verso_t,lu,l,g,k,705);R=random.Random(706)
    for i in range(20):
        x,y=R.uniform(350,860),R.uniform(300,880)
        if m[int(y),int(x)]>.9 and oc[int(y),int(x)]>1.4 and STR[int(y),int(x)]>1.5 and mus(x,y)>170 and not 430<y<500:s+=rosetta(x,y,R.uniform(9,15),l,g,k,707+i)
    return s
def orecchie():   # pelle sottile, strappata: una sola pelle, la base affonda nel pelo
    s=''
    for i,(P,cx,cy) in enumerate((([(430,610),(352,606),(282,580),(236,532),(222,470),(242,424),(288,414),(330,436),(376,480),(430,524)],312,512),([(784,604),(866,604),(932,574),(962,540),(930,522),(972,504),(986,448),(958,410),(908,412),(888,446),(868,424),(832,476),(784,520)],898,506))):
        m=masc(cr(P,True,4));sg=1 if i else -1;H=gonfia(m,34,560)+rm_(14,720+i)*2.2+rm_(4,722+i)*.8;bozza(H,cx,cy+4,66,60,-40,20*sg,2.4);bozza(H,cx-sg*40,cy+44,36,40,-26,0,2.2)
        base=(cx-sg*58,cy+62);V=[]
        for j,(a,l) in enumerate(((-2.35,104),(-1.95,118),(-1.55,96),(-2.75,84))):
            a=a if not i else -math.pi-a;q=[(base[0]+math.cos(a+.25*math.sin(u*3+j))*l*u,base[1]+math.sin(a+.25*math.sin(u*3+j))*l*u) for u in(0,.3,.6,1)];V.append((q,4.2-j*.4))
            for u,d in((1,.7),(2,-.6)):V.append(([q[u],(q[u][0]+math.cos(a+d)*l*.18,q[u][1]+math.sin(a+d)*l*.18),(q[u][0]+math.cos(a+d*1.3)*l*.36,q[u][1]+math.sin(a+d*1.3)*l*.36)],2.6))
        for q,w in V:solco(H,q,w*1.3,-w*1.1,0,.05,.7)
        r=np.hypot((XX-cx)/64,(YY-cy)/60);p=fondi(('#eab0ac','#a45464','#340f20'),GRIGIO,np.clip(.02+.80*sm(.80,1.30,r+.10*rm_(9,724+i)),0,1));C=luci(riempi(H,m),p,base=.30,forza=.64,cavo=.03,seme=726+i,viola=.22,bagno=.16);C=C*(1-.55*np.exp(-(np.hypot((XX-base[0])/60,(YY-base[1])/54))**2))[...,None];s+=posa(C,m,8,728+i,(8,14,11,.55));C_=cr(P,True,6);R=random.Random(730+i);v=''
        for q,w in V:v+=brush([(x+1.5,y+1) for x,y in q],w,.1,.75,'#7a1c34',.8)
        v+=brush([(cx+70*math.cos(a),cy+66*math.sin(a)) for a in np.linspace(*((-.30*math.pi,.20*math.pi) if i else (.95*math.pi,.30*math.pi)),12)],6,.5,.4,INK,.9)
        for j in range(9):a=math.pi*((-.20 if i else .42)+(.36 if i else .50)*(j+R.uniform(-.4,.4))/9);l=R.uniform(14,38);x,y=cx+72*math.cos(a),cy+68*math.sin(a);v+=brush([(x,y),(x+math.cos(a+.3)*l*.5,y+math.sin(a+.3)*l*.5),(x+math.cos(a+.2)*l,y+math.sin(a+.2)*l)],3.8,.04,.92,INK,.85)
        s+=clip(C_,v)
        for j in range(11):   # peluria a gruppetti sull'orlo
            q=C_[int(R.random()*len(C_))];a=math.atan2(q[1]-cy,q[0]-cx)
            for h in range(R.randint(2,4)):s+=lama(q[0]-math.cos(a)*5+R.uniform(-5,5),q[1]-math.sin(a)*5+R.uniform(-5,5),a+R.uniform(-.4,.4),R.uniform(9,19),1.9,R.uniform(-3,3),INK)
        # ciuffo dentro l'orecchio: nasce dalla testa
        Z=[(base[0]+R.uniform(-26,22)-sg*8,base[1]+R.uniform(-34,18)) for _ in range(9)];l=np.full((N,N),.40 if not i else .26,np.float32);s+=pelo(Z,lambda x,y:(-2.3 if not i else -.85)+R.uniform(-.3,.3),lambda x,y:36,l,l*0,l*.6,735+i,n=6,largo=10)
    return s
# ═══ LA SBARRA e le molle
ARCO=[(246,972),(252,900),(272,790)]+SBARRA+[(926,790),(944,900),(950,972)]
def ferro_s(P,W,q,n=14):
    H,m,t,u=tubo_h(P,lambda t:W,.95,n);H=np.maximum(H,0)+rm_(4,q)*.7+rm_(12,q+1)*1.0;ru=np.clip(-.12+.62*rm_(15,q+2)+.15,0,1);return H,m,fondi(FERRO,RUGG,ru),t
def arco():
    H,m,p,t=ferro_s(ARCO,23,740);return posa(luci(H,p,base=.33,forza=.66,seme=743,bagno=.40,luc=20,viola=.25),m,7,744,(9,14,10,.6))
def sbarra():   # la stessa sbarra, davanti: entra nel muschio
    _,mt=forma();s_,d,_,_=lin(SBARRA[3:10],70);o=np.zeros((N,N),np.float32);o[s_]=np.exp(-(np.maximum(0,d-6)/17)**2);s=immagine(np.zeros((N,N,3),np.float32)+esa('#07050e'),np.clip(np.roll(o,5,0)*mt,0,1)*.88);H,m,p,t=ferro_s(ARCO,23,740);v=sm(560,520,YY);C=luci(H,p,base=.33,forza=.66,seme=743,bagno=.40,luc=20,viola=.25);k=sfoca(m,5.6);s+=immagine(np.zeros((N,N,3),np.float32)+esa(INK),np.clip((k-.13)*9,0,1)*v)+immagine(C,m*v)
    # il muschio trabocca sopra il ferro
    H,m=forma();l=luce_s(H)+.04;g=bagliore(H)*0;kk=ktesta();R=random.Random(745);A=[];B=[];C_=cr(SBARRA[3:10],False,8)
    for i in range(40):
        q=at(C_,R.uniform(.08,.92))
        if R.random()<.55:B.append((q[0]+R.uniform(-8,8),q[1]+R.uniform(15,40)))
        else:A.append((q[0]+R.uniform(-8,8),q[1]-R.uniform(17,34)))
    for a,b in((.29,.40),(.61,.69)):
        for i in range(int((b-a)*560)):
            u=R.uniform(a,b);q=at(C_,u);h=min(1,min(u-a,b-u)/.05);B.append((q[0]+R.uniform(-12,12),q[1]+26-R.uniform(0,44)*h))
    B.sort(key=lambda p:p[1]);l=l-.06;s+=pelo(A,lambda x,y:math.pi/2+(604-x)/900,lambda x,y:27,l,g,kk,746,n=6,largo=11)+pelo(B,lambda x,y:-math.pi/2+(x-604)/420,lambda x,y:34,l,g,kk,747,n=8,largo=13);return s
def molle():
    s='';H,m,p,t=ferro_s([(186,974),(600,970),(1012,972)],15,750);s+=posa(luci(H,p,base=.30,forza=.62,seme=751,bagno=.3,luc=20),m,6,752,(5,12,8,.6))
    for i,x0 in enumerate((206,914)):
        H=np.zeros((N,N),np.float32);M=H.copy()
        for k in range(7):x=x0+k*13.5;h,m,_,_=tubo_h([(x-6,944),(x+7,950),(x+12,974),(x+6,996),(x-6,1002)],lambda t:14.5,.95,8);H=np.where(h>H,h,H);M=np.maximum(M,m)
        s+=posa(luci(H+rm_(4,753+i)*.6,fondi(FERRO,RUGG,np.clip(.1+.6*rm_(14,755+i),0,1)),base=.32,forza=.66,cavo=.06,seme=757,bagno=.35,luc=20,viola=.2),M,7,758,(6,14,9,.7))
        for k in range(6):x=x0+k*13.5+6.7;s+=brush([(x-6,946),(x+7,954),(x+12,976),(x+5,997)],3,.2,.2,INK,.9)
    return s
# ═══ LA TAVOLETTA
SU=[(236,934),(420,930),(604,934),(790,929),(962,934),(1002,980),(1042,1034),(820,1040),(604,1036),(380,1041),(160,1038),(196,986)]
GIU=[(160,1038),(380,1041),(604,1036),(820,1040),(1042,1034),(1040,1060),(1030,1072),(1034,1096),(1028,1120),(860,1126),(604,1124),(340,1128),(170,1121),(166,1080)]
def vena(q,s=9):a=rumore((N,N//s),2.0,q);b=rumore((N,N//(s*2)),4.5,q+1);f=lambda z:np.asarray(Image.fromarray(z.astype(np.float32),'F').resize((N,N),Image.BICUBIC));return f(a)*.7+f(b)*.8
def tavola():
    s='';W=vena(760);WY=YY+rm_(60,762)*5
    ku=np.exp(-(((XX-330)/46)**2+((YY-1078)/15)**2))   # un nodo nel legno
    for i,P in enumerate((SU,GIU)):
        m=masc(cr(P,True,3));H=W*(1.9 if i else 1.4)+rm_(3,763+i)*.6+4*np.sin((WY-1000)*.30+ku*9+W*.6)*(.5 if i else .35);H-=6*np.exp(-((ku-.5)/.08)**2)*i;p=fondi(LEGNO,('#a8b0a0','#5a6260','#191c26'),np.clip(.35+.45*rm_(40,765+i),0,1));p=fondi(p,RUGG,np.clip(.8*np.exp(-((XX-(250 if i else 250))/40)**2)*rm_(12,767)*.4,0,.5));C=luci(H,p,base=.42 if not i else .26,forza=.52,cavo=.05,seme=768+i,viola=.10)
        if not i:C=C*(1-(.62*np.exp(-(np.maximum(0,np.hypot((XX-610)/330,(YY-1000)/52)-.72)/.22)**2))[...,None]);C=schiara(C,bagliore()*.30*sm(1000,1030,YY))
        else:C=C*(1-(.42*sm(1062,1040,YY)+.25*sm(1090,1124,YY))[...,None])
        s+=posa(C,m,9 if i else 7,770+i,None)
        R=random.Random(772+i)
        for _ in range(60 if i else 46):   # vene del legno a china
            y=R.uniform(1046,1116) if i else R.uniform(940,1032);x=R.uniform(200,1010);l=R.uniform(20,90);s+=clip(cr(P,True,3),brush([(x-l,y+R.uniform(-2,2)),(x,y+R.uniform(-2,2)),(x+l,y+R.uniform(-2,2))],R.uniform(1.6,3.6),.5,.5,INK,.75))
        if i:
            for k in range(26):x=R.uniform(560,1020);y=1122-R.uniform(0,20)*R.random();l=R.uniform(14,40);s+=brush([(x-l,y),(x,y+1),(x+l,y)],3.4,.4,.4,INK,.9)
            for k in range(22):x=1030-k*3;l=R.uniform(16,60);y=1048+R.uniform(0,66);s+=clip(cr(P,True,3),brush([(1036,y),(1036-l*.5,y+2),(1036-l,y+3)],3.6,.03,.9))
    for q,w in(([(640,1126),(634,1108),(642,1092),(636,1074)],7),([(300,1040),(280,1012),(292,990)],4.4)):s+=brush(q,w,.05,.9)
    # rosicchiata all'angolo: legno chiaro, solchi dei denti
    B=[(1050,1026),(1000,1030),(996,1044),(1008,1052),(1004,1066),(1018,1074),(1016,1090),(1050,1096)];m=masc(cr(B,True,3))*masc(cr(GIU,True,3))
    H=rm_(5,775)*2
    for k in range(6):y=1034+k*11;H-=7*np.exp(-((YY-y-(XX-1000)*.18)/3.4)**2)
    s+=contorno(m,4,776)+immagine(luci(H,('#f0dcb8','#b08c64','#3c2620'),base=.36,forza=.6,seme=777),m)
    for k in range(6):y=1032+k*11;s+=clip(cr(GIU,True,3),brush([(1000+(k%2)*8,y),(1018,y+4),(1038,y+6)],2.6,.2,.4,INK,.85))
    f=lambda a,b:(222+(a if a<4 else a-.14 if a<5 else a-.30)*54,1062+b*45+math.sin(a*1.3)*2);s+=scritta('GRATIS',f,7.6,1).replace('#efe4cc','#c8442c')
    for x,y,l in((246,1106,12),(400,1106,11),(486,1106,13)):s+=brush([(x,y),(x+1,y+l*.5),(x,y+l)],4.6,.05,.8,'#a8382a',.9)
    for x,y in((214,1010),(988,1000),(272,950),(930,948)):s+=f'<ellipse cx="{x}" cy="{y}" rx="9" ry="5.500" fill="{INK}"/><ellipse cx="{x-1}" cy="{y-1.2}" rx="5.600" ry="3.200" fill="#b0a0a4"/>'
    return s
def coda():   # nuda, ad anelli: esce da sotto il muschio e scavalca il bordo
    P=[(850,1000),(906,974),(962,984),(992,1022),(986,1066),(946,1092),(900,1086),(880,1060),(896,1040)];H,m,t,u=tubo_h(P,lambda t:34*(1-t*.78)+3,.95);H=np.maximum(H,0);A=np.sin(t*150+u*1.2);H=H+A*1.5*m+rm_(4,780)*.7;p=fondi(PELLE,GRIGIO,np.clip(.25+.3*rm_(14,781)+.3*t,0,1));s=posa(luci(H,p,base=.33,forza=.64,cavo=.05,seme=782,bagno=.2,luc=22,viola=.25),m,7,783,(6,12,7,.75));C_=cr(P,False,16)
    for k in range(40):
        g=.03+k*.0235;a=at(C_,g);b=at(C_,min(1,g+.01));dx,dy=b[0]-a[0],b[1]-a[1];n=math.hypot(dx,dy) or 1;w=(34*(1-g*.78)+3)*.5;s+=brush([(a[0]-dy/n*w,a[1]+dx/n*w),(a[0]+dx/n*w*.35,a[1]+dy/n*w*.35),(a[0]+dy/n*w,a[1]-dx/n*w)],2.6,.1,.7,INK,.8)
    return s
# ═══ IL CUSCINO DI MUSCHIO sulla tavoletta
CUS=[(296,1000),(276,958),(306,900),(372,866),(480,850),(730,850),(840,866),(908,900),(936,958),(912,1006),(860,1026),(800,1040),(730,1030),(680,1044),(620,1034),(560,1022),(480,1026),(410,1018),(350,1022)]
def cuscino():
    m=masc(cr(CUS,True,5));H=gonfia(m,90,1500)+rm_(20,790)*9+rm_(8,791)*3;H=sfoca(H,2);l=luce_s(H,.26,.6);g=bagliore(H)*.8;k=np.clip(.36+.4*rm_(40,792),0,1);s=ombra(m,8,16,12,.75)+immagine(np.zeros((N,N,3),np.float32)+esa(INK),np.clip(sfoca(m,5)*3-.4,0,1))+immagine(schiara(luci(H,('#5c6058','#2c2e38','#0c0a14'),base=.28,forza=.6,seme=793),g*.4),np.clip(sfoca(m,3)*2-1,0,1));P=semina(m,14,794);P.sort(key=lambda p:p[1]-abs(p[0]-604)*.15);P=P[::-1]
    P.sort(key=lambda p:-math.hypot((p[0]-604)*.6,(p[1]-880)*1.6));s+=pelo(P,lambda x,y:math.atan2((y-870)*1.5+30,x-604),lambda x,y:27,l,g,k,795,n=8,largo=13);R=random.Random(796)
    for i in range(34):
        x,y=R.uniform(290,925),R.uniform(880,1046)
        if m[int(y),int(x)]>.9 and not(400<x<800 and y<990):s+=rosetta(x,y,R.uniform(9,16),l+.05,g,k,797+i)
    return s
# ═══ GLI OCCHI
def occhi():
    s=''
    # sinistro: nero e lucido, palpebra pesante. dentro ci si vede la fetta
    x,y=OS;A=[(x-60,y+10),(x-36,y-12),(x-2,y-22),(x+32,y-12),(x+56,y+14),(x+34,y+32),(x,y+38),(x-36,y+30)];s+=cornice(A,840);D=cr(A,True,8);m=masc(D);r=np.hypot((XX-x)/58,(YY-y-8)/50);H=np.sqrt(np.clip(1-r*r,0,1))*50;C=luci(H,('#5a4a78','#141020','#050309'),base=.30,forza=.5,seme=841,viola=.35);om=sfoca(np.roll(1-m,8,0),7);C=C*(1-np.clip(om*1.2,0,.8))[...,None];s+=immagine(C,m)
    s+=clip(D,shape([(x-16,y+29),(x+14,y+20),(x+34,y+22),(x+26,y+32),(x-8,y+35)],'#ffe08a','opacity=".92"')+shape([(x-8,y+29),(x+14,y+24),(x+24,y+26),(x+10,y+31)],'#fff8d8','opacity=".9"')+f'<ellipse cx="{x-17}" cy="{y-2}" rx="10" ry="7" fill="#f4f2ff" opacity=".95" transform="rotate(-24 {x-17} {y-2})"/><circle cx="{x-2}" cy="{y+4}" r="2.600" fill="#d8d4f4" opacity=".8"/>')
    s+=brush(A[:5],14,.10,.12)+brush(A[4:]+[A[0]],6,.15,.15)+brush([(a,b+6) for a,b in A[4:]+[A[0]]],4,.2,.2,'#d88890',.9)
    for k in(1,2,3):s+=brush([(x+(a-x)*(1+.05*k),b-9.5*k) for a,b in A[:5]],5-k,.25,.35,INK,.9)
    for k in(1,2):s+=brush([(x+(a-x)*(.95-.06*k),b+5+9*k) for a,b in A[5:]+[A[0]]],4.4-k*.6,.3,.4,INK,.9)
    # destro: la sbarra glielo ha spinto fuori
    x,y=OD;A=[(x+66*math.cos(g)*(1+.03*math.sin(g*5)),y+60*math.sin(g)*(1+.04*math.cos(g*4))) for g in np.linspace(math.pi,math.pi*3,17)[:-1]];s+=cornice(A,842);D=cr(A,True,8);m=masc(D);r=np.hypot((XX-x)/70,(YY-y)/64);H=np.sqrt(np.clip(1-r*r,0,1))*66;ix,iy=x-10,y+6;d=np.hypot(XX-ix,(YY-iy)*1.04);an=np.arctan2(YY-iy,XX-ix);iri=sm(35,32,d+np.sin(an*11)*.7);pu=sm(26,24,d);p=fondi(('#fbf3dc','#c4a898','#54303e'),('#e08a80','#9a3640','#340f1e'),np.clip(sm(34,72,d)*.85+.22*rm_(8,843),0,1));p=fondi(p,('#c8843a','#6a3418','#200c10'),iri);p=fondi(p,('#1a1424','#0a0810','#050308'),pu);C=luci(H,p,base=.42,forza=.55,seme=844,bagno=.25,luc=26,viola=.15);om=sfoca(np.roll(1-m,9,0),8);C=C*(1-np.clip(om*1.1,0,.7))[...,None];C=schiara(C,.5*sm(y+20,y+60,YY)*bagliore());s+=immagine(C,m);R=random.Random(845);v=''
    for k in range(20):
        g=6.283*k/20+R.uniform(-.1,.1);e=[(x+math.cos(g)*64,y+math.sin(g)*58),(x+math.cos(g+R.uniform(-.2,.2))*52,y+math.sin(g+.1)*47),(ix+math.cos(g+R.uniform(-.2,.2))*38,iy+math.sin(g)*36)];v+=brush(e,3.2,.02,.85,'#a01c30',.85)
        if k%2:v+=brush([e[1],(e[1][0]+R.uniform(-9,9),e[1][1]+R.uniform(-9,9)),(e[2][0]+R.uniform(-10,10),e[2][1]+R.uniform(-10,10))],2,.05,.85,'#a01c30',.8)
    v+=brush([(ix+33*math.cos(g),iy+32*math.sin(g)) for g in np.linspace(0,6.6,26)],4,.05,.05,INK,.9)+shape([(ix-12,iy+16),(ix+6,iy+10),(ix+18,iy+11),(ix+12,iy+18),(ix-6,iy+20)],'#ffe08a','opacity=".95"')+f'<ellipse cx="{ix-13}" cy="{iy-14}" rx="8.500" ry="6" fill="#fff" opacity=".97"/>'
    s+=clip(D,v)+brush([(x+68*math.cos(g),y+62*math.sin(g)) for g in np.linspace(math.pi*.95,math.pi*2.08,16)],13,.12,.12)+brush([(x+67*math.cos(g),y+61*math.sin(g)) for g in np.linspace(math.pi*2.05,math.pi*2.98,14)],8,.12,.12)+brush([(x+75*math.cos(g),y+69*math.sin(g)) for g in np.linspace(math.pi*2.1,math.pi*2.92,14)],4.4,.2,.2,'#d88890',.9)
    for k in(1,2):s+=brush([(x+(70+11*k)*math.cos(g),y+(64+10*k)*math.sin(g)) for g in np.linspace(math.pi*(2.10+.05*k),math.pi*(2.86-.06*k),12)],4.6-k*.7,.3,.4,INK,.9)
    for k in(1,2):s+=brush([(x+(70+10*k)*math.cos(g),y+(62+9*k)*math.sin(g)) for g in np.linspace(math.pi*(1.10+.05*k),math.pi*(1.80-.05*k),12)],4.6-k*.7,.3,.4,INK,.9)
    return s
def cornice(A,q):   # pelle nuda attorno all'occhio: rosa, sfuma nel pelo
    cx,cy=sum(a for a,_ in A)/len(A),sum(b for _,b in A)/len(A);W=max(a for a,_ in A)-cx;h=max(b for _,b in A)-cy;r=np.hypot((XX-cx)/(W+16),(YY-cy)/(h+17));H,_=forma();H=H+rm_(5,q)*1.4;C=schiara(luci(H,PELLE,base=.26,forza=.60,cavo=.03,seme=q),bagliore(H)*.6);C=C*(1-.35*sm(cy+10,cy-h,YY))[...,None];return immagine(C,sm(1.10,.90,r+.05*rm_(6,q+1)))
# ═══ LA FETTA DI LUNA: sopra la crosta coi crateri, davanti la pasta che fa luce
CROSTA=[(424,874),(446,846),(492,832),(556,828),(606,834),(662,827),(724,830),(768,845),(788,874),(742,880),(676,876),(606,882),(530,877),(470,882)]
FETTA=[(424,872),(470,880),(530,875),(606,880),(676,874),(742,878),(788,872),(786,930),(772,976),(716,992),(604,1000),(500,994),(440,978),(426,930)]
BUF=((590,952,25,20),(640,926,13,11),(556,918,11,9),(668,972,17,12),(530,968,9,7),(622,984,7,5),(610,902,7,5),(566,986,8,5))
CRAT=((500,853,22,8),(556,846,13,5),(690,849,24,9),(744,858,13,5),(650,842,9,3.5),(462,864,9,4))
def fetta():
    m=masc(cr(FETTA,True,3));H=gonfia(m,30,420)*.7+rm_(12,860)*2.2+rm_(4,861)*1.1+rm_(2,862)*.5
    for x,y,a,b in BUF:q=np.hypot((XX-x)/a,(YY-y)/b);H+=-a*1.0*np.clip(1-q**3,0,1)+a*.30*np.exp(-((q-1.12)/.16)**2)
    C=luci(H,LUNA,base=.56,forza=.44,cavo=.030,seme=863,bagno=.2,luc=18)
    for x,y,a,b in BUF:q=np.hypot((XX-x)/a,(YY-y)/b);C=C*(1-.35*sm(1.,.5,q)*sm(y+b*.6,y-b*.8,YY))[...,None]
    c=masc(cr(CROSTA,True,3));h=gonfia(c,12,130)+rm_(9,866)*1.6+rm_(3,867)*.8
    for x,y,a,b in CRAT:q=np.hypot((XX-x)/a,(YY-y)/b);h+=-6*np.clip(1-q**2,0,1)+3.4*np.exp(-((q-1.10)/.18)**2)
    s=immagine(np.zeros((N,N,3),np.float32)+esa('#ffe49a'),np.clip(.44*np.exp(-(np.hypot((XX-FX)/235,(YY-FY-8)/135))**2*1.6)-.02,0,1)*sm(1.5,1.0,np.hypot((XX-FX)/235,(YY-FY-8)/135)))+posa(C,m,7,864,(4,10,8,.5))+posa(luci(h,('#e4e4f2','#9a9ab8','#34304e'),base=.46,forza=.56,cavo=.05,seme=868),c,5,869,None)
    for x,y,a,b in BUF:s+=brush([(x+a*math.cos(g),y+b*math.sin(g)) for g in np.linspace(-3.3,.2,10)],min(5,2+a*.12),.3,.3,'#3a2214')+brush([(x+a*1.03*math.cos(g),y+b*1.05*math.sin(g)) for g in np.linspace(.5,2.6,8)],2.4,.3,.3,'#fffbe0',.9)
    for x,y,a,b in CRAT:s+=brush([(x+a*math.cos(g),y+b*math.sin(g)) for g in np.linspace(-3.4,.3,10)],2.6,.3,.3,INK,.9)
    R=random.Random(865)
    for k in range(20):x=R.uniform(540,690);y=R.uniform(890,988);s+=f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{R.uniform(1.1,2.4):.1f}" fill="#4a3018" opacity=".75"/>'
    for k in range(18):x=520+k*11;l=R.uniform(8,18);s+=brush([(x,996),(x+3,996-l*.5),(x+2,996-l)],3,.05,.9,'#3a2214',.8)
    for x in(478,524,716,762):s+=brush([(x,881),(x+2,890),(x-1,902)],3,.05,.9,'#5a3a1c',.8)
    return s
def denti():   # gli incisivi: lunghi, gialli, piantati nella fetta
    s=immagine(np.zeros((N,N,3),np.float32)+esa('#0c0509'),np.clip(1.2*np.exp(-(np.hypot((XX-606)/66,(YY-816)/36))**4),0,1))
    for i,P in enumerate(([(570,780),(602,780),(604,822),(601,884),(586,892),(574,880),(570,822)],[(607,780),(640,780),(640,820),(635,876),(626,890),(610,884),(607,822)])):
        m=masc(cr(P,True,5));H=gonfia(m,15,140)+rm_(4,870+i)*.7;solco(H,[(P[0][0]+17,790),(P[0][0]+16,860)],2.4,3,1,.1,.3);p=fondi(('#ffe8a8','#c88a3c','#4a2414'),('#f8f0d8','#c0a880','#4a3428'),sm(800,866,YY)*.6);s+=posa(schiara(luci(H,p,base=.36,forza=.58,seme=872+i,bagno=.35,luc=22),bagliore()*.25),m,6,874+i,(3,7,5,.6))
        for k in range(3):s+=brush([(P[0][0]+7+k*9,800+k*7),(P[0][0]+8+k*9,820+k*9),(P[0][0]+7+k*9,838+k*5)],2.4,.2,.7,'#6a3418',.75)
    for x,a in((576,-1),(596,.2),(622,.1),(640,1)):s+=brush([(x,886),(x+a*9,896),(x+a*16,912)],4,.05,.85,'#3a2214',.9)   # crepe nella fetta
    for x,y,a in((560,872,4),(652,870,5),(664,862,3)):s+=shape([(x-a,y+1),(x-a*.4,y-a*.9),(x+a*.7,y-a*.6),(x+a*1.1,y+a*.3),(x+a*.2,y+a*.8)],'#f4deA0'.lower(),f'stroke="{INK}" stroke-width="1.800"')
    return s
# ═══ IL MUSO: una pelle sola col naso
MUSO=[(500,640),(478,700),(484,760),(512,794),(556,806),(590,798),(604,786),(620,798),(656,806),(700,792),(726,756),(730,700),(708,640),(660,600),(604,588),(548,600)]
def muso():
    H,_=forma();H=H.copy();H+=rm_(5,880)*1.0;solco(H,[(604,692),(603,730),(604,790)],5,20,7,.1,.05);bozza(H,574,672,13,9,-20,-20,2.4);bozza(H,634,672,13,9,-20,20,2.4);solco(H,[(604,650),(604,690)],4,9,3,.2,.1);solco(H,[(566,690),(584,698),(604,692),(624,698),(642,690)],4.5,12,0,.2,.2)
    m=masc(cr(MUSO,True,6));na=np.exp(-(np.hypot((XX-604)/45,(YY-669)/30))**4);r=np.hypot((XX-604)/128,(YY-704)/104);f=np.clip(sm(1.0,.70,r+.06*rm_(8,881))+sm(730,768,YY),0,1);l=luci(H,fondi(fondi(GRIGIO,PELLE,np.clip(.30+.25*rm_(20,882)+.25*sm(740,800,YY),0,1)),('#e8a0a4','#8e4658','#2a0e1c'),na),base=.30,forza=.64,cavo=.035,seme=883,viola=.22,bagno=.30*na,luc=18);g=bagliore(H);C=schiara(l,g*1.0);giu=sm(738,770,YY);k=sfoca(m,5);s=immagine(np.zeros((N,N,3),np.float32)+esa('#0c0514'),np.roll(sfoca(m,8),9,0)*sm(760,800,YY)*.7*(1-m))+immagine(np.zeros((N,N,3),np.float32)+esa(INK),np.clip((k-.13)*9,0,1)*giu)+immagine(C,m*f)
    # peluria corta, dal naso verso fuori
    L=luce_s(H,.36,.6);P=[p for p in semina(m*(na<.12)*(np.abs(XX-604)>7),8.5,884) if not(p[1]>786) and math.hypot((p[0]-OS[0])/68,(p[1]-OS[1]-4)/50)>1 and math.hypot((p[0]-OD[0])/84,(p[1]-OD[1])/76)>1];P.sort(key=lambda p:-math.hypot(p[0]-604,p[1]-676));kk=np.clip(.2+.3*rm_(30,885),0,1)
    s+=pelo(P,lambda x,y:math.atan2(y-668+8,x-604),lambda x,y:9+.07*math.hypot(x-604,y-676),L,g,kk,886,n=3,largo=7,w=1.9,ink=.55)
    # naso e labbro spaccato
    s+=''.join(shape([(604+v*x,y) for x,y in((14,672),(24,662),(36,664),(43,674),(41,684),(33,680),(25,677),(17,679))],'#0c050c')+brush([(604+v*x,y) for x,y in((38,686),(46,680),(48,668),(42,656))],4,.2,.5) for v in(-1,1))+brush([(562,664),(574,648),(604,641),(634,648),(646,664)],4.6,.35,.35,INK,.9)+brush([(566,690),(584,698),(604,692),(624,698),(642,690)],5.4,.3,.3)+brush([(604,664),(603,678),(604,692),(602,730),(604,760),(604,788)],6.4,.25,.10)
    for a,b in(((604,786),(590,800)),((604,786),(620,800))):s+=brush([a,((a[0]+b[0])/2,(a[1]+b[1])/2-1),b],5,.1,.2)
    for x,y in PORI:s+=f'<circle cx="{x}" cy="{y}" r="4.200" fill="{INK}"/>'
    for q in([(540,626),(560,616),(584,614)],[(668,626),(648,616),(624,614)],[(552,604),(576,596),(596,596)],[(656,604),(632,596),(612,596)]):s+=brush(q,4,.3,.4,INK,.85)   # arriccia il naso
    return s
PORI=((532,730),(560,744),(524,758),(552,772),(674,730),(648,744),(684,758),(656,772))
# ═══ LO STRAPPO: la guancia non c'e' piu', sotto si vedono i molari e il muschio che ci cresce
BUCO=[(-66,6),(-52,-22),(-30,-20),(-16,-37),(12,-30),(26,-42),(48,-30),(52,-14),(70,-6),(58,12),(62,26),(36,26),(28,40),(4,31),(-18,40),(-32,27),(-54,28)]
def strappo():
    P=[loc(*q) for q in BUCO];H,_m=forma();D=cr(P,True,3);m=masc(D);H=H+rm_(5,1000)*1.6-10*np.exp(-((STR-.8)/.2)**2)+13*np.exp(-((STR-1.10)/.16)**2);k=np.clip(sm(1.36,1.12,STR+.09*rm_(7,1001)),0,1)*sm(.5,.95,sfoca(_m,5))
    s=immagine(luci(H,fondi(('#e8a8a0','#9a4452','#300c1c'),PELLE,sm(.95,1.35,STR)),base=.28,forza=.62,cavo=.04,seme=1002,bagno=.4,luc=22,viola=.15),k)
    f=np.clip(1-STR,0,1);C=esa('#2a0a14')*(.35+1.3*f)[...,None]+esa('#16060e')*.6;s+=contorno(m,6,1003)+immagine(np.clip(C,0,1),m)
    G=np.zeros((N,N),np.float32);M=G.copy();d='';R=random.Random(1004)
    for su in(-1,1):   # gengive e molari, sopra e sotto
        g=masc(cr([loc(-64,su*17),loc(-30,su*20),loc(6,su*22),loc(40,su*20),loc(66,su*14),loc(66,su*52),loc(0,su*58),loc(-64,su*52)],True,4))*m;h=gonfia(g,12,120)+rm_(6,1005+su)*1.4;d+=contorno(g,3.4,1006+su)+immagine(luci(h,('#d8707c','#7c2638','#220812'),base=.28,forza=.6,seme=1007+su,bagno=.6,luc=26),g)
        for q in range(5):
            if su<0 and q==3:continue
            u=-46+q*23+R.uniform(-2,2);w=10.5;a=R.uniform(-.8,.8);y0,y1=su*(29+R.uniform(-2,2)),su*(4+R.uniform(-2,3));B=[loc(u-w*.8,y0),loc(u+w*.8,y0),loc(u+w+a,(y0+y1)/2),loc(u+w*.9+a,y1),loc(u+w*.35,y1+su*2.4),loc(u-w*.3,y1-su*1.0),loc(u-w*.95+a,y1),loc(u-w+a,(y0+y1)/2)];z=masc(cr(B,True,4))*m;h=gonfia(z,9,90)+rm_(3,1010+q)*.6;p=fondi(('#f8e4b0','#b88c4c','#40221a'),('#d8d0a0','#7c7a50','#22201c'),np.clip(.35+.5*rm_(7,1015+q+su),0,1)*.7);d+=posa(luci(h,p,base=.34,forza=.60,seme=1020+q,bagno=.4,luc=22),z,3.6,1025+q+su,(2,4,3,.6))
            for h_ in range(2):e=u-4+h_*8;d+=brush([loc(e,y0*.95),loc(e+1,(y0+y1)*.5),loc(e,y1*1.6)],2,.1,.8,'#4a2416',.8)
    s+=clip(D,d)
    om=sfoca(np.roll(1-m,7,0),6)*m;s+=immagine(np.zeros((N,N,3),np.float32)+esa('#0a0208'),np.clip(om*1.1,0,.75)*m)
    for q in([(-34,-26),(-30,-4),(-36,24)],[(18,-38),(26,-6),(16,30)],[(44,-34),(40,-14),(46,8)]):   # fili di pelle rimasti attaccati
        L=[loc(*z) for z in q];s+=brush(L,8.4,.35,.35)+brush(L,4.6,.35,.35,'#b0525e')+brush([(x-.9,y-.6) for x,y in L],1.5,.3,.3,'#f0b8b0',.9)
    for q in range(len(P)):   # sbavature d'inchiostro lungo il bordo
        x,y=P[q];a=math.atan2(y-SC[1],x-SC[0]);l=R.uniform(10,24);s+=brush([(x,y),(x+math.cos(a+.2)*l*.6,y+math.sin(a+.2)*l*.6),(x+math.cos(a+.1)*l,y+math.sin(a+.1)*l)],4.2,.04,.9)
    H,mm=forma();l=luce_s(H);g=bagliore(H)*0;kk=np.clip(.35+.4*rm_(30,1030),0,1);Z=[loc(-70+R.uniform(-4,4),R.uniform(-20,24)) for _ in range(5)]+[loc(R.uniform(-60,60),46+R.uniform(-2,6)) for _ in range(9)]+[loc(R.uniform(-54,62),-50+R.uniform(-6,2)) for _ in range(8)]
    s+=pelo(Z,lambda x,y:math.atan2(y-690+30,x-604)+R.uniform(-.3,.3),lambda x,y:22,l,g,kk,1031,n=6,largo=11)
    for u,v,r in((-30,35,10),(4,37,12),(50,30,9)):x,y=loc(u,v);s+=rosetta(x,y,r,l+.18,g,1032+int(u))   if False else rosetta(x,y,r,l+.14,g,kk,1032+int(u))
    return s
# ═══ LE ZAMPE: ossute, con le unghie. Non mollano. Dorso e dita sono una pelle sola
OSSA_=('#fff4d8','#a89070','#2c1e28')
sm_=lambda t:min(1,max(0,(t-.45)/.04))
def mano(i):
    v=1 if i==0 else -1;mi=lambda P:P if i==0 else [(1210-x,y-8+(x-430)*.03) for x,y in P];x_=XX if i==0 else 1210-XX
    DITA=[([(428,966),(464,992),(500,1000),(532,992)],22),([(430,944),(474,956),(514,958),(548,950)],24),([(430,922),(476,922),(516,920),(552,912)],25),([(430,900),(462,878),(494,863),(526,860)],24)]
    if i:DITA[2]=([(430,922),(474,918),(514,916),(556,914)],25);DITA[0]=([(428,966),(466,992),(494,1002),(520,1000)],22)
    br=mi([(358,984),(376,958),(398,940),(424,928)]);Hs=[];Ms=[];OS_=np.zeros((N,N),np.float32);un='';ink=''
    h,m,t,u=tubo_h(br,lambda t:50+12*t,.9);Hs.append(np.maximum(h,0));Ms.append(m)
    d=mi([(398,950),(392,918),(406,892),(434,884),(458,892),(466,916),(464,946),(446,972),(418,972)]);m=masc(cr(d,True,5));h=gonfia(m,28,260)
    for y0 in(902,922,944,966):h+=8*np.exp(-((YY-y0+8*i-(x_-430)*.10)/6)**2)*sm(404,440,x_)*m
    Hs.append(h);Ms.append(m)
    for k,(P,W) in enumerate(DITA):
        P=mi(P);osso=i==1 and k==2;h,m,t,u=tubo_h(P,lambda t:W*(1-.28*t+.20*math.exp(-((t-.42)/.09)**2)+.14*math.exp(-((t-.76)/.07)**2)-(.34*sm_(t)*(1-1.0*math.exp(-((t-.76)/.06)**2)-.8*math.exp(-((t-1)/.07)**2)) if osso else 0)),.95);h=np.maximum(h,0)
        for c in(.42,.76):h-=1.8*np.exp(-((np.sin((t-c)*120)))**2*4)*np.exp(-((t-c)/.06)**2)*m
        Hs.append(h);Ms.append(m)
        if osso:OS_=np.maximum(OS_,m*sm(.47,.50,t+.02*rm_(4,1040)))
        a,b=P[-2],P[-1];g=math.atan2(b[1]-a[1],b[0]-a[0]);u_=lambda p,q:(b[0]+math.cos(g)*p-math.sin(g)*q*v,b[1]+math.sin(g)*p+math.cos(g)*q*v);U=[u_(-10,-8),u_(4,-9),u_(19,-5),u_(31,5),u_(37,17),u_(24,13),u_(12,9),u_(0,9),u_(-9,8)];mu=masc(cr(U,True,4));un+=posa(schiara(luci(gonfia(mu,10,90),('#efe0c0','#9a7a62','#33202a'),base=.38,forza=.58,seme=896+k,bagno=.35,luc=20),bagliore()*.25),mu,5,897+k,(3,6,4,.65))+brush([u_(2,-3),u_(16,1),u_(28,10)],2,.2,.6,INK,.6);C_=cr(P,False,14)
        for c in(.37,.42,.47,.73,.78):
            q=at(C_,c);z=at(C_,c+.01);dx,dy=z[0]-q[0],z[1]-q[1];n=math.hypot(dx,dy) or 1;w=W*.34
            if not(osso and c>.45):ink+=brush([(q[0]-dy/n*w,q[1]+dx/n*w),(q[0]+dx/n*2.4,q[1]+dy/n*2.4),(q[0]+dy/n*w,q[1]-dx/n*w)],2.6,.25,.35,INK,.85)
        for j in range(8):c=.16+j*.095;q=at(C_,c);ink+=brush([(q[0],q[1]+W*.40),(q[0]+3*v,q[1]+W*.26),(q[0]+6*v,q[1]+W*.10)],2.8,.05,.9,INK,.85)
        if osso:   # la pelle finisce qui, il resto e' osso
            q=at(C_,.475);ink+=brush([(q[0]+5*v,q[1]-13),(q[0]-1*v,q[1]-6),(q[0]+5*v,q[1]),(q[0]-2*v,q[1]+6),(q[0]+4*v,q[1]+13)],4.6,.2,.2)
            for c in(.60,.68,.88):q=at(C_,c);ink+=brush([(q[0]-5,q[1]+2),(q[0],q[1]+3),(q[0]+6,q[1]+2)],2.2,.3,.4,'#4a3028',.8)
    H=np.stack(Hs);M=np.maximum.reduce(Ms)*sm(-2,16,(x_-350)*.62-(YY-992)*.78+rm_(7,1041)*3);H=(3.2*np.log(np.exp(np.clip(H,0,200)/3.2).sum(0))-3.2*math.log(len(Hs)))*M+rm_(5,890+i)*1.1+rm_(2.4,894+i)*.4;p=fondi(fondi(PELLE,GRIGIO,np.clip(.20+.25*rm_(14,891+i),0,1)),OSSA_,OS_);C=schiara(luci(H,p,base=.30,forza=.62,cavo=.05,seme=892+i,bagno=.18,luc=22,viola=.18),bagliore(H,80,40)*.50);s=un+posa(C,M,5.6,893+i,(6,11,8,.65))+ink
    for y0 in(912,933,955):s+=brush(mi([(430,y0-1),(446,y0),(466,y0+2)]),4.4,.6,.15)   # tra una nocca e l'altra
    for a,b,c in((404,914,22),(402,930,18),(406,948,20)):s+=brush(mi([(a,b),(a+c*.5,b+1),(a+c,b+3)]),2.6,.3,.5,INK,.7)
    for j in (1,2,4):q=at(cr(br,False,10),.42+j*.05);s+=brush([(q[0]+(6 if i==0 else 14),q[1]+22),(q[0]+4,q[1]+14),(q[0]-1,q[1]+5)],3,.05,.9,INK,.85)
    # il braccio esce dal muschio: i ciuffi gli salgono addosso
    l=np.full((N,N),.42-.10*i,np.float32)-.10*sm(980,1020,YY);R=random.Random(908+i);Z=[(350+R.uniform(-44,44),992+R.uniform(-40,34)) for _ in range(74)];Z=[p for p in Z if (p[0]-350)*.62-(p[1]-992)*.78<30];Z=mi(sorted(Z,key=lambda p:-((p[0]-350)*.62-(p[1]-992)*.78)));s+=pelo(Z,lambda x,y:-math.pi/2+(.62 if i==0 else -.62)+R.uniform(-.35,.35),lambda x,y:29,l,bagliore()*.10,np.clip(.36+.4*rm_(40,792),0,1),909+i,n=8,largo=13);return s
# ═══ GLI STELI: in testa e al posto dei baffi
def stelo(P,g,q,w=6.4,col='#b4553c'):   # un filo rosso che porta una capsula coi dentini
    R=random.Random(q);s=brush(P,w+4.6,.04,.10)+brush(P,w,.04,.10,col)+brush([(x-w*.2,y-w*.2) for x,y in P],w*.34,.1,.2,'#f0b08c',.85);a,b=P[-2],P[-1];an=math.atan2(b[1]-a[1],b[0]-a[0]);f=lambda u,v:(b[0]+math.cos(an)*u*g-math.sin(an)*v*g,b[1]+math.sin(an)*u*g+math.cos(an)*v*g)
    for j in range(7):v=-.36+.72*j/6;s+=shape([f(1.62,v-.09),f(2.02+R.uniform(-.1,.1),v*1.2),f(1.62,v+.09)],'#f2e6c0',f'stroke="{INK}" stroke-width="{max(1.4,g*.10):.1f}"')   # i dentini della capsula
    C_=[f(-.12,-.18),f(.35,-.50),f(1.0,-.62),f(1.6,-.46),f(1.72,0),f(1.6,.46),f(1.0,.62),f(.35,.50),f(-.12,.18)];m=masc(cr(C_,True,5));H=gonfia(m,g*.8,120)+rm_(3,q)*.6;s+=posa(luci(H,fondi(('#d8c48c','#8a6a3c','#2c1a1c'),('#c87850','#7a3426','#260e14'),np.clip(.4+.4*rm_(9,q+1),0,1)),base=.34,forza=.64,seme=q,bagno=.25,luc=20,viola=.2),m,max(3.4,g*.24),q+2,(3,5,4,.45) if g>12 else None)
    for u in(.45,.85,1.25):s+=brush([f(u,.50),f(u+.05,.28),f(u+.02,.02)],max(1.6,g*.13),.05,.9,INK,.85)
    return s+brush([f(1.60,-.44),f(1.74,0),f(1.60,.44)],max(2,g*.18),.2,.2,INK,.95)
def cresta():
    s=''
    for k,(P,g) in enumerate((([(452,344),(436,286),(402,244),(362,238)],15),([(506,312),(500,236),(474,180),(438,164)],17),([(556,296),(560,214),(548,142),(516,112)],18),([(612,290),(622,196),(640,128),(676,106)],19),([(664,300),(684,228),(718,184),(754,184)],16),([(720,318),(752,262),(790,240),(822,254)],15),([(586,300),(584,250),(596,212),(620,204)],12),([(478,330),(458,290),(462,250),(484,232)],11),([(760,344),(792,312),(826,306),(846,322)],11))):s+=stelo(P,g,920+k*5,6.2 if g>13 else 5)
    H,m=forma();l=luce_s(H)+.03;g=bagliore(H)*0;kk=ktesta()+.12;R=random.Random(919);Z=[(R.uniform(436,784),0) for _ in range(44)];Z=[(x,float(np.interp(x,[430,516,610,704,790],[338,306,296,308,342]))+R.uniform(0,22)) for x,_ in Z];return s+pelo(sorted(Z,key=lambda p:p[1]),verso_t,lambda x,y:34,l,g,kk,918)   # le radici degli steli stanno nel pelo
def baffi():
    s=''
    for k,(P,g) in enumerate((([(532,730),(446,700),(352,690),(270,716)],9),([(560,744),(450,738),(340,752),(250,800)],10),([(524,758),(440,778),(356,820),(300,872)],9),([(674,730),(760,680),(856,656),(946,670)],9),([(648,744),(760,706),(876,700),(974,736)],10))):s+=stelo(P,g,980+k*5,3.2,'#c8785c')
    return s
PARTI=[tavola,molle,arco,coda,cuscino,orecchie,testa,cresta,sbarra,occhi,strappo,fetta,denti,muso,lambda:mano(0),lambda:mano(1),baffi]
def fai(k):
    import pezzi;pezzi.nid[0]=5000000+k*3000;random.seed(1900+k);return PARTI[k]()
if __name__=='__main__':
    from multiprocessing import Pool
    with Pool(4) as p:salva('strati/muschio.svg',1200,1200,''.join(p.map(fai,range(len(PARTI)),chunksize=1)))
