# Il Ragionier Plenilunio (Luna Storta): il lupo mannaro salito sulla Luna per scappare dalla luna piena. L'uomo e' rimasto dentro, e guarda fuori dalla bocca spalancata del lupo.
# La luna piena ce l'ha in gola, al posto dell'ugola: per questo non torna piu' com'era. E' l'unica luce vicina, tutta la luce calda viene da li'. La cravatta e' la lingua. python3 plenilunio.py [pezzi] -> strati/plenilunio.svg
import sys
from crateria import *
import ottavio,ilpalombaro as pb
from cosimo import scur,ga_
from eclissi import ombra,posa,cala,dentino
random.seed(51);Q.seed(23)
INC=-4.;PV=(600,930);_c,_s=math.cos(math.radians(INC)),math.sin(math.radians(INC))
gir=lambda P:[(PV[0]+(x-PV[0])*_c-(y-PV[1])*_s,PV[1]+(x-PV[0])*_s+(y-PV[1])*_c) for x,y in P]
gira=lambda s:f'<g transform="rotate({INC} {PV[0]} {PV[1]})">{s}</g>'
SP=lambda P:[(1200-x,y) for x,y in P]   # l'altra meta'
LUPO=('#d3d0d6','#7b7688','#191428');BUIO=('#857f92','#3f3950','#0d0918');CARN=('#b48a8c','#5e3648','#1c0b18');UOMO=('#e0dacb','#968c90','#2c2236');STOF=('#6c6072','#352c40','#0d0915')
# ═══ LA LUCE: la luna in gola. Punto piu' chiaro del disegno, cala con la distanza
UG=(600,494);UR=38.
def scalda(C,e,v):e=np.clip(e,0,1.7)[...,None];v=v[...,None];col=esa('#d8742a')*(1-v)+esa('#ffc75c')*v;col=col*(1-np.clip(e-.75,0,.6))+esa('#fff0c0')*np.clip(e-.75,0,.6);return 1-(1-C)*(1-np.clip(col*np.clip(e,0,1),0,1))
def rendi(H,m,p,base=.29,forza=.64,lampo=1.3,zl=60.,r0=34.,l=190.,bagno=.08,luc=20,cavo=.040,viola=.26,seme=1,alb=.80,scuro=None,L=UG,copre=None):
    H=riempi(H,m);C=luci(H,p,base=base,forza=forza,cavo=cavo,seme=seme,viola=viola,bagno=bagno,luc=luc,scuro=scuro);nx,ny,nz=normali(sfoca(H,1.6));lx,ly=L[0]-XX,L[1]-YY;D=np.hypot(lx,ly);k=np.clip((nx*lx+ny*ly+nz*zl)/np.sqrt(D*D+zl*zl)+.02,0,1)*cala(D,r0,l)*lampo;k=k*(1-np.clip((sfoca(H,6)-H)*.05,0,.6))
    if copre is not None:k=k*(1-copre)
    A=rampa(p,np.zeros((N,N),np.float32)+alb);lm=A.max(-1,keepdims=True);A=(.30+.70*A/np.maximum(lm,.2))*(.22+.78*np.clip((lm-.18)/.50,0,1));C2=scalda(C,k*1.2,cala(D,20,150));return np.clip(C+(C2-C)*A,0,1)
# ═══ LA BOCCA DEL LUPO
BOL=cr([(600,398),(560,386),(508,388),(454,410),(406,454),(370,522),(351,612),(356,704),(384,792),(434,870),(502,924),(560,944),(604,947),(648,944),(702,922),(768,868),(817,788),(844,700),(848,608),(829,520),(794,452),(747,408),(693,387),(641,386)],True,8)
_e=np.hypot((XX-600)/248,(YY-666)/281);_a=np.arctan2(YY-666,XX-600)
KU=1.12;XU,YU=600+(XX-600)/KU,846+(YY-905)/KU   # l'uomo e' disegnato piu' piccolo e poi ingrandito: da qui alle sue coordinate
gu=lambda x,y,a,b,e=1.:np.exp(-(((XU-x)/a)**2+((YU-y)/b)**2)**e)
su=lambda P:[(600+KU*(x-600),905+KU*(y-846)) for x,y in P]
grande=lambda s:f'<g transform="translate({600-600*KU:.3f} {905-846*KU:.3f}) scale({KU})">{s}</g>'
cresci=lambda q:np.asarray(Image.fromarray(q.astype(np.float32),'F').transform((N,N),Image.AFFINE,(1/KU,0,600-600/KU,0,1/KU,846-905/KU),Image.BICUBIC))
TEN=[([(382,560),(430,582),(462,612),(478,640)],22),([(362,676),(410,698),(446,716),(470,722)],18),([(394,800),(436,802),(470,810),(496,824)],22),([(818,570),(770,588),(738,612),(722,638)],20),([(838,700),(790,712),(754,722),(730,730)],17),([(806,806),(764,806),(730,814),(704,830)],23)]   # la carne del lupo gli e' cresciuta addosso
def corpo():   # gola e viso sono un pezzo solo: dove finisce lui comincia il lupo
    m=masc([(600+(x-600)*1.03,666+(y-666)*1.03) for x,y in BOL]);w=rm_(70,8000);pa=sm(560,450,YY)*sm(.2,.5,_e)
    Hg=88*sm(.46,1.04,_e)+(7.*np.cos(_a*19+w*2.2+rm_(26,8001)*1.6)+3.4*np.cos(_a*47+w*3+rm_(18,8005)*2))*sm(.45,.7,_e)*(1-pa)+8.5*np.cos(np.hypot(XX-600,(YY-250)*1.1)/6.6+w*1.4+np.abs(XX-600)*.02)*pa+rm_(9,8002)*1.2+rm_(3,8006)*.5
    Hf,mt=forma();Hf,mt=cresci(Hf)*KU,np.clip(cresci(mt),0,1);d=sfoca(mt,9);k=sm(.40,.86,d+.05*rm_(14,8003)*sm(.95,.6,d));T=np.zeros((N,N),np.float32);HT=T.copy()
    for q,l in TEN:
        h,mm,t,u=tubo_h(q,lambda t:l*(1-.86*t**1.3)*(1+.16*math.sin(t*23+l)),.8);HT=np.maximum(HT,np.where(mm>0,h,0));T=np.maximum(T,mm*sm(1.,.5,t))
    HT=sfoca(HT,1.4);T=sfoca(T,1.6);H=(Hg-26)*(1-k)+(Hf+4)*k+HT*.95*(1-.75*k)
    pg=fondi(('#a07078','#4c2a3e','#150818'),('#6e4460','#321a32','#0e0618'),np.clip(.35+.35*rm_(50,8007)+.5*sm(620,880,YY)+.5*pa,0,1))
    pu=fondi(UOMO,OLIVA,np.clip(.16+.12*rm_(70,8020)+.14*sm(700,840,YU),0,1))
    for x,y in OCU:pu=fondi(pu,('#8a7488','#4a3450','#140c1c'),np.clip(.62*gu(x,y+16,36,16,1.3)+.42*gu(x,y-12,38,14,1.2),0,.7))
    s_,q,t,z=lin(su([(564,791),(600,794),(637,792)]),20);lb=np.zeros((N,N),np.float32);lb[s_]=np.clip(11*punta(t,.35,.35)**.7-q+.6,0,1);pu=fondi(pu,('#b08688','#6a4454','#1e0e1c'),sfoca(lb,.8)*.7);p=fondi(pg,pu,k*(1-.80*np.clip(T,0,1)*(1-k)))
    bu=k*(.36*sum(gu(x,y-14,40,13,1.3) for x,y in OCU)+.30*gu(528,770,18,38)+.30*gu(672,770,18,38)+.26*gu(600,762,26,7)+.30*sm(806,850,YU))+(1-k)*(.40*sm(50,150,np.hypot(XX-UG[0],YY-UG[1]))+.42*sm(120,250,np.hypot(XX-UG[0],(YY-UG[1])*1.15))*sm(1.02,.55,_e)+.35*sm(780,930,YY))
    C=rendi(H,m,p,base=.265+.02*k,forza=.60,bagno=.30,luc=26,lampo=1.55-.70*pa,l=172,zl=64-24*pa,seme=8021,viola=.12);C=scur(C,bu,.88);s=immagine(C,m);R=random.Random(12);mm=np.clip(k*sm(820,850,YY),0,1);mento=ombra(mm,2,16,12,.8)+immagine(C,mm)+brush(su([(536,814),(556,834),(580,844),(601,847),(622,844),(645,834),(664,814)]),5,.35,.35,INK,.92)
    for q,l in TEN:s+=brush([(x,y+l*.42*(1-.8*i/3)) for i,(x,y) in enumerate(q)],3.6,.2,.6,INK,.85)+brush([(x,y-l*.44*(1-.8*i/3)) for i,(x,y) in enumerate(q)],2.2,.3,.7,INK,.55)
    for j in range(40):   # tratteggio dentro la gola, irregolare, mai sul viso
        g=R.uniform(-3.14,3.14)
        if -2.3<g<-.85:continue
        r0,r1=R.uniform(.92,1.),R.uniform(.70,.84);s+=brush([(600+248*r0*math.cos(g),666+281*r0*math.sin(g)),(600+248*(r0+r1)/2*math.cos(g+.03),666+281*(r0+r1)/2*math.sin(g+.03)),(600+248*r1*math.cos(g+.02),666+281*r1*math.sin(g+.02))],R.uniform(2.2,3.6),.05,.8,INK,.6)
    return s+brush(su([(478,612),(473,650),(477,692),(486,734),(500,770),(520,802),(538,818)]),4.4,.4,.2,INK,.85)+brush(su([(722,606),(728,640),(725,684),(716,728),(702,766),(682,800),(662,818)]),4.4,.4,.2,INK,.85)+'<!--mento-->'+mento
# ═══ L'UOMO: un impiegato. Viso lungo, occhiaie, il riporto. Ha smesso da un pezzo di chiamare aiuto
VOL=cr([(600,518),(648,523),(690,544),(717,582),(727,628),(726,676),(718,720),(702,764),(676,804),(642,834),(600,846),(557,834),(523,804),(497,764),(481,720),(474,676),(473,628),(483,582),(510,544),(552,523)],True,6)
OCU=((543,668),(657,666));BOU=[(560,790),(580,786),(600,788),(620,786),(641,791)]
PIU=[([(570,694),(546,706),(520,698)],4.,8,-5),([(630,692),(655,704),(681,696)],4.,8,5),([(568,706),(546,718),(524,712)],3.4,6,-4),([(632,704),(655,716),(677,710)],3.4,6,4),([(576,738),(560,762),(552,794)],4.8,12,7),([(625,738),(641,762),(649,794)],4.8,12,-7),
     ([(520,600),(560,592),(600,597),(640,591),(680,599)],4.,8,4),([(532,578),(566,571),(600,575),(636,570),(668,577)],3.6,7,4),([(590,630),(594,648)],3.8,8,-4),([(611,629),(607,647)],3.8,8,4),([(576,812),(600,808),(625,812)],3.6,7,-4)]
_f=None
def forma():
    global _f
    if _f is not None:return _f
    mt=masc(VOL);H=np.where(mt>.02,gonfia(mt,112,2000),0).astype(np.float32);V=np.zeros((N,N),np.float32)
    for v,(x,y) in zip((1,-1),OCU):
        X=lambda a:a if v>0 else 1200-a
        bozza(V,X(536),632,46,11,16,-6*v,2.4);bozza(V,x,y-3,42,28,-38,0,2.4);bozza(V,x,y,31,21,25,0,2.6);bozza(V,X(512),716,30,17,24,-24*v,2.2);bozza(V,X(530),766,20,38,-24,16*v,2.1);bozza(V,X(490),616,13,34,-14);bozza(V,X(546),700,26,9,8,8*v,2.2)
    Hq,mq,tq,uq=tubo_h([(600,622),(602,652),(599,690),(600,716),(601,740)],lambda t:float(np.interp(t,[0,.3,.5,.75,1],[38,23,27,33,34])),1.)
    V+=sfoca(np.where(mq>.01,np.clip(1-uq*uq,0,1)**1.25*np.interp(tq,[0,.12,.26,.42,.62,.85,1],[0,6,20,34,38,46,28]),0).astype(np.float32),1.6);bozza(V,601,734,15,14,34,0,2.4);bozza(V,583,734,9,9,16,0,2.4);bozza(V,619,734,9,9,16,0,2.4)
    bozza(V,600,828,28,16,18,0,2.3);bozza(V,600,810,26,6,-8);bozza(V,600,766,7,12,-5)
    for q,w,h in(([(562,788),(580,781),(600,784),(620,781),(639,789)],13,8),([(570,795),(600,800),(631,795)],15,12)):s,d,t,z=lin(q,24);V[s]+=h*np.exp(-(d/(w*.52))**2)*punta(t,.3,.3)
    for q,w,h,l in PIU:solco(V,q,w,h,l,.28,.42)
    solco(V,BOU,3.4,14,0,.25,.25);H=riempi(H+V*sm(.3,1,sfoca(mt,5)),mt)+(rm_(24,8011)*.5+rm_(8,8012)*.5+rm_(3,8013)*.5)*mt;_f=(H,mt);return _f
def uomo_segni():
    R=random.Random(8);s=''
    for (q,w,h,l),k in zip(PIU,(.8,.8,.7,.7,.72,.72,.75,.7,.75,.75,.7)):s+=brush(q,w*k,.35,.5,INK,.88)
    s+=shape([(609,744),(616,741),(621,743),(618,748),(611,749)],'#0c050c')+shape([(592,744),(585,741),(580,743),(583,748),(590,749)],'#0c050c')+brush([(585,745),(592,752),(601,756),(610,752),(617,745)],3.4,.3,.3)+brush([(627,728),(631,736),(627,744),(621,748)],3.4,.2,.35)+brush([(575,728),(571,736),(575,744),(581,748)],3.4,.2,.35)+brush([(612,664),(613,686),(611,708),(617,722)],2.8,.6,.25,INK,.75)
    s+=brush(BOU,4.8,.10,.10,INK,.97)+brush([(561,789),(555,794),(552,800)],3.2,.05,.7)+brush([(640,790),(646,795),(649,801)],3.2,.05,.7)
    for q,v in((504,1),(696,-1)):
        for j in range(12):t=j/11;x,y=q+v*20*t,722+62*t;l=20*(.5+.7*math.sin(math.pi*t))*R.uniform(.8,1.15);s+=brush([(x,y),(x+v*l*.5,y+l*.30),(x+v*l,y+l*.42)],2.4,.05,.85,INK,.75)   # guance scavate
    for E_,v in((([(576,634),(556,625),(532,627),(510,640)]),1),(([(624,633),(645,622),(669,623),(692,636)]),-1)):   # sopracciglia stanche, peli di lunghezza diversa
        B=cr(E_,False)
        for j in range(34):t=R.uniform(0,.97);a=at(B,t);b=at(B,min(1,t+.03));l=R.uniform(8,17);g=math.atan2(b[1]-a[1],b[0]-a[0])-v*R.uniform(-.25,.55);a=(a[0],a[1]+R.uniform(-3,3)*(1-t*.6));s+=brush([a,(a[0]+l*.5*math.cos(g),a[1]+l*.5*math.sin(g)),(a[0]+l*math.cos(g+v*.2),a[1]+l*math.sin(g+v*.2))],R.uniform(1.5,2.6),.15,.85,INK if j%5 else '#a49cae',.92)
    # il riporto: nasce dalla tempia e attraversa tutta la testa
    for j in range(15):
        k=j/14;o=R.uniform(-3,3);P=[(482+4*k,612-44*k+o),(500+10*k,570-26*k+o),(552+6*k,546-15*k+o),(612+8*k,541-13*k+o*1.3),(668,552-6*k+o*1.6),(702+R.uniform(-8,8),582-R.uniform(0,14))];s+=brush([(x+1.4,y+2.6) for x,y in P],3.4,.05,.6,'#0c0514',.35)+brush(P,R.uniform(1.8,3.2),.05,.7,R.choice(('#1c1428','#2c2238','#1c1428','#4a3f58')),.95)+brush([(x,y-.9) for x,y in P[1:5]],.9,.4,.5,'#e8dcc8',.6)
    return s
def uomo_occhi():
    s='';R=random.Random(9)
    for i,(x,y) in enumerate(OCU):
        v=1 if i==0 else -1;q=lambda a,b:(x+v*a,y+b);A=[q(-32,5),q(-22,-5),q(-4,-9),q(16,-7),q(31,4),q(18,11),q(0,13),q(-20,11)];D=cr(A,True,8);m=masc(D);ix,iy=x+1,y+1;d=np.hypot(XX-ix,YY-iy);r=np.hypot((XX-x)/38,(YY-y-1)/32);H=np.sqrt(np.clip(1-r*r,0,1))*30;an=np.arctan2(YY-iy,XX-ix);ri=13.4
        p=fondi(('#ece4d4','#b0a4a2','#40304a'),('#c87468','#84302e','#2a0a18'),np.clip(sm(20,36,d)*.7+.2*rm_(8,8030+i),0,1));iri=.5+.5*np.sin(an*17+2*np.sin(an*5));p=fondi(p,('#a8b49c','#5c6e60','#1c2028'),sm(ri+.8,ri-.8,d));C=luci(H,p,base=.46,forza=.44,cavo=0,seme=8034,bagno=.1,luc=30)
        C=C*(1-.35*(iri*sm(ri,ri-2,d))[...,None]);b=(sm(ri+1.2,ri-.8,d)*sm(ri-3.4,ri-1.2,d))[...,None];C=C*(1-b*.75);C=C*(1-sm(6.2,4.8,d)[...,None])+esa('#07030a')*sm(6.2,4.8,d)[...,None];C=C*(1-np.clip(sfoca(np.roll(1-m,8,0),4.6)*1.05,0,.8))[...,None];s+=immagine(C,m);w=''
        for k in range(6):h=(k+R.uniform(0,1))*1.05;w+=brush([(x+math.cos(h)*34,y+math.sin(h)*16),(ix+math.cos(h+.2)*(ri+9),iy+math.sin(h+.2)*(ri+2)),(ix+math.cos(h)*(ri+3),iy+math.sin(h)*(ri-2))],1.5,.02,.8,'#a02a24',.75)
        s+=clip(D,w+f'<circle cx="{ix-1}" cy="{iy-5}" r="2.900" fill="#fff6d8"/>')
        s+=brush(A[:5],7.6,.10,.12)+brush(A[4:]+[A[0]],3.8,.15,.15)+brush([(a+.5,b+3.4) for a,b in A[4:]+[A[0]]],2.4,.25,.25,'#d8a088',.85)+brush([q(-34,-6),q(-20,-17),q(0,-21),q(20,-17),q(34,-4)],3.2,.25,.3,INK,.85)
        for j in range(8):t=.1+.8*j/7;a=at(cr(A[4:]+[A[0]],False),t);s+=brush([a,(a[0]+R.uniform(-1,1),a[1]+R.uniform(4,7))],1.5,.02,.85,INK,.7)
    return s
def occhiali():   # filo di ferro, e in tutte e due le lenti la luna
    s=''
    for i,(x,y) in enumerate(((541,672),(659,670))):
        d=np.hypot(XX-x,YY-y);v=np.clip(41-d+.5,0,1);lu=.30*np.exp(-((d-33)/5.)**2)*sm(.35,.95,(-(YY-y)*.86-(XX-x)*(.5 if i==0 else -.5))/np.maximum(d,1))+.10*sm(18,-34,YY-y);s+=immagine(np.zeros((N,N,3),np.float32)+esa('#fff2d2'),np.clip(lu,0,1)*v)
        mx,my=x+(14 if i==0 else -14),y-25;s+=f'<circle cx="{mx}" cy="{my}" r="6.200" fill="#fff6dc" opacity=".92"/><circle cx="{mx+1.6}" cy="{my-1.2}" r="1.500" fill="#d8c49c" opacity=".8"/><circle cx="{mx-2}" cy="{my+1.6}" r="1.100" fill="#d8c49c" opacity=".8"/>'
        P=[(x+41*math.cos(g),y+41*math.sin(g)) for g in np.linspace(0,6.283,26)[:-1]];s+=brush([(a+2,b+5) for a,b in P],4,0,0,'#0c0514',.35,closed=True)+brush(P,7.4,0,0,INK,1,closed=True,j=.02)+brush([(a-.4,b-.6) for a,b in P],3.4,0,0,'#a8925e',1,closed=True,j=.02)+brush([(x+41*math.cos(g)-.6,y+41*math.sin(g)-1) for g in np.linspace(-2.6,-.5,10)],1.5,.2,.2,'#fff0c4',.95)
    for w,c in((7.2,INK),(3.2,'#a8925e')):s+=brush([(582,668),(590,660),(600,657),(610,660),(618,667)],w,.02,.02,c,1,j=.02)+brush([(500,668),(488,664),(474,662)],w,.02,.02,c,1,j=.02)+brush([(700,666),(712,662),(728,660)],w,.02,.02,c,1,j=.02)
    s+=brush([(680,640),(668,656),(674,666),(660,684)],1.9,.05,.6,'#fdf6e4',.85)+brush([(668,656),(656,652)],1.5,.05,.7,'#fdf6e4',.8)+brush([(674,666),(688,672)],1.5,.05,.7,'#fdf6e4',.8);return s
# ═══ LA LUNA IN GOLA
CRL=((584,490,8.6,1),(613,505,10.6,1),(607,484,5,1),(589,512,6,1),(623,489,4.4,1),(599,500,3.6,1),(605,524,4,1))
def ugola():
    x,y=UG;d=np.hypot(XX-x,YY-y);m=np.clip(UR-d+.5,0,1);ma=sfoca(np.clip(sm(.2,1.1,rm_(17,8053)),0,1),1.6);C=np.zeros((N,N,3),np.float32)+esa('#fffbe8');C=C*(1-ma[...,None]*.24)+esa('#e2cca0')*(ma*.24)[...,None]
    for a,b,r,_ in CRL:q=np.hypot(XX-a,YY-b)/r;k=(np.exp(-(q/.85)**4)*.22*np.clip(1-.45*(XX-a+YY-b)/r,0,1.6))[...,None];C=C*(1-k)+esa('#c0a070')*k;k=(np.exp(-((q-1.05)/.22)**2)*.5*np.clip(.4+.5*(XX-a+YY-b)/r,0,1))[...,None];C=C*(1-k)+esa('#ffffff')*k
    k=(sm(.80,1.02,d/UR)*.42)[...,None];C=C*(1-k)+esa('#ffcf78')*k;s=immagine(C,m);H=np.full((N,N),-1e3,np.float32);M=np.zeros((N,N),np.float32)   # la luna non ha contorno: e' la luce
    h,mm,t,u=tubo_h([(597,396),(601,416),(600,436),(600,454)],lambda t:float(np.interp(t,[0,.3,.6,1],[78,34,22,30])),1.);H,M=np.maximum(H,h),np.maximum(M,mm)
    for g,l,w in((-152,1.,10),(-124,.8,11),(-90,.74,12),(-60,.85,11),(-24,1.,10)):   # la carne scende sulla luna a dita
        P=[(600+4*math.cos(math.radians(g)),450)]+[(x+(UR+1)*q*math.cos(math.radians(-90+(g+90)*e)),y+(UR+1)*q*math.sin(math.radians(-90+(g+90)*e))) for q,e in((1.05,.45),(1.02,.85),(1.-.16*l,1.+.10*l))]
        if g==-90:P=[(600,446),(601,454),(600,462),(599,470)]
        h,mm,t,u=tubo_h(P,lambda t:w*float(np.interp(t,[0,.5,.85,1],[1.2,1.,.8,.35])),1.);h=h+3;H=np.where((h>-900)&(H>-900),somma(H,h,4.),np.maximum(H,h));M=np.maximum(M,mm)
    H=np.where(M>0,np.maximum(H,0),0)+rm_(5,8050)*.6;p=fondi(CARN,('#8a5058','#44222e','#12060e'),.5+0*XX);s+=ombra(M,0,5,4,.45)+posa(rendi(H,M,p,base=.24,forza=.62,bagno=.8,luc=28,lampo=1.7,r0=30,l=80,zl=6,seme=8051),M,2.4,8052,None);return s
def alone():   # il chiarore, e la bava che lo prende
    x,y=UG;D=np.hypot(XX-x,YY-y);e=np.maximum(0,D-UR);a=(.78*np.exp(-(e/15)**1.)+.42*np.exp(-(e/66)**1.15))*sm(UR-1,UR+3,D);a=a*(1-.75*sm(4,-6,YY-UG[1]+40)*sm(26,14,np.abs(XX-600)));a=np.where(a<.006,0,a-.006)*np.clip(sfoca(masc(BOL),4)*2-.6,0,1);return immagine(np.zeros((N,N,3),np.float32)+esa('#ffac3c')*(1-sm(0,.55,a))[...,None]+esa('#fff0c0')*sm(0,.55,a)[...,None],a)+''.join(brush(q,w+1.8,.1,.1,'#1a0c18',.6)+brush(q,w,.1,.1,'#cdb09a',.85)+shape([(q[-1][0],q[-1][1]-5),(q[-1][0]+w*1.5,q[-1][1]+5),(q[-1][0],q[-1][1]+10),(q[-1][0]-w*1.5,q[-1][1]+5)],'#c8aa98',f'stroke="#1a0c18" stroke-width="1.6" opacity=".92"')+f'<circle cx="{q[-1][0]-.8:.1f}" cy="{q[-1][1]+4:.1f}" r="{w*.55:.1f}" fill="#fff6e0"/>' for q,w,k in(([(501,550),(500,562),(500,574)],2.2,2),([(466,500),(465,516),(466,532)],1.8,2),([(699,543),(700,549),(699,556)],2.,2)))
# ═══ I DENTI
DSU=[(549,388,550,428,20),(570,391,571,436,22),(591,395,592,440,23),(613,396,612,441,23),(634,391,632,436,22),(655,387,652,427,20),(496,392,503,552,58),(706,391,698,543,56),(446,416,468,500,46),(752,413,732,494,46),(406,458,442,528,45),(794,456,760,526,45),(376,512,420,572,44),(825,510,782,570,44),(358,572,402,618,37),(844,572,802,616,37),(350,628,388,654,28),(849,628,814,654,28)]
DGI=[(512,930,511,892,20),(694,928,693,890,20),(474,908,466,776,52),(732,904,741,784,52),(430,862,450,794,43),(774,862,755,790,43),(398,814,432,756,43),(806,808,771,752,43),(373,760,416,716,39),(828,756,786,712,39),(357,704,397,680,31),(842,702,805,676,31)]
def strati_(L,seme):
    s='';R=random.Random(seme)
    for k in(0,1):
        S=[np.full((N,N),-1e3,np.float32),np.zeros((N,N),np.float32),np.zeros((N,N),np.float32)]
        for j,(a,b,c,d,w) in enumerate(L):
            if (j%2)!=k:continue
            ux,uy=a-c,b-d;l=math.hypot(ux,uy);dentino(*S,(a+ux/l*10,b+uy/l*10),(c+R.uniform(-4,4),d+R.uniform(-3,3)),w*R.uniform(.94,1.06),(1 if a<600 else -1)*(.10 if l>90 else .05))
        H,M,T=S;H=np.where(M>0,H,0);p=fondi(('#f6eed8','#bcab92','#46363c'),('#96785c','#54382e','#1c0e14'),np.clip(sm(.46,.0,T)*.8+.16*rm_(6,seme),0,.9));cr_=np.clip(1-np.abs(rm_(16,seme+1))*16,0,1)*.4*sm(.1,.5,T);p=fondi(p,('#6a5040','#3a2622','#140a10'),cr_);s+=posa(rendi(H+rm_(2,seme+2)*.25,M,p,base=.29,forza=.62,bagno=.35,luc=18,cavo=.05,zl=60,lampo=1.3,l=150,seme=seme+3),M,4.2,seme+4,(0,6,7,.62))
    return s
def denti():return strati_(DSU,8060)+strati_(DGI,8070)
def gengive():
    P=[(600+(x-600)*.962,666+(y-666)*.966) for x,y in BOL[::8]];P=P+P[:1];s_,d,t,z=lin(cr(P,False,8),40,liscia=False);H=np.zeros((N,N),np.float32);m=H.copy();w=np.full(d.shape,17.,np.float32);x,y=XX[s_],YY[s_]
    for a,b,c,e,q in DSU+DGI:ux,uy=c-a,e-b;l=math.hypot(ux,uy);w-=5.*np.exp(-(((x-a)*uy/l-(y-b)*ux/l)/(q*.36))**2)*np.exp(-(((x-a)*ux/l+(y-b)*uy/l)/60)**2)   # attorno a ogni dente si ritira
    w=w+1+2.2*rm_(12,8080)[s_];u=d/w;H[s_]=np.where(u<1,np.sqrt(np.clip(1-u*u,0,1))*w*1.1,0);m[s_]=np.clip(w-d+.5,0,1);H=(H+rm_(5,8081)*.6)*(m>0);p=fondi(CARN,('#64404f','#2e1628','#0e0613'),np.clip(.4+.4*rm_(30,8082),0,1));C=rendi(H,m,p,base=.25,forza=.6,bagno=.8,luc=30,lampo=1.3,l=150,seme=8083);return posa(C,m,3.8,8084,(0,5,6,.55))
# ═══ IL LUPO: un pelo solo, dal naso alla nuca. Ogni ciocca nasce liscia dalla pelle e si stacca solo in punta
TES=cr([(600,122),(520,126),(444,152),(388,206),(344,290),(304,384),(268,484),(246,590),(244,700),(264,800),(312,884),(390,946),(476,984),(600,1000),(724,984),(810,946),(888,884),(936,800),(956,700),(954,590),(932,484),(896,384),(856,290),(812,206),(756,152),(680,126)],True,8)
OCL=((476,226),(724,226))
def lic(n,vx,vy,L,p=1.6):   # rumore pettinato lungo il verso del pelo
    x,y=XX.astype(np.float32).copy(),YY.astype(np.float32).copy();o=np.zeros((N,N),np.float32)
    for _ in range(L):i,j=np.clip(y+.5,0,N-1).astype(np.int32),np.clip(x+.5,0,N-1).astype(np.int32);o+=n[i,j];x-=vx[i,j]*p;y-=vy[i,j]*p
    return o/L
def verso(x0,y0,seme,giu=0.):
    a=np.arctan2(YY-y0,XX-x0)+.30*rm_(70,seme);vx,vy=np.cos(a),np.sin(a)+giu;k=np.hypot(vx,vy)+1e-6;return vx/k,vy/k
def pelo(m,vol,vx,vy,CI,pal,seme,forte=1.,spess=6.5,buio=None,omb=(6,12,13,.6),lampo=1.,denso=1.,bordi=None,sciolti=5,masse=0.):
    R=random.Random(seme);h=np.zeros((N,N),np.float32);G=np.zeros((N,N),np.float32);T=G.copy();U=G.copy();I=np.full((N,N),-1,np.int32);F=G.copy();M=m.copy();CV=[]
    for n,(x,y,l,w,cu) in enumerate(CI):
        P=[(x,y)];a=math.atan2(vy[int(np.clip(y,0,N-1)),int(np.clip(x,0,N-1))],vx[int(np.clip(y,0,N-1)),int(np.clip(x,0,N-1))])
        for k in range(4):a+=cu/4;P.append((P[-1][0]+math.cos(a)*l/4,P[-1][1]+math.sin(a)*l/4))
        Q_=cr(P,False,3);CV.append((Q_,w,l));s_,d,t,z=lin(Q_,w/2+3,liscia=False)
        if d.size<4:continue
        wt=w/2*np.interp(t,[0,.25,.55,.8,1],[.55,1,.90,.52,.03])+.3;u=d/wt;al=l*.105*forte*np.interp(t,[0,.3,.72,.93,1],[0,.32,1,.86,.55]);f=R.uniform(0,6);uz=u*z
        hh=np.where(u<1,al*np.sqrt(np.clip(1-u*u,0,1))+(.9*np.sin(uz*7+f)+.7*np.sin(uz*13+f*2))*np.interp(t,[0,.3,1],[0,1,.7])*min(1,w/14),-9);v=hh>h[s_]
        h[s_]=np.where(v,hh,h[s_]);G[s_]=np.where(v,R.random(),G[s_]);T[s_]=np.where(v,t,T[s_]);U[s_]=np.where(v,uz,U[s_]);I[s_]=np.where(v,n,I[s_]);F[s_]=np.where(v,(np.sin(uz*w*.62+f)+.8*np.sin(uz*w*1.05+f*2.3)+.6*np.sin(uz*w*.31+f*3.1))*np.interp(t,[0,.15,.9,1],[.2,1,1,.4]),F[s_]);M[s_]=np.maximum(M[s_],np.clip(wt-d+.5,0,1)*(t>.12))
    dentro_=lambda q:bordi is not None and max(bordi[int(np.clip(b,0,N-1)),int(np.clip(a,0,N-1))] for a,b in q[::3]+q[-1:])>.2
    r_=np.random.default_rng(seme);n1=lic(r_.standard_normal((N,N)).astype(np.float32),vx,vy,30,.8);n2=lic(sfoca(r_.standard_normal((N,N)).astype(np.float32),2.2)*6,vx,vy,40,1.);n1,n2=n1/n1.std(),n2/n2.std();M=np.clip(M,0,1);n3=lic(sfoca(r_.standard_normal((N,N)).astype(np.float32),10)*25,vx,vy,70,2.);n3=np.clip(n3/n3.std(),-2.2,2.2)*masse;fi=np.clip(h/3,0,1);n1=n1*(1-.72*fi)+F*.95*fi;H=vol+h+n3*7.+n1*.40+n2*.8*(1-.6*fi)
    cav=np.clip((sfoca(h,7)-h)/9,0,1);p=pal(G,T,n2,cav);p=fondi(p,('#f4f0ea','#c2bac2','#4c445a'),np.clip((.30*sm(.5,1.6,n1)+.34*sm(.35,.75,T)*sm(.95,.7,T)*(G>.45)*(1-np.abs(U))+.34*sm(.3,1.8,n3)),0,.7)*(1-.7*cav));p=fondi(p,('#241c30','#120c1c','#07040c'),np.clip(.42*sm(.5,1.7,-n1)+.62*cav+.30*sm(.86,1.,T)+.62*sm(.45,1.9,-n3),0,.90))
    C=rendi(H,M,p,base=.315,forza=.60,bagno=.10,luc=24,cavo=.026,zl=58,lampo=lampo,l=150,seme=seme+1)
    if buio is not None:C=scur(C,buio,.86)
    if bordi is not None:M=M*(1-bordi)
    fuori=''
    for n,(Q_,w,l) in enumerate(CV):   # peli sciolti: stanno dietro, escono solo dall'orlo
        e=Q_[-1];i,j=int(np.clip(e[1],0,N-1)),int(np.clip(e[0],0,N-1))
        if m[i,j]>.3 or l<24 or dentro_(Q_):continue
        for _ in range(sciolti if y_(Q_)<800 else sciolti//5):
            a=at(Q_,R.uniform(.35,.7));g=math.atan2(e[1]-a[1],e[0]-a[0])+R.uniform(-.22,.22);q=l*R.uniform(.45,.85);b=(a[0]+q*.55*math.cos(g),a[1]+q*.55*math.sin(g));g+=R.uniform(-.5,.5);c_=(b[0]+q*.5*math.cos(g),b[1]+q*.5*math.sin(g));fuori+=brush([a,b,c_],R.uniform(1.5,2.8),.3,.7,INK,.9)+(brush([(a[0]-.6,a[1]-.9),(b[0]-.6,b[1]-.9),c_],R.uniform(.9,1.6),.3,.6,'#a8a2b4',.8) if R.random()<.7 else '')
    s=(ombra(M,*omb) if omb else '')+fuori+contorno(M,spess,seme+2)+immagine(C,M)
    for n,(Q_,w,l) in enumerate(CV):   # china: due segni che si chiudono in punta, solo dove la ciocca si vede
        e=at(Q_,.72);i,j=int(e[1]),int(e[0])
        if not(0<=i<N and 0<=j<N) or I[i,j]!=n or dentro_(Q_):continue
        g=math.atan2(Q_[-1][1]-Q_[-4][1],Q_[-1][0]-Q_[-4][0]);nx,ny=-math.sin(g),math.cos(g)
        for v in(1,-1):
            if R.random()>(.90 if v*ny+v*nx*.5>0 else .42)*denso*min(1,max(.10,(w-7)/13)):continue
            t0=R.uniform(.38,.6);q=[]
            for t in(t0,(t0+1)/2,1.):a=at(Q_,min(t,.999));o=v*w/2*float(np.interp(t,[0,.25,.55,.8,1],[.55,1,.86,.46,.04]));q.append((a[0]+nx*o,a[1]+ny*o))
            s+=brush(q,min(4.2,1.+w*.12),.55,.12,INK,.9)
        if R.random()<.5*denso:
            c=C[i,j];o=R.uniform(-.3,.3)*w;a,b,c_=at(Q_,.3),at(Q_,.6),at(Q_,.9);s+=brush([(a[0]+nx*o,a[1]+ny*o),(b[0]+nx*o*.8,b[1]+ny*o*.8),(c_[0]+nx*o*.2,c_[1]+ny*o*.2)],R.uniform(1.,1.8),.4,.6,'#%02x%02x%02x'%tuple(int(255*min(1,q*1.5+.10)) for q in c),.75)
    return s
y_=lambda q:q[-1][1]
def ciocche(m,fl,seme,vieta=lambda x,y:False):   # punti sparsi senza file: la distanza dipende dalla lunghezza del pelo li'
    R=random.Random(seme);o=[];B=16;g={}
    for _ in range(26000):
        x,y=R.uniform(150,1050),R.uniform(20,1040)
        if m[int(y),int(x)]<.5 or vieta(x,y):continue
        l,w=fl(x,y);r=.30*l**.5*w**.5+1.5;K_=(int(x)//B,int(y)//B)
        if any((x-a)**2+(y-b)**2<r*r for i in range(-2,3) for j in range(-2,3) for a,b in g.get((K_[0]+i,K_[1]+j),())):continue
        g.setdefault(K_,[]).append((x,y));o.append((x,y,l*R.uniform(.72,1.3),w*R.uniform(.7,1.25),R.uniform(-.55,.55)))
    return o
def testa():
    mt=masc(TES);bo=masc([(600+(x-600)*1.030+3*math.sin(i*.9),666+(y-666)*1.028+3*math.sin(i*.7+1)) for i,(x,y) in enumerate(BOL)]);bo=sfoca(bo,.8);H=(190*np.sqrt(np.clip(1-((XX-600)/600)**2-((YY-580)/680)**2,.01,1))).astype(np.float32)
    for v,(x,y) in zip((1,-1),OCL):
        X=lambda a:a if v>0 else 1200-a
        bozza(H,X(468),178,74,22,40,-14*v,2.4);bozza(H,x,y,56,34,-36,8*v,2.5);bozza(H,x,y+2,42,27,28,0,2.6);bozza(H,X(532),362,74,38,42,-14*v,2.3);bozza(H,X(436),306,74,40,22,-30*v,2.2);bozza(H,X(300),640,60,170,-26,-6*v,2.2)
    h,mm,t,u=tubo_h([(600,120),(601,200),(599,270),(600,340)],lambda t:float(np.interp(t,[0,.3,.7,1],[70,84,112,140])),1.);H+=sfoca(np.where(mm>.01,np.clip(1-u*u,0,1)**1.2*np.interp(t,[0,.2,.5,.85,1],[0,16,36,52,46]),0).astype(np.float32),5)
    PG=[([(552,250),(528,266),(512,292)],6,17,7),([(546,278),(518,296),(494,326)],6,17,7),([(538,306),(506,326),(470,356)],6,15,7),([(560,226),(580,236),(600,232),(622,237),(640,226)],5,12,5),([(566,250),(584,259),(600,256),(618,260),(634,250)],5,12,5),([(588,140),(592,172),(586,204)],6,15,7),([(612,140),(608,172),(615,204)],6,15,-7)];PG+=[(SP(q),w,h_,-l) for q,w,h_,l in PG[:3]]
    for q,w,h_,l in PG:solco(H,q,w,h_,l,.3,.4)
    vx,vy=verso(600,332,8400,0.);gz=sm(250,560,YY)*1.25*sm(120,300,np.abs(XX-600))   # le guance cadono
    vy=vy+gz;k=np.hypot(vx,vy);vx,vy=vx/k,vy/k
    def fl(x,y):
        r=math.hypot(x-600,(y-330)*(1. if y>330 else 1.25));e=orlo_(math.atan2(y-560,x-600))-math.hypot(x-600,y-560);l=float(np.interp(r,[40,110,190,300,420],[15,26,54,112,150]));l*=1-.30*float(sm(70,10,e))*(y<560);l*=1-.45*float(sm(230,120,y))
        oc=min(math.hypot(x-ox,(y-oy)*1.3) for ox,oy in OCL);l=min(l,14+max(0,oc-46)*.8);b=math.hypot((x-600)/248,(y-666)/281);l=min(l,24+max(0,b-1.04)*420) if y>430 else l;return l,float(np.interp(l,[14,40,90,130,170],[5.5,11,22,29,33]))
    vieta=lambda x,y:in_bocca(x,y,1.02) or (abs(x-600)<66 and 282<y<362) or min(math.hypot((x-ox)/50,(y-oy)/25) for ox,oy in OCL)<1
    CI=ciocche(mt,fl,8401,vieta);ch=sum(ga_(x,y,a,b,1.4) for x,y,a,b in((534,372,74,30),(666,372,74,30),(462,176,52,15),(738,176,52,15),(380,420,70,80),(820,420,70,80),(300,620,34,150),(900,620,34,150)));sc=.85*sm(80,20,np.abs(XX-600))*sm(290,190,YY)+.60*sm(200,110,YY)+.75*sm(420,560,YY)*sm(270,340,np.abs(XX-600))+.5*sm(860,960,YY)+.55*sum(ga_(x,y,70,40,1.5) for x,y in OCL)
    def pal(G,T,n2,cav):p=fondi(LUPO,BUIO,np.clip(.26+.36*(G-.5)+.55*sc+.08*n2,0,1));p=fondi(p,('#ebe5dc','#b0a7aa','#40364c'),np.clip(ch*.80+.20*(G>.8),0,.85));return fondi(p,OLIVA,np.clip(.20+.12*rm_(60,8402),0,.4))
    s=pelo(mt*(1-bo),H,vx,vy,CI,pal,8403,1.,7.5,np.clip(.5*sum(ga_(x,y-4,54,26,1.3) for x,y in OCL)+.34*sm(780,1000,YY)+.22*sm(1.16,1.03,np.hypot((XX-600)/248,(YY-666)/281))*sm(420,520,YY),0,.8),(8,14,15,.62),.9*sm(400,470,YY),bordi=np.clip(bo*1.,0,1),masse=sm(60,200,np.hypot(XX-600,(YY-330)*1.1)))
    for q,w,h_,l in PG:s+=brush(q,w*.72,.3,.45,INK,.8)
    return s
def orlo_(a):   # raggio della testa a quell'angolo
    global _or
    try:_or
    except NameError:_or=sorted((math.atan2(y-560,x-600),math.hypot(x-600,y-560)) for x,y in TES)
    return float(np.interp(a,[q[0] for q in _or],[q[1] for q in _or],period=6.28319))
def in_bocca(x,y,k=1.05):return math.hypot((x-600)/(248*k),(y-666)/(281*k))<1
def labbra():   # l'orlo della bocca: nero e bagnato
    P=[(600+(x-600)*.996,666+(y-666)*1.) for x,y in BOL[::8]];P=P+P[:1];s_,d,t,z=lin(cr(P,False,8),30,liscia=False);H=np.zeros((N,N),np.float32);m=H.copy();w=np.clip(8.5+2.4*rm_(24,8120)[s_]+2.*np.sin(_a[s_]*7+1)+5.*np.exp(-((np.abs(XX[s_]-600)-238)/40)**2)+1.6*rm_(9,8124)[s_],5,17);u=d/w;H[s_]=np.where(u<1,np.sqrt(np.clip(1-u*u,0,1))*w*1.1,0);m[s_]=np.clip(w-d+.5,0,1);C=rendi((H+rm_(4,8121)*.5)*(m>0),m,('#6a5868','#261c2c','#08050c'),base=.30,forza=.6,bagno=.7,luc=30,lampo=1.2,l=150,seme=8122);return posa(C,m,3.6,8123,(0,4,5,.5))
def naso():
    P=cr([(600,284),(562,288),(540,304),(538,324),(556,338),(578,344),(592,356),(600,360),(608,356),(622,344),(644,338),(662,324),(660,304),(638,288)],True,8);m=masc(P);H=gonfia(m,40,700);g,i=squame(7,8130,1,1,.3);H=H+(sfoca(g,.8)-1)*1.8
    for v in(1,-1):bozza(H,600-v*30,322,13,8,-26,-20*v,2.6);solco(H,[(600-v*38,332),(600-v*52,330),(600-v*58,320)],4,9,0,.3,.4)
    solco(H,[(600,296),(601,326),(600,360)],3.6,9,0,.3,.1);C=rendi(H,m,('#7a7084','#2c2436','#07040b'),base=.32,forza=.62,bagno=.55,luc=16,lampo=.7,seme=8131);s=posa(C,m,6,8132,(3,8,8,.6))
    for v in(1,-1):s+=shape([(600-v*20,322),(600-v*28,313),(600-v*42,313),(600-v*45,322),(600-v*34,329)],'#040208')
    return s+brush([(600,312),(601,336),(600,360)],3.4,.4,.1,'#040208',.95)
def occhi_lupo():   # nelle iridi due lune piene, spente
    s=''
    for i,(x,y) in enumerate(OCL):
        v=1 if i==0 else -1;q=lambda a,b:(x+v*a,y+b);A=[q(-42,-8),q(-26,-17),q(-2,-17),q(22,-6),q(44,14),q(22,16),q(-6,15),q(-30,8)];D=cr(A,True,8);m=masc(D);ix,iy=x+v*3,y+1;d=np.hypot(XX-ix,YY-iy);r=np.hypot((XX-x)/50,(YY-y)/40);H=np.sqrt(np.clip(1-r*r,0,1))*40;ri=17.5
        p=fondi(('#a89a94','#5c4650','#1c0f1c'),('#a04a40','#5a1c22','#1c0810'),np.clip(sm(20,46,d)*.8,0,1));ma=sm(.0,1.,rm_(7,8140+i));mo=('#e2dcc8','#aaa294','#3c3440');mo=fondi(mo,('#9a907c','#6a6056','#241c28'),ma*.7);p=fondi(p,mo,sm(ri+.8,ri-.8,d));C=luci(H,p,base=.46,forza=.44,cavo=0,seme=8142,bagno=.2,luc=36);b=np.exp(-((d-ri)/1.7)**2)[...,None];C=C*(1-b*.85);k=sm(4.6,3.4,d)[...,None];C=C*(1-k)+esa('#07030a')*k;C=C*(1-np.clip(sfoca(np.roll(1-m,9,0),5)*1.05,0,.82))[...,None]
        s+=immagine(C,m)+f'<circle cx="{ix-6}" cy="{iy-7}" r="2.300" fill="#f0eefa"/>'+brush(A[:5],12,.10,.05)+brush(A[4:]+[A[0]],7,.10,.15)+brush([q(40,12),q(54,30),q(60,52)],8,.05,.8)+brush([q(-50,-18),q(-28,-31),q(0,-31),q(26,-18),q(46,0)],4.4,.25,.3,INK,.88)
    return s
def baffi():
    R=random.Random(41);s=''
    for v in(1,-1):
        for j in range(7):x,y=600-v*(64+18*(j%4)+R.uniform(-4,4)),352+13*(j//4)+R.uniform(-3,3)+4*(j%4);l=R.uniform(120,190);a=(-.18+.10*j)+R.uniform(-.05,.05);P=[(x,y),(x-v*l*.4*math.cos(a),y+l*.4*math.sin(a)-8),(x-v*l*.75*math.cos(a),y+l*.75*math.sin(a)-4),(x-v*l*math.cos(a),y+l*math.sin(a)+12)];s+=f'<circle cx="{x:.1f}" cy="{y:.1f}" r="3" fill="{INK}"/>'+brush([(a_+1,b+2) for a_,b in P],3.6,.02,.9,'#0c0818',.7,j=.02)+brush(P,1.9,.02,.92,'#ece8e4',.95,j=.02)
    return s
ORE=cr([(506,196),(468,146),(420,92),(372,40),(344,86),(322,152),(310,222),(326,292),(392,280),(456,236)],True,8)
def orecchio(lato):
    P=ORE if not lato else SP(ORE);v=-1 if not lato else 1;X=lambda x:x if not lato else 1200-x;m=masc(P);H=gonfia(m,38,700);I=cr([(464,196),(430,152),(396,112),(372,82),(356,122),(344,174),(344,228),(376,256),(428,236)],True,8);I=I if not lato else SP(I);mi=np.clip(sfoca(masc(I),3),0,1);H=H-24*mi
    a=np.arctan2(np.full((N,N),-1.,np.float32),-v*(-(XX-X(400))*(-v)/90.-.05)*0+(XX-X(392))/70.)+.2*rm_(50,8150+lato);vx,vy=np.cos(a),np.sin(a)
    CI=ciocche(m*(mi<.35),lambda x,y:(20+20*float(sm(50,240,y)),6.8),8151+lato);R=random.Random(50+lato);CI+=[(X(R.uniform(352,452)),R.uniform(190,262),R.uniform(60,118),R.uniform(7,12),v*R.uniform(-.35,.35)) for _ in range(26)]
    def pal(G,T,n2,cav):p=fondi(LUPO,BUIO,np.clip(.42+.36*(G-.5)+.08*n2,0,1));return fondi(p,('#8a6470','#40243a','#140916'),mi*.85*(T<.08))
    return pelo(m,H,vx,vy,CI,pal,8152+lato,1.,7,.62*mi*sm(90,230,YY)+.2*sm(150,240,YY),(5,9,11,.5),.2,sciolti=1)
# ═══ LA LINGUA: annodata al colletto. E' l'ultima cravatta che si e' messo
LIN=('#ae90a6','#523350','#180a1c')
def lingua_(m,H,seme,scu=None):   # nera come quella di certi cani: sembra seta
    g,i=squame(3.4,seme,1,1,.5);b=sm(.86,.95,squame(8.5,seme+5,1,1,.6)[1])*sm(.35,.7,squame(8.5,seme+5,1,1,.6)[0]);H=H+(sfoca(g,.9)-1)*.75+sfoca(b,1.1)*1.1+rm_(18,seme+1)*1.4+rm_(7,seme+6)*.7;p=fondi(LIN,('#94607e','#4c2444','#180818'),np.clip(.30+.35*rm_(40,seme+2)+.5*b,0,1));C=rendi(H,m,p,base=.29,forza=.62,bagno=.85,luc=34,lampo=.9,l=150,seme=seme+3,L=gir([UG])[0]);return C if scu is None else scur(C,scu,.84)
def lingua():
    s='';BL=cr([(572,1092),(604,1098),(637,1092),(662,1140),(690,1210),(704,1300),(504,1300),(520,1210),(548,1140)],True,8);m=masc(BL);H=gonfia(m,22,500);PB=[([(590,1100),(574,1140),(556,1200)],1),([(622,1100),(640,1144),(660,1200)],-1),([(604,1104),(603,1150),(596,1220)],1)]
    for q,l in PB:pb.piega(H,q,9,11,l)
    s+=posa(lingua_(m,H,8200,.42*sm(1130,1092,YY)+.25*sm(1150,1230,YY)),m,6.4,8206,(7,12,12,.62))+''.join(pb.segna(q,4.4,l,8207) for q,l in PB)
    # dentro la bocca e' larga da dente a dente, poi scavalca il labbro e si stringe nel nodo
    LA=gir([(516,884),(556,862),(600,858),(646,862),(688,884),(704,920),(698,960)])+[(672,1010),(650,1050),(604,1060),(556,1050),(540,1012)]+gir([(504,962),(500,920)]);LA=cr(LA,True,8);m=masc(LA);H=gonfia(m,26,700);bozza(H,602,962,130,40,12,0,2.2);bozza(H,602,898,60,26,-20,0,2.2);PL=[([(604,908),(605,950),(606,1000),(605,1048)],1),([(560,930),(562,980),(580,1044)],1),([(652,928),(648,980),(628,1044)],-1),([(530,950),(544,1000),(566,1040)],1),([(678,948),(664,1000),(642,1040)],-1)]
    for q,l in PL:pb.piega(H,q,9,12,l)
    fu=sm(874,916,YY+.07*(XX-600)+4*rm_(12,8218));s+=ombra(m*fu,6,13,13,.66)+contorno(m*sm(896,926,YY+.07*(XX-600)),6.4,8216)+immagine(lingua_(m,H,8210,.55*sm(1020,1056,YY)+.74*sm(956,898,YY)),m*fu)+''.join(pb.segna(q,4.6,l,8217) for q,l in PL)
    ND=cr([(560,1036),(604,1030),(648,1036),(655,1054),(640,1096),(604,1106),(570,1096),(554,1054)],True,8);m=masc(ND);H=gonfia(m,26,500);PN=[([(562,1052),(590,1072),(606,1100)],1),([(646,1050),(634,1072),(624,1096)],-1)]
    for q,l in PN:pb.piega(H,q,8,9,l)
    s+=posa(lingua_(m,H,8220),m,6.2,8226,(6,10,10,.64))+''.join(pb.segna(q,4.2,l,8227) for q,l in PN);return s
# ═══ IL VESTITO: il completo grigio dell'ufficio, scoppiato alle spalle
GIA=cr([(600,968),(430,980),(300,1002),(184,1036),(100,1092),(52,1170),(30,1300),(1170,1300),(1148,1170),(1100,1092),(1016,1036),(900,1002),(770,980)],True,8)
def tela(H,m,seme,p=STOF):v=rm_(1.6,seme)*.5+rm_(9,seme+1)*.6;return H+v,fondi(p,BUIO,np.clip(.2+.25*rm_(50,seme+2),0,.6))
def giacca():
    m=masc(GIA);H=gonfia(m,60,900);PI=[([(330,1010),(250,1060),(206,1140),(196,1260)],14,20,1),([(870,1010),(950,1060),(994,1140),(1004,1260)],14,20,-1),([(180,1050),(130,1120),(112,1220)],12,16,1),([(1020,1050),(1070,1120),(1088,1220)],12,16,-1),([(300,1100),(330,1160),(322,1250)],11,14,1),([(900,1100),(872,1160),(880,1250)],11,14,-1)]
    for q,w,h,l in PI:pb.piega(H,q,w,h,l)
    H,p=tela(H,m,8300);ri=np.abs(np.mod((XX-600)*(1-.00016*(YY-1000)*np.sign(XX-600)*np.sign(XX-600))+rm_(60,8303)*3,30)-15);p=fondi(p,('#a89cac','#6a5e74','#221a2c'),np.clip(1.5-ri,0,1)*.62);C=rendi(H,m,p,base=.27,forza=.62,seme=8304,lampo=.5);C=scur(C,.5*sm(1080,990,YY)*sm(420,300,np.abs(XX-600))+.3*sm(1130,1240,YY),.8);s=posa(C,m,8,8305,(8,14,14,.6))+''.join(pb.segna(q,5.2,l,8310+j) for j,(q,w,h,l) in enumerate(PI))
    # la camicia
    CA=cr([(470,990),(730,990),(716,1080),(676,1190),(650,1300),(556,1300),(528,1190),(486,1080)],True,8);m=masc(CA);H=gonfia(m,20,400)
    for q,l in(([(520,1040),(552,1110),(560,1200)],1),([(690,1040),(664,1110),(654,1200)],-1)):pb.piega(H,q,9,10,l)
    H,p=tela(H,m,8320,('#d6d0cc','#8c8492','#2a2238'));C=scur(rendi(H,m,p,base=.29,forza=.6,seme=8324,lampo=.7),.5*sm(1070,1000,YY),.8);s+=posa(C,m,5,8325,None)+''.join(pb.segna(q,4.,l,8326) for q,l in(([(520,1040),(552,1110),(560,1200)],1),([(690,1040),(664,1110),(654,1200)],-1)))
    for v in(1,-1):   # i risvolti
        X=lambda P:P if v>0 else SP(P)
        RV=cr(X([(466,984),(410,1000),(376,1046),(352,1108),(398,1124),(386,1150),(446,1214),(520,1300),(566,1300),(520,1190),(482,1080)]),True,6);m=masc(RV);H=gonfia(m,22,400);H,p=tela(H,m,8330+v);p=fondi(p,('#a89cac','#6a5e74','#221a2c'),np.clip(1.5-np.abs(np.mod((XX+YY*.35*v)+rm_(60,8303)*3,30)-15),0,1)*.55);C=scur(rendi(H,m,p,base=.29,forza=.62,seme=8334,lampo=.6),.4*sm(1070,1000,YY),.8);s+=posa(C,m,6,8335,(8*v,10,10,.6))+brush(X([(398,1124),(432,1110),(462,1100)]),4,.05,.6,INK,.9)
    return s
def strappi():   # le spalle non hanno retto: dalla cucitura esce il pelo e cade sulla manica
    s=''
    for v in(1,-1):
        X=lambda x:x if v>0 else 1200-x;L0=[(X(x),y) for x,y in((272,1012),(238,1046),(212,1092),(200,1146),(204,1196))];L1=[(X(x),y) for x,y in((272,1012),(222,1040),(190,1088),(180,1144),(204,1196))];m=masc(cr(L0,False,8)+cr(L1,False,8)[::-1]);s+=contorno(m,9,8360)+immagine(np.zeros((N,N,3),np.float32)+esa('#0c0612'),m);a=np.arctan2(1.05+0*YY,-v*(.85-.5*sm(1040,1160,YY)))+.2*rm_(40,8361);vx,vy=np.cos(a).astype(np.float32),np.sin(a).astype(np.float32);R=random.Random(61+v);Q_=cr(L0,False,8);CI=[]
        for t in np.linspace(.05,.95,34):x,y=at(Q_,t);CI.append((x-v*R.uniform(0,10),y+R.uniform(-4,4),R.uniform(50,104)*(.45+.55*math.sin(math.pi*t)),R.uniform(11,19),v*R.uniform(-.2,.7)))
        def pal(G,T,n2,cav):return fondi(fondi(LUPO,BUIO,np.clip(.48+.4*(G-.5)+.08*n2,0,1)),OLIVA,.2+0*G)
        s+=pelo(np.zeros((N,N),np.float32),(-.12*np.hypot(XX-X(330),YY-1200)).astype(np.float32),vx,vy,CI,pal,8362+v,.9,6,None,(4,9,10,.62),.2,sciolti=2)
        h,mm,t,u=tubo_h([(x+v*5,y-3) for x,y in L0],lambda t:8+13*math.sin(math.pi*t)**.7*(1+.25*math.sin(t*31)),.7);H,p=tela(np.where(mm>0,h,0),mm,8366);s+=posa(rendi(H,mm,p,base=.30,forza=.62,seme=8367,lampo=.3),mm,4.6,8368,(-3*v,5,5,.7))   # il lembo della stoffa copre le radici
        for t in(.16,.34,.55,.74,.9):x,y=at(Q_,t);l=R.uniform(16,34);s+=brush([(x+v*8,y-2),(x-v*l*.4,y+l*.2),(x-v*l*.8,y+l*R.uniform(.5,1.1))],3.2,.05,.6,INK,.9)+brush([(x+v*8,y-3),(x-v*l*.4,y+l*.2-1),(x-v*l*.8,y+l*.7)],1.5,.05,.6,'#cfc4d0',.95)
    return s
def colletto():
    s=''
    for v in(1,-1):
        X=lambda P:P if v>0 else SP(P)
        CO_=cr(X([(592,1052),(548,1022),(484,994),(436,990),(414,1030),(434,1090),(490,1142),(544,1100)]),True,6);m=masc(CO_);H=gonfia(m,20,400);H,p=tela(H,m,8340+v,('#e6e0d8','#9c94a0','#30263c'));p=fondi(p,('#b89a74','#74583c','#2a1c1c'),np.clip(.5*sm(.3,1.3,rm_(26,8343+v)),0,.5));C=scur(rendi(H,m,p,base=.34,forza=.6,seme=8344,lampo=.8,l=170,L=gir([UG])[0]),.6*sm(1070,1000,YY),.8);s+=posa(C,m,5.6,8345,(4*v,10,9,.6))+ottavio.cuci(X([(584,1064),(540,1092),(491,1130),(446,1084),(426,1030)]),12,5,8346,'#7c7284',1.7)
    return s
PEZZI=dict(giacca=giacca,strappi=strappi,colletto=colletto,orecchio_s=lambda:gira(orecchio(0)),orecchio_d=lambda:gira(orecchio(1)),corpo=lambda:gira(corpo()),uomo_segni=lambda:gira(grande(uomo_segni())),uomo_occhi=lambda:gira(grande(uomo_occhi())),occhiali=lambda:gira(grande(occhiali())),ugola=lambda:gira(ugola()),alone=lambda:gira(alone()),denti=lambda:gira(denti()),gengive=lambda:gira(gengive()),labbra=lambda:gira(labbra()),testa=lambda:gira(testa()),naso=lambda:gira(naso()),occhi_lupo=lambda:gira(occhi_lupo()),baffi=lambda:gira(baffi()),lingua=lingua)
def fai(k):
    import pezzi;j=list(PEZZI).index(k);pezzi.nid[0]=7200000+j*3000;random.seed(1700+j);Q.seed(1750+j);return PEZZI[k]()
if __name__=='__main__':   # senza nomi li rifa' tutti; coi nomi rifa' quelli e tiene gli altri da plenilunio.pk
    from multiprocessing import Pool
    import pickle,os
    F=sorted(sys.argv[1:] or list(PEZZI),key=lambda k:k not in('testa','corpo','giacca'));C=pickle.load(open('plenilunio.pk','rb')) if sys.argv[1:] and os.path.exists('plenilunio.pk') else {};F+=[k for k in PEZZI if k not in C and k not in F];C={k:v for k,v in C.items() if k in PEZZI}
    with Pool(4) as p:C.update(zip(F,p.map(fai,F,chunksize=1)))
    pickle.dump(C,open('plenilunio.pk','wb'));a,b=C['corpo'].split('<!--mento-->');D={**C,'corpo':a+'</g>','lingua':C['lingua']+gira(b[:-4])};salva('strati/plenilunio.svg',1200,1200,''.join(D[k] for k in PEZZI))   # il mento passa sopra la lingua
