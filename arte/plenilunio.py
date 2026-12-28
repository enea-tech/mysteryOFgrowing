# Il Ragionier Plenilunio (Luna Storta): il lupo mannaro salito sulla Luna per scappare dalla luna piena. Una testa sola, rimasta a meta': fronte e occhi sono ancora dell'impiegato, il resto e' lupo.
# La luna piena se l'e' presa in bocca, per non vederla piu'. Se la lascia, ricomincia tutto. E' lei la luce calda: parte dai denti e sale sul muso. python3 plenilunio.py [pezzi] -> strati/plenilunio.svg
import sys
from crateria import *
import ottavio,ilpalombaro as pb
from cosimo import scur,ga_
from palpebre import palp
from eclissi import ombra,posa,dentino
random.seed(51);Q.seed(23)
INC=-3.;PV=(600,930);_c,_s=math.cos(math.radians(INC)),math.sin(math.radians(INC))
gir=lambda P:[(PV[0]+(x-PV[0])*_c-(y-PV[1])*_s,PV[1]+(x-PV[0])*_s+(y-PV[1])*_c) for x,y in P]
gira=lambda s:f'<g transform="rotate({INC} {PV[0]} {PV[1]})">{s}</g>'
SP=lambda P:[(1200-x,y) for x,y in P]   # l'altra meta'
LUPO=('#d3d0d6','#7b7688','#191428');BUIO=('#857f92','#3f3950','#0d0918');CARN=('#b48a8c','#5e3648','#1c0b18');UOMO=('#e0dacb','#968c90','#2c2236');STOF=('#6c6072','#352c40','#0d0915')
# ═══ LA LUCE: la luna tra i denti. Punto piu' chiaro del disegno, cala con la distanza
UG=(600,712);UR=66.
def cala(D,r0,l,e=1.35):return np.exp(-(np.maximum(0,D-r0)/l)**e)
def scalda(C,e,v):e=np.clip(e,0,1.7)[...,None];v=v[...,None];col=esa('#d8742a')*(1-v)+esa('#ffc75c')*v;col=col*(1-np.clip(e-.75,0,.6))+esa('#fff0c0')*np.clip(e-.75,0,.6);return 1-(1-C)*(1-np.clip(col*np.clip(e,0,1),0,1))
def rendi(H,m,p,base=.29,forza=.64,lampo=1.3,zl=60.,r0=70.,l=215.,bagno=.08,luc=20,cavo=.040,viola=.26,seme=1,alb=.80,scuro=None,L=UG,copre=None):
    H=riempi(H,m);C=luci(H,p,base=base,forza=forza,cavo=cavo,seme=seme,viola=viola,bagno=bagno,luc=luc,scuro=scuro);nx,ny,nz=normali(sfoca(H,1.6));lx,ly=L[0]-XX,L[1]-YY;D=np.hypot(lx,ly);k=np.clip((nx*lx+ny*ly+nz*zl)/np.sqrt(D*D+zl*zl)+.02,0,1)*cala(D,r0,l)*lampo;k=k*(1-np.clip((sfoca(H,6)-H)*.05,0,.6))
    if copre is not None:k=k*(1-copre)
    A=rampa(p,np.zeros((N,N),np.float32)+alb);lm=A.max(-1,keepdims=True);A=(.30+.70*A/np.maximum(lm,.2))*(.22+.78*np.clip((lm-.18)/.50,0,1));C2=scalda(C,k*1.2,cala(D,64,120));return np.clip(C+(C2-C)*A,0,1)
# ═══ LA BOCCA: stretta attorno alla luna
BOL=cr([(600,630),(574,641),(540,637),(502,641),(466,657),(438,686),(421,722),(420,748),(440,762),(476,768),(518,781),(560,792),(600,795),(641,792),(683,781),(725,767),(761,760),(780,746),(778,720),(762,685),(735,657),(698,640),(659,637),(627,641)],True,8)
_a=np.arctan2(YY-714,XX-600)
def bocca():   # dentro: buio e carne, si vede solo ai lati della luna
    m=masc(BOL);e=np.hypot((XX-600)/184,(YY-714)/80);w=rm_(50,8000);H=60*sm(.5,1.,e)+5*np.cos(_a*15+w*2.4)*sm(.6,.8,e)+rm_(9,8002)*1.2;p=fondi(CARN,('#5e3044','#2a1222','#0a040c'),np.clip(.4+.4*rm_(40,8003),0,1));C=rendi(H,m,p,base=.12,forza=.42,bagno=.4,luc=26,lampo=.95,l=34,zl=10,seme=8004);return immagine(C,m)
def luna():   # morsa: dove entrano i canini si crepa
    x,y=UG;R=random.Random(77);d=np.hypot(XX-x,YY-y);m=np.clip(UR-d+.5,0,1);z=np.sqrt(np.clip(1-(d/UR)**2,.0,1));C=np.zeros((N,N,3),np.float32)+esa('#fffbea');ma=np.clip(sm(.0,1.3,rm_(28,8011)+.45*rm_(10,8012)),0,1);C=C*(1-ma[...,None]*.42)+esa('#d9bd88')*(ma*.42)[...,None];g=np.clip(rm_(5,8013)*.05+rm_(2,8014)*.03,-.1,.1);C=C*(1-np.clip(g,0,1)[...,None])
    CR=[(-52,-30,20),(34,30,24),(-18,52,15),(58,-34,14),(-70,22,12),(4,-6,11),(78,20,10),(-34,14,8),(22,76,12),(-58,64,9),(14,-52,10),(-8,-84,11),(46,-4,6),(-86,-12,7),(60,66,8),(-26,-60,6),(2,34,5),(84,-10,6),(-44,42,5),(30,-28,5)]
    for a,b,r in CR:
        a,b,r=a*.57,b*.57,r*.62
        k=math.hypot(a,b)/UR;c_,s_=(a/(k*UR),b/(k*UR)) if k>.02 else (1,0);f=max(.35,math.sqrt(max(.05,1-k*k)));u,v=XX-x-a,YY-y-b;q=np.hypot((u*c_+v*s_)/(r*f),(-u*s_+v*c_)/r)*(1+.05*rm_(9,8015));l=(u+v)/r
        for e,col in((np.exp(-(q/.86)**5)*np.clip(.34-.20*l,.05,.6),'#b58f58'),(np.exp(-((q-1.02)/.13)**2)*np.clip(.35-.5*l,0,.8),'#8a6236'),(np.exp(-((q-1.12)/.16)**2)*np.clip(.35+.45*l,0,.9),'#ffffff')):e=e[...,None];C=C*(1-e)+esa(col)*e
    k=(np.clip(1-z,0,1)**1.35*.95)[...,None];C=C*(1-k)+esa('#f2a03c')*k;s=immagine(C,m)
    for P,w in(([(538,744),(556,734),(570,742),(590,728),(606,735),(628,716),(648,720),(664,708)],3.4),([(570,742),(576,758),(590,766)],2.),([(606,735),(612,752),(608,770)],1.8),([(590,728),(586,708),(596,692)],2.),([(662,744),(650,752),(640,748),(630,758)],2.6),([(541,736),(548,722),(544,708)],2.2)):
        P=[(a+R.uniform(-2,2),b+R.uniform(-2,2)) for a,b in P];s+=brush([(a+1.6,b+1.8) for a,b in P],w*.6,.1,.7,'#ffffff',.95)+brush(P,w,.0,.8,'#6a3c1c',.95,j=.25)
    return s
def alone(f=1.,lar=70.):   # il chiarore esce dalla bocca
    D=np.hypot(XX-UG[0],YY-UG[1]);e=np.maximum(0,D-UR);a=(.50*np.exp(-(e/16)**1.)+.30*np.exp(-(e/lar)**1.15))*sm(UR-3,UR+2,D)*f;a=np.where(a<.006,0,a-.006);return immagine(np.zeros((N,N,3),np.float32)+esa('#ffac3c')*(1-sm(0,.5,a))[...,None]+esa('#fff0c0')*sm(0,.5,a)[...,None],a)
# ═══ I DENTI
DSU=[(549,628,553,662,24),(574,634,576,672,28),(601,630,601,675,29),(628,634,626,672,28),(652,628,648,662,24),(514,626,535,756,50),(687,626,666,754,49),(478,638,490,702,36),(723,638,711,700,36),(448,660,464,714,31),(753,660,737,712,31)]
DGI=[(556,800,557,770,22),(578,803,579,770,24),(601,804,601,771,24),(624,803,623,770,24),(646,800,645,770,22),(498,782,500,722,36),(703,782,701,724,36),(462,770,471,724,30),(739,770,730,724,30)]
def strati_(L,seme,co=4.2):
    s='';R=random.Random(seme)
    for k in(0,1):
        S=[np.full((N,N),-1e3,np.float32),np.zeros((N,N),np.float32),np.zeros((N,N),np.float32)]
        for j,(a,b,c,d,w) in enumerate(L):
            if (j%2)!=k:continue
            ux,uy=a-c,b-d;l=math.hypot(ux,uy);dentino(*S,(a+ux/l*10,b+uy/l*10),(c+R.uniform(-4,4),d+R.uniform(-3,3)),w*R.uniform(.94,1.06),(1 if a<600 else -1)*(.10 if l>90 else .05))
        H,M,T=S;H=np.where(M>0,H,0);p=fondi(('#f6eed8','#bcab92','#46363c'),('#96785c','#54382e','#1c0e14'),np.clip(sm(.46,.0,T)*.8+.16*rm_(6,seme),0,.9));cr_=np.clip(1-np.abs(rm_(16,seme+1))*16,0,1)*.4*sm(.1,.5,T);p=fondi(p,('#6a5040','#3a2622','#140a10'),cr_);s+=posa(rendi(H+rm_(2,seme+2)*.25,M,p,base=(.31 if co<3 else .20),forza=.60,bagno=.45,luc=18,cavo=.05,zl=(60 if co<3 else -10),lampo=1.25,l=130,seme=seme+3),M,co,seme+4,(0,round(co*1.2),co*1.4,.55))
    return s
def denti():return strati_(DSU[:5],8060,2.)+strati_(DGI[:5],8070,2.2)+strati_(DGI[5:],8074,3.8)+strati_(DSU[5:],8064,3.8)
def gengive():
    P=[(600+(x-600)*.975,714+(y-714)*.95) for x,y in BOL[::8]];P=P+P[:1];s_,d,t,z=lin(cr(P,False,8),40,liscia=False);H=np.zeros((N,N),np.float32);m=H.copy();w=np.full(d.shape,8.,np.float32);x,y=XX[s_],YY[s_]
    for a,b,c,e,q in DSU+DGI:ux,uy=c-a,e-b;l=math.hypot(ux,uy);w-=3.*np.exp(-(((x-a)*uy/l-(y-b)*ux/l)/(q*.36))**2)*np.exp(-(((x-a)*ux/l+(y-b)*uy/l)/60)**2)
    w=w+1.5*rm_(12,8080)[s_];u=d/w;H[s_]=np.where(u<1,np.sqrt(np.clip(1-u*u,0,1))*w*1.1,0);m[s_]=np.clip(w-d+.5,0,1);H=(H+rm_(5,8081)*.6)*(m>0);p=fondi(CARN,('#64404f','#2e1628','#0e0613'),np.clip(.4+.4*rm_(30,8082),0,1));C=rendi(H,m,p,base=.24,forza=.6,bagno=.8,luc=30,lampo=1.2,l=90,zl=14,seme=8083);return posa(C,m,1.8,8084,(0,4,5,.5))
def labbra():   # nere e bagnate, tese attorno alla luna
    P=[(600+(x-600)*1.004,714+(y-714)*1.02) for x,y in BOL[::8]];P=P+P[:1];s_,d,t,z=lin(cr(P,False,8),34,liscia=False);H=np.zeros((N,N),np.float32);m=H.copy();w=np.clip(2.6+.9*rm_(24,8120)[s_]+4.4*sm(752,786,YY[s_])*sm(170,60,np.abs(XX[s_]-600))+.6*rm_(9,8124)[s_],1.6,9);u=d/w;H[s_]=np.where(u<1,np.sqrt(np.clip(1-u*u,0,1))*w*1.1,0);m[s_]=np.clip(w-d+.5,0,1);R=random.Random(14);L=[]
    for j in range(44):g=R.uniform(-3.14,3.14);a=(600+184*math.cos(g),714+80*math.sin(g));q=[(a[0]-math.cos(g)*8,a[1]-math.sin(g)*8),a,(a[0]+math.cos(g+.3)*14,a[1]+math.sin(g+.3)*14)];L.append(q);solco(H,q,2.,R.uniform(1,2.5),0,.4,.4)
    C=rendi((H+rm_(4,8121)*.5)*(m>0),m,('#4a3c4c','#18101c','#050308'),base=.26,forza=.5,bagno=.6,luc=28,lampo=.5,l=60,zl=10,seme=8122);return posa(C,m,2.4,8123,None)
def bava():
    s=''
    for q,w in(([(446,752),(443,790),(446,832)],2.4),([(560,796),(561,812),(559,830)],2.)):x,y=q[-1];s+=brush(q,w+1.8,.1,.1,'#1a0c18',.6)+brush(q,w,.1,.1,'#e0bc90',.9)+shape([(x,y-6),(x+w*1.6,y+6),(x,y+12),(x-w*1.6,y+6)],'#dcb488','stroke="#1a0c18" stroke-width="1.8"')+f'<circle cx="{x-1}" cy="{y+5}" r="{w*.6:.1f}" fill="#fff6e0"/>'
    return s
# ═══ LA TESTA: una pelle sola. In alto e' ancora un uomo, scendendo diventa lupo
TES=cr([(600,108),(520,114),(452,146),(408,206),(390,290),(386,380),(384,470),(372,560),(362,650),(374,740),(412,822),(470,884),(540,922),(600,930),(660,922),(730,884),(788,822),(826,740),(838,650),(828,560),(816,470),(814,380),(810,290),(792,206),(748,146),(680,114)],True,8)
OC=((497,404),(703,402));KO=1.42
NUD=cr([(600,80),(500,92),(446,150),(434,230),(432,320),(430,400),(440,470),(452,540),(440,610),(418,670),(408,726),(424,770),(490,806),(560,826),(600,830),(640,826),(710,806),(776,770),(792,726),(782,670),(760,610),(748,540),(760,470),(770,400),(768,320),(766,230),(754,150),(700,92)],True,8)   # fin dove e' ancora pelle
RUG=[([(466,214),(530,198),(600,207),(668,197),(736,213)],6.4,15,5),([(452,254),(528,238),(600,249),(672,237),(750,253)],7.,18,5),([(470,294),(540,281),(600,291),(660,280),(730,293)],6.,14,5),([(576,318),(583,350),(573,386)],6.8,20,-7),([(625,317),(618,349),(628,386)],6.8,20,7),
     ([(440,446),(480,470),(528,464),(556,440)],6.4,16,6),([(760,444),(720,468),(672,462),(644,438)],6.4,16,-6),([(448,470),(486,492),(532,484)],5.4,11,5),([(752,468),(714,490),(668,482)],5.4,11,-5),
     ([(540,482),(508,520),(478,566),(448,630),(430,700)],8.,24,9),([(660,480),(692,518),(722,564),(752,628),(770,700)],8.,24,-9),([(522,484),(500,508),(478,532)],5.6,14,7),([(678,482),(700,506),(722,530)],5.6,14,-7),([(424,744),(414,768),(418,800)],5.6,14,7),([(776,742),(786,766),(782,798)],5.6,14,-7),([(478,612),(462,648),(460,680)],5.6,12,5),([(722,612),(738,648),(740,680)],5.6,12,-5),
     ([(578,434),(590,440),(610,440),(623,433)],5.,11,4),([(574,456),(588,463),(612,463),(627,455)],5.,11,4),([(424,400),(406,388),(392,370)],4.6,9,4),([(426,414),(406,412),(390,404)],4.6,9,4),([(776,398),(794,386),(808,368)],4.6,9,-4),([(774,412),(794,410),(810,402)],4.6,9,-4)]
def lic(n,vx,vy,L,p=1.6):   # rumore pettinato lungo il verso del pelo
    x,y=XX.astype(np.float32).copy(),YY.astype(np.float32).copy();o=np.zeros((N,N),np.float32)
    for _ in range(L):i,j=np.clip(y+.5,0,N-1).astype(np.int32),np.clip(x+.5,0,N-1).astype(np.int32);o+=n[i,j];x-=vx[i,j]*p;y-=vy[i,j]*p
    return o/L
def verso(x0,y0,seme,giu=0.):
    a=np.arctan2(YY-y0,XX-x0)+.30*rm_(70,seme);vx,vy=np.cos(a),np.sin(a)+giu;k=np.hypot(vx,vy)+1e-6;return vx/k,vy/k
def filo(m,w,seme,buco):k=sfoca(m,w*.8);k=k+.35*(np.pad(k,((2,0),(2,0)),mode='edge')[:N,:N]-k);v=np.clip(.13+.04*rumore((N,N),26,seme),.05,.25);return immagine(np.zeros((N,N,3),np.float32)+esa(INK),np.clip((k-v)*9,0,1)*(1-buco))   # contorno solo fuori, niente cornice attorno alla bocca
def pelo(m,vol,vx,vy,CI,pal,seme,forte=1.,spess=6.5,buio=None,omb=(6,12,13,.6),lampo=1.,denso=1.,bordi=None,sciolti=5,masse=0.,pel=1.,copre=None):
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
    r_=np.random.default_rng(seme);n1=lic(r_.standard_normal((N,N)).astype(np.float32),vx,vy,30,.8);n2=lic(sfoca(r_.standard_normal((N,N)).astype(np.float32),2.2)*6,vx,vy,40,1.);n1,n2=n1/n1.std(),n2/n2.std();M=np.clip(M,0,1);n3=lic(sfoca(r_.standard_normal((N,N)).astype(np.float32),10)*25,vx,vy,70,2.);n3=np.clip(n3/n3.std(),-2.2,2.2)*masse;fi=np.clip(h/3,0,1);n1=(n1*(1-.72*fi)+F*.95*fi)*np.maximum(pel,fi);n2=n2*np.maximum(pel,.12);H=vol+h+n3*7.+n1*.40+n2*.8*(1-.6*fi)
    cav=np.clip((sfoca(h,7)-h)/9,0,1);p=pal(G,T,n2,cav);p=fondi(p,('#f4f0ea','#c2bac2','#4c445a'),np.clip((.30*sm(.5,1.6,n1)+.34*sm(.35,.75,T)*sm(.95,.7,T)*(G>.45)*(1-np.abs(U))+.34*sm(.3,1.8,n3)),0,.7)*(1-.7*cav));p=fondi(p,('#241c30','#120c1c','#07040c'),np.clip(.42*sm(.5,1.7,-n1)+.62*cav+.30*sm(.86,1.,T)+.62*sm(.45,1.9,-n3),0,.90))
    C=rendi(H,M,p,base=.315,forza=.60,bagno=.10,luc=24,cavo=.026,zl=58,lampo=lampo,l=150,seme=seme+1,copre=copre)
    if buio is not None:C=scur(C,buio,.86)
    if bordi is not None:M=M*(1-bordi)
    fuori=''
    for n,(Q_,w,l) in enumerate(CV):   # peli sciolti: stanno dietro, escono solo dall'orlo
        e=Q_[-1];i,j=int(np.clip(e[1],0,N-1)),int(np.clip(e[0],0,N-1))
        if m[i,j]>.3 or l<24 or dentro_(Q_):continue
        for _ in range(sciolti if y_(Q_)<800 else sciolti//5):
            a=at(Q_,R.uniform(.35,.7));g=math.atan2(e[1]-a[1],e[0]-a[0])+R.uniform(-.22,.22);q=l*R.uniform(.45,.85);b=(a[0]+q*.55*math.cos(g),a[1]+q*.55*math.sin(g));g+=R.uniform(-.5,.5);c_=(b[0]+q*.5*math.cos(g),b[1]+q*.5*math.sin(g));fuori+=brush([a,b,c_],R.uniform(1.5,2.8),.3,.7,INK,.9)+(brush([(a[0]-.6,a[1]-.9),(b[0]-.6,b[1]-.9),c_],R.uniform(.9,1.6),.3,.6,'#a8a2b4',.8) if R.random()<.7 else '')
    s=(ombra(M,*omb) if omb else '')+fuori+(contorno(M,spess,seme+2) if bordi is None else filo(np.maximum(M,bordi),spess,seme+2,bordi))+immagine(C,M)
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
NAS=cr([(600+1.34*(x-600),546+1.24*(y-322)) for x,y in [(600,286),(564,287),(541,302),(537,322),(554,338),(578,345),(592,356),(600,360),(608,356),(622,345),(646,338),(663,322),(659,302),(636,287)]],True,8)
nz_=lambda P:[(600+1.34*(x-600),546+1.24*(y-322)) for x,y in P]
def forma():
    mt=masc(TES);H=gonfia(mt,120,2400).astype(np.float32);H=np.maximum(H,(190*np.sqrt(np.clip(1-((XX-600)/420)**2-((YY-540)/600)**2,.0,1))).astype(np.float32)-60)
    bozza(H,600,230,170,110,22,0,2.6)
    for v,(x,y) in zip((1,-1),OC):
        X=lambda a:a if v>0 else 1200-a
        bozza(H,X(494),340,92,22,40,-9*v,2.4);bozza(H,x,y,66,42,-52,6*v,2.5);bozza(H,x,y,46,31,34,0,2.6);bozza(H,X(494),462,54,17,16,8*v,2.3);bozza(H,X(438),500,52,28,40,-34*v,2.3);bozza(H,X(424),310,26,80,-9,0,2.2);bozza(H,X(432),600,30,72,-46,10*v,2.2)   # tempie e guance scavate
        bozza(H,X(526),604,78,46,64,-8*v,2.4);bozza(H,X(476),634,46,34,20,-30*v,2.2);bozza(H,X(556),548,22,20,16,0,2.3)
    h,mm,t,u=tubo_h([(600,352),(601,430),(600,500),(600,600)],lambda t:float(np.interp(t,[0,.3,.65,1],[60,76,116,150])),1.);H+=sfoca(np.where(mm>.01,np.clip(1-u*u,0,1)**1.15*np.interp(t,[0,.2,.5,.85,1],[0,30,66,88,74]),0).astype(np.float32),5)
    bozza(H,600,862,96,44,44,0,2.3);bozza(H,600,816,110,14,-14,0,2.3)
    for v in(1,-1):solco(H,[(600-v*180,718),(600-v*194,740),(600-v*190,776)],6,14,7*v,.2,.5)   # il mento
    for q,w,h_,l in RUG:solco(H,q,w,h_,l,.28,.42)
    mn=masc(NAS);H=H+gonfia(mn,40,900);g,i=squame(8,8130,1,1,.3);H=H+(sfoca(g,.8)-1)*1.8*mn
    for v in(1,-1):bozza(H,600-v*42,547,18,11,-34,-20*v,2.6);solco(H,nz_([(600-v*38,332),(600-v*52,330),(600-v*58,320)]),5,11,0,.3,.4)
    solco(H,nz_([(600,298),(601,326),(600,360)]),4.4,12,0,.3,.1);solco(H,[(600,588),(601,612),(600,638)],4.4,16,0,.1,.1);return H,mt
def testa():
    H,mt=forma();bo=sfoca(masc([(600+(x-600)*1.006,714+(y-714)*1.02) for x,y in BOL]),.8);nu=np.clip(sfoca(masc(NUD),13)+.16*rm_(16,8201)*(1-np.abs(2*sfoca(masc(NUD),13)-1)),0,1);pel=sm(.72,.25,nu);mus=np.clip(sm(486,536,YY+.10*np.abs(XX-600))*nu,0,1)*(1-sfoca(masc(NAS),5));pel=np.maximum(pel,.66*mus);mn=sfoca(masc(NAS),1.6);H=H+(rm_(40,8202)*.8+rm_(8,8203)*.16+rm_(2.4,8204)*.42)*(1-pel)
    a=np.where(YY<330,-1.57+(XX-600)/210.,1.57-(XX-600)/330.);a=a+.22*rm_(70,8400);ou=np.clip((XX-600)/200.,-1.2,1.2)*(.95-.45*sm(700,900,YY));vx,vy=(ou+.22*rm_(70,8400)).astype(np.float32),np.ones((N,N),np.float32);k_=sm(270,400,YY);vx,vy=(np.sign(XX-600)*.75*(1-k_)+vx*k_).astype(np.float32),(-.80*(1-k_)+vy*k_).astype(np.float32);k=np.hypot(vx,vy);q=np.hypot(XX-600,YY-500)+1;vx,vy=vx/k*(1-mus)+mus*(XX-600)/q*1.2,vy/k*(1-mus)+mus*(YY-500)/q;k=np.hypot(vx,vy)+1e-6;vx,vy=(vx/k).astype(np.float32),(vy/k).astype(np.float32)   # basette e barba cadono, alle tempie il pelo sale verso le orecchie
    def fl(x,y):
        if mus[int(y),int(x)]>.45:l=float(np.interp(math.hypot(x-600,y-560),[50,120,200,280],[12,19,32,40]));return l,float(np.interp(l,[12,40],[4.4,7.6]))
        p=float(pel[int(y),int(x)]);l=float(np.interp(y,[150,260,330,420,560,700,800,930],[58,66,62,86,132,150,112,66]))*(.35+.65*p);return l,float(np.interp(l,[14,40,90,150],[4.,7.,11.5,15.]))
    fuori_=lambda x,y:pel[int(y),int(x)]<.34 or mn[int(y),int(x)]>.02 or bo[int(y),int(x)]>.02
    CI=ciocche(mt,fl,8401,fuori_)
    def pal(G,T,n2,cav):
        p=fondi(LUPO,BUIO,np.clip(.22+.40*(G-.5)+.35*sm(700,930,YY)*sm(60,200,np.abs(XX-600))+.08*n2,0,1));p=fondi(p,('#efe9de','#b4aba8','#40364a'),np.clip(.80*sum(ga_(x,612,74,40,1.5) for x in(515,685))+.6*ga_(600,830,120,40,1.4),0,.8));p=fondi(p,BUIO,.55*sm(50,20,np.abs(XX-600)-.10*(YY-460))*sm(440,480,YY)*sm(600,540,YY));p=fondi(p,OLIVA,np.clip(.20+.12*rm_(60,8402),0,.4));q=fondi(UOMO,OLIVA,np.clip(.34+.18*rm_(70,8020)+.12*sm(330,200,YY),0,1));q=fondi(q,LUPO,np.clip(.40*sm(450,580,YY),0,.85))
        for x,y in OC:q=fondi(q,('#8a7488','#4a3450','#140c1c'),np.clip(.66*ga_(x,y+26,54,24,1.3)+.46*ga_(x,y-18,56,20,1.2),0,.72))
        q=fondi(q,p,np.clip(np.maximum(sm(.30,.62,pel+.17*n2*sm(.02,.2,pel)),sfoca((T>.05)*1.,.8)),0,1));return fondi(q,('#5c546c','#17121f','#030105'),mn)
    bu=.46*sum(ga_(x,y-22,60,19,1.3) for x,y in OC)+.34*sum(ga_(x,600,20,70,1.2) for x in(436,764))+.30*sm(800,930,YY)*sm(20,190,np.abs(XX-600))+.10*sum(ga_(x,290,20,80) for x in(408,792))
    s=pelo(mt*(1-bo),H,vx,vy,CI,pal,8403,.9,7.5,np.clip(bu,0,.8),(8,14,15,.62),1.45,denso=.8,bordi=bo,masse=pel*.8,pel=pel,copre=np.clip(.72*mn+sm(612,556,YY)*(.62+.28*sm(40,110,np.abs(XX-600)))+.7*sm(178,205,np.abs(XX-600)),0,1))
    for q,w,h_,l in RUG:s+=brush(q,w*.84,.3,.42,INK,.94)
    for q,w in((NAS[16:57:5],7.),(NAS[56:97:5][::-1],7.),((NAS[92:]+NAS[:20])[::4],3.4),([(600,590),(601,612),(600,634)],6.)):s+=brush(q,w,.35,.25,INK,.95)
    for v in(1,-1):s+=shape(nz_([(600-v*20,323),(600-v*28,314),(600-v*42,314),(600-v*46,322),(600-v*35,330)]),'#040208')+brush(nz_([(600-v*24,328),(600-v*34,333),(600-v*45,328)]),2.6,.3,.3,'#f0b060',.8)
    s+=brush(nz_([(600,312),(601,336),(600,360)]),4.2,.4,.1,'#040208',.95)+brush([(566,508),(580,503),(596,502)],4.6,.4,.5,'#dfe2f0',.85)+brush([(556,516),(560,512)],3.2,.4,.4,'#dfe2f0',.7);R=random.Random(33)
    for v in(1,-1):   # guance scavate, a tratteggio
        for j in range(17):t=j/16;x,y=600-v*(172-10*t),506+112*t;l=38*(.45+.75*math.sin(math.pi*t))*R.uniform(.8,1.15);s+=brush([(x,y),(x+v*l*.5,y+l*.26),(x+v*l,y+l*.34)],3.6,.05,.85,INK,.82)
    for v in(1,-1):   # attaccatura: i peli nascono dalla pelle della tempia e vanno indietro
        for _ in range(230):
            y=R.uniform(150,500);L_=[x for x in range(0,230,3) if pel[int(y),int(600-v*x)]>.30]
            if not L_:continue
            x=600-v*(L_[0]-R.uniform(-4,24)*R.random()**.6);g=math.atan2(vy[int(y),int(600-v*(L_[0]+14))],vx[int(y),int(600-v*(L_[0]+14))])+R.uniform(-.35,.35);l=R.uniform(22,60);w=R.uniform(1.3,2.7);c=R.choice((INK,INK,'#7e788c','#a29cac','#c8c4ce'))
            if min(math.hypot((x-a)/64,(y-b)/52) for a,b in OC)<1:continue
            s+=brush([(x,y),(x+l*.5*math.cos(g),y+l*.5*math.sin(g)),(x+l*math.cos(g+v*.22),y+l*math.sin(g+v*.22))],w,.4,.6,c,.92)
    for _ in range(2600):   # peli corti e radi: sul muso, e dove la pelle finisce
        x,y=R.uniform(396,804),R.uniform(130,830);p=pel[int(y),int(x)];mu=y>470 and mn[int(y),int(x)]<.05 and bo[int(y),int(x)]<.02
        if p>.66 or mus[int(y),int(x)]>.3 or min(math.hypot((x-a)/62,(y-b)/40) for a,b in OC)<1 or R.random()>(.30 if mu else 0)+2.4*p:continue
        if mu and p<.1:g=math.atan2(y-560 if y>560 else (y-560)*.3+30,x-600)
        else:g=math.atan2(vy[int(y),int(x)],vx[int(y),int(x)])
        g+=R.uniform(-.3,.3);l=R.uniform(6,12)+34*p;s+=brush([(x,y),(x+l*.5*math.cos(g),y+l*.5*math.sin(g)),(x+l*math.cos(g+.25),y+l*math.sin(g+.25))],R.uniform(1.2,2.2),.05,.85,INK if R.random()<.62 else '#cfc8cc',.8)
    return s
def collo():   # sotto la barba, buio e pelo
    P=cr([(420,820),(392,900),(392,985),(462,1050),(560,1090),(604,1100),(650,1090),(744,1050),(808,985),(808,900),(780,820)],True,8);m=masc(P);H=gonfia(m,40,500);vx,vy=verso(600,500,8450,0.);CI=ciocche(m,lambda x,y:(84,12.5),8451)
    pal=lambda G,T,n2,cav:fondi(LUPO,BUIO,np.clip(.55+.4*(G-.5),0,1));return pelo(m,H,vx,vy,CI,pal,8452,.8,6,.45+0*XX,(5,9,10,.5),.5,sciolti=0)
def riporto():   # nasce dalla tempia e attraversa tutta la fronte: non ci ha mai rinunciato
    R=random.Random(8);s=''
    for j in range(30):
        k=j/29+R.uniform(-.03,.03);o=R.uniform(-3,3);P=[(402+8*k,286-90*k+o),(430+16*k,216-68*k+o),(500+12*k,170-50*k+o),(590+8*k,152-42*k+o*1.6),(680,158-38*k+o*2.2),(752+R.uniform(-26,18),194-R.uniform(0,40))];w=R.uniform(1.6,3.6);s+=brush([(x+2,y+4.5) for x,y in P],w,.05,.6,'#0c0514',.28)+brush(P,w,.04,.75,R.choice(('#1c1428','#2c2238','#1c1428','#4a3f58')),.96)+(brush([(x,y-1.) for x,y in P[1:5]],1.,.4,.5,'#c8c0cc',.7) if j%2 else '')
    for P in([(436,232),(478,186),(520,196),(546,236),(552,262)],[(420,250),(470,196),(508,212),(524,246)]):s+=brush([(x+2,y+5) for x,y in P],2.6,.05,.7,'#0c0514',.3)+brush(P,2.8,.05,.8,'#1c1428',.95)   # due sfuggiti
    return s
def occhi():   # gli unici rimasti suoi
    s='';R=random.Random(9);K_=KO
    for i,(x,y) in enumerate(OC):
        v=1 if i==0 else -1;q=lambda a,b:(x+v*a*K_,y+b*K_);A=[q(-32,6),q(-22,-4),q(-4,-9),q(16,-8),q(31,3),q(18,11),q(0,13),q(-20,12)];A=palp(A);D=cr(A,True,8);m=masc(D);ix,iy=x+1,y+1.5;d=np.hypot(XX-ix,YY-iy)/K_;r=np.hypot((XX-x)/(38*K_),(YY-y-1)/(32*K_));H=np.sqrt(np.clip(1-r*r,0,1))*30*K_;an=np.arctan2(YY-iy,XX-ix);ri=13.2
        p=fondi(('#e6dccb','#a89c9a','#3a2a44'),('#c87468','#84302e','#2a0a18'),np.clip(sm(18,34,d)*.75+.2*rm_(8,8030+i),0,1));iri=.5+.5*np.sin(an*17+2*np.sin(an*5));p=fondi(p,('#b4bc9c','#64745e','#1c2028'),sm(ri+.6,ri-.6,d));C=rendi(H,m,p,base=.40,forza=.46,cavo=0,seme=8034,bagno=.1,luc=30,lampo=.8,l=260,zl=60)
        C=C*(1-.38*(iri*sm(ri,ri-2,d))[...,None]);b=(sm(ri+1.2,ri-.8,d)*sm(ri-3.4,ri-1.2,d))[...,None];C=C*(1-b*.78);k=sm(5.9,5.1,d)[...,None];C=C*(1-k)+esa('#07030a')*k;C=C*(1-np.clip(sfoca(np.roll(1-m,11,0),6)*1.05,0,.8))[...,None];s+=immagine(C,m);w=''
        for k in range(8):h=(k+R.uniform(0,1))*.785;w+=brush([(x+math.cos(h)*48,y+math.sin(h)*22),(ix+math.cos(h+.2)*(ri+9)*K_,iy+math.sin(h+.2)*(ri+2)*K_),(ix+math.cos(h)*(ri+3)*K_,iy+math.sin(h)*(ri-2)*K_)],2.,.02,.8,'#a02a24',.75)
        s+=clip(D,w+f'<circle cx="{ix-1}" cy="{iy+9}" r="4.400" fill="#ffe9b0"/><circle cx="{ix-7}" cy="{iy-8}" r="2.600" fill="#dfe4f6"/>')
        s+=brush(A[:5],11,.10,.12)+brush(A[4:]+[A[0]],5.4,.15,.15)+brush([(a+.5,b+5) for a,b in A[4:]+[A[0]]],3.4,.25,.25,'#e8a878',.9)+brush([q(-36,-4),q(-20,-16),q(0,-20),q(20,-17),q(35,-3)],4.6,.25,.3,INK,.88)
        for j in range(9):t=.1+.8*j/8;a=at(cr(A[4:]+[A[0]],False),t);s+=brush([a,(a[0]+R.uniform(-1,1),a[1]+R.uniform(5,9))],2.,.02,.85,INK,.7)
        # sopracciglia: verso il naso salgono, da impiegato che si scusa; in fuori diventano pelo
        B=cr([q(30,-58),q(10,-54),q(-14,-47),q(-40,-30)],False)
        for j in range(66):t=R.uniform(0,.98);a=at(B,t);b=at(B,min(1,t+.03));l=R.uniform(12,24)*(1+.5*t);g=math.atan2(b[1]-a[1],b[0]-a[0])+v*R.uniform(-.2,.75)*(1-.5*t);a=(a[0],a[1]+R.uniform(-6,6)*(1-t*.5));s+=brush([a,(a[0]+l*.5*math.cos(g),a[1]+l*.5*math.sin(g)),(a[0]+l*math.cos(g-v*.25),a[1]+l*math.sin(g-v*.25))],R.uniform(2.,3.8),.15,.85,INK if j%4 else '#b4acbc',.94)
    return s
def occhiali():   # filo di ferro. Nelle lenti, dal basso, la luna
    s='';rr=61
    for i,(x,y) in enumerate(((497,418),(703,416))):
        v=1 if i==0 else -1;d=np.hypot(XX-x,YY-y);m=np.clip(rr-d+.5,0,1);dx,dy=(XX-x)*v,YY-y;lu=.34*np.exp(-((d-rr+13)/7.)**2)*sm(.45,1.,(dy*.80+dx*.60)/np.maximum(d,1))+.14*np.exp(-((d-rr+10)/6.)**2)*sm(.5,1.,(-dy*.8-dx*.6)/np.maximum(d,1));s+=immagine(np.zeros((N,N,3),np.float32)+esa('#ffe2a0'),np.clip(lu,0,1)*m)
        mx,my=x+v*24,y+40;s+=f'<circle cx="{mx}" cy="{my}" r="9.500" fill="#fff4d2" opacity=".95"/><circle cx="{mx-2.6}" cy="{my+2}" r="2.200" fill="#dcbf86" opacity=".8"/><circle cx="{mx+3}" cy="{my-2.6}" r="1.600" fill="#dcbf86" opacity=".8"/>'
        P=[(x+rr*math.cos(g),y+rr*math.sin(g)) for g in np.linspace(0,6.283,30)[:-1]];s+=brush([(a+3,b+8) for a,b in P],6,0,0,'#0c0514',.35,closed=True)+brush(P,10.5,0,0,INK,1,closed=True,j=.02)+brush([(a-.5,b-.8) for a,b in P],5.2,0,0,'#a48a58',1,closed=True,j=.02)
        for g0,g1,c in((-2.7,-1.2,'#e8dcc8'),(.5,2.4,'#ffe29a')):s+=brush([(x+rr*math.cos(g)-.6,y+rr*math.sin(g)-1) for g in np.linspace(g0,g1,10)],2.2,.2,.2,c,.95)
    for w,c in((10,INK),(4.8,'#a48a58')):s+=brush([(557,408),(578,396),(600,391),(622,396),(643,407)],w,.02,.02,c,1,j=.02)+brush([(436,412),(408,404),(382,402)],w,.02,.5,c,1,j=.02)+brush([(764,410),(792,402),(818,400)],w,.02,.5,c,1,j=.02)
    return s+brush([(738,362),(722,386),(732,402),(706,432)],2.8,.05,.6,'#fdf6e4',.9)+brush([(722,386),(700,378)],2.2,.05,.7,'#fdf6e4',.85)+brush([(732,402),(756,414)],2.2,.05,.7,'#fdf6e4',.85)
def baffi():
    R=random.Random(41);s=''
    for v in(1,-1):
        for j in range(9):x,y=600-v*(58+18*(j%5)+R.uniform(-4,4)),594+15*(j//5)+R.uniform(-3,3);l=R.uniform(110,190);a=(.16-.09*j)+R.uniform(-.05,.05);P=[(x,y),(x-v*l*.4*math.cos(a),y+l*.4*math.sin(a)-10),(x-v*l*.75*math.cos(a),y+l*.75*math.sin(a)-4),(x-v*l*math.cos(a),y+l*math.sin(a)+16)];s+=f'<circle cx="{x:.1f}" cy="{y:.1f}" r="3.6" fill="{INK}"/>'+brush([(a_+1,b+2) for a_,b in P],4.2,.02,.9,'#0c0818',.7,j=.02)+brush(P,2.2,.02,.92,'#ece4da',.95,j=.02)
    return s
ORE=cr([(484,182),(452,138),(410,98),(362,64),(314,40),(306,92),(312,142),(328,204),(354,262),(392,318),(440,270)],True,8)
def orecchio(lato):
    P=ORE if not lato else SP(ORE);v=-1 if not lato else 1;X=lambda x:x if not lato else 1200-x;m=masc(P);H=gonfia(m,38,700);I=cr([(446,190),(420,152),(386,118),(350,92),(328,78),(328,120),(336,160),(352,212),(380,258),(416,232)],True,8);I=I if not lato else SP(I);mi=np.clip(sfoca(masc(I),3),0,1);H=H-24*mi
    a=np.arctan2(np.full((N,N),-1.,np.float32),-v*(-(XX-X(400))*(-v)/90.-.05)*0+(XX-X(400))/90.)+.2*rm_(50,8150+lato);vx,vy=np.cos(a),np.sin(a)
    CI=ciocche(m*(mi<.35),lambda x,y:(17+17*float(sm(50,260,y)),6.),8151+lato);R=random.Random(50+lato);CI+=[(X(R.uniform(356,430)),R.uniform(210,268),R.uniform(60,118),R.uniform(7,12),v*R.uniform(-.35,.35)) for _ in range(26)]
    def pal(G,T,n2,cav):p=fondi(LUPO,BUIO,np.clip(.42+.36*(G-.5)+.08*n2,0,1));return fondi(p,('#8a6470','#40243a','#140916'),mi*.85*(T<.08))
    return pelo(m,H,vx,vy,CI,pal,8152+lato,1.,7,.62*mi*sm(90,230,YY)+.2*sm(150,240,YY),(5,9,11,.5),.2,sciolti=1)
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
        RV=cr(X([(466,984),(410,1000),(376,1046),(352,1108),(398,1124),(386,1150),(446,1214),(520,1300),(566,1300),(520,1190),(482,1080)]),True,6);m=masc(RV);H=gonfia(m,22,400);H,p=tela(H,m,8330+v);p=fondi(p,('#a89cac','#6a5e74','#221a2c'),np.clip(1.5-np.abs(np.mod((XX+YY*.35*v)+rm_(60,8303)*3,30)-15),0,1)*.55);C=scur(rendi(H,m,p,base=.29,forza=.62,seme=8334,lampo=.9),.4*sm(1070,1000,YY),.8);s+=posa(C,m,6,8335,(8*v,10,10,.6))+brush(X([(398,1124),(432,1110),(462,1100)]),4,.05,.6,INK,.9)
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
def cravatta():   # stretta come sempre, solo un po' masticata
    s='';STO=('#7e5a78','#3c2140','#10070f')
    def raso(H,m,seme,scu,v=1):
        H,p=tela(H,m,seme,STO);k=np.clip(3.4-np.abs(np.mod(XX*v*.62+YY+rm_(60,8303)*3,46)-23),0,1);p=fondi(p,('#c8a878','#7e5e44','#261620'),k*.75);return scur(rendi(H,m,p,base=.29,forza=.62,bagno=.25,luc=18,lampo=1.1,l=260,seme=seme+3,L=gir([UG])[0]),scu,.84)
    m=masc(cr([(574,1096),(604,1102),(635,1096),(654,1140),(672,1210),(684,1300),(522,1300),(536,1210),(552,1140)],True,8));H=gonfia(m,20,500);PB=[([(590,1104),(578,1150),(566,1210)],1),([(622,1104),(634,1150),(644,1210)],-1)]
    for q,l in PB:pb.piega(H,q,9,11,l)
    s+=posa(raso(H,m,8200,.45*sm(1130,1096,YY)),m,6.4,8206,(7,12,12,.62))+''.join(pb.segna(q,4.4,l,8207) for q,l in PB);m=masc(cr([(548,1036),(604,1028),(660,1036),(662,1056),(642,1098),(604,1108),(566,1098),(546,1056)],True,8));H=gonfia(m,28,500);PN=[([(560,1050),(590,1072),(606,1102)],1),([(650,1048),(636,1074),(626,1096)],-1)]
    for q,l in PN:pb.piega(H,q,8,9,l)
    return s+posa(raso(H,m,8220,.30*sm(1060,1030,YY),-1),m,6.2,8226,(6,10,10,.64))+''.join(pb.segna(q,4.2,l,8227) for q,l in PN)
PEZZI=dict(giacca=giacca,strappi=strappi,collo=collo,colletto=colletto,cravatta=cravatta,orecchio_s=lambda:gira(orecchio(0)),orecchio_d=lambda:gira(orecchio(1)),bocca=lambda:gira(bocca()),alone=lambda:gira(alone(.8,20.)),luna=lambda:gira(luna()),denti=lambda:gira(denti()),gengive=lambda:gira(gengive()),testa=lambda:gira(testa()),labbra=lambda:gira(labbra()),riporto=lambda:gira(riporto()),occhi=lambda:gira(occhi()),occhiali=lambda:gira(occhiali()),baffi=lambda:gira(baffi()),chiaro=lambda:gira(alone(.20,90.)),bava=lambda:gira(bava()))
def fai(k):
    import pezzi;j=list(PEZZI).index(k);pezzi.nid[0]=7200000+j*3000;random.seed(1700+j);Q.seed(1750+j);return PEZZI[k]()
if __name__=='__main__':   # senza nomi li rifa' tutti; coi nomi rifa' quelli e tiene gli altri da plenilunio.pk
    from multiprocessing import Pool
    import pickle,os
    F=sorted(sys.argv[1:] or list(PEZZI),key=lambda k:k not in('testa','giacca'));C=pickle.load(open('plenilunio.pk','rb')) if sys.argv[1:] and os.path.exists('plenilunio.pk') else {};F+=[k for k in PEZZI if k not in C and k not in F];C={k:v for k,v in C.items() if k in PEZZI}
    with Pool(4) as p:C.update(zip(F,p.map(fai,F,chunksize=1)))
    pickle.dump(C,open('plenilunio.pk','wb'));salva('strati/plenilunio.svg',1200,1200,''.join(C[k] for k in PEZZI))
