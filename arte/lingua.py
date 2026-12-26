# BOZZA SOSPESA il 26-12-2026: si riprende quando tutti i mondi saranno finiti. Non e' nel gioco ne' in tutto.sh; per provarla aggiungere "pianta-lingua" ai prefissi di lotto.py
# Lingua di Suocera, pianta della Tana. Tema: nomi veri di piante presi alla lettera. La pianta vera (sansevieria) ha foglie dritte a spada, a fasce scure, con l'orlo giallo:
# qui le foglie sono lingue, e vengono tutte dalla stessa bocca. Il vaso ha le labbra. Da dentro la lingua piu' alta preme una faccia di vecchia: e' lei che ha qualcosa da dire
import sys
from orecchio import *
from semi import agg
from resina import _n
COL=('#ffc0a4','#d8584e','#4e1230');COS=('#f08a80','#a02c48','#2e0826');LIM=('#f4f49a','#a8b83c','#3a3e18');FAS=('#7e8a4c','#38402e','#120c1c');VIN=('#c84a70','#6c1238','#1e0418');PEE=('#d8b0a0','#8a5668','#260e2a')
AVG=('#f6e8bc','#b8985c','#3a2018');TAR=('#b08048','#603822','#1e0c12')
# ═══ LE LINGUE: percorso dalla gola alla punta, larghezze, quanto girano su se stesse
LG=dict(
 sx=([(556,868),(524,730),(470,580),(404,440),(352,316),(334,206),(366,122)],[78,116,146,152,138,100,16],11,.9),
 dx=([(650,868),(700,730),(748,590),(796,450),(842,330),(900,238),(966,196)],[78,116,142,146,130,96,16],12,-.8),
 re=([(602,868),(598,720),(592,580),(598,430),(612,290),(620,180),(596,84)],[136,206,262,288,264,190,24],13,.0),
 gs=([(520,872),(458,790),(376,712),(284,656),(194,648),(134,706),(122,792)],[74,104,122,124,112,84,16],14,1.),
 gd=([(690,872),(752,796),(830,724),(918,676),(1004,682),(1060,740),(1078,812)],[74,104,120,120,106,80,40],15,-1.),
 pi=([(628,884),(664,806),(708,752),(742,700),(738,644)],[52,72,78,64,12],16,.7))
def lingua(P,W,seme,gira,biforca=0):
    A=Riga(P,W,.62,16);h,m,t,u=A.h();n1,n2,n3=rm_(40,seme*20),rm_(12,seme*20+1),rm_(4,seme*20+2);wl=np.interp(t,A.ti,A.Wi)/2
    if biforca:   # la punta si apre in due
        for sg in(-1,1):
            e,d=A.p(.93),A.dir(.93);b=[A.p(.86,sg*.35),(e[0]+d[0]*30-d[1]*sg*20,e[1]+d[1]*30+d[0]*sg*20),(e[0]+d[0]*74-d[1]*sg*52,e[1]+d[1]*74+d[0]*sg*52),(e[0]+d[0]*96-d[1]*sg*96,e[1]+d[1]*96+d[0]*sg*96)];B=Riga(b,[40,40,28,6],.7);h2,m2,_t,_u=B.h();h=np.where(np.maximum(m,m2)>.3,somma(np.where(m>.3,h,-1e3),np.where(m2>.3,h2,-1e3),12),-1e3);w_=(m2>m)&(m2>.3);t=np.where(w_,.97+.03*_t,t);u=np.where(w_,_u*.8,u);m=np.maximum(m,m2);wl=np.where(w_,20,wl)
        q=masc(cr([A.p(.90,0),A.p(.96,.55),A.p(1.,1.6),A.p(1.,-1.6),A.p(.96,-.55)],True))*0
    m=netta(m,2.2);s_=t*A.L;gc=gira*.30*np.sin(t*4.6+seme);c=np.clip(1-u*u,0,1)   # gc: dove passa il solco in mezzo, che si sposta perche' la lingua gira
    H=h-15*np.exp(-((u-gc)/.085)**2)*sm(0,.10,t)*sm(1.,.86,t)*np.clip(wl/60,.3,1)+9*np.exp(-((np.abs(u)-.80)/.13)**2)*np.clip(wl/60,.3,1)
    b,i=squame(8.5,seme*20+3,1.,1.,.05);pa=sm(.0,.55,b)*sm(1.,.55,np.abs(u));b2,i2=squame(27,seme*20+4,1.,1.,.1);fu=(i2>.72)*sm(.42,.62,b2)*sm(.95,.6,np.abs(u))   # papille fini, e ogni tanto una grossa
    ta=np.exp(-(np.abs(np.sin(s_/21+(u-gc)**2*2.2*np.sign(u-gc)+n1*1.3+seme))/.10)**2)*sm(.05,.35,np.abs(u-gc))*sm(.92,.6,np.abs(u))*sm(-.1,.9,n1+.5*n2)   # tagli storti che partono dal solco
    H=H+pa*2.6+fu*4.2-4.5*ta+n2*2.2+n3*.5+2.2*np.sin(s_/15.+n1*2)*sm(.72,.98,np.abs(u))
    f_=np.sin(s_/16.5+1.5*np.sin(u*3.2+n1*2)+n1*2.4+.9*n2+seme*1.7);fa=np.clip(sm(-.05,.45,f_+.25*n2)*sm(.99,.70,np.abs(u)+.05*n2),0,1);zi=sm(.05,.35,np.abs(np.sin(s_/4.2+n2*2+u*5)))   # le fasce scure, sfrangiate come sulla foglia
    ll=.17+.10*gira*np.sin(t*4.6+seme)*np.sign(u);li=sm(1-ll-.05,1-ll+.05,np.abs(u)+.035*n2)
    p=fondi(COL,COS,np.clip(.42+.34*n1+.18*n2-.35*c*sm(.2,.8,t)+.5*np.exp(-((u-gc)/.12)**2),0,1));p=fondi(p,('#ffe0cc','#f08c74','#7a2038'),pa*.38*(1-fa));p=fondi(p,FAS,fa*(.62+.26*zi));p=fondi(p,('#ff8c84','#c02a44','#4a0820'),fu*.8);p=fondi(p,('#6a1030','#30041c','#0e020e'),np.clip(ta*.75+.55*np.exp(-((u-gc)/.045)**2)*sm(.97,.8,t),0,1));p=fondi(p,LIM,li*np.clip(.93-.2*n2,0,1));p=fondi(p,('#5a6028','#2a2e18','#0c0c10'),np.exp(-((np.abs(u)-(1-ll))/.028)**2)*.55)
    return dict(H=H,m=m,p=p,t=t,u=u,A=A,wl=wl,fa=fa,seme=seme)
# ═══ LA FACCIA: preme da dentro la lingua piu' alta. Una pelle sola con lei: stesse fasce, stessa luce
FC=(598,404);FG_=-3.;FZ=1.18
def F(x,y):a=math.radians(FG_);return FC[0]+FZ*(x*math.cos(a)-y*math.sin(a)),FC[1]+FZ*(x*math.sin(a)+y*math.cos(a))
Fp=lambda P:[F(*q) for q in P]
def faccia(q):
    H=q['H'].copy();p=q['p'];a=math.radians(FG_);X=((XX-FC[0])*math.cos(a)+(YY-FC[1])*math.sin(a))/FZ;Y=(-(XX-FC[0])*math.sin(a)+(YY-FC[1])*math.cos(a))/FZ;n1,n2,n3=rm_(30,1501),rm_(9,1502),rm_(3.5,1503)
    G_=lambda x,y,rx,ry,h,rot=0,e=2.:bozza(H,*F(x,y),rx*FZ,ry*FZ,h*FZ,rot+FG_,e);S_=lambda P,w,h,*k:solco(H,Fp(P),w*FZ,h*FZ,*k)
    ov=np.hypot(X/98,(Y-4)/150);den=sm(1.12,.72,ov);H=H*(1-.55*den)+(np.sqrt(np.clip(1-(X/128)**2,0,1))*52+14)*.55*den   # dentro l'ovale la lingua si spiana e poi la faccia la solleva
    H+=34*FZ*np.exp(-np.clip(ov,0,3)**4.2)
    G_(0,-112,74,34,12);G_(-42,-70,40,12,15,9);G_(46,-80,40,12,17,-12);G_(0,-74,15,16,-5)
    G_(-43,-40,33,20,-17);G_(45,-44,33,20,-17)
    G_(-66,2,28,19,16,-18);G_(68,0,28,19,16,18);G_(-64,54,24,36,-15,8);G_(66,54,24,36,-15,-8)
    for P,w,h in(([(0,-78),(-1,-48),(4,-18),(5,18)],12,-24),([(3,-22),(6,2)],11,-9)):S_(P,w,h,0,.25,.35)   # il naso: lungo, con la gobba
    G_(6,28,15,14,25);G_(-10,30,10,9,12);G_(22,30,10,9,12)
    for P in([(-7,40),(-13,38),(-18,33)],[(16,41),(22,39),(28,34)]):S_(P,4.2,17,0,.3,.3)
    for P,w,h,l in(([(-20,20),(-34,38),(-44,62),(-44,88)],6,13,7),([(32,20),(45,38),(54,62),(53,88)],6,13,-7),([(-32,78),(-37,94),(-34,112)],4.4,8,4),([(38,80),(43,96),(40,112)],4.4,8,-4)):S_(P,w,h,l,.25,.4)
    for P,w,h in(([(-7,-88),(-9,-72),(-6,-56)],3.6,11),([(8,-90),(10,-74),(8,-58)],3.6,11),([(-60,-112),(-26,-106),(8,-112),(52,-122)],3.8,7),([(-54,-128),(-16,-123),(20,-129),(48,-136)],3.6,6),([(-46,-97),(-22,-92),(-2,-97)],3.2,5)):S_(P,w,h,0,.3,.3)
    G_(4,106,28,20,19);G_(4,84,24,7,-9)
    # le labbra: strette, giu' agli angoli, con le grinze di chi le stringe da una vita
    lab=[(-31,74),(-16,66),(-4,64),(4,66),(12,63),(24,65),(39,73)];S_([(x,y-6) for x,y in lab],6,-9,0,.25,.25);S_([(x*.8+.8,y+7) for x,y in lab],7,-11,0,.3,.3);S_(lab,3.2,15,0,.15,.15);LB=np.zeros((N,N),np.float32)
    for o,w in((-5,6.5),(6.5,7.5)):s,d,t,_=lin(Fp([(x*(1 if o<0 else .86)+(0 if o<0 else .6),y+o) for x,y in lab]),w*FZ*3);LB[s]=np.maximum(LB[s],np.clip((w*FZ*punta(t,.35,.35)-d)*.6+.5,0,1))
    for x in range(-26,38,7):S_([(x*1.02,50+abs(x-4)*.12),(x,60+abs(x-4)*.12)],1.7,5,0,.3,.3);S_([(x*.95,74+abs(x-4)*.1),(x*.96,84)],1.6,4.4,0,.3,.3)
    G_(-70,-26,16,6,0)
    for sg,x0 in((-1,-74),(1,78)):   # zampe di gallina
        for g in(-.45,-.1,.28):S_([(x0,-40+g*8),(x0+sg*14,-40+g*30)],2.4,5,0,.2,.6)
    # gli occhi: pesanti, mezzi chiusi, guardano te
    AP=np.zeros((N,N),np.float32);EL=[];hp=H.copy()
    for (cx,cy),su,giu,look in(((-43,-38),[(-25,3),(-12,-8),(3,-10),(17,-6),(26,4)],[(26,4),(13,10),(-2,11),(-15,8),(-25,3)],(5,2)),((46,-42),[(-26,4),(-15,-9),(0,-13),(15,-10),(26,1)],[(26,1),(14,9),(0,11),(-14,9),(-26,4)],(2,1))):
        su_,gi_=Fp([(cx+x,cy+y) for x,y in su]),Fp([(cx+x,cy+y) for x,y in giu]);E=masc(cr(su_,False,10)+cr(gi_,False,10));ex,ey=F(cx,cy)
        for o,w_,h_ in((0,5,-11),(9,4,9),(16,3.4,5)):k=np.zeros((N,N),np.float32);solco(k,[(x,y-3-o*FZ) for x,y in su_],w_*FZ,h_*FZ,0,.2,.2);H+=k*(1-E)
        for o,w_,h_ in((0,4.4,-8),(8,3.6,7),(16,3.4,6),(24,3,4)):k=np.zeros((N,N),np.float32);solco(k,[(x+o*.12,y+3+o*FZ) for x,y in gi_[::-1]],w_*FZ,h_*FZ,0,.2,.2);H+=k*(1-E)
        sf_=np.sqrt(np.clip(1-((XX-ex)/(36*FZ))**2-((YY-ey)/(30*FZ))**2,0,1));z=float(sfoca(hp,10)[int(ey),int(ex)]);H=np.where(E>.4,z-12+sf_*24,H);AP=np.maximum(AP,E);EL.append((su_,gi_,F(cx+look[0],cy+look[1]),E))
    H=H+n2*1.5+n3*.6
    # colori: le fasce passano sopra la faccia; palpebre viola, labbra col rossetto della bocca grande
    p=fondi(p,fondi(COL,PEE,np.clip(.45+.3*n1,0,1)),den*.50);pl=np.clip(sum(np.exp(-(((X-x)/36)**2+((Y-y)/19)**2)**1.6) for x,y in((-43,-42),(46,-47))),0,1);p=fondi(p,('#b07aa0','#5c2c5c','#1a0826'),pl*.72);p=fondi(p,('#ff9c80','#c43c40','#4a0c28'),np.clip(np.exp(-(((X-6)/17)**2+((Y-28)/15)**2))*.55+.35*(np.exp(-(((X+66)/24)**2+((Y-4)/16)**2))+np.exp(-(((X-68)/24)**2+((Y-2)/16)**2))),0,1))
    p=fondi(p,VIN,np.clip(LB*(.95-.25*n2),0,1));bo=np.zeros((N,N),np.float32);s,d,t,_=lin(Fp(lab),12);bo[s]=np.exp(-(d/2.4)**2)*punta(t,.12,.12);p=fondi(p,('#24040f','#12020a','#060106'),bo*.95)
    for P in([(-7,40),(-13,38),(-18,33)],[(16,41),(22,39),(28,34)]):k=np.zeros((N,N),np.float32);s,d,t,_=lin(Fp(P),14);k[s]=np.exp(-(d/4.4)**2)*punta(t,.3,.3);p=fondi(p,('#30081a','#16040e','#080208'),k*.92)
    nm=np.exp(-(((X-50)/6.4)**2+((Y-94)/6)**2)**1.4);H=H+9*nm;p=fondi(p,('#a05a48','#54241e','#1c0a10'),np.clip(nm*1.2,0,1))   # il neo
    # i bulbi
    for su_,gi_,(ix,iy),E in EL:
        r=12.5*FZ;k=np.hypot(XX-ix,YY-iy)/r;an=np.arctan2(YY-iy,XX-ix);fi=.5+.5*np.sin(an*19+n2*1.5);b=fondi(('#f6ecc8','#c4a886','#5a2c40'),('#f09080','#a83c48','#3a0c24'),np.clip(sm(.9,2.3,k)*.8+.25*n3,0,1));b=fondi(b,('#e6f08a','#8aa02c','#26300c'),sm(1.02,.90,k));b=fondi(b,('#fbffb0','#c6d84c','#5a6c14'),sm(1.,.8,k)*np.clip(1-np.abs(k-.55)/.25,0,1)*(.3+.7*fi));b=fondi(b,('#28340c','#121a08','#060804'),sm(.80,1.,k)*sm(1.12,1.,k)*.85);b=fondi(b,('#0a0610',)*3,sm(.40,.32,k));p=fondi(p,b,np.clip((E-.35)*3,0,1))
    q=dict(q);q.update(H=H,p=p,EL=EL,AP=AP,den=den,X=X,Y=Y);return q
def china_f(q):   # la china sulla faccia: ciglia, sopracciglia, peli del neo, ombre
    R=random.Random(77);s=''
    for (su,gi,(ix,iy),E),sg in zip(q['EL'],(-1,1)):
        s+=tinta_('#1a0616',np.clip(sfoca(np.roll(1-E,(9,1),(0,1)),4)*E*.85,0,.8))+brush([(x,y-1) for x,y in su],7,.18,.18,INK)+brush([(x,y+1) for x,y in gi],3.6,.3,.3,'#2a0a1c',.9)+f'<circle cx="{ix-4.5:.1f}" cy="{iy-4.5:.1f}" r="2.7" fill="#fffef0"/>'
        c=cr(su,False,8)
        for j in range(13):k=.10+.86*j/12;x,y=c[int(k*(len(c)-1))];o=(k-.5)*(1 if sg>0 else 1);l=R.uniform(6,12);s+=brush([(x,y-1),(x+o*l*.7,y-l*.55),(x+o*l*1.5,y-l*.95)],2.6,.02,.85,INK)
    for sg,pts in((-1,[(-14,-62),(-32,-72),(-54,-75),(-76,-66)]),(1,[(16,-70),(34,-85),(58,-90),(82,-78)])):   # peli sottili, radi, disegnati a matita e poi ricresciuti
        s+=brush(Fp(pts),5.5,.2,.8,'#4a1230',.55);A=cr(Fp(pts),False,12)
        for j in range(44):k=j/43;x,y=A[min(len(A)-1,int(k*(len(A)-1)))];g=math.radians(-58+50*k+R.uniform(-10,10));l=R.uniform(9,17)*(1-.35*k);s+=brush([(x,y+R.uniform(-2,5)),(x+sg*math.cos(g)*l*.55,y+math.sin(g)*l*.55),(x+sg*math.cos(g)*l,y+math.sin(g)*l+3)],2.5,.05,.8,R.choice((INK,INK,'#3a1020','#5a2434','#a89898')),.92)
    x,y=F(50,92)
    for dx,dy,l in((-2,-3,-20),(2,-2,-15),(0,2,-24)):s+=brush([(x+dx,y+dy),(x+dx+6,y+dy+l*.5),(x+dx+15+dx*3,y+dy+l*.72+4)],2.3,.02,.85,INK)
    return s
# ═══ LA BOCCA: sta seduta sull'orlo del vaso
LS=[(352,846),(392,800),(452,772),(520,752),(576,748),(604,762),(634,748),(692,752),(758,774),(814,804),(850,846)];LSW=[16,56,74,84,86,76,86,84,74,56,16]
LI=[(346,838),(388,884),(452,918),(526,938),(602,944),(678,938),(752,918),(814,884),(856,838)];LIW=[16,66,92,108,114,108,92,66,16]
def labbro_(P,W,seme,sg):   # carne grossa, rossetto vecchio che si spacca nelle grinze e sbava sulla pelle
    A=Riga(P,W,.80,16);h,m,t,u=A.h();m=netta(m,2.);n1,n2,n3=rm_(34,seme),rm_(10,seme+1),rm_(3.5,seme+2);s_=t*A.L;x=u*sg   # x: -1 verso i denti, 1 fuori
    gr=np.abs(np.sin(s_/10.5+n1*1.8+x*.5));g=np.exp(-(gr/.20)**2)*sm(-.95,-.3,x+.1*n2)*(.5+.5*sm(-.8,.8,rm_(22,seme+3)));g2=np.exp(-(np.abs(np.sin(s_/4.1+n2*2+x))/.22)**2)*.35;H=h-9*g*np.sqrt(np.clip(1-u*u,0,1))-2.4*g2+n1*2.4+n2*1.8+n3*.6
    pe=sm(.42,.74,x+.16*n2+.10*np.sin(s_/19+n1*2));p=fondi(VIN,('#e87a92','#a02a52','#3a0a28'),np.clip(.30+.4*n1+.2*n2,0,1));p=fondi(p,PEE,pe*.92);p=fondi(p,VIN,pe*np.clip(sm(.0,1.2,n2+.6*n1),0,1)*.35);cr_=sm(.4,1.5,n2+.5*n3)*sm(-.5,.4,x);p=fondi(p,('#c08a90','#7a4458','#260e26'),cr_*.55*(1-pe));p=fondi(p,('#4a0c28','#220414','#0a020a'),np.clip(g*.80+g2*.4,0,1));p=fondi(p,('#ff8a90','#b8304c','#4a0820'),sm(-.62,-.95,x)*.8)
    return H,m,p,A
def denti(L,seme,scuri=0.):   # denti lunghi, vecchi, con la gengiva ritirata: (x base, y base, x punta, y punta, larghezza, d'oro)
    s='';M=np.zeros((N,N),np.float32)
    for i,(x0,y0,x1,y1,w,oro) in enumerate(L):
        A=Riga([(x0,y0),((x0+x1)/2+(i%3-1)*1.5,(y0+y1)/2),(x1,y1)],[w*.74,w*1.02,w*.92],.55);h,m,t,u=A.h();n1,n2=rm_(16,seme+i*3),rm_(4,seme+i*3+1);c=np.clip(1-np.abs(u)**3.2,0,1);e=(t>.0)*np.clip((1.02-t-.03*np.sin(u*4+i)-.035*n2)*A.L*.5,0,1);m=np.clip(sfoca(m,1)*2-.5,0,1)*sm(0,.4,e);H=h*.5+w*.42*c**.5-12*sm(.72,1.02,t)+n2*.8+1.3*np.sin(u*5+n1)*c
        p=fondi(('#fff0a8','#dc9e2c','#5a2a0c') if oro else AVG,('#e8b040','#8a5418','#2a100c') if oro else TAR,np.clip(sm(.55,.0,t+.12*n1)*.95+.18*n1+.15*n2,0,1));cp=np.exp(-((u-.25*math.sin(i*2.3)-.12*np.sin(t*6+i))/.05)**2)*sm(.2,.5,t)*(0 if oro else 1);p=fondi(p,('#5a3020','#2a1410','#0e0608'),cp*.6)
        s+=pezzo(H,m,p,seme+i+400,4,(5,9,6,.7),q=2,fino=1.4,base=.42-scuri,forza=.60,bagno=1.4 if oro else .6,luc=30,viola=.15);M=np.maximum(M,m)
    return s,M
def pianta(solo=None):
    s='';V=np.zeros((N,N),np.float32);C=V.copy()
    def metti(a,m):
        nonlocal s,V;s+=sotto(m,V,9,15,11,.72)+a;V=np.maximum(V,m)
    H,m,p,_=labbro_(LS,LSW,1601,-1);gola=masc(cr([(388,838),(440,800),(520,784),(604,790),(690,784),(766,802),(818,838),(760,884),(680,900),(600,906),(520,900),(446,884)],True))
    metti(pezzo(H,m,p,1605,6,None,q=3,base=.36,forza=.64,bagno=1.1,luc=34,viola=.22),m);s+=tinta_('#1a030c',gola)+tinta_('#5a0c22',np.clip(sfoca(gola,14)*gola*.0+np.exp(-(((XX-600)/190)**2+((YY-800)/20)**2))*gola*.6,0,1));V=np.maximum(V,gola)
    d,k=denti([(452,812,446,768,30,0),(486,806,482,756,32,0),(716,806,722,758,32,0),(750,812,758,772,29,0)],1700,.10);metti(d,k)
    for n in('sx','dx','gs','gd','re','pi'):
        P,W,sd,gi=LG[n];q=lingua(P,W,sd,gi,n=='gd');q=faccia(q) if n=='re' else q;M=q['m']*np.clip(sm(906,880,YY),0,1);bui=np.clip(sm(740,862,YY),0,1)*(np.abs(XX-600)<250);pp=fondi(q['p'],('#5a0c26','#260414','#0a020a'),bui*.80);AP=q.get('AP')
        a=pezzo(q['H'],M,pp,1800+sd,6,None,q=2,fino=1.6,base=.40,forza=.62,bagno=1.25*(1-.75*(q['den'] if AP is not None else 0)),luc=36,viola=.24,cavo=.040)+(china_f(q) if AP is not None else '')
        metti(a,M);C=np.maximum(C,M)
    d,k=denti([(424,882,418,836,27,0),(454,896,450,840,30,0),(489,908,487,846,33,0),(526,916,527,856,33,1),(566,920,563,858,35,0),(642,920,646,862,34,0),(680,915,682,850,33,0),(716,906,721,846,31,0),(780,880,787,834,27,0)],1740);metti(d,k)
    H,m,p,A=labbro_(LI,LIW,1621,1);metti(pezzo(H,m,p,1625,7,None,q=3,base=.38,forza=.64,bagno=1.2,luc=34,viola=.20),m)
    return tinta_(INK,contorno_k(V,13,62))+s
if __name__=='__main__':random.seed(2020);_n[0]=700000;scrivi('pianta-lingua',pianta())
