# Il Fior di Marea (Luna Storta): il fiore si e' staccato dal gambo ed e' diventato un pianeta. Galleggia sopra il vaso, i sassi gli girano attorno in un anello, e la polvere del vaso si alza verso di lui come una marea.
# In bocca gli manca un dente: gira anche quello. La targhetta dice MI GIRANO. I sassi sono pezzi a parte, cosi' possono girare davvero. python3 marea.py -> strati/marea.svg, marea-corpo.svg, marea-sassi.svg, marea-orbita.json
import sys,json
from crateria import *
import crateria,luna_pezzi,muschio
nero=muschio.nero;LETT=luna_pezzi.LET
LETT.update({'Q':[[(.5,0),(.08,.24),(.06,.72),(.46,1),(.86,.74),(.88,.24),(.5,0)],[(.56,.70),(1.0,1.10)]],'È':[[(.80,.04),(.06,.02),(.08,.98),(.84,.94)],[(.08,.48),(.66,.46)],[(.30,-.34),(.56,-.14)]],'U':[[(.04,0),(.02,.62),(.24,.98),(.70,.98),(.92,.62),(.92,0)]]})
ALLU=('#dfe3ee','#7d8098','#1d1a33');RUGGI=('#cc7a40','#7e341a','#260c10');LABB=('#b49aa8','#644a60','#1e0e22');VIOLA=('#b4a8d8','#544878','#160e2a');DENTI=('#f0e4c4','#a89670','#42302c');POL=('#c2c3cc','#73748a','#1f1c36');TERRA=('#e8bd94','#9c5c44','#2c1020');IRI=('#ffd89a','#c4642a','#4a1a12');GAMBO=('#b0c4a0','#4c6e62','#12202c')
VI=.25*esa('#5a4ab0')
def scur(C,b,t=.80):return C*(1-np.clip(b,0,t)[...,None]*(1-VI))
def ga_(x,y,a,b,e=1.):return np.exp(-(((XX-x)/a)**2+((YY-y)/b)**2)**e)
def grana_(seme,k=1.):return (rm_(9,seme)*1.3+rm_(3.4,seme+1)*1.1+rm_(1.6,seme+2)*.6)*k
def off(P,W,t,u):C_=cr(P,False,14);a,b=at(C_,max(0,t-.01)),at(C_,min(1,t+.01));l=math.dist(a,b)+1e-6;c=at(C_,t);z=W(t)/2*u;return (c[0]-(b[1]-a[1])/l*z,c[1]+(b[0]-a[0])/l*z)
# ═══ LO STESSO VISO, DUE MISURE: si disegna una volta sola in coordinate sue, poi si sposta, si gira e si ingrandisce
ORI={n:globals()[n] for n in('XX','YY','masc','brush','shape','clip','tubo_h','lin','solco','bozza')}
def foglio():globals().update(ORI)
class Posto:
    def __init__(s,ox,oy,cx,cy,k,g,kw):s.o=(ox,oy);s.c=(cx,cy);s.k=k;s.a=math.radians(g);s.kw=kw
    def __call__(s,p):x,y=p[0]-s.o[0],p[1]-s.o[1];c,z=math.cos(s.a)*s.k,math.sin(s.a)*s.k;return (s.c[0]+x*c-y*z,s.c[1]+x*z+y*c)
PX,PY,RP=600.,374.,290.   # il pianeta
PIC=Posto(595,440,592,346,.90,-7,1.0)
def entra(T):
    foglio();TT=lambda P:[T(p) for p in P];O=ORI;c,z=math.cos(T.a)/T.k,math.sin(T.a)/T.k;x,y=XX-T.c[0],YY-T.c[1];k=T.k;Z=dict(XX=(T.o[0]+x*c+y*z).astype(np.float32),YY=(T.o[1]-x*z+y*c).astype(np.float32))
    Z['masc']=lambda P,z=3:O['masc'](TT(P),z);Z['brush']=lambda P,w,*q,**r:O['brush'](TT(P),w*T.kw,*q,**r);Z['shape']=lambda P,*q,**r:O['shape'](TT(P),*q,**r);Z['clip']=lambda D,s:O['clip'](TT(D),s);Z['tubo_h']=lambda P,W,sch=1.,n=14:O['tubo_h'](TT(P),lambda t:W(t)*k,sch,n);Z['solco']=lambda H,P,w,h,lab=0,*q:O['solco'](H,TT(P),w*k,h*k,lab*k,*q)
    def bz(H,cx,cy,rx,ry,h,rot=0,e=2.):c,s=math.cos(math.radians(rot)),math.sin(math.radians(rot));x,y=XX-cx,YY-cy;u=(x*c+y*s)/rx,(-x*s+y*c)/ry;H+=h*k*np.exp(-(u[0]**2+u[1]**2)**(e/2))
    Z['bozza']=bz;globals().update(Z)
OCC=((500,398),(690,398))
NAS=([(556,500),(520,530),(490,574),(474,622)],7.4,19,9),([(632,500),(670,530),(700,574),(718,622)],7.4,19,-9)
PIEG=NAS+(([(560,440),(536,456),(500,463),(458,448)],7,16,-8),([(548,468),(516,486),(476,480)],5.4,12,-5),([(630,440),(654,456),(692,463),(732,448)],7,16,8),([(642,468),(676,486),(716,480)],5.4,12,5),
      ([(436,412),(418,404),(408,388)],5,11,-5),([(438,430),(420,434),(406,428)],4.6,10,-4),([(754,412),(774,404),(784,388)],5,11,5),([(752,430),(772,434),(786,428)],4.6,10,4),
      ([(574,312),(584,344),(572,378)],8,20,7),([(616,312),(607,344),(619,378)],8,20,-7),([(594,322),(595,352)],5,12,0),([(442,504),(452,556),(470,602)],5.4,15,6),([(746,504),(740,556),(722,602)],5.4,15,-6),([(546,688),(594,680),(644,688)],6,12,5),
      ([(438,268),(500,262),(556,276),(594,300),(636,274),(694,262),(752,270)],7,18,8),([(470,232),(530,230),(572,244),(596,258),(626,244),(668,230),(722,234)],5.8,15,7))
KH=1.;KP,SX,RUV=1.,1.,0;LID=(0,0)   # quanto e' cresciuto il pianeta, quanto e' ancora stretto, le palpebre chiuse: le fasi cambiano questi
def PP(x,y):return PX+(x-600)*KP*SX,PY+(y-374)*KP
def rilievo():   # occhiaie, zigomi, naso, pieghe e crateri, nelle coordinate in vigore
    V=np.zeros((N,N),np.float32)
    for v,(x,y) in zip((1,-1),OCC):
        X=lambda a:a if v>0 else 1190-a
        bozza(V,X(498),340,78,18,36,-12*v,2.4);bozza(V,x,y,72,44,-54,0,2.6);bozza(V,x,y,58,36,24,0,2.6);bozza(V,X(440),474,46,34,32,-20*v);bozza(V,X(470),566,36,54,-30,14*v);bozza(V,X(404),392,20,34,-14);bozza(V,X(548),506,19,18,30,0,2.4)
    Hq,mq,tq,uq=tubo_h([(592,344),(588,410),(590,470),(593,534)],lambda t:42+56*min(1,t*1.35),1.);V+=np.where(mq>.01,np.clip(1-uq*uq,0,1)**1.6*(38+34*np.clip(tq*1.3,0,1))*sm(0,.26,tq)*sm(.98,.74,tq),0)*KH;bozza(V,592,494,36,29,54,0,2.4);bozza(V,594,626,104,50,14,0,3.);bozza(V,596,694,56,18,20,0,2.4)
    for q,w,h,l in PIEG:solco(V,q,w,h,l,.15,.25)
    for (x,y),l in zip(OCC,LID):
        if l:bozza(V,x,y-1,54,33,46*l,0,2.4)
    return V
# ═══ IL PIANETA
CRA=((398,226,28,.8),(520,130,20,.7),(772,232,30,.8),(806,404,26,.6),(388,398,24,.62),(366,300,14,.6),(700,142,15,.7),(444,556,19,.7),(596,628,20,.45),(840,322,12,.45),(646,112,9,.5),(500,612,11,.6),(780,500,10,.6),(408,476,9,.7))   # x, y, raggio, quanto e' schiacciato verso il bordo
def sfera():return np.hypot((XX-PX)/SX,YY-PY)/RP
def limbo():   # il bordo: quasi tondo, morso dai crateri
    P=[]
    for g in np.linspace(0,6.283,121)[:-1]:
        r=RP*(1+.006*math.sin(g*5+1)+.005*math.sin(g*11)+RUV*(math.sin(g*2+.9)+.7*math.sin(g*3+2.2)+.45*math.sin(g*7+.4)))
        for c,w,h in((-.62,.13,.030),(2.62,.11,.026),(1.05,.10,.022),(-2.35,.07,.016)):r-=RP*h*math.exp(-((math.atan2(math.sin(g-c),math.cos(g-c)))/w)**4)
        P.append((PX+r*SX*math.cos(g),PY+r*math.sin(g)))
    return P
_f=None
def forma():
    global KH,_f
    if _f is not None:return _f
    foglio();m=masc(limbo());d=np.clip(sfera(),0,1);S=np.sqrt(np.clip(1-d*d,0,1))*RP*.62;entra(PIC);KH=PIC.k;V=rilievo();foglio();V=sfoca(V,1.8);C_=np.zeros((N,N),np.float32)
    for x0,y,a,k in CRA:
        (x,y),a=PP(x0,y),a*KP;g=math.atan2(y-PY,x-PX);u=((XX-x)*math.cos(g)+(YY-y)*math.sin(g))/(a*max(.42,k)),(-(XX-x)*math.sin(g)+(YY-y)*math.cos(g))/a;q=np.maximum(0,np.hypot(*u)+rm_(8,int(x0))*.05);C_+=-a*.62*np.clip(1-q**2.6,0,1)+a*.34*np.exp(-((q-1.14)/.20)**2)+(a*.20*np.exp(-(q/.22)**2) if a>18 else 0)
    H=S+V*1.05+C_+(rm_(30,3420)*4.+rm_(9,3421)*2.+rm_(3.2,3422)*1.1)*m;_f=(riempi(H*(m>.01),m),m,C_);return _f
def notte():return sm(.18,.98,((XX-PX)*.80+(YY-PY)*.52)/RP+rm_(16,3425)*.02)   # il lato dove non arriva il sole
def corpo():
    H,m,C_=forma();d=sfera();cap=sm(.02,.10,(PY-RP*.70-YY+.16*(XX-PX))/RP+rm_(26,3430)*.050+rm_(8,3431)*.018);eq=np.exp(-(((YY-PY-40*KP)+.20*(XX-PX)+rm_(40,3432)*22)/(70*KP))**2)
    p=fondi(SASSO,OLIVA,np.clip(.34+.40*rm_(60,3433),0,1));mari=sm(.35,.75,rm_(46,3434)*.8+rm_(12,3435)*.14);p=fondi(p,('#8f90ac','#4a4868','#14122a'),mari*.62);p=fondi(p,TERRA,np.clip(.50*eq*(1-.6*mari)+.20*sm(.55,1.,d)+.10*rm_(30,3436),0,.70));p=fondi(p,('#f4f4f6','#a9b2cc','#3a3a60'),cap*.86);entra(PIC);p=fondi(p,CARNE,np.clip(.46*sum(ga_(x,y+6,74,44) for x,y in OCC)+.42*ga_(592,508,40,24)+.32*ga_(594,634,110,50),0,.6))
    na=.26*ga_(584,452,12,46)+.22*ga_(585,488,19,13);bu=.62*sum(ga_(x,y-24,82,28,1.3) for x,y in OCC)+.40*sum(ga_(x,y+40,62,15,1.2) for x,y in OCC)+.30*(ga_(470,572,38,58)+ga_(724,574,36,56))+.42*ga_(592,532,60,11)+.30*ga_(596,574,70,11)+.30*ga_(594,338,22,40);foglio();n=notte()
    C=luci(H,p,base=.33,forza=.70,cavo=.042,seme=3440,viola=.10,bagno=.10,luc=18);C=C+(1-C)*na[...,None]*esa('#d8d4e4');C=scur(C,bu+.80*n,.86);ri=np.exp(-((d-.972)/.016)**2)*n;C=C+(1-C)*(ri*.42)[...,None]*esa('#7f74d8');return posa(C,m,10*KP**.4,3441,(10,16,18,.55))
CREPE=([(330,246),(352,262),(350,284),(372,298)],[(352,262),(370,256)],[(688,612),(704,594),(700,574),(716,560)],[(556,96),(566,116),(558,134),(570,150)])
def segni():
    R=random.Random(5);s='';D=limbo();foglio()
    for x,y,a,k in CRA:   # i crateri: mezza luna di china dal lato in ombra, e l'orlo che prende luce
        (x,y),a=PP(x,y),a*KP;g=math.atan2(y-PY,x-PX);e=max(.42,k);pt=lambda u,r:(x+r*a*e*math.cos(u-g)*math.cos(g)-r*a*math.sin(u-g)*math.sin(g),y+r*a*e*math.cos(u-g)*math.sin(g)+r*a*math.sin(u-g)*math.cos(g));w=min(6.5,2.4+a*.12);s+=brush([pt(u,1.) for u in np.linspace(2.5,5.7,11)],w,.3,.3,INK,.93)+brush([pt(u,1.16) for u in np.linspace(.2,2.0,8)],w*.6,.3,.4,INK,.8)
        if a>14:
            for j in range(int(a/2.4)):u=2.7+2.7*j/max(1,int(a/2.4)-1);l=R.uniform(.25,.55);s+=brush([pt(u,.96),pt(u+.05,.96-l*.5),pt(u+.08,.96-l)],2.8,.04,.9,INK,.85)
    for j in range(64):   # il tratteggio della notte segue la sfera
        g=-.62+j*.0345;r0=.985;l=R.uniform(.16,.36)*(.55+.6*math.exp(-((g-.55)/.7)**2));z=[(PX+SX*RP*(r0-l*q)*math.cos(g+.10*q*q),PY+RP*(r0-l*q)*math.sin(g+.10*q*q)) for q in(0,.35,.7,1)];s+=brush(z,R.uniform(4.2,6.),.03,.9,INK,.92)
    for j in range(40):g=-.35+j*.045;r=R.uniform(.60,.74);l=R.uniform(.05,.12);s+=brush([(PX+SX*RP*r*math.cos(g),PY+RP*r*math.sin(g)),(PX+SX*RP*(r-l)*math.cos(g+.03),PY+RP*(r-l)*math.sin(g+.03))],3.,.05,.9,INK,.75) if not(.4<g<1.5 and r<.7) else ''
    for j in range(34):g=2.2+j*.062;l=R.uniform(.03,.075);s+=brush([(PX+SX*RP*.985*math.cos(g),PY+RP*.985*math.sin(g)),(PX+SX*RP*(.985-l*.5)*math.cos(g+.02),PY+RP*(.985-l*.5)*math.sin(g+.02)),(PX+SX*RP*(.985-l)*math.cos(g+.03),PY+RP*(.985-l)*math.sin(g+.03))],3.2,.03,.9,INK,.82)
    for q in CREPE:q=[PP(*p) for p in q];s+=brush(q,4.6,.1,.7,INK,.92)+brush([(x+2.2,y+2) for x,y in q],1.8,.2,.7,'#eceaf6',.5)
    s=clip(D,s);entra(PIC)
    for q,w,h,l in PIEG:s+=brush(q,w*1.1,.2,.4,INK,.95)
    s+=naso_(R);foglio();return s
def naso_(R):   # narici, solchi e tratteggio del viso
    s=shape([(606,520),(620,510),(634,515),(626,526),(611,527)],'#0c050c')+shape([(580,521),(566,511),(553,516),(561,527),(576,527)],'#0c050c')+brush([(578,532),(593,539),(609,531)],5,.2,.2)+brush([(642,492),(652,507),(645,522),(632,529)],6.4,.2,.3)+brush([(542,494),(533,509),(540,524),(553,530)],6.4,.2,.35)+brush([(587,548),(584,566)],3.6,.1,.7)+brush([(604,548),(606,566)],3.6,.1,.7)+brush([(612,430),(620,454),(634,476)],4.8,.7,.2,INK,.9)
    for j in range(14):y=420+j*5.8;s+=brush([(630+j*.9,y),(618+j*1.,y+3),(608+j*.9,y+3)],3.,.03,.9,INK,.75)
    for x0,v in((458,1),(738,-1)):
        for j in range(10):t=j/9;x,y=x0+v*16*t,530+70*t;l=22*R.uniform(.7,1.3);s+=brush([(x,y),(x+v*l*.5,y+l*.2),(x+v*l,y+l*.36)],3.6,.05,.85,INK,.85)
    return s
# ═══ GLI OCCHI: stanchi, seguono di traverso il sasso che passa
def occhio(i,ape,seme,gx=17,gy=5,pu=8.7,ci=0,giu=1.):
    entra(PIC);T=PIC;(x,y),v=OCC[i],(1 if i==0 else -1);A=[(x+v*a,y+b*(ape if b<0 else giu)) for a,b in((-57,6),(-42,-14),(-9,-23),(27,-15),(54,8),(36,22),(3,26),(-32,20))];D=cr(A,True,8);m=masc(D);ix,iy=x+gx+(3 if i else 0),y+gy;d=np.hypot((XX-ix)*1.05,YY-iy);an=np.arctan2(YY-iy,XX-ix);r=np.hypot((XX-x)/62,(YY-y+1)/50);ri=21.5
    H=(np.sqrt(np.clip(1-r*r,0,1))*52*T.k+rm_(6,seme)*.7);p=fondi(('#f4ecdc','#b8a8a4','#48304a'),('#d0685c','#8c302e','#2a0a18'),np.clip(sm(34,74,d)*.80+.2*rm_(9,seme+2),0,1));fib=.5+.5*np.sin(an*23+rm_(9,seme+3)*3);p=fondi(p,IRI,sm(ri+1,ri-1,d));p=fondi(p,('#fff0b8','#e8a848','#7a3a18'),np.exp(-((d-10.5)/3.4)**2)*.75*(.5+.5*fib));p=fondi(p,('#4a1c18','#2a0e14','#0a0408'),np.exp(-((d-ri)/2.6)**2)*.9+.34*fib*sm(ri,ri-3,d)*sm(7,13,d));p=fondi(p,('#07050c',)*3,sm(pu+.5,pu-.5,d))
    C=luci(H,p,base=.47,forza=.46,cavo=0,seme=seme+6,bagno=.22,luc=30);om=sfoca(np.roll(1-m,13,0),8);C=C*(1-np.clip(om*1.05,0,.80))[...,None]*(1-.22*(i==1));s=immagine(C,m);R=random.Random(seme);w=''
    for k in range(15):h=(k+R.uniform(0,1.))*.4189;z=R.uniform(-.24,.24);n_=R.uniform(3,14);w+=brush([(x+math.cos(h)*60,y+math.sin(h)*32),(ix+math.cos(h+z)*(ri+n_+14)+R.uniform(-3,3),iy+math.sin(h+z)*(ri+n_+8)),(ix+math.cos(h-z)*(ri+n_+5),iy+math.sin(h-z)*(ri+n_+2)),(ix+math.cos(h+z*.5)*(ri+n_),iy+math.sin(h+z*.5)*(ri+n_*.7))],R.uniform(1.8,3.),.02,.8,'#a02a24',.85)
    gx,gy=T((ix-7,iy-8));s+=ORI['clip']([T(q) for q in D],w+f'<ellipse cx="{gx:.1f}" cy="{gy:.1f}" rx="{5.4*T.k/.9:.1f}" ry="{4.4*T.k/.9:.1f}" fill="#fdfff8" opacity=".95"/>')
    P=A[:5];s+=brush(P,14.5,.10,.10)+brush(A[4:]+[A[0]],7,.15,.15)+brush([(a+1,b+5.5) for a,b in A[4:]+[A[0]]],4.4,.25,.25,'#d89084',.9)+brush([(x-v*58,y-10),(x-v*38,y-29),(x-v*4,y-37),(x+v*30,y-28),(x+v*59,y-4)],6.4,.2,.25)+brush([(x-v*46,y-33),(x-v*8,y-46),(x+v*30,y-38)],3.8,.3,.5,INK,.8);L=cr(P,False)
    for j in range(10):t=(j+.7)/10.4;a=at(L,t);s+=brush([(a[0],a[1]-5),(a[0]+v*(t-.5)*6,a[1]-10),(a[0]+v*(t-.5)*10,a[1]-15)],3.2,.05,.9,INK,.85)
    al=(-13 if i else 0)+ci;B=cr([(x-v*82,y-44+al),(x-v*50,y-62+al),(x-v*10,y-62+al*.8),(x+v*28,y-48+al*.4),(x+v*60,y-28)],False)   # il sopracciglio: basso verso il naso; l'altro e' piu' alto
    for k in range(2):
        for j in range(44):t=(j+.5*k)/44;a=at(B,t);l=R.uniform(10,18)*(.55+.8*math.sin(math.pi*min(1,t*.86+.14)));g=(-math.pi if v>0 else 0)+v*(.30+.75*t)+R.uniform(-.25,.25);q=[(a[0]+R.uniform(-2,2),a[1]+R.uniform(-4,5)),(a[0]+l*.5*math.cos(g),a[1]+l*.5*math.sin(g)-1),(a[0]+l*math.cos(g+.18*v),a[1]+l*math.sin(g+.18*v))];s+=brush(q,R.uniform(3.6,5.6),.05,.85,INK,.95)
    foglio();return s
def occhi():return occhio(0,.92,3500)+occhio(1,1.0,3520)
# ═══ LA BOCCA: storta, stretta da un lato. Manca un dente
def labbro(P,W,q,v):
    H,ml,tt,u=tubo_h(P,W,.85);H=np.maximum(H,0)+np.sin(tt*52+u*2.4+rm_(30,q+5)*4)*.7+rm_(7,q)*1.6+rm_(2.8,q+6)*.6;s=posa(luci(H,fondi(LABB,SASSO,np.clip(.50+.26*rm_(26,q+1),0,1)),base=.30,forza=.62,cavo=.05,seme=q+2,bagno=.12,luc=22,viola=.15),ml,4.4,q+1,(2,5,6,.55));C_=cr(P,False);R=random.Random(q)
    for g in(.10,.19,.28,.37,.46,.55,.64,.73,.82,.90):a=at(C_,g+R.uniform(-.015,.015));w=W(g)*.5;s+=brush([(a[0],a[1]-v*w*.7),(a[0]+R.uniform(-3,3),a[1]-v*w*.15),(a[0]+R.uniform(-3,3),a[1]+v*w*R.uniform(0,.6))],R.uniform(3.,4.4),.06,.8,INK,.88)
    return s
def bocca():
    entra(PIC);BO=[(500,646),(528,632),(562,618),(598,612),(634,604),(670,606),(696,628),(680,652),(644,662),(604,656),(564,650),(530,650)];D=cr(BO,True,8);m=masc(D);R=random.Random(9);s=immagine(rampa(('#5a2438','#240a1a','#0a030a'),np.clip(.40+.12*rm_(14,3600),0,1)),m);t=''
    for su,X in((1,[530,553,577,602,628,654,680]),(0,[542,566,590,615,641,667])):
        for i in range(len(X)-1):
            if su and i==3:continue
            a,b=X[i]+1.2,X[i+1]-1.2;q=(a+b)/2;c=float(np.interp(q,[500,600,696],[643,633,630]))+R.uniform(-1.5,1.5);y0,y1=(590,c-1.5) if su else (676,c+1.5);k=1 if su else -1;P=[(a,y0),(b,y0),(b+.6,(y0+y1)/2),(b-2.4,y1-3*k),(q+R.uniform(-3,3),y1+1.*k),(a+2.4,y1-3*k),(a-.6,(y0+y1)/2)];mt=masc(cr(P,True,5));t+=posa(scur(luci(gonfia(mt,9,70)+rm_(4,3610+i)*.6,fondi(DENTI,('#b89058','#684628','#2a1414') if (i+su)%3 else SASSO,np.clip(.30+.3*rm_(12,3611+i),0,1)),base=.36,forza=.60,seme=3612+i+9*su,cavo=.03,bagno=.3,luc=26),(.50*sm(624,604,YY) if su else .40*sm(646,660,YY))),mt,3.8,3613+i,(1,4,4,.6))
    s+=clip(D,t+nero(np.clip(sfoca(1-m,5)*1.4-.35,0,.75)*m,'#0a0614'))
    s+=labbro([(494,646),(526,658),(562,661),(602,667),(644,673),(682,661),(702,628)],lambda t:9+15*math.sin(math.pi*t)**.8,3640,1)+labbro([(488,650),(510,632),(544,616),(580,602),(596,604),(614,596),(656,590),(690,602),(709,632)],lambda t:8+12*math.sin(math.pi*t)**.7,3650,-1)+brush([(486,652),(478,664),(480,676)],5,.1,.6)+brush([(710,630),(720,640),(720,654)],5,.1,.6);foglio();return s
# ═══ I SASSI: facce piane, spigoli vivi. Ognuno e' un pezzo a parte, disegnato al centro del foglio
AX,AY,GI=496.,168.,math.radians(-11);OX,OY=600.,430.   # l'anello
def orbita(g,r=1.):x,y=AX*r*math.cos(g),AY*r*math.sin(g);return (OX+x*math.cos(GI)-y*math.sin(GI),OY+x*math.sin(GI)+y*math.cos(GI)),math.sin(g)
_R=random.Random(2024);NS=25;SAS=[]
for _i in range(NS):SAS.append(dict(g=(_i+_R.uniform(-.24,.24))*6.283/NS,r=_R.uniform(.94,1.06),q=1.26*(44,24,33,19,38,27,20,41,23,31,18,36,25,46,21,29,34,19,40,24,30,22,37,26,18)[_i],s=700+_i*17,dente=_i==9))
def scala(d):return .90+.24*d   # davanti piu' grandi, dietro piu' piccoli
def sasso(i):
    S=SAS[i];r=S['q']*3.;R=random.Random(S['s']);se=S['s']
    if S['dente']:return dente_()
    x,y=XX-600,YY-600;ek=R.uniform(.68,.95);ro=R.uniform(0,3.14);x,y=(x*math.cos(ro)+y*math.sin(ro)),(-x*math.sin(ro)+y*math.cos(ro))/ek;PI=[]
    n=R.randint(6,9)
    for k in range(n):g=(k+R.uniform(-.38,.38))*6.283/n;c=R.uniform(1.3,2.5);PI.append((c*math.cos(g),c*math.sin(g),c*r*R.uniform(.80,1.08)))
    for k in range(9):g=R.uniform(0,6.283);c=R.uniform(.30,.95);PI.append((c*math.cos(g),c*math.sin(g),r*R.uniform(.64,.92)))
    h1=np.full((N,N),1e6,np.float32);h2=h1.copy();k1=np.zeros((N,N),int);k2=k1.copy();x=x+rm_(r*.30,se+20)*r*.055+rm_(r*.09,se+21)*r*.022;y=y+rm_(r*.30,se+22)*r*.055+rm_(r*.09,se+23)*r*.022
    for k,(a,b,c) in enumerate(PI):h=c-a*x-b*y;v=h<h1;h2=np.where(v,h1,np.minimum(h2,h));k2=np.where(v,k1,np.where(h<=h2,k,k2));h1=np.where(v,h,h1);k1=np.where(v,k,k1)
    H=h1.copy();BU=[]
    for _ in range(R.choice((1,2,2,3)) if r>70 else R.choice((0,1))):   # buchi, ognuno dove capita
        g,q=R.uniform(0,6.28),r*R.uniform(.05,.55);BU.append((600+q*math.cos(g),600+q*math.sin(g),r*R.uniform(.09,.24)))
    for u,v,a in BU:q=np.maximum(0,np.hypot((XX-u)*1.1,YY-v)/a+rm_(a*.5,int(u))*.10);H+=-a*.80*np.clip(1-q**2.4,0,1)+a*.30*np.exp(-((q-1.15)/.22)**2)
    for _ in range(2):   # morsi sul bordo
        g=R.uniform(0,6.28);u,v,a=600+r*1.02*math.cos(g),600+r*ek*1.02*math.sin(g),r*R.uniform(.16,.26);H-=r*.62*np.exp(-(np.hypot(XX-u,YY-v)/a)**3)
    A=np.array(PI);pe=np.hypot(A[k1,0],A[k1,1]);m=np.clip(H/np.maximum(pe,.8)+.5,0,1);dd=np.hypot(A[k1,0]-A[k2,0],A[k1,1]-A[k2,1]);sp=(h2-h1)/np.maximum(dd,.25);H=np.maximum(H,-3)*.92+rm_(r*.16,se)*r*.034+rm_(9,se+1)*2.6+rm_(4,se+2)*1.5
    p=fondi(SASSO,OLIVA,np.clip(R.uniform(.05,.80)+.3*rm_(r*.4,se+3),0,1));p=fondi(p,VIOLA,np.clip(R.uniform(0,.35)+.2*rm_(r*.5,se+8),0,.5));p=fondi(p,TERRA,np.clip(R.choice((.06,.30,.55,.80))+.25*rm_(r*.3,se+4),0,.88));C=luci(H,p,base=.33,forza=.74,cavo=.045,seme=se+5,viola=.24,bagno=.06,luc=16);om=sm(.15,1.05,((XX-600)*.72+(YY-600)*.70)/r);C=scur(C,.52*om);s=posa(C,m,8.5+r*.028,se+6,None)
    s+=nero(np.clip((1.6+r*.012+rm_(r*.12,se+9)*1.6)-sp+.5,0,1)*(H>r*.07)*sm(-.35,.25,rm_(r*.28,se+7)+.5*om)*.90*m,INK);k_=''
    for _ in range(int(7+r*.17)):   # il tratteggio dalla parte dell'ombra
        a=R.uniform(-.35,1.85);q=r*R.uniform(.60,.90);l=r*R.uniform(.16,.40);u,v=600+q*math.cos(a),600+q*ek*math.sin(a);k_+=brush([(u,v),(u-l*.5,v-l*.16),(u-l,v-l*.22)],R.uniform(4.2,6.8),.04,.9,INK,.88)
    for _ in range(int(3+r*.05)):a=R.uniform(2.2,5.6);q=r*R.uniform(.70,.92);l=r*R.uniform(.08,.18);u,v=600+q*math.cos(a),600+q*ek*math.sin(a);k_+=brush([(u,v),(u-l*math.cos(a+.3),v-l*math.sin(a+.3))],4.2,.04,.9,INK,.75)
    for u,v,a in BU:
        k_+=brush([(u+a*.92*math.cos(g),v+a*math.sin(g)) for g in np.linspace(2.5,5.7,9)],3.+a*.10,.3,.3,INK,.93)
        for j in range(4):g=3.0+j*.62;k_+=brush([(u+a*.9*math.cos(g),v+a*.95*math.sin(g)),(u+a*.45*math.cos(g+.1),v+a*.5*math.sin(g+.1))],3.4,.05,.9,INK,.8)
    if r>60:
        g=R.uniform(0,6.28);u,v=600+r*.9*math.cos(g),600+r*ek*.9*math.sin(g);z=[(u,v)]
        for j in range(4):g+=R.uniform(-.6,.6);u-=r*.2*math.cos(g);v-=r*.2*math.sin(g);z.append((u,v))
        k_+=brush(z,6.,.05,.8,INK,.93)+brush([(a+2.6,b+2.4) for a,b in z],2.4,.1,.8,'#eceaf6',.40)
    return s+clip([(600+r*1.3*math.cos(g),600+r*1.3*math.sin(g)) for g in np.linspace(0,6.283,24)],k_)
def dente_():   # il dente che gli manca
    P=[(600+(x-601)*3,600+(y-601)*3) for x,y in[(585,577),(592,570),(601,575),(610,570),(617,577),(618,592),(614,606),(612,624),(606,633),(602,620),(600,610),(597,619),(592,632),(587,624),(587,606),(583,592)]];m=masc(cr(P,True,6));H=gonfia(m,34,900)+rm_(12,3900)*2.4+rm_(5,3904)*1.2;C=luci(H,fondi(('#f6ead0','#b8a078','#4a3428'),('#a87848','#5e3a22','#24100f'),np.clip(.95*sm(610,690,YY)+.35*rm_(24,3901)+.10,0,.9)),base=.36,forza=.66,cavo=.05,seme=3902,bagno=.15,luc=20);C=scur(C,.40*sm(600,650,XX)*sm(520,640,YY));s=posa(C,m,9.5,3903,None);R=random.Random(4)
    for j in range(16):y=546+j*8.6;l=R.uniform(9,24);s+=brush([(645-j*.5,y),(645-l*.5-j*.5,y+2),(645-l-j*.5,y+3)],4.4,.04,.9,INK,.85) if y<676 else ''
    for q in([(598,528),(600,548),(594,564)],[(562,560),(566,590),(572,616)],[(628,626),(622,652),(620,674)],[(584,640),(580,660)],[(600,624),(601,604)]):s+=brush(q,5.,.1,.8,INK,.88)
    return s+brush([(574,540),(580,556),(588,560),(584,574)],3.6,.2,.6,'#7a2a20',.75)
def ghiaia_():   # i sassolini: anche loro girano
    R=random.Random(77);o=[]
    for k in range(132):
        q=R.choice((2.4,3.,3.6,4.4,5.4,7.,8.6));n=R.randint(5,8);g0=R.uniform(0,6);P=[(q*R.uniform(.70,1.25)*math.cos(g0+6.283*j/n),q*R.uniform(.62,1.1)*math.sin(g0+6.283*j/n)) for j in range(n)];o.append(dict(g=(k+R.uniform(-.5,.5))*6.283/132,r=1+R.gauss(0,.045),q=q,P=P,c=R.choice((('#62647e','#c4c8dc'),('#6e5248','#cc9c7c'),('#5c5f58','#b0b496')))))
    return o
GHI=ghiaia_()
def grano(h,k=1.,x=0,y=0,o=1.):
    f=lambda P:'M'+'L'.join(f'{x+a*k:.1f} {y+b*k:.1f}' for a,b in P)+'Z';U=[p for p in h['P'] if p[0]+p[1]<0];s=f'<path d="{f(h["P"])}" fill="{h["c"][0]}" stroke="{INK}" stroke-width="{1.3+h["q"]*.17:.1f}" stroke-linejoin="round"/>'
    return s+(f'<path d="{f(U+[(0,0)])}" fill="{h["c"][1]}" opacity="{.9*o:.2f}"/>' if len(U)>1 else '')
def polverina(davanti):   # il velo e le righe del giro: queste stanno ferme
    s='';R=random.Random(78);arco=lambda a,b,r:[orbita(g,r)[0] for g in np.linspace(a,b,40)];A,B=(.0,math.pi) if davanti else (math.pi,2*math.pi)
    for r,w,o in((1.0,34,.20),(1.05,12,.20),(.945,11,.17)):s+='<path d="M'+'L'.join(f'{x:.1f} {y:.1f}' for x,y in arco(A,B,r))+f'" fill="none" stroke="#f0c49a" stroke-width="{w}" stroke-opacity="{o}" stroke-linecap="butt"/>'
    for k in range(34):
        g=A+(B-A)*(k+R.uniform(0,.8))/34;r=R.choice((.90,.93,.965,1.0,1.035,1.07,1.095))+R.uniform(-.008,.008);l=R.uniform(.07,.20)
        if g+l<B:s+=brush([orbita(g+l*j/6,r)[0] for j in range(7)],R.uniform(1.8,3.),.7,.1,INK,.72 if davanti else .5)
    return s
# ═══ IL VASO: un pezzo di cratere, scavato
VX,VY,VA,VB=600.,934.,296.,56.
def bordo(k=1.,q=0):return [(VX+VA*k*math.cos(g)*(1+.012*math.sin(g*7+1)+.010*math.sin(g*15)),VY+q+VB*k*math.sin(g)*(1+.05*math.sin(g*6+2)+.05*math.sin(g*13))) for g in np.linspace(0,6.283,121)[:-1]]
FIA=[(304,938),(306,980),(322,1030),(350,1076),(388,1108),(420,1127),(500,1132),(600,1133),(700,1132),(780,1127),(812,1108),(850,1076),(878,1030),(894,980),(896,938)]
def dentro():
    m=masc(bordo());s=posa(scur(luci(rm_(12,4000)*4+YY*.5+grana_(4001,1.),fondi(SASSO,TERRA,np.clip(.35+.2*rm_(24,4002),0,1)),base=.17,forza=.6,cavo=.05,seme=4003),.30),m,9,4004,None);Q_=[(VX+(VA-34)*math.cos(g)*(1+.02*math.sin(g*9)),VY+13+(VB-14)*math.sin(g)) for g in np.linspace(0,6.283,60)[:-1]];mp=masc(Q_);C=luci(rm_(16,4010)*4+grana_(4011,1.2),fondi(POL,OLIVA,.2),base=.29,forza=.66,cavo=.045,seme=4012);return s+immagine(scur(C,.62*np.exp(-(((XX-600)/200)**2+((YY-930)/34)**2))*0+.46*sm(930,900,YY)+.30*sm(720,880,XX)),mp)+brush(Q_,4.6,0,0,INK,.85,closed=True)
def gambo_h(P,W,seme,rotto):   # lo stelo di roccia verde; rotto = +1 spezzato in alto, -1 in basso
    H,m,T,S=tubo_h(P,W,.86,24);H=np.maximum(H,0)-6*np.abs(np.sin(S*5.2+.6))**5+rm_(10,seme)*2+grana_(seme+1,.9);p=fondi(fondi(GAMBO,SASSO,np.clip(.35+.3*rm_(24,seme+2),0,1)),TERRA,.10);C=scur(luci(H,p,base=.31,forza=.68,cavo=.05,seme=seme+3,viola=.26,bagno=.12,luc=18),.50*sm(.1,1.,S));q=[off(P,W,t,1) for t in np.linspace(0,1,24)]+[off(P,W,t,-1) for t in np.linspace(1,0,24)];k=''
    for u in(-.5,-.05,.42):k+=brush([off(P,W,t,u+.05*math.sin(t*9)) for t in np.linspace(.08,.94,7)],4.4,.3,.3,INK,.88)
    R=random.Random(seme)
    for j in range(16):t=.05+j*.06;l=R.uniform(.25,.5);k+=brush([off(P,W,t,.99),off(P,W,min(1,t+.02),.99-l)],3.2,.03,.9,INK,.85);k+=brush([off(P,W,t,-.99),off(P,W,min(1,t+.02),-.99-l*-.6)],2.8,.03,.9,INK,.8)
    return C,m,q,k
def scheggiato(x,y,w,su,L):   # la rottura: schegge storte, tutte diverse
    n=len(L);P=[(x-w,y+su*14)]
    for j,(l,d) in enumerate(L):u0,u1=-1+2*j/n,-1+2*(j+1)/n;P+=[(x+w*(u0*.55+u1*.45)+d,y-su*l),(x+w*u1,y-su*(2+3*(j%2)))]
    return P+[(x+w,y+su*14)]
def rotto_(P,W,seme,x,y,w,su,L,om=0):
    H,m,T,S=tubo_h(P,W,.86,24);J=scheggiato(x,y,w,su,L);mj=masc(J);m=np.maximum(m*((YY-y)*su>-1),mj);H=np.where(H>-900,H,0);H=np.maximum(H,mj*(16+6*np.sin(XX*.55)))-6*np.abs(np.sin(S*5.2+.6))**5+rm_(10,seme)*2+grana_(seme+1,.9);p=fondi(fondi(GAMBO,SASSO,np.clip(.35+.3*rm_(24,seme+2),0,1)),TERRA,.10);p=fondi(p,('#e2dcae','#9a9668','#3c3a34'),sm(20,-6,(YY-y)*su+rm_(5,seme+7)*6)*.9);C=scur(luci(H,p,base=.31,forza=.68,cavo=.05,seme=seme+3,viola=.26,bagno=.12,luc=18),.50*sm(.1,1.,S)+om);q=[off(P,W,t,1) for t in np.linspace(0,1,24)]+[off(P,W,t,-1) for t in np.linspace(1,0,24)];k=''
    for u in(-.5,-.05,.42):k+=brush([off(P,W,t,u+.05*math.sin(t*9)) for t in np.linspace(.08,.80,7)],4.2,.3,.6,INK,.86)
    R=random.Random(seme)
    for j in range(16):t=.05+j*.055;l=R.uniform(.25,.5);k+=brush([off(P,W,t,.99),off(P,W,min(1,t+.02),.99-l)],3.2,.03,.9,INK,.85)+brush([off(P,W,t,-.99),off(P,W,min(1,t+.02),-.99+l*.6)],2.8,.03,.9,INK,.8)
    s=posa(C,m,6,seme+4,(6,9,8,.5))+clip(q,k)
    for j,(l,d) in enumerate(L):a=x+w*(-1+2*(j+.45)/len(L));s+=brush([(a,y+su*8),(a+d*.4,y-su*l*.4),(a+d*.8,y-su*l*.82)],2.6,.5,.4,INK,.82)
    return s
def gambo_giu():return rotto_([(598,930),(604,890),(596,850),(602,806)],lambda t:88-22*t,4100,602,814,32,1,[(16,-3),(40,3),(22,1),(54,-5),(26,2),(12,5)])   # quello che resta nel vaso
def gambo_su():return rotto_([(612,636),(616,664),(609,688),(612,712)],lambda t:80-16*t,4120,611,702,31,-1,[(14,-3),(36,4),(18,0),(46,-4),(28,5),(10,2)],.50*sm(694,660,YY))   # e il pezzo rimasto attaccato al pianeta
def marea_():   # la polvere si alza verso il pianeta
    P=[(388,956),(438,940),(492,924),(532,900),(556,868),(570,846),(584,852),(600,840),(618,850),(634,842),(648,866),(672,898),(712,924),(764,940),(812,956)];xs,ys=zip(*cr(P,False,6));m=masc(cr(P,False,6)+[(800,978),(600,990),(400,978)]);H=gonfia(m,46,500)+rm_(12,4140)*3+grana_(4141,1.25)+3.4*np.sin((XX-600)/(14+np.clip(YY-840,0,200)*.16)*1.6+rm_(26,4142)*1.4);C=luci(H,fondi(fondi(POL,OLIVA,np.clip(.16+.2*rm_(36,4143),0,1)),TERRA,np.clip(.10+.14*rm_(24,4144),0,.4)),base=.31,forza=.66,cavo=.05,seme=4145,viola=.2);C=scur(C,.40*sm(610,720,XX)*sm(990,900,YY)+.24*sm(620,800,XX)+.42*np.exp(-((XX-650)/150)**2-((YY-930)/36)**2));lo=np.clip((986-YY)/26,0,1);s=ombra(m*lo,8,6,9,.45)+immagine(C,m*lo)+brush(P,6,.12,.12,INK,.93);R=random.Random(19)
    for j in range(24):   # righe che salgono
        x=R.uniform(440,760);y=float(np.interp(x,xs,ys))+R.uniform(8,26);k=(600-x)/(960-820);l=R.uniform(16,38);z=[(x,y+l),(x+k*l*.34,y+l*.45),(x+k*l*.55,y)];s+=brush(z,3.8,.7,.1,INK,.85) if y+l<974 else ''
    return s
def granelli():   # quelli gia' partiti: piu' fitti in basso, poi si sparpagliano
    s='';R=random.Random(23)
    for k in range(74):
        t=R.random()**1.25;y=866-t*176;x=606+R.choice((-1,1))*(40+R.expovariate(1/(16+46*t)));q=R.choice((1.8,2.4,3.2,4.2,5.6,7.4))*(1.05-.35*t);n=R.randint(5,8);g0=R.uniform(0,6);c=R.choice((('#7c7d92','#d8dae8'),('#86848e','#cfccd6'),('#86685a','#dcb092')))
        if abs(x-606)>190 or (abs(x-606)<44 and not 742<y<764):continue
        s+=grano(dict(q=q,c=c,P=[(q*R.uniform(.7,1.2)*math.cos(g0+6.283*j/n),q*R.uniform(.7,1.2)*math.sin(g0+6.283*j/n)) for j in range(n)]),1,x,y)
        if q>3.4:s+=brush([(x,y+q+4),(x+R.uniform(-2,2),y+q+12),(x+(x-606)*-.04,y+q+R.uniform(18,30))],2.3,.1,.85,INK,.62)
    return s
BUV=((398,1024,27),(812,1010,22),(764,1090,15),(470,1096,13),(352,972,12),(858,964,9),(700,1004,8))
def vaso():
    B=bordo();F=[p for p in B if p[1]>=VY-2];F=sorted(F);P=F[::-1]+FIA[1:-1] if False else [(x,y) for x,y in F]+[(x,y) for x,y in cr(FIA,False,8)[::-1][6:-6]];m=masc(P);u=np.clip((XX-600)/300,-1,1);H=np.sqrt(np.clip(1-u*u*.93,.02,1))*150+18*np.sin(np.clip((YY-960)/180,0,1)*3.14)+rm_(46,4200)*9+rm_(18,4201)*4.6+rm_(7,4202)*1.8+grana_(4203,1.)
    yb=VY+VB*np.sqrt(np.clip(1-((XX-VX)/VA)**2,0,1));v=YY-yb;H+=15*np.exp(-((v-13)/12)**2)-9*np.exp(-((v-36)/9)**2)
    for x,y,a in BUV:q=np.hypot((XX-x)/(a*max(.5,1-.55*abs((x-600)/300))),(YY-y)/a)+rm_(7,int(x))*.06;q=np.maximum(q,0);H+=-a*.62*np.clip(1-q**2.6,0,1)+a*.34*np.exp(-((q-1.15)/.20)**2)
    p=fondi(SASSO,OLIVA,np.clip(.36+.36*rm_(50,4204),0,1));p=fondi(p,VIOLA,np.clip(.12+.2*rm_(40,4205),0,.4));p=fondi(p,TERRA,np.clip(.74*sm(40,4,v+rm_(12,4206)*7)+.10*rm_(30,4207)+.05,0,.80));C=luci(H,p,base=.31,forza=.70,cavo=.042,seme=4208,viola=.26,bagno=.08,luc=18);C=scur(C,.55*sm(.25,1.,u)+.40*sm(1080,1140,YY)+.16*sm(-.6,-1.,u)+.30*np.exp(-((v-34)/9)**2));s=posa(C,m,9.6,4209,(9,10,14,.6));R=random.Random(31);k=''
    f=lambda x,d:(x,float(VY+VB*math.sqrt(max(0,1-((x-VX)/VA)**2)))+d)
    x=316
    while x<880:e=min(886,x+R.uniform(40,120));k+=brush([f(x+(e-x)*j/6,33+2.4*math.sin(j*1.9+x)) for j in range(7)],R.uniform(5,7),.2,.3,INK,.92);x=e+R.uniform(3,14)
    for j in range(66):x=322+j*8.5;l=R.uniform(7,20)*(1+.6*sm(700,880,x));a=f(x,35);k+=brush([a,(a[0]-l*.12,a[1]+l*.55),(a[0]-l*.2,a[1]+l)],3.2,.03,.9,INK,.82)
    for j in range(40):y=960+j*4.3;xb=float(np.interp(y,[938,980,1030,1076,1108,1127],[896,894,878,850,812,780]))+7;l=R.uniform(22,70);k+=brush([(xb,y),(xb-l*.5,y+3),(xb-l,y+4)],4.4,.03,.9,INK,.9)
    for j in range(16):y=968+j*10;xb=float(np.interp(y,[938,980,1030,1076,1108,1127],[304,306,322,350,388,420]))-4;l=R.uniform(9,22);k+=brush([(xb,y),(xb+l*.5,y+1),(xb+l,y+4)],3.4,.03,.9,INK,.82)
    for x,y,a in BUV:
        e=max(.5,1-.55*abs((x-600)/300));k+=brush([(x+a*e*math.cos(g),y+a*math.sin(g)) for g in np.linspace(2.5,5.8,10)],2.6+a*.12,.3,.3,INK,.93)
        if a>12:
            for j in range(int(a/2.6)):g=2.7+2.8*j/max(1,int(a/2.6)-1);l=R.uniform(.25,.5);k+=brush([(x+a*e*.96*math.cos(g),y+a*.96*math.sin(g)),(x+a*e*(.96-l)*math.cos(g),y+a*(.96-l)*math.sin(g)+2)],2.8,.04,.9,INK,.85)
    for q in([(520,994),(512,1014),(524,1030),(514,1052)],[(524,1030),(540,1038)],[(660,1134),(668,1114),(656,1101)],[(330,1010),(346,1020),(344,1040)]):k+=brush(q,4.8,.1,.7,INK,.92)+brush([(x+2.2,y+2) for x,y in q],1.8,.2,.7,'#eceaf6',.45)
    s+=clip(P,k)+brush([p for p in F],6,.05,.05,INK,.95);return s
def targa(t='MI GIRANO',hw=112,uq=26):
    f=lambda a,b:(604+a,1064+b+7*math.sqrt(max(0,1-(a/300)**2))-7);P=[f(a,-23) for a in np.linspace(-hw,hw,11)]+[f(a,23) for a in np.linspace(hw+2,-hw-2,11)];m=masc(P);H=gonfia(m,9,120)+rm_(20,4400)*1.6+rm_(3,4401)*.6;s=posa(luci(H,fondi(('#e4dcc8','#a49884','#3a3034'),RUGGI,np.clip(.02+.35*sm(.6,1.6,rm_(14,4402)),0,.6)),base=.46,forza=.56,cavo=.03,seme=4403,bagno=.18,luc=18),m,6.6,4404,(5,8,8,.65));w=[.50 if c==' ' else (.50 if c=='I' else 1.) for c in t];cu=[sum(w[:i]) for i in range(len(w)+1)];uu=min(uq,(hw-26)*2/(cu[-1]-.22))
    def dove(a,b):i=min(len(t)-1,max(0,int(a+.06)));z=-uu*(cu[-1]-.22)/2+uu*(cu[i]+(a-i)*(w[i] if t[i]=='I' else 1));return f(z,-13+b*26+math.sin(a*1.3)*.8)
    random.seed(83);s+=scritta(t,dove,5.8,0)
    for a in(11-hw,hw-11):x,y=f(a,0);s+=f'<circle cx="{x:.1f}" cy="{y:.1f}" r="4.800" fill="{INK}"/><circle cx="{x-.7:.1f}" cy="{y-1:.1f}" r="2.900" fill="#d8dcec"/>'
    return s
FOGL=[([(566,916),(500,846),(406,812),(302,836),(226,922)],88,1),([(640,916),(706,848),(798,816),(898,842),(970,930)],82,-1)]
def foglia_(i):crateria.FOG[i]=FOGL[i];return crateria.foglia(i)
# ═══ SI MONTA: dietro i sassi lontani, poi il corpo, poi le ombre e i sassi vicini
from functools import partial
PARTI=[dentro,partial(foglia_,0),partial(foglia_,1),gambo_giu,marea_,vaso,targa,granelli,gambo_su,corpo,segni,occhi,bocca,partial(polverina,False),partial(polverina,True)]
NC=13   # le prime sono il corpo
def fai(k):
    import pezzi;foglio();pezzi.nid[0]=9900000+k*3000;random.seed(7500+k);Q.seed(7550+k);return PARTI_[k]() if k<len(PARTI_) else sasso(k-len(PARTI_))
PARTI_=PARTI;PARTI=PARTI+[None]*NS
PIAN=(8,13)   # quali parti galleggiano; prima di queste c'e' il vaso
def giro_(S,fase=0.):
    o=[]
    for i,q in enumerate(S):(x,y),d=orbita(q['g']+fase*(1+.0*i),q['r']);o.append((d,i,x,y,scala(d)))
    return sorted(o)
def monta(s):
    n=len(PARTI_);o=giro_(SAS);gh=giro_(GHI);met=lambda d,i,x,y,k:f'<g transform="translate({x:.1f},{y:.1f}) scale({k/3:.4f}) translate(-600,-600)"'+(f' style="filter:brightness({.60+.30*(d+1):.2f})"' if d<0 else '')+f'>{s[n+i]}</g>'
    om='<filter id="sfo"><feGaussianBlur stdDeviation="7"/></filter><g filter="url(#sfo)" fill="#0c0514" opacity=".66">'+''.join(f'<ellipse cx="{x+15:.1f}" cy="{y+24:.1f}" rx="{SAS[i]["q"]*k*.98:.1f}" ry="{SAS[i]["q"]*k*.80:.1f}"/>' for d,i,x,y,k in o if d>0)+'</g>'
    die=s[13]+'<g style="filter:brightness(.72)">'+''.join(grano(GHI[i],k,x,y) for d,i,x,y,k in gh if d<0)+'</g>'+''.join(met(*q) for q in o if q[0]<0);dav=s[14]+''.join(grano(GHI[i],k,x,y) for d,i,x,y,k in gh if d>=0)+''.join(met(*q) for q in o if q[0]>=0)
    return die+''.join(s[:NC])+clip(limbo(),om)+dav
def tutti(s):
    n=len(PARTI_);a,b=PIAN;salva('strati/marea.svg',1200,1200,monta(s));salva('strati/marea-vaso.svg',1200,1200,''.join(s[:a]));salva('strati/marea-pianeta.svg',1200,1200,''.join(s[a:b]));salva('strati/marea-dietro.svg',1200,1200,s[13]);salva('strati/marea-davanti.svg',1200,1200,s[14])
    for v in range(2):salva(f'strati/marea-sassi{v}.svg',1200,1200,''.join(f'<g transform="translate({(i%4)*300+150},{(i//4)*300+150}) scale(.76) translate(-600,-600)">{s[n+q]}</g>' for i,q in enumerate(range(v*16,min(NS,v*16+16)))))
    json.dump(dict(ax=AX,ay=AY,gi=GI,ox=OX,oy=OY,sassi=SAS,ghiaia=GHI),open('strati/marea-orbita.json','w'))
if __name__=='__main__':
    from multiprocessing import Pool
    with Pool(4) as p:tutti(p.map(fai,range(len(PARTI)),chunksize=1))
