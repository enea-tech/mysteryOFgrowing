# Il Cactus di Gesso (Luna Storta): sotto la polvere c'era un vuoto a forma di persona; l'hanno riempito di gesso per sapere chi era. Il gesso ha preso, e poi ha continuato a crescere.
# E' un calco: ha la bava dello stampo, la garza, il gesso colato dalla bocca. Le spine sono i ferri dell'armatura che bucano la pelle e la rigano di ruggine. Dove si e' rotto si vede che dentro il vuoto c'e' ancora, con le sue stelle, e guarda fuori.
# Il vaso e' un casco da astronauta rovesciato. python3 gesso.py -> strati/gesso.svg
import sys
from crateria import *
import luna_pezzi,muschio
nero=muschio.nero;LETT=luna_pezzi.LET
LETT.update({'V':[[(0,0),(.48,1),(.95,0)]],'U':[[(.04,0),(.02,.62),(.24,.98),(.70,.98),(.92,.62),(.92,0)]]})
GESSO=('#f3eee4','#a8a1b2','#31284a');GIALLO=('#f0e2c0','#a08a76','#352634');ALLU=('#e8eaf2','#8c8ea6','#24213c');ORO=('#fff2b8','#d08e2e','#3c1a10');RUGGI=('#f0a058','#a04820','#2e0e10');NOTTE=('#9a7cf0','#2e2068','#08050f')
BO=[(546,592),(562,566),(598,554),(638,560),(664,582),(670,616),(650,646),(608,656),(566,650),(546,624)]
def labbra():   # quanto sporge il labbro attorno alla bocca (0..1)
    q=cr(BO,True,8);sg,d,t,z=lin(q+q[:1],40,1,False);L=np.zeros((N,N),np.float32);x,y=XX[sg],YY[sg];g=np.arctan2(y-606,x-608);w=9+np.where(y>606,17,15)*np.abs(np.sin(g))**1.3-3.5*np.exp(-((x-606)/7)**2)*(y<606);L[sg]=np.where(d<w,np.sin(np.pi*np.clip(d/w*.86+.14,0,1))**.75,0);return L
def alone(x,y,rx,ry,c,op):r=((XX-x)/rx)**2+((YY-y)/ry)**2;m=np.clip(np.exp(-r*2.2)*op,0,1);m=np.where(m<.012,0,m-.012);return immagine(np.zeros((N,N,3),np.float32)+esa(c),m)
def grana_(seme,k=1.):return (rm_(9,seme)*1.3+rm_(3.4,seme+1)*1.1+rm_(1.6,seme+2)*.6)*k
# ═══ IL VUOTO: lo stesso dappertutto, nel viso, nel braccio rotto, nei petali
_v=None
def vuoto():
    global _v
    if _v is None:
        n=np.clip(.30+.20*rm_(46,1500)+.12*rm_(18,1501)+.05*rm_(7,1502),0,1);C=rampa(NOTTE,n*.62);t=np.clip(.35*rm_(60,1503)-.1,0,.5)[...,None];_v=C*(1-t)+esa('#1c5a78')*t*(.35+n[...,None])
    return _v
def stelle(P,n,seme,r=(1.2,3.2)):   # puntini, e qualcuna a quattro punte come nel cielo
    R=random.Random(seme);xs,ys=zip(*P);s='';D=dentro(P);k=0
    while k<n:
        x,y=R.uniform(min(xs),max(xs)),R.uniform(min(ys),max(ys))
        if not D(x,y):continue
        k+=1;a=R.uniform(*r)
        if k%5==1:a*=2.6;s+=f'<path d="M{x:.1f} {y-a:.1f}Q{x:.1f} {y:.1f} {x+a:.1f} {y:.1f}Q{x:.1f} {y:.1f} {x:.1f} {y+a:.1f}Q{x:.1f} {y:.1f} {x-a:.1f} {y:.1f}Q{x:.1f} {y:.1f} {x:.1f} {y-a:.1f}Z" fill="#fff6dc"/>'
        else:s+=f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{a:.1f}" fill="{R.choice(("#ffffff","#d8d0ff","#ffeec0"))}"/>'
    return s
def dentro(P):
    def f(x,y):
        c=False
        for (a,b),(d,e) in zip(P,P[1:]+P[:1]):
            if (b>y)!=(e>y) and x<(d-a)*(y-b)/(e-b)+a:c=not c
        return c
    return f
# ═══ IL CORPO: testa, collo a coste, due braccia. Una pelle sola
TE=[(628,176),(686,184),(736,212),(772,256),(795,312),(801,372),(789,424),(795,466),(784,516),(752,560),(736,612),(712,660),(668,692),(610,706),(552,698),(506,670),(480,622),(462,566),(428,520),(410,468),(416,424),(402,370),(407,308),(434,250),(476,208),(530,184),(580,175)]
COR=([(606,620),(602,720),(598,812),(600,926)],lambda t:float(np.interp(t,[0,.22,.42,.62,.80,1],[178,176,196,252,262,248])))
BR1=([(560,808),(462,824),(366,802),(304,734),(296,650),(302,566)],lambda t:float(np.interp(t,[0,.2,.5,.85,1],[122,112,108,104,92])))
BR2=([(640,786),(742,802),(832,780),(884,718),(896,664)],lambda t:float(np.interp(t,[0,.3,.7,1],[126,112,106,104])))
COS=((6,.2618),(4,.3927),(4,.3927))   # quante coste, e dove cade la prima valle
OCS,OCD=(520,392),(684,392)
def off(P,W,t,u):C_=cr(P,False,14);a,b=at(C_,max(0,t-.01)),at(C_,min(1,t+.01));l=math.dist(a,b);c=at(C_,t);z=W(t)/2*u;return (c[0]-(b[1]-a[1])/l*z,c[1]+(b[0]-a[0])/l*z)
BUCO=[(640,214),(664,232),(670,262),(704,274),(716,306),(750,322),(748,360),(768,388),(752,424),(762,452),(734,474),(726,508),(700,528),(688,494),(660,482),(650,448),(622,432),(634,398),(616,368),(638,338),(620,304),(638,278),(622,246)]
CREPE=(([(640,214),(632,196),(644,176)],5.4),([(762,452),(780,470),(776,500)],4.6),([(700,528),(706,556),(692,578),(702,602)],6),([(692,578),(674,590)],3.8),([(616,368),(596,360),(588,340),(566,334)],5),([(588,340),(596,322)],3.4),([(716,306),(736,288),(738,268)],4),([(750,322),(772,318),(786,330)],3.8),([(622,432),(604,444)],4))
PIEG=(([(554,494),(520,522),(496,560),(498,604)],6.4,17,8),([(652,496),(676,524),(700,566),(704,606)],6.4,17,-8),([(564,430),(542,442),(508,442),(480,428)],5,13,-6),([(546,456),(516,458),(492,448)],4.2,9,-4),([(466,374),(452,364),(438,368)],4.2,10,-4),([(466,394),(448,396),(434,406)],4.2,10,-4),([(596,346),(590,364),(596,380)],4.6,12,4),([(470,316),(516,300),(560,308)],5,12,5),([(486,282),(530,268),(580,278)],4.6,11,5),([(446,486),(450,520),(466,552)],4.6,12,4),([(764,496),(758,528),(742,556)],4.4,10,-5))
BAVA=[(574,176),(580,240),(572,300),(578,352),(566,410),(572,470),(560,520),(568,556)],[(572,652),(578,706),(570,780),(576,860),(572,930)]   # dove si chiudevano le due meta' dello stampo
FASCE=(([(496,752),(560,784),(636,774),(686,740)],30),([(500,790),(584,814),(650,804),(700,778)],24),([(242,716),(294,692),(352,698)],28),([(244,676),(298,652),(348,660)],24))   # garza: (linea, larghezza)
# le spine: (x, y, direzione, quante, lunghezza)
SPI=((602,846,85,3,30),(548,832,120,3,30),(660,836,62,3,30),(604,752,95,2,26),(256,776,200,3,34),(248,612,180,3,34),(347,602,0,3,32),(298,730,250,3,28),(296,606,270,2,26),(420,786,262,3,32),(398,852,100,3,30),(520,756,215,2,26),(802,848,75,3,32),(784,744,265,3,30),(930,746,10,3,32),(884,742,300,2,24),(692,752,300,2,26),(404,300,190,3,34),(430,244,215,3,34),(488,200,240,3,32),(780,270,325,3,34),(806,356,0,3,32),(400,452,180,2,28),(560,216,250,2,24),(738,216,305,2,28))
_f=None
def forma():
    global _f
    if _f is not None:return _f
    md=masc(cr(TE,True,5));Hd=gonfia(md,104,2400);V=np.zeros((N,N),np.float32)
    for v in(-1,1):
        X=lambda x:602+v*(x-602);bozza(V,X(690),350,58,15,24,-6*v,2.4);bozza(V,X(682),392,58,38,-42,0,2.6);bozza(V,X(738),486,42,32,26,18*v);bozza(V,X(706),584,34,46,-24,-10*v);bozza(V,X(629),482,16,16,24,0,2.4)
    Hq,mq,tq,uq=tubo_h([(600,340),(596,400),(602,456),(603,530)],lambda t:38+50*min(1,t*1.35),1.);V+=np.where(mq>.01,np.clip(1-uq*uq,0,1)**1.6*(36+26*np.clip(tq*1.3,0,1))*sm(0,.26,tq)*sm(.98,.74,tq),0);bozza(V,602,470,31,25,44,0,2.4);bozza(V,604,606,88,60,12,0,3.);bozza(V,604,686,52,17,20,0,2.4);LB=labbra();V+=LB*15*(1-.0*V)
    bozza(V,OCS[0],OCS[1]-2,44,25,34,0,2.4);solco(V,[(OCS[0]-46,OCS[1]+4),(OCS[0]-24,OCS[1]+14),(OCS[0]+2,OCS[1]+18),(OCS[0]+26,OCS[1]+13),(OCS[0]+44,OCS[1]+2)],5.6,20,4,.1,.1)   # l'occhio chiuso
    for q,w,h,l in PIEG:solco(V,q,w,h,l,.15,.25)
    H=np.where(md>.02,Hd+V,-1e3).astype(np.float32);m=md.copy();T3=[]
    for n,((P,W),(c,_)) in enumerate(zip((COR,BR1,BR2),COS)):
        Ht,mt,T,S=tubo_h(P,W,.72,20);
        if n==2:e0,e1=off(P,W,.99,0),off(P,W,1,0);l=math.dist(e0,e1);mt=mt*np.clip(.5-((XX-e1[0])*(e1[0]-e0[0])+(YY-e1[1])*(e1[1]-e0[1]))/l,0,1)
        fi=np.arcsin(np.clip(S,-.999,.999));fo=sm(.26,.46,T) if n==0 else sm(.10,.24,T);r=np.sqrt(np.abs(np.cos(fi*c))+1e-4)-1;Ht=np.where(mt>0,Ht+(20 if n==0 else 15)*r*fo,-1e3);T3.append((mt,T,S,fo,r));H=somma(H,Ht,20 if n==0 else 26);m=np.maximum(m,mt)
    H=riempi(np.maximum(H,-60),m);ga=np.zeros((N,N),np.float32)
    for q,w in FASCE:   # strisce di garza: un gradino, e la trama
        sg,d,t,z=lin(q,w);k=np.clip((w/2-d+1.6*rm_(9,1530)[sg])/2.5,0,1)*punta(t,.02,.02);ga[sg]=np.maximum(ga[sg],k)
    H=H+ga*(5+.7*np.sin(XX*.95+YY*.22)+.7*np.sin(YY*1.0-XX*.2)+rm_(6,1531))
    for q in BAVA:sg,d,t,z=lin(q,14);H[sg]+=(9+4*np.sin(t*60)*np.sin(t*23))*np.exp(-(d/3.4)**2)*punta(t,.03,.05)
    # il gesso: bollicine d'aria, spatolate, granelli
    R=random.Random(8);bo=[]
    for _ in range(90):
        x,y,a=R.uniform(240,930),R.uniform(190,930),R.choice((2.4,3,3.4,4.4,6))
        if m[int(y),int(x)]>.9 and math.hypot(x-606,(y-606)*.85)>92:bo.append((x,y,a));w=np.s_[max(0,int(y)-14):int(y)+15,max(0,int(x)-14):int(x)+15];q=np.hypot((XX[w]-x)/a,(YY[w]-y)/(a*.85));H[w]+=-a*1.1*np.clip(1-q**2.4,0,1)+a*.3*np.exp(-((q-1.2)/.25)**2)
    H=H+(rm_(26,1510)*2.6+rm_(9,1511)*1.5+rm_(3.2,1512)*.9)*m;b=masc(BUCO);bs=sfoca(b,7)
    for q,w in CREPE:solco(H,q,w*1.1,24,0,.02,.6)
    H=H+5*np.exp(-((bs-.22)/.10)**2)*(1-b);_f=(H,m,md,T3,ga,b,bo);return _f
def ruggine():   # sotto ogni ferro un alone, e una riga che scende
    r=np.zeros((N,N),np.float32);R=random.Random(19);wx=rm_(26,1520)*3
    for x,y,a,n,l in SPI:
        e=R.uniform(26,92);w=R.uniform(3,5.4);dy=YY-y;r+=.95*np.exp(-((XX-x)**2+dy**2)/(2*8.5**2))+.80*np.exp(-((XX-x-wx-R.uniform(-3,3))/w)**2)*sm(-2,6,dy)*np.clip(1-dy/e,0,1)**.7
    x,y=OCS;dy=YY-y-16;r+=.9*np.exp(-((XX-x+14-wx*.8)/4.4)**2)*sm(-3,5,dy)*np.clip(1-dy/120,0,1)**.6   # e una dall'occhio
    return np.clip(r,0,1)
def corpo():
    H,m,md,T3,ga,b,bo=forma();oc=np.exp(-((XX-OCS[0])/60)**2-((YY-398)/36)**2);p=fondi(GESSO,SASSO,np.clip(.26+.30*rm_(54,1540)+.24*sm(620,900,YY),0,1));p=fondi(p,OLIVA,np.clip(.10+.30*rm_(40,1541)+.30*sm(560,860,YY)-.1*md,0,.55));p=fondi(p,GIALLO,np.clip(.42*ga,0,.8));p=fondi(p,('#d8b4b0','#7c5462','#2a1226'),np.clip(.80*labbra()*(1-b),0,.75));p=fondi(p,CARNE,np.clip(.30*oc+.22*np.exp(-((XX-603)/36)**2-((YY-486)/22)**2),0,.4))
    ru=ruggine();p=fondi(p,RUGGI,np.clip(ru*(.75+.2*rm_(5,1543)),0,.9));C=luci(H,p,base=.35,forza=.66,cavo=.040,seme=1542,viola=.24,bagno=.05,luc=18)
    C=C+(1-C)*(.22*np.exp(-((XX-594)/11)**2-((YY-442)/38)**2)+.20*np.exp(-((XX-594)/17)**2-((YY-466)/11)**2))[...,None]
    gi=np.maximum(0,YY-694+((XX-608)/100)**2*22);mc,T,S,fo,r=T3[0];bu=.42*np.exp(-(((XX-OCS[0])/60)**2+((YY-372)/25)**2)**1.3)+.34*sm(712,800,XX+rm_(20,1544)*8)*md+.34*np.exp(-((XX-498)/34)**2-((YY-592)/46)**2)+.36*np.exp(-((XX-708)/34)**2-((YY-592)/46)**2)+.20*np.exp(-((XX-604)/52)**2-((YY-520)/9)**2)+.70*np.exp(-(gi/44)**2)*mc*(1-md)+.62*sm(816,884,YY)*mc
    for n,(mt,T,S,fo,r) in enumerate(T3):bu=bu+mt*(1-md)*(fo if n else 1.)*(.34*sm(.15,.95,-S if n==0 else S if n==2 else np.where(T>.45,S,-S))+.45*np.clip(-r*1.1-.25,0,1)*fo)
    bu=bu+.40*np.exp(-((XX-462)/60)**2-((YY-874)/16)**2)
    return posa(C*(1-np.clip(bu,0,.80)[...,None]*(1-.25*esa('#5a4ab0'))),m,8.8,1545,(11,18,16,.64))
def segni():
    s='';R=random.Random(5);H,m,md,T3,ga,b,bo=forma()
    for q,w,h,l in PIEG:s+=brush(q,w*.96,.2,.45,INK,.95)
    s+=shape([(612,494),(624,486),(634,491),(627,500),(616,500)],'#0c050c')+shape([(592,495),(580,487),(570,492),(577,501),(589,500)],'#0c050c')+brush([(589,504),(603,510),(617,503)],4.4,.2,.2)+brush([(644,470),(651,483),(645,497),(634,503)],5,.2,.3)+brush([(561,472),(554,485),(560,498),(571,504)],5,.2,.3)+brush([(599,518),(597,530)],3,.1,.7)+brush([(613,517),(615,529)],3,.1,.7)
    # valli tra le coste
    for n,(P,W) in enumerate((BR1,BR2)):s+=''.join(brush([off(P,W,t,v*1.01) for t in np.linspace(.17,.97,14)],5,.1,.1) for v in(1,-1))
    for n,((P,W),(c,f0)) in enumerate(zip((COR,BR1,BR2),COS)):
        for j in range(3 if n==0 else 2):
            for v in(1,-1):
                u=math.sin(f0*(2*j+1))*v;t=(.40 if n==0 else .20)+R.uniform(0,.03);e=.93 if n==0 else (.92 if n==1 else .97)
                while t<e:
                    t1=min(e,t+R.uniform(.16,.34));q=[off(P,W,t+(t1-t)*i/5,u) for i in range(6)];s+=brush([(x+R.uniform(-1,1),y+R.uniform(-1,1)) for x,y in q],(6 if j<2 else 4.4)*R.uniform(.8,1.05),.18,.3,INK,.93);t=t1+R.uniform(.004,.02)
        for j in range(46 if n==0 else 40):   # tratteggio sul lato in ombra di ogni costa
            t=.30+j*.0145 if n==0 else .12+j*.021;u0=-1 if n==0 else 1 if n==2 else (-1 if t<.42 else 1)
            for a,l in((1.0,.20),) if j%2 else ((1.0,.26),(math.sin(f0),.16)):
                if t<.96:p,q,z=off(P,W,t,u0*a*(1.05 if a==1. and n else .985)),off(P,W,t+.006,u0*(a-l*.5)),off(P,W,t+.014,u0*(a-l*R.uniform(.7,1.2)));s+=brush([p,q,z],3.6,.03,.9,INK,.88)
    # la testa
    c=cr(TE,True,6);dx=sorted((y,x) for x,y in c if x>690);ys=[a for a,_ in dx];xd=[a for _,a in dx]
    for j in range(32):
        y=270+j*12.2;x=float(np.interp(y,ys,xd))-4;l=R.uniform(14,36)*(1 if j%3 else 1.3);s+=brush([(x,y),(x-l*.5,y+3),(x-l,y+9)],4,.03,.9)
    for j in range(11):y=440+j*20;x=float(np.interp(y,[424,468,520,566,622,670],[416,410,428,462,480,506]))+4;l=R.uniform(8,16);s+=brush([(x,y),(x+l*.5,y+3),(x+l,y+7)],3.4,.03,.9,INK,.85)
    s+=brush([(520,680),(552,697),(584,704),(612,706),(642,701),(670,691),(702,670)],7,.12,.12,INK,.96)
    # la bava dello stampo: due righe sottili e spezzate, una in luce una in ombra
    for q in BAVA:
        C_=cr(q,False);t=.02
        while t<.95:t1=min(.97,t+R.uniform(.05,.16));P=[at(C_,t+(t1-t)*i/3) for i in range(4)];s+=brush([(x+4.4,y) for x,y in P],2.8,.2,.3,INK,.80)+(brush([(x-4,y) for x,y in P],2.,.3,.3,INK,.45) if R.random()<.5 else '');t=t1+R.uniform(.01,.05)
    for x,y,a in bo:
        if a>3:s+=brush([(x+a*math.cos(g),y+a*.85*math.sin(g)) for g in np.linspace(-3.3,.25,7)],min(3.4,1.6+a*.2),.3,.3,INK,.85)
    # la garza: orli sfilacciati e trama accennata
    for q,w in FASCE:
        C_=cr(q,False);L=sum(math.dist(a,b_) for a,b_ in zip(C_,C_[1:]))
        for v in(1,-1):
            for t0,t1 in((.03,.30),(.32,.62),(.65,.97)):s+=brush([(lambda p,a,b_:(p[0]-(b_[1]-a[1])/math.dist(a,b_)*w/2*v,p[1]+(b_[0]-a[0])/math.dist(a,b_)*w/2*v))(at(C_,t),at(C_,max(0,t-.01)),at(C_,min(1,t+.01))) for t in np.linspace(t0,t1,6)],3.6 if v>0 else 2.6,.2,.3,INK,.88)
        for _ in range(int(L/9)):t=R.uniform(.03,.95);o=R.uniform(-.42,.42)*w;p,a,b_=at(C_,t),at(C_,max(0,t-.01)),at(C_,min(1,t+.02));l=math.dist(a,b_);d=((b_[0]-a[0])/l,(b_[1]-a[1])/l);x,y=p[0]-d[1]*o,p[1]+d[0]*o;e=R.uniform(4,9);s+=(brush([(x-d[0]*e,y-d[1]*e),(x+d[0]*e,y+d[1]*e)],2,.3,.3,INK,.6) if R.random()<.5 else brush([(x+d[1]*e*.7,y-d[0]*e*.7),(x-d[1]*e*.7,y+d[0]*e*.7)],2,.3,.3,INK,.6))
    for q,w in CREPE:s+=brush([q[0]]+[((a[0]+b_[0])/2+R.uniform(-1.5,1.5),(a[1]+b_[1])/2+R.uniform(-1.5,1.5)) if k_ else b_ for a,b_ in zip(q,q[1:]) for k_ in(1,0)],w+1,.05,.6)
    return clip_corpo(s)
def clip_corpo(s):return s
# ═══ L'OCCHIO CHIUSO: le ciglia sono fil di ferro
def occhio():
    x,y=OCS;L=[(x-46,y+4),(x-24,y+14),(x+2,y+18),(x+26,y+13),(x+44,y+2)];s=brush(L,9,.12,.12)+brush([(x-42,y-12),(x-20,y-24),(x+4,y-27),(x+28,y-22),(x+44,y-10)],4.4,.2,.3)+brush([(x-70,y-24),(x-52,y-40),(x-14,y-50),(x+20,y-46),(x+44,y-32)],8,.5,.18,INK,.95)
    for j in range(8):t=(j+.7)/8.4;a=at(cr(L,False),t);e=9+6*math.sin(j*2.1+1);q=[(a[0],a[1]+2),(a[0]-(.5-t)*10,a[1]+e*.6),(a[0]-(.5-t)*24+math.sin(j*3)*2,a[1]+e+5)];s+=brush(q,5,.1,.5,INK)+brush(q[:2]+[((q[1][0]+q[2][0])/2,(q[1][1]+q[2][1])/2)],1.9,.1,.5,'#d07838')
    return s
# ═══ I BUCHI: il gesso e' un guscio, dentro c'e' ancora il vuoto
def occhietto(x,y,a,h,v):   # due occhi nel buio, come nelle buche del paesaggio
    A=[(x-a,y+h*.25*v),(x-a*.4,y-h*.8),(x+a*.4,y-h*.75),(x+a,y-h*.2*v),(x+a*.4,y+h*.75),(x-a*.4,y+h*.8)];D=cr(A,True,6);m=masc(D);r=np.hypot((XX-x)/a,(YY-y)/h);return alone(x,y,a*2.7,h*3.4,'#ff9a20',.62)+contorno(m,3.4,1560)+immagine(rampa(('#fff6a8','#ffc828','#b04c08'),np.clip(1.15-r*.95,0,1)),m)+shape([(x+1,y-h*.86),(x+3.4,y),(x+1,y+h*.86),(x-1.6,y)],'#0a0408')+f'<circle cx="{x-a*.38:.1f}" cy="{y-h*.34:.1f}" r="1.900" fill="#fffef0"/>'
def buco():
    H,m,md,T3,ga,b,bo=forma();dx,dy=17,13;v=b*np.roll(np.roll(b,-dx,1),-dy,0);sp=b-v;R=random.Random(23)
    Hs=rm_(3,1561)*1.6+rm_(7,1562)*2.4;Cs=luci(Hs-XX*.45-YY*.30,fondi(GESSO,GIALLO,np.clip(.5+.3*rm_(9,1563),0,1)),base=.46,forza=.5,cavo=.08,seme=1564);Cs=Cs*(1-.35*np.clip(sfoca(1-b,4)*0+sm(.5,1.,sfoca(v,6)),0,1)[...,None]);s=immagine(Cs,b);C=vuoto().copy();om=np.clip(sfoca(np.roll(np.roll(1-b,10,0),8,1),9)*1.2,0,1);C=C*(1-.85*om[...,None]);vv=masc(cr([(a-0,b_-0) for a,b_ in BUCO],False,1)) if 0 else v;s+=contorno(vv*1.,3.4,1565)+immagine(C,vv)
    P=[(x-dx*.6,y-dy*.6) for x,y in BUCO];s+=clip(BUCO,clip([(x-dx,y-dy) for x,y in BUCO],stelle([(602+(x-602)*1+(-6 if x>690 else 6),y-8) for x,y in BUCO],26,31)))
    s+=clip(BUCO,occhietto(668,398,17,11,1)+occhietto(714,390,16,10.5,-1))
    # il fil di ferro dell'armatura attraversa il buco
    W=[(650,232),(660,282),(690,330),(682,352)];s+=brush(W,8.4,.05,.1,INK)+brush(W,4.2,.05,.12,'#a85424')+brush([(x-1,y-1) for x,y in W],1.6,.2,.3,'#f0b070',.9)
    W=[(742,470),(724,450),(700,446),(686,462)];s+=brush(W,8,.05,.1,INK)+brush(W,4,.05,.12,'#a85424')
    # l'orlo a china, spezzato
    q=BUCO+BUCO[:1]
    for a,c in zip(q,q[1:]):h=((a[0]+c[0])/2+R.uniform(-2,2),(a[1]+c[1])/2+R.uniform(-2,2));s+=brush([a,h,c],R.uniform(5,7.4),.08,.08,INK,.97)
    s+=''.join(f'<circle cx="{a:.1f}" cy="{c:.1f}" r="2.900" fill="{INK}"/>' for a,c in BUCO)
    for _ in range(18):   # fili di garza strappata sull'orlo
        i=R.randrange(4,len(BUCO)-1);a,c=q[i],q[i+1];t=R.random();x,y=a[0]+(c[0]-a[0])*t,a[1]+(c[1]-a[1])*t;g=math.atan2(392-y,690-x)+R.uniform(-.7,.7);l=R.uniform(8,20);w=[(x,y),(x+l*.5*math.cos(g),y+l*.5*math.sin(g)+1),(x+l*math.cos(g+.4),y+l*math.sin(g+.4)+2)];s+=brush(w,4.2,.1,.6,INK,.95)+brush(w,1.8,.1,.6,'#e8dcc0')
    return s
def moncone():   # il braccio rotto: un tubo di gesso, vuoto
    P,W=BR2;a,c=off(P,W,.999,-1),off(P,W,.999,1);x,y=(a[0]+c[0])/2,(a[1]+c[1])/2;g=math.atan2(c[1]-a[1],c[0]-a[0]);rx=math.dist(a,c)/2;co,si=math.cos(g),math.sin(g);R=random.Random(29);el=lambda k,q,o=0:[(x+rx*k*(1+q*math.sin(h*5+1)+q*.7*math.sin(h*9+2))*math.cos(h)*co-(rx*k*.40*(1+q*math.sin(h*7))*math.sin(h)+o)*si,y+rx*k*math.cos(h)*si+(rx*k*.40*(1+q*1.6*math.sin(h*7))*math.sin(h)+o)*co) for h in np.linspace(0,6.283,40)[:-1]]
    E,I=el(1.03,.05),el(.74,.06,3);m=masc(E);mi=masc(I);s=posa(luci(rm_(4,1570)*2+rm_(9,1571)*2-YY*.4,fondi(GESSO,GIALLO,np.clip(.35+.3*rm_(9,1572),0,1)),base=.50,forza=.5,cavo=.06,seme=1573),m,6.4,1574,None);C=vuoto()*(1-.55*np.clip(sfoca(np.roll(1-mi,7,0),5)*1.3,0,1)[...,None]);s+=contorno(mi,4,1575)+immagine(C,mi)+clip(I,stelle(I,9,37,(1.2,2.6)))
    for k in range(16):h=R.uniform(0,6.28);p,q=(lambda z:(x+rx*z*math.cos(h)*co-rx*z*.40*math.sin(h)*si,y+rx*z*math.cos(h)*si+rx*z*.40*math.sin(h)*co+z))(.94),(lambda z:(x+rx*z*math.cos(h)*co-rx*z*.40*math.sin(h)*si,y+rx*z*math.cos(h)*si+rx*z*.40*math.sin(h)*co+2))(.80);s+=brush([p,q],2.6,.1,.6,INK,.8)
    for ox,l,b_ in((-22,64,-10),(16,44,16)):   # i ferri che reggevano il resto
        q=[(x+ox,y-15),(x+ox-2,y-l*.45),(x+ox+b_*.5,y-l*.75),(x+ox+b_*1.4,y-l)];s+=brush(q,9.4,.05,.25,INK)+brush(q,5,.05,.25,'#9c4c22')+brush([(u-1.2,w) for u,w in q],1.8,.2,.4,'#f0b070',.9)
    return s
# ═══ LA BOCCA: da li' hanno versato il gesso. Le labbra sono nel rilievo del viso, qui c'e' solo il buio, i denti e l'inchiostro
def bocca():
    D=cr(BO,True,8);m=masc(D);R=random.Random(9);s=immagine(vuoto()*(1-.80*np.clip(sfoca(np.roll(1-m,9,0),8)*1.3,0,1)[...,None]),m);t='';X=[558,577,596,617,637,656]
    s+=clip(D,''.join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}"/>' for x,y,r,c in((573,609,1.5,'#fff'),(583,627,2.1,'#ffeec0'),(596,613,1.2,'#d8d0ff'),(604,638,1.6,'#fff'),(628,611,1.7,'#ffeec0'),(646,606,1.2,'#fff'),(641,629,1.4,'#d8d0ff'),(654,622,1.9,'#fff')))+''.join(f'<path d="M{x} {y-a}Q{x} {y} {x+a} {y}Q{x} {y} {x} {y+a}Q{x} {y} {x-a} {y}Q{x} {y} {x} {y-a}Z" fill="#fff6dc"/>' for x,y,a in((616,625,6.5),(569,623,4.))))
    for i in range(5):
        a,b=X[i]+1,X[i+1]-1;q=(a+b)/2;y0,y1=546,(582,590,593,588,580)[i]+R.uniform(-1,2);mt=masc(cr([(a,y0),(b,y0),(b+.5,(y0+y1)/2),(b-1.5,y1-2),(q+R.uniform(-2,2),y1+1.5),(a+1.5,y1-2),(a-.5,(y0+y1)/2)],True,5));t+=posa(luci(gonfia(mt,10,80)+rm_(4,1581+i)*.6-(566-np.minimum(YY,566))*.0,fondi(('#f0e4c4','#a89670','#42302c'),GESSO,np.clip(.3+.3*rm_(12,1582+i),0,1)),base=.37,forza=.58,seme=1583+i,cavo=.03,bagno=.3,luc=26)*(1-.62*sm(574,556,YY)[...,None]),mt,3.6,1584+i,(2,5,4,.6))
    s+=clip(D,t)
    # l'orlo: grosso sopra, sottile e spezzato sotto
    s+=brush([(541,606),(552,578),(566,564),(586,556),(604,559),(622,555),(646,563),(663,580),(673,606)],7.4,.10,.12)+brush([(539,602),(544,622),(556,642),(578,654),(604,658)],5.4,.12,.45)+brush([(675,602),(670,624),(656,644),(634,655),(610,658)],6,.12,.45)
    s+=brush([(533,598),(538,607),(546,612)],5,.4,.2)+brush([(682,598),(677,607),(668,613)],5,.4,.2)   # gli angoli
    s+=brush([(558,676),(580,685),(606,687),(632,684),(652,674)],5,.35,.35,INK,.92)+brush([(551,552),(570,540),(590,533)],3.2,.4,.5,INK,.75)+brush([(624,533),(644,540),(660,553)],3.6,.4,.5,INK,.8)
    for x,y,dx_,l in((560,569,-4,-11),(576,559,-2,-14),(590,555,0,-10),(616,555,1,-13),(632,558,2,-15),(650,566,4,-11),(558,646,-3,11),(574,654,-2,16),(590,658,0,19),(608,659,1,16),(624,657,2,20),(641,652,4,13)):s+=brush([(x,y),(x+dx_*.5+R.uniform(-1,1),y+l*.5),(x+dx_,y+l)],R.uniform(2.8,4),.04,.85,INK,.88)
    return s
# ═══ LE SPINE: ferri
def spine():
    s='';R=random.Random(43)
    for x,y,a,n,l in SPI:
        s+=f'<ellipse cx="{x}" cy="{y}" rx="5.200" ry="4.600" fill="{INK}"/>'
        for k in sorted(range(n),key=lambda k:-abs(k-(n-1)/2)):
            g=math.radians(a+(k-(n-1)/2)*(34+R.uniform(-9,9)));e=l*R.uniform(1.0,1.5)*(1.2 if k==(n-1)//2 else .85);b=R.uniform(-.30,.30);P=[(x,y),(x+e*.45*math.cos(g+b),y+e*.45*math.sin(g+b)),(x+e*math.cos(g),y+e*math.sin(g))];s+=brush([(u+3,w+5) for u,w in P],3.4,.05,.5,'#120a1e',.35)+brush(P,6.2,.02,.34,INK)+brush([P[0],P[1],(P[1][0]*.25+P[2][0]*.75,P[1][1]*.25+P[2][1]*.75)],3.,.02,.4,'#96532c')+brush([(u-.7,w-.8) for u,w in P[:2]],1.3,.2,.4,'#e8b488',.9)
        s+=f'<circle cx="{x-.5}" cy="{y-.7}" r="2.600" fill="#7a3a1c"/>'
    return s
# ═══ IL FIORE: il vuoto e' uscito dalla punta del braccio. Petali di notte, stami d'oro
FX,FY=302.,540.
def petalo(a,L,W,su,seme):   # (direzione, lunghezza, larghezza, quanto si alza)
    g=math.radians(a);d=(math.cos(g),math.sin(g)*.66-su);l=math.hypot(*d);d=(d[0]/l,d[1]/l);L=L*l*1.16;W=W*1.14;n=(-d[1],d[0]);R=random.Random(seme);b=R.uniform(-.16,.16);f=lambda t,u:(FX+d[0]*L*t+n[0]*(W/2*u+b*L*t*t),FY+d[1]*L*t+n[1]*(W/2*u+b*L*t*t));w=lambda t:float(np.interp(t,[0,.2,.5,.74,.92,1],[.30,.66,1.,.80,.30,0]));P=[f(t,w(t)) for t in np.linspace(0,1,9)]+[f(t,-w(t)) for t in np.linspace(1,0,9)[1:]];Q_=cr(P,True,3);m=masc(Q_);e=sfoca(m,5);C=vuoto().copy();sg,dd,t,z=lin([f(0,0),f(.5,0),f(1,0)],int(W)+10);T=np.zeros((N,N),np.float32);T[sg]=t
    H=gonfia(m,16,160);nx,ny,nz=normali(H);lu=np.clip(.42+.6*(nx*LU[0]+ny*LU[1]+nz*LU[2]),0,1.2)[...,None];rim=np.clip(sm(.93,.60,e)*1.0+.35*sm(.8,1.,T),0,1)[...,None];C=C*(.55+.75*lu);C=C*(1-rim*.86)+rampa(('#fbf6ff','#b8a4ee','#5a44a0'),np.clip(lu[...,0]*.9,0,1))*rim*.86;C=C*(1-.55*sm(.34,.04,T)[...,None]);s=posa(C,m,5.6,1620+seme,(4,8,7,.6))
    return s+clip(Q_,brush([f(.10,0),f(.45,.05),f(.80,0)],2.6,.1,.7,'#d8ccff',.7)+''.join(brush([f(.12,u*.35),f(.4,u*.62),f(.66,u*.5)],2,.1,.8,'#c4b4f8',.5) for u in(-1,1))+stelle([f(t,u) for t,u in((.25,-.7),(.6,-.8),(.86,0),(.6,.8),(.25,.7))],4,1650+seme,(1.1,2.3)))
def fiore():
    s='';R=random.Random(51)
    for i,(a,L,W,su) in enumerate(((-90,104,40,.16),(-128,102,40,.16),(-52,102,40,.16),(-160,100,38,.12),(-18,98,38,.12),(-108,80,36,.36),(-70,82,36,.36),(-148,78,36,.30),(-32,78,36,.30),(172,88,36,-.06),(8,86,36,-.06))):s+=petalo(a,L,W,su,i)
    s+=alone(FX,FY-30,66,46,'#ffb838',.72)
    for k in range(22):   # stami
        a=-90+R.uniform(-62,62);l=R.uniform(26,52);g=math.radians(a);q=[(FX+R.uniform(-9,9),FY-2),(FX+l*.5*math.cos(g),FY-6+l*.6*math.sin(g)),(FX+l*math.cos(g)*1.1,FY-6+l*math.sin(g))];s+=brush(q,3.8,.1,.1,INK,.9)+brush(q,1.8,.1,.1,'#ffe08a')+f'<ellipse cx="{q[2][0]:.1f}" cy="{q[2][1]:.1f}" rx="4.600" ry="3.600" fill="{INK}"/><ellipse cx="{q[2][0]-.3:.1f}" cy="{q[2][1]-.5:.1f}" rx="3" ry="2.200" fill="#ffc63a"/>'
    for i,(a,L,W,su) in enumerate(((150,66,36,-.10),(30,64,36,-.10))):s+=petalo(a,L,W,su,20+i)
    # il calice: scaglie di gesso che si aprono dalla punta del braccio
    for i,(a,L,W) in enumerate(((166,74,30),(14,74,30),(140,72,36),(40,72,36),(108,66,34),(72,66,34),(90,54,38))):g=math.radians(a);x,y=FX,FY+34;x+=26*math.cos(g);y-=4*abs(math.cos(g));d=(math.cos(g)*.8,-abs(math.sin(g))*.7-.12);n=(-d[1],d[0]);f=lambda t,u:(x+d[0]*L*t+n[0]*W/2*u,y+d[1]*L*t*.8+n[1]*W/2*u+6*(1-t));P=[f(0,.7),f(.4,1),f(.8,.55),f(1.05,0),f(.8,-.55),f(.4,-1),f(0,-.7)];m=masc(cr(P,True,5));s+=posa(luci(gonfia(m,12,120)+rm_(5,1640+i)*1.2,fondi(GESSO,OLIVA,np.clip(.35+.3*rm_(16,1641+i),0,1)),base=.36,forza=.62,cavo=.04,seme=1642+i,viola=.2)*(1-.45*sm(FY+10,FY+44,YY)[...,None]),m,3.6,1643+i,(2,4,4,.5))+brush([f(.1,0),f(.7,0)],2.6,.1,.7,INK,.8)
    return s
# ═══ IL VASO: un casco da astronauta rovesciato, incastrato tra due sassi
PX,PY,PRX,PRY=600.,868.,192.,33.
arc=lambda rx,ry,y,a,b,n:[(PX+rx*math.cos(g),y+ry*math.sin(g)) for g in np.linspace(a,b,n)]
def dietro():
    P=arc(PRX,PRY,PY,math.pi,2*math.pi,30)+arc(PRX-20,PRY-10,PY+4,2*math.pi,math.pi,30);r=np.hypot((XX-PX)/PRX,(YY-PY)/PRY);m=np.clip((1-r)*PRY+.5,0,1);return posa(luci(rm_(10,1700)*2+(YY-PY)*.2,fondi(ALLU,FERRO,np.clip(.2+.3*rm_(24,1701),0,1)),base=.20,forza=.5,seme=1702),m,9,1703,None)
def polvere():
    r=np.hypot((XX-PX)/(PRX-16),(YY-PY-3)/(PRY-7));m=np.clip((1-r)*(PRY-7)+.5,0,1);C=luci(rm_(14,1710)*3+grana_(1711,1.2),fondi(SASSO,GESSO,np.clip(.3+.3*rm_(40,1712),0,1)),base=.34,forza=.62,cavo=.045,seme=1713);C=C*(1-(.60*np.exp(-((XX-606)/150)**2-((YY-862)/16)**2)+.45*sm(.72,1.,r)*sm(PY+12,PY-20,YY))[...,None]);s=immagine(C,m);R=random.Random(15)
    for _ in range(50):g=R.uniform(0,6.28);z=R.uniform(.5,.96)**.6;s+=f'<circle cx="{PX+(PRX-22)*z*math.cos(g):.0f}" cy="{PY+3+(PRY-12)*z*math.sin(g):.0f}" r="{R.uniform(1.1,2.4):.1f}" fill="{INK}" opacity=".8"/>'
    return s
def pollone(x,y,r,seme):   # una pallina di gesso che spunta accanto
    q=np.hypot((XX-x)/r,(YY-y)/(r*.92));m=np.clip((1-q)*r+.5,0,1);u=(XX-x)/r/np.sqrt(np.clip(1-((YY-y)/(r*.92))**2,.02,1));fi=np.arcsin(np.clip(u,-.999,.999));H=np.sqrt(np.clip(1-q*q,0,1))*r*.9+r*.24*(np.sqrt(np.abs(np.cos(fi*4))+1e-4)-1);C=luci(H+rm_(4,seme)*.8,fondi(fondi(GESSO,SASSO,np.clip(.6+.3*rm_(16,seme+4),0,1)),OLIVA,np.clip(.45+.3*rm_(20,seme+1),0,1)),base=.20,forza=.62,cavo=.05,seme=seme+2,viola=.22);C=C*(1-np.clip(.55*sm(-.1,1.,u)+.55*sm(-.1,.9,(YY-y)/r)+.35*np.clip(.9-np.abs(np.cos(fi*4))**.5,0,1),0,.8)[...,None]);s=posa(C,m,6.4,seme+3,(6,9,8,.6));R=random.Random(seme)
    for f0 in(-.3927,.3927,-1.178,1.178):s+=brush([(x+r*math.sin(f0)*math.sqrt(max(0,1-v*v)),y+r*.92*v) for v in np.linspace(-.93,.8,8)],2.8 if abs(f0)<1 else 2.2,.25,.4,INK,.85)
    for f0,v in((0,-.5),(0,.3),(-.78,-.1),(.78,-.15)):a,b=x+r*math.sin(f0)*math.sqrt(1-v*v),y+r*.92*v;s+=''.join(brush([(a,b),(a+13*math.cos(g),b+13*math.sin(g))],3.4,.02,.5,INK)+brush([(a,b),(a+8*math.cos(g),b+8*math.sin(g))],1.5,.02,.6,'#a8633a') for g in(-1.57+f0*.8-.7,-1.57+f0*.8+.05,-1.57+f0*.8+.8))+f'<circle cx="{a:.1f}" cy="{b:.1f}" r="3" fill="{INK}"/>'
    return s
def polloni():return pollone(470,858,31,1720)+pollone(738,866,23,1730)
def cumulo():
    P=[(420,898),(444,886),(476,880),(512,874),(548,868),(584,873),(620,866),(658,872),(696,876),(732,882),(760,888),(780,898)];xs,ys=zip(*cr(P,False,6));m=masc(cr(P,False,6)+[(780,918),(420,918)]);z=np.clip(YY-np.interp(XX,xs,ys).astype(np.float32),0,80);H=18*(1-np.exp(-z/8))-z*.05+rm_(12,1740)*3+grana_(1741,1.1);C=luci(H,fondi(SASSO,GESSO,np.clip(.35+.3*rm_(40,1742),0,1)),base=.35,forza=.62,cavo=.045,seme=1743);s=immagine(C,m*np.clip((XX-422)/24,0,1)*np.clip((778-XX)/24,0,1))+brush(P[1:-1],5,.30,.30,INK,.92);R=random.Random(16)
    for k in range(16):x=450+k*19+R.uniform(-5,5);y=float(np.interp(x,xs,ys))+R.uniform(8,18);l=R.uniform(6,14);s+=brush([(x-l,y+2),(x,y),(x+l,y+3)],3,.3,.7,INK,.75)
    return s
def casco():
    s='';h=40   # la ghiera e' alta 40
    # la calotta: una palla
    P=arc(PRX-10,PRY,PY+h-6,math.pi,0,30)+[(797,950),(811,1000),(804,1050),(776,1096),(728,1127),(664,1141),(600,1143),(536,1141),(472,1127),(424,1096),(396,1050),(389,1000),(403,950)];m=masc(cr(P,True,4));u=np.clip((XX-PX)/213,-1,1);w=(YY-996)/148;H=np.sqrt(np.clip(1-u*u*.95-np.clip(w,0,1)**2*.80*(1-.4*u*u),.02,1))*200+rm_(30,1750)*2+rm_(4,1751)*.7;orlo=PY+h+PRY*np.sqrt(np.clip(1-((XX-PX)/PRX)**2,0,1))
    C=luci(H,fondi(ALLU,GESSO,np.clip(.35+.3*rm_(34,1752),0,1)),base=.36,forza=.64,cavo=.03,seme=1753,bagno=.30,luc=24,viola=.30);C=C*(1-(.62*np.exp(-(np.maximum(0,YY-orlo)/13)**2)+.26*sm(.5,1.,u)+.50*sm(1084,1143,YY))[...,None]*(1-.2*esa('#5a4ab0')));s+=posa(C,m,9.4,1754,(8,10,12,.55));R=random.Random(17)
    for k in range(30):g=.0+k*.047;x,y=PX+209*math.cos(g),1004+137*math.sin(g);l=R.uniform(12,30);s+=brush([(x,y),(x-l*.6,y-l*.1),(x-l,y+l*.02)],4,.03,.9,INK,.9)
    # la visiera: oro. Ci si specchia quello che aveva davanti: il cielo nero, la Terra, la piana chiara e una sagoma in piedi, lontana
    V=[(486,976),(540,964),(600,960),(660,964),(714,976),(752,1004),(768,1044),(754,1082),(712,1105),(656,1115),(600,1118),(544,1115),(488,1105),(446,1082),(432,1044),(448,1004)];q=cr(V,True,6);mv=masc(q);cor=masc(cr([(600+(x-600)*1.075,1039+(y-1039)*1.13) for x,y in V],True,6));s+=posa(luci(gonfia(cor,16,120)+rm_(5,1760)*.6,fondi(FERRO,ALLU,np.clip(.25+.2*rm_(20,1761),0,1)),base=.28,forza=.64,cavo=.03,seme=1762,bagno=.3,luc=18),cor,6.4,1763,(3,6,6,.5))
    uv=(XX-600)/170;vv=(YY-1039)/80;rr=np.sqrt(uv*uv*.92+vv*vv*.92);oz=vv-.02+.30*uv*uv-.030*np.sin(uv*9+1)-.018*np.sin(uv*23);te=sm(-.012,.012,oz);cielo=.10+.16*sm(-.2,-1.,vv)+.05*rm_(30,1764);piana=.86-.34*np.clip(oz,0,1)+.10*rm_(16,1765)*np.clip(oz*2.4,.25,1)-.10*rm_(5,1768)*np.clip(oz*2,0,1);l=cielo*(1-te)+piana*te;l=l+.42*np.exp(-((rr-.95)/.06)**2)*(.35+.65*sm(.3,-.9,uv+vv))-.30*sm(.4,1.,uv+.4*vv);C=rampa(ORO,np.clip(l,0,1));om=1-.6*np.clip(sfoca(np.roll(1-mv,8,0),6)*1.2,0,1)
    s+=contorno(mv,5,1766)+immagine(np.clip(C*om[...,None],0,1),mv);k_=stelle([(500,972),(700,972),(740,1010),(700,1022),(500,1022),(460,1010)],15,71,(.9,2.));cr_=''
    for x,y,e in((500,1082,20),(566,1064,12),(690,1078,18),(630,1096,26),(540,1100,16),(728,1056,10)):cr_+=f'<ellipse cx="{x}" cy="{y}" rx="{e}" ry="{e*.30:.1f}" fill="#7a4414" opacity=".55"/>'+brush([(x+e*math.cos(g),y+e*.30*math.sin(g)) for g in np.linspace(math.pi,2*math.pi,7)],2.4,.3,.3,INK,.8)+brush([(x+e*math.cos(g),y+e*.32*math.sin(g)) for g in np.linspace(.3,2.8,7)],1.8,.3,.3,'#fff0b8',.9)
    X,Y=596,1052;om_=[(X-5.5,Y+1),(X-6,Y-9),(X-5.4,Y-19),(X-7.4,Y-13),(X-10,Y-15),(X-9.6,Y-25),(X-7,Y-31),(X-2.4,Y-33.5),(X-4,Y-38),(X-2.6,Y-43),(X+1,Y-45),(X+4.6,Y-43),(X+5.8,Y-38),(X+4.2,Y-33.5),(X+8.8,Y-31),(X+11.2,Y-25),(X+11.4,Y-15),(X+9,Y-13),(X+7,Y-19),(X+7.4,Y-9),(X+6.8,Y+1),(X+2.6,Y+1),(X+.8,Y-14),(X-1.4,Y+1)];cr_+=shape([(X-5,Y),(X+6,Y),(X+30,Y+30),(X+44,Y+54),(X+26,Y+54),(X+12,Y+26)],'#4a220c','opacity=".7"')+f'<path d="{path(cr(om_,True,5))}" fill="#0a0618" stroke="#ffe9a8" stroke-width="1.400"/>'+''.join(f'<circle cx="{X+a}" cy="{Y+b}" r="1" fill="#fff"/>' for a,b in((-3,-26),(4,-30),(1,-20),(1,-39),(-5,-10)))   # la sagoma e' piena di stelle
    ex,ey,er=690,1000,17;d=np.hypot(XX-ex,YY-ey);me=np.clip(er-d+.5,0,1);He=np.sqrt(np.clip(er*er-d*d,0,None));k=np.hypot(XX-ex+4,YY-ey-1);pa=fondi(('#ffe8c0','#c08850','#4a2018'),('#8cc4e8','#2c6ca8','#101c40'),sm(9.5,8.,k));pa=fondi(pa,('#08060c',)*3,sm(4.4,3.6,k));terra=contorno(me,3,1767)+immagine(luci(He,pa,base=.46,forza=.5,cavo=0,seme=1769,bagno=.6,luc=20),me)
    sole=f'<path d="M506 978Q509 995 526 998Q509 1001 506 1018Q503 1001 486 998Q503 995 506 978Z" fill="#fffbe8"/>'+alone(506,998,42,38,'#fff0b0',.62)
    cx,cy=486,1064;cre=''   # la botta: una ragnatela di crepe
    for j in range(8):
        a=j*.785+R.uniform(-.25,.25);x,y=cx,cy;q_=[(x,y)]
        for _ in range(3):e=R.uniform(10,21);a+=R.uniform(-.35,.35);x+=e*math.cos(a);y+=e*.8*math.sin(a);q_.append((x,y))
        cre+=brush([q_[0],((q_[0][0]+q_[1][0])/2,(q_[0][1]+q_[1][1])/2),*q_[1:]],4,.02,.8,INK,.96)+brush([(u_-1.5,w_-1.5) for u_,w_ in q_[:3]],1.5,.1,.5,'#fff4c8',.85)
    s+=clip(q,k_+terra+cr_+sole+cre)
    s+=brush([(462,1010),(478,994),(502,982),(530,974)],4.4,.3,.4,'#fff6d8',.85)
    for x,z in((402,1),(798,-1)):   # i perni della visiera
        mp=np.clip((1-np.hypot((XX-x)/15,(YY-1030)/25))*15+.5,0,1);s+=posa(luci(np.sqrt(np.clip(1-((XX-x)/15)**2-((YY-1030)/25)**2,0,1))*14,fondi(ALLU,FERRO,.3),base=.36,forza=.6,seme=1770,bagno=.3,luc=16),mp,5.4,1771,(3,5,5,.6))+brush([(x-6,1024),(x+6,1036)],3.4,.1,.1,INK)
    # la ghiera del collo: qui sta scritto
    Pg=arc(PRX+4,PRY,PY,math.pi,0,40)+arc(PRX+4,PRY,PY+h,0,math.pi,40);mg=masc(Pg);v=(YY-(orlo-h))/h;Hg=np.sqrt(np.clip(1-((XX-PX)/(PRX+10))**2,.01,1))*150+7*np.exp(-((v-.08)/.07)**2)+7*np.exp(-((v-.92)/.07)**2)+rm_(8,1780)*1.2+rm_(3,1781)*.5;C=luci(Hg,fondi(ALLU,('#d0c4b0','#8c7a70','#2a2028'),np.clip(.25+.4*rm_(26,1782),0,1)),base=.42,forza=.58,cavo=.035,seme=1783,bagno=.25,luc=18,viola=.22);C=C*(1-.30*sm(.5,1.,(XX-PX)/PRX)[...,None]);s+=posa(C,mg,7.4,1784,(4,9,8,.62))
    for g0,g1,z in((3.05,.10,.17),(3.05,.10,.84)):s+=''.join(brush([(PX+(PRX+4)*math.cos(g),PY+PRY*math.sin(g)+h*z) for g in np.linspace(a,a-.62,6)],3,.15,.2,INK,.85) for a in(3.0,2.33,1.66,.99))
    for g in(2.72,2.45,.70,.42):x,y=PX+(PRX+2)*math.cos(g),PY+PRY*math.sin(g)+h*.5;s+=f'<circle cx="{x:.1f}" cy="{y:.1f}" r="6" fill="{INK}"/><circle cx="{x-1:.1f}" cy="{y-1.3:.1f}" r="3.700" fill="#ccd0e0"/>'
    t='VUOTO A RENDERE';w_=[.60 if c==' ' else 1. for c in t];cu=[sum(w_[:i]) for i in range(len(w_)+1)];uu=232/(cu[-1]-.22)
    def dove(a,b):i=min(len(t)-1,max(0,int(a+.06)));x=PX-116+uu*(cu[i]+a-i);return (x,PY+PRY*math.sqrt(max(0,1-((x-PX)/(PRX+4))**2))+h*.5-11+b*22+math.sin(a*1.3))
    random.seed(83);return s+scritta(t,dove,4.8,0)
def zeppe():
    s='';R=random.Random(61)
    for i,P in enumerate(([(392,1140),(384,1116),(404,1092),(436,1088),(466,1106),(494,1128),(498,1141),(446,1144)],[(706,1142),(716,1124),(746,1104),(776,1086),(806,1096),(822,1122),(814,1142),(760,1145)])):
        m=masc(P);cx=sum(p[0] for p in P)/8;H=gonfia(m,30,260)+rm_(16,1800+i)*4+grana_(1803+i,1.2)-(YY-1100)*.3;C=luci(H,fondi(SASSO,OLIVA,np.clip(.3+.3*rm_(20,1806+i),0,1)),base=.32,forza=.66,cavo=.045,seme=1808+i,viola=.25);C=C*(1-(.45*sm(1118,1146,YY)+.25*sm(cx,cx+60,XX))[...,None]);s+=posa(C,m,7.6,1810+i,(7,8,9,.6));k_=''
        for _ in range(9):x,y=cx+R.uniform(0,46),R.uniform(1100,1136);l=R.uniform(10,24);k_+=brush([(x,y),(x-l*.5,y+3),(x-l,y+4)],3.4,.03,.9,INK,.88)
        s+=clip(P,k_+brush([(cx-20,1096),(cx-8,1110),(cx-14,1124)],3.6,.1,.6,INK,.9))
    return s
def colate():   # il gesso di troppo, colato fuori e seccato
    s=''
    for i,G in enumerate(([(407,872),(422,886),(446,897),(462,903),(465,918),(459,930),(450,934),(449,950),(452,966),(446,976),(437,972),(434,954),(432,938),(424,934),(417,944),(410,938),(408,918),(401,898),(398,882)],[(748,900),(768,892),(788,880),(796,872),(800,886),(795,904),(789,918),(787,934),(780,941),(773,934),(772,922),(764,920),(757,926),(750,918)])):
        g=cr(G,True,5);m=masc(g);H=gonfia(m,20,420)+rm_(9,1820+i)*2+rm_(20,1822+i)*2+grana_(1830+i,.9);s+=posa(luci(H,fondi(GESSO,SASSO,np.clip(.34+.3*rm_(20,1824+i),0,1)),base=.36,forza=.62,cavo=.045,seme=1826+i,viola=.22),m,5.6,1828+i,(5,8,7,.62))
    for q in([(420,900),(424,918)],[(442,908),(442,930),(444,952)],[(780,896),(779,916)]):s+=brush(q,2.8,.2,.6,INK,.8)
    return s
PARTI=[dietro,polvere,corpo,segni,occhio,buco,moncone,bocca,spine,fiore,polloni,cumulo,casco,zeppe,colate]
def fai(k):
    import pezzi;pezzi.nid[0]=9600000+k*3000;random.seed(7100+k);Q.seed(7150+k);return '<g transform="translate(0,-8)">'+PARTI[k]()+'</g>'   # la base poggia alla stessa altezza delle altre
if __name__=='__main__':
    from multiprocessing import Pool
    with Pool(4) as p:salva('strati/gesso.svg',1200,1200,''.join(p.map(fai,range(len(PARTI)),chunksize=1)))
