# Il pentolino che Nonna Nebula lascia appeso sotto la mensola. Smalto blu notte da cucina della nonna: gli schizzi bianchi sono stelle, il pomello e' il Saturno dei suoi orecchini,
# il manico ha la fodera di lana ai ferri. Dentro il brodo e' vivo: una galassia con un occhio in mezzo. Due versioni: 'pentolino' (coperchio socchiuso, sbircia) e 'pentolino-bolle' (scoperchiato, le polpette girano in orbita)
import sys
from resina import *
from resina import _n
from valvola import pezzo,liscio,GHI,OTT,ACQ
SM=('#8ea4e6','#273680','#070a24');CRE=('#fdf3da','#cdb394','#4c3446');FE=('#aaa0b2','#4a4454','#100e18');RU=('#d88a4e','#7a381e','#1e0e14');RA=('#ffc49a','#b05c36','#36121e');LA=('#ea6f82','#8c2140','#280818');LA2=('#fff0c8','#d8a24a','#4a2418');GX=('#d9b0ff','#5c32a4','#120726')
CX,Y0,RX,RY=600,566,312,94   # la bocca della pentola
def raggio(v):   # profilo: collo, pancia, fondo che rientra
    t=np.clip((v-Y0)/440,0,1);return RX-10+52*np.sin(np.clip(t*1.55,0,1)*np.pi/2)-88*np.clip((t-.52)/.48,0,1)**2.1
def giro(R0=340):   # superficie di rotazione vista un filo dall'alto: v = quota sul profilo, u = -1..1, c = quanto guarda verso di noi
    R=np.full((N,N),float(R0),np.float32)
    for _ in range(5):u=np.clip((XX-CX)/R,-1,1);c=np.sqrt(1-u*u);v=YY-.30*R*c;R=raggio(v)
    u=(XX-CX)/R;return v,u,np.sqrt(np.clip(1-u*u,0,1)),R
V,U,CC,RR=giro();VB=1012   # fondo
def gocce(L,z=3):   # macchie irregolari: (x,y,rx,ry,rot)
    im=Image.new('L',(N*z,N*z),0);d=ImageDraw.Draw(im);R=random.Random(len(L))
    for x,y,a,b,r in L:
        n=22;k1,k2=R.uniform(0,6),R.uniform(0,6);f=[1+.13*math.sin(i*.571+k1)+.09*math.sin(i*.857+k2) for i in range(n)];d.polygon([((x+math.cos(i*6.283/n)*a*f[i]*math.cos(r)-math.sin(i*6.283/n)*b*f[i]*math.sin(r))*z,(y+math.cos(i*6.283/n)*a*f[i]*math.sin(r)+math.sin(i*6.283/n)*b*f[i]*math.cos(r))*z) for i in range(n)],fill=255)
    return np.asarray(im.resize((N,N),Image.BOX),np.float32)/255
def stelle(seme,n,via=1.):   # schizzi di smalto bianco: piccoli, qualcuno grosso, piu' fitti lungo una via lattea di traverso
    R=random.Random(seme);L=[]
    while len(L)<n:   # senza ammassi: due schizzi non si toccano
        f=R.uniform(-1.45,1.45);q=R.uniform(0,1);d=abs(q-(.40+.26*math.sin(f*1.1+.5)))
        if R.random()>.16+via*math.exp(-(d/.13)**2):continue
        v=Y0+20+q*400;r=float(raggio(np.float32(v)));k=math.cos(f);z=R.choice((2,2.4,2.8,3.4,4.2,4.8,6.4,9.5)) if d<.16 else R.choice((2,2.6,3.2,4.4,6));X,Y=CX+r*math.sin(f),v+.30*r*k
        if any(math.hypot(X-a,Y-b)<(z+c)*1.5+2 for a,b,c,_,_ in L):continue
        L.append((X,Y,z*max(.3,k),z*R.uniform(.8,1.15),R.uniform(-.4,.4)))
    return gocce(L)
def scheggia(P,seme):   # smalto saltato: orlo chiaro spezzato, poi ferro e ruggine
    m=masc(cr(P,True,8));k=sfoca(m,1.2);g=np.clip(sfoca(m,5)*1.6,0,1)*(1-k);return k,g
SCH=[[(664,648),(700,640),(742,634),(752,652),(738,676),(716,672),(706,694),(684,684),(672,668)],[(330,900),(352,884),(372,896),(394,928),(420,944),(430,970),(404,978),(378,960),(350,946),(334,922)],[(806,966),(834,940),(862,924),(872,936),(850,964),(824,990),(800,996)]]
def corpo(ap):   # la pancia
    m=np.clip((RR-np.abs(XX-CX))+.5,0,1)*np.clip(V-Y0+.5,0,1)*np.clip(VB-V+.5,0,1);b=np.sqrt(np.clip(1-np.clip((V-(VB-86))/90,0,1)**2,0,1));H=CC*RR*.78*(.30+.70*b)+rm_(46,1)*3.2+rm_(15,2)*.7
    H=H-34*np.exp(-np.clip(V-Y0,0,99)/16)*CC   # il collo entra sotto l'orlo
    for x,y,r,h in((470,820,58,-9),(792,772,46,-7),(560,1010,64,-7)):H=H+h*qq(x,y,r,r*.8)   # ammaccature
    st=sfoca(stelle(3,250),.7);p=fondi(SM,('#6e5cb4','#2c1f62','#0a0720'),np.clip(rm_(60,3)*.4+.05,0,.7));p=fondi(p,('#5fa3c4','#1c4a72','#081426'),np.clip(rm_(48,4)*.45-.16,0,.6));co=np.interp(U,np.linspace(-1,1,260),np.clip(sfoca(np.random.default_rng(6).standard_normal((3,260)).astype(np.float32),2.2)[1]*2.2,0,1));p=fondi(p,('#8a6a58','#3a2630','#0e0810'),co*(1-sm(Y0+90,Y0+330,V+rm_(20,15)*40))*.60);fu=np.interp(U,np.linspace(-1,1,90),sfoca(np.random.default_rng(7).standard_normal((3,90)).astype(np.float32),2.)[1])*120;p=fondi(p,('#4e4858','#1e1a26','#07050a'),np.clip(sm(VB-215,VB-25,V+fu+rm_(26,5)*26)*.97,0,.94))
    p=fondi(p,('#fffdf0','#dfe0f4','#56547c'),st*(1-.8*sm(VB-120,VB-20,V)));H=H+st*.5;fe=np.zeros((N,N),np.float32);al=fe.copy()
    for i,P in enumerate(SCH):k,g=scheggia(P,i);fe=np.maximum(fe,k);al=np.maximum(al,g)
    H=H-6*sfoca(fe,1.6)+fe*(rm_(5,6)*1.1+rm_(12,7)*1.4);p=fondi(p,('#fff4dc','#d8c4b0','#5a4650'),np.clip(al*1.5-.2,0,.85)*(1-fe));p=fondi(p,('#6a5c66','#2e2430','#0a080e'),fe);p=fondi(p,RU,fe*np.clip(.55+rm_(9,8)*.5,0,1))
    s=pezzo(H,m,p,9,10,(20,26,20,.62),q=4,base=.32,forza=.70,cavo=.034,bagno=.50*(1-.8*fe)*(1-.7*sm(VB-200,VB-60,V)),luc=36,viola=.22,scuro=.12*sm(.55,1,U)+.10*sm(VB-130,VB,V)+.42*np.exp(-np.clip(V-Y0-14,0,300)/20)-.0*ap)
    # riflesso di finestra sullo smalto, storto come la pancia
    lu=np.exp(-((U+.62)/.085)**4)*sm(Y0+70,Y0+130,V)*(1-sm(VB-230,VB-130,V+18*np.sin(U*30)));lu=lu*(1-.9*np.exp(-((V-Y0-196)/7)**2));s+=lucido(lu*.74*(1-fe),m,'#e8efff')+lucido(.34*np.exp(-((U+.40)/.03)**2)*sm(Y0+80,Y0+130,V)*(1-sm(VB-280,VB-200,V))*(1-fe),m,'#d8e2ff')
    R=random.Random(21)
    for x,y,a in((352,884,-1.9),(394,926,-.5),(430,968,.5),(322,900,3.0),(742,636,-.4),(806,960,2.7),(840,936,-1.7),(866,926,-1.0)):
        l=R.uniform(26,58);P_=[(x,y)]
        for _ in range(4):a+=R.uniform(-.5,.5);P_.append((P_[-1][0]+math.cos(a)*l/4,P_[-1][1]+math.sin(a)*l/4))
        s+=brush(P_,3.6,.02,.8,INK,.8)+brush([(u+2,v+2) for u,v in P_[:4]],1.6,.02,.8,'#c8d4ff',.45)
    s+=hatch([(916,700),(930,800),(900,920),(820,1030)],[(838,720),(846,800),(810,900),(740,1000)],40,4.6,.03,lo=.12,hi=.5)+hatch([(300,980),(262,860),(258,740)],[(372,940),(330,850),(318,750)],26,4,.03,lo=.10,hi=.38)+hatch([(440,1072),(600,1098),(770,1068)],[(450,1010),(600,1034),(752,1010)],34,4.2,.03,lo=.12,hi=.45)
    return s+toppa()
def toppa():   # una toppa di rame ribattuta: la pentola e' piu' vecchia di molti pianeti
    P=[(744,800),(790,786),(842,768),(866,792),(868,846),(850,892),(806,912),(762,918),(742,886),(738,838)];m=masc(cr(P,True,8));e=sfoca(m,7);H=CC*RR*.62*1.+np.clip(e*22,0,11)+rm_(7,21)*1.0+rm_(22,22)*2.2;p=fondi(RA,('#8fd0b4','#3d7a6c','#142a2c'),np.clip(rm_(15,23)*.42+(1-e)*.9-.24,0,.85))
    s=pezzo(H,m,p,24,5,(7,10,6,.72),q=3,bagno=.55,scuro=.12*sm(.5,.9,U))
    for x,y in((764,820),(802,802),(844,800),(848,850),(828,884),(780,894),(758,862)):
        d=np.hypot((XX-x)*1.12,YY-y);t=np.clip(10.5-d+.5,0,1);s+=pezzo(np.where(t>0,np.sqrt(np.clip(1-(d/11.5)**2,0,1))*10,0),t,RA,25,4,(3,5,3,.7),q=2,bagno=.9)
    return s
def ell_(rx,ry,cy=Y0,a0=0,a1=360,n=46,cx=CX):return [(cx+math.cos(math.radians(a0+(a1-a0)*i/n))*rx,cy+math.sin(math.radians(a0+(a1-a0)*i/n))*ry) for i in range(n+1)]
def senza(s):   # lo stesso pezzo senza la sua ombra: per ripassarlo sopra senza scurire due volte
    i=s.index('<image');return s[:i]+s[s.index('/>',i)+2:]
def orlo_():   # l'orlo arrotolato, smalto panna, scheggiato: un anello intero
    P=ell_(RX,RY,Y0,-90,270,64);h,t,T,S=tubo_h(P,lambda t:30,.9,4);h=np.maximum(h,0)+rm_(18,31)*1.4*t;fe=sfoca(np.clip(gocce([(712,648,44,17,-.12),(408,634,26,12,.2),(884,604,12,13,-.6),(330,524,20,9,-.5)]),0,1),1);h=h-5*fe+fe*rm_(5,32)*1.0
    p=fondi(CRE,('#d9a860','#8a5a34','#2a1420'),np.clip(rm_(16,33)*.42+.12,0,.7));p=fondi(p,('#6a5c66','#2e2430','#0a080e'),fe);p=fondi(p,RU,fe*np.clip(.5+rm_(8,34)*.5,0,1));return pezzo(h,t,p,35,8,(6,14,9,.6),bagno=.85*(1-.8*fe),viola=.25,scuro=.16*(1-sm(Y0-34,Y0+30,YY)))
def davanti(s):return '<linearGradient id="dav" gradientUnits="userSpaceOnUse" x1="0" y1="'+str(Y0-10)+'" x2="0" y2="'+str(Y0+16)+'"><stop offset="0" stop-color="#000"/><stop offset="1" stop-color="#fff"/></linearGradient><mask id="mdav" maskUnits="userSpaceOnUse" x="0" y="0" width="1200" height="1200"><rect width="1200" height="1200" fill="url(#dav)"/></mask><g mask="url(#mdav)">'+s+'</g>'
def dalbrodo(s):   # quello che trabocca si vede solo dall'orlo in poi: dentro e' ancora brodo
    return f'<radialGradient id="dbr" gradientUnits="userSpaceOnUse" cx="0" cy="0" r="1" gradientTransform="translate({CX} {Y0}) scale({RX} {RY})"><stop offset=".80" stop-color="#000"/><stop offset=".955" stop-color="#fff"/></radialGradient><mask id="mdbr" maskUnits="userSpaceOnUse" x="0" y="0" width="1200" height="1200"><rect width="1200" height="1200" fill="url(#dbr)"/></mask><g mask="url(#mdbr)">{s}</g>'
def orecchio(s_):   # l'attacco del manico: piastra ribattuta sulla pancia, con l'occhiello
    x=CX+s_*300;P=[(x-s_*25,622),(x+s_*0,607),(x+s_*24,614),(x+s_*31,656),(x+s_*23,712),(x-s_*2,726),(x-s_*25,710),(x-s_*33,660)];m=masc(cr(P,True,8));H=CC*RR*.62+np.clip(sfoca(m,6)*20,0,10)+rm_(8,41+s_)*.9;s=pezzo(H,m,fondi(FE,RU,np.clip(rm_(12,42)*.4,0,.6)),43,6,(6,10,6,.7),bagno=.6)
    for y in(688,):d=np.hypot((XX-x-s_*0)*1.3,YY-y);t=np.clip(12-d+.5,0,1);s+=pezzo(np.where(t>0,np.sqrt(np.clip(1-(d/13)**2,0,1))*11,0),t,FE,44,4,(3,5,3,.7),q=2,bagno=.9)
    return s
# ═══ IL MANICO, LA LANA, IL GANCIO
MA=[(303,646),(286,626),(273,588),(269,520),(284,436),(330,336),(406,252),(500,192),(600,170),(700,192),(794,252),(870,336),(916,436),(931,520),(927,588),(914,626),(897,646)]
def filo_m():
    h,t,T,S=tubo_h(MA,lambda t:23+1.5*math.sin(t*40),1.);h=np.maximum(h,0);return pezzo(h+rm_(6,51)*.6*t,t,fondi(FE,RU,np.clip(rm_(11,52)*.4-.05,0,.6)),53,7,(12,16,9,.55),bagno=.8,scuro=.75*(1-sm(.002,.020,np.minimum(T,1-T))))
def aggancio(f):   # lo stesso filo, sopra le piastre: gira ed entra nel foro
    b=''.join(sf(CX+z*298,640,17,16,'#0a0610',1,1) for z in(-1,1));return b+nasce(senza(f),0,566,0,596)
def manico(f):
    s=f
    # la fodera: maglia rasata, ogni punto e' una V. Righe panna e una fila di lune, come sulla sua vestaglia
    A=[(424,236),(500,192),(600,170),(700,192),(776,236)];w=lambda t:74+5*math.sin(t*9)-10*math.exp(-((t-.5)/.07)**2)+4*math.exp(-((t-.02)/.04)**2)+4*math.exp(-((t-.98)/.04)**2);h,t,T,S=tubo_h(A,w,.92);h=np.maximum(h,0);L=390.;o_=.030*np.sqrt(np.clip(1-S*S,0,1));t=t*np.clip((T-.034+o_*.9)*L+.5,0,1)*np.clip((.966+o_*.9-T)*L+.5,0,1);cu=np.maximum(1-sm(.075,.092,T+o_*.9),sm(.908,.925,T-o_*.9))
    c=np.arcsin(np.clip(S,-1,1))/np.pi*2;col=c*3.2;fc=np.abs((col-np.floor(col))-.5)*2;rig=T*L/14.5+fc*.62+.06*rm_(20,54);fr=rig-np.floor(rig);v_=np.sin(fr*np.pi)**.8*np.sin(np.clip(1-np.abs(fc-.5)*1.7,0,1)*np.pi/2);h=h+v_*6.4*t+np.sin((T*L*1.4+fc*24))*.5*t;h=np.where(cu>.5,h-v_*6.4*t+7+3.4*np.cos(c*np.pi*9),h);fi=np.floor(rig)
    pa=fondi(LA,LA2,np.isin(fi%9,(2,)).astype(float)*.95);pa=fondi(pa,('#8c7ae0','#3a2a86','#120a30'),np.isin(fi%9,(6,7)).astype(float)*.9);pa=fondi(pa,LA2,cu*.9);s+=pezzo(h,t,pa,55,8,(8,14,9,.62),base=.33,bagno=.10,luc=14,cavo=.07,scuro=.30*(1-np.clip(v_*1.3,0,1))*(1-cu)+.10*cu)
    R=random.Random(5)   # peli di lana che scappano
    for i in range(46):
        q=R.uniform(.03,.97);k=cr(A,False,20);x,y=k[int(q*(len(k)-1))];z=R.choice((-1,1));a=math.atan2(x-600,300)*.7+(0 if z<0 else math.pi)+R.uniform(-.6,.6);x+=math.sin(a)*33;y-=math.cos(a)*33;l=R.uniform(7,16);s+=brush([(x,y),(x+math.sin(a)*l*.6+2,y-math.cos(a)*l*.6),(x+math.sin(a+.5)*l,y-math.cos(a+.5)*l)],2.2,.1,.6,R.choice(('#f08a98','#c8445e','#ffe8b8')),.85)
    return s
def gancio(davanti):
    G=[(604,30),(606,64),(628,92),(654,132),(652,184),(620,216),(578,206),(556,176),(552,146),(560,128)];h,t,T,S=tubo_h(G,lambda t:27-9*max(0,t-.8)*5*.9,1.);k=(T>.56) if davanti else (T<.60);t=t*k;s=pezzo(np.maximum(h,0)+rm_(5,61)*.6*t,t,fondi(FE,RU,np.clip(rm_(10,62)*.45,0,.7)),63,6,(9,13,7,.6),bagno=.8)
    if not davanti:   # la rosetta avvitata sotto la mensola
        c=np.sqrt(np.clip(1-((XX-604)/74)**2,0,1));t=np.clip(74-np.abs(XX-604)+.5,0,1)*np.clip(YY-6+.5,0,1)*np.clip(24+13*c-YY+.5,0,1);s+=pezzo(c*46+np.clip(sfoca(t,4)*12,0,8),t,fondi(FE,RU,np.clip(rm_(10,64)*.45+.05,0,.7)),65,6,(6,12,8,.6),bagno=.8)
        for x in(566,642):s+=sf(x,24,8,5,INK,1,0)+sf(x-1,22.6,6,3.6,'#8a8094',1,0)+brush([(x-4,25),(x+3,20.5)],2,.1,.1)
    return s
# ═══ IL BRODO: una galassia viva
def galassia(cx,cy,rx,ry,seme=1,giri=5.2,fase=0.):   # torna colore e braccia: due bracci a spirale, polvere scura, nocciolo crema
    x,y=(XX-cx)/rx,(YY-cy)/ry;r=np.hypot(x,y)+1e-4;a=np.arctan2(y,x);k=rm_(22,seme)*.32+rm_(9,seme+1)*.16;f=2*a-giri*np.log(r+.06)+fase+k*1.6;b=np.clip(.5+.5*np.cos(f),0,1)**1.7;b2=np.clip(.5+.5*np.cos(f+.95),0,1)**5
    q=np.zeros((N,N,3),np.float32)+esa('#170a3a');z=lambda c,m_:q+(esa(c)-q)*np.clip(m_,0,1)[...,None]
    q=z('#3a1c80',.8*(1-r*.7)+k*.3);q=z('#8a3cc4',b*(1-r*.35)*.95);q=z('#ef5fae',b*np.clip(1.08-r,0,1)*(.7+k*.5));q=z('#3fd6e0',b2*np.clip(1.15-r,0,1)*.9);q=z('#ffe6b0',np.exp(-(r/.34)**2)*1.0);q=z('#0a0420',np.clip(np.cos(f+2.6)-.55,0,1)*1.3*np.clip(1-r*.5,0,1)*(r>.2));return q,b,r
def polpetta(x,y,r,rot,seme,sotto=0):   # una polpetta con l'anello di cipolla: qui i pianeti si fanno a mano
    c,s_=math.cos(math.radians(rot)),math.sin(math.radians(rot));u=((XX-x)*c+(YY-y)*s_)/r;v=(-(XX-x)*s_+(YY-y)*c)/r;d=np.hypot(XX-x,YY-y);e=np.hypot(u/1.95,v/.56);an=np.clip((1-np.abs(e-.86)/.15)*r*.25+.5,0,1);bu=rm_(max(4,r*.17),seme)*.05+rm_(max(3,r*.08),seme+1)*.025
    m=np.clip((r*(1+bu*.9)-d)+.5,0,1);H=np.sqrt(np.clip(1-(d/(r*1.06))**2,0,1))*r+bu*r*1.5;p=fondi(('#eaa06a','#7e3c22','#260c14'),('#ffcf8a','#b8642c','#3a1418'),np.clip(rm_(max(4,r*.14),seme+2)*.5+.1,0,.8));p=fondi(p,('#b8dc7a','#4c7a34','#142414'),gocce([(x+random.Random(seme+i).uniform(-.6,.6)*r,y+random.Random(seme+i+50).uniform(-.6,.6)*r,r*.075,r*.045,i) for i in range(9)])*.95)
    ha=np.clip(1-((e-.86)/.15)**2,0,1);HA=np.sqrt(ha)*r*.13+2.*np.cos((e-.86)*60)*(r/40);pa=fondi(('#fff8ea','#e2c4d6','#74506e'),('#e9a6d2','#a04c8a','#3a1238'),np.clip(np.abs(e-.86)/.15*1.25-.45,0,1));f=lambda b_:pezzo(HA,an*b_,pa,seme+3,max(3,r*.11),(3,5,3,.6),q=2,bagno=.9,base=.42)
    s=f((v<0)*1.)+pezzo(H,m,p,seme+4,max(3.4,r*.13),(4,7,5,.6),q=2,bagno=.7)
    om=np.clip(1-np.abs(e-.86-.10)/.17,0,1)*m*(v>0);return s+tinta_('#1a0612',om*.6)+f((v>=0)*1.)
OCS=(754,606,60,34,24);OC_=(600,552,92,56,34)   # l'occhio nel mezzo del brodo: centro, mezza larghezza, quanto si apre sopra e sotto
def occhio(cx,cy,w,ha,hb,look=(0,0),r=None,incl=0):   # sclera tonda, iride verde come il suo occhio buono, pupilla a taglio. ha/hb = quanto si apre sopra e sotto
    r=r or w*.60;P=[(cx-w,cy+incl*-w),(cx-w*.55,cy-ha*.80-incl*w*.5),(cx,cy-ha),(cx+w*.55,cy-ha*.82+incl*w*.5),(cx+w,cy+incl*w),(cx+w*.55,cy+hb*.82+incl*w*.5),(cx,cy+hb),(cx-w*.55,cy+hb*.80-incl*w*.5)];m=masc(cr(P,True,10));ix,iy=cx+look[0],cy+look[1];d=np.hypot(XX-cx,(YY-cy));H=np.sqrt(np.clip(1-(d/(w*1.25))**2,0,1))*w
    k=np.hypot(XX-ix,YY-iy);a=np.arctan2(YY-iy,XX-ix);q=k/r;p=fondi(('#fff6d8','#dcc6ac','#6a3c62'),('#ffb0a8','#c04a5e','#4a1030'),np.clip(sm(w*.62,w*1.02,d)*.75+rm_(5,81)*.05,0,1));fi=.5+.5*np.sin(a*31+rm_(6,82)*1.4);ir=1-sm(.94,1.02,q)
    p=fondi(p,('#f0ff9a','#86c03a','#1c4a26'),ir);p=fondi(p,('#fff3a0','#d8a832','#5a3a10'),ir*np.clip(1-np.abs(q-.42)/.24,0,1)*(.4+.6*fi));p=fondi(p,('#3a7a3a','#123c26','#04120c'),ir*np.clip(sm(.70,.98,q)*(.55+.45*fi),0,1));pu=np.clip((1-np.hypot((XX-ix)/(r*.21),(YY-iy)/(r*.86)))*r*.21+.5,0,1);p=fondi(p,('#120818','#08040c','#020104'),pu)
    C=luci(H-3*np.clip(q,0,1)*ir,p,base=.50,forza=.48,cavo=.02,bagno=.5,luc=40,scuro=.52*np.exp(-np.clip(YY-(cy-ha*np.sqrt(np.clip(1-((XX-cx)/w)**2,0,1))),0,200)/(ha*.30))+.16*sm(w*.5,w,np.abs(XX-cx)));s=contorno(m,6,83)+immagine(C,m,1)
    R=random.Random(9)   # venuzze dagli angoli
    for z in(-1,1):
        for i in range(7):y=cy+(i-3)*hb*.20;s+=brush([(cx+z*w*.92,cy+(i-3)*1.6+incl*z*w),(cx+z*w*.78,y*.5+cy*.5+R.uniform(-3,3)),(ix+z*r*1.12,y+R.uniform(-4,4))],2.6,.05,.7,'#b8324e',.75)
    s+=sf(ix-r*.36,iy-r*.36,r*.20,r*.15,'#ffffff',.98,0)+sf(ix+r*.38,iy+r*.34,r*.10,r*.08,'#e8d0ff',.8,0);return s
def tent(L,seme=1,luce=0.,ven=1,dietro=0,fine=None,omb=(12,18,11,.72)):   # il brodo che si allunga: L=[(punti,larghezza,ventose da che lato)]. Un corpo solo, carne di galassia
    H=np.full((N,N),0.,np.float32);M=H.copy();VT=H.copy();TT=H.copy();R=random.Random(seme)
    for P_,W,lato in L:
        h,t,T,S=tubo_h(P_,W,.96,16);h=np.maximum(h,0)+2.0*np.sin(T*70+S*1.6+rm_(14,seme+5)*1.2)*t*(1-T*.6)+rm_(8,seme+6)*.7*t;Q=np.array(cr(P_,False,16));l=np.r_[0,np.cumsum(np.hypot(*np.diff(Q,axis=0).T))];z=l[-1]*.10;n=0
        while z<l[-1]*.95:   # ventose: anelli chiari, piu' piccoli verso la punta
            f=z/l[-1];i=min(len(Q)-2,int(np.searchsorted(l,z)));dx,dy=Q[i+1]-Q[i];g=math.hypot(dx,dy)+1e-6;w=W(f)/2;r=w*.34;x,y=Q[i][0]-dy/g*lato*w*.50,Q[i][1]+dx/g*lato*w*.50;d=np.hypot(XX-x,YY-y);k=np.exp(-((d-r*.72)/(r*.30))**2);h=h+(k*r*.55-np.exp(-(d/(r*.5))**2)*r*.55)*t*ven;VT=np.maximum(VT,np.exp(-(d/(r*1.15))**4)*t*ven);z+=r*2.9;n+=1
        TT=np.where(h>H,T,TT);H=np.where(M>.02,somma(H,h,7)*(t>.02)+H*(t<=.02),h);M=np.maximum(M,t)
    if fine is not None:M=M*fine
    q,b,_=galassia(600,560,520,430,seme+20,3.4,seme);p=fondi(('#b08cf0','#4a2694','#100522'),('#ff9ed4','#a4388e','#340c3c'),np.clip(sm(.25,.95,TT)*.95+rm_(26,seme+8)*.16,0,1));p=fondi(p,('#a6f2f4','#2f86b4','#0c2450'),np.clip(rm_(30,seme+9)*.42-.22,0,.55));p=fondi(p,('#ffe0ee','#d07cb4','#5a2058'),VT*.85);st=gocce([(R.uniform(200,1000),R.uniform(200,1000),z_,z_,0) for z_ in [R.choice((1.4,1.8,2.2,3)) for _ in range(700)]])
    return pezzo(H,M,fondi(p,('#ffffff','#fff2d8','#c0a0e0'),st*(1-VT)*.95),seme+7,7,omb,q=3,base=.40+luce,forza=.62,bagno=.85,luc=30,viola=.25)
# ═══ IL COPERCHIO
def pomello(x,y,r,rot):   # Saturno: verde acqua e oro, come i suoi orecchini
    c,s_=math.cos(math.radians(rot)),math.sin(math.radians(rot));u=((XX-x)*c+(YY-y)*s_)/r;v=(-(XX-x)*s_+(YY-y)*c)/r;d=np.hypot(XX-x,YY-y);e=np.hypot(u/1.75,v/.44);an=np.clip((1-np.abs(e-.88)/.12)*r*.2+.5,0,1);m=np.clip(r-d+.5,0,1);H=np.sqrt(np.clip(1-(d/(r*1.04))**2,0,1))*r
    p=fondi(('#b8f4e4','#2f8f98','#0a2c40'),('#f4ffe0','#7cc8a8','#1a4a4c'),np.clip(.5+.5*np.sin(v*11+rm_(16,91)*.8),0,1)*.7);HA=np.sqrt(np.clip(1-((e-.88)/.12)**2,0,1))*7;f=lambda b_:pezzo(HA,an*b_,OTT,92,5,(3,5,3,.6),q=2,bagno=.95);om=np.clip(1-np.abs(e-.98)/.16,0,1)*m*(v>0)
    return f((v<0)*1.)+pezzo(H,m,p,93,7,(6,10,6,.65),q=2,bagno=.95)+tinta_('#04121c',om*.6)+f((v>=0)*1.)
def coperchio():   # socchiuso: poggia a sinistra, a destra qualcuno lo tiene su
    px,py,g=CX-RX-6,Y0-2,-10.5;c,s_=math.cos(math.radians(g)),math.sin(math.radians(g));X=(XX-px)*c+(YY-py)*s_-(RX+6);Y=-(XX-px)*s_+(YY-py)*c;rx,ry,al=RX+16,RY+2,158
    W=lambda x,y:(px+(x+RX+6)*c-y*s_,py+(x+RX+6)*s_+y*c)
    e=np.where(Y<0,np.hypot(X/rx,Y/al),np.hypot(X/rx,Y/ry));m=np.clip((1-e)*np.where(Y<0,al,ry)+.5,0,1);fr=np.hypot(X/rx,Y/ry)   # orlo: la fascia panna davanti
    Z=np.sqrt(np.clip(1-e*e,0,1))*150;b=np.clip(1-(np.abs(e-.93)/.07),0,1)*(Y>-20);H=Z+rm_(40,101)*2.4;yb=Y-0;r2=np.hypot(X/(rx*.62),(Y+58)/(ry*.86));H=H+7*np.exp(-((r2-1)/.075)**2)-5*np.exp(-((r2-.86)/.08)**2)
    R=random.Random(12);L=[]
    while len(L)<120:
        a,q=R.uniform(0,6.283),math.sqrt(R.random());x,y=math.cos(a)*q*rx*.93,-40+math.sin(a)*q*112
        if (x/rx)**2+((y/al) if y<0 else (y/(ry*.8)))**2>.86:continue
        z=R.choice((2,2.4,3,3.6,4.6,7));q_=W(x,y)
        if any(math.dist(q_,o[:2])<(z+o[2])*1.5+2 for o in L):continue
        L.append((*q_,z,z*.85,0))
    st=sfoca(gocce(L),.7);p=fondi(SM,('#6e5cb4','#2c1f62','#0a0720'),np.clip(rm_(60,103)*.4+.05,0,.7));p=fondi(p,('#5fa3c4','#1c4a72','#081426'),np.clip(rm_(44,104)*.45-.16,0,.6));p=fondi(p,('#fffdf0','#dfe0f4','#56547c'),st)
    k=scheggia([W(x,y) for x,y in((-190,-88),(-160,-104),(-128,-100),(-116,-82),(-140,-66),(-172,-62),(-196,-70))],1);fe=k[0];FEC=fe;H=H-5*fe+st*.5+fe*rm_(5,105)*1.2;p=fondi(p,('#fff4dc','#d8c4b0','#5a4650'),np.clip(k[1]*1.5-.2,0,.85)*(1-fe));p=fondi(p,('#6a5c66','#2e2430','#0a080e'),fe);p=fondi(p,RU,fe*np.clip(.55+rm_(9,106)*.5,0,1))
    s=pezzo(H,m,p,107,10,(8,22,14,.75),q=4,base=.32,forza=.72,bagno=.6*(1-.8*fe),luc=34,viola=.30,scuro=.10*sm(.3,1,X/rx))
    # l'orlo del coperchio: un cordone panna che gira davanti e si perde dietro
    P=[W(math.cos(math.radians(q))*(rx-6),math.sin(math.radians(q))*(ry-4)) for q in range(0,181,4)];h,t,T,S=tubo_h(P,lambda t:26-20*max(0,abs(t-.5)*2-.90)*10*.9,.9,4);h=np.maximum(h,0)+rm_(18,108)*1.2*t;fe=sfoca(gocce([(*W(66,94),26,12,g*.017),(*W(-214,68),18,11,.4)]),1);h=h-5*fe;p=fondi(CRE,('#d9a860','#8a5a34','#2a1420'),np.clip(rm_(16,109)*.38+.02,0,.6));p=fondi(p,('#6a5c66','#2e2430','#0a080e'),fe);p=fondi(p,RU,fe*np.clip(.5+rm_(8,110)*.5,0,1));s+=pezzo(h,t,p,111,7,(3,6,5,.55),bagno=.85*(1-.8*fe),viola=.2)
    lu=np.exp(-(((X+150)*.7+(Y+74)*1.)/13)**2)*np.exp(-(((X+150)*1.-(Y+74)*.7-10)/82)**4);s+=lucido(lu*.62*(1-FEC),m,'#e8efff')+hatch([W(300,-30),W(250,-90),W(170,-132)],[W(214,-10),W(180,-60),W(120,-96)],24,4.2,.03,lo=.12,hi=.45)
    # il gambo e il pomello, avvitati sul colmo
    a,b=W(0,-al+14),W(0,-al-16);h,t,T,S=tubo_h([a,((a[0]+b[0])/2,(a[1]+b[1])/2),b],lambda t:62-34*math.sin(min(1,t*1.5)*1.57),.9);s+=pezzo(np.maximum(h,0),t,OTT,112,6,(5,8,5,.6),bagno=.9);x,y=W(0,-al-44);return s+pomello(x,y,37,-24)
def coperchio_su():   # rovesciato all'indietro: si vede dentro, lucido, con la luce del brodo addosso
    cx,cy,rx,ry,g=604,408,316,178,-5;c,s_=math.cos(math.radians(g)),math.sin(math.radians(g));X=(XX-cx)*c+(YY-cy)*s_;Y=-(XX-cx)*s_+(YY-cy)*c;W=lambda x,y:(cx+x*c-y*s_,cy+x*s_+y*c);e=np.hypot(X/rx,Y/ry);m=np.clip((1-e)*ry+.5,0,1);H=-np.sqrt(np.clip(1-e*e,0,1))*120+rm_(40,121)*2.4-5*np.exp(-((e-.56)/.035)**2)+4*np.exp(-((e-.62)/.035)**2)
    p=fondi(('#8fa0dc','#2c3878','#080a22'),('#6a56b4','#291c5c','#0a061e'),np.clip(rm_(50,122)*.5+.3,0,1));st=gocce([(*W(math.cos(i*2.4)*rx*.9*math.sqrt(i/110),math.sin(i*2.4)*ry*.9*math.sqrt(i/110)),q,q*.8,0) for i,q in enumerate([random.Random(i).choice((1.8,2.2,2.8,3.6,5)) for i in range(110)])]);p=fondi(p,('#f8f6ff','#c4c8ec','#46446e'),st*.8)
    C=luci(riempi(H,m,4),p,base=.33,forza=.62,cavo=.02,bagno=.35,luc=28);gl=np.clip(np.exp(-((Y-ry*.95)/(ry*.85))**2)*1.05,0,1)*(1-.55*(X/rx)**2);C=C+(1-C)*(gl*.46)[...,None]*esa('#b45cf0')+(1-C)*(np.clip(np.exp(-((Y-ry*1.0)/(ry*.42))**2),0,1)*.42)[...,None]*esa('#4fe6e6');s=ombra(m,14,16,16,.55)+contorno(m,10,123)+immagine(np.clip(C,0,1),m,1)
    # vapore che si e' posato: gocce accese
    R=random.Random(4)
    G=[(470,398,60),(752,470,70)]
    for i in range(26):
        a,q=R.uniform(0,6.28),R.uniform(.25,.84);x,y=W(math.cos(a)*rx*q,math.sin(a)*ry*q);r=R.uniform(5,11)
        if y>462 or any(math.hypot(x-u,y-v)<d+16 for u,v,d in G):continue
        G.append((x,y,r*2));t=masc(cr([(x,y-r*1.5),(x+r*.7,y-r*.1),(x+r*.8,y+r*.7),(x,y+r*1.25),(x-r*.8,y+r*.7),(x-r*.7,y-r*.1)],True,6));s+=pezzo(gonfia(t,r,60,2),t,('#fff4ff','#c07af0','#3a1a7c'),124+i,3,(2,4,3,.6),q=2,bagno=.95)
    P=[W(math.cos(math.radians(q))*(rx-3),math.sin(math.radians(q))*(ry-3)) for q in range(0,361,6)];h,t,T,S=tubo_h(P,lambda t:25,.9,3);h=np.maximum(h,0)+rm_(18,125)*1.2*t;fe=sfoca(gocce([(*W(-236,-116),24,14,-.6),(*W(150,-154),20,11,.3)]),1);h=h-5*fe;p=fondi(CRE,('#d9a860','#8a5a34','#2a1420'),np.clip(rm_(16,126)*.38+.02,0,.6));p=fondi(p,('#6a5c66','#2e2430','#0a080e'),fe);p=fondi(p,RU,fe*np.clip(.5+rm_(8,127)*.5,0,1));return s+pezzo(h,t,p,128,7,(5,9,7,.6),bagno=.85*(1-.8*fe),viola=.2)
# ═══ DENTRO LA BOCCA
def dentro(E,luce=1.):   # E = occhio: centro, mezza larghezza, quanto si apre sopra e sotto. Il brodo si alza e fa da palpebre: una superficie sola
    m=np.clip((1-np.hypot((XX-CX)/(RX-6),(YY-Y0)/(RY-4)))*RY+.5,0,1);fo=Y0+20;q,b,r=galassia(CX,fo,RX-20,RY-12,141,5.6,.4);li=np.clip((1-r)*(RY-12)+.5,0,1)*m;ox,oy,w,ha,hb=E
    g=np.hypot((XX-ox)/(w*1.72),(YY-oy-6)/(w*np.where(YY<oy+6,.98,.92)));go=np.clip((1-g)*w*.9+.5,0,1)*(luce>.9);M=np.maximum(li,go);ex=.62+1.5*sm(oy-w*.55,oy+w*.05,YY);mo=np.clip(1-g*g,0,1)**ex*w*.98;k=sm(0,.70,1-g)
    q2,b_,_=galassia(ox,oy,w*2.7,w*1.9,151,3.2,2.2);q=q*(1-k[...,None])+(q2*.80)*k[...,None];H=b*7*np.clip(1.2-r,0,1)*(1-k)+rm_(10,142)*1.2+3*np.sin(r*26)*np.exp(-r*2.2)*(1-k)+mo+b_*4*k
    lat=np.exp(-((XX-ox)/(w*.92))**4)   # pieghe delle palpebre: si perdono verso gli angoli
    for k_,am in((1.36,6.5),(1.72,5),(2.08,3)):
        e=np.where(YY<oy,(oy-YY)/(ha*k_),(YY-oy)/(hb*k_*1.05))-np.sqrt(np.clip(1-((XX-ox)/(w*(1.02+.14*k_)))**2,0,1));H=H-am*w/92*np.exp(-(e/.085)**2)*lat*k
    H=sfoca(H,1.1);C=luci(H,[np.clip(q*1.2+.10,0,1),q*.95,q*.38],base=.45,forza=.52,cavo=.03,bagno=.8,luc=30,viola=.2)*luce
    s=immagine(np.zeros((N,N,3),np.float32)+esa('#0e0a26'),m)+tinta_('#7a40d0',m*np.exp(-np.clip(fo-YY,0,200)/60)*.5*luce);R=random.Random(8);L=[]
    for i in range(70):
        a,z=R.uniform(0,6.28),math.sqrt(R.uniform(.05,.92));x,y=CX+math.cos(a)*z*(RX-26),fo+math.sin(a)*z*(RY-18);k=R.choice((1.5,1.9,2.5,3.4))
        if math.hypot((x-ox)/w,(y-oy)/(w*.62))>1.15:L.append((x,y,k,k*.72,0))
    C=C+(1-C)*(sfoca(gocce(L),.5)*.95*luce)[...,None]*esa('#fff4ec')
    if go.any():z=sfoca(go,5);s+=tinta_('#0a0420',np.clip(sfoca(go,16)*1.1,0,.55)*(1-M))+tinta_(INK,np.clip((z-.14)*9,0,1)*(1-li))
    return s+immagine(C,M)
def nasce(s,x0,y0,x1,y1,_c=[0]):   # sfuma da niente (x0,y0) a pieno (x1,y1): quello che esce dal brodo e' brodo
    _c[0]+=1;i=f'na{_c[0]}';return f'<linearGradient id="{i}" gradientUnits="userSpaceOnUse" x1="{x0}" y1="{y0}" x2="{x1}" y2="{y1}"><stop offset="0" stop-color="#000"/><stop offset="1" stop-color="#fff"/></linearGradient><mask id="m{i}" maskUnits="userSpaceOnUse" x="0" y="0" width="1200" height="1200"><rect width="1200" height="1200" fill="url(#{i})"/></mask><g mask="url(#m{i})">{s}</g>'
def cola():   # brodo traboccato: scende dall'orlo e si ferma a goccia
    P=[(352,596),(420,600),(480,606),(534,612),(538,650),(524,668),(510,676),(502,694),(497,716),(486,727),(474,722),(468,704),(465,684),(455,674),(444,682),(438,706),(436,744),(437,780),(432,806),(418,818),(402,810),(396,784),(399,744),(396,706),(386,682),(368,668),(350,652),(338,628)]
    m=masc(cr(P,True,10));yl=Y0+RY*np.sqrt(np.clip(1-((XX-CX)/RX)**2,0,1));H=gonfia(m,24,300,2)*(1+.35*sm(740,810,YY))+11*np.exp(-((YY-yl)/16)**2)*m+rm_(16,71)*1.2*m+rm_(40,75)*2*m
    p=fondi(('#b48cf4','#4c2698','#110524'),('#ff9ed4','#a4388e','#340c3c'),np.clip(rm_(30,76)*.5+.30,0,1));p=fondi(p,('#a6f2f4','#2f86b4','#0c2450'),np.clip(rm_(24,77)*.5-.10,0,.8));p=fondi(p,('#ffffff','#ffe9ff','#b090e0'),gocce([(random.Random(i).uniform(350,530),random.Random(i+99).uniform(610,800),z,z,0) for i,z in enumerate((2,2.6,3.4,2,1.8,2.4,3,2,2.2,1.8,2.6,3.6,2,2.2)*2)]))
    return pezzo(H,m,p,73,7,(8,12,8,.68),q=3,base=.40,bagno=.75,luc=60,viola=.25)
BR1=([(700,572),(662,590),(634,622),(620,664),(618,716),(640,768),(684,784),(712,756),(700,726),(680,730)],lambda t:48-36*t,1)
BR2=([(796,644),(840,614),(872,574),(898,532),(908,492),(896,468),(874,472),(868,490)],lambda t:50-36*t,-1)
BR3=([(446,640),(386,606),(343,556),(310,500),(294,440),(304,396),(332,386),(346,406),(334,420)],lambda t:54-41*t,1);BR4=([(776,640),(832,606),(870,552),(898,490),(906,424),(894,374),(866,362),(850,382),(862,398)],lambda t:52-40*t,-1);BR5=([(724,570),(706,606),(690,646),(676,700),(684,762),(724,796),(766,776),(764,742),(742,738)],lambda t:48-37*t,1)
def chiuso():
    b2=tent([BR2],17);o=orlo_();f=filo_m();s=gancio(0)+manico(f)+gancio(1)+corpo(0)+orecchio(-1)+orecchio(1)+aggancio(f)+o+dentro(OCS,.62)+occhio(*OCS,(-10,3),32,-.10)+b2+davanti(senza(o))+dalbrodo(cola())+tent([BR1],11)
    return s+coperchio()+nasce(b2,0,556,0,492)
def aperto():
    o=orlo_();f=filo_m();s=coperchio_su()+gancio(0)+manico(f)+gancio(1)+corpo(1)+orecchio(-1)+orecchio(1)+aggancio(f)+o+dentro(OC_)+occhio(*OC_,(6,-4),46,.02)+nasce(tent([BR3],13),420,628,372,592)+nasce(tent([BR4],17),794,628,842,592)
    return s+davanti(senza(o))+dalbrodo(cola())+nasce(tent([BR5],11),718,590,700,632)+polpetta(420,552,42,-18,161)+polpetta(766,462,37,-28,171)+polpetta(462,392,23,16,181)
VERS={'pentolino':chiuso,'pentolino-bolle':aperto}
def una(n):random.seed(1919);_n[0]=150000;scrivi(n,VERS[n]())
if __name__=='__main__':
    from multiprocessing import Pool
    with Pool(2) as p:p.map(una,sys.argv[1:] or list(VERS),1)
