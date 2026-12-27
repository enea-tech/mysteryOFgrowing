# La Polverella (Luna Storta): sulla Luna le impronte non si cancellano. A lei ne hanno lasciata una in faccia.
# Meta' del viso e' ancora la sua, l'altra e' la suola di uno scarpone; in fondo all'impronta l'occhio c'e' ancora, e guarda. La polvere sollevata dal colpo e' rimasta in aria e fa da corolla.
# Il vaso e' il piede del modulo da cui sono scesi. python3 polverella.py -> strati/polverella.svg
import sys
from crateria import *
import luna_pezzi,muschio
nero=muschio.nero;TOPO=muschio.TOPO
luna_pezzi.LET.update({'H':[[(0,0),(0,1)],[(.95,0),(.95,1)],[(0,.5),(.95,.48)]],'?':[[(.05,.24),(.24,.02),(.66,.02),(.84,.24),(.70,.46),(.42,.58),(.42,.74)],[(.41,.95),(.44,1.0)]]});LETT=luna_pezzi.LET
GHIACCIO=('#dcecf2','#7396ac','#16243a');VIOLA=('#b4a8d8','#544878','#160e2a');VIVO=('#e07c78','#8c2434','#26060f');ORO=('#fff0b0','#cf8f30','#43200f');ALLU=('#e6e8f0','#8a8ca2','#23203a');TEAL=('#a8ccb8','#456f6c','#10222c')
def grana_(seme,k=1.):return (rm_(9,seme)*1.3+rm_(3.4,seme+1)*1.1+rm_(1.6,seme+2)*.6)*k
# ═══ L'IMPRONTA: coordinate della suola. t lungo il piede (0 tacco, 1 punta), o di lato
AI,BI=(474.,708.),(548.,262.);LI=math.dist(AI,BI);UX,UY=(BI[0]-AI[0])/LI,(BI[1]-AI[1])/LI
hw=lambda t:float(np.interp(t,[0,.03,.08,.16,.28,.40,.52,.66,.78,.88,.95,1],[46,64,74,80,80,75,81,93,97,92,76,52]))
su=lambda t,o:(AI[0]+UX*t*LI-UY*o,AI[1]+UY*t*LI+UX*o)   # o>0: verso il naso
SUOLA=[su(t,hw(t)+1.6*math.sin(t*23)) for t in np.linspace(0,1,22)]+[su(1.030,18),su(1.034,-14)]+[su(t,-hw(t)+1.6*math.sin(t*19+1)) for t in np.linspace(1,0,22)]+[su(-.026,-16),su(-.026,14)]
TT=((XX-AI[0])*UX+(YY-AI[1])*UY)/LI;OO=-(XX-AI[0])*UY+(YY-AI[1])*UX;HW=np.interp(np.clip(TT,0,1),np.linspace(0,1,60),[hw(t) for t in np.linspace(0,1,60)]);UU=OO/HW
NB=8.6;fase=lambda t,u:(t+.030*(1-u*u))*NB   # i ramponi: dritti sulla suola, curvi sulla faccia
EP=su(.605,-2)   # l'occhio rimasto sotto
_i=None
def impronta():   # (dentro 0..1, distanza dal bordo, dente della suola -1..1)
    global _i
    if _i is None:
        q=cr(SUOLA,True,3);m=masc(q);sg,d,t,z=lin(q+[q[0]],90,1,False);D=np.full((N,N),90,np.float32);D[sg]=np.minimum(d,90);D=np.where(m>.5,-D,D);r=np.cos(2*np.pi*fase(TT,UU));_i=(m,D,np.tanh(r*2.4)*sm(.93,.80,np.abs(UU)))
    return _i
# ═══ LA POLVERE SOLLEVATA: lembi larghi, piu' lunghi dalla parte opposta al colpo. (angolo, lunghezza, larghezza, piega)
C0=(604.,486.)
PE=((-126,352,210,-.12),(-50,388,226,.12),(150,322,206,.12),(28,372,226,-.08),(-162,336,214,.06),(-12,410,214,.10),(-88,366,214,-.05),(127,372,196,.10),(62,340,200,-.14))
BRI={5:((-.42,84,9),(.12,106,14)),3:((-.25,94,11),),1:((.15,96,12),(.60,74,7))}
def lembo(i):
    a,L,W,v=PE[i];a=math.radians(a);R=random.Random(700+i);f=lambda r,g:(C0[0]+r*math.cos(a+g),C0[1]+r*math.sin(a+g)*.97);C_=cr([f(90,0),f(90+(L-90)*.36,v*.25),f(90+(L-90)*.70,v*.65),f(L-26,v)],False,16);w=lambda t:W*float(np.interp(t,[0,.25,.5,.74,.90,1],[.46,.66,.86,1.,.94,.70]));ph=[R.uniform(0,6.28) for _ in range(8)];A,B,cima=[],[],[]
    ro=lambda t,k:3.4*math.sin(t*11+ph[k])+3.2*math.sin(t*27+ph[k+1])+2.6*math.sin(t*61+ph[k+2])
    for k in range(41):
        t=k/40;p,q=at(C_,max(0,t-.01)),at(C_,min(1,t+.01));l=math.dist(p,q);nx,ny=-(q[1]-p[1])/l,(q[0]-p[0])/l;c=at(C_,t);z=w(t)/2;s=min(1,t*1.8);A.append((c[0]+nx*(z+s*ro(t,0)),c[1]+ny*(z+s*ro(t,0))));B.append((c[0]-nx*(z+s*ro(t,3)),c[1]-ny*(z+s*ro(t,3))))
    e=C_[-1];d=(C_[-1][0]-C_[-6][0],C_[-1][1]-C_[-6][1]);l=math.hypot(*d);d=(d[0]/l,d[1]/l);a_,b_=A[-1],B[-1]
    for k in range(1,26):   # la cima si sfalda: denti larghi, uno diverso dall'altro
        s=k/26;r=w(1)*.36*math.sin(math.pi*s)**.6+(7*math.sin(s*13+ph[6])+6*math.sin(s*29+ph[7])+3*math.sin(s*57+ph[1]))*min(1,6*s*(1-s)*1.4);cima.append((a_[0]+(b_[0]-a_[0])*s+d[0]*r,a_[1]+(b_[1]-a_[1])*s+d[1]*r))
    F=cr(A+cima+B[::-1],True,2);m=masc(F);C2=C_+[(e[0]+d[0]*k*12,e[1]+d[1]*k*12) for k in range(1,9)];L1=sum(math.dist(p,q) for p,q in zip(C_,C_[1:]));sg,dd,t,z=lin(C2,int(W*.62)+50,liscia=False);t=t*(L1+96)/L1;ww=np.interp(t,np.linspace(0,1,40),[max(6,w(g)/2) for g in np.linspace(0,1,40)]);u=np.zeros((N,N),np.float32);T=np.zeros((N,N),np.float32);u[sg]=np.clip(dd/ww,0,1.4)*z;T[sg]=np.minimum(t,1.25)
    bd=np.clip(1-sfoca(m,9),0,1)*2;v_=u+.05*rm_(30,710+i)+.02*rm_(9,720+i);cop=lambda a,b:np.exp(-((T-a-.05*np.cos(u*2.6+i)+.03*rm_(18,730+i))/b)**2)
    H=34*(1-.5*u*u)*np.clip(T*2+.35,0,1)+(11*np.sin(v_*5.2+ph[2])+6*np.sin(v_*10.5+ph[3]))*np.clip(.35+T,0,1)+2.2*np.sin(v_*24+ph[5])*sm(1.05,.5,T)+19*cop(.99,.13)-9*cop(.76,.10)+6*cop(.50,.10)+rm_(17,740+i)*2.6+grana_(750+i*3,.95)   # onde d'urto, e il labbro che si arriccia
    H=riempi(np.where(m>.5,H,0),m);p=fondi(GHIACCIO,VIOLA,np.clip(1.05*sm(.80,.18,T)+.16*rm_(26,760+i)+.12*np.sin(v_*27+ph[4]),0,1));p=fondi(p,SASSO,np.clip(.25+.3*rm_(34,770+i),0,.6));C=luci(H,p,base=.33,forza=.64,cavo=.045,seme=780+i,viola=.20);C=C*(1-(.72*sm(.42,.10,T))[...,None]*(1-.25*esa('#5a3a90')));s=posa(C,m,7.4,790+i,(8,14,12,.62))
    def pt(t,q):
        a,b=at(C_,max(0,t-.01)),at(C_,min(1,t+.01));l=math.dist(a,b);c=at(C_,t);z=w(t)/2*q;return (c[0]-(b[1]-a[1])/l*z,c[1]+(b[0]-a[0])/l*z)
    k_=''
    for k in range(11):   # solchi del getto: corti, spezzati, larghi alla base
        q=-.86+1.72*(k+R.uniform(.2,.8))/11;t0=.12+R.uniform(0,.2);
        for _ in range(R.choice((1,2,2))):
            t1=min(.80,t0+R.uniform(.22,.46));k_+=brush([pt(t0+(t1-t0)*j/4,q*(.62+.38*(t0+(t1-t0)*j/4))+R.uniform(-.012,.012)) for j in range(5)],R.uniform(2.6,5.2),.12,.7,INK,.86);t0=t1+R.uniform(.05,.12)
    for k in range(8):   # scheggiature corte sotto il labbro
        q=R.uniform(-.8,.8);a=pt(R.uniform(.80,.98),q);e=R.uniform(12,34);g=R.uniform(-.10,.10);ux,uy=-d[0]*math.cos(g)+d[1]*math.sin(g),-d[1]*math.cos(g)-d[0]*math.sin(g);k_+=brush([a,(a[0]+ux*e*.5+R.uniform(-1,1),a[1]+uy*e*.5+R.uniform(-1,1)),(a[0]+ux*e*1.3,a[1]+uy*e*1.3)],R.uniform(3,5.4),.04,.9,INK,.9)
    for sd in(1,-1):
        for k in range(26):
            t=.20+k*.030;a,b=pt(t,sd*.98),pt(t,sd*.9);l=math.dist(a,b)
            if ((a[0]-b[0])*LU[0]+(a[1]-b[1])*LU[1])/l>-.12:continue
            e=R.uniform(.14,.40);k_+=brush([pt(t,sd*.985),pt(t+.012,sd*(1-e*.5)),pt(t+.03,sd*(1-e))],3.6,.03,.9,INK,.9)
    for _ in range(26):a=pt(R.uniform(.35,1.02),R.uniform(-.8,.8));k_+=f'<circle cx="{a[0]:.0f}" cy="{a[1]:.0f}" r="{R.uniform(1.2,2.8):.1f}" fill="{INK}" opacity=".8"/>'
    s+=clip(F,k_)
    for g,r_,z in BRI.get(i,()):   # sassi staccati, dalla parte del colpo: li' non cadono piu'
        c=pt(1,g);x,y=c[0]+d[0]*r_,c[1]+d[1]*r_;h0=R.uniform(0,6);P=[(x+z*R.uniform(.72,1.25)*math.cos(h0+h),y+z*R.uniform(.62,1.1)*math.sin(h0+h)) for h in (0,1.0,1.9,3.1,4.0,5.2)];P.sort(key=lambda a:math.atan2(a[1]-y,a[0]-x));c=(x-z*.10,y-z*.12);poli=lambda V,f,e='':f'<path d="{path(V)}" fill="{f}" {e}/>';s+=poli(P,INK,f'stroke="{INK}" stroke-width="7" stroke-linejoin="round"')
        for a,b in zip(P,P[1:]+P[:1]):l=((a[0]+b[0])/2-x)*LU[0]+((a[1]+b[1])/2-y)*LU[1];s+=poli([a,b,c],'#b9c0d4' if l>z*.45 else '#7d86a4' if l>-z*.2 else '#3a3c5a')
    return s
# ═══ LA TESTA
TES=[(520,214),(462,230),(420,272),(404,330),(380,384),(372,450),(386,512),(376,568),(384,628),(404,692),(438,742),(496,764),(556,790),(620,800),(682,788),(726,756),(752,704),(772,650),(806,600),(818,540),(810,490),(824,430),(816,360),(782,304),(748,268),(700,232),(642,222),(584,204)]
GAM=[(606,700),(612,790),(602,870),(606,960)];GW=lambda t:float(np.interp(t,[0,.25,.45,.72,1],[250,196,164,166,206]))
OD=(690,448)   # l'occhio intatto
PIEG=(([(700,556),(728,586),(748,630),(746,680)],7,18,-9),([(640,590),(676,604),(704,596)],4.4,8,0),([(642,492),(668,506),(706,506),(736,488)],5,13,6),([(664,522),(698,523),(724,508)],4.2,9,4),([(752,430),(768,420),(784,424)],4.4,10,4),([(752,454),(772,456),(788,466)],4.4,10,4),([(750,476),(766,486),(776,500)],4,8,3),
      ([(640,392),(646,412),(640,430)],5,13,4),([(660,352),(700,340),(748,352),(780,376)],5,13,6),([(654,318),(694,304),(740,314),(768,336)],5,12,6),([(650,286),(688,276),(722,284)],4.4,9,5),([(766,560),(764,600),(748,640)],4.4,10,-5),([(590,728),(626,738),(668,726)],6,14,6),([(628,748),(627,766)],5,10,0))
SPINTE=(([.30,.42,.54,.62],1.42,5,13),([.66,.78,.88],1.36,5,12),([.16,.22,.28],1.44,4.6,10),([.70,.80],1.66,4,8))   # la pelle spinta di lato: grinze parallele alla suola
CREPE=(([(566,250),(592,232),(604,214)],5),([(620,312),(650,300),(672,274),(704,262),(722,246)],5.4),([(672,274),(668,250),(678,236)],3.4),([(434,354),(422,350),(414,368),(392,372)],5),([(424,350),(420,326)],3.2),([(412,620),(400,640),(410,662),(404,680)],5),([(480,722),(490,738),(484,756),(496,768)],5.4),([(540,694),(552,716),(546,742),(562,764),(560,784)],6),([(552,716),(576,722),(584,736)],3.6),([(650,300),(664,316)],3.2))
BUCHE=((788,540,16),(780,392,12),(738,706,9),(704,748,13),(652,772,7),(402,462,8),(400,590,9),(700,232,0),(434,282,10),(752,300,13),(722,262,6),(744,574,5),(790,470,6),(570,836,9),(650,868,11),(640,812,7),(560,900,7))
_f=None
def forma():
    global _f
    if _f is not None:return _f
    M,D,B=impronta();md=masc(cr(TES,True,5));Hd=gonfia(md,120,2400);Hn,mn,T,S=tubo_h(GAM,GW,.74,20);m=np.maximum(md,mn);H=somma(np.where(md>.02,Hd,-1e3),Hn,20);H=riempi(np.maximum(H,-60),m);piatta=H*.80
    # la meta' che resta
    bozza(H,700,404,66,17,28,-6,2.4);bozza(H,*OD,64,40,-44,0,2.6);bozza(H,760,560,48,38,26,18);bozza(H,728,664,34,48,-16,-10);bozza(H,630,412,26,22,12)
    Hq,mq,tq,uq=tubo_h([(630,398),(636,456),(655,522),(660,604)],lambda t:44+56*min(1,t*1.35),1.);H+=np.where(mq>.01,np.clip(1-uq*uq,0,1)**1.6*(34+30*np.clip(tq*1.3,0,1))*sm(0,.26,tq)*sm(.98,.74,tq),0)   # il naso, spinto da una parte
    bozza(H,662,540,38,29,50,10,2.4);bozza(H,620,552,19,18,28,0,2.4);bozza(H,702,546,18,18,30,0,2.4);bozza(H,650,640,92,40,-14,-4,3.);bozza(H,634,744,60,24,22,-4,2.4)
    for q,w,h,l in PIEG:solco(H,q,w,h,l,.15,.25)
    for T_,k,w,h in SPINTE:solco(H,[su(t,hw(t)*k+3*math.sin(t*20)) for t in T_],w,h,8,.2,.25)
    for q in([(556,780),(566,830),(552,930)],[(600,796),(606,850),(596,940)],[(650,790),(640,846),(652,940)],[(686,776),(676,840),(692,930)]):solco(H,q,7,17,8,.12,.1)
    for x,y,a in BUCHE:
        if a:q=np.hypot((XX-x)/a,(YY-y)/(a*.80));H+=-a*.85*np.clip(1-q**2.4,0,1)+a*.36*np.exp(-((q-1.14)/.2)**2)
    H+=(rm_(26,800)*3+rm_(9,801)*1.8+rm_(3.2,802)*1.1)*m
    # la suola: schiaccia tutto, e quello che c'era va a finire sull'argine
    eo=np.exp(-(((XX-EP[0])/62)**2+((YY-EP[1])/40)**2)**1.6);fondo=piatta-46+B*11*(1-eo)+rm_(12,803)*1.8+grana_(804,.62);bozza(fondo,EP[0],EP[1],64,40,20,-8,2.);bozza(fondo,EP[0],EP[1],54,30,-20,-8,2.6)
    k=sm(4,-9,D+rm_(9,807)*1.2);arg=(19+5*rm_(20,808)+2.5*rm_(7,809))*np.exp(-((D-12)/10)**2)+8*np.exp(-((D-33)/13)**2);H=H*(1-k)+fondo*k+arg*(1-k)*md
    for q,w in CREPE:solco(H,q,w*1.1,24,4,.02,.6)
    _f=(H,m,mn,T,S,k,eo);return _f
def testa():
    H,m,mn,T,S,k,eo=forma();M,D,B=impronta();p=fondi(SASSO,OLIVA,np.clip(.32+.42*rm_(56,810)+.28*sm(560,780,YY)+.16*sm(700,560,XX),0,1));p=fondi(p,CARNE,np.clip(.40*np.exp(-((XX-660)/40)**2-((YY-552)/24)**2)+.48*np.exp(-((XX-OD[0])/68)**2-((YY-456)/42)**2)+.42*np.exp(-((XX-646)/90)**2-((YY-650)/32)**2),0,.66))
    p=fondi(p,GHIACCIO,np.clip(.42*np.exp(-((D-10)/12)**2)+.18*rm_(14,811)*(D<40),0,.55)*(1-k));sol=np.clip(.5-.5*B,0,1)
    p=fondi(p,('#b8aab4','#645468','#1c1024'),k*.66);p=fondi(p,VIVO,np.clip(k*sol*(.42+.34*rm_(20,812))+.75*k*eo*.8+.35*k*np.exp(-((D+7)/7)**2),0,.88));cre=np.zeros((N,N),np.float32)
    for q,w in CREPE:sg,d,t,z=lin(q,w*8);cre[sg]=np.maximum(cre[sg],np.exp(-(d/(w*.80))**2)*punta(t,.02,.6)*.85)
    p=fondi(p,VIVO,np.clip(cre*1.3,0,.92));C=luci(H,p,base=.31,forza=.68,cavo=.038,seme=813,viola=.26,bagno=.09+.34*k*sol+.3*cre,luc=20)
    C=C+(1-C)*(.30*np.exp(-((XX-648-(YY-520)*.16)/13)**2-((YY-512)/44)**2)+.26*np.exp(-((XX-650)/20)**2-((YY-534)/13)**2))[...,None]*esa('#d8d4e4')
    al=k*np.clip(sfoca(np.roll(np.roll(1-M,20,0),15,1),6)*1.25,0,1)   # l'ombra che la parete getta dentro, da in alto a sinistra
    bu=.44*np.exp(-(((XX-OD[0])/70)**2+((YY-OD[1]+19)/31)**2)**1.3)+.34*sm(735,835,XX+rm_(20,814)*8)*(YY<760)+.82*al+.08*k+.32*np.exp(-((XX-728)/38)**2-((YY-664)/50)**2)+.20*np.exp(-((XX-660)/60)**2-((YY-592)/10)**2)+.74*np.exp(-(np.maximum(0,YY-790+((XX-618)/100)**2*22)/42)**2)*mn*sm(774,790,YY+((XX-618)/100)**2*22)+.30*sm(.1,.9,S)*mn*sm(780,820,YY)+.55*sm(890,960,YY)
    C=C*(1-np.clip(bu,0,.80)[...,None]*(1-.25*esa('#5a4ab0')));return posa(C,m,9.4,815,(12,20,18,.66))
def segni():
    s='';R=random.Random(4);M,D,B=impronta()
    for q,w,h,l in PIEG:s+=brush(q,w,.2,.45,INK,.95)
    for T_,k,w,h in SPINTE:s+=brush([su(t,hw(t)*k+3*math.sin(t*20)) for t in T_],w,.25,.4,INK,.92)
    for q,w in CREPE:
        for j in range(len(q)-1):s+=brush([q[j],((q[j][0]+q[j+1][0])/2+R.uniform(-1.5,1.5),(q[j][1]+q[j+1][1])/2+R.uniform(-1.5,1.5)),q[j+1]],(w+1)*(1-.42*j/len(q)),.10,.10)
    # narici: una aperta, l'altra pizzicata contro l'argine
    s+=shape([(668,561),(681,552),(694,558),(686,568),(673,567)],'#0c050c')+brush([(628,554),(636,563),(647,565)],7,.2,.3,'#0c050c')+brush([(645,572),(661,579),(677,570)],4.8,.2,.2)+brush([(706,538),(715,552),(708,568),(694,574)],5.4,.2,.3)+brush([(612,540),(606,556),(614,570)],4.6,.2,.35)+brush([(690,512),(702,526),(710,542)],4.4,.7,.2,INK,.9)+brush([(658,586),(656,598)],3.2,.1,.7)+brush([(674,584),(677,596)],3.2,.1,.7)
    for x,y,a in BUCHE:
        if a:el=lambda g,z=1.:(x+a*z*math.cos(g),y+a*.8*z*math.sin(g));s+=brush([el(g) for g in np.linspace(-3.3,.25,9)],min(5,2.2+a*.15),.3,.3)+brush([el(g,1.02) for g in np.linspace(.5,2.6,7)],2.,.3,.3,'#eef0ff',.7)
    # il bordo della suola: grosso dove fa ombra, spezzato dove prende luce
    s+=brush([su(t,-hw(t)) for t in np.linspace(.015,.985,22)],9,.16,.05,INK,.96)
    s+=brush([su(.96,-hw(.96)),su(1.0,-hw(1)),su(1.034,-14),su(1.030,18),su(1.0,hw(1)),su(.955,hw(.955))],9,.08,.35,INK,.96)+brush([su(.035,-hw(.035)),su(0,-hw(0)),su(-.026,-16),su(-.026,14),su(0,hw(0)),su(.04,hw(.04))],6,.12,.35,INK,.95)
    for t0,t1,w in((.05,.20,5),(.23,.42,4.6),(.45,.60,5),(.64,.80,4.6),(.83,.95,5)):s+=brush([su(t,hw(t)+1) for t in np.linspace(t0,t1,7)],w,.3,.4,INK,.94)
    # i ramponi: sotto ogni costa un'ombra a china, con i tratti che scendono nel solco
    for n in range(0,10):
        for lato,w in((-.25,6.4),(.25,3.)):
            q=[]
            for u in np.linspace(-.86,.86,19):
                t=(n+lato)/NB-.030*(1-u*u)
                if .03<t<.965:
                    x,y=su(t,u*hw(t))
                    if ((x-EP[0])/60)**2+((y-EP[1])/35)**2>1:q.append((x+R.uniform(-.7,.7),y+R.uniform(-.7,.7)))
            pz=[];c=[]
            for a in q:
                if c and math.dist(a,c[-1])>16:pz.append(c);c=[]
                c.append(a)
            pz.append(c)
            for c in pz:
                if len(c)>3:
                    s+=brush(c[::2] if len(c)>8 else c,w*R.uniform(.85,1.1),.16,.22,INK,.95 if w>4 else .7)
                    if w>4:
                        for j in range(1,len(c)-1):
                            if R.random()<.8:e=R.uniform(6,13);x,y=c[j];s+=brush([(x,y),(x+1.5,y+e*.55),(x+2,y+e)],2.8,.03,.9,INK,.85)
    # guancia in ombra, sotto il mento
    for k in range(34):t=k/33;y=330+t*410;x=float(np.interp(y,[300,362,430,500,564,628,688,736],[768,798,812,816,802,786,762,730]))-4;l=R.uniform(16,42)*(1 if k%3 else 1.3);s+=brush([(x,y),(x-l*.5,y+3+t*3),(x-l,y+8+t*6)],4.4,.03,.9)
    for k in range(13):t=k/12;y=440+t*230;x=float(np.interp(y,[414,482,540,590,646,700],[386,384,394,390,402,424]))+4;l=R.uniform(8,18);s+=brush([(x,y),(x+l*.5,y+3),(x+l,y+7)],3.6,.03,.9,INK,.85)
    s+=brush([(520,764),(548,784),(584,800),(626,806),(668,796),(700,776),(722,752)],7.4,.15,.15,INK,.96)
    for q in([(556,800),(566,846),(554,930)],[(602,812),(607,860),(598,940)],[(650,806),(641,860),(652,940)]):s+=brush(q,5.4,.25,.3,INK,.92)
    for k in range(17):y=806+k*8.4;x=float(np.interp(y,[800,850,900,950],[696,684,686,702]))-2;l=R.uniform(18,46);s+=brush([(x,y),(x-l*.5,y+4),(x-l,y+6)],4,.03,.9,INK,.92)
    for k in range(9):y=806+k*9;l=R.uniform(10,22);s+=brush([(528,y),(528+l*.5,y+3),(528+l,y+5)],3.4,.03,.9,INK,.85)
    return s
# ═══ GLI OCCHI
def bulbo(x,y,A,ix,iy,ri,iride,pup,seme,cap,arros,ombr=1.15):
    D=cr(A,True,8);m=masc(D);r=np.hypot((XX-x)/56,(YY-y+1)/50);H=np.sqrt(np.clip(1-r*r,0,1))*44;d=np.hypot(XX-ix,(YY-iy)*1.02);an=np.arctan2(YY-iy,XX-ix);p=fondi(('#f6eedc','#beaca4','#4e3448'),('#e07c74','#983440','#2c0c1e'),np.clip(sm(22,56,d)*arros+.2*rm_(9,seme),0,1));fib=.5+.5*np.sin(an*24+d*.6);p=fondi(p,iride,sm(ri+1.4,ri-1.4,d)*(.74+.26*fib));p=fondi(p,('#1c2434','#0c1220','#05060e'),np.exp(-((d-ri)/3.)**2)*.85);p=fondi(p,('#07060c',)*3,sm(pup+.8,pup-.8,d))
    C=luci(H,p,base=.46,forza=.48,cavo=0,seme=seme+2);om=sfoca(np.roll(1-m,9,0),6);C=C*(1-np.clip(om*ombr,0,.78))[...,None];C=C+(1-C)*np.clip(np.exp(-((XX-ix+7)**2+(YY-iy+7)**2)/12)*1.3+.45*np.exp(-((XX-ix-7)**2+(YY-iy-8)**2)/5),0,1)[...,None];s=immagine(C,m);R=random.Random(seme);w=''
    for k in range(cap):g=(k+R.uniform(.05,.8))*6.283/cap;w+=brush([(x+math.cos(g)*52,y+math.sin(g)*27),(ix+math.cos(g+.2)*(ri+14),iy+math.sin(g+.2)*(ri+5)),(ix+math.cos(g+.05)*(ri+4),iy+math.sin(g+.05)*(ri+2))],2.6,.02,.8,'#b0202c',.85)
    return s+clip(D,w+brush([(ix+ri*math.cos(g),iy+ri*.98*math.sin(g)) for g in np.linspace(0,6.6,24)],3.2,.05,.05,INK,.85)),D
def occhi():
    s='';x,y=OD   # quello buono: palpebra pesante, ne ha abbastanza
    A=[(x+a,y+b) for a,b in((-50,7),(-32,-8),(-4,-13),(26,-11),(49,3),(31,19),(2,24),(-28,19))];q,D=bulbo(x,y,A,x-10,y+1,20,('#e0ecf4','#7e9cb4','#1c2c48'),8,820,11,.80,1.0);s+=q
    P=A[:5];s+=brush(P,13,.10,.10)+brush(A[4:]+[A[0]],5.2,.15,.15)+brush([(a+1,b+5) for a,b in A[4:]+[A[0]]],3.6,.25,.25,'#e89a90',.85)+brush([(x-49,y-10),(x-28,y-26),(x,y-31),(x+28,y-27),(x+52,y-9)],5,.2,.25)
    for k in range(8):t=(k+.7)/8.4;a=at(cr(P,False),t);s+=brush([(a[0],a[1]-4),(a[0]+(t-.5)*5,a[1]-8),(a[0]+(t-.5)*10,a[1]-12)],3,.05,.9,INK,.9)
    s+=brush([(642,414),(672,396),(710,390),(748,400),(772,418)],9,.18,.5,INK,.95)   # sopracciglio: una piega di pietra
    # quello sotto la suola: spalancato, schiacciato di sbieco tra due ramponi
    x,y=EP;c,n=math.cos(math.radians(-9)),math.sin(math.radians(-9));A=[(x+a*c-b*n,y+a*n+b*c) for a,b in((-54,4),(-37,-19),(-6,-28),(27,-24),(53,-3),(34,20),(4,28),(-29,22))];q,D=bulbo(x,y,A,x+6,y-1,19,('#f4e08a','#b0781c','#3a1c08'),4.6,830,19,1.05,1.25);s+=q
    s+=brush(A[:5],11.5,.10,.10)+brush(A[4:]+[A[0]],7,.12,.12)+brush([(a+1,b+5) for a,b in A[4:]+[A[0]]],4.4,.2,.2,'#e07a74',.95)+brush([(a+1,b-6) for a,b in A[1:4]],2.6,.3,.3,'#d88a88',.6)
    R=random.Random(12)
    for k in range(9):t=(k+.6)/9.2;a=at(cr(A[4:]+[A[0]],False),t);s+=brush([(a[0],a[1]+4),(a[0]+R.uniform(-2,2),a[1]+8),(a[0]+R.uniform(-3,3),a[1]+13)],2.6,.05,.9,INK,.85)
    return s
# ═══ LA GUANCIA ROTTA: sotto il tacco si vedono i molari
def solco_t(n,u):return (n+.5)/NB-.030*(1-u*u)
def guancia():   # la bocca continua sotto la suola: nel solco tra due ramponi la guancia ha ceduto
    a_,b_=-.50,1.02;R=random.Random(7);z=lambda u:.0265*min(1,((u-a_)/.10)**.6 if u>a_ else 0)*(1+.10*math.sin(u*17));U=np.linspace(a_,b_,17);su_=[su(solco_t(1,u)+z(u),u*hw(.15)) for u in U];giu=[su(solco_t(1,u)-z(u)*1.08,u*hw(.15)) for u in U];D=cr(su_+giu[::-1],True,3);m=masc(D);s=contorno(m,5,840)+immagine(rampa(('#7c2632','#34101c','#10040a'),np.clip(.62+.16*rm_(8,841)-.3*sm(560,500,XX)*0,0,1)),m);t=''
    X=np.linspace(-.52,1.06,8)
    for r_ in(1,0):
        for i in range(7):
            if (r_,i)==(0,2):continue
            a,b=X[i]+.012+.03*r_,X[i+1]-.012+.03*r_;v=1 if not r_ else -1;f=lambda u,k:su(solco_t(1,u)+v*k*.0265,u*hw(.15));e=R.uniform(-.10,.05)-(.35 if (r_,i)==(1,4) else 0);P=[f(a,1.7),f(b,1.7),f(b+.004,.8),f(b-.01,.06-e),f(b-.05,-.04-e),f((a+b)/2,.10-e),f(a+.05,-.04-e),f(a+.01,.06-e),f(a-.004,.8)];mt=masc(cr(P,True,4));t+=posa(luci(gonfia(mt,10,80)+rm_(4,842+i)*.7,fondi(('#f0e4c4','#a89670','#42302c'),('#b88c54','#664424','#28120f'),np.clip(.34+.3*rm_(10,843+i)+.25*r_,0,1)),base=.34,forza=.6,seme=844+i,cavo=.03,bagno=.35,luc=24),mt,3.8,845+i,(2,4,4,.55))
    s+=clip(D,t+nero(np.clip(sfoca(1-m,5)*1.5-.35,0,.8)*m,'#14040a'))+brush(su_[1:],6.4,.2,.1,INK,.96)+brush(giu[1:],4.4,.2,.1,INK,.95)
    # un filo di sangue scuro, dal solco in giu'
    q=su(solco_t(1,-.12)-.024,-.12*hw(.15));P=[q,(q[0]-1,q[1]+16),(q[0]+3,q[1]+36),(q[0]+1,q[1]+58),(q[0]+4,q[1]+76)];H,mg,tt,u=tubo_h(P,lambda t:8-3*t+5*math.exp(-((t-.95)/.06)**2),1.);return s+posa(luci(np.maximum(H,0),VIVO,base=.30,forza=.62,seme=850,bagno=.9,luc=22),mg,3.4,851,(2,4,4,.5))
# ═══ LA BOCCA: spinta da una parte, un angolo e' finito sotto la suola
BU=[(548,650),(580,634),(618,628),(656,630),(692,642),(716,662),(690,668),(652,664),(612,664),(576,668)]
def labbro(P,W,q):
    H,ml,tt,u=tubo_h(P,W,.85);H=np.maximum(H,0)+np.sin(tt*46+u*2.4+rm_(30,q+5)*4)*.8+rm_(7,q)*2.2+rm_(2.8,q+6)*.7;s=posa(luci(H,fondi(('#b08a90','#60404e','#200e1c'),SASSO,np.clip(.72+.26*rm_(26,q+1),0,1)),base=.34,forza=.62,cavo=.05,seme=q+2,bagno=.12,luc=22,viola=.15),ml,4.6,q+1,(3,6,6,.5));C_=cr(P,False);R=random.Random(q)
    for g in(.12,.23,.34,.46,.57,.69,.80,.90):a=at(C_,g+R.uniform(-.02,.02));w=W(g)*.5;v=1 if q==870 else -1;s+=brush([(a[0],a[1]-v*w),(a[0]+R.uniform(-3,3),a[1]-v*w*.2),(a[0]+R.uniform(-3,3),a[1]+v*w*R.uniform(0,.7))],R.uniform(2.6,4),.06,.8,INK,.88)
    return s
def bocca():
    D=cr(BU,True,8);m=masc(D);r=np.hypot((XX-642)/76,(YY-654)/22);s=immagine(rampa(('#5e2030','#260c18','#0c0409'),np.clip(.6-.5*r+.12*rm_(12,860),0,1)),m);t='';R=random.Random(9);X=[560,580,600,621,643,665,685,704]
    for r_ in(1,0):
        for i in range(7):
            if (r_,i) in((0,1),(1,3),(1,5)):continue
            a,b=X[i]+1+3*r_,X[i+1]-1+3*r_;q=(a+b)/2;c=.055*(645-q);y0,y1=((626+abs(i-3)*2-c*.4,648+R.uniform(-2.5,1.5)-c*.4) if not r_ else (676,652+R.uniform(-1,2)-c*.4));k=1 if not r_ else -1;P=[(a,y0),(b,y0),(b+.5,(y0+y1)/2),(b-1.5,y1-2*k),(q+R.uniform(-2,2),y1+1.5*k),(a+2,y1-2*k),(a-.5,(y0+y1)/2)]
            if (r_,i)==(0,4):P=[(a,y0),(b,y0),(b,y0+12),(q+3,y0+17),(q-2,y0+11),(a,y0+15)]
            mt=masc(cr(P,True,5));t+=posa(luci(gonfia(mt,11,80)+rm_(4,861+i)*.6,fondi(('#f0e4c4','#a89670','#42302c'),('#b89058','#684628','#2a1414'),np.clip(.35+.3*rm_(12,862+i),0,1)),base=.37,forza=.58,seme=863+i,cavo=.03,bagno=.3,luc=26),mt,4,864+i,(2,5,4,.5))
    s+=clip(D,t+nero(np.clip(sfoca(1-m,6)*1.5-.35,0,.8)*m,'#14060c'))
    return s+labbro([(552,668),(580,676),(616,673),(656,673),(692,677),(722,672)],lambda t:9+9*math.sin(math.pi*t)**.8,870)+labbro([(552,646),(580,631),(618,624),(638,627),(660,625),(696,637),(724,668)],lambda t:8+7*math.sin(math.pi*t)**.7,875)
# ═══ IL VASO: il piede del modulo. Un piatto largo fasciato d'oro stropicciato, un pezzo di gamba con la scaletta
PX,PY,PRX,PRY=600.,978.,292.,50.
def spigoli(seme,g=1.):   # carta stropicciata: tante onde a triangolo che si incrociano fanno facce piatte e pieghe vive
    R=random.Random(seme);H=np.zeros((N,N),np.float32);wx,wy=rm_(46,seme+20)*5,rm_(46,seme+21)*5
    for k in range(9):a=R.uniform(0,3.1416);l=g*(120,96,78,64,52,42,34,27,22)[k];z=((XX+wx)*math.cos(a)+(YY*1.25+wy)*math.sin(a))/l+R.random()+.35*rm_(60*g,seme+30+k);H+=np.abs(np.mod(z,1)-.5)*l*(.62 if k<5 else .50)
    return H
def oro(H,m,seme,w=8,om=(8,12,11,.6),scuro=None,g=1.):
    S_=sfoca(spigoli(seme,g),.8);C=luci(riempi(H,m)*.8+S_,fondi(ORO,('#f0a868','#96441c','#2e100e'),np.clip(.10+.40*rm_(26,seme+7),0,1)),base=.30,forza=.74,cavo=.030,seme=seme+8,bagno=.95,luc=11,viola=.28)
    if scuro is not None:C=C*(1-np.clip(scuro,0,.82)[...,None]*(1-.25*esa('#5a3a90')))
    return posa(C,m,w,seme+9,om)
def dietro():
    r=np.hypot((XX-PX)/PRX,(YY-PY)/PRY);m=np.clip((1-r)*PRY+.5,0,1);return posa(luci(rm_(10,900)*2+(YY-PY)*.2,fondi(ALLU,RUGG,np.clip(.1+.3*rm_(24,901),0,1)),base=.18,forza=.5,seme=902),m,9,903,None)
def gamba():   # dietro a sinistra: spezzata in alto, la stagnola strappata, tre pioli
    s='';f=lambda t,o=0:(372-124*t-o*.93,1000-292*t+o*.40);R=random.Random(21)
    for a,b in((.30,16),(.52,16),(.74,15)):   # i pioli e il montante
        H,m,t,u=tubo_h([f(a,20),f(a+.02,58),f(a+.03,92)],lambda t:15,.9);s+=posa(luci(np.maximum(H,0)+rm_(4,905)*.7,fondi(ALLU,RUGG,.25),base=.30,forza=.64,seme=906,bagno=.3,luc=18),m,6,907,(5,8,7,.5))
    H,m,t,u=tubo_h([f(.10,64),f(.24,92),f(.55,94),f(.90,92)],lambda t:16,.9);s+=posa(luci(np.maximum(H,0)+rm_(5,908)*.8,fondi(ALLU,RUGG,np.clip(.2+.5*rm_(18,909),0,1)),base=.30,forza=.66,seme=910,bagno=.35,luc=18,viola=.24),m,7,911,(6,10,8,.5))
    H,m,t,u=tubo_h([f(-.05),f(.3),f(.62),f(.86)],lambda t:50-6*t,.9);dente=np.clip((.86-.05*np.abs(np.mod(u*2.3+.3,1)-.5)*2-t*.86)*60,0,1);m=m*dente;ferro=sm(.70,.72,t+.02*np.sin(u*7));s+=oro(np.where(m>.01,np.maximum(H,0),0)*1.15+rm_(5,919)*1.2*ferro,m,913,8,(8,12,11,.6),None,.62)
    s+=immagine(luci(np.maximum(H,0)+rm_(6,921)*1.4,fondi(FERRO,RUGG,np.clip(.35+.5*rm_(14,922),0,1)),base=.28,forza=.66,seme=923,viola=.24,bagno=.2,luc=18),m*ferro)
    s+=brush([f(.725,-24),f(.70,-8),f(.735,6),f(.705,22)],5,.1,.1,INK)   # dove finisce la stagnola
    for k in range(18):t=.02+k*.045;x,y=f(t,-23);l=R.uniform(10,26);s+=brush([(x,y),(x-l*.5,y-1),(x-l,y+1)],3.6,.03,.9,INK,.9)
    # la bocca del tubo: cava, l'orlo storto dove s'e' spezzato
    cx,cy=f(.862,0);a=math.atan2(.40,-.93);X,Y=(XX-cx)*math.cos(a)+(YY-cy)*math.sin(a),-(XX-cx)*math.sin(a)+(YY-cy)*math.cos(a);an=np.arctan2(Y/9,X/23);r=np.hypot(X/23.5,Y/10)/(1+.10*np.sin(an*5+1)+.07*np.sin(an*9));mo=np.clip((1-r)*12+.5,0,1);s+=posa(luci(rm_(4,925)*1.5-Y*.3,fondi(FERRO,ALLU,.55),base=.40,forza=.6,seme=926,bagno=.3,luc=18),mo,6,927,None)+nero(np.clip((.72-r)*12,0,1),'#0a060c')
    for o,l,g,c in((-11,27,11,'#d88a50'),(0,40,-2,'#b8c0d8'),(11,30,-11,'#a83038')):x,y=cx-o*.93,cy+o*.40;P=[(x,y+2),(x-3+g*.2,y-l*.45),(x+g,y-l*.8),(x+g*1.9,y-l)];s+=brush(P,7.4,.4,.3,INK)+brush([(u,v+.6) for u,v in P],3.4,.4,.35,c)   # fili tranciati
    return s
ORME=((362,978,20,-.10),(414,1000,21,.02),(466,984,20,-.06))
def polvere():   # la polvere del piatto: qualcuno ci e' passato sopra per arrivare a lei
    r=np.hypot((XX-PX)/(PRX-18),(YY-PY-3)/(PRY-8));m=np.clip((1-r)*(PRY-8)+.5,0,1);H=24*np.exp(-((XX-606)/140)**2-((YY-968)/28)**2)+rm_(14,930)*3+grana_(931,1.2);imp=np.zeros((N,N),np.float32)
    for x,y,a,g in ORME:X,Y=(XX-x)*math.cos(g)+(YY-y)*math.sin(g),-(XX-x)*math.sin(g)+(YY-y)*math.cos(g);e=np.abs(X/a)**2.6+np.abs(Y/(a*.40))**2.4;q=np.clip((1-e)*3,0,1);H+=-q*8+5*np.exp(-((e-1.5)/.5)**2);imp=np.maximum(imp,q)
    C=luci(H,fondi(SASSO,GHIACCIO,np.clip(.35+.3*rm_(40,935),0,1)),base=.36,forza=.62,cavo=.045,seme=936);C=C*(1-(.60*np.exp(-((XX-618)/118)**2-((YY-960)/14)**2)+.45*sm(.72,1.,r)*sm(PY+14,PY-22,YY)+.25*imp)[...,None]);s=immagine(C,m);R=random.Random(15)
    for x,y,a,g in ORME:
        s+=brush([(x+a*1.02*math.cos(h),y+a*.44*math.sin(h)+x*0) for h in np.linspace(-3.4,.3,12)],3.4,.3,.3)
        for k in(-1.5,-.5,.5,1.5):s+=brush([(x+k*8-1,y-5.4*(1-abs(k)/4)),(x+k*8+1,y+5.4*(1-abs(k)/4))],3,.15,.3,INK,.85)
    for _ in range(70):g=R.uniform(0,6.28);z=R.uniform(.4,.96)**.6;s+=f'<circle cx="{PX+(PRX-24)*z*math.cos(g):.0f}" cy="{PY+3+(PRY-13)*z*math.sin(g):.0f}" r="{R.uniform(1.1,2.6):.1f}" fill="{INK}" opacity=".8"/>'
    return s
def cumulo():
    P=[(470,1004),(502,988),(530,972),(556,964),(584,954),(612,959),(642,951),(672,962),(700,970),(730,986),(764,1004)];xs,ys=zip(*cr(P,False,6));m=masc(cr(P,False,6)+[(764,1040),(470,1040)]);z=np.clip(YY-np.interp(XX,xs,ys).astype(np.float32),0,80);H=22*(1-np.exp(-z/9))-z*.05+rm_(12,940)*3.4+grana_(941,1.1);C=luci(H,fondi(SASSO,GHIACCIO,np.clip(.35+.3*rm_(40,935),0,1)),base=.34,forza=.62,cavo=.045,seme=944);s=immagine(C,m*sm(78,56,z)*np.clip((XX-474)/30,0,1)*np.clip((760-XX)/30,0,1))+brush(P[1:-1],5.4,.30,.30,INK,.92);R=random.Random(16)
    for k in range(15):x=512+k*14.5+R.uniform(-4,4);y=float(np.interp(x,xs,ys))+R.uniform(8,22);l=R.uniform(6,15);s+=brush([(x-l,y+2),(x,y),(x+l,y+3)],3,.3,.7,INK,.75)
    for x,y,a in((524,1000,8),(700,1000,10),(742,1000,6)):s+=sf(x+3,y+5,a*1.4,a*.6,'#0c0818',.7,0)+shape([(x-a,y),(x-a*.6,y-a*.8),(x+a*.2,y-a),(x+a,y-a*.3),(x+a*.8,y+a*.4),(x-a*.5,y+a*.4)],'#8f9cb8',f'stroke="{INK}" stroke-width="3.500"')+brush([(x-a*.5,y-a*.5),(x+a*.2,y-a*.7)],2.4,.2,.4,'#eef0ff',.9)
    return s
def piatto():
    s='';arc=lambda rx,ry,y,a,b,n:[(PX+rx*math.cos(g),y+ry*math.sin(g)) for g in np.linspace(a,b,n)]
    # la piastra che poggia a terra
    P=arc(250,30,1080,math.pi,0,30)+[(850,1096)]+arc(250,34,1104,0,math.pi,30)+[(350,1096)];m=masc(P);u=(XX-PX)/250;H=np.sqrt(np.clip(1-u*u*.98,0,1))*110+rm_(30,950)*4+rm_(5,951)*1.3;s+=posa(luci(H,fondi(ALLU,RUGG,np.clip(-.02+.55*rm_(26,952)+.55*sm(1112,1138,YY),0,1)),base=.30,forza=.62,cavo=.03,seme=953,bagno=.3,luc=18,viola=.26)*(1-(.5*np.exp(-((YY-1092-30*np.sqrt(np.clip(1-u*u,0,1)))/10)**2))[...,None]),m,9.4,954,(8,10,12,.5));R=random.Random(17)
    for k in range(15):g=.10+k*.052;x,y=PX+246*math.cos(g),1100+31*math.sin(g);l=R.uniform(8,17);s+=brush([(x,y),(x-3,y-l*.5),(x-4,y-l)],3.6,.03,.9,INK,.9)
    # la parete fasciata d'oro
    P=arc(PRX,PRY,PY,math.pi,0,40)+[(884,1010),(870,1050),(838,1086)]+arc(236,34,1080,.02,math.pi-.02,30)+[(362,1086),(330,1050),(316,1010)];m=masc(cr(P,True,3));u=np.clip((XX-PX)/(PRX-46*sm(990,1090,YY)),-1,1);orlo=PY+PRY*np.sqrt(np.clip(1-u*u,0,1));H=np.sqrt(np.clip(1-u*u*.98,0,1))*150-26*sm(1050,1112,YY);s+=oro(H,m,960,9.4,(6,8,9,.6),.55*np.exp(-(np.maximum(0,YY-orlo-10)/13)**2)*(YY>orlo)+.34*sm(.55,1.,u)+.22*sm(1080,1112,YY))
    for k in range(30):g=.05+k*.034;x,y=PX+PRX*math.cos(g)*.985,PY+PRY*math.sin(g)+R.uniform(18,70);x-=max(0,(y-1010)*.35)*math.cos(g);l=R.uniform(14,40);s+=brush([(x,y),(x-l*.5,y+2),(x-l,y+1)],4.2,.03,.9,INK,.9)
    # lembi di stagnola strappati, sotto il bordo
    for k,(x0,x1,l) in enumerate(((330,384,34),(806,868,40))):
        yb=lambda x:PY+PRY*math.sqrt(max(0,1-((x-PX)/PRX)**2))+6;xm=(x0+x1)/2;P=[(x0,yb(x0)),(xm,yb(xm)),(x1,yb(x1)),(x1-4,yb(x1)+l*.5),(xm+9,yb(xm)+l*.62),(xm-2,yb(xm)+l),(xm-10,yb(xm)+l*.6),(x0+6,yb(x0)+l*.7)];q=masc(cr(P,True,3));s+=oro(gonfia(q,16,120),q,975+k*10,6,(6,10,7,.65),None,.6)
    # l'orlo di metallo, imbullonato
    H2,m2,t,u2=tubo_h(arc(PRX,PRY,PY,math.pi*1.0,0,40),lambda t:24,.8,3);s+=posa(luci(np.maximum(H2,0)+rm_(8,980)*1.4+rm_(3,981)*.5,fondi(ALLU,RUGG,np.clip(-.05+.5*rm_(20,982),0,1)),base=.38,forza=.62,seme=983,bagno=.4,luc=20,viola=.22),m2,7,984,(3,9,7,.65))
    for k in range(11):g=math.pi*(.06+.088*k);x,y=PX+PRX*math.cos(g),PY+PRY*math.sin(g);s+=f'<circle cx="{x:.1f}" cy="{y:.1f}" r="6.600" fill="{INK}"/><circle cx="{x-1:.1f}" cy="{y-1.4:.1f}" r="4" fill="#c4c8dc"/>'
    return s
SCR,ACC='CHI E STATO?',4   # la scritta, e quale lettera porta l'accento
def targa():   # la targhetta del modulo, avvitata sulla stagnola
    f=lambda a,b:(600+a,1062+b-.00022*a*a*1.0+0*a);P=[f(-128,-20),f(-60,-21),f(0,-21),f(60,-21),f(128,-20),f(131,-14),f(131,16),f(127,22),f(60,23),f(0,23),f(-60,23),f(-127,22),f(-131,16),f(-131,-14)];m=masc(P);H=gonfia(m,10,120)+rm_(20,990)*1.6+rm_(3,991)*.5;s=posa(luci(H,fondi(ALLU,('#c8c0b0','#8a7c74','#2a2028'),np.clip(.3+.4*rm_(22,992),0,1)),base=.44,forza=.56,cavo=.03,seme=993,bagno=.18,luc=18),m,7,994,(5,9,7,.65))
    t=SCR;w=[{' ':.62,'I':.56,"'":.64,'!':.50}.get(c,1.) for c in t];cu=[sum(w[:i]) for i in range(len(w)+1)];uu=min(22.5,212/(cu[-1]-.22))
    def dove(a,b):i=min(len(t)-1,max(0,int(a+.06)));z=a-i;return f(-uu*(cu[-1]-.22)/2+uu*(cu[i]+z-(.20 if t[i]=='I' else 0)),-9+b*23+math.sin(a*1.3)*1.)
    random.seed(79);s+=scritta(t,dove,5.2,0);
    if ACC:q=dove(ACC+.52,-.24);s+=brush([(q[0]-6,q[1]-3),(q[0]+3,q[1]+2)],4.4,.05,.1,INK)
    for a in(-119,119):
        for b in(-12,14):x,y=f(a,b);s+=f'<circle cx="{x:.1f}" cy="{y:.1f}" r="4.600" fill="{INK}"/><circle cx="{x-.7:.1f}" cy="{y-1:.1f}" r="2.700" fill="#d8dcec"/>'
    return s
# ═══ LE FOGLIE, impolverate
FG=[([(566,968),(500,900),(424,884),(352,914),(300,982)],116,1),([(648,968),(706,880),(786,836),(866,846),(932,900)],124,-1)]
def foglia(i):
    P,W,v=FG[i];w=lambda t:float(np.interp(t,[0,.16,.30,.50,.74,.90,1],[.16,.20,.66,1.,.80,.40,.05]))*W;H,m0,t,u=tubo_h(P,lambda t:w(t)*1.2,.40);C_=cr(P,False,14);R=random.Random(1000+i);A,B=[],[]
    def pt(g,q):p1,p2=at(C_,max(0,g-.01)),at(C_,min(1,g+.01));l=math.dist(p1,p2);c=at(C_,g);z=w(g)/2*q;return (c[0]-(p2[1]-p1[1])/l*z,c[1]+(p2[0]-p1[0])/l*z)
    for k in range(29):g=k/28;e=1+(.09 if k%2 else -.07)*(.16<g<.95)+R.uniform(-.03,.03);A.append(pt(g,e));B.append(pt(g,-e*R.uniform(.96,1.04)))
    F=A+B[::-1];m=masc(F);H=riempi(np.maximum(H,0),m0)+rm_(16,1001+i)*3+rm_(5,1002+i)*1.3+grana_(1003+i,.4);solco(H,P,4,10,5,.02,.2);ve=[];bar=np.zeros((N,N),np.float32)
    for k in range(6):
        g=.30+k*.10
        for sg in(1,-1):q=[pt(g,0),pt(g+.07,sg*.44),pt(min(1,g+.13),sg*.84)];ve.append(q);solco(H,q,3,6,3,.05,.5)
    p=fondi(TEAL,('#c0b88c','#74683c','#20181c'),np.clip(.10+.4*rm_(26,1005+i)+.6*sm(.70,1.,t),0,1));p=fondi(p,GHIACCIO,np.clip(.55*sm(.1,.7,-normali(sfoca(H,6))[1]+.2*rm_(8,1006+i)),0,.6));C=luci(H,p,base=.33,forza=.63,cavo=.042,seme=1007+i,bagno=.14,luc=20,viola=.22);C=C*(1-(.62*sm(.30,.10,t)+.18*bar)[...,None]);s=posa(C,m,7.6,1008+i,(8,16,11,.62))+brush([at(C_,g) for g in(.26,.44,.62,.78,.95)],5,.02,.6);k_=''
    for q in ve:
        k_+=brush(q,3.4,.05,.7,INK,.88)
    for k in range(32):
        g=.16+k*.025
        for sg in(1,-1):
            a,b=pt(g,sg*.95),pt(g,sg*.8)
            if (a[0]-b[0])*LU[0]+(a[1]-b[1])*LU[1]<0:e=R.uniform(.18,.5);k_+=brush([a,pt(g,sg*(.95-e*.5)),pt(g+.01,sg*(.95-e))],3.4,.03,.9,INK,.87)
    return s+clip(F,k_)
PARTI=[lambda i=i:lembo(i) for i in range(9)]+[gamba,dietro,polvere,testa,segni,occhi,guancia,bocca,lambda:foglia(0),lambda:foglia(1),cumulo,piatto,targa]
def fai(k):
    import pezzi;pezzi.nid[0]=9000000+k*3000;random.seed(5900+k);Q.seed(5950+k);return PARTI[k]()
if __name__=='__main__':
    from multiprocessing import Pool
    with Pool(4) as p:salva('strati/polverella.svg',1200,1200,''.join(p.map(fai,range(len(PARTI)),chunksize=1)))
