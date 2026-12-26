# Remo Nebbia: il traghettatore della Palude. Una notte ha ingoiato la sua lanterna perche' il vento non la spegnesse: gli brucia ancora in gola. Dentro, con la luce, c'e' anche l'ultimo passeggero
import sys
import numpy as np,rilievo
rilievo.N=1350;rilievo.YY,rilievo.XX=np.mgrid[0:1350,0:1350].astype(np.float32)   # foglio piu' alto degli altri: la gola pende. Alla fine si rimpicciolisce tutto insieme
from resina import *
from resina import _n
from valvola import pezzo,liscio,orlo
import lumacosmo
random.seed(616)
PE_=('#b9b472','#5f6438','#191624');SC=('#6e6c46','#35343a','#110d1a');PL=('#d2bf84','#857648','#2c2030');VR=('#bf9660','#70523a','#231420');LI=('#9c8ca0','#4e4258','#191228')   # pelle, macchie scure, pelle chiara di sotto, punte delle verruche, livido
CE,FL=(600,1010),(514,1008)   # centro della gola, lanterna
# ═══ LA TESTA: larga, da rospo vecchio; la gola e' la stessa pelle, tirata fino a diventare trasparente
TESTA=[(595,150),(722,164),(808,214),(856,276),(884,322),(908,364),(911,412),(894,458),(892,502),(914,550),(944,606),(959,664),(950,718),(914,756),(860,772),(800,766),(740,771),(668,777),(596,779),(526,777),(456,771),(396,767),(338,774),(284,760),(246,722),(236,666),(250,606),(280,550),(303,502),(303,458),(286,412),(288,364),(312,322),(340,276),(388,214),(470,164)]   # a pera: stretta sotto il berretto, gli occhi che sporgono, le ganasce che cadono
GOLA=[(470,640),(338,686),(330,722),(352,752),(382,786),(389,826),(372,882),(346,944),(333,1012),(341,1084),(370,1154),(426,1212),(508,1250),(600,1262),(692,1250),(772,1210),(828,1152),(857,1082),(865,1010),(852,942),(827,880),(809,824),(815,785),(845,752),(868,722),(858,686),(730,640),(600,620)]   # pende dalla mandibola: larga dove nasce, si stringe appena, poi si riempie in basso
MAN=[(326,772),(400,765),(496,772),(596,776),(700,772),(796,765),(868,770)]   # la mandibola: sotto comincia la gola
LAR=([700,756,790,828,882,938,1004,1078,1150,1211,1250,1262],[270,248,216,210,228,252,266,258,229,173,92,20])   # mezza larghezza della gola, riga per riga
OCR=[(398,406,77,9,-1),(792,402,77,-8,1)]   # centro, mezza larghezza, inclinazione, da che parte sta l'angolo esterno
APRE=(.92,.60)   # un occhio pesa piu' dell'altro
BOC=[(296,728),(312,700),(346,678),(408,664),(486,660),(552,656),(598,648),(646,655),(716,659),(792,662),(850,676),(884,698),(900,728)]
def oqr(o,L):return occhio_q(o,L)
def palp(o,k=1.,g=0):   # palpebre pesanti: quella di sopra e' un sipario mezzo calato
    return oqr(o,[(-1.03,.20),(-.70,-.10*k+.02),(-.12,-.26*k+.03),(.46,-.20*k+.06),(1.06,.26)]),oqr(o,[(1.06,.26),(.64,.52-.12*g),(.04,.60-.2*g),(-.60,.48-.14*g),(-1.03,.20)])
RUGH=[([(470,342),(530,334),(600,342),(668,332),(730,340)],8,12,8),([(520,372),(566,364),(602,370),(650,362)],7,9,7),([(500,408),(528,440),(536,486)],9,12,8),([(694,404),(664,440),(656,486)],9,12,-8),
 ([(500,548),(446,580),(384,612),(322,664)],10,17,-13),([(696,546),(750,578),(812,612),(876,664)],10,17,13),([(292,560),(270,612),(268,676)],9,11,-9),([(904,560),(926,612),(928,676)],9,11,9),
 ([(318,706),(330,742),(372,768)],9,15,10),([(880,706),(868,742),(826,768)],9,15,-10)]
VER=[(300,560,18),(332,584,11),(282,600,9),(322,530,8),(350,556,5.5),(306,632,10),(274,574,5),(872,574,17),(902,548,12),(914,592,8),(888,616,10),(856,546,6),(852,606,5),(926,634,6.5),(502,352,8),(682,350,11),(706,368,5),(560,378,5),(470,508,6),(730,494,8),(752,512,4.5),(462,634,6),(758,626,8),(782,640,4.5),(424,722,8),(446,742,4.5),(720,726,9),(746,710,5),(642,748,5)]
def zv():   # dove la pelle resta liscia: palpebre, labbra, narici
    z=np.ones((N,N),np.float32)
    for x,y,rx,ry in((398,404,104,74),(792,400,104,74),(596,652,310,26),(596,520,76,28)):z*=1-.95*np.exp(-(((XX-x)/rx)**2+((YY-y)/ry)**2)**2)
    return z
def teli():return masc(cr(TESTA,True)),masc(cr(GOLA,True))
def yj():return np.interp(XX,*zip(*cr(MAN,False,10)))
def merid():return (XX-599)/np.maximum(20,np.interp(YY,*LAR))   # -1..1: da un fianco all'altro della gola
def sotto_m():return YY-yj()
def tenda():   # la pelle del mento scende, si tira e diventa trasparente a poco a poco: piu' in fretta sulle creste, piu' tardi nelle pieghe
    g=masc(cr(GOLA,True));f=merid();return sm(.45,.98,sfoca(g,16))*sm(4,122,sotto_m()+17*np.cos(f*19+rm_(40,303)*.7)+rm_(17,301)*8-26*np.clip(np.abs(f),0,1)**3)
FI=(FL[0]-2.5,FL[1]-12)   # la fiamma: tutta la luce viene da qui
FIAMMA=lambda:np.hypot(XX-FI[0],YY-FI[1])
def proietta(m,k):   # la sagoma m vista dalla fiamma, k volte piu' lontano
    return np.asarray(Image.fromarray(m.astype(np.float32),'F').transform((N,N),Image.AFFINE,(1/k,0,FI[0]*(1-1/k),0,1/k,FI[1]*(1-1/k)),Image.BILINEAR))
# la mano da dentro: polso in basso a destra, dita aperte che cercano l'uscita
MANO=dict(palmo=[(716,916),(714,872),(748,850),(796,860),(826,892),(826,938),(800,976),(756,984),(728,962)],dita=[([(724,896),(690,858),(664,826),(650,796)],(34,29,27)),([(742,862),(722,808),(712,768),(716,736)],(34,29,26)),([(776,858),(778,804),(784,762),(800,732)],(35,30,27)),([(808,878),(828,830),(848,796),(872,776)],(33,28,25)),([(730,944),(688,944),(652,930),(628,906)],(39,33,30))],polso=[(780,966),(802,1012),(836,1056)])
def mu(x,y,a=math.radians(-15),k=.90):x,y=(x-770)*k,(y-920)*k;return (758+x*math.cos(a)-y*math.sin(a),1094+x*math.sin(a)+y*math.cos(a))   # dove sta la mano: girata verso la luce
MANO=dict(palmo=[mu(*q) for q in MANO['palmo']],dita=[([mu(*q) for q in P],tuple(v*.93 for v in w)) for P,w in MANO['dita']],polso=[mu(*q) for q in MANO['polso']])
def dita_m():
    H=np.zeros((N,N),np.float32);M=H.copy();K=H.copy();pt=[]
    for P_,(a,b,c) in MANO['dita']:   # nocche grosse, falangi secche, polpastrello che si schiaccia contro la pelle
        w=lambda t,a=a,b=b,c=c:(a+(c-a)*t)*(.80+.22*math.exp(-((t-.36)/.10)**2)+.20*math.exp(-((t-.70)/.09)**2)+.30*math.exp(-((t-.97)/.12)**2)+.16*math.exp(-(t/.12)**2))
        h,m,t,u=tubo_h(P_,w,.9);H=np.maximum(H,np.where(m>0,h*(.55+.6*t),0));M=np.maximum(M,m);K=np.maximum(K,m*sm(.80,.97,t));pt.append(P_[-1])
    p=masc(cr(MANO['palmo'],True));h=gonfia(p,17,300);H=np.maximum(H,h);M=np.maximum(M,p);h,m,t,u=tubo_h(MANO['polso'],lambda t:58-6*t,.3);M=np.maximum(M,m*(1-.8*sm(.2,1,t)));return H,np.maximum(sfoca(M,1),0),K,pt
def ossa_m():   # falangi, metacarpi, polso: ognuno col suo spazio, le teste piu' larghe del mezzo
    o=np.zeros((N,N),np.float32);seg=[]
    for P_,(a,b,c) in MANO['dita']:
        Q=cr(P_,False,24);T_=((-.30,.0),(.11,.37),(.455,.68),(.765,.95))
        for (t0,t1),w in zip(T_,(15,14.5,12.5,11)):
            if t0<0:x,y=at(Q,0);A=((x*.42+mu(772,962)[0]*.58),(y*.42+mu(772,962)[1]*.58));B=(x,y);P=[A,((A[0]+B[0])/2,(A[1]+B[1])/2),B]
            else:P=[at(Q,t0),at(Q,(t0+t1)/2),at(Q,t1)]
            seg.append((P,w))
    seg+=[([mu(*q) for q in P],w) for P,w in(([(768,984),(784,1016),(806,1050)],18),([(796,976),(818,1010),(846,1040)],14))]
    for P,w in seg:
        h,m,t,u=tubo_h(P,lambda t,w=w:w*(.52+.62*math.exp(-(t/.16)**2)+.56*math.exp(-((1-t)/.15)**2)),1.);o=np.maximum(o,m)
    for x,y,q in((*mu(752,966),8),(*mu(770,974),9),(*mu(788,966),8),(*mu(764,956),6),(*mu(780,955),6)):o=np.maximum(o,np.clip(q-np.hypot(XX-x,(YY-y)*1.15)+.5,0,1))
    return o
def lanterna():   # sagoma nera: anello, camino, gabbia, serbatoio. torna (ferro, vetro)
    a=math.radians(-12);X=(XX-FL[0])*math.cos(a)+(YY-FL[1])*math.sin(a);Y=-(XX-FL[0])*math.sin(a)+(YY-FL[1])*math.cos(a);b=lambda x0,x1,y0,y1:np.clip(np.minimum(np.minimum(X-x0,x1-X),np.minimum(Y-y0,y1-Y))+.5,0,1)
    ft=np.zeros((N,N),np.float32);ov=(X/52)**2+((Y+2)/66)**2;ft=np.maximum(ft,b(-40,40,54,70));ft=np.maximum(ft,np.clip(11+(Y-30)*.35-np.abs(X)+.5,0,1)*b(-40,40,30,58));ft=np.maximum(ft,np.clip(58-np.abs(X)-(Y-70)*.10+.5,0,1)*b(-90,90,66,104));ft=np.maximum(ft,b(-50,50,104,112))
    tr=np.clip(46-(-(Y+62))*1.05-np.abs(X)+.5,0,1)*b(-90,90,-92,-60);ft=np.maximum(ft,tr);ft=np.maximum(ft,b(-15,15,-108,-88));ft=np.maximum(ft,b(-20,20,-114,-106));ft=np.maximum(ft,b(-46,46,-64,-56))
    r=np.hypot(X,Y+134);ft=np.maximum(ft,np.clip(4-np.abs(r-22)+.5,0,1));gb=np.zeros_like(ft)
    for k in(-1.,-.36,.36,1.):x=k*54*np.sqrt(np.clip(1-((Y+2)/84)**2,0,1));gb=np.maximum(gb,np.clip(2.7-np.abs(X-x)+.5,0,1)*b(-90,90,-62,58))
    for y in(-22,20):gb=np.maximum(gb,np.clip(2.4-np.abs(Y-y-6*(1-(X/54)**2))+.5,0,1)*b(-52,52,-70,70))
    return np.maximum(ft,gb),np.clip((1-ov)*9,0,1),X,Y
def vene_g(R):   # i vasi scendono dal mento lungo la gola, si assottigliano e si dividono
    o=[];X_=lambda f,y:599+f*float(np.interp(y,*LAR))
    for f0,y1,w in((-.86,1130,8),(-.52,1060,6.5),(-.12,900,5),(.30,930,5.5),(.62,900,5),(.90,1090,7.5),(-.30,1235,6),(.12,1240,5.5)):
        y0=yjp(X_(f0,770))+14 if y1<1200 else 1262;n=9;P=[];f=f0;d=(y1-y0) if y1<1200 else -150
        for i in range(n+1):y=y0+d*i/n;f+=R.gauss(0,.030);P.append((X_(max(-.97,min(.97,f)),y),y))
        o.append((P,w))
        for i in R.sample(range(2,n-1),3):
            x,y=P[i];q=R.choice((-1,1));l=R.uniform(36,80);g=math.pi/2*(1 if d>0 else -1)+q*R.uniform(.5,1.0);B=[(x,y)]
            for k in range(4):g+=R.gauss(-q*.10,.22);x+=math.cos(g)*l/4;y+=math.sin(g)*l/4;B.append((x,y))
            o.append((B,w*.5))
            if R.random()<.6:x,y=B[2];g+=-q*R.uniform(.6,1.);o.append(([(x,y),(x+math.cos(g)*l*.25,y+math.sin(g)*l*.25),(x+math.cos(g+.2)*l*.5,y+math.sin(g+.2)*l*.5)],w*.32))
    return o
def scolpita(k=1.,g=0):
    mt,mg=teli();T=tenda();YJ=yj();Ht=gonfia(mt,170);Hg=gonfia(mg,205);b=lambda *a,**q:bozza(Ht,*a,**q)
    # cranio basso, occhi a palla, muso largo e piatto, ganasce che cadono
    b(596,316,230,54,22);b(410,336,110,34,34,8);b(778,332,110,34,34,-8)
    for x,y,a,r_,e in OCR:b(x+e*6,y+2,112,96,-40,r_);b(x+e*4,y-2,92,80,104,r_,e=2.6)
    b(596,440,84,90,34);b(596,556,190,74,40,e=2.6);b(596,604,250,40,22);b(552,516,34,24,17,-14);b(642,514,34,24,17,14)
    b(300,580,62,66,36,14);b(896,580,62,66,36,-14);b(306,700,74,72,50);b(890,700,74,72,50);b(440,604,70,34,18,-24);b(756,602,70,34,18,24)
    for q in RUGH:solco(Ht,*q,a=.35,b=.45)
    for o in OCR:   # la palla dell'occhio e le sue pieghe: girano tutte attorno allo stesso centro
        l=o[4];solco(Ht,oqr(o,[(-1.16,.02),(-.78,-.50),(-.05,-.66),(.72,-.50),(1.24,.06)]),6,15,9*l,.35,.35);solco(Ht,oqr(o,[(-.92,-.42),(-.42,-.84),(.16,-.94),(.84,-.72)]),6,10,6*l,.4,.4);solco(Ht,oqr(o,[(-.80,-.08),(-.30,-.36),(.2,-.40),(.8,-.20)]),4,4,3*l,.4,.4)
        solco(Ht,oqr(o,[(-1.10,.36),(-.66,.80),(.05,.96),(.78,.82),(1.20,.42)]),7,15,-11*l,.4,.4);solco(Ht,oqr(o,[(-.84,1.00),(-.3,1.26),(.34,1.32),(.92,1.08)]),7,11,-9*l,.4,.45);solco(Ht,oqr(o,[(-.40,1.50),(.1,1.60),(.70,1.46)]),6,7,-5*l,.45,.45)
        su,gi=palp(o,k*APRE[0 if l<0 else 1],g);Ht-=sfoca(masc(cr(su)+cr(gi)),2)*15;solco(Ht,gi,5,0.1,5*l,.2,.2)
    # la bocca: una fessura lunga; il labbro di sopra ci pende sopra, quello di sotto e' solo pelle che gira
    b(596,628,290,15,20);b(596,678,250,17,17);solco(Ht,BOC,6.5,25,0,.18,.18);b(596,730,200,34,22);solco(Ht,[(470,706),(540,712),(610,708),(690,713),(742,704)],9,9,7,.45,.45)
    for q,w in LABR:solco(Ht,q,3.4,w,0,.5,.2)
    for x,q in((553,1),(641,-1)):bozza(Ht,x,519,13,7.5,-20,q*-24);bozza(Ht,x-q*7,514,9,8,-8)
    Ht+=(rm_(17,341)*3.2+rm_(40,342)*4.5)*zv()   # la pelle vecchia non e' mai liscia
    # la gola: pende dal mento come un uovo pieno; le pieghe partono dall'osso e si aprono seguendo la pancia
    Hg+=30*np.exp(-(((XX-604)/190)**2+((YY-1060)/150)**2)**1.4);R=random.Random(19)
    for f0,l,w,h in PIEG:solco(Hg,piega_g(f0,l),w,h,(5 if f0>0 else -5),.35,.7)
    solco(Hg,[(470,1212),(540,1238),(620,1242),(700,1228)],8,8,6,.35,.35);Hg+=rm_(26,311)*2.4*T+rm_(7,312)*.4*T
    hm,mm,km,pt=dita_m();Hm=sfoca(hm,1.8);Hg=Hg+Hm*1.45*T;tf=sfoca(mm,12);Hg=Hg+tf*13*T   # la pelle si tende sulle dita
    R=random.Random(9)
    for x,y in pt:
        bozza(Hg,x,y,15,16,13);bozza(Hg,x,y,40,40,9);g0=math.atan2(y-1100,x-760)
        for d_ in(-1.5,-.95,-.4,.25,.8,1.4) if x<800 else(-1.3,-.5):a_=g0+d_+R.uniform(-.12,.12);l_=R.uniform(26,58)*(1.15-.25*abs(d_));solco(Hg,[(x+math.cos(a_)*16,y+math.sin(a_)*16),(x+math.cos(a_+.08)*(16+l_*.5),y+math.sin(a_+.08)*(16+l_*.5)),(x+math.cos(a_)*(16+l_),y+math.sin(a_)*(16+l_))],4.2,-2.2,0,.05,.9)
    M0=np.maximum(mt,mg);M=np.maximum(M0,liscio(M0,15));SO=sotto_m();me=sfoca(mt,10);A=np.where(me>.05,np.where(mt>.6,Ht,sfoca(Ht*mt,10)/np.maximum(me,.05))-170*sm(-12,24,SO)*mg,-1e3);B=np.where(mg>.02,Hg-66+42*sm(10,190,SO),-1e3);H=np.where(M0>.02,np.maximum(somma(A,B,66),-4),0);H=np.where(M0>.6,H,sfoca(H*M0,9)/np.maximum(sfoca(M0,9),.03))
    vic=np.exp(-(SO/38)**2)*mg;H=H*(1-vic)+sfoca(H,8)*vic;v2=np.exp(-((SO-3)/20)**2)*mg*sm(250,170,np.abs(XX-597));H=H*(1-v2)+sfoca(H,17)*v2;solco(H,[(x,y+1) for x,y in MAN],13,16,8,.30,.30);H0=H.copy()   # la pelle continua: tra mento e gola c'e' solo una piega
    z=zv()*(1-np.maximum(T,sm(-40,26,SO)*mg));g1,i1=squame(9,407,1,1,.5);g2,i2=squame(17,408,1,1,.5);q=sm(-.3,.5,rm_(30,409));gr=sfoca(g1*(1-q)+g2*q,1);idg=i1*(1-q)+i2*q;H=H+(gr-1)*1.9*z*(.4+.9*idg)+rm_(3,5)*.3+rm_(9,6)*.9
    R=random.Random(12);V=np.zeros((N,N),np.float32);L=list(VER)   # verruche: grosse a grappoli, piccole ovunque
    par=np.clip(np.maximum(qq(300,590,90,110),qq(896,584,90,110))+.7*qq(596,330,260,40)+.5*qq(340,730,80,44)+.5*qq(860,730,80,44),0,1);dens=np.clip(.10+.30*rm_(44,345)+.85*par,.03,1)
    for _ in range(1500):
        x,y=R.uniform(250,944),R.uniform(296,800);r=min(8.,1.7+1.1*R.expovariate(.62))
        if z[int(y),int(x)]>.55 and SO[int(y),int(x)]+r<-9 and M[int(y),int(x)]>.9 and R.random()<dens[int(y),int(x)] and all((x-a)**2+(y-c)**2>(r+d+2.2)**2 for a,c,d in L):L.append((x,y,r))
    for _ in range(420):   # qualcuna, piccola, scende anche sulla gola: e' la stessa pelle
        x,y=R.uniform(390,808),R.uniform(752,872);r=R.choice((2.2,2.6,3,3.6,4.4));q=SO[int(y),int(x)]
        if q>12 and R.random()<.30*math.exp(-q/34) and mg[int(y),int(x)]>.9 and all((x-a)**2+(y-c)**2>(r+d+5)**2 for a,c,d in L):L.append((x,y,r))
    for x,y,r in L:
        e=int(r*2.6)+4;q=np.s_[max(0,int(y)-e):int(y)+e,max(0,int(x)-e):int(x)+e];a_=np.arctan2(YY[q]-y,XX[q]-x);d=np.hypot(XX[q]-x,(YY[q]-y)*1.10)/(r*(1+.05*np.sin(a_*2+x)+.045*np.sin(a_*3+y)));H[q]+=np.clip(1-d*d,0,1)**.62*r*.95-np.exp(-((d-1.16)/.22)**2)*r*.22-np.exp(-(d/.26)**2)*r*.20*(r>7);V[q]=np.maximum(V[q],np.clip(1.15-d,0,1)*min(1,r/7))
    return riempi(np.where(M>.02,np.maximum(H,-4),0),M),riempi(H0,M),M,T,mm,km,V,gr,z,L,hm
PIEG=((-.96,310,9,14),(-.86,170,8,12),(-.70,230,7,11),(-.58,95,5.5,8),(-.38,185,7,10),(-.20,80,5,6),(-.10,130,6,8),(.13,100,5.5,7),(.31,170,6.5,9),(.42,75,5,6),(.60,215,7,11),(.74,110,6,9),(.87,190,8,12),(.96,290,9,14))   # pieghe: dove, quanto scendono, larghezza, fondo
def piega_g(f,l):
    P=[]
    y0=764+(0,14,5,24,2,18,9,28)[int(abs(f)*97+(3 if f>0 else 0))%8]
    for i in range(7):y=y0+l*i/6;P.append((599+f*(1+.02*math.sin(i*1.3+f*9))*float(np.interp(y,*LAR)),y+6*(1-abs(f))))
    return P
yjp=lambda x:float(np.interp(x,*zip(*cr(MAN,False,10))))
def _lb():
    R=random.Random(21);o=[]
    x=392
    while x<806:
        y=float(np.interp(x,*zip(*cr(BOC,False,10))))-13;l=R.uniform(7,20);f=(x-596)*.0011;o.append(([(x-f*l*8,y-l),(x-f*l*3+R.uniform(-2,2),y-l*.5),(x,y)],R.uniform(2.6,6)));x+=R.uniform(17,46)
    return o
LABR=_lb()
BR=(('#1c070f',0.),('#4c1412',.16),('#a53a12',.36),('#e8861e',.56),('#ffc648',.76),('#ffeea6',.94),('#fffbe4',1.15))
def brace_(I):
    X=[k for _,k in BR];C=np.array([esa(c) for c,_ in BR]);return np.stack([np.interp(I,X,C[:,i]) for i in range(3)],-1).astype(np.float32)
def gola(H,M,T,mm,km,hm):   # quello che si vede in trasparenza. Una sola sorgente: la fiamma. Tutto il resto toglie luce
    d=FIAMMA();fe,ve,X,Y=lanterna();g=masc(cr(GOLA,True));I=.44*np.exp(-(d/118)**2)+.60*np.exp(-(d/335)**2);th=np.arctan2(X,-(Y+12))   # 0 = verso l'alto della lanterna
    I*=1-.40*np.exp(-(np.abs(th)/.52)**4)*sm(78,130,d);I*=1-.52*np.exp(-((math.pi-np.abs(th))/.66)**4)*sm(84,132,d)   # ombra del cappello e del serbatoio
    for t0 in(.80,1.12,1.52,1.94,2.28):
        for q in(-1,1):I*=1-.20*np.exp(-((th*q-t0)/.040)**2)*sm(58,84,d)*np.exp(-d/330)   # le sbarre della gabbia, proiettate sulla pelle
    I*=.52+.48*sm(.50,.97,sfoca(g,26));I*=.96+.07*rm_(28,321)+.04*rm_(9,322)   # di taglio la pelle e' piu' spessa
    f=merid();I*=1-.13*np.abs(np.cos(f*9.5+rm_(26,325)*.5))**10*sm(330,70,sotto_m());I*=1-.40*sm(.9,1.7,rm_(7,327)+.5*rm_(15,328))*sm(260,40,sotto_m())   # macchie della pelle del mento che scendono sulla gola
    # la mano: ombra lunga dalla parte opposta alla fiamma, carne rossa, ossa nere, il filo acceso dal lato della luce
    lo=1-.85*sm(1140,1230,YY);mz=np.clip(mm,0,1)*lo;sh=np.zeros((N,N),np.float32)
    for k in np.linspace(1.05,1.55,9):sh=np.maximum(sh,proietta(mz,k)*(1-.9*(k-1)/.6))
    I*=1-.34*sfoca(sh,7)*(1-np.clip(mz,0,1));sp=np.clip(sfoca(hm,2)/16,0,1.2);tr=.50-.12*sp;bu=np.clip(sfoca(mm,1.2),0,1)*lo;I0=I.copy();I=I*(1-bu*(1-tr));or_=np.clip(sfoca(mm,1.2)-sfoca(mm,3.2),0,1);I*=1-1.3*np.clip(or_,0,.6)*lo;I=I*(1-.80*np.clip(sfoca(ossa_m(),1.1),0,1)*lo)
    filo=bu*(1-sfoca(proietta(mm,1.030),1.2));I+=(.24+.62*I0)*np.clip(filo,0,1)**1.3*np.exp(-d/420)
    # la lanterna: ferro nero, vetro acceso, fiamma
    fs=sfoca(fe,1.8);v=sfoca(ve,2.5);I=I*(1-v)+v*(.72+.22*np.exp(-(d/36)**2)-.10*sm(-10,-60,Y));u=np.clip((Y+56)/84,0,1);xl=X+3.2*np.sin(Y*.075+.6);wf=33*u**1.25*(1-u)**.52;q=np.clip(1-np.abs(xl)/np.maximum(wf,.6),0,1);fi=sfoca(q**.55*(u>0)*(u<1),1.5)*sm(24,14,Y);al=np.clip(sfoca(fi,7)*1.3,0,1);fs=fs*(1-np.clip(.45*al+fi*1.4,0,1)*sm(26,18,Y));I=I*(1-.93*fs)+.10*fs*np.exp(-(d/90)**2)   # la fiamma abbaglia: davanti a lei le sbarre spariscono
    I=I*(1-.20*np.clip(sfoca(fi,8)*1.6,0,1)*(1-fi))+.62*fi*(1-.35*fs)
    return I
def luce_gola(H,M):   # la fiamma illumina da sotto mento, labbra, narici, palpebre
    nx,ny,nz=normali(sfoca(H,2));dx,dy=(XX*.5+FI[0]*.5)-XX,FI[1]-YY;r=np.hypot(dx,dy)+1;q=np.sqrt(r*r+60.**2);k=np.clip((nx*dx+ny*dy+nz*60)/q-.05,0,1)*(.92*np.exp(-np.maximum(0,np.hypot((XX-FI[0])*.8,dy)-215)/120)+.40*np.exp(-np.maximum(0,dy-205)/420));return sfoca(k*(M>.02),5)
def testa_r(k=1.,look=((2,2),(0,2)),g=0):
    H,H0,M,T,mm,km,V,gr,z,L,hm=scolpita(k,g)
    SO=sotto_m();giu=sm(630,790,YY+rm_(40,334)*22);n1=rm_(34,331)+.5*rm_(12,332);mac=sm(.05,.85,n1+.55*qq(300,470,60,120)+.55*qq(894,470,60,120)+.45*qq(596,250,300,70)+.35*qq(440,520,60,60)+.35*qq(750,516,60,60));p=fondi(PE_,SC,mac*.92*(1-giu*.8));p=fondi(p,('#c8c283','#7a7c44','#221d2c'),np.clip(np.exp(-((n1+.18)/.16)**2)*.5,0,1)*(1-giu));p=fondi(p,PL,np.clip(giu*(.80+.22*rm_(18,333))+.30*qq(596,560,200,34),0,.95));p=fondi(p,LI,np.clip(.75*qq(398,446,84,34)+.75*qq(792,442,84,34)+.30*qq(300,700,50,60)+.35*qq(896,700,50,60)+.30*(1-gr)*z,0,.8))
    p=fondi(p,VR,np.clip(V*.62,0,.62));p=fondi(p,('#c98a70','#7a4238','#2c1222'),np.clip(.22*qq(596,520,96,34)+.55*qq(596,658,280,13)+.55*V**5,0,.6));ps=sm(-46,34,SO)*masc(cr(GOLA,True));p=fondi(p,('#e2a468','#8c4a2c','#2c1020'),ps*.86)
    cav=np.clip(sfoca(H0,7)-H0,0,30);C=luci(H,p,base=.38,forza=.62,cavo=.036,bagno=.42*(1-.6*ps),luc=34,viola=.34,scuro=.13*sm(690,930,XX)+.16*sm(380,270,YY)+cav*.013)
    n=(sfoca(H0,4)-H0-2.9)/2.6;kk=np.clip(n,0,1)[...,None]*M[...,None]*(1-T[...,None]*.6);C=C*(1-kk*.8)+esa('#1a0d18')*kk*.8
    lg=luce_gola(H,M);C=1-(1-C)*(1-lg[...,None]*1.5*np.array([1.,.56,.16],np.float32)*(.25+.75*sm(.05,.4,C.mean(-1)))[...,None])
    I=gola(H,M,T,mm,km,hm);E=brace_(I);nx,ny,nz=normali(sfoca(H,1.4));l=nx*LU[0]+ny*LU[1]+nz*LU[2];d=FIAMMA()+1;ve=(nx*(FI[0]-XX)+ny*(FI[1]-YY))/d;E=E*np.clip(1+.20*ve*sm(40,120,d)+.20*(l-.62),.5,1.28)[...,None];sp=np.clip(nx*HV[0]+ny*HV[1]+nz*HV[2],0,1);fs=sfoca(lanterna()[0],2)*sm(.02,.30,T);E=E+(1-E)*((sp**70*.50+sp**14*.03)*(1-sfoca(np.clip(fs*2,0,1),4)))[...,None]*esa('#fff2d0')
    vv=(np.clip((nx*.9-.68)/.32,0,1)*.15)[...,None];E=E+(1-E)*vv*esa('#8a5cf0');C=1-(1-C)*(1-brace_(I)*(ps*.42)[...,None]);C=C*(1-.93*fs[...,None]);C=C*(1-T[...,None])+np.clip(E,0,1)*T[...,None]
    bo=(.62*(1-sm(.58,.985,sfoca(M,6))))[...,None];C=C*(1-bo)+esa('#1a0d18')*bo   # la carne si scurisce prima dell'inchiostro
    s=ombra(M,8,14,12,.55)+contorno(M,6.4,3)+immagine(C,M,1)
    R=random.Random(41);v=''.join(brush(P_,w*.75+1.5,.25,.5,'#3a0a14',.28)+brush(P_,w*.75,.25,.5,'#5e1018',.58) for P_,w in vene_g(R));_n[0]+=1;s+=f'<mask id="mg{_n[0]}">{immagine(np.ones((N,N,3),np.float32),T*(1-sm(.03,.35,sfoca(mm,16)))*(1-np.clip(sfoca(lanterna()[0],5)*2.4,0,1))*np.clip(FIAMMA()/110-.55,0,1))}</mask><g mask="url(#mg{_n[0]})">{v}</g>'
    s+=''.join(occhio_r(o,k*APRE[i],l,i,g) for i,(o,l) in enumerate(zip(OCR,look)))
    # china
    for (P_,*_x),w in zip(RUGH,(5,3.6,5,5,7.5,7.5,5,5,6.5,6.5)):s+=brush(P_,w,.45,.5,j=.14,mn=.02)
    for o in OCR:s+=brush(oqr(o,[(-1.16,.02),(-.78,-.50),(-.05,-.66),(.72,-.50),(1.24,.06)]),6.2,.42,.42,j=.12,mn=.02)+brush(oqr(o,[(-.92,-.42),(-.42,-.84),(.16,-.94),(.84,-.72)]),3.6,.5,.5,mn=.02)+brush(oqr(o,[(-1.10,.36),(-.66,.80),(.05,.96),(.78,.82),(1.20,.42)]),5,.45,.5,j=.12,mn=.02)+brush(oqr(o,[(-.84,1.00),(-.3,1.26),(.34,1.32),(.92,1.08)]),3.8,.5,.5,mn=.02)+brush(oqr(o,[(-.30,-.34),(.2,-.40),(.72,-.22)]),2.2,.5,.5,op=.7,mn=.02)
    s+=brush(BOC,9.5,.24,.24,j=.12,mn=.02)+brush([(470,706),(540,712),(610,708),(690,713),(742,704)],4,.5,.5,j=.12,mn=.02)+brush([(326,771),(362,771),(400,765),(452,769)],6,.35,.75,j=.14,mn=.02)+brush([(868,769),(832,770),(796,765),(744,769)],6,.35,.75,j=.14,mn=.02)+''.join(brush(piega_g(f,l*.70)[:6],1.2+w*.40,.42,.55,'#22080f',.72,mn=.02) for f,l,w,h in PIEG)
    for q in(1,-1):   # narici: due tagli obliqui, bagnati
        X=lambda P:[(597+(x-597)*q,y) for x,y in P];s+=shape(X([(538,512),(546,506),(557,511),(568,521),(570,528),(560,527),(549,522),(540,518)]),'#0e0610')+brush(X([(532,514),(541,500),(556,501),(570,512)]),3.4,.5,.5,mn=.02)+brush(X([(545,525),(558,531),(571,531)]),2,.4,.4,'#e8b888',.6)
    s+=''.join(brush(q,1.2+w*.22,.5,.25,op=.7) for q,w in LABR[::2])
    for x,y,r in L[:27]:s+=brush([(x+r*math.cos(a_),y+r*math.sin(a_)) for a_ in np.linspace(-.3,2.3,8)],2.2+r*.12,.35,.35)
    R=random.Random(4)
    for i,q in ((0,3),(5,1),(7,2),(10,1),(22,2),(24,1)):   # peli bianchi: escono dalle verruche, ognuno per conto suo
        x,y,r=VER[i]
        for _ in range(q):a_=R.uniform(.9,1.9)+(.35 if x<596 else -.35);l=R.uniform(34,74);c_=R.uniform(-.7,.7);P_=[(x,y),(x+math.cos(a_)*l*.35,y+math.sin(a_)*l*.35),(x+math.cos(a_+c_*.5)*l*.7,y+math.sin(a_+c_*.5)*l*.7),(x+math.cos(a_+c_)*l,y+math.sin(a_+c_)*l)];s+=brush([(u+1.2,w_+1.6) for u,w_ in P_],2.8,.02,.9,INK,.55)+brush(P_,2.0,.02,.9,'#efe8d2')
    for A,B,n,w in(([(938,592),(954,650),(948,712)],[(922,600),(937,654),(932,706)],11,3.2),([(886,462),(886,500),(902,540)],[(862,468),(862,502),(878,536)],8,3),([(330,312),(420,300),(500,316)],[(334,326),(420,316),(498,332)],14,2.6),([(690,318),(780,300),(866,316)],[(692,334),(780,318),(860,332)],14,2.8)):s+=hatch(A,B,n,w,.07,lo=.35,hi=.95)
    return s
def occhio_r(o,k,look,i,g=0):   # una palla bagnata: iride grande da rospo, venata d'oro, e la fiamma della lanterna che ci si specchia
    x,y,a,r_,e=o;su,gi=palp(o,k,g);E=masc(cr(su)+cr(gi));cx,cy=x+look[0],y+10+look[1];ir=43.;sx,sy=x+e*2,y+12;rs=88.
    u,v=(XX-sx)/rs,(YY-sy)/rs;nz=np.sqrt(np.clip(1-u*u-v*v,.05,1));l=np.clip(u*LU[0]+v*LU[1]+nz*LU[2],0,1);Yp=np.interp(XX,*zip(*sorted(cr(su))));Yg=np.interp(XX,*zip(*sorted(cr(gi))))
    d=np.hypot(XX-cx,(YY-cy)*1.03);t=d/ir;an=np.arctan2(YY-cy,XX-cx);R=random.Random(i+70);f=0
    for q in(5,9,14,23,37,58):f=f+np.sin(an*q+R.uniform(0,6.28)+R.uniform(-1.6,1.6)*t*2.4)/(q**.32)
    f=np.clip(.5+f*.24+rm_(4,801+i)*.18,0,1);X=np.array([0,.40,.56,.74,.92,1.02]);W=np.array([esa(c) for c in('#ffe48c','#f6c64a','#dc9422','#a85a14','#54200e','#1c0a0c')])
    ri=np.stack([np.interp(t+(.5-f)*.24,X,W[:,j]) for j in range(3)],-1).astype(np.float32);ri=ri*(.52+.62*f)[...,None]*(1.+.50*np.clip(v*1.5+.1,-.5,.7))[...,None]
    bi=fondi(('#b08a58','#6e4a34','#241018'),('#94483a','#582028','#1c0a14'),np.clip(sm(.55,1.02,np.abs(XX-x)/a)+.45*rm_(8,811+i),0,1));C=rampa(bi,.20+.62*l)
    ven=np.clip(1-np.abs(rm_(9,821+i))*11,0,1)*sm(.50,.85,np.abs(XX-x)/a);C=C*(1-.55*ven[...,None])+esa('#7a1a18')*(.55*ven)[...,None]
    mi=sm(1.045,.965,t)[...,None];C=C*(1-.55*sm(1.35,1.0,t)[...,None])*(1-mi)+ri*mi
    c_,s_=math.cos(math.radians(r_*.5)),math.sin(math.radians(r_*.5));px,py=(XX-cx)*c_+(YY-cy)*s_,-(XX-cx)*s_+(YY-cy)*c_;dp=(np.abs(px)/(27+rm_(9,831+i)*1.2))**2.6+(np.abs(py-1.2*np.cos(px*.12))/(10.2+.9*np.cos(px*.17)))**2.6;pu=sm(1.18,.86,dp);bo=np.clip(sm(2.3,1.2,dp)-pu,0,1)
    C=C*(1-.60*bo[...,None])+esa('#ffdf7c')*(.60*bo)[...,None];C=C*(1-pu[...,None])+esa('#07030a')*pu[...,None]
    om=np.exp(-np.maximum(0,YY-Yp-2)/13.)*.86;C=C*(1-om[...,None])+esa('#12060f')*(om*.8)[...,None];C=C*(1-.42*np.exp(-np.maximum(0,Yg-YY)/6.))[...,None]
    hl=sm(1.25,.55,((XX-cx+17)/9.5)**2+((YY-cy+9)/6.2)**2+.55*np.sin((XX-cx)*.5)*.3);C=1-(1-C)*(1-hl[...,None]*.96*np.array([1,.98,.92],np.float32))
    fl=np.exp(-((XX-cx-4)/4.2)**2-((YY-cy-24)/6.5)**2)+.36*np.exp(-((XX-cx-2)/20)**2-((YY-cy-26)/7)**2);C=1-(1-C)*(1-np.clip(fl,0,1)[...,None]*np.array([1.,.66,.20],np.float32)*.9)   # la fiamma riflessa
    bg=np.exp(-((Yg-YY-3.2)/1.7)**2)*np.clip(.5+rm_(7,841+i),0,1)*sm(.95,.6,np.abs(XX-x)/a);C=1-(1-C)*(1-bg[...,None]*.60*np.array([1,.86,.62],np.float32))
    G=cr(gi);return tinta_('#1a0a16',np.clip(sfoca(E,5)*1.5,0,.75)*(1-E))+immagine(np.clip(C,0,1),E)+brush([(p[0],p[1]+3.4) for p in gi],5,.3,.3,'#c07a62',.75)+brush(gi,3.6,.3,.3,'#1c0a14')+brush([(p[0],p[1]-1.5) for p in su],10.5,.22,.30,'#120811',j=.03)
def collo():   # si intravede ai lati, in ombra: la gola ci pende davanti
    m=masc(cr([(350,660),(338,740),(330,850),(318,950),(292,1050),(296,1110),(900,1110),(908,1050),(884,950),(870,850),(858,740),(846,660)],True));H=gonfia(m,120,900)
    for P_,l in(([(326,770),(346,860),(338,980)],9),([(872,770),(852,860),(862,980)],-9),([(352,770),(366,880),(350,1010)],6),([(846,770),(832,880),(848,1010)],-6)):solco(H,P_,8,15,l,.2,.3)
    for y in(812,858,902,950):solco(H,[(312,y),(334,y+9),(358,y+4)],5,7,4);solco(H,[(888,y+3),(864,y+11),(842,y+5)],5,7,4)
    g,i_=squame(10,417,1,1,.5);H+=(sfoca(g,1)-1)*1.6+rm_(12,418)*1.6;p=fondi(PE_,SC,np.clip(.5+.5*rm_(26,419),0,.9));C=luci(riempi(H,m),p,base=.36,forza=.6,cavo=.04,bagno=.4,luc=30,scuro=.40*sm(900,745,YY)+.17);return contorno(m,8,421)+immagine(scalda(C,H,m,1.5,q0=150),m,1)
# ═══ I PANNI
LAN=('#94626a','#472636','#160917');MUF=('#94a054','#4a5a2e','#181c18');TEL=('#80988a','#2b4447','#0b1119');LEG=('#b89c74','#684c36','#20131c');FER=('#c9b6a4','#6a5450','#1a1018');RUG_=('#e08a4a','#8a3c1c','#2a0f14')
TESA=[(290,296),(336,282),(404,280),(500,302),(596,316),(692,304),(786,284),(856,288),(906,306)]   # il bordo del berretto, giu' tra un occhio e l'altro
CUP=[(300,270),(292,206),(318,146),(384,96),(486,66),(590,56),(700,62),(800,88),(872,136),(902,198),(900,276),(760,300),(596,310),(440,300)]
def scalda(C,H,m,q=1.,cx=FL[0]+20,cy=FL[1],giu=290.,q0=225):   # la luce della gola sulle cose vicine
    nx,ny,nz=normali(sfoca(H,2));dx,dy=cx-XX,cy-YY;r=np.hypot(dx,dy);r=np.maximum(0,r-q0)+1;l=np.hypot(dx,dy)+1;k=np.clip((nx*dx/l+ny*dy/l)*.9+nz*.22-.08,0,1)*np.exp(-r/giu)*q
    k=sfoca(np.clip(k,0,1),2);C=C*(1-k[...,None]*np.array([0,.12,.62],np.float32))   # luce di fiamma: arancio, non rosa
    return 1-(1-C)*(1-np.clip(k,0,1)[...,None]*1.15*np.array([1.,.56,.17],np.float32)*(.25+.75*sm(.05,.4,C.mean(-1)))[...,None])
def stoffa(H,m,p,seme,w=8,omb=(9,15,10,.6),caldo=1.,extra=None,**k):
    b=dict(base=.38,forza=.62,cavo=.036,bagno=.5,luc=26);b.update(k);C=luci(riempi(H,m),p,seme=seme,**b);C=scalda(C,H,m,caldo)
    if extra is not None:C=extra(C)
    return (ombra(m,*omb) if omb else '')+contorno(m,w,seme)+immagine(C,m,1)
def punti(c,v):f=c-np.floor(c)-.5;v=v+np.abs(f)*1.5;v=v-np.floor(v);return np.sqrt(np.clip(1-(2*v-1)**2,0,1))*np.clip(1-(np.abs(np.abs(f)-.25)/.25)**2.4,0,1),f
def bt():return np.interp(XX,*zip(*cr(TESA,False,10)))
def pelucchi(m,n,seme,cols=('#a86478','#54203c','#d09a9c')):
    R=random.Random(seme);y,x=np.where((m>.4)&(m<.95));p=''
    for _ in range(n):i=R.randrange(len(x));g=R.uniform(0,6.28);p+=brush([(x[i],y[i]),(x[i]+math.cos(g)*6,y[i]+math.sin(g)*6),(x[i]+math.cos(g+.5)*R.uniform(8,16),y[i]+math.sin(g+.5)*R.uniform(8,16))],1.8,.1,.7,R.choice(cols),.8)
    return p
def cupola():
    mc=masc(cr(CUP,True));B=bt();cx=594+(YY-180)*.02;larg=np.maximum(8,np.interp(YY,[50,60,80,110,150,200,260,320],[20,90,176,238,280,300,306,306]));xn=np.clip((XX-cx)/larg,-1,1)
    rg=YY-(B-316)*np.clip((YY-60)/240,0,1)+34*xn*xn;c=(np.arcsin(xn)/math.pi+.5)*34;st,f=punti(c,rg/11.5+rm_(9,501)*.10);H=gonfia(mc,120)+st*4.6*sm(14,60,larg/2)+rm_(24,502)*3.4+rm_(2,503)*.4
    for q in(([(352,196),(430,150),(530,136)],16,10,9),([(850,170),(800,214),(730,240)],16,11,-9),([(470,96),(560,120),(650,112)],12,7,7),([(330,238),(420,222),(500,236)],12,8,7)):solco(H,*q)
    um=sm(-.2,.9,rm_(34,505)+.4*rm_(11,506)+sm(150,250,YY)*.9-.5);p=fondi(LAN,('#6a5a52','#3a2434','#160a18'),um*.55);ri=np.exp(-((YY-(B-118)-14*np.sin(XX*.021)-9*rm_(20,507))/3.5)**2);p=fondi(p,('#d8c8b0','#a08478','#4a3040'),ri*.55*np.clip(.7+.5*rm_(10,508),0,1));p=fondi(p,MUF,np.clip(rm_(18,509)*.4+sm(200,262,YY)*.40-.46,0,.5))
    s=stoffa(H,mc,p,51,8,(6,10,8,.5),.5,base=.34,bagno=.10,luc=12,cavo=.05,viola=.3)+pelucchi(mc,150,52)
    return s
def risvolto():
    B=bt()
    u=(YY-(B-40+3*np.sin(XX*.03)))/42;mb=np.clip((1-np.abs(u))*42+.5,0,1)*np.clip(XX-284+8*u*u*0+.5,0,1)*np.clip(912-XX+.5,0,1);xq=np.clip((XX-598)/314,-1,1);ed=np.clip(1-np.abs(xq)**14,0,1);mb=mb*(np.abs(u)<np.sqrt(np.clip(1-np.maximum(0,(np.abs(xq)-.93)/.07)**2,0,1))+.02);mb=np.clip((sfoca(mb,2.4)-.5)*3+.5,0,1)
    c=(np.arcsin(xq)/math.pi+.5)*56;st,f=punti(c,(YY-B)/11.+rm_(9,511)*.1);cos_=np.abs(np.cos(math.pi*c/2));H=np.sqrt(np.clip(1-u*u,0,1))*30+gonfia(mb,16,300)+cos_*7+st*3.6+rm_(22,512)*3
    um=sm(-.3,.8,rm_(26,515)+.4*rm_(9,516)-.1);p=fondi(LAN,('#6a5a52','#3a2434','#160a18'),um*.45);p=fondi(p,MUF,np.clip(rm_(16,519)*.45+sm(.2,1,u)*.35-.38,0,.55))
    s=ombra(mb,2,3,9,.75)+ombra(mb,3,16,8,.75)+stoffa(H,mb,p,53,8,None,1.7,base=.35,bagno=.12,luc=12,cavo=.05,viola=.3,)+pelucchi(mb,190,54);return s
def biglietto():   # sola andata
    x,y,g=768,166,11;Q=[(-62,-40),(58,-42),(62,-30),(56,-22),(62,-12),(62,40),(-60,42),(-56,24),(-62,12)];s=f'<g transform="translate({x} {y}) rotate({g})">';q=[(a,b) for a,b in Q];R=random.Random(8)
    s+=f'<path d="{path([(a+5,b+8) for a,b in q])}" fill="#0c0514" opacity=".6" filter="url(#b1)"/><path d="{path(q)}" fill="{INK}" stroke="{INK}" stroke-width="7" stroke-linejoin="round"/><path d="{path(q)}" fill="#dcc690"/>'
    s+=sf(-40,30,60,26,'#7a5a34',.55,2)+sf(50,-30,30,22,'#f4e8bc',.7,1)+sf(30,34,40,20,'#6a7a3a',.45,2)
    s+='<path d="M-52 -30H50M-52 -26H50" stroke="#8a2a1c" stroke-width="2" opacity=".8"/><text x="-4" y="-7" font-family="Georgia,DejaVu Serif,serif" font-weight="700" font-size="17" text-anchor="middle" fill="#5a1614" letter-spacing="1.2">SOLO</text><text x="-2" y="13" font-family="Georgia,DejaVu Serif,serif" font-weight="700" font-size="19" text-anchor="middle" fill="#5a1614" letter-spacing=".6">ANDATA</text>'
    s+=f'<circle cx="36" cy="-12" r="6.5" fill="#2a0c1e"/><path d="M30 -9a6.5 6.5 0 0 0 11 2" stroke="#f8ecc4" stroke-width="1.6" fill="none"/>'+brush([(-50,-36),(-30,8),(-34,38)],2.4,.3,.4,'#6a4a2c',.7)+brush([(10,-40),(16,-10),(8,20)],2,.3,.4,'#6a4a2c',.55)+hatch([(56,-20),(58,36)],[(38,-14),(40,34)],9,2.4,.05,op=.6)
    return s+'</g>'
def lenticchie(P_,seme,dove=None):   # lenticchia d'acqua: foglioline piatte a due o tre, sparse, incollate dall'umido
    R=random.Random(seme);s='';F=[]
    for x,y,n,sp in P_:
        k=0
        for _ in range(400):
            a,b=x+R.gauss(0,sp),y+R.gauss(0,sp*.6)
            if k<n and dove[int(min(N-1,max(0,b))),int(min(N-1,max(0,a)))]>.97 and all(math.hypot(a-u,b-v)>13 for u,v in F):F.append((a,b));k+=1
    for a,b in F:
        g=R.uniform(0,360);z=R.uniform(.62,1.05);q=R.choice((1,2,2,3));s+=f'<g transform="translate({a:.1f} {b:.1f}) rotate({g:.0f}) scale({z:.2f})"><ellipse cx="2.5" cy="3" rx="{5+q*2}" ry="6" fill="#0c0514" opacity=".45"/>'
        for h in range(q):
            an=h*(2.2 if q==3 else 3.0)+R.uniform(-.2,.2);d=0 if q==1 else 4.4;u,v=math.cos(an)*d,math.sin(an)*d;c=R.choice(('#7f9c30','#64862a','#94ad3c','#a89a3c'));rx,ry=R.uniform(4.6,5.8),R.uniform(3.6,4.6);t=f'rotate({math.degrees(an):.0f} {u:.1f} {v:.1f})';s+=f'<ellipse cx="{u:.1f}" cy="{v:.1f}" rx="{rx:.1f}" ry="{ry:.1f}" fill="{c}" stroke="{INK}" stroke-width="1.5" transform="{t}"/><path d="M{u-rx*.55:.1f} {v:.1f}H{u+rx*.6:.1f}" stroke="#d8e890" stroke-width="1" opacity=".7" transform="{t}"/><ellipse cx="{u-1.2:.1f}" cy="{v-1.4:.1f}" rx="1.7" ry="1" fill="#f0f8b8" opacity=".8"/>'
        s+='</g>'
    return s
fy=lambda P:[(x,750+(y-750)*1.15+36) for x,y in P];gy=lambda P,d=98:[(x,y+d) for x,y in P]
SPA=gy([(330,930),(240,926),(166,956),(108,1014),(76,1094),(60,1190),(56,1330),(1146,1330),(1142,1190),(1126,1096),(1090,1018),(1032,960),(952,928),(860,930)])
COL_S=fy([(330,790),(262,752),(212,770),(182,820),(178,894),(200,966),(250,1034),(326,1096),(420,1150),(500,1190),(560,1210),(560,1130),(470,1080),(390,1020),(340,940)])
COL_D=fy([(864,790),(932,746),(986,760),(1020,808),(1028,884),(1008,960),(960,1030),(886,1092),(796,1146),(716,1186),(650,1212),(630,1140),(720,1086),(806,1024),(856,940)])
def telaio(m,alto,pieghe,seme):
    H=gonfia(m,alto)
    for q in pieghe:solco(H,*q)
    return H+rm_(44,seme)*1.5+rm_(13,seme+1)*.8+rm_(4,seme+2)*.34
def cerata_p(seme,y0=1000):   # tela cerata: verde petrolio, alghe dove ristagna, screpolata sulle pieghe
    p=fondi(TEL,('#5c6a50','#26342e','#0c1016'),np.clip(rm_(38,seme+4)*.5+.2,0,.8));return fondi(p,('#c0c2a0','#7c8468','#2a3030'),np.clip(1.4*(np.abs(rm_(7,seme+5))<.07)*np.clip(rm_(30,seme+6),0,1),0,.45))
def cerata():
    m=masc(cr(SPA[:6],False)+SPA[6:8]+cr(SPA[8:],False));pg=[([(236,960),(206,1040),(196,1120),(200,1200)],15,20,12),([(960,962),(1000,1050),(1016,1130),(1012,1200)],15,20,-12),([(160,1000),(220,1040),(280,1090)],12,14,9),([(1050,1010),(980,1060),(900,1110)],12,14,-9),([(330,1090),(380,1150),(400,1210)],12,12,8),([(880,1090),(840,1150),(826,1210)],12,12,-8),([(1086,1060),(1050,1120),(1046,1200)],10,12,-7),([(470,1140),(520,1180),(540,1220)],10,9,6)];pg=[(gy(P),*q) for P,*q in pg]
    s=stoffa(telaio(m,104,pg,61),m,cerata_p(61),62,8,(9,15,10,.6),1.0,base=.35,bagno=.34,luc=24,viola=.45,scuro=.10*sm(1100,1300,YY))
    s+=''.join(brush(P,w,.3,.5) for (P,*_),w in zip(pg,(9,9,6,6,6,6,5,5)))+hatch(gy([(1100,1060),(1128,1220)]),gy([(1056,1080),(1066,1220)]),18,4.6,.05,lo=.4,hi=.95);return s
def colletto():
    s=''
    for Q,sd,pg in((COL_S,71,[([(300,800),(262,880),(286,968)],10,12,8),([(214,800),(222,900),(262,990)],8,8,6),([(300,1030),(390,1092),(480,1140)],9,10,8)]),(COL_D,81,[([(900,800),(940,870),(920,960)],10,12,-8),([(996,800),(990,890),(950,984)],8,8,-6),([(906,1030),(820,1088),(740,1136)],9,10,-8)])):
        pg=[(fy(P),*q) for P,*q in pg];m=masc(cr(Q,True,10));H=telaio(m,40,pg,sd);k=sfoca(m,9);cu=np.exp(-((k-.80)/.035)**2)*m;H-=5*cu;s+=stoffa(H,m,cerata_p(sd),sd+1,8,(10,16,11,.7),1.25,base=.37,bagno=.34,luc=24,viola=.4)
        # cucitura: punti lunghi, qualcuno saltato
        C=np.array(cr(Q[:11],False,24));u=np.r_[0,np.cumsum(np.hypot(*np.diff(C,axis=0).T))];n=int(u[-1]/21);q=np.linspace(0,u[-1],n);C=np.stack([np.interp(q,u,C[:,k]) for k in(0,1)],1);T_=np.gradient(C,axis=0);T_/=np.hypot(*T_.T)[:,None];W=np.stack([-T_[:,1],T_[:,0]],1)*17;e=C[n//2]+W[n//2];W=W if m[int(e[1]),int(e[0])]>.5 else -W;C=C+W;R=random.Random(sd)   # l'orlo di fuori
        for i in range(2,n-2):
            if R.random()>.10:a,b_=C[i]-T_[i]*6.5,C[i]+T_[i]*6.5;s+=brush([(a[0]+1.5,a[1]+2),(b_[0]+1.5,b_[1]+2)],4,.2,.2,INK,.7)+brush([tuple(a),tuple(b_)],2.8,.2,.2,'#d8c08a')
        s+=''.join(brush(P,5.5,.35,.5) for P,*_ in pg)
    return s
def goccioline(R,box,n,dentro):   # acqua sulla cerata
    s=''
    for _ in range(n):
        x,y=R.uniform(box[0],box[2]),R.uniform(box[1],box[3]);r=R.choice((2,2.6,3.4,4.6,6))
        if dentro[int(min(N-1,y)),int(x)]<.9:continue
        s+=f'<ellipse cx="{x+1.4:.1f}" cy="{y+2:.1f}" rx="{r*1.05:.1f}" ry="{r*1.2:.1f}" fill="#04080e" opacity=".55"/><ellipse cx="{x:.1f}" cy="{y:.1f}" rx="{r*.9:.1f}" ry="{r*1.08:.1f}" fill="#7fa8a0" opacity=".55"/><path d="M{x-r*.5:.1f} {y+r*.45:.1f}Q{x:.1f} {y+r*1.05:.1f} {x+r*.55:.1f} {y+r*.35:.1f}" stroke="#ffc070" stroke-width="{max(1,r*.3):.1f}" fill="none" opacity=".8"/><circle cx="{x-r*.3:.1f}" cy="{y-r*.4:.1f}" r="{max(.8,r*.26):.1f}" fill="#fff"/>'
    return s
def giu_(s,x,y):return f'<g transform="translate({x} {y})">{s}</g>'
def bottoni():return giu_(bottone_(),0,194)
def bottone_():   # ogni bottone e' il pagamento di qualcuno: una moneta, un dente
    m=np.clip(27-np.hypot(XX-606,YY-1112)+.5,0,1);d=np.hypot(XX-606,YY-1112)/27;a=np.arctan2(YY-1112,XX-606);H=np.sqrt(np.clip(1.05-d**4,0,2))*8-3*np.exp(-((d-.80)/.05)**2)+2*np.exp(-((d-.9)/.05)**2)*np.cos(a*22)
    for x,y,rx,ry,h in((606,1106,11,11,5),(606,1119,6,5,4),(601,1106,3,3.4,-6),(611,1106,3,3.4,-6),(606,1112,1.8,2.4,-4)):bozza(H,x,y,rx,ry,h)
    H-=9*np.exp(-(((XX-606)/4)**2+((YY-1092)/4)**2)**2);p=fondi(OTT,('#8fb09a','#4a6a5c','#1a2024'),np.clip(rm_(6,91)*.4-.1,0,.8));s=ombra(m,5,8,5,.8)+contorno(m,6,91)+immagine(luci(H,p,base=.42,forza=.62,cavo=.06,bagno=.6,luc=26,seme=91),m,1)+brush([(606,1093),(600,1084),(590,1082)],5,.1,.3)+brush([(606,1093),(600,1084),(590,1082)],2.6,.1,.3,'#d8c08a')
    return s
def asta_x(y):return 128+(y-150)*.062
def pertica():
    P=[(asta_x(150),150),(asta_x(480)-4,480),(asta_x(800)+3,800),(asta_x(1240),1240),(asta_x(1400),1400)];H,m,t,u=tubo_h(P,lambda t:35+5*t,.72,30);v=u*15+rm_(20,601)*2.2;H=np.where(m>0,H-1.5*np.abs(np.sin(v*1.5+rm_(60,602)*2))-1.0*np.abs(np.sin(v*3.7)),0);R=random.Random(3);T_=[]
    for y0 in(318,398,478,560,640,722,804,886):   # una tacca a viaggio, a mazzi di cinque
        for k in range(R.choice((4,4,3,4)) if y0<880 else 2):y=y0+k*12+R.uniform(-1.5,1.5);T_.append(((asta_x(y)-13,y+R.uniform(-3,2)),(asta_x(y)+11,y+R.uniform(-3,3)),3.4))
        if y0<880:T_.append(((asta_x(y0)-15,y0+44),(asta_x(y0)+14,y0-8),3.4))
    for a,b,w in T_:solco(H,[a,((a[0]+b[0])/2,(a[1]+b[1])/2),b],w,7,0,.2,.3)
    kn=0
    for x,y in((asta_x(285)+4,285),(asta_x(604)-5,604),(asta_x(760)+6,764)):d=np.hypot((XX-x)/9,(YY-y)/15);H+=3*np.exp(-d**2)-2.4*np.exp(-((d-1)/.2)**2);kn=kn+np.exp(-d**2)
    p=fondi(LEG,('#8a7a62','#4a3a36','#1a1018'),np.clip(rm_(26,603)*.5+.15,0,.8));p=fondi(p,('#8a5a38','#4a2a20','#1c0c14'),np.clip(kn,0,.8));p=fondi(p,MUF,np.clip(sm(930,1290,YY)*.9+rm_(14,604)*.35-.2,0,.85))
    s=stoffa(H,m,p,63,7,(8,8,8,.6),1.1,base=.38,bagno=.25,luc=18,cavo=.06)
    s+=''.join(brush([a,b],3.8,.15,.4,'#3a0c14',.9)+brush([(a[0]+1,a[1]+2.6),(b[0]+1,b[1]+2.6)],1.6,.2,.4,'#f0d8a8',.6) for a,b,_ in T_)
    # puntale di ferro col gancio: la lanterna stava qui
    G=[(asta_x(196),204),(asta_x(150)-1,150),(118,104),(98,70),(66,62),(42,82),(40,112),(56,130)];h,mg,t,u=tubo_h(G,lambda t:25-15*t**1.1,.9);gh=masc([(asta_x(140)-22,140),(asta_x(140)+22,142),(asta_x(226)+23,226),(asta_x(226)-23,224)]);u2=np.clip((XX-asta_x(YY))/23,-1,1);h2=np.sqrt(np.clip(1-u2*u2,0,1))*20+3*np.exp(-((YY-150)/5)**2)+3*np.exp(-((YY-216)/5)**2);ma=np.maximum(mg,gh);h=np.where(ma>.02,somma(np.where(mg>0,h+7,-1e3),np.where(gh>.02,h2,-1e3),6),0)+rm_(4,611)*.7+rm_(10,612)*.9
    p=fondi(FER,RUG_,np.clip(rm_(9,613)*.5+.45,0,1));s+=stoffa(h,ma,p,64,7,(6,9,6,.6),0,base=.36,bagno=.55,luc=24,cavo=.06)
    for y in(176,):s+=f'<circle cx="{asta_x(y)+2:.1f}" cy="{y}" r="6.5" fill="{INK}"/><circle cx="{asta_x(y)+1:.1f}" cy="{y-1}" r="4.6" fill="#8a6a5c"/><circle cx="{asta_x(y)-.4:.1f}" cy="{y-2.4}" r="1.6" fill="#f0dcc4"/>'
    def maglia_c(x,y,rx,ry,g,a0=0,a1=360,sd=1):
        c,s_=math.cos(math.radians(g)),math.sin(math.radians(g));P_=[(x+rx*math.cos(math.radians(q))*c-ry*math.sin(math.radians(q))*s_,y+rx*math.cos(math.radians(q))*s_+ry*math.sin(math.radians(q))*c) for q in np.linspace(a0,a1,14)];h,m_,t,u=tubo_h(P_,lambda t:6.6,1.);return stoffa(h,m_,fondi(FER,RUG_,np.clip(rm_(5,620+sd)*.5+.4,0,1)),620+sd,5,(4,6,4,.5),0,base=.38,bagno=.6,luc=24)
    s+=maglia_c(46,126,8,15,8,sd=1)+maglia_c(47,150,5,15,-6,sd=2)+maglia_c(45,175,8,15,6,sd=3)+maglia_c(48,199,8,15,-16,20,262,sd=4);return s
def nodi_m(t,b,c):return b*(1-.10*t)*(.80+.24*math.exp(-((t-.10)/.10)**2)+.24*math.exp(-((t-.50)/.10)**2)+.10*math.exp(-((t-.80)/.08)**2))
def pugno():return giu_(pugno_(),6,92)
def pugno_():   # la mano che stringe la pertica: ossa, nocche, membrana tra le dita, unghie spezzate
    D_=[([(84,1000),(116,978),(166,968),(216,976),(246,998),(240,1016)],46),([(78,1042),(112,1022),(168,1012),(222,1018),(254,1040),(248,1058)],47),([(80,1086),(114,1068),(170,1058),(220,1064),(248,1084),(242,1100)],44),([(88,1126),(118,1112),(168,1104),(210,1108),(234,1126),(228,1138)],38)]
    dor=masc(cr([(70,1000),(88,972),(112,964),(128,1000),(130,1060),(132,1110),(130,1150),(134,1220),(50,1220),(54,1150),(52,1090),(58,1040)],True));H=np.full((N,N),-1e3,np.float32);M=np.zeros((N,N),np.float32);G=gonfia(dor,36,600)
    for (P_,w),x0 in zip(D_,(82,90,98,106)):x,y=P_[1];solco(G,[(x0,1150),((x0+x)/2-7,(1150+y)/2),(x-8,y+2)],6.5,-11,0,.25,.1);bozza(G,x-6,y+2,16,13,11)   # tendini e nocche
    for P_ in([(84,1150),(80,1090),(92,1034)],[(98,1146),(98,1100),(100,1072)],[(74,1140),(66,1090),(80,1030)]):solco(G,P_,6,7,0,.3,.3)
    for P_ in([(64,1132),(76,1100),(70,1068),(84,1040)],[(76,1100),(94,1086),(98,1060)]):solco(G,P_,3.4,-4.5,0,.2,.3)   # vene
    solco(G,[(54,1160),(90,1168),(130,1158)],5,8,5,.2,.2)
    H=np.where(dor>.02,G,H);M=np.maximum(M,dor)
    hp,mp,tp,up=tubo_h([(96,984),(116,936),(146,900),(172,866),(184,842)],lambda t:44*(1-.16*t)*(.86+.18*math.exp(-((t-.48)/.12)**2)+.10*math.exp(-((t-.86)/.1)**2)),.9);H=np.where(mp>0,somma(H,hp+4,10),H);M=np.maximum(M,mp)
    web=masc(cr([(84,990),(146,984),(152,1010),(146,1030),(156,1052),(148,1074),(154,1096),(140,1122),(88,1130)],True));Hw=gonfia(web,14,300)+6;H=np.where(web>.02,somma(H,Hw,6),H);M=np.maximum(M,web);dd=[]
    for i,(P_,w) in enumerate(D_):
        h,m,t,u=tubo_h(P_,lambda t,w=w:nodi_m(t,w,0),.88);h=np.where(m>0,h+(14-2*i)*sm(0,.25,t)-22*sm(.86,1,t),-1e3);sop=np.where(m>0,np.maximum(h,-20),-1e3);H=np.where(m>0,np.where(t<.22,somma(H,sop,10),np.maximum(H,sop)),H);M=np.maximum(M,m);dd.append((m,t,u))
        for t0,k in((.44,3),(.50,4),(.56,3)):   # grinze sulla nocca
            Q=cr(P_,False,20);x,y=at(Q,t0);x1,y1=at(Q,t0+.02);g=math.atan2(y1-y,x1-x)+math.pi/2;l=w*.30;solco(H,[(x-math.cos(g)*l,y-math.sin(g)*l),(x+3,y),(x+math.cos(g)*l,y+math.sin(g)*l)],2.6,k,0,.4,.4)
    H=np.where(M>.02,np.maximum(H,-4),0);w_=np.exp(-((XX-122)/22)**2)*sm(975,1000,YY)*sm(1140,1112,YY)*(M>.9);H=H*(1-w_)+sfoca(H,8)*w_;H0=H.copy();g1,i1=squame(8,707,1,1,.5);H=H+(sfoca(g1,1)-1)*1.5*(.4+.8*i1)+rm_(3,705)*.3+rm_(9,706)*1.0;V=np.zeros((N,N),np.float32);R=random.Random(5);L=[]
    for _ in range(260):
        x,y=R.uniform(46,240),R.uniform(860,1180);r=R.choice((2,2.6,3.4,4.4,6))
        if M[int(y),int(x)]>.95 and all((x-a)**2+(y-c)**2>(r+d+3)**2 for a,c,d in L) and len(L)<46:L.append((x,y,r));d=np.hypot(XX-x,YY-y)/r;H=H+np.clip(1-d*d,0,1)**.62*r*.8-np.exp(-((d-1.16)/.22)**2)*r*.2;V=np.maximum(V,np.clip(1.15-d,0,1)*min(1,r/6))
    H=riempi(H,M);p=fondi(PE_,SC,np.clip(sm(.2,.8,rm_(20,711)+.4*rm_(8,712))*.8,0,1));noc=sum(np.exp(-(((XX-at(cr(P_,False,20),.5)[0])/20)**2+((YY-at(cr(P_,False,20),.5)[1])/15)**2)) for P_,_ in D_);p=fondi(p,('#e0a888','#96584a','#341628'),np.clip(noc*.36,0,.5));tra=web*sm(122,136,XX)*(1-np.max([m for m,t,_ in dd],0));p=fondi(p,('#d08a78','#7a3a3e','#2a1020'),np.clip(sfoca(tra,3)*.5,0,.5));p=fondi(p,LI,np.clip(.5*qq(70,1090,26,60)+.35*qq(110,1130,30,40),0,.6));p=fondi(p,VR,np.clip(V,0,.8))
    cav=np.clip(sfoca(riempi(H0,M),6)-riempi(H0,M),0,30);s=stoffa(H,M,p,65,7,(8,14,9,.7),1.1,base=.39,bagno=.4,luc=32,cavo=.045,viola=.3,scuro=cav*.014)
    # china tra un dito e l'altro
    for i,(m,t,u) in enumerate(dd):s+=tinta_(INK,np.clip((sfoca(m,1.4)-.12)*4,0,1)*(1-np.clip(m*2,0,1))*sm(.16,.34,t if i<0 else sfoca(np.where(m>0,t,0),3)/np.maximum(sfoca(m,3),.05))*sfoca(M,1))
    for P_,w in D_:
        Q=cr(P_,False,20)
        for t0,l in((.45,.24),(.50,.32),(.55,.25)):x,y=at(Q,t0);x1,y1=at(Q,t0+.02);g=math.atan2(y1-y,x1-x)+math.pi/2;l=w*l;s+=brush([(x-math.cos(g)*l,y-math.sin(g)*l),(x+3,y),(x+math.cos(g)*l,y+math.sin(g)*l)],2.6,.4,.4,op=.85)
    # unghie: corno scuro, righe, terra sotto
    for (P_,w),(u0,g,l_) in zip(D_+[([(116,936),(146,900),(172,866),(184,842)],36)],((.80,14,24),(.80,14,25),(.80,12,23),(.80,14,20),(.86,-58,23))):
        x,y=at(cr(P_,False,20),u0);x1,y1=at(cr(P_,False,20),u0+.03);a=math.atan2(y1-y,x1-x);L_=lambda q:[(x+c*l_*math.cos(a)-d*w*.36*math.sin(a),y+c*l_*math.sin(a)+d*w*.36*math.cos(a)) for c,d in q];Q=cr(L_([(-.55,-.55),(-.70,0),(-.55,.6),(.1,.86),(.62,.74),(.74,.30),(.60,.10),(.80,-.25),(.60,-.72),(.1,-.86)]),True,6);m=masc(Q);h=gonfia(m,8,200,3)
        s+=tinta_('#3a0e18',np.clip((sfoca(m,3)-.10)*2.4,0,.85)*(1-m))+tinta_(INK,np.clip((sfoca(m,1.6)-.2)*4,0,1)*(1-m))+immagine(scalda(luci(h+np.sin(((XX-x)*-math.sin(a)+(YY-y)*math.cos(a))*1.6)*.35,fondi(('#cbb880','#6c5230','#22121a'),('#5a4428','#2c1a1c','#12080e'),np.clip(sm(.15,.75,((XX-x)*math.cos(a)+(YY-y)*math.sin(a))/l_)*.75+.35*rm_(5,731),0,.9)),base=.40,forza=.6,bagno=.7,luc=26,seme=9),h,m,.9),m,1)+brush(L_([(-.45,-.45),(-.56,0),(-.45,.5)]),2,.3,.3,'#fff0c0',.6)
    return s
def polsino():return giu_(polsino_(),6,92)
def polsino_():   # la manica rimboccata: il polso ci entra
    or2=[(16,1158),(24,1156),(40,1165),(66,1173),(96,1176),(128,1172),(150,1164),(164,1155),(172,1158)]
    m=masc(cr(or2,False)+cr([(172,1158),(181,1184),(186,1230),(190,1300)],False)+cr([(6,1300),(8,1230),(9,1186),(16,1158)],False));H=telaio(m,44,[([(16,1196),(60,1214),(100,1217),(140,1212),(180,1198)],8,15,9),([(60,1220),(70,1250),(66,1280)],9,9,6)],95);H+=6*np.exp(-((YY-np.interp(XX,*zip(*cr(or2,False)))-7)/5)**2)
    return ombra(m,2,0,9,.8)+stoffa(H,m,cerata_p(95),96,8,(9,14,9,.65),.8,base=.38,bagno=.34,luc=24)+brush([(14,1194),(60,1212),(100,1215),(140,1210),(180,1196)],6,.2,.3)
def cose():
    ms=masc(cr(SPA[:6],False)+SPA[6:8]+cr(SPA[8:],False));return goccioline(random.Random(15),(190,1050,1130,1340),120,ms)+lenticchie(((1016,1084,9,24),(1074,1146,6,18),(980,1210,6,22),(300,1200,5,18)),16,sfoca(ms,8))
def sopra():return lenticchie(((366,190,10,30),(478,232,4,22),(560,100,5,34),(330,256,4,16),(640,262,3,26),(872,236,4,18)),17,sfoca(np.maximum(masc(cr(CUP,True)),np.clip((YY-bt()+80)*(bt()-YY),0,1)*(XX>286)*(XX<910)),7))
PEZZI=[cerata,cose,collo,colletto,bottoni,testa_r,cupola,biglietto,risvolto,sopra,pertica,pugno,polsino]
def fai(k):random.seed(616+k);_n[0]=600000+k*1000;return PEZZI[k]()
if __name__=='__main__':
    from multiprocessing import Pool
    F=[int(q) for q in sys.argv[1:]]   # solo alcuni pezzi: python3 remo.py 8 10
    with Pool(4) as p:r=p.map(fai,F or range(len(PEZZI)),1)
    S=1200/N;scrivi('remo',f'<g transform="translate({600-600*S:.1f} 0) scale({S:.4f})">'+''.join(r)+'</g>')
