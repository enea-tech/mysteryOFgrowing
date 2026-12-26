# I semi delle piante della Tana, uno diverso per pianta, e la bustina che lasciano i clienti. Viola Notte: guscio tigrato con uno spicchio di luna aperto dentro.
# Brace Lenta: carbone che cova. Occhio Pigro: una noce con la palpebra pesante. La bustina e' carta da pacchi cucita con lo spago: aperta, caccia la lingua, e il seme e' li' sopra
import sys
from resina import *
from resina import _n
from valvola import pezzo,liscio,GHI,OTT
def guscio(cx,cy,rx,ry,g,sp=.40):   # seme: tondo sotto, a punta sopra. X,Y = assi del seme, lo = longitudine, W = da assi a foglio
    c,s_=math.cos(math.radians(g)),math.sin(math.radians(g));X=(XX-cx)*c+(YY-cy)*s_;Y=-(XX-cx)*s_+(YY-cy)*c;v=np.clip(Y/ry,-1,1)
    X=X-16*np.sin(v*2.2)+rm_(90,11)*3;w=np.maximum(rx*np.clip(1-v*v,0,1)**(.5+sp*np.clip(-v,0,1)**1.5),.5);m=np.clip(np.minimum(w-np.abs(X),(1-np.abs(Y/ry))*ry)+.5,0,1);m=np.clip((sfoca(m,3)-.5)*4+.5,0,1);u=np.clip(X/w,-1,1)
    return X,Y,np.arcsin(u),w,m,np.sqrt(np.clip(1-u*u,0,1))*(w/rx)**.85*rx*.80,lambda x,y:(cx+(x+16*math.sin(max(-1,min(1,y/ry))*2.2))*c-y*s_,cy+(x+16*math.sin(max(-1,min(1,y/ry))*2.2))*s_+y*c)
def gocce(L,z=3):   # macchie tonde un po' storte: (x,y,r)
    im=Image.new('L',(N*z,N*z),0);d=ImageDraw.Draw(im);R=random.Random(len(L))
    for x,y,r in L:d.polygon([((x+math.cos(a/9*6.283)*r*(1+R.uniform(-.16,.16)))*z,(y+math.sin(a/9*6.283)*r*(1+R.uniform(-.16,.16)))*z) for a in range(9)],fill=255)
    return np.asarray(im.resize((N,N),Image.BOX),np.float32)/255
def filo_(P,w,a=.1,b=.5):   # crepa: sottile, irregolare, si perde. Torna la maschera e la distanza
    s,d,t,z=lin(P,w*3+12);o=np.zeros((N,N),np.float32);q=w*punta(t,a,b)*(1+.35*rm_(7,int(w*9)+3)[s]);o[s]=np.clip(q-d+.5,0,1);return o
agg=lambda C,c,k:C+(1-C)*np.clip(k,0,1)[...,None]*esa(c)   # luce che si aggiunge
def posa(H,m,C,seme,w=17):   # contorno a china e colore gia' fatto
    return contorno(m,w,seme)+immagine(orla(C,m),np.clip(sfoca(m,1)*1.25-.12,0,1))
def orla(C,m):k=(1-sm(.58,.97,sfoca(m,4)))[...,None];return C*(1-k)+esa(INK)*k
# ═══ VIOLA NOTTE
def viola():
    X,Y,lo,w,m,H,W=guscio(600,612,372,486,17);b,i=squame(92,201,.52,1.75,.10,lo*300,Y);gr=np.clip(.42+rm_(46,207)*.34,.08,1);ve=(1-sm(.10*gr,1.25*gr,b))*sm(.05,.35,gr)
    H=H+rm_(26,202)*3-ve*4+7*np.exp(-((lo-1.02)/.045)**2)-6*np.exp(-((lo-1.14)/.05)**2)   # la costura del guscio
    d1=np.hypot(X+44,Y-34);d2=np.hypot(X-58,Y-2);e=np.minimum(178-d1,d2-160)+rm_(9,203)*2.2;cre=np.clip(e+.5,0,1);cre=np.clip((sfoca(cre,1.5)-.5)*2.4+.5,0,1)
    CR=[filo_([W(*p) for p in P],q,.02,.75) for P,q in(([(26,-124),(60,-196),(52,-250),(92,-318)],7),([(60,-196),(108,-226),(130,-272)],5),([(38,196),(84,250),(76,306),(116,352)],7),([(84,250),(132,262),(166,300)],4.5),([(-214,60),(-262,40),(-290,64)],5))];ck=np.clip(sum(CR),0,1)
    H=H+11*np.exp(-((e+9)/8)**2)*(e<4)-46*sm(-2,26,e)*cre-6*sfoca(ck,1.5)
    p=fondi(('#d6c0ff','#6b45ab','#1a0b36'),('#a98ae6','#432578','#12062a'),np.clip(i*1.1-.05,0,1));p=fondi(p,('#3e2064','#180a32','#070212'),np.clip(ve+.55*sm(.80,.95,i)*sm(.1,.6,b),0,1)*.94);p=fondi(p,('#e8d8f0','#a88cc0','#3c2450'),np.exp(-((lo-1.02)/.05)**2)*.7);p=fondi(p,('#f0d8a0','#a0744a','#38201c'),np.clip(sm(-ry_(.84),-ry_(1.),Y)*1.2+rm_(14,204)*.12,0,1)*.75)
    C=luci(riempi(H,m,4),p,base=.33,forza=.66,cavo=.035,bagno=.62,luc=26,viola=.30)
    al=np.clip(sfoca(cre,16)*.9+sfoca(cre,60)*1.0+sfoca(ck,9)*1.5,0,1)*(1-cre);C=agg(C,'#a87cff',al*.50)
    z=sm(0,40,e);G=rampa(('#fffbe8','#e6ccff','#5a2ea8'),np.clip(.14+z*.80+rm_(12,205)*.05,0,1));C=C*(1-cre[...,None])+G*cre[...,None];C=C*(1-ck[...,None]*.95)+esa('#f0dcff')*ck[...,None]*.95
    st=gocce([(*W(x,y),r) for x,y,r in((150,-60,4),(196,30,3),(120,96,2.6),(-120,-190,3),(-30,-300,3.4),(206,140,3.4),(-150,300,3),(30,380,2.6),(-236,-60,2.4),(100,-160,2.6),(180,-140,2.4))]);C=agg(C,'#fff6ff',np.clip(st+sfoca(st,5)*2.2,0,1)*.95)
    return posa(H,m,C,206)+china_(W,rx=372,ry=486)
ry_=lambda k:486*k
# ═══ BRACE LENTA
def brace():
    X,Y,lo,w,m,H,W=guscio(600,630,366,470,-13);b,i=squame(178,317,1.,1.12,.05,lo*330+rm_(13,310)*5,Y+rm_(13,311)*5);ang=i*40
    b2,i2=squame(70,331,1.,1.,.06,lo*330+rm_(9,312)*3,Y+rm_(9,313)*3);la=np.clip(.30+.16*rm_(50,314),.10,.8);k1=1-sm(.0,la,b);k2=(1-sm(.0,.20,b2))*np.clip(rm_(60,303)*.8-.1,0,1)
    cal=np.clip(.66+rm_(80,304)*.22+.30*sm(-260,240,Y)-.25*sm(-150,-420,Y),.16,1)   # dove cova di piu'
    H=H+30*sm(0,.9,b)**.6+((i-.5)*(np.cos(ang)*X+np.sin(ang)*Y))*.10+np.abs(rm_(16,305))*5-9*k2-10*k1
    p=fondi(('#7c7078','#2b252c','#080609'),('#5a505a','#1c1720','#050407'),np.clip(i*1.2-.1,0,1));ce=np.clip(sm(.45,1.25,rm_(30,306)*.42+.62*(-(X*.6+Y)/420)+.22)*sm(.25,.95,b),0,1);p=fondi(p,('#ece4e2','#a0949a','#3a3038'),ce*.80)
    C=luci(riempi(H,m,4),p,base=.30,forza=.68,cavo=.034,bagno=.30,luc=22,viola=.22)
    he=np.clip(k1*cal*1.25+k2*cal*.55,0,1);C=agg(C,'#ff5a14',np.clip(sfoca(he,18)*.95+sfoca(he,50)*.55,0,1)*.60)
    E=rampa(('#fff6b0','#ff7d1e','#7c1206'),np.clip(he**1.3*1.12-.06+rm_(6,308)*.05,0,1));q=np.clip(sm(.10,.55,he),0,1)[...,None];C=C*(1-q)+E*q
    s=''
    for P,wd,op in(([(486,186),(466,150),(494,116),(474,82),(500,46)],36,.72),([(590,214),(616,172),(590,134),(612,96)],26,.6)):   # il fumo: due fili, uno piu' pigro dell'altro
        h,t,T,S=tubo_h(P,lambda t:wd*(.55+.7*t),1.);z=np.clip((1-S*S),0,1)*t*sm(0,.12,T)*(1-sm(.62,1,T));s+=tinta_('#cdbfd8',sfoca(z,5)*op)+tinta_('#120c14',sfoca(np.exp(-((S-.82)/.16)**2)*t*sm(.05,.3,T)*(1-sm(.6,1,T)),1.6)*.62)
    s+=posa(H,m,C,309);sc=gocce([(398,206,8),(560,138,7),(652,196,9),(706,150,5),(774,262,7),(346,268,5)]);return s+tinta_('#ff7a1c',np.clip(sfoca(sc,9)*1.5,0,1)*.8)+tinta_('#ffe48a',sc)
# ═══ OCCHIO PIGRO
def pigro():
    X,Y,lo,w,m,H,W=guscio(600,612,384,480,9,.30);ox,oy=W(-26,40);a,ha,hb=214,34,92
    ex=(XX-ox)/(a*1.10);ey=(YY-oy)/(a*(.74+.12*sm(oy+40,oy-40,YY)));q=np.maximum(np.hypot(ex,ey),.35);ps=(lo-math.asin(-26/384))*1.0*(1-sm(3.2,1.0,q)*np.clip(1/q**2,0,1))   # come l'acqua attorno a un sasso: le righe del legno si aprono e fanno palpebra
    ri=.5+.5*np.sin(ps*21+rm_(60,401)*.55);k=sm(1.75,.86,q+rm_(30,405)*.05);g=q
    H=H+(ri**.6*10-4)*(1-.80*k)+rm_(20,402)*2.0+66*np.exp(-(q/1.18)**2.6);H=H+5*np.exp(-((lo-1.12)/.05)**2)*(1-k)
    for z,am in((1.55,9),(2.35,7),(3.3,4.5)):   # la palpebra di sopra ha sonno da anni
        e=(oy-YY)/(ha*z)-np.sqrt(np.clip(1-((XX-ox)/(a*(1.04+.05*z)))**2,0,1));H=H-am*np.exp(-(e/(.16/z**.4))**2)*sm(oy-2,oy-26,YY)*np.exp(-((XX-ox)/(a*.98))**4)
    for z,am in((1.24,8),(1.52,6),(1.84,4)):   # borse
        e=(YY-oy)/(hb*z)-np.sqrt(np.clip(1-((XX-ox)/(a*(.99+.05*z)))**2,0,1));H=H-am*np.exp(-(e/.055)**2)*sm(oy+2,oy+30,YY)*np.exp(-((XX-ox)/(a*.90))**4)
    H=H+14*np.exp(-(((YY-(oy-ha*1.15*np.sqrt(np.clip(1-((XX-ox)/a)**2,0,1))))/13)**2))*np.exp(-((XX-ox)/(a*.96))**6)   # orlo della palpebra
    p=fondi(('#e6c98a','#8f6a34','#2a1612'),('#b8c070','#5c6a2c','#1a1c10'),np.clip(rm_(70,403)*.4+.30,0,.8));p=fondi(p,('#6a4a28','#38220f','#120a08'),(1-ri)**2*.78*(1-.55*k));p=fondi(p,('#d0b0f4','#7449a6','#220f38'),np.clip(k*1.05,0,1));p=fondi(p,('#e8a0b4','#8c4470','#2a0e2c'),np.exp(-((g-.72)/.22)**2)*sm(oy,oy+40,YY)*.60);mc=gocce([(*W(x,y),r) for x,y,r in((-230,-150,9),(-200,-196,6),(-256,-100,5),(150,-250,8),(118,-290,5),(214,300,9),(180,344,6),(236,262,5),(-120,380,7),(-88,404,4))]);p=fondi(p,('#5a3c1e','#2e1a0e','#0e0706'),mc*.8)
    C=luci(riempi(H,m,4),p,base=.34,forza=.64,cavo=.036,bagno=.5,luc=26,viola=.22);s=posa(H,m,C,404)
    s+=occhio(ox,oy,a,ha,hb,(8,8),92)
    for u,dx,dy,l in((-.92,-46,-6,1),(-.76,-40,-20,.9),(1.0,50,-14,1),(.84,40,-28,.9)):   # poche ciglia, solo agli angoli: il resto le ha perse a forza di dormire
        x=ox+u*a;y=oy-ha*math.sqrt(max(0,1-u*u));s+=brush([(x,y),(x+dx*.5,y+dy*.25+5),(x+dx,y+dy)],13,.02,.95)
    return s+china_(W,rx=384,ry=480,n=16)
def china_(W,rx,ry,n=19):   # tratteggio sul lato in ombra, come nelle piante
    f=lambda q,k:W(math.cos(math.radians(q))*rx*k,math.sin(math.radians(q))*ry*k*.98);A=[f(q,.965) for q in(-14,8,30,52,72)];B=[f(q,.80) for q in(-10,10,30,50,68)];return hatch(A,B,n,9,.05,lo=.35,hi=.95)
def occhio(cx,cy,w,ha,hb,look,r):   # iride d'ambra come quella della pianta, tagliata a meta' dalla palpebra
    P=[(cx-w,cy+6),(cx-w*.55,cy-ha*.80),(cx,cy-ha),(cx+w*.55,cy-ha*.82),(cx+w,cy-4),(cx+w*.6,cy+hb*.74),(cx+w*.05,cy+hb),(cx-w*.55,cy+hb*.80)];m=masc(cr(P,True,10));ix,iy=cx+look[0],cy+look[1];d=np.hypot(XX-cx,YY-cy);H=np.sqrt(np.clip(1-(d/(w*1.25))**2,0,1))*w
    k=np.hypot(XX-ix,YY-iy);a=np.arctan2(YY-iy,XX-ix);q=k/r;fi=.5+.5*np.sin(a*27+rm_(6,411)*1.5);ir=1-sm(.95,1.02,q);p=fondi(('#fff4d2','#d8c0a0','#6a3c5a'),('#ffaaa0','#b84458','#4a1030'),np.clip(sm(w*.60,w*1.0,np.abs(XX-cx))*.8+rm_(5,412)*.06,0,1))
    p=fondi(p,('#ffd878','#d0801e','#4a1c0c'),ir);p=fondi(p,('#fff2a8','#f0ac30','#6a2c0c'),ir*np.clip(1-np.abs(q-.46)/.22,0,1)*(.35+.65*fi));p=fondi(p,('#7a3a14','#3c1608','#120604'),ir*np.clip(sm(.70,.98,q)*(.6+.4*fi),0,1));p=fondi(p,('#120818','#08040c','#020104'),np.clip((.40-q)*r+.5,0,1))
    up=cy-ha*np.sqrt(np.clip(1-((XX-cx)/w)**2,0,1));C=luci(H,p,base=.50,forza=.46,cavo=.02,bagno=.45,luc=40,scuro=.58*np.exp(-np.clip(YY-up,0,200)/(hb*.26))+.14*sm(w*.5,w,np.abs(XX-cx)));s=contorno(m,9,413)+immagine(C,m,1);R=random.Random(4)
    for z in(-1,1):
        for i in range(6):y=cy+(i-1.2)*hb*.17;s+=brush([(cx+z*w*.93,cy+4+(i-3)*2),(cx+z*w*.76,y*.6+cy*.4+R.uniform(-4,4)),(ix+z*r*1.16,y+R.uniform(-5,5))],4,.05,.7,'#a82c48',.75)
    return s+sf(ix-r*.40,iy+r*.10,r*.17,r*.12,'#ffffff',.96,0)+sf(ix+r*.36,iy+r*.52,r*.09,r*.07,'#ffe8c0',.8,0)
# ═══ LA BUSTINA: carta da pacchi, usata dieci volte. X_,Y_ = assi della busta
KR=('#ecca96','#a8794a','#38201e');KD=('#c89a66','#6e4630','#1c0f16');SP_=('#ff8a70','#a8242c','#2c0612');IV=('#6a3e9a','#371860','#140626');LI=('#ffb0be','#c24a72','#3c0c2a')
GB=-4.;_c,_s=math.cos(math.radians(GB)),math.sin(math.radians(GB));BX,BY=600,640;X_=(XX-BX)*_c+(YY-BY)*_s;Y_=-(XX-BX)*_s+(YY-BY)*_c;Q_=lambda x,y:(BX+x*_c-y*_s,BY+x*_s+y*_c)
def bordo_(P,seme,j=2.2):   # lato di carta: dritto, ma mai del tutto
    R=random.Random(seme);o=[]
    for (a,b),(c,d) in zip(P,P[1:]+P[:1]):
        n=max(2,int(math.hypot(c-a,d-b)/22))
        for i in range(n):o.append(Q_(a+(c-a)*i/n+(R.uniform(-j,j) if i else 0),b+(d-b)*i/n+(R.uniform(-j,j) if i else 0)))
    return o
def carta(m,seme,semi_=(),alto=34,q=1.):   # stropicciata e poi stirata con la mano: facce piatte e creste vive, consumate dove la carta e' stata piegata piu' volte
    b1,i1=squame(168,seme,1.,1.1,.05,XX+rm_(24,seme+5)*7,YY+rm_(24,seme+6)*7);b2,i2=squame(72,seme+9,1.,1.,.05,XX+rm_(14,seme+7)*4,YY+rm_(14,seme+8)*4);H=gonfia(m,alto,500);f=sfoca(np.clip(rm_(120,seme+1)*.7+.6,.15,1.5),4)*q
    for i_,b,l in((i1,b1,168),(i2,b2,72)):H=H+sfoca((i_-.5)*l*.10+(1-sm(0,.30,b))*l*.030,2.2)*f
    H=H+9*np.abs(rm_(66,seme+2))+rm_(3,seme+3)*.35;cs=np.clip((1-sm(.02,.16,b1))*.95+(1-sm(.02,.14,b2))*.55,0,1)*np.clip(.6+rm_(40,seme+4)*.5,0,1)
    for x,y,r in semi_:
        X0,Y0_=Q_(x,y);d=np.hypot(XX-X0,(YY-Y0_)*.82);t=np.arctan2(YY-Y0_,XX-X0);H=H+34*np.exp(-(d/r)**2.6)+3.0*np.sin(t*7+x)*np.exp(-((d-r*1.35)/(r*.55))**2)
    p=fondi(KR,KD,np.clip(rm_(110,seme+3)*.30+.20+(i1-.5)*.30,0,.8));p=fondi(p,('#fdeccb','#dcb88a','#6a4438'),sfoca(cs,.8)*.70);p=fondi(p,('#8a5a3c','#4c2c22','#180a10'),np.clip(sfoca(1-m,18)*1.7-.05,0,1)*.70);fb=np.zeros((N,N),np.float32);R=random.Random(seme)
    for _ in range(34):   # fibre lunghe, non puntini
        x,y,a,l=R.uniform(300,900),R.uniform(180,1100),R.uniform(0,3.14),R.uniform(9,24);fb=np.maximum(fb,filo_([(x,y),(x+math.cos(a)*l*.5+R.uniform(-3,3),y+math.sin(a)*l*.5),(x+math.cos(a)*l,y+math.sin(a)*l)],1.5,.2,.4))
    return H,fondi(p,('#7a5236','#4a3022','#1c0e10'),fb*.6)
def timbro(L,w,seme,usura=.55):   # inchiostro di gomma: prende dove vuole
    o=np.zeros((N,N),np.float32)
    for P in L:
        S_,d,t,z=lin([Q_(*q) for q in P],w+8);f=np.zeros((N,N),np.float32);f[S_]=np.clip(w*(1+.10*rm_(16,seme+3)[S_])*np.minimum(1,.55+np.minimum(t,1-t)*7)-d+.5,0,1);o=np.maximum(o,f)
    return np.clip(sfoca(o,.8)*np.clip(usura+.95+rm_(12,seme)*.34+rm_(3,seme+1)*.16,0,1),0,1)
SEMI_=[[(-96,-52),(-122,-62),(-150,-48),(-146,-14),(-118,4),(-100,24),(-108,54),(-138,60),(-160,46)],[(-26,-56),(-62,-54),(-64,56),(-24,56)],[(-62,0),(-32,-2)],[(6,58),(12,-54),(42,10),(72,-56),(80,58)],[(118,-56),(120,58)]]
def scritta(x,y,g):
    c,s_=math.cos(math.radians(g)),math.sin(math.radians(g));T=lambda P:[(x+a*c-b*s_,y+a*s_+b*c) for a,b in P];return timbro([T(P) for P in SEMI_],15,521)+timbro([T([(-196,-92),(-40,-96),(158,-90),(164,0),(160,92),(0,95),(-198,91),(-194,0),(-196,-92)])],6,523,.35)
def spago(P,w,seme,omb=(5,9,6,.6)):   # filo cerato, ritorto
    h,t,T,S=tubo_h([Q_(*q) for q in P],lambda t:w,1.05);L_=sum(math.dist(a,b) for a,b in zip(P,P[1:]));h=np.maximum(h,0)+t*w*.13*np.sin(T*L_/w*3.6+S*2.0);return pezzo(h,t,SP_,seme,6,omb,q=2,base=.40,bagno=.75,luc=20)
def buco(x,y,r=11):a,b=Q_(x,y);return sf(a,b+1,r*1.5,r*1.3,'#3a2018',.55,2)+sf(a,b,r,r*.8,'#0c0610',1,0)
SEMB=((-128,330,50),(-10,372,46),(116,322,54),(186,214,40),(-196,226,40))
def corpo_b(su,seme):   # il davanti della busta, dal bordo su in giu'
    P=su+[(276,-40),(284,180),(302,330),(286,440),(150,462),(0,455),(-140,464),(-284,446),(-300,330),(-284,180),(-274,-40)];m=masc(bordo_(P,seme));H,p=carta(m,531,SEMB);tm=scritta(6,170,-7);p=fondi(p,IV,np.clip(tm,0,1)*.86)
    un=np.clip(1.25-np.hypot((X_+170)/96,(Y_-352)/70)+rm_(30,535)*.12,0,1)*.9;p=fondi(p,('#b08050','#6c4426','#1e0f10'),np.clip(un,0,1)*.7);return H,m,p
def denti(P,seme,giu=1,a=16,b=46):   # carta strappata a denti
    R=random.Random(seme);Q=[];x=P[0][0];f=lambda x:float(np.interp(x,[q[0] for q in P],[q[1] for q in P]));Q.append(P[0])
    while x<P[-1][0]-30:
        w=R.uniform(26,46);x2=min(P[-1][0],x+w);l=R.uniform(a,b)*(1 if abs(x+w/2)<205 else .5);t=x+w*R.uniform(.35,.65);Q+=[(t-w*.10,f(t)+giu*l*.72),(t+R.uniform(-3,3),f(t)+giu*l),(t+w*.12,f(t)+giu*l*.66),(x2,f(x2))];x=x2
    return Q
def chiusa():
    m0=masc(bordo_([(-272,-440),(0,-446),(272,-438),(276,-40),(284,180),(302,330),(286,440),(150,462),(0,455),(-140,464),(-284,446),(-300,330),(-284,180),(-274,-40)],541));H,p=carta(m0,531,SEMB);tm=scritta(6,170,-7);p=fondi(p,IV,np.clip(tm,0,1)*.86);un=np.clip(1.25-np.hypot((X_+170)/96,(Y_-352)/70)+rm_(30,535)*.12,0,1)*.9;p=fondi(p,('#b08050','#6c4426','#1e0f10'),np.clip(un,0,1)*.7)
    s=pezzo(H,m0,p,543,15,(16,22,18,.55),base=.40,forza=.62,bagno=.16,luc=18)
    E_=[(-276,-150),(-190,-96),(-90,-58),(0,-46),(96,-60),(194,-100),(278,-152)];F=[(-270,-442),(0,-448),(270,-440)]+[tuple(q) for q in cr(E_,False,6)][::-1];m=masc(bordo_(F,544,1.4));H,p=carta(m,551,(),26)
    L=[[(-166,-262),(-110,-222),(-36,-202),(40,-202),(112,-222),(168,-264)],[(-134,-272),(-66,-304),(4,-314),(76,-303),(138,-272)],[(-96,-262),(-46,-282),(6,-287),(58,-281),(102,-262)]]+[[(x,y),(x+dx*.6,y+l*.6),(x+dx,y+l)] for x,y,dx,l in((-136,-240,-30,34),(-92,-217,-22,42),(-34,-203,-9,47),(30,-203,7,47),(88,-216,20,42),(138,-242,30,34))]
    p=fondi(p,IV,np.clip(timbro(L,9.5,553)+timbro([[(-172,-330),(-84,-368),(8,-378),(102,-367),(176,-328)]],15,555),0,1)*.86);s+=pezzo(H,m,p,556,13,(6,20,13,.72),base=.42,forza=.62,bagno=.16,luc=18)
    fe=lambda x:float(np.interp(x,[q[0] for q in cr(E_)],[q[1] for q in cr(E_)]));R=random.Random(7)
    for i,x in enumerate(range(-222,223,63)):
        y=fe(x);d=(14,-10)[i%2]+R.uniform(-5,5);a,b=(x-d,y-40+R.uniform(-5,5)),(x+d,y+42+R.uniform(-5,5));s+=buco(*a)+buco(*b)+spago([a,((a[0]+b[0])/2+2,y-2),b],15,560+i)
    x,y=222,fe(222);s+=spago([(x-8,y+44),(x+34,y+74),(x+30,y+130),(x+58,y+176)],13,571)+spago([(x-10,y+44),(x+10,y+92),(x-14,y+150),(x+4,y+206)],13,572);a=Q_(x-8,y+46);d=np.hypot((XX-a[0])/27,(YY-a[1])/22);t=np.clip((1-d)*22+.5,0,1);return s+pezzo(np.sqrt(np.clip(1-d*d,0,1))*22+4*np.sin((XX-YY)*.34)*t,t,SP_,573,7,(5,9,6,.6),q=2,base=.40,bagno=.75,luc=20)
def aperta():
    m0=masc(bordo_([(-272,-430),(272,-428),(276,-40),(280,60),(-280,60),(-274,-40)],541));H,p=carta(m0,581);d=np.hypot(X_/250,(Y_+150)/110);C=luci(riempi(H,m0,3),fondi(p,('#7a2c4c','#30101f','#0a0308'),np.clip(1.45-d*.85,0,1)),base=.30,forza=.5,cavo=.03,bagno=.3);C=C*(1-np.clip(1.22-d,0,1)*.93)[...,None];s=ombra(m0,14,20,18,.5)+contorno(m0,15,582)+immagine(orla(C,m0),m0)
    su=[(-274,-128),(-190,-92),(-90,-66),(0,-58),(96,-68),(194,-94),(274,-130)];H,m,p=corpo_b(denti(su,17,-1),542);or_=np.clip(sfoca(1-m,9)*2.6-.5,0,1)*sm(-20,-60,Y_);p=fondi(p,('#fff6e2','#e4c8a4','#7a5648'),or_*.9);s+=pezzo(H,m,p,583,14,(4,8,8,.4),base=.40,forza=.62,bagno=.16,luc=18)
    # il lembo che si alza: sotto la stampa, l'occhio era vero
    E_=[(-274,-262),(-180,-226),(-90,-208),(0,-202),(92,-210),(184,-230),(274,-266)];F=[(-262,-502),(0,-510),(262,-500)]+denti(E_,23,1)[::-1];m=masc(bordo_(F,584,1.2));H,p=carta(m,551,(),26);ox,oy=Q_(0,-336);a,ha,hb=138,56,60;H=H+64*np.exp(-(np.hypot((XX-ox)/(a*1.16),(YY-oy)/(a*.74)))**3.);
    for z,am in((1.30,9),(1.62,7),(2.0,4)):
        for q in(-1,1):e=q*(YY-oy)/((ha if q<0 else hb)*z)-np.sqrt(np.clip(1-((XX-ox)/(a*(1.02+.08*z)))**2,0,1));H=H-am*np.exp(-(e/.10)**2)*sm(4,26,q*(YY-oy))*np.exp(-((XX-ox)/(a*.95))**4)
    or_=np.clip(sfoca(1-m,9)*2.6-.5,0,1)*sm(-300,-250,Y_);p=fondi(p,('#fff6e2','#e4c8a4','#7a5648'),or_*.9);LV=[(-150,-330),(-86,-378),(-4,-398),(80,-380),(148,-338)];p=fondi(p,IV,np.clip(timbro([LV]+[[(x,y),(x+dx*.6,y+l*.6),(x+dx,y+l)] for x,y,dx,l in((-136,-342,-34,-24),(-92,-374,-24,-34),(-36,-393,-10,-40),(28,-395,8,-40),(86,-377,22,-34),(136,-346,34,-24))],8.5,553)+timbro([[(-128,-306),(-60,-270),(4,-262),(70,-272),(132,-310)]],6,554,.4)+timbro([[(-176,-428),(-90,-462),(6,-471),(104,-460),(182,-424)]],13,555),0,1)*.86);p=fondi(p,('#d8a0a8','#8a4a5c','#2c1020'),np.exp(-((np.hypot((XX-ox)/(a*1.03),(YY-oy)/(ha*1.12))-1)/.13)**2)*.55);s+=pezzo(H,m,p,586,14,(6,18,14,.75),base=.42,forza=.62,bagno=.16,luc=18)+occhio(ox,oy,a,ha,hb,(4,14),52)
    for x,y in((-226,-60),(-170,-30),(-112,-14),(176,-28),(232,-58)):a_,b_=Q_(x,y);s+=buco(x,y,12)+brush([(a_-3,b_-6),(a_+2,b_-20),(a_-3,b_-34)],5,.02,.7,'#4c2c22',.9)
    s+=lingua();R=random.Random(5)
    for i,(x,y,l,v) in enumerate([(-216,-282,142,1),(-150,-262,92,-1),(158,-262,104,1),(222,-286,176,-1)]):   # lo spago strappato pende dal lembo, davanti al buio
        P=[(x,y),(x+v*3,y+l*.30),(x-v*7,y+l*.62),(x+v*5,y+l)];s+=buco(x,y,13)+spago(P,12.5,590+i,(9,13,7,.6));e=Q_(*P[-1])
        if i==3:d=np.hypot((XX-e[0])/24,(YY-e[1])/20);t=np.clip((1-d)*20+.5,0,1);s+=pezzo(np.sqrt(np.clip(1-d*d,0,1))*20+3.6*np.sin((XX-YY)*.36)*t,t,SP_,573,6,(7,11,6,.6),q=2,base=.40,bagno=.75,luc=20);e=(e[0]+2,e[1]+18)
        for k in(-1,0,1):s+=brush([(e[0],e[1]-5),(e[0]+k*5+v*2,e[1]+11),(e[0]+k*11+v*5,e[1]+25+R.uniform(-4,4))],7.5,.02,.8,INK)+brush([(e[0],e[1]-6),(e[0]+k*5+v*2,e[1]+10),(e[0]+k*11+v*5,e[1]+22)],3.8,.02,.8,'#d8503e')
    return s
def lingua_():
    P=[(-104,-150),(-112,-90),(-122,-20),(-134,60),(-140,130),(-122,196),(-74,240),(4,256),(80,240),(128,196),(144,128),(136,56),(122,-20),(112,-90),(104,-150)];m=masc(cr([Q_(*q) for q in P],True,10));H=gonfia(m,82,1500);R=random.Random(8);fu=sfoca(gocce([(*Q_(R.gauss(0,1)*62,R.uniform(-90,225)),R.uniform(2.6,4.4)) for _ in range(70)]),1.2);pa=np.clip(rm_(3.2,611)*.6-.25,0,1)+fu*1.1
    x=X_-6*np.sin(Y_/60);co=np.exp(-(np.hypot((X_-2)/104,(Y_-128)/96))**2.6);H=H-13*np.exp(-(x/15)**2)*(1-co)*sm(250,150,Y_)-44*co+16*np.exp(-((np.hypot((X_-2)/124,(Y_-128)/116)-1)/.16)**2)*sm(60,200,Y_)+pa*1.9+2.2*np.sin(Y_/15+np.abs(X_)*.03+rm_(20,612)*1.4)*np.clip(np.abs(X_)/120,0,1)*(1-co)+6*rm_(40,619)
    p=fondi(LI,('#e09af0','#7e3aa0','#240a34'),np.clip(sm(40,250,Y_)*.75+rm_(34,613)*.18,0,1));p=fondi(p,('#ffd6d8','#e08aa0','#6a2444'),np.clip(fu*.38+pa*.16,0,1));p=fondi(p,('#a83a68','#6a1c48','#28081e'),np.exp(-(x/11)**2)*(1-co)*.6);p=fondi(p,('#5a1838','#30081e','#0c020a'),sm(-36,-128,Y_));return H,m,p,co
def lingua():   # esce dal buio, passa sopra i denti e si piega a cucchiaio
    H,m,p,co=lingua_();s=pezzo(H,m*sm(-166,-120,Y_),p,614,14,(8,26,17,.78),dove=sm(-120,-70,Y_),q=4,base=.37,forza=.64,cavo=.034,bagno=.95*sm(-90,-10,Y_),luc=24,viola=.22,scuro=.62*sm(0,-116,Y_)+.14*co);a=Q_(4,196)
    d=masc(cr([Q_(*q) for q in [(24,236),(44,236),(42,290),(48,334),(52,364),(39,382),(23,370),(24,340),(30,296)]],True,8));g_=pezzo(gonfia(d,15,120,2),d,('#f4fbff','#a8b4e0','#4c3a78'),615,5,(4,8,5,.5),q=2,bagno=.95,luc=18);return g_+s+sf(a[0],a[1],82,20,'#2a0620',.62,3)
def zolla():   # la terra che copre il fondo del seme, quando e' appoggiato nel vaso
    P=[(330,660),(352,622),(402,600),(446,612),(486,584),(540,596),(588,574),(640,594),(690,584),(736,612),(786,604),(838,628),(866,664),(820,694),(700,706),(560,710),(420,702)];m=masc(cr(P,True,8));b,i=squame(30,701,1.,.7,.05,XX+rm_(9,702)*4,YY+rm_(9,703)*4);H=gonfia(m,40,400,3)+15*sm(0,.9,b)**.6+rm_(7,704)*1.6;p_=fondi(('#b07a50','#5c3a28','#1a0d10'),('#8a5a3c','#3e2620','#12080c'),np.clip(i*1.3-.1,0,1));p_=fondi(p_,('#e8c890','#a87c4c','#40261c'),(i>.90)*sm(.1,.5,b)*.8)
    return pezzo(H,m,p_,705,20,None,q=3,base=.40,forza=.62,bagno=.12,luc=16)
VERS={'seme-zolla':zolla,'bustina':chiusa,'bustina-aperta':aperta,'seme-viola':viola,'seme-brace':brace,'seme-occhio':pigro}
def una(n):random.seed(2020);_n[0]=160000;scrivi(n,VERS[n]())
if __name__=='__main__':
    from multiprocessing import Pool
    with Pool(3) as p:p.map(una,sys.argv[1:] or list(VERS),1)
