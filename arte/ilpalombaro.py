# Il Palombaro (il personaggio, non il fungo): trent'anni fa gli hanno tagliato la corda. Non e' annegato: gli sono cresciute le branchie.
# Per questo non si toglie il casco: dentro c'e' la sua acqua, con le lenticchie, le alghe, un pesce e una sanguisuga. Fuori non respira piu'
import sys
from capelvenere import *
from resina import *
from resina import _n
from zanzara import rendi,china,palz
def vol(H,m,p,**k):return H,p,k   # volume da dipingere: lo fa posa, solo nella finestra che serve
def posa(C,m,w=7,seme=1,omb=(8,14,10,.6),off=(0,0)):   # ombra, contorno e colore; off = dove sta la finestra, se il pezzo e' gia' ritagliato
    ys,xs=np.where(m>.003);g=64;a,b,c,d=max(0,ys.min()-g),min(m.shape[0],ys.max()+g),max(0,xs.min()-g),min(m.shape[1],xs.max()+g);f=np.s_[a:b,c:d];M=m[f];t=lambda v:v[f] if isinstance(v,np.ndarray) and v.shape[:2]==m.shape else v
    if isinstance(C,tuple):H,p,k=C;H=t(H);p=p(H,M) if callable(p) else [t(v) for v in p];C=rendi(H,M,p,**{q:t(v) for q,v in k.items()})
    else:C=C[f]
    ne=np.zeros(M.shape+(3,),np.float32);s=''
    if omb:dx,dy,sf_,op=omb;s+=immagine(ne+esa('#0c0514'),np.pad(sfoca(M,sf_),((dy,0),(dx,0)),mode='edge')[:M.shape[0],:M.shape[1]]*op)
    z=sfoca(M,w*.8);z=z+.35*(np.pad(z,((2,0),(2,0)),mode='edge')[:M.shape[0],:M.shape[1]]-z);s+=immagine(ne+esa(INK),np.clip((z-np.clip(.13+.04*rumore(M.shape,26,seme),.05,.25))*9,0,1))+immagine(C,M,1);return f'<g transform="translate({c+off[0]} {a+off[1]})">{s}</g>'
random.seed(1212)
DR=('#c9cdac','#737c68','#161a2a');LV=('#93849c','#483c5a','#130f24');GU=('#c08a7c','#74424a','#24101f');BR_=('#ee7a72','#9a1c34','#22060f')   # pelle d'annegato, livido, carne, branchie
BZ=('#c4a878','#58443a','#120b12');VR=('#8fb8a0','#3f6860','#101c24');TE=('#c0a672','#665038','#1c1118');GM=('#6a6472','#25212c','#08070c');OTT=('#ecc67c','#8a6030','#22121a')   # bronzo nero, verderame, tela cerata, gomma, ottone
CX,CY,RD=600.,432.,340.;XD,YD=(XX-CX)/RD,(YY-CY)/RD;RR=np.hypot(XD,YD);BOL=np.clip((1-RR)*RD+.5,0,1)*(YY<770)
CLIP=f'<clipPath id="bolla"><circle cx="{CX}" cy="{CY}" r="{RD-1}"/></clipPath>'
dentro=lambda s,g=0:f'<g clip-path="url(#bolla)">'+(f'<g transform="rotate({g} 600 480)">{s}</g>' if g else s)+'</g>'
INC=-4   # la testa pende un po'
# ═══ L'ACQUA
def acqua():
    k=(XX-330)*.80-(YY-60)*.60;ra=(.5+.5*np.sin(k/31.+rm_(120,11)*1.2))*(.5+.5*np.sin(k/73.+1.));l=.44-.34*RR**2.4+.24*np.exp(-((XX-450)/210)**2-((YY-250)/210)**2)-.20*sm(560,770,YY)+.035*rm_(60,12)+.16*ra*sm(620,180,YY)*sm(.98,.6,RR)
    C=rampa(('#b4d890','#356652','#08161c'),np.clip(l,0,1));s=CLIP+immagine(C,BOL);R=random.Random(4);p=''
    for _ in range(170):   # il pulviscolo della palude
        x,y=CX+R.uniform(-.93,.93)*RD,CY+R.uniform(-.7,.93)*RD;q=R.uniform(.6,2.);p+=f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{q:.1f}" fill="{R.choice(("#d8e8a8","#a8c890","#5a7a50"))}" opacity="{R.uniform(.2,.6):.2f}"/>'
    s+=''.join(brush([(CX+a*RD*math.cos(math.radians(f)),CY-RD*math.sin(math.radians(f))) for f in(66,30,0,-30,-60)],15,.1,.1,'#0a1a1e',.42) for a in(-.46,.46))   # la gabbia, dietro
    return s+dentro(p)
class Crine(Chioma):   # ciocche che stanno nell'acqua: capelli e alghe
    def __init__(s,pal,dove=1):super().__init__();s.pal=pal;s.dove=dove
    def dipingi(s,seme,w=5.,scuro=0.,omb=(5,9,8,.45),giu=.9):
        s.M=s.M*BOL;s.MP=s.MP*BOL;A,B,S_,L_,D=s.pal;H,M=np.where(s.M>.4,s.H,0),np.clip(sfoca(s.M,.6)*1.5-.20,0,1);H=np.where(H<-900,0,H);H=np.where(s.M>.4,sfoca(riempi(H,s.M,3),.8),0);s.F,s.G,s.K,s.Lu,s.Bu,s.To=(sfoca(q,.8) for q in(s.F,s.G,s.K,s.Lu,s.Bu,s.To));Hr=riempi(H,s.M,3);cav=np.clip((sfoca(Hr,10)-H)/24,0,1)
        p=fondi(A,B,np.clip(.28-.12*s.G-.08*s.F+.26*s.To+.72*cav+s.Bu+.10*rm_(40,518),0,1));p=fondi(p,S_,np.clip(.30*sm(.1,1.2,rm_(46,519))+.25*s.K,0,1));p=fondi(p,L_,np.clip(s.Lu*(.62+.34*s.F+.18*s.G),0,1));ch=np.clip(sm(.55,1.40,-s.F)*.40+sm(.95,1.75,-s.G)*.70,0,1);p=fondi(p,D,ch);p=fondi(p,L_,np.clip(s.Ch*.70*(1-.6*cav),0,1));p=fondi(p,D,np.clip(s.Sc*.85,0,1));p=fondi(p,('#0a0c14',)*3,s.orli()*giu)
        return pezzo(H,M,p,seme,w,omb,s.dove,q=2,fino=.7,base=.38,forza=.58,bagno=.16,luc=22,viola=.22,cavo=.05,scuro=.24*cav+scuro)+s.fini
ALG=(('#b0c474','#4c6c3c','#0e1a1a'),('#6a8a50','#28402e','#081014'),('#c8a860','#6a5430','#1a1418'),('#eaf4b4','#9ab868','#2c4430'),('#2a4430','#12221c','#050a0c'))
CAP=(('#b2ba9e','#505c50','#0f141c'),('#626e60','#242e2e','#070a12'),('#c8c2a0','#7a725a','#1c1a20'),('#f2f8e0','#adbb9a','#38463e'),('#2c3634','#10181a','#04060a'))
def alghe():   # nastri che salgono dal fondo della bolla, dietro la testa
    C=Crine(ALG);R=random.Random(21)
    for i,(x,h,d) in enumerate(((410,200,-34),(440,300,-70),(462,170,-10),(496,120,8),(796,210,40),(764,320,78),(742,180,16),(706,120,-6),(428,130,-62),(786,140,64))):
        P=[(x+d*(k/5)**1.6+13*math.sin(k*1.5+i*2.1)*(k/5)**.6,752-h*k/5) for k in range(6)];C.metti(Riga(P,[9,17,19,16,11,1.5],.34),lambda t,i=i:(i%4)*3,700+i,luce=((R.uniform(.3,.6),.16,.8),),cupo=.10+.05*(i%3),fg=(1.6,5.))
    return C.dipingi(702,4.6,scuro=.10)
# ═══ I CAPELLI: fini, radi, mossi tutti dalla stessa corrente. Ogni ciocca e' fatta di capelli veri, dalla radice alla punta
LIN_=lambda a:float(np.interp(abs(a),[0,.25,.5,.75,.9,1.],[306,309,322,352,392,428]))   # l'attaccatura
def cade(x,y):   # restano sotto il pelo dell'acqua e dentro il vetro
    if y<240:y=240-40*(1-math.exp(-(240-y)/60))
    r_=math.hypot(x-CX,y-CY)/RD
    if r_>.86:k=(.86+.09*(1-math.exp(-(r_-.86)/.09)))/r_;x,y=CX+(x-CX)*k,CY+(y-CY)*k
    return x,y
def guida(a,L_,su=0.,fase=0.):   # il cammino della ciocca: sale, si apre, ondeggia
    x,y=600+a*150,LIN_(a)-su;P=[(x,y)];v=math.tanh((a+.06)*5);n=14
    for i in range(1,n+1):q=i/n;g=math.radians(-90+a*50+v*(10+34*(1-abs(a)))*q**1.3+(15+15*q)*math.sin(4.6*q+a*2.4+.9+fase));x+=math.cos(g)*L_/n;y+=math.sin(g)*L_/n;P.append((x,y))
    return P
def ciocca(R,a,L_,su,W,n,toni,fase=0.,corpo=.8,capo_=0.,lw=1.45):   # corpo scuro, capelli in luce da un lato, filo d'inchiostro dall'altro, qualche capello che scappa
    G=guida(a,L_,su,fase);Q=np.array(cr(G,False,5),np.float32);T=np.gradient(Q,axis=0);T/=np.maximum(np.hypot(*T.T),1e-6)[:,None];NO=np.stack([-T[:,1],T[:,0]],1);t=np.linspace(0,1,len(Q));B=W*np.interp(t,[0,.12,.40,.70,.90,1.],[.80,1.,.92,.60,.24,.05]);pt=lambda o,l,dv=0.,on=0.,f=0.:[cade(*(Q[k]+NO[k]*(o*B[k]+dv*t[k]**2.4+on*math.sin(t[k]*7+f)*t[k]))) for k in np.unique(np.linspace(0,(len(Q)-1)*l,11).astype(int))]
    s='';sx=pt(-1,1.);dx=pt(1,1.);d_='M'+'L'.join(f'{x:.1f} {y:.1f}' for x,y in sx+dx[::-1])+'Z';s+=f'<path d="{d_}" fill="#070c12" opacity="{corpo*.55:.2f}" transform="translate(3.5 5)" filter="url(#q1)"/><path d="{d_}" fill="{toni[0]}" opacity="{corpo}"/>'
    O=sorted((R.uniform(-1.04,1.04) for _ in range(n)),key=lambda o:R.random());lato=-1 if a<.55 else -.4
    for o in O:
        l=1-.5*(o*(-lato)+1)*.5-.16+R.uniform(-.20,.20);k=min(len(toni)-1,max(1,int(1+l*(len(toni)-1))));s+=brush(pt(o,R.uniform(.62,1.),R.uniform(-5,5)*W/12,R.uniform(-1.4,1.4),R.uniform(0,6.3)),lw*R.uniform(.7,1.25),R.uniform(.05,.25),.75,toni[k],R.uniform(.70,.95),j=.03,mn=.12)
    for _ in range(max(3,n//6)):   # la luce, a meta' ciocca
        o=lato*R.uniform(.05,.85);k0,k1=R.uniform(.12,.30),R.uniform(.46,.66);P=[cade(*(Q[k]+NO[k]*o*B[k])) for k in np.unique(np.linspace((len(Q)-1)*k0,(len(Q)-1)*k1,7).astype(int))];s+=brush(P,lw*1.15,.5,.5,'#eef6d2',R.uniform(.45,.8),j=.03,mn=.05)
    s+=brush(pt(-lato*1.02,1.),2.5,.35,.6,'#070b10',.85,j=.10,mn=.04)
    if capo_:s+=''.join(brush(pt(R.uniform(-1.2,1.2),R.uniform(.9,1.),R.choice((-1,1))*R.uniform(8,30),R.uniform(1,4),R.uniform(0,6.3)),1.15,.2,.8,R.choice(toni[2:]),.75,j=.03,mn=.1) for _ in range(int(capo_)))
    return s
TOD=('#0c1518','#18262a','#26383a','#36494a','#4a5e5a');TOA=('#15201f','#34443f','#5a6c60','#83967f','#a9b999','#cbd6b4');TOB=('#101a1b','#263531','#3f5049','#5f7164','#82937e','#a3b294')
def capelli_d():   # dietro la testa: lunghi e quasi spenti
    R=random.Random(31);return f'<g opacity=".96">'+''.join(ciocca(R,a+R.uniform(-.02,.02),R.uniform(.75,1.15)*(110+120*abs(a)),44*(1-a*a),R.uniform(11,17),26,TOD,.35,.72) for a in sorted((-1.02+2.04*i/20 for i in range(21)),key=lambda a:-abs(a)))+'</g>'
def capelli_a():
    R=random.Random(32);sk=masc(cr([(600+a*(150+3*abs(a)),LIN_(a)-9+5*math.sin(a*19)+3*math.sin(a*41+1)) for a in np.linspace(-1,1,41)]+[(752,350),(724,296),(670,262),(600,252),(530,262),(476,296),(448,350)],True,6));f=sfoca(sk,12)*np.clip(.80+.14*rm_(3,741),0,1);s=immagine(rampa(('#56685c','#22302f','#0a1216'),np.clip(.34+.10*rm_(3,742)+.12*rm_(14,743)-.0016*(YY-300),0,1)),np.clip(f*1.15-.16,0,.92))   # la cute, sotto
    for g,(su,n0,W0) in enumerate(((40,11,15),(22,14,14),(5,16,12.5))):   # tre file, dalla nuca alla fronte
        A=[-1.+2.*(i+.5*(g%2))/(n0-1+.5*(g%2)) for i in range(n0)]
        for a in sorted(A,key=lambda a:-abs(a+.08)):s+=ciocca(R,a+R.uniform(-.035,.035),R.uniform(.62,1.28)*(88+112*abs(a)+4*g),su*(1-.55*a*a)+R.uniform(-9,9),W0*R.uniform(.62,1.15),34,TOA if R.random()<.62 else TOB,R.uniform(-.34,.34),.80,4)
    for _ in range(330):   # l'attaccatura: capelli lunghi e radi che nascono dalla pelle, uno a uno
        a=R.uniform(-1.02,1.02);G=guida(a,R.uniform(.5,1.2)*(100+70*abs(a)),R.uniform(-17,10),R.uniform(-.4,.4));P=[cade(*p) for p in G];c=R.choice(TOA[2:]);s+=brush([(x+1.1,y+1.6) for x,y in P[:9]],1.5,.3,.7,'#0a1216',.38,j=.03,mn=.05)+brush(P,R.uniform(.9,1.5),.30,.8,c,R.uniform(.6,.95),j=.03,mn=.05)
    for _ in range(34):   # qualcuno se ne va per conto suo, fino al pelo dell'acqua
        a=R.uniform(-1,1);P=[cade(*p) for p in guida(a,R.uniform(.9,1.3)*(130+120*abs(a)),20,R.uniform(-.9,.9))];s+=brush(P,1.05,.2,.8,R.choice(TOA[3:]),.6,j=.03,mn=.08)
    return dentro(s,INC)
# ═══ LA TESTA: larga, gonfia d'acqua. Le branchie gli sono nate dove c'erano le orecchie, e sono pelle sua
TESTA=[(600,262),(672,270),(726,302),(752,360),(757,428),(750,482),(761,536),(751,594),(722,638),(682,666),(640,678),(600,682),(560,678),(518,666),(478,638),(449,594),(439,536),(450,482),(443,428),(448,360),(474,302),(528,270)]
OC=[(528,474,55,5,-1),(672,474,55,-5,1)];AP=(.62,.50)
BOC=[(533,629),(553,617),(577,610),(600,614),(623,610),(647,617),(667,630)]
BRA=[[(462,462),(420,436),(380,400),(354,350),(348,298)],[(454,516),(404,510),(356,484),(322,438)],[(458,572),(410,586),(362,580),(320,552)],[(738,462),(782,440),(820,402),(842,348),(844,300)],[(746,516),(796,512),(842,488),(872,444)],[(742,572),(788,588),(836,584),(876,560)]]
RU=[([(488,368),(540,358),(600,364),(660,356),(714,368)],6,8,6),([(500,340),(552,332),(604,336),(652,330),(700,340)],5,6,5),([(512,394),(560,386),(600,392),(644,386),(690,394)],5,6,5),([(584,408),(589,428),(583,448)],6,11,5),([(618,406),(612,428),(619,446)],6,11,-5),([(557,567),(535,584),(520,610),(516,634)],9,16,10),([(643,567),(665,584),(680,610),(684,634)],9,16,-10),([(520,640),(524,652),(534,660)],6,8,4),([(728,560),(722,590),(706,618)],10,9,7),([(566,657),(600,651),(634,657)],6,9,-5),([(466,492),(478,504),(480,520)],4,5,0),([(734,492),(722,504),(720,520)],4,5,0)]
def w_br(t):return 15+17*math.exp(-(t/.16)**2)-9*t+1.4*abs(math.cos(t*math.pi*9))**6
def scolpita():
    mt=masc(cr(TESTA,True));H=gonfia(mt,150);b=lambda *a,**q:bozza(H,*a,**q)
    b(600,324,112,54,14);b(526,424,64,17,21,-7);b(674,424,64,17,21,7);b(528,472,66,42,-28);b(672,472,66,42,-28);b(528,482,52,32,21);b(672,482,52,32,21);b(526,506,46,13,9);b(674,506,46,13,9)   # arcate, orbite, palpebre gonfie, borse
    b(602,452,19,46,20);b(606,494,22,36,26);b(601,528,27,34,22);b(599,556,33,25,34,e=2.4)
    for l in(-1,1):b(600+l*36,564,18,17,25,-18*l);b(600+l*17,581,11,6,-19,-14*l)
    b(494,540,48,34,26,-16);b(706,540,48,34,26,16);b(484,610,36,42,26);b(716,610,36,42,26);b(600,596,48,14,10);b(600,656,50,22,24);b(600,660,6,15,-9)   # zigomi, guance che cascano, mento con la fossetta
    for q in RU:solco(H,*q,a=.35,b=.45)
    solco(H,BOC,5.,18,0,.16,.16);b(570,602,28,8,9);b(630,602,28,8,9);b(600,630,48,11,18);b(600,644,34,6,-8)
    for o in OC:
        for P,w,h,l in(([(-1.16,.10),(-.70,-.56),(-.02,-.84),(.66,-.66),(1.26,-.10)],6,13,9*o[4]),([(-1.02,.40),(-.56,.76),(.06,.90),(.72,.72),(1.16,.28)],5,11,-8*o[4]),([(-.80,.86),(-.2,1.18),(.36,1.18),(.92,.86)],6,9,-6*o[4]),([(-.60,-1.0),(-.02,-1.18),(.62,-1.02)],5,6,5*o[4])):solco(H,occhio_q(o,P),w,h,l,.4,.4)
    M=mt.copy();br=np.zeros((N,N),np.float32);tb=br.copy()
    for P in BRA:h,m,t,u=tubo_h(P,w_br,1.,18);kk=4+24*(1-sm(.06,.30,t));h=np.where(m>0,h+16*(1-sm(0,.5,t))+4,-1e3);H=np.where(m>0,somma(H,h-kk*.25,kk),H);M=np.maximum(M,m);v=m>0;br=np.maximum(br,m);tb=np.where(v&((mt<.5)|(tb<t)),t,tb)
    H=np.where(M>.02,np.maximum(H,-4),0);w_=np.clip(sum(np.exp(-(((XX-P[0][0])/40)**2+((YY-P[0][1])/38)**2)**2) for P in BRA),0,1);H=H*(1-w_)+sfoca(H*M,4)/np.maximum(sfoca(M,4),.05)*w_;return H,M,mt,br,tb
def branchie(quali,seme):   # filamenti: ciuffi morbidi che l'acqua tira in su
    R=random.Random(seme);gi=su=''
    for P in quali:
        Q=cr(P,False,20);n=54
        for k in range(n):
            t=.17+.82*k/(n-1)+R.uniform(-.006,.006);x,y=at(Q,min(.995,t));x1,y1=at(Q,min(.985,t)-.015);g0=math.atan2(y-y1,x-x1);L=(52*math.sin(math.pi*min(1,.10+.84*t))**.55+5)*R.uniform(.70,1.12)
            for q in(-1,1):
                if R.random()<.06:continue
                a=g0+q*(1.12-.45*t)+R.uniform(-.16,.16);c=R.uniform(.25,.60)*(-q);l=L;ex,ey=x+math.cos(a+c)*l,y+math.sin(a+c)*l-9;F=[(x,y),(x+math.cos(a)*l*.45,y+math.sin(a)*l*.45),(ex,ey)];co=R.choice((('#5c0e22','#a82c40'),('#7c1830','#c8485a'),('#8c1e36','#e8747a'),('#4a0a1c','#8c2238')))
                gi+=brush([(u+1.2,v+2) for u,v in F],5.,.05,.9,'#0c0510',.75,mn=.04);su+=brush(F,3.6,.05,.9,co[0],mn=.04)+brush([(u-.7,v-.7) for u,v in F],1.3,.1,.8,co[1],.9,mn=.04)
    return gi+su
def fessure():   # le branchie si aprono anche sul collo
    o='';R=random.Random(17)
    for l in(-1,1):
        for k in range(3):
            y=694+k*20;x=lambda v:600+l*v;P=[(x(80-2*k),y+7),(x(66),y-3),(x(48),y-5),(x(30+3*k),y+1),(x(48),y+5),(x(66),y+7)];m=masc(cr(P,True,8));h=-6*sfoca(m,2)+rm_(3,1300+k)*.4;o+=posa(vol(h,m,('#ff7a80','#b42242','#2a0814'),base=.34,forza=.5,bagno=.7,luc=16,seme=1301+k,bo=.7),m,3.2,1304+k,None)
            for i in range(9):v=74-4.6*i;o+=brush([(x(v),y+3-3*math.sin(i/8*3)),(x(v-2),y+5+R.uniform(0,2))],1.3,.2,.7,'#ff9c94',.85,mn=.05)
            o+=brush([(x(84-2*k),y+4),(x(66),y-7),(x(46),y-9),(x(26+3*k),y-1)],2.2,.4,.5,'#c8d0b0',.45,mn=.05)
    return o
def testa_p():
    H0,M,mt,br,tb=scolpita();n=rm_(26,871)+.6*rm_(10,872);g3,i3=squame(10,878,1,.62,1.1);g4,_=squame(5.,879,1,1,.4);pu=1-br*sm(.05,.2,tb);H=H0+(sfoca(g3,.9)-1)*1.5*pu+(sfoca(g4,.8)-1)*.6+rm_(4,880)*.35   # pelle cotta dall'acqua
    V=np.zeros((N,N),np.float32)
    for P,w in(([(466,476),(486,440),(480,404),(498,372),(494,338)],4.2),([(480,404),(462,380),(466,350)],2.8),([(498,372),(526,352),(538,322)],2.6),([(734,476),(716,440),(722,400),(704,366),(712,330)],4.2),([(722,400),(738,374),(734,344)],2.8),([(704,366),(676,346),(668,318)],2.6),([(462,530),(490,534),(512,526)],3.),([(738,530),(712,536),(690,528)],3.),([(470,590),(494,584),(510,592)],2.6),([(730,592),(706,584),(692,592)],2.6),([(560,300),(576,326),(570,352)],2.4)):s_,d,t,z=lin(P,18);V[s_]=np.maximum(V[s_],np.exp(-(d/(w*(1-.62*t)))**2)*(1-.5*t));H[s_]+=2.4*np.exp(-(d/(w*1.4))**2)*(1-.5*t)
    p=fondi(DR,LV,np.clip(.12+.20*n+.60*sum(np.exp(-(((XX-x)/66)**2+((YY-y)/40)**2)**2) for x,y in((526,480),(674,480)))+.25*qq(600,650,60,24),0,.85));p=fondi(p,('#a8b886','#58684a','#121a1e'),np.clip(.55*sm(.3,1.3,rm_(34,884)),0,.6));p=fondi(p,GU,np.clip(.55*qq(600,556,44,26)+.38*qq(490,548,40,26)+.38*qq(710,548,40,26),0,.55))
    p=fondi(p,('#7c6ea0','#3a2c5e','#100c22'),np.clip(V*.62,0,.7));lb=masc(cr([(535,628),(555,614),(578,603),(590,602),(600,607),(610,602),(622,603),(645,614),(665,629),(643,638),(619,643),(600,645),(581,643),(557,638)],True));p=fondi(p,('#a08098','#54365a','#160c20'),sfoca(lb,2)*.80)
    ra=br*sm(.03,.34,tb+rm_(12,885)*.03);p=fondi(p,BR_,ra);p=fondi(p,GU,np.clip(sum(np.exp(-(((XX-P[0][0])/26)**2+((YY-P[0][1])/24)**2)) for P in BRA)*.55*(1-ra),0,.6))
    cav=np.clip(sfoca(H0,7)-H0,0,30);C=rendi(H,M,p,base=.36,forza=.58,bagno=.24+.4*ra,luc=26,scuro=cav*.012+.12*sm(600,700,YY)*mt,seme=886,viola=.20,verde=.22);C=china(C,H0,M*(1-br*sm(.05,.2,tb)))
    nk=masc(cr([(508,620),(514,690),(494,760),(486,800),(714,800),(706,760),(686,690),(692,620)],True));Hn=gonfia(nk,70,900)
    for l in(-1,1):solco(Hn,[(600+l*62,660),(600+l*46,720),(600+l*22,790)],10,-12,0,.2,.2);solco(Hn,[(600+l*88,700),(600+l*70,716),(600+l*44,722)],5,9,5*l,.3,.4);solco(Hn,[(600+l*90,722),(600+l*72,740),(600+l*48,746)],5,9,5*l,.3,.4)
    Hn+=(sfoca(g3,.9)-1)*1.2;s=posa(vol(Hn,nk,fondi(DR,LV,.45+.2*n),base=.36,forza=.56,bagno=.25,seme=887,viola=.2,verde=.2),nk,5,888,None)+tinta_('#0a1018',np.clip(sfoca(np.pad(mt,((26,0),(6,0)),mode='edge')[:N,:N],9)*.8,0,.62)*nk)+fessure()
    s+=ombra(mt,6,12,12,.5)+contorno(np.maximum(mt,br),5.4,889)
    a_=br*sm(.10,.16,tb)*(mt<.6);s+=branchie(BRA,41)+contorno(a_,3.,890)+immagine(C,np.maximum(mt,br),1)
    for P in BRA:s+=''.join(brush([(x-2,y-2) for x,y in [at(cr(P,False,20),q) for q in(.3+.12*k,.35+.12*k,.40+.12*k)]],2.2,.3,.5,'#ffb0a4',.55) for k in range(5))
    s+=''.join(occhio_p(i) for i in(0,1))
    for (P_,*_x),w in zip(RU,(2.8,2.2,2.2,3.4,3.4,3.7,3.7,2.2,2.,3.,2.,2.)):s+=brush(P_,w,.45,.5,j=.12,mn=.02)
    s+=brush(BOC,6.2,.18,.18,j=.10,mn=.02)+brush([(BOC[0][0]+2,BOC[0][1]-1),(527,637),(527,646)],3,.2,.7,mn=.02)+brush([(BOC[-1][0]-2,BOC[-1][1]-1),(673,638),(673,647)],3,.2,.7,mn=.02);R=random.Random(9)
    for k in range(22):x=546+k*5.2;y=float(np.interp(x,[q[0] for q in BOC],[q[1] for q in BOC]));s+=brush([(x,y+3),(x+(x-600)*.02,y+R.uniform(10,20))],1.2,.2,.8,'#1c1026',.55,mn=.03)+(brush([(x,y-3),(x+(x-600)*.03,y-R.uniform(5,9))],1.1,.2,.8,'#1c1026',.5,mn=.03) if k%2 else '')
    for l in(-1,1):s+=shape([(600+l*x,y) for x,y in((8,583),(12,577),(20,575),(27,579),(24,585),(15,587))],'#0a0810')+brush([(600+l*x,y) for x,y in((46,550),(54,564),(50,580),(38,586))],3.8,.4,.4,mn=.02)+brush([(600+l*x,y) for x,y in((14,574),(21,572),(29,576))],1.6,.4,.4,'#c8bca0',.5)
    s+=brush([(588,590),(600,594),(612,590)],2.4,.5,.5,mn=.02)
    for l,x0 in((-1,528),(1,672)):   # sopracciglia: nascono sull'arcata, vanno in fuori e la corrente le alza
        for k in range(116):
            a=R.uniform(-1,1);b=a*l;x=x0+a*60;y=425+7*b+10*a*a+R.gauss(0,4.2);u_=.30*math.sin(a*11+l);g=math.radians(-90+l*(24+46*(b+1)/2))+u_+R.uniform(-.22,.22);q=R.choice((R.uniform(9,18),R.uniform(16,30),R.uniform(24,40)))*(1-.25*abs(a));c=-l*(.60+.35*math.sin(a*5))-u_+R.uniform(-.25,.25);F=[(x,y)]
            for h in range(5):F.append((F[-1][0]+math.cos(g+c*h/4)*q/5,F[-1][1]+math.sin(g+c*h/4)*q/5))
            s+=brush([(u+.9,v+1.4) for u,v in F],1.9,.15,.8,'#0a0f12',.42,j=.03,mn=.05)+brush(F,R.uniform(1.1,1.75),.18,.8,R.choice(('#1a2424','#2c3a36','#54655a','#8c9c84','#c2ceae')),.95,j=.03,mn=.06)
    # una sanguisuga: ormai e' di casa
    h,m,t,u=tubo_h([(462,540),(455,556),(459,574),(472,586),(481,600),(478,617)],lambda t:float(np.interp(t,[0,.05,.12,.30,.55,.80,.93,1.],[7,10,8,13,17.5,14,10,12])),.95,14);s+=ombra(m,4,6,4,.7)+contorno(m,2.6,891)+immagine(rendi(h*(m>0)+.8*np.cos(t*88),m,fondi(('#7a6a4c','#2e2620','#0a0610'),('#c8703c','#6a2c1c','#1c0a10'),np.exp(-((np.abs(u)-.52)/.13)**2)*.8),base=.36,forza=.62,bagno=1.,luc=16,seme=892),m,1)
    return dentro(s,INC)
def occhio_p(i):   # uno guarda, l'altro ha la cataratta
    o=OC[i];x,y,a,r_,e=o;su,gi=palz(o,AP[i]);E=masc(cr(su)+cr(gi));ix,iy=x+(3,-2)[i],y+7;ir=25.;sx,sy=x,y+6;rs=62.;u,v=(XX-sx)/rs,(YY-sy)/rs;nz=np.sqrt(np.clip(1-u*u-v*v,.05,1));l=np.clip(u*LU[0]+v*LU[1]+nz*LU[2],0,1);Yp=np.interp(XX,*zip(*sorted(cr(su))));Yg=np.interp(XX,*zip(*sorted(cr(gi))))
    B=rampa(fondi(('#dfe2c0','#97997c','#22222c'),('#b0786c','#6a3440','#1c0c18'),np.clip(sm(.50,1.05,np.abs(XX-x)/a)*.8+.35*rm_(8,911+i),0,1)),.10+.72*l);ven=np.clip(1-np.abs(rm_(9,921+i))*11,0,1)*sm(.38,.85,np.abs(XX-x)/a);B=B*(1-.55*ven[...,None])+esa('#7a1c28')*(.55*ven)[...,None]
    t=np.hypot(XX-ix,YY-iy)/ir;an=np.arctan2(YY-iy,XX-ix);R=random.Random(i+60);f=0
    for q in(5,9,15,24,38):f=f+np.sin(an*q+R.uniform(0,6.28)+R.uniform(-1.4,1.4)*t*2.2)/(q**.32)
    f=np.clip(.5+f*.25,0,1);X=[0,.40,.56,.74,.92,1.02];W=np.array([esa(c) for c in(('#e8f0b0','#b8d08c','#7ca886','#3c6c68','#122a34','#060e16') if i==0 else ('#e6ead8','#ccd4c4','#a8b4ac','#76848a','#3a4452','#141a26'))]);I=np.stack([np.interp(t+(.5-f)*.22,X,W[:,j]) for j in range(3)],-1).astype(np.float32)*(.60+.56*f if i==0 else .80+.24*f)[...,None]*(1+.5*np.clip(v*1.6+u*.6+.1,-.5,.7))[...,None];mi=sm(1.045,.965,t)[...,None];B=B*(1-.55*sm(1.35,1.,t)[...,None])*(1-mi)+I*mi
    d=np.hypot((XX-ix)/9.4,(YY-iy)/9.4);pu=sm(1.12,.84,d)*(1 if i==0 else .42);bo=np.clip(sm(1.7,1.1,d)-sm(1.12,.84,d),0,1);B=B*(1-.35*bo[...,None])+esa('#f0ffc0' if i==0 else '#f4f6ee')*(.35*bo)[...,None];B=B*(1-pu[...,None])+esa('#05070c' if i==0 else '#4a5560')*pu[...,None]
    if i:B=B*(1-.35*(sm(.9,.2,t)*np.clip(.6+.3*rm_(6,951),0,1))[...,None])+esa('#eef2ea')*(.35*sm(.9,.2,t)*np.clip(.6+.3*rm_(6,951),0,1))[...,None]
    om=np.exp(-np.maximum(0,YY-Yp-2)/11.)*.84;B=B*(1-om[...,None])+esa('#0c0a14')*(om*.8)[...,None];B=B*(1-.4*np.exp(-np.maximum(0,Yg-YY)/5.))[...,None];he=sm(1.2,.6,((XX-ix+9)/5.2)**2+((YY-iy+7)/4)**2);B=1-(1-B)*(1-he[...,None]*(.95 if i==0 else .6));bg=np.exp(-((Yg-YY-3)/1.5)**2)*np.clip(.5+rm_(7,941+i),0,1)*sm(.95,.6,np.abs(XX-x)/a);B=1-(1-B)*(1-bg[...,None]*.5*np.array([.9,1,.8],np.float32))
    s=tinta_('#120c18',np.clip(sfoca(E,4)*1.4,0,.7)*(1-E))+immagine(np.clip(B,0,1),E)+brush([(p[0],p[1]+3.5) for p in gi],5,.3,.3,'#a86a6a',.75)+brush(gi,3.,.3,.3,'#160a14')+brush([(p[0],p[1]-1.5) for p in su],7.4,.2,.14,'#0a0810',j=.03,mn=.03)
    for P,w in(([(-1.16,.10),(-.70,-.56),(-.02,-.84),(.66,-.66),(1.26,-.10)],4.),([(-1.02,.40),(-.56,.76),(.06,.90),(.72,.72),(1.16,.28)],3.4),([(-.80,.86),(-.2,1.18),(.36,1.18),(.92,.86)],2.8),([(-.60,-1.0),(-.02,-1.18),(.62,-1.02)],2.)):s+=brush(occhio_q(o,P),w,.42,.42,j=.10,mn=.02)
    for Q,n,L,sg in((cr(su,False,20),13,9,-1),(cr(gi[::-1],False,20),8,6,1)):
        for k in range(n):t=.12+.8*(k+R.uniform(-.3,.3))/n;px,py=at(Q,t);l_=L*R.uniform(.6,1.2);g=sg*math.pi/2+R.uniform(-.4,.4)+e*(t-.5)*.8*(-sg);s+=brush([(px,py),(px+math.cos(g)*l_*.5,py+math.sin(g)*l_*.5),(px+math.cos(g+.3)*l_,py+math.sin(g+.3)*l_)],1.7,.05,.9,'#0a0810',.9,mn=.04)
    return s
# ═══ UN PESCE, che gli sta vicino all'occhio e aspetta
def pesce():
    P=[(752,338),(774,332),(802,330),(832,334),(856,342)];h,m,t,u=tubo_h(P,lambda t:float(np.interp(t,[0,.06,.18,.36,.6,.85,1.],[6,18,32,36,24,10,9])),.7,18);H=h*(m>0);g1,i1=squame(5.2,961,1.2,1,.2);H=H+(sfoca(g1,.7)-1)*2.4*sm(.24,.30,t)-4*np.exp(-((t-.25+.05*u*u)/.012)**2)-3*np.exp(-(((XX-757)/9)**2+((YY-344)/1.6)**2))
    p=fondi(('#d4d8c0','#76808a','#181c30'),('#a8906a','#4c3c3c','#120c18'),np.clip(sm(.1,-.7,u)*.8+.34*(i1-.4)*sm(.24,.30,t),0,.85));p=fondi(p,('#c86a5c','#742a34','#1c0a14'),np.exp(-((t-.23)/.03)**2)*.7);C=rendi(H,m,p,base=.36,forza=.6,bagno=.7,luc=22,seme=962,viola=.25);s='';R=random.Random(6)
    def pinna(A,B,n,L,g0,g1_):
        o=''
        for k in range(n):q=k/(n-1);x,y=A[0]+(B[0]-A[0])*q,A[1]+(B[1]-A[1])*q;g=math.radians(g0+(g1_-g0)*q);l=L*(.75+.35*math.sin(math.pi*q))*R.uniform(.92,1.06);F=[(x,y),(x+math.cos(g)*l*.5,y+math.sin(g)*l*.5),(x+math.cos(g+.15)*l,y+math.sin(g+.15)*l)];o+=brush(F,3.4,.1,.6,'#0c0c16',.6,mn=.2)+brush(F,2.2,.1,.6,R.choice(('#8a8a90','#b8a890','#6a5a68')),.8,mn=.2)
        return o
    s+=pinna((852,338),(856,346),12,34,-42,52)+pinna((786,316),(826,322),12,24,-64,-28)+pinna((800,346),(826,346),7,16,58,34)+ombra(m,4,8,6,.4)+contorno(m,3.4,963)+immagine(C,m,1)+pinna((788,340),(792,346),7,20,20,62)
    return dentro(s+f'<circle cx="768" cy="332" r="6.6" fill="{INK}"/><circle cx="768" cy="332" r="5.2" fill="#b8b48a"/><circle cx="766.6" cy="332.4" r="3.2" fill="#07070c"/><circle cx="765" cy="330.4" r="1.3" fill="#fff"/>'+brush([(761,326),(768,324.6),(775,328)],1.8,.3,.3)+brush([(753,341),(760,344),(766,343)],1.8,.1,.5))
# ═══ IL PELO DELL'ACQUA, le lenticchie, le bolle, il velo verde che tiene tutto insieme
YA=172.
def velo():
    k=np.clip(.05+.46*sm(.60,1.02,RR)+.14*sm(600,760,YY),0,.70)*(1-.85*np.clip(qq(546,716,44,34,2)+qq(654,716,44,34,2),0,1));s=tinta_('#17382f',k*BOL)+tinta_('#8fd07a',BOL*.07*sm(.95,.5,RR));g,_=squame(66,971,1,.7,1.4);g2,_=squame(40,972,1,.8,1.6);ca=np.clip(sm(.22,.0,sfoca(g,2.5))+.6*sm(.22,.0,sfoca(g2,2.)),0,1);s+=tinta_('#f0ffc4',BOL*ca*.17*np.exp(-((XX-520)/210)**2-((YY-330)/170)**2))   # la luce che balla
    rx=math.sqrt(RD**2-(CY-YA)**2)-3;e=np.hypot((XX-CX)/rx,(YY-YA)/23.);su=sm(1.01,.985,e);l=.50-.32*(XX-CX)/rx+.16*np.cos((YY-YA)*.5+rm_(26,973)*2.4)+.12*np.exp(-((e-.95)/.06)**2)
    s+=tinta_('#d4e4c8',BOL*(YY<YA)*(1-su)*.20)+immagine(rampa(('#eef8d0','#7a9c74','#22403a'),np.clip(l,0,1)),su*.74)+tinta_('#081210',.75*np.exp(-((e-1)*23/1.7)**2)*BOL);R=random.Random(12);o=''
    for _ in range(74):   # lenticchie d'acqua, con la radichetta che pende
        a=R.uniform(0,6.283);d=R.uniform(.25,1)**.5;x,y=CX+math.cos(a)*d*rx*.97,YA+math.sin(a)*d*21;q=R.uniform(4.6,8.4);l_=R.uniform(8,30)
        if R.random()<.7:o+=brush([(x,y+1),(x+R.uniform(-3,3),y+l_*.5),(x+R.uniform(-5,5),y+l_)],1.2,.1,.8,'#c8dc9c',.55,mn=.05)
        o+=''.join(f'<ellipse cx="{x+dx:.1f}" cy="{y+dy:.1f}" rx="{q:.1f}" ry="{q*.42:.1f}" fill="{c}" transform="rotate({R.uniform(-14,14):.0f} {x:.1f} {y:.1f})"/>' for dx,dy,c in((.6,1.4,'#0c1a10'),(0,0,R.choice(('#7fae3c','#5f9234','#a2c650')))))+f'<ellipse cx="{x-q*.2:.1f}" cy="{y-q*.12:.1f}" rx="{q*.42:.1f}" ry="{q*.14:.1f}" fill="#d8f08c" opacity=".7"/>'
    def bolla(x,y,q,op=.85):return f'<circle cx="{x}" cy="{y}" r="{q}" fill="#dcf4d0" opacity="{op*.16:.2f}"/><circle cx="{x}" cy="{y}" r="{q}" fill="none" stroke="#0c1c1a" stroke-width="{max(1.1,q*.16):.1f}" opacity="{op*.8:.2f}"/><path d="M{x-q*.62:.1f} {y-q*.1:.1f}A{q*.64:.1f} {q*.64:.1f} 0 0 1 {x-q*.02:.1f} {y-q*.64:.1f}" fill="none" stroke="#fbfff0" stroke-width="{max(.9,q*.2):.1f}" stroke-linecap="round" opacity="{op}"/><circle cx="{x+q*.34:.1f}" cy="{y+q*.38:.1f}" r="{q*.14:.1f}" fill="#eaffd8" opacity="{op*.8:.2f}"/>'
    for x,y,q in((698,612,8),(712,588,5),(706,560,10),(722,530,6),(716,500,4),(392,640,5),(382,618,3.4),(396,602,6.5),(836,250,5),(826,232,7.5),(470,214,5),(484,206,3.4),(566,212,4.4),(668,214,5.6),(330,520,3),(872,520,3.4)):o+=bolla(x,y,q)
    return s+dentro(o)
# ═══ IL VETRO: spesso, sporco di alga ai bordi. Dove passa la mano e' pulito
def vetro():
    n=rm_(30,981)+.6*rm_(10,982);fb=rm_(1.6,983)+.8*rm_(4,984);fi=sm(.80,1.03,RR+.040*n)*(.34+.56*sm(330,680,YY))+.34*sm(.55,1.1,(YY-660)/100+.30*n)*sm(.35,.75,np.abs(XD)*1.3);fi=np.clip(np.clip(fi,0,1)*(.72+.16*fb)*(1-.8*qq(836,590,130,110))*(1-.9*np.clip(qq(546,716,46,36,2)+qq(654,716,46,36,2),0,1)),0,1)*BOL
    C=rampa(fondi(('#a8bc5c','#4e6430','#121c10'),('#8a7c4c','#4a3c28','#14100e'),np.clip(.4+.5*rm_(22,985),0,1)),np.clip(.46+.07*fb-.24*XD-.25*YD+.1*n,0,1));s=immagine(C,fi*.78)
    a0=np.arctan2(YD,XD);d1=np.hypot(XD-.10,YD-.12);fal=sm(.862,.845,RR)*sm(.862,.885,d1)*sm(-2.98,-2.86,a0)*sm(-1.86,-2.02,a0)*(1-sm(.03,.018,np.abs(a0+2.28)));s+=tinta_('#f2ffe0',BOL*fal*(.16+.16*sm(-1.9,-2.8,a0)))   # la finestra, incurvata sul vetro
    an=np.arctan2(YD,XD);s+=tinta_('#fbfff0',BOL*np.exp(-((RR-.952)/.0085)**2)*np.exp(-((an+2.45)/.62)**2)*.72)+tinta_('#fbfff0',BOL*np.exp(-((RR-.918)/.005)**2)*np.exp(-((an+2.30)/.34)**2)*.40)+tinta_('#9a7cf4',BOL*np.exp(-((RR-.945)/.022)**2)*np.exp(-((an-.10)/.75)**2)*.50)+tinta_('#d8ffb0',BOL*np.exp(-((RR-.955)/.010)**2)*np.exp(-((an-1.05)/.40)**2)*.45)
    s+=tinta_('#060c10',BOL*sm(.955,1.,RR)*.80)+tinta_(INK,np.clip(np.exp(-((RR-1)*RD/3.1)**2)*1.25*(.75+.25*rm_(40,990)),0,1)*(YY<765))
    # una crepa vecchia, in basso
    for P,w in(([(742,664),(764,640),(772,612),(792,594),(798,566)],2.),([(772,612),(756,598),(750,580)],1.4),([(764,640),(786,642),(804,634)],1.4)):s+=brush([(x+1.3,y+1.3) for x,y in P],w,.1,.8,'#0a1412',.75,mn=.05)+brush(P,w*.8,.1,.8,'#f0fff0',.8,mn=.05)
    return s
# ═══ LA GABBIA DI BRONZO
def bronzo(H,m,seme,orli=None):
    v=sfoca(H,3)-sfoca(H,9);rn=lambda a,b:rumore(H.shape,a,b);k=np.clip(.85*sm(-.25,.95,rn(17,seme)+.5*rn(5,seme+1))+.45*sm(.5,-3.,v),0,.9);p=fondi(BZ,VR,k);p=fondi(p,OTT,np.clip(sm(1.2,4.5,v)*.75+(0 if orli is None else orli),0,.85));p=fondi(p,('#8a5a3c','#46261e','#14080c'),np.clip(.5*sm(.6,1.5,rn(14,seme+2)),0,.5));return p
def tondo(x,y,r,h,pal,seme,omb=(1,3,2,.6)):   # ribattino
    x0,y0=int(x)-40,int(y)-40;b,a=np.mgrid[0:80,0:80].astype(np.float32);d2=(a+x0-x)**2+(b+y0-y)**2;m=np.clip(r-np.sqrt(d2)+.5,0,1);return posa(vol(np.sqrt(np.clip(h*h-d2,0,99)),m,pal,base=.34,forza=.6,bagno=.9,luc=20,seme=seme,bo=.3),m,2.,seme+1,omb,(x0,y0))
def dado(x,y,r,seme,sx=1.):   # bullone esagonale con la rondella
    g=int(r*1.4+44);x0,y0=int(x)-g,int(y)-g;b,a_=np.mgrid[0:2*g,0:2*g].astype(np.float32);X,Y=a_+x0-x,b+y0-y
    d=np.hypot(X/sx,Y);a=np.arctan2(Y,X/sx);w=np.clip((r*1.36-d)*sx+.5,0,1);he=r/np.cos((a+.3+seme)%(math.pi/3)-math.pi/6)*.92;n_=np.clip((he-d)*sx+.5,0,1);h=np.minimum(9,(he-d)*1.2);s=posa(vol(np.minimum(3,(r*1.36-d)),w,GM,base=.36,forza=.6,bagno=.4,seme=seme+1,bo=.3),w,2.2,seme+2,(2,4,4,.6),(x0,y0));H=np.where(n_>0,h,0)+rumore(d.shape,3,seme+3)*.4;return s+posa(vol(H,n_,bronzo(H*2,n_,seme+4),base=.38,forza=.62,bagno=.7,luc=20,seme=seme+5,bo=.3),n_,2.2,seme+6,(2,3,3,.5),(x0,y0))+brush([(x-r*.4*sx,y+r*.12),(x+r*.4*sx,y-r*.12)],1.6,.1,.1,'#0c0810',.8)
def gabbia():
    s=''
    for l in(-1,1):
        P=[(CX+l*.846*RD*1.012*math.cos(math.radians(f)),CY-RD*1.012*math.sin(math.radians(f))) for f in(83,70,55,38,20,0,-20,-38,-54,-66)];h,m,t,u=tubo_h(P,lambda t:19+6*math.exp(-((t-.535)/.05)**2),.52,20);L=sum(math.dist(a,b) for a,b in zip(P,P[1:]));H=np.where(m>0,h,0)-3.4*np.exp(-((np.abs(u)-.58)/.10)**2)*m+(rm_(4,1000+l)*.5+rm_(11,1003+l)*1.5)*m;s+=posa(vol(H,m,bronzo(H,m,1010+l,.22*np.exp(-((np.abs(u)-.86)/.14)**2)),base=.33,forza=.60,bagno=.55,luc=22,seme=1015+l),m,4.2,1017+l,(4,8,7,.45))
        Q=cr(P,False,20)
        for q in(.17,.29,.41,.65,.78,.90):s+=tondo(*at(Q,q),4.6,4.9,OTT,1020)
        x,y=at(Q,.535);s+=dado(x,y,13,1030+l,.62)
    # la calotta, con l'anello dove passava la corda
    e=np.hypot((XX-600)/23,(YY-58)/21);to=np.clip(1-np.abs(e-1)*22/6.2,0,1);m=np.clip(to*6,0,1);H=np.sqrt(np.clip(1-(np.abs(e-1)*22/6.2)**2,0,1))*7*m;s+=posa(vol(H,m,bronzo(H,m,1040,.3),base=.36,forza=.62,bagno=.8,luc=20,seme=1041),m,3.4,1042,(3,6,5,.5))
    m=masc(cr([(506,136),(516,112),(544,92),(576,82),(600,80),(624,82),(656,92),(684,112),(694,136),(668,148),(634,155),(600,157),(566,155),(532,148)],True,8));H=gonfia(m,34,700);d=np.hypot((XX-600)/94,(YY-140)/17.);H-=4*np.exp(-((np.hypot((XX-600)/80,(YY-128)/40.)-1)/.045)**2);H+=rm_(5,1043)*.5;s+=posa(vol(H,m,bronzo(H,m,1044,.4*np.exp(-((d-.98)/.10)**2)*(YY>140)),base=.36,forza=.60,bagno=.55,luc=22,seme=1045),m,5,1046,(4,12,9,.55))
    for x,y in((532,124),(562,134),(600,138),(638,134),(668,124)):s+=dado(x,y,7.4,1050+int(x),.94)
    m=masc(cr([(580,86),(584,72),(600,68),(616,72),(620,86),(600,92)],True,8));H=gonfia(m,12,300,3);return s+posa(vol(H,m,bronzo(H,m,1060,.2),base=.36,forza=.6,bagno=.6,seme=1061),m,3.,1062,(2,5,4,.5))
def anello(rx,y0,c,h,seme,pal,**k):
    x=(XX-CX)/rx;q=np.sqrt(np.clip(1-x*x,0,1));yt=y0+c*q;a=(YY-yt)/h;rg=min(15,h*.42);j=np.clip((np.abs(a-.5)*h-(h/2-rg))/rg,0,1);m=np.clip(rx-rg*(1-np.sqrt(1-j*j))-np.abs(XX-CX)+.5,0,1)*np.clip(YY-yt+.5,0,1)*np.clip(yt+h-YY+.5,0,1);H=q*rx*.40+np.clip(1-np.abs(a*2-1)**5,0,1)*8;return x,q,a,m,H
def ghiera():
    x,q,a,m,H=anello(252,778,34,34,1070,GM);H=H+rm_(5,1071)*.6;s=posa(vol(H,m,fondi(GM,('#6a5a48','#2e2420','#0c080a'),np.clip(.4*sm(.2,1.2,rm_(18,1072)),0,.5)),base=.30,forza=.56,bagno=.35,luc=16,seme=1073),m,5,1074,(4,14,10,.65))   # la guarnizione di gomma
    x,q,a,m,H=anello(218,722,34,62,1080,BZ);H=H-4.5*np.exp(-((a-.20)/.035)**2)-4.5*np.exp(-((a-.80)/.035)**2)+rm_(5,1081)*.6+rm_(26,1082)*1.4;s+=posa(vol(H,m,bronzo(H,m,1083,.45*np.clip(np.exp(-((a-.03)/.05)**2)+np.exp(-((a-.97)/.05)**2),0,1)),base=.35,forza=.60,bagno=.5,luc=22,seme=1084),m,5.6,1085,(4,12,9,.6))
    for k,w in enumerate((-.93,-.72,-.42,-.06,.60,.86)):c=math.sqrt(1-w*w);s+=dado(CX+w*218,722+34*c+31,14.5,1090+k,max(.36,c))
    # la presa d'aria, tappata con un sughero: non gli serve piu'
    X,Y=CX+.29*218,722+34*.957+33;d=np.hypot((XX-X)/.96,YY-Y);a=np.arctan2(YY-Y,XX-X);f=np.clip(31-d+.5,0,1);H=np.minimum(8,(31-d)*1.2)-5*np.exp(-((d-24)/2)**2);s+=posa(vol(H,f,bronzo(H,f,1100,.4*np.exp(-((d-28)/2.4)**2)),base=.38,forza=.62,bagno=.7,luc=20,seme=1101),f,3.6,1102,(3,7,6,.6))
    f=np.clip(19.5-d+rm_(6,1103)*.7+.5,0,1);bu=sm(.95,1.35,rm_(2.4,1104)+.35*rm_(6,1105));H=np.minimum(9,(20-d)*1.5)-3.2*bu+rm_(3,1106)*.6;p=fondi(('#d8b07c','#8a5c3c','#2a141a'),('#5a3626','#2c1814','#0c060a'),np.clip(bu*.9+.25*sm(.2,1.2,rm_(9,1107)),0,.95));s+=posa(vol(H,f,p,base=.38,forza=.56,bagno=.05,seme=1108,bo=.35),f,2.8,1109,(3,5,4,.7))
    s+=brush([(X-7,Y+2),(X-1,Y-2),(X+6,Y+1)],2.2,.2,.4,'#1c0c10',.8)+brush([(X-3,Y+20),(X-4,Y+34),(X-2.5,Y+52)],4.6,.1,.5,'#0c1816',.5)+brush([(X-3.6,Y+20),(X-4.6,Y+33),(X-3.2,Y+49)],2.6,.1,.4,'#a8d8b8',.75);gy=Y+58;return s+f'<path d="M{X-3.2:.1f} {gy-9}C{X-7:.1f} {gy-2} {X-8:.1f} {gy+5} {X-3:.1f} {gy+6}C{X+2:.1f} {gy+5} {X+.6:.1f} {gy-2} {X-3.2:.1f} {gy-9}Z" fill="#7fb498" stroke="{INK}" stroke-width="1.6"/><ellipse cx="{X-4.6:.1f}" cy="{gy}" rx="1.2" ry="2.2" fill="#fff" opacity=".9"/>'   # e un filo d'acqua che trafila
# ═══ LA TUTA: tela cerata, rattoppata cento volte
SUT=[(384,800),(312,814),(222,842),(146,892),(104,974),(88,1070),(84,1140),(86,1200),(90,1250),(140,1290),(1060,1290),(1110,1250),(1114,1200),(1116,1140),(1112,1070),(1096,974),(1054,892),(978,842),(888,814),(816,800),(700,812),(600,816),(500,812)]
def piega(H,P,w,h,l,a=.30,b=.50):   # stoffa: da un lato si gonfia, dall'altro cade a picco
    s_,d,t,z=lin(P,w*4);k=punta(t,a,b);v=d*z*l;H[s_]+=k*h*np.where(v>0,np.exp(-np.maximum(v,0)/w)*(1-np.exp(-np.maximum(v,0)/3.)),-.75*np.exp(np.minimum(v,0)/(w*.45))*(1-np.exp(np.minimum(v,0)/2.)))
def segna(P,w,l,seme):   # l'inchiostro della piega: un tratto pieno e due piu' corti che lo accompagnano, dalla parte in ombra
    R=random.Random(seme);Q=cr(P,False,16);o=brush(P,w,.35,.55,j=.10,mn=.02)
    for k in(1,2):
        a,b=R.uniform(.10,.26)+.05*k,R.uniform(.62,.80)-.10*k;S_=[at(Q,a+(b-a)*i/5) for i in range(6)];x0,y0=S_[0];x1,y1=S_[-1];n=math.hypot(x1-x0,y1-y0);nx,ny=(y1-y0)/n*l,-(x1-x0)/n*l;o+=brush([(x+nx*(w*.62+4.2*k),y+ny*(w*.62+4.2*k)) for x,y in S_],w*(.52-.12*k),.4,.6,op=.9,j=.12,mn=.02)
    return o
def tela(H,m,seme,umido=0.):   # tela cerata: trama, cera consumata sulle creste, sporco nelle pieghe, colature
    tr=np.cos(2*np.pi*(XX+rm_(60,seme)*3)/3.4)*np.cos(2*np.pi*(YY+rm_(60,seme+1)*3)/3.4);n=rm_(15,seme+2)*.6+.5*rm_(5,seme+3);v=sfoca(H,2)-sfoca(H,13);co=np.interp(XX+rm_(46,seme+4)*7,np.arange(N),rumore((40,N),4,seme+5)[20]);p=fondi(TE,('#8c7a5a','#4a3c34','#150e16'),np.clip(.30+.30*n,0,.9))
    p=fondi(p,('#e0ca98','#94744c','#2c1a1e'),np.clip(sm(1.5,7.,v)*.85,0,.85));p=fondi(p,('#5c4a3c','#2c2024','#0a060c'),np.clip(sm(-.8,-5.,v)*.6,0,.7));p=fondi(p,('#6a5a46','#30262a','#0c080e'),np.clip(umido+.30*sm(.5,1.8,co),0,.85));pu=np.clip(rm_(1.7,seme+6)*.6+rm_(9,seme+7)-1.25,0,1)*sm(980,1180,YY);p=fondi(p,('#3a3c30','#181c18','#06080a'),pu*.75);return H+tr*.30+rm_(4,seme+8)*.45,p
def rattoppo(P,pal,seme,ang=0):
    m=masc(cr(P,True,4) if ang==0 else P);H=gonfia(m,9,300,4);tr=np.cos(2*np.pi*XX/3.)*np.cos(2*np.pi*YY/3.);p=fondi(pal,('#5a5048','#2a2426','#0c080e'),np.clip(.35*rm_(16,seme)+.15,0,.6));qd=np.maximum(np.exp(-((np.mod((XX*.94+YY*.34)/22.,1)-.5)/.10)**2),np.exp(-((np.mod((-XX*.34+YY*.94)/22.,1)-.5)/.10)**2));p=fondi(p,('#c8c4ac','#6c7068','#1a1a22'),qd*.42);C=rendi(H+tr*.3+rm_(9,seme+1)*1.,m,p,base=.34,forza=.56,bagno=.05,seme=seme+2,bo=.4);s=posa(C,m,3.8,seme+3,(3,7,6,.55));Q=np.array(cr(P+[P[0]],False,14) if ang==0 else [(a[0]+(b[0]-a[0])*k/14,a[1]+(b[1]-a[1])*k/14) for a,b in zip(P,P[1:]+P[:1]) for k in range(14)]);c=Q.mean(0);L=np.r_[0,np.cumsum(np.hypot(*np.diff(Q,axis=0).T))];R=random.Random(seme)
    for q in np.arange(6,L[-1]-4,15.):i=np.searchsorted(L,q)-1;x,y=Q[i];d=np.array((c[0]-x,c[1]-y));d=d/np.hypot(*d);a=R.uniform(-.25,.25);dx,dy=d[0]*math.cos(a)-d[1]*math.sin(a),d[0]*math.sin(a)+d[1]*math.cos(a);A_,B_=(x-dx*6,y-dy*6),(x+dx*9,y+dy*9);s+=brush([(A_[0]+1,A_[1]+2),(B_[0]+1,B_[1]+2)],3.8,.15,.15,'#0c0810',.7)+brush([A_,B_],2.4,.15,.15,'#d8c8a0')
    return s
def cozza(x,y,g,k,seme):   # cozze di palude: punta consumata, anelli di crescita, un filo di bisso
    c,s_=math.cos(math.radians(g)),math.sin(math.radians(g));q=lambda a,b:(x+(a*c-b*s_)*k,y+(a*s_+b*c)*k);m=masc(cr([q(a,b) for a,b in((-34,4),(-26,-6),(-8,-16),(12,-19),(30,-12),(38,2),(32,14),(12,17),(-12,13),(-27,10))],True,8));H=gonfia(m,17*k,300,3);A,B=((XX-x)*c+(YY-y)*s_)/k,(-(XX-x)*s_+(YY-y)*c)/k;d=np.hypot((A+31),(B-3)*1.25);an=np.cos(2*np.pi*d/7.2+rm_(7,seme)*.9);H+=1.7*an-3.2*np.exp(-((np.mod(d+2,23)-11.5)/1.6)**2);p=fondi(('#8c86a8','#2e2646','#090714'),('#b09a68','#5c4830','#160f12'),np.clip(.42+.34*an+.3*rm_(9,seme+3),0,.9));p=fondi(p,('#e8e4dc','#a8a0a8','#4a4252'),sm(20,7,d+3*rm_(4,seme+4))*.85);C=rendi(H,m,p,base=.35,forza=.62,bagno=.8,luc=18,seme=seme+1,viola=.3);R=random.Random(seme);w=''
    for _ in range(9):a,b=R.uniform(-30,10),R.uniform(4,12);e=R.uniform(10,22);u,v=q(a,b);u1,v1=q(a+R.uniform(-8,8),b+e*.5);u2,v2=q(a+R.uniform(-14,14),b+e);w+=brush([(u,v),(u1,v1),(u2,v2)],1.6,.1,.7,'#1c120c',.8,mn=.06)
    return w+posa(C,m,3.4,seme+2,(4,8,6,.7))+brush([q(36,-3),q(38,4),q(31,13),q(14,16)],2.2,.3,.4,'#e8dcc0',.55)
PGT=[([(262,972),(244,1040),(250,1110),(270,1200)],16,20,1,7.4),([(108,1006),(156,1036),(216,1040)],12,13,1,4.8),([(246,1062),(204,1090),(146,1094)],12,13,-1,4.6),([(98,1112),(150,1134),(212,1126)],12,12,1,4.4),([(396,838),(372,884),(330,924)],13,14,1,5.),([(326,834),(262,868),(196,914)],14,13,1,5.),([(494,848),(484,924),(494,1010),(486,1080)],13,14,-1,5.),([(540,900),(530,980),(538,1060)],10,11,1,4.2),([(292,1130),(360,1160),(436,1160),(500,1140)],14,13,1,5.),([(400,1090),(376,1134),(330,1176)],10,10,-1,4.),
 ([(824,840),(858,892),(904,936)],13,14,-1,5.),([(884,836),(936,868),(976,902)],13,12,-1,4.6),([(690,850),(702,930),(692,1010),(698,1090)],13,14,1,5.),([(654,930),(664,1000),(656,1080)],10,10,-1,3.8),([(676,1150),(746,1166),(826,1148),(890,1104)],14,13,-1,5.),([(866,960),(884,1030),(876,1110)],13,13,1,4.8),([(934,990),(922,1060),(930,1140)],14,14,-1,5.)]
RAG=[[(500,846),(444,906),(362,952),(262,974)],[(700,846),(756,906),(838,952),(938,974)]]   # le due cuciture che vanno dal collo all'ascella
CUO=('#b8865c','#5c3426','#180a0e');PIO=('#aaa8b6','#4e4c5c','#14111c')
def impunture(P,g,seme):   # doppia fila di punti lungo una cucitura
    Q=np.array(cr(P,False,16));T=np.gradient(Q,axis=0);T/=np.hypot(*T.T)[:,None];o='';R=random.Random(seme)
    for l in(-1,1):
        q=Q+np.stack([-T[:,1],T[:,0]],1)*g*l;u=np.r_[0,np.cumsum(np.hypot(*np.diff(q,axis=0).T))];e=np.arange(6,u[-1]-4,10.5);X,Y=np.interp(e,u,q[:,0]),np.interp(e,u,q[:,1]);tx,ty=np.interp(e,u,T[:,0]),np.interp(e,u,T[:,1])
        for x,y,a,b in zip(X,Y,tx,ty):
            if R.random()>.07:o+=brush([(x-a*3+1,y-b*3+1.6),(x+a*3+1,y+b*3+1.6)],3.,.2,.2,'#0c0810',.7)+brush([(x-a*3,y-b*3),(x+a*3,y+b*3)],1.9,.2,.2,'#d8c08c',.95)
    return o
def zavorra():   # il piombo sul petto: senza, tornerebbe su
    q=masc([(745,800),(777,800),(775,962),(746,962)]);Hq=gonfia(q,7,300,3)-2.4*np.exp(-((np.abs(XX-761)-11)/1.4)**2)+rm_(5,1500)*.8+rm_(2,1501)*.3;s=posa(vol(Hq,q,fondi(CUO,('#7a6450','#3a2a26','#100a0e'),np.clip(.4*sm(.0,1.2,rm_(12,1502)),0,.6)),base=.34,forza=.58,bagno=.3,luc=16,seme=1503),q,4.2,1504,(4,8,7,.6))+''.join(brush([(761+l*11,y),(761+l*11,y+5)],1.8,.2,.2,'#d8c08c',.9) for l in(-1,1) for y in range(848,950,11))
    # la fibbia
    e=np.maximum(np.abs(XX-761)/25,np.abs(YY-884)/18);fb=np.clip(1-np.abs(e-.88)*9,0,1);m=np.clip(fb*5,0,1);s+=posa(vol(np.sqrt(np.clip(1-((e-.88)*9)**2,0,1))*6*m,m,lambda H,M:bronzo(H,M,1505,.2),base=.36,forza=.62,bagno=.8,luc=20,seme=1506),m,2.8,1507,(2,5,4,.6))+brush([(738,886),(761,882),(784,885)],6.4,.1,.1,INK,mn=.6)+brush([(739,885),(761,881),(783,884)],3.6,.1,.1,'#c8a468',mn=.6)+brush([(741,884),(761,880),(780,883)],1.2,.1,.1,'#fff0c0',.8)
    P=[(712,968),(734,952),(761,948),(788,952),(810,968),(820,1006),(812,1052),(790,1084),(761,1102),(732,1084),(710,1052),(702,1006)];m=masc(cr(P,True,8));H=gonfia(m,26,700,4);bo_=sfoca(m,6);H+=6*np.exp(-((bo_-.80)/.09)**2)*m;g,_=squame(15,1510,1,1,.8);H+=(sfoca(g,1.6)-1)*1.6+rm_(3,1511)*.6
    anc=[[(761,994),(761,1062)],[(742,1008),(761,1005),(780,1008)],[(732,1040),(740,1060),(761,1070),(782,1060),(790,1040)]]
    for q in anc:solco(H,q,3.4,7,0,.06,.06)
    H-=6*np.exp(-((np.hypot(XX-761,YY-985)-7)/2.6)**2);H0=H.copy();R=random.Random(7)
    for _ in range(9):x,y=R.uniform(716,806),R.uniform(966,1080);a=R.uniform(-.9,.9);l=R.uniform(8,20);solco(H,[(x-math.cos(a)*l,y-math.sin(a)*l),(x+math.cos(a)*l,y+math.sin(a)*l)],1.2,2.4,0,.4,.4)
    v=sfoca(H,2)-sfoca(H,9);p=fondi(PIO,('#c8c8d0','#787686','#201c28'),np.clip(sm(1.2,4.,v)*.7,0,.7));p=fondi(p,('#6a6a58','#2c2c2c','#0a080e'),np.clip(sm(-.4,-3.,v)*.8+.55*sm(-.1,1.1,rm_(14,1512)+.4*rm_(4,1516)),0,.88));C=rendi(H,m,p,base=.35,forza=.62,bagno=.45,luc=18,seme=1513,viola=.3);s+=posa(china(C,H0,m,2.6,1.6,2.,.8),m,5.4,1514,(6,12,9,.7))
    # l'asola in cui passa la cinghia
    return s+brush([(740,966),(761,962),(782,966)],9.5,.08,.08,'#0a070e',mn=.5)+brush([(739,972),(761,968),(783,972)],2.,.2,.2,'#d8dae4',.7)
def tuta():
    m=masc(cr(SUT,True));H=gonfia(m,112,1500)
    for P,w,h,l,_ in PGT:piega(H,P,w,h,l)
    H+=rm_(26,1110)*2.2+rm_(11,1111)*1.1;H0=H.copy()
    for P in RAG:s_,d,t,z=lin(P,30);H[s_]+=3.4*np.exp(-((d-6)/4.5)**2)-7*np.exp(-(d/2.4)**2)
    um=np.clip(.75*sm(.30,1.2,1.10-(YY-800)/70+.45*rm_(12,1112)+.35*np.cos(XX/13.+rm_(30,1113)*2)),0,.75);H,p=tela(H,m,1114,um);C=china(rendi(H,m,p,base=.35,forza=.60,bagno=.06+.4*um,luc=14,seme=1120,viola=.34),H0,m,4.,4.,4.,.7);s=posa(C,m,7,1121,(8,14,10,.6))
    s+=''.join(segna(P,w,l,1600+k) for k,(P,_,_,l,w) in enumerate(PGT))+''.join(brush(P,3.2,.06,.10,j=.10,mn=.3)+impunture(P,7.5,1700+k) for k,P in enumerate(RAG))
    # la patta di gomma, allacciata: il nodo e' arrugginito da un pezzo
    q=masc(cr([(558,812),(642,812),(640,900),(638,1040),(642,1262),(558,1262),(562,1040),(560,900)],True));Hq=gonfia(q,13,500,4)+rm_(8,1122)*.8+rm_(3,1123)*.3
    for y in(884,934,984,1034,1084,1134):Hq+=2.6*np.exp(-((YY-y-6*np.cos((XX-600)/26))/6)**2)
    s+=posa(vol(Hq,q,fondi(GM,('#7a6448','#3a2a22','#100a0c'),np.clip(.45*sm(.1,1.2,rm_(16,1124)),0,.5)),base=.34,forza=.60,bagno=.35,luc=16,seme=1125),q,4.6,1126,(4,9,8,.6))+brush([(600,846),(601,960),(599,1080),(600,1200)],3.,.05,.05,'#08060c',.85);Y=[862+k*50 for k in range(7)]
    for y in Y:
        for x in(577,623):e=np.hypot(XX-x,YY-y);f=np.clip(8.4-e+.5,0,1);s+=posa(vol(4*np.exp(-((e-5.8)/2.)**2),f,OTT,base=.36,forza=.62,bagno=.8,luc=20,seme=1127,bo=.25),f,1.8,1128,(1,3,3,.6))+f'<circle cx="{x}" cy="{y}" r="3.6" fill="#07050a"/>'
    for a,b in zip(Y,Y[1:]):
        for x0,x1 in((577,623),(623,577)):Q=[(x0,a+1),((x0+x1)/2,(a+b)/2+3),(x1,b-1)];s+=brush([(x+1.5,y+4) for x,y in Q],7,.1,.1,'#07050a',.6)+brush(Q,7.4,.08,.08,INK,mn=.5)+brush(Q,5.,.08,.08,'#8a7450',mn=.5)+brush([(x-.9,y-1) for x,y in Q],1.7,.1,.1,'#d8c494',.8);n=9;s+=''.join(brush([(x0+(x1-x0)*(k+.3)/n-1.6,a+(b-a)*(k+.3)/n+1.6),(x0+(x1-x0)*(k+.7)/n+1.2,a+(b-a)*(k+.7)/n-1.6)],1.1,.2,.2,'#3a2a20',.75) for k in range(n))
    s+=rattoppo([(292,1012),(388,1000),(400,1088),(304,1104)],('#8aa8a0','#40585c','#10161f'),1130,1)+zavorra()
    for x,y,g,k,sd in((248,858,-14,.90,1160),(170,914,-68,.96,1155),(208,880,-32,1.16,1150),(226,908,16,.84,1165),(190,944,-34,.70,1168)):s+=cozza(x,y,g,k,sd)
    return s
# ═══ LA CORDA: canapa a tre capi, annodata alla ghiera e tagliata di netto
COR=[(453,916),(447,958),(436,1004),(437,1050),(455,1092)]
def fune(P,w,passo,seme):   # tre capi ritorti: le fibre corrono nel verso della corda
    s_,d,t,z=lin(P,w+4,20);L=float(np.sum(np.hypot(*np.diff(np.array(cr(P,False,20)),axis=0).T)));u=np.clip(d/w,0,1)*z;as_=np.arcsin(np.clip(u,-1,1));f=t*L/passo+as_*w/passo*.95;r_=np.abs(np.sin(np.pi*f));fi=np.cos(2*np.pi*(u*w/2.9+t*L/52.+.25*np.sin(2*np.pi*f)));A=[np.zeros((N,N),np.float32) for _ in range(4)]
    m=np.clip(w*(.86+.14*np.abs(np.sin(np.pi*(t*L/passo+z*1.4*w/passo)))**.6)-d+.5,0,1)*(t>.0005)*(t<.9995)
    for o,v in zip(A,(np.sqrt(np.clip(1-u*u,0,1))*w*.8+5.4*r_**.6+fi*.6,m,r_,fi)):o[s_]=v
    H,m,r_,fi=A;p=fondi(('#e4cc94','#90704a','#26161a'),('#94845e','#4c3e32','#140e12'),np.clip(.22+.40*rm_(12,seme)+.22*fi,0,.9));p=fondi(p,('#3a2a22','#1c1214','#08050a'),sm(.42,.05,r_)*.92);return H,m,p
def capo(P,w,passo,seme,omb,lw=3.6,scuro=None):H,m,p=fune(P,w,passo,seme);return posa(vol(H,m,p,base=.37,forza=.62,bagno=.05,luc=12,seme=seme+1,scuro=scuro),m,lw,seme+2,omb)
def cima():
    R=random.Random(14);q=masc(cr([(434,800),(470,801),(472,820),(464,828),(440,828),(432,819)],True,6));s=posa(vol(gonfia(q,8,200,3),q,lambda H,M:bronzo(H,M,1169,.2),base=.38,forza=.62,bagno=.7,luc=20,seme=1168),q,3.2,1167,(3,6,5,.6))+tondo(442,811,3.4,3.8,OTT,1165)+tondo(462,812,3.4,3.8,OTT,1163)
    s+=capo([(456,846),(468,866),(468,892),(458,916)],9.6,15.,1186,(3,7,6,.6),scuro=.12)   # l'occhio della corda: un ramo passa dietro all'anello, l'altro davanti
    o=np.hypot((XX-452)/19,(YY-838)/21);to=np.abs(o-1)*20;m=np.clip(5.2-to+.5,0,1);H=np.sqrt(np.clip(1-(to/5.2)**2,0,1))*6;s+=posa(vol(H,m,lambda H,M:bronzo(H,M,1170,.3),base=.38,forza=.62,bagno=.8,luc=20,seme=1171),m,3.,1172,(3,6,5,.6))
    s+=capo([(455,838),(444,848),(436,868),(438,894),(449,918)],9.6,15.,1190,(3,7,6,.6))
    s+=capo(COR,13.6,20.5,1173,(7,13,9,.65),4.4);Q=cr(COR,False,20);x,y=COR[-1];gx,gy=.37,.93;a_=math.atan2(gy,gx);R1=lambda u,v:(x+u*math.cos(a_)-v*math.sin(a_),y+u*math.sin(a_)+v*math.cos(a_))
    # la legatura di spago incatramato
    h,m,t,u=tubo_h([(454,896),(453,912),(451,932)],lambda t:33+2*math.sin(t*3),.7,10);c=np.abs(np.sin((YY+.16*(XX-452)+3*u*u)*np.pi/4.6));s+=posa(vol(np.where(m>0,h+c*2.6,0),m*(YY>886)*(YY<941),fondi(('#6a5a4c','#2e2224','#0c080c'),('#2a2020','#120c10','#040206'),sm(.5,.05,c)),base=.36,forza=.6,bagno=.5,luc=16,seme=1195),m*(YY>886)*(YY<941),3.8,1196,(3,6,5,.6))+brush([(462,930),(474,936),(480,948)],3.6,.05,.5,INK)+brush([(462,930),(474,936),(480,948)],1.9,.05,.5,'#5a4a40')
    # il taglio: netto, chiaro dentro. Non si e' rotta
    U,V=(XX-x)*math.cos(a_)+(YY-y)*math.sin(a_),-(XX-x)*math.sin(a_)+(YY-y)*math.cos(a_);W=16.5;e=np.hypot(U/(W*.72),V/W);m=np.clip((1-e)*W*.72+.5,0,1);D=np.min([np.hypot(U/.72-W*.46*math.cos(k),V-W*.46*math.sin(k)) for k in(0,2.094,4.189)],0)/(W*.50);H=3.4*np.sqrt(np.clip(1-D*D,0,1))+rm_(1.4,1197)*1.1;p=fondi(('#fff2cc','#d0ac74','#4a2e28'),('#7a5a3c','#3a2420','#10080c'),np.clip(sm(.78,1.02,D)+.22*rm_(1.6,1198),0,1));s+=posa(vol(H,m,p,base=.56,forza=.42,bagno=.05,seme=1199,bo=.2),m,3.2,1200,None)
    for _ in range(22):g=R.uniform(-1.35,1.35);u0,v0=W*.70*math.cos(g),W*math.sin(g)*.96;px,py=R1(u0,v0);b=a_+R.uniform(-.7,.7)+.5*math.sin(g);l=R.uniform(5,17)*(1.2 if math.cos(g)>0 else .6);c=R.uniform(-.8,.8);F=[(px,py),(px+math.cos(b)*l*.5,py+math.sin(b)*l*.5),(px+math.cos(b+c)*l,py+math.sin(b+c)*l)];s+=brush([(i+1,j+1.4) for i,j in F],2.1,.05,.8,'#0c0810',.55,mn=.05)+brush(F,1.3,.05,.8,R.choice(('#fbe8b8','#d8b884','#9a7850')),.95,mn=.05)
    for _ in range(26):   # peli di canapa
        t=R.uniform(.12,.96);px,py=at(Q,t);l=R.choice((-1,1));px+=l*R.uniform(8,13);b=math.pi/2-l*R.uniform(.2,1.1);q=R.uniform(5,13);s+=brush([(px,py),(px+math.cos(b)*q*.5,py+math.sin(b)*q*.5),(px+math.cos(b+l*.5)*q,py+math.sin(b+l*.5)*q)],1.1,.05,.8,R.choice(('#e0c890','#9a7850','#3a2a20')),.9,mn=.05)
    return s
# ═══ IL BRACCIO E LA MANO: palmata, cotta dall'acqua, appoggiata al vetro. Vorrebbe toccarsi la faccia
PO=(966,812);EA,NA_=(.412,.911),(.911,-.412)   # il polso: verso il gomito, e di traverso
qp=lambda s_,q:(PO[0]+EA[0]*s_+NA_[0]*q,PO[1]+EA[1]*s_+NA_[1]*q)
ARM=[(1100,1310),(1094,1170),(1074,1050),(1042,968),(1008,904)]
PGB=[([qp(116+18*math.sqrt(max(0,1-(q/84)**2)),q),qp(160+R_,q*1.22),qp(206+R_*2,q*1.34)],9,10,l,w) for q,R_,l,w in((-66,0,1,4.2),(-38,14,1,4.8),(-8,-4,-1,4.4),(22,18,-1,5.),(50,2,-1,4.2))]+[([(978,1060),(1036,1076),(1104,1052),(1140,1018)],15,15,1,5.6),([(988,1112),(1056,1128),(1130,1096)],14,14,1,5.),([(1164,1080),(1110,1096),(1070,1100)],11,11,-1,4.2),([(1000,1172),(1070,1180),(1150,1144)],13,12,1,4.6)]
def braccio():
    h,m,t,u=tubo_h(ARM,lambda t:float(np.interp(t,[0,.3,.55,.78,.90,1.],[232,218,196,184,166,140])),.72,24);H=np.where(m>0,h,0)
    for P,w,hh,l,_ in PGB:piega(H,P,w,hh,l,.12 if hh==10 else .3,.5)
    H+=(rm_(22,1200)*1.8+rm_(9,1201)*.9)*(m>0);H0=H.copy();H,p=tela(H,m,1202,.7*sm(990,930,YY+.3*XX-300));C=china(rendi(H,m,p,base=.36,forza=.60,bagno=.08,luc=14,seme=1210,viola=.24),riempi(H0,m),m,4.,4.,4.,.7);s=posa(C,m,6.6,1211,(9,14,12,.65))+''.join(segna(P,w,l,1620+k) for k,(P,_,_,l,w) in enumerate(PGB));return s+rattoppo([(1046,1016),(1078,996),(1112,1004),(1126,1034),(1112,1064),(1074,1072),(1048,1050)],('#a8764c','#5c3626','#1a0c12'),1140)
Sp,Qp=(XX-PO[0])*EA[0]+(YY-PO[1])*EA[1],(XX-PO[0])*NA_[0]+(YY-PO[1])*NA_[1]
def polso_d():   # dentro il polsino: il buio, e l'orlo di la' dalla mano
    e=np.hypot(Qp/72,Sp/21.);m=np.clip((1-e)*21+.5,0,1);H=7*np.exp(-((e-.90)/.09)**2);return posa(vol(H,m,fondi(GM,('#1c1820','#0c0a10','#040306'),sm(.86,.70,e)),base=.34,forza=.6,bagno=.5,luc=16,seme=1260),m,5,1261,(3,8,7,.5))
def polsino():
    W=np.interp(Sp,[0,14,30,60,100,125],[72,73,69,72,80,84]);k=np.clip(Qp/W,-1,1);c=21*np.sqrt(1-k*k);L=100.;a=(Sp-c)/L;m=np.clip(W-np.abs(Qp)+.5,0,1)*np.clip(Sp-c+.5,0,1)*np.clip(L+c-Sp+.5,0,1);g=lambda x,q:np.exp(-((a-x)/q)**2);H=np.sqrt(1-k*k)*W*.62+9*g(.07,.075)+5*g(.30,.05)+5*g(.90,.07)-5*g(.18,.03)-5*g(.40,.035)-6*g(.78,.03)+rm_(5,1250)*.5+rm_(18,1249)*1.4
    p=fondi(GM,('#7a6448','#3a2a22','#100a0c'),np.clip(.45*sm(.1,1.2,rm_(13,1251)),0,.5));C=rendi(H,m,p,base=.35,forza=.62,bagno=.5,luc=18,seme=1252);s=posa(china(C,H,m,3.,2.,2.4,.8),m,5.4,1253,(5,10,9,.65))
    f=m*np.clip((.085-np.abs(a-.59))*L+.5,0,1);Hf=np.sqrt(1-k*k)*W*.62+3*np.clip(1-(np.abs(a-.59)/.085)**4,0,1)-2.4*g(.59,.014)+rm_(4,1255)*.4;s+=posa(vol(Hf,f,lambda H,M:bronzo(H,M,1254,.15),base=.36,forza=.62,bagno=.7,luc=20,seme=1255,bo=.3),f,3.2,1256,(2,5,4,.6))   # la fascetta che lo stringe
    x,y=qp(59+19,-22);return s+dado(x,y,9.4,1258,.95)
DIP=[([(892,620),(876,576),(858,536),(838,500)],37),([(862,642),(828,600),(799,564),(773,528)],38),([(842,670),(802,640),(766,614),(735,590)],36),([(836,704),(798,692),(764,682),(735,673)],31)]
POP=[(964,744),(970,694),(962,644),(946,602),(928,572)]
def sn(w,a=.42,b=.77):return lambda t:w*(1-.16*t)*(.80+.14*math.exp(-(t/.10)**2)+.27*math.exp(-((t-a)/.085)**2)+.18*math.exp(-((t-b)/.06)**2)+.10*math.exp(-((t-.95)/.05)**2))*(1 if t<.95 else 1-.38*((t-.95)/.05)**2)
def unghia_p(P_,w,l_,u0,seme):
    Q0=cr(P_,False,20);x,y=at(Q0,u0);x1,y1=at(Q0,min(.999,u0+.03));a=math.atan2(y1-y,x1-x);q=[(-.62,-.52),(-.74,0),(-.62,.52),(0,.70),(.62,.60),(1.05,.40),(1.22,.05),(1.10,-.30),(.62,-.60),(0,-.70)]
    if seme%2:q[6]=(1.02,.10);q[7]=(1.22,-.22)
    m=masc(cr([(x+c*l_*math.cos(a)-d*w*.36*math.sin(a),y+c*l_*math.sin(a)+d*w*.36*math.cos(a)) for c,d in q],True,6));h=gonfia(m,8,200,3);c_=((XX-x)*math.cos(a)+(YY-y)*math.sin(a))/l_;d_=(-(XX-x)*math.sin(a)+(YY-y)*math.cos(a));h+=.7*np.cos(d_*1.5);p=fondi(('#c8c49c','#7a7458','#201c20'),('#6a7a48','#38442c','#0e140e'),np.clip(sm(.3,1.1,c_+rm_(5,seme)*.2)*.9,0,.9));p=fondi(p,('#e8e0cc','#a89c94','#3a2c38'),sm(-.38,-.55,c_)*.7);return tinta_('#0c0814',np.clip((sfoca(m,3)-.1)*2,0,.65)*(1-m))+contorno(m,2.2,seme)+immagine(rendi(h,m,p,base=.32,forza=.58,bagno=.7,luc=20,seme=seme),m,1)
def membrana():   # la pelle tra le dita: sottile, a ventaglio, con l'orlo spesso
    s='';tu=np.zeros((N,N),np.float32);F=[P for P,_ in DIP];T_=[(POP,F[0],.74,.52),(F[0],F[1],.83,.83),(F[1],F[2],.83,.83),(F[2],F[3],.83,.84)]
    for k,(P,Q,ta,tb) in enumerate(T_):
        A,B=cr(P,False,20),cr(Q,False,20);a0=[at(A,ta*i/8) for i in range(9)];b0=[at(B,tb*i/8) for i in range(9)];pa,pb=a0[-1],b0[-1];cx,cy=(a0[0][0]+b0[0][0])/2,(a0[0][1]+b0[0][1])/2;if_=.74 if k else .62;mz=((pa[0]+pb[0])/2*if_+cx*(1-if_),(pa[1]+pb[1])/2*if_+cy*(1-if_));or_=[pa,((pa[0]+mz[0])/2*.96+cx*.04,(pa[1]+mz[1])/2*.96+cy*.04),mz,((pb[0]+mz[0])/2*.96+cx*.04,(pb[1]+mz[1])/2*.96+cy*.04),pb];m=masc(a0+cr(or_,False,10)+b0[::-1])
        e=np.full((N,N),99.,np.float32);s_,d,t,z=lin(or_,24);e[s_]=d;x0,y0=cx+(cx-mz[0])*1.2,cy+(cy-mz[1])*1.2;a=np.arctan2(YY-y0,XX-x0);rg=np.hypot(XX-x0,YY-y0);v=np.cos(2*np.pi*a/.095+rm_(20,1400+k)*.5);H=8+3.2*v*sm(20,70,rg)+4.5*np.exp(-(e/3.4)**2)+rm_(6,1405+k)*.6
        ve=np.clip(1-np.abs(rm_(8,1410+k))*8,0,1);p=fondi(('#e0a898','#94505a','#280e1c'),('#b8b894','#5c5e58','#161420'),np.clip(.35+.35*rm_(16,1415+k)-.3*np.exp(-(e/9)**2),0,.9));p=fondi(p,('#b83c4c','#64142a','#1a0610'),ve*.6);C=rendi(H,m,p,base=.40,forza=.62,bagno=.7,luc=18,seme=1420+k,scuro=.22*np.exp(-(rg/60)**2),bo=.2);s+=ombra(m,6,10,7,.4)+immagine(china(C,H,m,3.,1.2,2.,.6),m*(.93-.10*sm(4,16,e)))+brush(or_,3.6,.05,.05,mn=.5)
        s+=brush([(x+(cx-x)*.035,y+(cy-y)*.035) for x,y in or_],1.6,.2,.2,'#ffd8c4',.6);tu=np.maximum(tu,m)
    return s,tu
def mano_p():
    dor=masc(cr([(1016,846),(1004,790),(988,738),(958,676),(920,622),(890,606),(862,622),(840,650),(824,686),(824,716),(846,746),(880,784),(912,826),(924,862)],True));H=np.where(dor>.02,gonfia(dor,40,900),-1e3);F=[(P,w) for P,w in DIP]+[(POP,42)];T=np.zeros((N,N),np.float32);ID=T-1;U=T.copy();web=T.copy();LW=T.copy()
    M=dor.copy()
    for (P_,w),(x0,y0) in zip(DIP,((966,800),(958,806),(950,814),(942,824))):x,y=P_[0];solco(H,[(x0,y0),((x0+x)/2,(y0+y)/2),(x+4,y+8)],5,-9,0,.4,.12)
    for i in(4,3,2,1,0):P_,w=F[i];h,m,t,u=tubo_h(P_,sn(w) if i<4 else sn(w,.40,.74),.95,20);h=np.where(m>0,h+8*np.exp(-((t-.42)/.2)**2)+6*sm(0,.2,t)-9*sm(.86,1.02,t),-1e3);kk=2.5+22*(1-sm(.06,.28,t));v=(m>0)&(h>H);T=np.where(v,t,T);U=np.where(v,u,U);ID=np.where(v,i,ID);H=np.where(m>0,somma(H,np.maximum(h,-22)-kk*.25,kk),H);M=np.maximum(M,m)
    M=np.maximum(M,sm(.55,.75,sfoca(M,2.5)));H=np.where(M>.02,np.maximum(H,-22),0);v_=np.exp(-(((XX-880)/58)**2+((YY-690)/62)**2)**2)*(M>.9)*(1-web*.0);H=H*(1-v_*.8)+sfoca(H*M,4)/np.maximum(sfoca(M,4),.05)*v_*.8
    bd=sfoca(dor,5);bd=np.clip(4*bd*(1-bd)*1.6,0,1)*sm(760,735,YY+.35*(XX-840))*(M>.5);bd=sfoca(bd,3);H=H*(1-bd)+sfoca(H*M,7)/np.maximum(sfoca(M,7),.05)*bd
    for (P_,w),q in zip(DIP,(15,16,15,11)):x,y=P_[0];H+=(M>.02)*q*np.exp(-((XX-x)/14)**2-((YY-y)/14)**2)
    R=random.Random(8);RU_=[]
    for P_,w in F:   # grinze alle nocche
        Q=cr(P_,False,20)
        for c0,o_ in((.42,(-.060,-.022,.018,.058)),(.77,(-.026,.006,.034))):
            for o in o_:x,y=at(Q,c0+o);x1,y1=at(Q,c0+o+.02);a=math.atan2(y1-y,x1-x);g=a+math.pi/2+R.uniform(-.15,.15);l=w*R.uniform(.24,.38);cu=(-4 if o<0 else 4)*R.uniform(.6,1.1);P=[(x-math.cos(g)*l+math.cos(a)*cu,y-math.sin(g)*l+math.sin(a)*cu),(x,y),(x+math.cos(g)*l+math.cos(a)*cu,y+math.sin(g)*l+math.sin(a)*cu)];RU_.append(P);solco(H,P,2.5,3.8,0,.4,.4)
    H0=riempi(H.copy(),M);g3,_=squame(9,1230,1,1,1.1);g4,_=squame(4.6,1231,1,1,.5);gr=np.cos(2*np.pi*(U*3.4+rm_(14,1232)*.4))*sm(.55,.8,T)*(ID>=0);w1=web*(ID<0)*(1-dor);H=H0+((sfoca(g3,.9)-1)*1.7+(sfoca(g4,.8)-1)*.7)*(1-w1)+gr*.9
    V=np.zeros((N,N),np.float32)
    for P,w in(([(966,820),(938,768),(914,716),(886,680)],5.),([(914,716),(916,680),(926,650)],3.6),([(938,768),(896,748),(866,716)],4.),([(866,716),(848,704)],3.)):s_,d,t,z=lin(P,18);V[s_]=np.maximum(V[s_],np.exp(-(d/(w*(1-.5*t)))**2)*(1-.4*t));H[s_]+=3.*np.exp(-(d/(w*1.4))**2)*(1-.4*t)
    n=rm_(24,1233)+.5*rm_(9,1234);kn=sum(np.exp(-((XX-P_[0][0])/18)**2-((YY-P_[0][1])/18)**2) for P_,_ in DIP)+np.where((ID>=0),np.exp(-((T-.42)/.07)**2)+np.exp(-((T-.77)/.05)**2)+1.2*sm(.86,.98,T),0)
    p=fondi(DR,LV,np.clip(.16+.24*n,0,.7));p=fondi(p,GU,np.clip(kn*.42,0,.55));p=fondi(p,('#7c6ea0','#3a2c5e','#100c22'),np.clip(V*.6,0,.65));p=fondi(p,('#d89a8c','#84485a','#22101f'),w1*.80);vw=np.clip(1-np.abs(rm_(10,1235))*7,0,1)*w1;p=fondi(p,('#a83c4c','#5c142a','#18060f'),vw*.55);cav=np.clip(sfoca(H0,6)-H0,0,30);C=rendi(H,M,p,base=.37,forza=.60,bagno=.45,luc=20,scuro=cav*.012,seme=1236,verde=.16);C=china(C,H0,M*(1-w1),3.6,2.8,2.4,.88);al=M*(1-.22*w1*(1-LW))
    me,tu=membrana();s=ombra(np.maximum(M,tu),7,12,9,.55)+contorno(np.maximum(M,tu),5.2,1237)+me+ombra(M,3,5,4,.5,tu)+contorno(M,2.7,1238)+immagine(C,al,1)+''.join(brush(P,1.7,.5,.5,op=.6,mn=.02) for P in RU_)
    for k,((P_,w),l_) in enumerate(zip(F,(17,18,17,14,19))):s+=unghia_p(P_,w*.86,l_,.90,1240+k)
    return s
PEZZI=[tuta,acqua,alghe_:=lambda:dentro(alghe(),0),capelli_dd:=lambda:dentro(capelli_d(),INC),testa_p,capelli_a,pesce,velo,vetro,gabbia,ghiera,cima,braccio,polso_d,mano_p,polsino]
ORDINE=[14,0,4,9,5,10,12,3,11,8,2,7,6,15,13,1]
def fai(k):random.seed(1319+k);_n[0]=1200000+k*1000;return PEZZI[k]()
if __name__=='__main__':
    from multiprocessing import Pool
    F=[int(q) for q in sys.argv[1:]];O=[k for k in ORDINE if not F or k in F]
    with Pool(4) as p:r=dict(zip(O,p.map(fai,O,1)))
    scrivi('ilpalombaro',''.join(r[k] for k in sorted(r)))
