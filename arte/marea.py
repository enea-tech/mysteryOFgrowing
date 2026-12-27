# Il Fior di Marea (Luna Storta): un viso di pietra galleggia a pelo della polvere, in mezzo a un cratere, come chi fa il morto. Gli anelli di roccia che gli si allargano attorno sono i petali.
# Sotto, nel contenitore dei campioni, si vede quanto e' grande il resto: e' lo stesso viso, e guarda. La targhetta dice E' TUTTO QUI. python3 marea.py -> strati/marea.svg
import sys
from crateria import *
import crateria,luna_pezzi,muschio
nero=muschio.nero;LETT=luna_pezzi.LET
LETT.update({'Q':[[(.5,0),(.08,.24),(.06,.72),(.46,1),(.86,.74),(.88,.24),(.5,0)],[(.56,.70),(1.0,1.10)]],'È':[[(.80,.04),(.06,.02),(.08,.98),(.84,.94)],[(.08,.48),(.66,.46)],[(.30,-.34),(.56,-.14)]],'U':[[(.04,0),(.02,.62),(.24,.98),(.70,.98),(.92,.62),(.92,0)]]})
ALLU=('#dfe3ee','#7d8098','#1d1a33');RUGGI=('#cc7a40','#7e341a','#260c10');LABB=('#b49aa8','#644a60','#1e0e22');VIOLA=('#b4a8d8','#544878','#160e2a');DENTI=('#f0e4c4','#a89670','#42302c');POL=('#c2c3cc','#73748a','#1f1c36');TERRA=('#e8bd94','#9c5c44','#2c1020');LUNA=('#fff6cc','#d2c07c','#54485a')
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
PIC=Posto(595,440,602,408,.835,-9,.94);GRA=Posto(500,398,574,976,2.5,-4,1.6)   # il viso che si vede, e il resto
def entra(T):
    foglio();TT=lambda P:[T(p) for p in P];O=ORI;c,z=math.cos(T.a)/T.k,math.sin(T.a)/T.k;x,y=XX-T.c[0],YY-T.c[1];k=T.k;Z=dict(XX=(T.o[0]+x*c+y*z).astype(np.float32),YY=(T.o[1]-x*z+y*c).astype(np.float32))
    Z['masc']=lambda P,z=3:O['masc'](TT(P),z);Z['brush']=lambda P,w,*q,**r:O['brush'](TT(P),w*T.kw,*q,**r);Z['shape']=lambda P,*q,**r:O['shape'](TT(P),*q,**r);Z['clip']=lambda D,s:O['clip'](TT(D),s);Z['tubo_h']=lambda P,W,sch=1.,n=14:O['tubo_h'](TT(P),lambda t:W(t)*k,sch,n);Z['solco']=lambda H,P,w,h,lab=0,*q:O['solco'](H,TT(P),w*k,h*k,lab*k,*q)
    def bz(H,cx,cy,rx,ry,h,rot=0,e=2.):c,s=math.cos(math.radians(rot)),math.sin(math.radians(rot));x,y=XX-cx,YY-cy;u=(x*c+y*s)/rx,(-x*s+y*c)/ry;H+=h*k*np.exp(-(u[0]**2+u[1]**2)**(e/2))
    Z['bozza']=bz;globals().update(Z)
OVA=[(595,140),(690,158),(766,208),(810,290),(822,372),(812,452),(790,532),(752,612),(702,678),(646,716),(595,726),(544,716),(488,678),(438,612),(400,532),(380,452),(368,372),(382,290),(426,208),(502,158)]
PEL=[(590,184),(676,190),(746,232),(788,300),(800,374),(786,452),(764,530),(724,600),(676,656),(628,688),(588,695),(536,684),(484,654),(438,598),(406,530),(388,452),(386,374),(400,300),(438,236),(512,190)]   # il pelo della polvere
OCC=((500,398),(690,398))
NAS=([(556,500),(520,534),(492,580),(478,628)],7.4,19,9),([(632,500),(670,534),(698,580),(712,628)],7.4,19,-9)
PIEG=NAS+(([(560,440),(536,456),(500,463),(458,448)],7,16,-8),([(548,468),(516,486),(476,480)],5.4,12,-5),([(630,440),(654,456),(692,463),(732,448)],7,16,8),([(642,468),(676,486),(716,480)],5.4,12,5),
      ([(436,412),(418,404),(408,388)],5,11,-5),([(438,430),(420,434),(406,428)],4.6,10,-4),([(754,412),(774,404),(784,388)],5,11,5),([(752,430),(772,434),(786,428)],4.6,10,4),
      ([(578,328),(584,356),(576,386)],6,17,5),([(610,326),(606,354),(614,386)],6,17,-5),([(442,504),(452,556),(470,602)],5.4,15,6),([(746,504),(740,556),(722,602)],5.4,15,-6),([(548,686),(594,692),(642,686)],6,12,5),
      ([(440,300),(490,276),(548,272),(588,288),(634,270),(696,276),(748,304)],6.4,17,8),([(452,262),(512,238),(562,238),(594,250),(642,234),(692,240),(738,264)],5.6,15,7),([(500,216),(556,206),(612,212),(668,206)],5,12,6))
BUCHE=((452,336,11),(748,342,8),(470,540,9),(730,520,12),(660,222,10),(548,300,5),(642,640,7))
def rilievo():   # occhiaie, zigomi, naso, pieghe e crateri, nelle coordinate in vigore
    V=np.zeros((N,N),np.float32)
    for v,(x,y) in zip((1,-1),OCC):
        X=lambda a:a if v>0 else 1190-a
        bozza(V,X(498),340,78,18,36,-12*v,2.4);bozza(V,x,y,72,44,-54,0,2.6);bozza(V,x,y,58,36,24,0,2.6);bozza(V,X(440),474,46,34,32,-20*v);bozza(V,X(470),566,36,54,-30,14*v);bozza(V,X(404),392,20,34,-14);bozza(V,X(548),506,19,18,30,0,2.4)
    Hq,mq,tq,uq=tubo_h([(592,344),(588,410),(590,470),(593,534)],lambda t:42+56*min(1,t*1.35),1.);V+=np.where(mq>.01,np.clip(1-uq*uq,0,1)**1.6*(38+34*np.clip(tq*1.3,0,1))*sm(0,.26,tq)*sm(.98,.74,tq),0)*KH;bozza(V,592,494,36,29,54,0,2.4);bozza(V,594,626,104,50,14,0,3.);bozza(V,596,694,56,18,20,0,2.4)
    for q,w,h,l in PIEG:solco(V,q,w,h,l,.15,.25)
    for x,y,a in BUCHE:q=np.hypot(XX-x,(YY-y)*1.15)/a;V+=(-a*.9*np.clip(1-q**2.4,0,1)+a*.36*np.exp(-((q-1.12)/.22)**2))*KH
    return V
def pelle(H,seme,buio,ks=1.):   # il colore della pietra, uguale nelle due misure
    p=fondi(SASSO,OLIVA,np.clip(.36+.46*rm_(56,seme)+.18*sm(470,650,YY),0,1));p=fondi(p,VIOLA,np.clip(.14+.28*rm_(44,seme+1),0,.5));p=fondi(p,CARNE,np.clip(.48*sum(ga_(x,y+6,74,44) for x,y in OCC)+.42*ga_(592,508,40,24)+.34*ga_(594,634,110,50),0,.62))
    na=.28*ga_(584,452,12,46)+.24*ga_(585,488,19,13);bu=.62*sum(ga_(x,y-24,82,28,1.3) for x,y in OCC)+.40*sum(ga_(x,y+40,62,15,1.2) for x,y in OCC)+.36*(ga_(470,572,38,58)+ga_(724,574,36,56))+.42*ga_(592,532,60,11)+.30*ga_(596,574,70,11)+.62*sm(716,830,XX+rm_(20,seme+4)*8)
    bu=bu*ks+buio;C=luci(H,p,base=.33*(ks<1)+.30*(ks>=1),forza=.70,cavo=.042,seme=seme+5,viola=.28,bagno=.09,luc=18);C=C+(1-C)*na[...,None]*esa('#d8d4e4');return scur(C,bu,.84)
KH=1.
def viso():
    global KH
    entra(PIC);KH=PIC.k;m=masc(cr(OVA,True,6));V=rilievo();foglio();H=riempi(gonfia(m,84,1500)+sfoca(V,1.5)*1.05+(rm_(24,3420)*3.+rm_(8,3421)*1.7+rm_(3,3422)*1.0)*m,m);entra(PIC)
    C=pelle(H,3430,.26*sm(.86,1.02,np.hypot((XX-594)/206,(YY-440)/256))*sm(-.2,.6,(XX-594)/206+(YY-440)/256),.62);fo=ORI['masc']([PIC(p) for p in cr(PEL,True,6)]);foglio();n=rm_(8,3700)*.10+rm_(3,3701)*.06;fo=np.clip((sfoca(fo,2.)+n*(sfoca(fo,5)*(1-sfoca(fo,5))*4)-.5)*3+.5,0,1);return ombra(fo,12,20,15,.72)+ombra(fo,3,5,5,.6)+contorno(fo,6.4,3440)+immagine(C,fo,1)
def segni():
    R=random.Random(5);entra(PIC);s=''
    for q,w,h,l in PIEG:s+=brush(q,w*1.12,.2,.45,INK,.95)
    for q in([(440,300),(490,276),(548,272)],[(634,270),(696,276),(748,304)],[(452,262),(512,238),(562,238)],[(642,234),(692,240)]):s+=brush([(x-1,y-6) for x,y in q],2.4,.3,.6,'#f0eef8',.55)
    s+=shape([(606,520),(620,510),(634,515),(626,526),(611,527)],'#0c050c')+shape([(580,521),(566,511),(553,516),(561,527),(576,527)],'#0c050c')+brush([(578,532),(593,539),(609,531)],5,.2,.2)+brush([(642,492),(652,507),(645,522),(632,529)],6.4,.2,.3)+brush([(542,494),(533,509),(540,524),(553,530)],6.4,.2,.35)+brush([(587,548),(584,566)],3.6,.1,.7)+brush([(604,548),(606,566)],3.6,.1,.7)+brush([(612,430),(620,454),(634,476)],4.8,.7,.2,INK,.9)
    for j in range(14):y=420+j*5.8;s+=brush([(630+j*.9,y),(618+j*1.,y+3),(608+j*.9,y+3)],3.,.03,.9,INK,.75)
    for x,y,a in BUCHE:s+=brush([(x+a*math.cos(g),y+a*.86*math.sin(g)) for g in np.linspace(2.4,6.0,9)],3.6,.3,.3,INK,.9)
    for q in([(420,470),(436,488),(430,510),(446,530)],[(436,488),(454,492)],[(688,196),(700,226),(690,246),(706,268)],[(700,226),(716,232)]):s+=brush(q,4,.1,.7,INK,.92)+brush([(x+2,y+2) for x,y in q],1.8,.2,.7,'#eceaf6',.5)
    E=cr(PEL,True,8);n=len(E)
    for j in range(44):   # l'ombra dal lato destro, a tratti che seguono la guancia
        x,y=E[int(n*(.10+.37*j/44))];l=R.uniform(18,46);s+=brush([(x+6,y),(x-l*.5,y-1),(x-l,y+3)],4.6,.03,.9,INK,.9)
    for j in range(26):x,y=E[int(n*(.60+.26*j/26))];l=R.uniform(12,28);s+=brush([(x-5,y),(x+l*.5,y+1),(x+l,y+5)],3.8,.03,.9,INK,.84)
    for x0,v in((458,1),(738,-1)):
        for j in range(10):t=j/9;x,y=x0+v*16*t,536+76*t;l=22*R.uniform(.7,1.3);s+=brush([(x,y),(x+v*l*.5,y+l*.2),(x+v*l,y+l*.36)],3.6,.05,.85,INK,.85)
    foglio();return s
# ═══ GLI OCCHI: l'iride e' una luna piena, in tutte e due le misure
MARI=((-7,-6,5.5),(6,-9,3.4),(9,5,4.6),(-3,10,4.),(-12,4,2.8),(2,-14,2.2),(13,-3,2.))
def occhio(i,T,seme,ape=1.,pup=7.2,vene=15,cig=True):
    global KH
    entra(T);(x,y),v=OCC[i],(1 if i==0 else -1);A=[(x+v*a,y+b*(ape if b<0 else 1)) for a,b in((-57,10),(-42,-12),(-9,-25),(27,-22),(54,2),(36,19),(3,25),(-32,21))];D=cr(A,True,8);m=masc(D);ix,iy=x+(2 if i else 0),y+1;d=np.hypot(XX-ix,YY-iy);an=np.arctan2(YY-iy,XX-ix);r=np.hypot((XX-x)/62,(YY-y+1)/50);ri=21.5
    H=(np.sqrt(np.clip(1-r*r,0,1))*52*T.k+rm_(6,seme)*.7);p=fondi(('#f4ecdc','#b8a8a4','#48304a'),('#d0685c','#8c302e','#2a0a18'),np.clip(sm(28,62,d)*.80+.2*rm_(9,seme+2),0,1));mac=np.zeros((N,N),np.float32)
    for a,b,q in MARI:e=np.hypot(XX-ix-a,YY-iy-b)/q;mac=np.maximum(mac,sm(1.05,.75,e))
    fib=.5+.5*np.sin(an*29+rm_(9,seme+3)*2);ir=sm(ri+1,ri-1,d);p=fondi(p,LUNA,ir);p=fondi(p,('#a8a294','#787284','#322c44'),ir*np.clip(mac*.72+.20*rm_(5,seme+4)+.16*fib*sm(8,14,d),0,.85));p=fondi(p,('#3a3448','#1c1828','#08060e'),np.exp(-((d-ri)/2.4)**2)*.92);p=fondi(p,('#07050c',)*3,sm(pup+.9,pup-.2,d));p=fondi(p,('#fffbe8','#e8d890','#8a7a4a'),.8*np.exp(-((d-pup-2.2)/1.7)**2))
    C=luci(H,p,base=.47,forza=.46,cavo=0,seme=seme+6,bagno=.22,luc=30);om=sfoca(np.roll(1-m,int(13*max(1,T.k*.8)),0),8*max(1,T.k*.8));C=C*(1-np.clip(om*(1.2 if T.k>1 else .85),0,.80))[...,None];s=immagine(C,m);R=random.Random(seme);w=''
    for k in range(vene):h=(k+R.uniform(0,1.))*6.283/vene;z=R.uniform(-.24,.24);n_=R.uniform(3,14);w+=brush([(x+math.cos(h)*60,y+math.sin(h)*32),(ix+math.cos(h+z)*(ri+n_+14)+R.uniform(-3,3),iy+math.sin(h+z)*(ri+n_+8)),(ix+math.cos(h-z)*(ri+n_+5),iy+math.sin(h-z)*(ri+n_+2)),(ix+math.cos(h+z*.5)*(ri+n_),iy+math.sin(h+z*.5)*(ri+n_*.7))],R.uniform(1.8,3.),.02,.8,'#a02a24',.85)
    gx,gy=T((ix-9,iy-9));k=T.k;s+=ORI['clip']([T(q) for q in D],w+f'<ellipse cx="{gx:.1f}" cy="{gy:.1f}" rx="{5.4*k:.1f}" ry="{4.2*k:.1f}" transform="rotate(-24 {gx:.1f} {gy:.1f})" fill="#fdfff8" opacity=".95"/>')
    P=A[:5];s+=brush(P,14.5,.10,.10)+brush(A[4:]+[A[0]],7,.15,.15)+brush([(a+1,b+5.5) for a,b in A[4:]+[A[0]]],4.4,.25,.25,'#d89084',.9)
    # la palpebra pesante, a due pieghe
    s+=brush([(x-v*58,y-6),(x-v*38,y-27),(x-v*4,y-39),(x+v*30,y-35),(x+v*59,y-11)],6.4,.2,.25)+brush([(x-v*46,y-30),(x-v*8,y-48),(x+v*30,y-45)],3.8,.3,.5,INK,.8);L=cr(P,False)
    for j in range(10):t=(j+.7)/10.4;a=at(L,t);s+=brush([(a[0],a[1]-5),(a[0]+v*(t-.5)*6,a[1]-10),(a[0]+v*(t-.5)*10,a[1]-15)],3.2,.05,.9,INK,.85)
    if cig:   # il sopracciglio: alto verso il naso, come chi aspetta che passi
        B=cr([(x-v*80,y-34),(x-v*50,y-54),(x-v*10,y-64),(x+v*28,y-70),(x+v*56,y-72)],False)
        for j in range(48):t=j/47;a=at(B,t);l=R.uniform(9,16)*(.6+.8*math.sin(math.pi*min(1,t*.9+.1)));g=(-math.pi if v>0 else 0)+v*(.42+.9*t)+R.uniform(-.25,.25);q=[(a[0]+R.uniform(-2,2),a[1]+R.uniform(-3,4)),(a[0]+l*.5*math.cos(g),a[1]+l*.5*math.sin(g)-1),(a[0]+l*math.cos(g+.15*v),a[1]+l*math.sin(g+.15*v))];s+=brush(q,R.uniform(4.,6.),.05,.85,INK,.95)
    foglio();return s
def occhi():return occhio(0,PIC,3500,1.02)+occhio(1,PIC,3520,.95)
# ═══ LA BOCCA: appena aperta, e la polvere ci entra
def labbro(P,W,q,v):
    H,ml,tt,u=tubo_h(P,W,.85);H=np.maximum(H,0)+np.sin(tt*52+u*2.4+rm_(30,q+5)*4)*.7+rm_(7,q)*1.6+rm_(2.8,q+6)*.6;s=posa(luci(H,fondi(LABB,SASSO,np.clip(.50+.26*rm_(26,q+1),0,1)),base=.30,forza=.62,cavo=.05,seme=q+2,bagno=.12,luc=22,viola=.15),ml,4.4,q+1,(2,5,6,.55));C_=cr(P,False);R=random.Random(q)
    for g in(.10,.19,.28,.37,.46,.55,.64,.73,.82,.90):a=at(C_,g+R.uniform(-.015,.015));w=W(g)*.5;s+=brush([(a[0],a[1]-v*w*.7),(a[0]+R.uniform(-3,3),a[1]-v*w*.15),(a[0]+R.uniform(-3,3),a[1]+v*w*R.uniform(0,.6))],R.uniform(3.,4.4),.06,.8,INK,.88)
    return s
def bocca():
    entra(PIC);BO=[(506,630),(534,614),(566,605),(596,608),(626,604),(658,612),(684,628),(660,644),(628,652),(594,654),(560,652),(530,645)];D=cr(BO,True,8);m=masc(D);R=random.Random(9);C=rampa(('#5a2438','#240a1a','#0a030a'),np.clip(.40+.12*rm_(14,3600),0,1));s=immagine(C,m);t=''
    X=[524,548,572,597,622,646,668]
    for i in range(6):
        if i==4:continue
        a,b=X[i]+1.2,X[i+1]-1.2;q=(a+b)/2;y0,y1=600,(626,631,634,632,0,627)[i];P=[(a,y0),(b,y0),(b+.6,(y0+y1)/2),(b-2.6,y1-3),(q+R.uniform(-3,3),y1+1.2),(a+2.6,y1-3),(a-.6,(y0+y1)/2)];mt=masc(cr(P,True,5));t+=posa(scur(luci(gonfia(mt,8,60)+rm_(4,3610+i)*.6,fondi(DENTI,('#b89058','#684628','#2a1414') if i%3 else SASSO,np.clip(.34+.3*rm_(12,3611+i),0,1)),base=.36,forza=.60,seme=3612+i,cavo=.03,bagno=.3,luc=26),.55*sm(620,602,YY)),mt,3.4,3613+i,(1,4,4,.6))
    P=[(500,640),(520,641),(546,636),(572,641),(600,637),(630,642),(658,636),(690,632),(690,670),(500,670)];mp=masc(cr(P,True,5));H=rm_(8,3630)*2+grana_(3631,.9)+gonfia(mp,8,60);t+=immagine(luci(H,fondi(POL,OLIVA,.2),base=.33,forza=.62,cavo=.05,seme=3632),mp)+brush(P[1:7],3.6,.2,.2,INK,.9)
    s+=clip(D,t+nero(np.clip(sfoca(1-m,5)*1.4-.35,0,.75)*m,'#0a0614'))
    s+=labbro([(500,630),(526,646),(558,658),(594,661),(630,658),(664,647),(690,628)],lambda t:9+15*math.sin(math.pi*t)**.8,3640,1)+labbro([(494,632),(516,613),(548,600),(580,594),(596,599),(612,593),(646,598),(676,611),(697,630)],lambda t:8+12*math.sin(math.pi*t)**.7,3650,-1);foglio();return s
# ═══ LA POLVERE CHE LO TIENE: increspata tutto attorno
POZ=(600,410,268,240)
def polvere():   # la conca, con le onde ferme che partono dal viso e diventano larghe come il cratere
    cx,cy,a,b=POZ;R=random.Random(12);bo=[(cx+a*math.cos(g)*(1+.022*math.sin(g*7+1)+.016*math.sin(g*13)),cy+b*math.sin(g)*(1+.026*math.sin(g*6)+.018*math.sin(g*11+2))) for g in np.linspace(0,6.283,90)[:-1]];m=ORI['masc'](bo);entra(PIC);fn=np.hypot((XX-593)/206,(YY-440)/258);foglio();q=np.hypot((XX-cx)/a,(YY-cy)/b);r=np.clip((fn-1)/np.maximum((fn-1)+(1-q)*1.25,1e-3),-.2,1.2);r=sfoca(r.astype(np.float32),2)
    fa=r*3.3+.18+rm_(34,3702)*.035;H=22*np.exp(-np.maximum(r,0)/.12)+7.5*np.cos((fa-.5)*6.283)*(1-.45*np.clip(r,0,1))+rm_(20,3703)*2.6+grana_(3704,1.1)-13*np.exp(-((q-1.0)/.07)**2);BU=((374,470,15),(822,340,12),(834,470,9))
    for x,y,s_ in BU:e=np.hypot((XX-x)/s_,(YY-y)/(s_*.8));H+=-s_*.7*np.clip(1-e**2.4,0,1)+s_*.34*np.exp(-((e-1.15)/.22)**2)
    p=fondi(fondi(POL,OLIVA,np.clip(.16+.18*rm_(50,3705),0,1)),TERRA,np.clip(.08+.12*rm_(40,3706),0,.3));C=luci(H,p,base=.34,forza=.66,cavo=.05,seme=3707,viola=.22);C=scur(C,.50*sm(.74,1.0,q)*sm(cy+30,cy-90,YY-.5*(XX-cx))+.16);s=immagine(C,m)
    gy,gx=np.gradient(fa);pe=np.abs(np.mod(fa,1)-.5)/np.maximum(np.hypot(gx,gy),1e-4);lar=1.9+1.0*rm_(18,3710);s+=nero(np.clip(lar-pe+.5,0,1)*sm(-.95,-.55,rm_(15,3711))*(r>.04)*(r<.90)*(q<.95)*m*.93,INK)+nero(np.clip(1.3+.5*rm_(9,3712)-np.abs(pe-4.6),0,1)*sm(.1,.4,rm_(13,3713))*(np.mod(fa,1)<.5)*(r>.04)*(r<.88)*(q<.94)*m*.8,INK);k=''
    for j in range(120):g=R.uniform(0,6.283);z=R.uniform(.6,.97);x,y=cx+a*z*math.cos(g),cy+b*z*math.sin(g);k+=f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{R.uniform(.9,2.4):.1f}" fill="{INK}" opacity=".8"/>'
    for x,y,s_ in BU:k+=brush([(x+s_*math.cos(g),y+s_*.8*math.sin(g)) for g in np.linspace(2.5,6.1,9)],3.2,.3,.3,INK,.9)
    s+=clip(bo,'<g>'+k+'</g>');return s+brush(bo,5.4,0,0,INK,.92,closed=True)
def lembi():   # dove la polvere gli torna addosso: il mento e una tempia affondano, senza taglio
    s='';E=cr(PEL,True,10);n=len(E)
    for q0,q1,al,se in((.36,.66,15,3750),(.71,.83,10,3760)):
        R=random.Random(se);A=[E[int(n*(q0+(q1-q0)*j/14))] for j in range(15)];D=[]
        for j,(x,y) in enumerate(A):u=j/14;f=al*math.sin(math.pi*u)**.8*(1+.30*math.sin(j*1.3+se)+.12*math.sin(j*2.9));dx,dy=593-x,440-y;l=math.hypot(dx,dy);D.append((x+dx/l*f,y+dy/l*f))
        O_=[(x+(x-593)*.07,y+(y-440)*.07) for x,y in A];P=[PIC(p) for p in D]+[PIC(p) for p in O_[::-1]];m=masc(P);H=gonfia(m,9,60)+rm_(9,se)*2.4+grana_(se+1,1.1);C=scur(luci(H,fondi(POL,OLIVA,.18),base=.31,forza=.62,cavo=.05,seme=se+2),.26);fu=ORI['masc']([PIC(p) for p in D]+[PIC((x+(x-593)*.035,y+(y-440)*.035)) for x,y in A[::-1]]);s+=ombra(m*sfoca(fu,3),1,2,4,.45)+immagine(C,m*np.clip(sfoca(fu,3)*1.6,0,1))+brush([PIC(p) for p in D],4.2,.35,.35,INK,.88)
        for j in range(9):x,y=PIC(D[1+j]);l=R.uniform(4,9);s+=brush([(x-l,y+7),(x,y+5),(x+l,y+7.5)],2.4,.3,.7,INK,.7)
    return s
# ═══ I PETALI: anelli di roccia, a lastre. (centro y, dentro, fuori, quante, scarto, terra arancione)
ANE=((412,(346,284),(456,366),9,.30,.74),(411,(290,250),(396,324),8,.02,.36),(410,(236,208),(334,282),7,.36,.10))
def lastra(k,i):
    cy,(ax,ay),(bx,by),n,sc,te=ANE[k];cx=600;R=random.Random(900+k*50+i);pa=6.283/n;g0=sc+i*pa+R.uniform(-.05,.05);g1=g0+pa*R.uniform(1.0,1.10);am=R.uniform(-.05,.075)*(1.2 if k==0 else .7);tac=R.uniform(.25,.75);Pt=lambda g,r:(cx+(ax+(bx-ax)*r)*math.cos(g),cy+(ay+(by-ay)*r)*math.sin(g))
    F=[(0,-.35),(-.015,.25),(-.01,.58),(.04,.82),(.15,.99+am*2),(.32,1.07+am*4),(.52,1.10+am*4),(.70,1.06+am*4),(.86,.98+am*2),(.96,.80),(1.01,.56),(1.015,.25),(1.0,-.35)]
    if (i+k)%2:F[5:8]=[(tac-.10,1.08+am*4),(tac-.01,.95+am*4),(tac+.07,1.09+am*4)]   # una sbeccatura si', una no
    V=[Pt(g0+(g1-g0)*u+R.uniform(-.008,.008),r+R.uniform(-.035,.035)) for u,r in F];P=[]
    for a,b in zip(V,V[1:]):q=max(1,int(math.dist(a,b)/15));P+=[(a[0]+(b[0]-a[0])*j/q+(R.uniform(-2.6,2.6) if j else 0),a[1]+(b[1]-a[1])*j/q+(R.uniform(-2.6,2.6) if j else 0)) for j in range(q)]
    P.append(V[-1]);m=masc(P);gm=(g0+g1)/2;sp=int(13+5*max(0,math.sin(gm)));mt=m.copy()
    for j in range(2,sp+1,2):mt=np.maximum(mt,np.pad(m,((j,0),(int(j*.3),0)))[:N,:N])
    se=5000+k*400+i*30;ct=luci(rm_(5,se)*1.6+rm_(14,se+1)*2,fondi(fondi(SASSO,VIOLA,.18),TERRA,te*.5),base=.13,forza=.5,seme=se+2);s=posa(ct,mt,8.4,se+3,(8,15,13,.66))
    q=np.hypot((XX-cx)/bx,(YY-cy)/by);qi=.5*(ax/bx+ay/by);t=(q-qi)/(1-qi);st=t*2.6+rm_(26,se+4)*.10+.42;fr=np.mod(st,1);H=gonfia(m,20,160)+15*t+9*fr**1.6*sm(1.,.86,fr)+11*np.exp(-((t-.95)/.10)**2)+rm_(26,se+5)*3.+grana_(se+6,1.25);M_=[Pt(gm+R.uniform(-.05,.05),1.05),Pt(gm+R.uniform(-.07,.07),.62),Pt(gm+R.uniform(-.05,.05),.30)];solco(H,M_,4.6,13,4,.05,.6) if (i+k)%3==1 else None
    p=fondi(SASSO,OLIVA,np.clip(R.uniform(.15,.6)+.16*rm_(60,se+7),0,1));p=fondi(p,VIOLA,np.clip(R.uniform(.05,.3)+.10*rm_(50,se+8),0,.45));p=fondi(p,TERRA,np.clip(te*(1.2*sm(.30,1.05,t+rm_(16,se+9)*.06)),0,.86));C=luci(H,p,base=.30+.02*sm(.60,1.,t),forza=.58,cavo=.045,seme=se+10,viola=.26,bagno=.08,luc=18);an=np.mod(np.arctan2((YY-cy)/by,(XX-cx)/bx)-g0,6.283)/(g1-g0);an=np.where(an>3,an-6.283/(g1-g0),an)
    C=scur(C,.84*sm(.86,.26,t)**1.3+.30*sm(.18,.0,an)*(.4+.6*(math.cos(gm)<0))+.30*sm(.80,1.0,an)*(math.sin(gm)>-.3)+.16*max(0,math.sin(gm))*sm(.4,1.,t));s+=immagine(C,m)+brush(P[3:-3],4.6,.08,.08,INK,.95);z=''
    ph=None
    for lv in(.60,):   # gli anelli: linee parallele all'orlo, spezzate
        u=R.uniform(.02,.10)
        while u<.95:e=min(.98,u+R.uniform(.28,.6));L=[Pt(g0+(g1-g0)*(u+(e-u)*j/7),lv+.03*math.sin(j*1.1+i)+am*2*lv) for j in range(8)];z+=brush(L,R.uniform(5.,7.),.25,.4,INK,.93)+brush([(x-1.4,y-3.4) for x,y in L[1:6]],2.,.3,.6,'#f4ead8',.45);u=e+R.uniform(.03,.10)
        for j in range(13):
            if R.random()<.30:continue
            u=.05+j*.073;l=R.uniform(.12,.30);z+=brush([Pt(g0+(g1-g0)*u,lv+.01),Pt(g0+(g1-g0)*(u+.01),lv-l*.5),Pt(g0+(g1-g0)*(u+.015),lv-l)],3.6,.04,.9,INK,.86)
    if (i+k)%3==1:z+=brush(M_,6,.05,.7,INK,.93)+brush([(x+2.4,y+1.6) for x,y in M_],2.,.1,.8,'#f0e6da',.5)
    for j in range(9):u=R.uniform(.06,.94);v=1.04+am*4-.10*abs(2*u-1)**3;l=R.uniform(.07,.16);z+=brush([Pt(g0+(g1-g0)*u,v),Pt(g0+(g1-g0)*(u+.01),v-l*.5),Pt(g0+(g1-g0)*(u-.006),v-l)],3.6,.03,.9,INK,.88)
    for u,v in((.03,1),(.97,-1)):   # ombra dei fianchi
        for j in range(8):r=.15+j*.10;l=R.uniform(.05,.12);z+=brush([Pt(g0+(g1-g0)*u,r),Pt(g0+(g1-g0)*(u+v*l*.5),r+.01),Pt(g0+(g1-g0)*(u+v*l),r+.03)],3.2,.04,.9,INK,.86)
    for j in range(7):x,y=Pt(g0+(g1-g0)*R.uniform(.1,.9),R.uniform(.3,.95));z+=f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{R.uniform(1.2,2.6):.1f}" fill="{INK}" opacity=".8"/>'
    if (i+k)%3==0:a=R.uniform(7,11);x,y=Pt(gm+R.choice((-1,1))*pa*.24,.55);z+=f'<ellipse cx="{x:.1f}" cy="{y:.1f}" rx="{a:.1f}" ry="{a*.78:.1f}" fill="#1a1426" opacity=".72"/>'+brush([(x+a*math.cos(g),y+a*.78*math.sin(g)) for g in np.linspace(.3,2.8,7)],2.6,.3,.3,'#f0eadc',.8)+brush([(x+a*math.cos(g),y+a*.78*math.sin(g)) for g in np.linspace(3.2,6.2,7)],3.4,.2,.2,INK,.95)
    return s+clip(P,z)
def anello(k,meta):   # prima le pari, poi le dispari sopra
    n=ANE[k][3];o=[i for i in range(n) if i%2==0]+[i for i in range(n) if i%2];h=(len(o)+1)//2;return ''.join(lastra(k,i) for i in(o[:h] if meta==0 else o[h:]))
# ═══ IL CONTENITORE: vetro spesso fra due ghiere, con dentro il resto
RV=296
ar=lambda y0,b,R=RV:(lambda x:y0+b*math.sqrt(max(0,1-((x-600)/R)**2)))
def fascia(y0,b0,y1,b1,R,n=40):f,g=ar(y0,b0,R),ar(y1,b1,R);X=[600+R*math.sin(u) for u in np.linspace(-math.pi/2,math.pi/2,n)];return [(x,f(x)) for x in X]+[(x,g(x)) for x in X[::-1]]
VET=fascia(812,24,1086,21,RV)
def resto():   # lo stesso viso, grande quattro volte
    global KH
    m=masc(VET);entra(GRA);KH=GRA.k;V=rilievo();b=.30*sm(560,640,XX)-.50*sm(716,812,XX);H=sfoca(V,2.6)*.62+rm_(40,4000)*4+rm_(12,4001)*1.8+grana_(4002,.8);C=pelle(H,4010,b,.72);foglio();u=np.clip((XX-600)/RV,-1,1);C=scur(C,.72*np.abs(u)**5+.42*sm(900,850,YY)+.22*sm(1050,1100,YY),.86);s=immagine(C,m);R=random.Random(31);entra(GRA);z=''
    for q,w,h,l in PIEG:z+=brush(q,w*.95,.2,.45,INK,.95)
    for q,w in(([(412,352),(446,328),(492,322),(540,332)],5),([(430,470),(470,500),(520,502),(560,486)],4.6),([(400,380),(410,398),(404,418)],4.6),([(566,372),(574,394),(568,420)],4.8)):z+=brush(q,w,.2,.5,INK,.92)
    for x,y,a in BUCHE:z+=brush([(x+a*math.cos(g),y+a*.86*math.sin(g)) for g in np.linspace(2.4,6.0,9)],3.4,.3,.3,INK,.9)
    for j in range(30):t=j/29;x,y=560+26*math.sin(t*3),352+t*92;l=R.uniform(6,15);z+=brush([(x+12,y),(x+12-l*.5,y+1.4),(x+12-l,y+3)],2.6,.04,.9,INK,.82)
    for j in range(34):t=j/33;x=440+120*t;y=443+20*math.sin(math.pi*t);l=R.uniform(4,10);z+=brush([(x,y),(x+1,y+l*.5),(x-1,y+l)],2.3,.05,.9,INK,.8)
    for j in range(26):t=j/25;x=436+126*t;y=346-14*math.sin(math.pi*t);l=R.uniform(4,10);z+=brush([(x,y),(x+1,y+l*.5),(x+1,y+l)],2.3,.05,.9,INK,.8)
    for j in range(40):x,y=R.uniform(392,610),R.uniform(330,440);X,Y=GRA((x,y));z+=f'<circle cx="{X:.1f}" cy="{Y:.1f}" r="{R.uniform(1.2,2.8):.1f}" fill="{INK}" opacity=".7"/>'
    foglio();return s+clip(VET,z)
def occhione():return clip(VET,occhio(0,GRA,4100,1.02,6.4,23,False))
def vetro():   # la polvere sopra di lui, i riflessi, lo spessore
    m=masc(VET);R=random.Random(44);X=np.linspace(300,900,26);f=ar(884,20);P=[(x,f(x)+6*math.sin(x*.021+1)+4*math.sin(x*.057)+R.uniform(-2,2)) for x in X];Q_=[(300,790)]+P+[(900,790)];mp=masc(cr(P,False,4)+[(900,790),(300,790)])*m;xs,ys=zip(*cr(P,False,4));z=np.clip(np.interp(XX,xs,ys).astype(np.float32)-YY,0,90);H=16*(1-np.exp(-z/9))+rm_(12,4200)*3.2+grana_(4201,1.3);u=np.clip((XX-600)/RV,-1,1);C=luci(H,fondi(fondi(POL,OLIVA,np.clip(.2+.3*rm_(36,4203),0,1)),TERRA,.06),base=.33,forza=.64,cavo=.05,seme=4205);C=scur(C,.70*np.abs(u)**5+.50*sm(856,826,YY));s=ombra(mp,2,12,10,.6,m)+immagine(C,mp);k=brush(P,5.6,.05,.05,INK,.93)
    for j in range(50):x=R.uniform(318,882);y=float(np.interp(x,xs,ys))-R.uniform(5,40);l=R.uniform(5,13);k+=brush([(x-l,y+1),(x,y-1),(x+l,y+1.5)],2.8,.3,.7,INK,.7)
    # polvere anche negli angoli in basso
    for x0,v in((300,1),(900,-1)):
        P2=[(x0,1040),(x0+v*34,1052),(x0+v*74,1070),(x0+v*122,1084),(x0+v*168,1100),(x0+v*170,1120),(x0,1120)];m2=masc(cr(P2,True,5))*m;s+=immagine(scur(luci(rm_(12,4210)*3+grana_(4211,1.3),fondi(POL,TERRA,.25),base=.30,forza=.64,cavo=.05,seme=4212),.62*np.abs(u)**6),m2);k+=brush(P2[:5],5,.05,.2,INK,.92)
    s+=clip(VET,k)
    # il vetro: una riga di luce lunga, una corta, e lo spessore ai lati
    b=lambda a,b_:np.exp(-((u-a)/b_)**2);ri=(.46*sm(.012,.0,np.abs(u+.80)-.030)+.22*sm(.012,.0,np.abs(u+.70)-.014)+.20*sm(.02,.0,np.abs(u-.80)-.022))*sm(846,872,YY)*sm(1092,1060,YY)*(.75+.25*rm_(26,4220));s+=immagine(np.ones((N,N,3),np.float32)*esa('#eef4ff'),np.clip(ri,0,.6)*m);v=.62*b(-1.,.045)+.62*b(1.,.045);s+=immagine(np.ones((N,N,3),np.float32)*esa('#9fb4c8'),np.clip(v*.5,0,.5)*m)
    # l'incrinatura: due rami dritti, e un buchino da cui esce polvere
    X0,Y0=838,1046
    for q,w in(([(X0,Y0),(X0-10,Y0-26),(X0-4,Y0-50),(X0-20,Y0-84),(X0-14,Y0-112)],4.6),([(X0-4,Y0-50),(X0+12,Y0-70),(X0+10,Y0-92)],3.6),([(X0,Y0),(X0-26,Y0+6),(X0-46,Y0-4),(X0-74,Y0+4)],4.)):
        for a,c in zip(q,q[1:]):s+=brush([a,((a[0]+c[0])/2,(a[1]+c[1])/2),c],w*1.1,.05,.05,INK,.95)+brush([(a[0]+2.8,a[1]+1.6),((a[0]+c[0])/2+2.8,(a[1]+c[1])/2+1.6),(c[0]+2.8,c[1]+1.6)],1.5,.1,.1,'#e6eef8',.62)
    Z=[(X0-15,Y0-7),(X0-6,Y0-9),(X0-3,Y0-19),(X0+5,Y0-9),(X0+17,Y0-11),(X0+12,Y0+2),(X0+18,Y0+13),(X0+5,Y0+11),(X0,Y0+20),(X0-6,Y0+8),(X0-17,Y0+8),(X0-10,Y0)];s+=f'<path d="M'+'L'.join(f'{a} {b_}' for a,b_ in Z)+f'Z" fill="#0b0612" stroke="{INK}" stroke-width="4.4" stroke-linejoin="round"/>'+brush([Z[7],Z[8],Z[9]],2.,.1,.1,'#dfe8f4',.8)+brush([Z[10],Z[9]],2.,.1,.1,'#dfe8f4',.7)+brush([Z[5],Z[6]],1.8,.1,.1,'#dfe8f4',.6)
    return s+contorno_linea(VET,8)
def contorno_linea(P,w):return brush(P+[P[0]],w,0,0,INK,1)
def ghiera(y0,b0,y1,b1,R_,seme,bulloni):
    P=fascia(y0,b0,y1,b1,R_);m=masc(P);u=np.clip((XX-600)/R_,-1,1);c=np.sqrt(np.clip(1-u*u,0,1));ya=y0+b0*c;yb_=y1+b1*c;v=np.clip((YY-ya)/(yb_-ya),0,1);H=np.sqrt(np.clip(1-(2*v-1)**2*.92,0,1))*20+c*60+3.4*np.exp(-((v-.14)/.05)**2)*2-5*np.exp(-((v-.24)/.035)**2)+3.4*np.exp(-((v-.88)/.05)**2)*2-5*np.exp(-((v-.78)/.035)**2)+rm_(30,seme)*2.6+grana_(seme+1,.55);R=random.Random(seme)
    for _ in range(4):x=600+R_*R.uniform(-.75,.75);y=(y0+y1)/2+b0*.8+R.uniform(-8,8);H-=R.uniform(4,8)*np.exp(-(((XX-x)/R.uniform(14,26))**2+((YY-y)/R.uniform(8,14))**2))
    ru=np.clip(sm(.55,.95,rm_(18,seme+4)*.8+rm_(6,seme+5)*.4)+.55*sm(.80,1.,v+rm_(9,seme+6)*.1),0,1);C=luci(H,fondi(ALLU,RUGGI,ru*.85),base=.33,forza=.66,cavo=.05,seme=seme+7,viola=.25,bagno=.20,luc=16);C=scur(C,.62*np.abs(u)**4+.34*sm(.6,1.,v));s=posa(C,m,8.6,seme+8,(5,10,10,.6));k=''
    f=lambda x,z:(x,float(np.interp(z,[0,1],[ar(y0,b0,R_)(x),ar(y1,b1,R_)(x)])))
    for z,w in((.24,4.),(.78,4.)):
        x=600-R_*.985
        while x<600+R_*.97:e=min(600+R_*.985,x+R.uniform(60,170));k+=brush([f(x+(e-x)*j/8,z) for j in range(9)],w*R.uniform(.8,1.2),.15,.2,INK,.9);x=e+R.uniform(2,9)
    for j in range(34):x=600+R_*(.55+.43*j/34);l=R.uniform(8,22);a=f(x,.80);k+=brush([a,(a[0]-2,a[1]-l*.5),(a[0]-3,a[1]-l)],3.2,.04,.9,INK,.85)
    for j in range(16):x=600-R_*(.97-.30*j/16);l=R.uniform(6,14);a=f(x,.80);k+=brush([a,(a[0]+2,a[1]-l*.5),(a[0]+3,a[1]-l)],2.8,.04,.9,INK,.8)
    for x in bulloni:X,Y=f(x,.51);k+=f'<circle cx="{X+1.4:.1f}" cy="{Y+2.2:.1f}" r="7.4" fill="{INK}"/><circle cx="{X:.1f}" cy="{Y:.1f}" r="5.6" fill="#9a9cb2"/><circle cx="{X-1.4:.1f}" cy="{Y-1.6:.1f}" r="2.6" fill="#eceff8"/>'+brush([(X-3.6,Y+1.6),(X+3.4,Y-1.4)],1.8,.05,.05,INK,.85)
    return s+clip(P,k)
def ghiere():return ghiera(1076,21,1118,16,314,4300,(322,378,850,892))+ghiera(806,24,850,24,308,4340,(330,386,486,600,714,814,870))+fermi()
def fermi():   # due leve a scatto, piccole
    s=''
    for x,g in((430,4),(770,-4)):
        y=ar(850,24,308)(x)-20;P=[(x-15,y-16),(x+15,y-16+g*.3),(x+13,y+26),(x+7,y+34),(x-7,y+34),(x-13,y+26)];m=masc(P);s+=posa(luci(gonfia(m,9,90)+rm_(6,4390)*1.2,fondi(ALLU,RUGGI,np.clip(.30+.6*rm_(10,4391+int(x)),0,1)),base=.38,forza=.62,cavo=.05,seme=4392,bagno=.2,luc=18),m,5.6,4393,(4,7,6,.6))+brush([(x-9,y+4),(x,y+6),(x+9,y+4)],3.4,.1,.1)+f'<circle cx="{x}" cy="{y-7}" r="3.6" fill="{INK}"/><circle cx="{x-1}" cy="{y-8}" r="1.7" fill="#e8ecf6"/>'
    return s
def targa():
    f=lambda a,b:(600+a,ar(1097,18.5,314)(600+a)+b);P=[f(a,-19) for a in np.linspace(-126,126,13)]+[f(a,19) for a in np.linspace(128,-128,13)];m=masc(P);H=gonfia(m,9,120)+rm_(20,4400)*1.6+rm_(3,4401)*.6;s=posa(luci(H,fondi(('#e4dcc8','#a49884','#3a3034'),RUGGI,np.clip(.02+.35*sm(.6,1.6,rm_(14,4402)),0,.6)),base=.46,forza=.56,cavo=.03,seme=4403,bagno=.18,luc=18),m,6.2,4404,(4,7,7,.65));t='È TUTTO QUI';w=[.60 if c==' ' else (.45 if c=='I' else 1.) for c in t];cu=[sum(w[:i]) for i in range(len(w)+1)];uu=min(22,196/(cu[-1]-.22))
    def dove(a,b):i=min(len(t)-1,max(0,int(a+.06)));z=-uu*(cu[-1]-.22)/2+uu*(cu[i]+a-i);return f(z,-10.5+b*21+math.sin(a*1.3)*.8)
    random.seed(83);s+=scritta(t,dove,5.,0)
    for a in(-117,117):x,y=f(a,0);s+=f'<circle cx="{x:.1f}" cy="{y:.1f}" r="4.500" fill="{INK}"/><circle cx="{x-.7:.1f}" cy="{y-1:.1f}" r="2.700" fill="#d8dcec"/>'
    return s
def perdita():   # la polvere che esce dal buco: un filo, e il mucchietto a terra
    s='';R=random.Random(8);P=[(841,1054),(849,1066),(854,1084),(857,1104),(859,1124)];s+=brush(P,13,.02,.02,INK,.95,mn=.7)+brush(P,8,.02,.02,'#c9c4cc',1,mn=.7)+brush([(x+1.8,y) for x,y in P],2.6,.1,.1,'#8e8798',.9)+''.join(f'<circle cx="{float(np.interp(y,[1054,1084,1124],[844,855,860]))+R.uniform(-9,10):.1f}" cy="{y:.1f}" r="{R.uniform(1.,2.1):.1f}" fill="#d8d4d4" stroke="{INK}" stroke-width="1"/>' for y in[R.uniform(1064,1118) for _ in range(16)]);P=[(800,1138),(818,1126),(838,1117),(858,1108),(880,1113),(908,1122),(938,1130),(964,1138)];m=masc(cr(P,False,6));xs,ys=zip(*cr(P,False,6));z=np.clip(YY-np.interp(XX,xs,ys).astype(np.float32),0,60);H=16*(1-np.exp(-z/7))+rm_(9,4510)*2.6+grana_(4511,1.2);s+=posa(luci(H,fondi(fondi(POL,OLIVA,.2),TERRA,np.clip(.2+.3*rm_(16,4512),0,.5)),base=.32,forza=.66,cavo=.05,seme=4513),m,6.2,4514,(5,5,7,.55))
    for _ in range(12):x=R.uniform(828,942);y=float(np.interp(x,xs,ys))+R.uniform(6,14);l=R.uniform(5,11);s+=brush([(x-l,y+2),(x,y),(x+l,y+2.5)],2.6,.3,.7,INK,.75) if y<1135 else ''
    return s
FOGL=[([(505,772),(400,758),(280,772),(180,828),(128,914)],92,1),([(690,772),(800,758),(930,776),(1020,834),(1066,922)],88,-1)]
def foglia_(i):crateria.FOG[i]=FOGL[i];return crateria.foglia(i)
def cumulo():   # la polvere che trabocca dall'imboccatura: i petali ci poggiano sopra
    P=[(300,818),(330,790),(400,768),(500,760),(600,756),(700,760),(800,768),(870,790),(900,818)];m=masc(cr(P,False,6)+[(880,850),(600,872),(320,850)]);H=gonfia(m,30,300)+rm_(14,4600)*3.4+grana_(4601,1.2);return posa(scur(luci(H,fondi(POL,TERRA,np.clip(.12+.14*rm_(30,4602),0,.4)),base=.29,forza=.62,cavo=.05,seme=4603),.40+.25*sm(700,880,XX)),m,6.4,4604,None)
from functools import partial
PARTI=[resto,occhione,vetro,cumulo,ghiere,targa,perdita,partial(foglia_,0),partial(foglia_,1)]+[partial(anello,k,h) for k in range(3) for h in(0,1)]+[polvere,viso,segni,occhi,bocca,lembi]
def fai(k):
    import pezzi;foglio();pezzi.nid[0]=9900000+k*3000;random.seed(7500+k);Q.seed(7550+k);return PARTI[k]()
if __name__=='__main__':
    from multiprocessing import Pool
    with Pool(4) as p:salva('strati/marea.svg',1200,1200,''.join(p.map(fai,range(len(PARTI)),chunksize=1)))
