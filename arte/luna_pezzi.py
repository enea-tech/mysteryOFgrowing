# I pezzi della Luna Storta, su un foglio 1200x1200 ciascuno: il chiodo che regge tutto, la Terra che guarda, la casa, chi e' scivolato, quello che e' scivolato. python3 luna_pezzi.py nome...
import sys
from rilievo import *
from foglia import *
from lumacosmo import riempi
from fumetto import salva,nuovo
rm_=lambda s,q:rumore((N,N),s,q)
def posa(C,m,w=18,seme=1,omb=(10,18,14,.6)):return (ombra(m,*omb) if omb else '')+contorno(m,w,seme)+immagine(C,m,1)
def fa(H,m,p,seme,w=16,om=(10,18,14,.6),base=.34,forza=.60,bagno=.18,luc=22,viola=.14,cavo=.032,terra=0,**q):   # luce fredda da in alto a sinistra; terra = il riverbero azzurro dell'occhio, da destra
    H=riempi(H,m);C=luci(H,p,base=base,forza=forza,cavo=cavo,bagno=bagno,luc=luc,viola=viola,seme=seme,grana=.010,**q)
    if terra:nx,ny,nz=normali(sfoca(H,2.5));k=np.clip((nx*.85-ny*.35-.40)/.5,0,1)[...,None]*terra;C=1-(1-C)*(1-k*esa('#6fc4ff'))
    return posa(C,m,w,seme,om)
def tubi(P,W,p,seme,w=14,om=(6,10,8,.55),segna=None,**q):   # tubo con le sue cose sopra
    H,m,t,u=tubo_h(P,W);H=np.maximum(H,0)
    if segna:H=H+segna(t,u,m)
    return fa(H+rm_(6,seme)*.7,m,p,seme+1,w,om,**q)
def lun(P):C=cr(P,False);return sum(math.dist(a,b) for a,b in zip(C,C[1:]))
CANAPA=('#ecd2a2','#9c7648','#33200f')
def corda(P,w,seme,om=(6,12,9,.6),ink=13,passo=2.1,capi=0,**q):   # canapa ritorta: tre trefoli
    L=lun(P);H,m,t,u=tubo_h(P,(lambda t:w) if not callable(w) else w);H=np.maximum(H,0);f=t*L/(w*passo if not callable(w) else w(.5)*passo)-u*.55;g=np.abs(np.mod(f*3/1.,1)-.5)*2
    H=H*.72+np.sqrt(np.clip(1-g*g,0,1))*(.24*(w if not callable(w) else w(.5)))+np.cos((f*3*2+u*3)*np.pi*3)*1.1
    return fa(H+rm_(2.4,seme)*.8,m,fondi(CANAPA,('#c8a070','#6a4a34','#1e120e'),np.clip(rm_(40,seme+1)*.4+.3,0,1)),seme+2,ink,om,base=.32,forza=.64,bagno=0,**q)
FERRO=('#b4b0c8','#575266','#16111e');RUGG=('#d8824a','#7a3a20','#240f10')
SANG=('#ff6a72','#a01a34','#2a0412')
# ═══ IL CHIODO. La punta sta nella pelle in (780,400); viene verso di noi in basso a sinistra
DX,DY=-.70,.714
def chiodo():
    s='';WX,WY=800,330;nx,ny=-DY,DX;Q=random.Random(6);pt=lambda d,o=0:(WX+DX*d+nx*o,WY+DY*d+ny*o)
    # il cielo si e' strappato: lembi a punta, tirati in basso dal peso, e sotto il vivo
    st=[];n=7
    for i in range(n):
        a=math.radians(i*360/n+Q.uniform(-9,9)-80);l=Q.uniform(112,150)*(1.15 if math.sin(a)>.2 else 1);st+=[(WX+math.cos(a)*l,WY+math.sin(a)*l*.86),(WX+math.cos(a+math.pi/n)*Q.uniform(76,92),WY+math.sin(a+math.pi/n)*Q.uniform(64,80))]
    m=masc(cr(st,True,6));r=np.hypot((XX-WX)/110,(YY-WY)/94);H=-sm(1.15,.35,r)*70+rm_(9,5)*3+rm_(4,6)*1.6;s+=immagine(luci(riempi(H,m),fondi(('#d84a58','#7a1428','#1c040c'),('#3a0814','#140208','#040002'),sm(1.0,.45,r)),base=.40,forza=.60,cavo=.03,bagno=.8,luc=24,seme=7,viola=0),m)+brush(cr(st,True,6),9,.05,.05,INK)
    for i,(x,y,l,w) in enumerate(((752,424,360,28),(806,430,560,36),(846,420,250,24),(878,396,430,24),(722,392,170,20))):   # il cielo sanguina, e nel sangue ci sono le stelle
        P=[(x,y-56),(x-4,y+l*.3),(x+5,y+l*.65),(x+1,y+l)];f=lambda t,w=w:w*(1.15-.72*sm(0,.25,t)+.55*math.exp(-((t-.955)/.05)**2))
        s+=tubi(P,f,SANG,60+i*3,11,(8,12,9,.5),base=.32,bagno=1.,luc=26,viola=0);s+=f'<circle cx="{x-w*.12:.0f}" cy="{y+l*.94:.0f}" r="{w*.10:.1f}" fill="#fff4e0"/>'
    # il gambo: ferro battuto a quattro facce, sottile alla punta
    P=[pt(-14),pt(170),pt(350),pt(540)];w=lambda t:50+34*t;Hs,ms,t,u=tubo_h(P,w);q=rm_(18,30);Hs=np.where(ms>.01,np.where(u<-.05,26+u*40,26-u*30)*1.2,0)+q*2.4+rm_(5,31)*1.4+sfoca(np.abs(rm_(24,32)),3)*4;ru=np.clip(rm_(34,33)*.55+.40,0,1);p=fondi(FERRO,RUGG,ru);cola=np.clip(.17+.30*np.sin(u*9+1)*np.cos(u*4)+.05*rm_(14,34),.05,.5);p=fondi(p,SANG,sm(.03,-.03,t-cola));Hs=Hs+sm(.02,-.04,t-cola)*7
    s+=fa(Hs,ms,p,35,15,(20,30,18,.65),bagno=.32+.7*sm(.03,-.03,t-cola),luc=20,terra=.25)
    for d,l,o in((120,90,14),(410,90,20),(230,60,-16),(440,60,-22),(180,50,8)):s+=brush([pt(d,o),pt(d+l*.5,o+3),pt(d+l,o)],6,.2,.8,INK,.85)
    # quattro giri di corda e il nodo
    mg=tubo_h([pt(200),pt(420)],lambda t:84+8*t)[1];rh=nuovo();s+=f'<mask id="r{rh}" maskUnits="userSpaceOnUse" x="0" y="0" width="1200" height="1200">'+immagine(np.ones((N,N,3),np.float32),np.clip(sfoca(mg,5)*2.2,0,1))+f'</mask><g mask="url(#r{rh})">'+''.join(corda([pt(d-34,70),pt(d-4,36),pt(d+10,0),pt(d+14,-36),pt(d+4,-70)],38,50+i*5,(6,12,9,.7),11) for i,d in enumerate((262,292,322,352)))+'</g>'
    kx,ky=pt(312,-66)
    s+=corda([(kx-56,ky-26),(kx-16,ky-48),(kx+36,ky-28),(kx+48,ky+18),(kx+12,ky+46),(kx-34,ky+36),(kx-50,ky+4)],42,80,(10,18,14,.7),12)+corda([(kx-44,ky+30),(kx-4,ky+4),(kx+40,ky-20)],42,86,(6,12,9,.7),12)
    for i,(dx,dy) in enumerate(((36,66),(58,48),(16,78))):s+=brush([(kx+8,ky+36),(kx+8+dx*.6,ky+38+dy*.6),(kx+8+dx,ky+34+dy)],11,.05,.8)+brush([(kx+8,ky+36),(kx+8+dx*.6,ky+37+dy*.6),(kx+8+dx,ky+34+dy)],5.5,.05,.8,'#cfa66c')
    # la testa: un disco di ferro spesso, visto di tre quarti, ammaccato dalle martellate
    cx,cy=pt(560);a=(XX-cx)*DX+(YY-cy)*DY;b=(XX-cx)*nx+(YY-cy)*ny;RA,RB=74.,150.;an=np.arctan2(a/RA,b/RB);bo=1+.030*np.sin(an*3+1)+.022*np.sin(an*7+2)+.012*np.sin(an*13)
    disco=lambda s0:np.clip((1-np.hypot((a+s0)/RA,b/RB)/bo)*RA+.5,0,1);md=np.max([disco(46),disco(34),disco(22),disco(11)],0);s+=fa(b*.16+rm_(11,60)*3+rm_(4,61)*1.6,md,fondi(FERRO,RUGG,np.clip(.62+rm_(26,62)*.45,0,1)),63,16,(18,32,20,.7),base=.18,forza=.46,terra=.35)
    mt=disco(0);r=np.hypot(a/RA,b/RB)/bo;Ht=-a*.10-b*.10+sfoca(np.abs(rm_(24,64)),4)*8+rm_(5,65)*1.5+7*np.exp(-((r-.90)/.07)**2)-sm(.93,1.02,r)*14
    for u,v,k in((.10,-.05,1.),(-.36,.20,.8),(.46,.26,.7),(-.10,.44,.6),(-.62,-.16,.6)):q=np.hypot((b/RB-u)/.20/k,(a/RA-v)/.30/k);Ht+=-9*k*np.exp(-q**2)+5*k*np.exp(-((q-1.25)/.4)**2)
    s+=fa(Ht,mt,fondi(FERRO,RUGG,np.clip(rm_(20,66)*.42+.12+.75*sm(.72,1.,r),0,1)),67,13,None,base=.46,forza=.70,bagno=.45,luc=16,terra=.3)
    hp=lambda u,v:(cx+nx*u*RB+DX*v*RA,cy+ny*u*RB+DY*v*RA)
    for i in range(24):g=.25+i*.105;s+=brush([hp(math.cos(g)*.95,math.sin(g)*.95),hp(math.cos(g+.03)*.84,math.sin(g+.03)*.82),hp(math.cos(g+.06)*(.74+.05*math.sin(i*2)),math.sin(g+.06)*(.70+.05*math.sin(i*2)))],5.5,.03,.9,INK,.9)
    for L in([(-.96,-.20),(-.70,-.10),(-.62,.10),(-.40,.16)],[(.40,-.88),(.30,-.60),(.40,-.40)],[(.05,.10),(.16,.02),(.30,.10)]):s+=brush([hp(*q) for q in L],6,.05,.7,INK,.9)
    return s
# ═══ LA TERRA E' UN OCCHIO, e guarda qui
SGU=((.17,.27),(-.12,.46),(.27,.41),(.47,.30),(.03,.07))   # dove guarda: riposo, le tre colonne di vasi, dritto verso di te
def occhio(k=0):
    s='';cx,cy,R_=520.,660.,330.;Q=random.Random(3)
    # il nervo: si perde nel cielo
    P=[(360,430),(290,330),(230,250),(150,190),(120,110),(60,60)]
    for i,(o,w,a) in enumerate(((-34,40,.85),(30,36,.7),(0,64,1.))):s+=tubi([(x+o*(1-.4*k)+9*math.sin(k*3+i),y+o*.7) for k,(x,y) in enumerate(P)][:4+(i>0)*1+(i>1)],lambda t,w=w:w*(1.5-1.38*t**.85),('#f0a0a4','#a04258','#3a0f22'),100+i*4,13,(8,14,12,.5),lambda t,u,m:np.cos(t*70+u*3)*2.2,bagno=.5,terra=0)
    r=np.hypot(XX-cx,YY-cy)/R_;m=np.clip((1-r)*R_+.5,0,1);z=np.sqrt(np.clip(1-r*r,0,1));H=z*R_*.82
    # l'iride guarda in basso a sinistra
    ix,iy=SGU[k];vx,vy=(XX-cx)/R_,(YY-cy)/R_;iz=math.sqrt(1-ix*ix-iy*iy);c=vx*ix+vy*iy+z*iz;g=np.arccos(np.clip(c,-1,1));an=np.arctan2(vy-iy,vx-ix);RI_=.66
    iri=sm(RI_+.012,RI_-.012,g+.012*np.sin(an*17));pup=sm(.232,.212,g+.0025*np.sin(an*9))
    ter=rm_(74,7)+.55*rm_(28,8)+.22*rm_(11,9);kt=sm(.30,.42,ter)*sm(.24,.34,g);H+=kt*7+rm_(5,10)*.5*kt
    p=fondi(('#fff6ea','#d8c8c4','#6a5470'),('#f0b0a8','#b06a78','#4a2440'),np.clip(sm(.62,1.05,r)*.8+.25*rm_(40,11),0,1))
    fib=.5+.5*np.sin(an*58+6*np.sin(an*7)+g*9);p=fondi(p,fondi(('#bff0ff','#2f86c8','#0c2a5a'),('#6ac4f0','#1c5a9c','#08183c'),np.clip(fib*.7+.3*sm(.45,.62,g),0,1)),iri)
    p=fondi(p,fondi(('#c8d88a','#5a7a3c','#1c2c1a'),('#e8c088','#a0683c','#3a1e16'),np.clip(.5+.5*rm_(38,12),0,1)),kt*(.45+.55*iri)*sm(1.02,.9,r));p=fondi(p,('#1a2038','#070816','#020208'),pup)
    H-=pup*10;notte=sm(.52,.98,vx*.66+vy*.52+.16*(1-z));C=luci(H,p,base=.40,forza=.58,cavo=.010,bagno=.55,luc=34,viola=.10,seme=13,grana=.008);C=C*(1-.80*notte[...,None])+esa('#0a0a22')*notte[...,None]*.5
    nu=sm(.55,1.1,rm_(26,14)*.6+.8*np.sin(vy*9+vx*3+rm_(60,15)*1.2))*(1-notte)*.72*m*(1-pup*.6);C=C*(1-nu[...,None])+esa('#fbf8ff')*nu[...,None]
    s+=posa(C,m,17,16,(16,26,26,.45))
    # capillari: dal bordo verso l'iride
    for i in range(17):
        a=i*.37+Q.uniform(-.1,.1);k=Q.uniform(.62,.80);pt=lambda q,d=0:(cx+math.cos(a+d)*R_*q,cy+math.sin(a+d)*R_*q);d=0;L=[]
        for q in np.linspace(.985,k,6):d+=Q.uniform(-.07,.07);L.append(pt(q,d))
        dd=math.hypot((L[-1][0]-cx)/R_-ix*.9,(L[-1][1]-cy)/R_-iy*.9)
        if dd<.60:continue
        s+=brush(L,8,.02,.8,'#9a1f34',.9)+brush([L[2],((L[2][0]+L[4][0])/2+14,(L[2][1]+L[4][1])/2-10),(L[4][0]+22,L[4][1]-16)],4.6,.02,.8,'#b02a3e',.85)
    # l'orlo dell'iride e il tratteggio nella notte
    P=[]
    for q in np.linspace(0,2*math.pi,60):   # cerchio sulla sfera
        e1=(iz,0,-ix);l=math.hypot(*e1[::2]);e1=(iz/l,0,-ix/l);e2=(-ix*iy/l,l,-iy*iz/l) ;v=[math.cos(RI_)*n+math.sin(RI_)*(math.cos(q)*a+math.sin(q)*b) for n,a,b in zip((ix,iy,iz),e1,e2)];P.append((cx+v[0]*R_,cy+v[1]*R_))
    s+=brush(P+P[:2],9,.05,.05,INK,.9)
    for i in range(46):
        a=-.42+i*.043;q0=.985;l=.16+.16*math.sin((i+2)/48*math.pi)+Q.uniform(-.03,.03);s+=brush([(cx+math.cos(a)*R_*q0,cy+math.sin(a)*R_*q0),(cx+math.cos(a-.03)*R_*(q0-l*.5),cy+math.sin(a-.03)*R_*(q0-l*.5)),(cx+math.cos(a-.08)*R_*(q0-l),cy+math.sin(a-.08)*R_*(q0-l))],6.5,.02,.92)
    for i in range(26):   # di notte si vedono le luci delle citta'
        a,q=Q.uniform(-.15,1.35),Q.uniform(.80,.94);x,y=cx+math.cos(a)*R_*q,cy+math.sin(a)*R_*q;s+=sf(x,y,9,9,'#ffb850',.5,0)+f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{Q.uniform(2.6,4.6):.1f}" fill="#ffe2a0"/>'
    s+=sf(cx-150,cy-170,62,34,'#ffffff',.85,1)+sf(cx-128,cy+30,20,14,'#ffffff',.9,0)
    return s
# ═══ LA CASA: un modulo caduto male, rattoppato, con la stufa accesa. Le finestre sono occhi
ROT=math.radians(-6)
def T(x,y):x-=600;y-=1000;return (600+x*math.cos(ROT)-y*math.sin(ROT),1000+x*math.sin(ROT)+y*math.cos(ROT))
TT=lambda P:[T(*p) for p in P]
ORO=('#ffe2a4','#c07a34','#3a1a14');LAM=('#dfe0ea','#84859e','#26243e');LEGNO=('#c89a78','#74503f','#2a1820');BIAN=('#f4efe2','#a8a2ae','#363048')
def piastra(P,p,seme,w=13,tond=0,om=(6,10,8,.5),gob=0,rug=0,**q):   # lamiera: piatta, ammaccata, chiodata a mano
    P=TT(P);m=masc(cr(P,True) if tond else P);H=rm_(26,seme)*(5+gob)+rm_(4,seme+1)*.8;H+=np.clip(sfoca(m,7)*2-1,0,1)*12
    if rug:p=fondi(p,RUGG,np.clip(rm_(34,seme+2)*.55+rug+.4*sm(.9,.5,sfoca(m,12)),0,1))
    return fa(H,m,p,seme+3,w,om,**q)
def rivetti(L,r=6):return ''.join(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r+3}" fill="{INK}"/><circle cx="{x-1.2:.1f}" cy="{y-1.6:.1f}" r="{r-1}" fill="#cfcad8"/>' for x,y in TT(L))
def asta(P,w,p,seme,ink=12,om=(6,10,8,.5),**q):return tubi(TT(P),(lambda t:w) if not callable(w) else w,p,seme,ink,om,**q)
def casa():
    s='';Q=random.Random(8)
    # i piedi di dietro
    s+=asta([(400,770),(330,960)],20,LAM,200,11,terra=.2)+asta([(800,770),(880,950)],20,LAM,203,11,terra=.2)
    # il camino e il fumo
    s+=asta([(716,330),(722,250),(708,196),(724,140)],54,('#b8a8a8','#6a5458','#1e1420'),206,14,None,segna=lambda t,u,m:9*np.exp(-((t-.36)/.02)**2)+9*np.exp(-((t-.72)/.02)**2)+rm_(8,209)*1.4)
    s+=piastra([(668,150),(676,122),(722,104),(772,118),(782,146),(724,158)],('#c8b4ac','#6a5058','#1c1220'),210,13,1,rug=.4)
    # parabola fatta con un coperchio
    s+=asta([(462,330),(452,256),(430,214)],15,LAM,215,11)
    cx,cy=T(404,196);a=math.radians(-28);u=((XX-cx)*math.cos(a)+(YY-cy)*math.sin(a))/112,(-(XX-cx)*math.sin(a)+(YY-cy)*math.cos(a))/66;r=np.hypot(*u);m=np.clip((1-r)*66+.5,0,1);s+=fa(-np.sqrt(np.clip(1-r*r,0,1))*54+8*np.exp(-((r-.93)/.06)**2)+rm_(12,216)*2,m,fondi(BIAN,RUGG,np.clip(rm_(26,217)*.5+.15,0,1)),218,15,base=.40)
    b=T(352,150);s+=asta([(404,196),(356,152)],10,LAM,219,9,None)+f'<circle cx="{b[0]:.0f}" cy="{b[1]:.0f}" r="17" fill="{INK}"/><circle cx="{b[0]-2:.0f}" cy="{b[1]-3:.0f}" r="9" fill="#d84a3c"/>'
    # lo stadio di sotto: stagnola d'oro spiegazzata
    P=TT([(322,650),(430,612),(770,612),(878,650),(890,806),(776,850),(424,850),(310,806)]);m=masc(P);g,i=squame(46,220,1.3,1.,.6);n1=np.abs(rm_(24,221));H=(sfoca(g,2)*13+(i-.5)*16)*.8+sfoca(n1,2)*11+rm_(7,222)*2.4;H-=(XX-600)**2/3400;x_=XX*math.cos(-ROT)-(YY)*math.sin(-ROT);H+=np.where(x_>775,-(x_-775)*.8,0)+np.where(x_<425+50,(x_-475)*.5,0)
    s+=fa(H,m,fondi(ORO,('#e8b088','#8a4a3a','#2a1018'),np.clip(rm_(60,223)*.4+.3,0,1)),224,17,base=.36,forza=.66,bagno=.75,luc=14,terra=.3)
    for A,B in(((430,616),(424,846)),((770,616),(776,846))):s+=brush(TT([A,((A[0]+B[0])/2+4,(A[1]+B[1])/2),B]),9,.1,.1,INK,.9)
    for k in range(20):   # ombra a tratti sul lato destro
        y=632+k*11;s+=brush(TT([(884+k*.2,y),(846,y+7),(800+Q.uniform(0,24),y+11)]),6,.03,.9)
    # lo stadio di sopra: la testa
    P=[(392,612),(352,506),(374,392),(468,306),(732,306),(826,392),(848,506),(808,612)];Tm=TT(P);m=masc(Tm);H=rm_(40,230)*6+rm_(5,231)*1.2;xx,yy=T(0,0);x0=(XX-600)*math.cos(-ROT)-(YY-1000)*math.sin(-ROT)+600;y0=(XX-600)*math.sin(-ROT)+(YY-1000)*math.cos(-ROT)+1000
    H+=np.where(x0<468,-(468-x0)*.75,0)+np.where(x0>732,-(x0-732)*.75,0)+np.where(y0<392,-(392-y0)*.55,0);H=sfoca(H,2)
    s+=fa(H,m,fondi(LAM,RUGG,np.clip(rm_(44,232)*.5+.16+.5*sm(560,612,y0),0,1)),233,18,base=.36,forza=.60,bagno=.25,luc=16,terra=.35)
    for L in([(468,308),(470,392),(452,500),(464,610)],[(732,308),(730,392),(748,500),(736,610)],[(374,394),(468,392),(600,396),(732,392),(824,394)]):s+=brush(TT(L),7.5,.05,.05,INK,.9)
    # toppe
    s+=piastra([(372,520),(448,508),(462,590),(400,602)],LEGNO,240,11,gob=1)+rivetti([(386,532),(438,524),(448,582),(406,590)],5)+piastra([(752,404),(808,410),(828,470),(760,462)],('#b8c8c0','#5a7a78','#1c2c34'),244,11,rug=.3)+rivetti([(764,416),(800,420),(814,460),(768,452)],5)+piastra([(560,318),(660,314),(668,372),(566,378)],('#d8a878','#8a5a3c','#2c1618'),248,11,rug=.5)+rivetti([(574,330),(648,326),(654,362),(578,366)],5)
    # finestre a triangolo: due occhi accesi, con le sopracciglia di lamiera
    for k in(-1,1):
        X=lambda P:[(600+k*(x-600),y) for x,y in P];E=X([(482,424),(574,440),(552,506),(512,508)]);F_=X([(464,406),(590,430),(560,524),(500,526)]);s+=piastra(F_,('#b0a0a8','#5c4854','#1a1020'),252+k,13,om=(6,10,8,.6));e=TT(E);me=masc(cr(e,True,3));cx,cy=sum(a for a,_ in e)/4,sum(b for _,b in e)/4;l=np.clip(.95-np.hypot(XX-cx,YY-cy)/86+.05*rm_(9,256),0,1);s+=posa(rampa(('#fff4b8','#ffa82e','#a03a10'),l),me,11,257,None)
        s+=brush(TT(X([(528,430),(530,470),(532,508)])),8,.05,.05)+brush(TT(X([(494,466),(530,470),(566,474)])),7,.05,.05)
        s+=piastra(X([(446,398),(456,374),(600-10,410),(600-12,436)]),LAM,260+k,12,om=(4,16,9,.75),rug=.3)
    ombra_=TT([(640,506),(640,474),(650,452),(664,446),(678,454),(684,478),(686,506)]);s+=shape(ombra_,'#3a120c')   # c'e' qualcuno alla finestra
    # il portello: la bocca, socchiusa, e la luce che esce
    P=TT([(536,540),(664,540),(676,618),(664,660),(536,660),(524,618)]);m=masc(cr(P,True,3));l=np.clip(.85-np.abs(XX-T(560,600)[0])/90,0,1);s+=posa(rampa(('#fff0b0','#ff9a28','#6a1c0c'),l),m,15,265,None)
    s+=piastra([(572,538),(668,532),(682,616),(670,668),(580,664),(568,610)],('#a8a4b8','#585470','#18142a'),267,13,1,om=(6,12,12,.7),rug=.3)+rivetti([(590,554),(652,550),(660,650),(594,648)],5);x,y=T(628,604);s+=f'<circle cx="{x:.0f}" cy="{y:.0f}" r="21" fill="none" stroke="{INK}" stroke-width="15"/><circle cx="{x:.0f}" cy="{y:.0f}" r="21" fill="none" stroke="#c89a5a" stroke-width="6"/>'+brush([(x-20,y-6),(x,y),(x+20,y+6)],6,.05,.05)
    # le zampe davanti, i tiranti e i piatti
    for A,B,C,k in(((338,700),(120,1040),(330,836),1),((862,700),(1078,980),(872,836),2)):
        s+=asta([C,((C[0]+B[0])/2,(C[1]+B[1])/2),((A[0]*.25+B[0]*.75),(A[1]*.25+B[1]*.75))],19,LAM,270+k*7,12,terra=.2)+asta([A,((A[0]+B[0])/2,(A[1]+B[1])/2),B],lambda t:42-14*t,fondi(ORO,('#b8763a','#6a3420','#1e0c12'),np.clip(rm_(20,271)*.5+.4,0,1)),272+k*7,14,terra=.3,segna=lambda t,u,m:6*np.exp(-((t-.55)/.012)**2)+6*np.exp(-((t-.60)/.012)**2)+np.abs(rm_(8,275))*3)
    sc=[(568,850),(560,950),(554,1036)];s+=asta(sc,16,LAM,290,11)+asta([(632,850),(636,950),(642,1036)],16,LAM,292,11)
    for k in range(6):y=868+k*30;s+=asta([(566-k*2,y),(634+k*1.4,y-2+(4 if k==3 else 0))],11,LAM,294+k*2,9,(3,8,5,.6))
    # la zeppa sotto la zampa di sinistra: pietre piatte e un libro
    for k,(x,y,l,h,p) in enumerate(((96,1156,176,34,('#cfd2ea','#767aa4','#24244a')),(108,1118,150,30,('#b8bcd8','#646892','#1e1e40')),(100,1086,132,26,('#c85a4a','#7a2430','#240a14')))):
        P=[(x-l/2,y),(x-l*.44,y-h*.9),(x,y-h*1.05),(x+l*.45,y-h*.95),(x+l/2,y-h*.1),(x+l*.44,y+h*.12),(x-l*.4,y+h*.14)];m=masc(cr(P,True,4) if k<2 else [(x-l/2,y),(x-l/2+4,y-h),(x+l/2,y-h+3),(x+l/2-2,y+2)]);s+=fa(gonfia(m,16,300)+rm_(9,300+k)*3,m,p,304+k,14)
        if k==2:s+=''.join(brush([(x+l*.30,y-h+5+q*6),(x+l*.48,y-h+6+q*6)],3,.05,.05,'#f0e2c0') for q in range(3))
    for x,y,k in((112,1052,0),(1088,984,1)):
        x,y=T(x,y) if k else (x-8,y);r=np.hypot((XX-x)/78,(YY-y)/26);m=np.clip((1-r)*26+.5,0,1);H=np.sqrt(np.clip(1-r*r,0,1))*20+rm_(9,310)*1.6;s+=fa(H,m,fondi(ORO,RUGG,np.clip(rm_(20,311)*.5+.4,0,1)),312+k,15,(8,14,10,.7),base=.40,terra=.3)
    # una catena la tiene dalla parte alta
    A,B=T(874,672),(1176,936);n=17
    for i in range(n):t=i/(n-1);x=A[0]+(B[0]-A[0])*t;y=A[1]+(B[1]-A[1])*t+26*math.sin(t*math.pi);a=math.degrees(math.atan2(B[1]-A[1]+26*math.pi*math.cos(t*math.pi),B[0]-A[0]));ry=(11,4)[i%2];s+=f'<g transform="translate({x:.1f} {y:.1f}) rotate({a:.1f})"><ellipse rx="15" ry="{ry}" fill="none" stroke="{INK}" stroke-width="13"/><ellipse rx="15" ry="{ry}" fill="none" stroke="#b8a8a8" stroke-width="4.500"/></g>'
    s+=tubi([(1176,900),(1170,980)],lambda t:30*(1-.4*t),FERRO,330,13)
    return s
# ═══ CHI E' SCIVOLATO: nella buca, con una mano ancora fuori
TUTA=('#f4ecdc','#a69ca6','#2e2840')
def caduto():
    s='';Q=random.Random(4)
    # spalle e petto, che spariscono nel buio
    P=[(196,900),(250,812),(360,772),(520,770),(640,800),(700,880),(716,1010),(690,1100),(220,1100),(180,1000)];m=masc(cr(P,True));H=gonfia(m,90,1500)
    for q in([(250,840),(330,900),(340,1010)],[(620,830),(590,900),(600,1000)],[(300,930),(430,960),(560,930)]):solco(H,q,14,20,10,.2,.3)
    fu=sm(1070,860,YY+rm_(40,400)*14);s+=contorno(m,17,407)+immagine(fa_C(H+rm_(14,401)*3+rm_(5,408)*1.4,m,TUTA,402)*(.18+.82*fu[...,None]),m)+''.join(brush([(x,y),(x+dx*.5,y+46),(x+dx,y+100)],9,.05,.8) for x,y,dx in((300,850,20),(360,880,10),(560,860,-16),(500,900,-4)))+''.join(brush([(214+k*9,930-k*20),(250+k*9,944-k*18),(292+k*8,950-k*16)],7,.03,.9) for k in range(8))
    # il braccio: su per la parete, fino all'orlo
    P=[(600,900),(690,800),(790,690),(880,600),(960,560)];L=lun(P);Hb,mb,t,u=tubo_h(P,lambda t:176-54*t+10*math.sin(t*19));Hb=np.maximum(Hb,0)*.86;v=t*L/36+.35*u*u+rm_(30,403)*.12;Hb+=(np.abs(np.mod(v,1)-.5)*2)**.7*13*sm(.02,.12,t)*sm(.93,.84,t)+rm_(9,404)*2;fb=sm(930,800,YY-(XX-600)*.2)
    s+=fa(Hb,mb,fondi(TUTA,('#c8a890','#7a5a5a','#2a1828'),np.clip(rm_(50,405)*.45+.25,0,1)),406,17,(14,24,18,.65),terra=.35)
    C=cr(P,False)
    for i in range(1,int(L/36)-1):   # le pieghe del soffietto
        a=at(C,i*36/L);b=at(C,min(1,i*36/L+.02));dx,dy=b[0]-a[0],b[1]-a[1];l=math.hypot(dx,dy) or 1;nx,ny=-dy/l,dx/l;w=(176-54*i*36/L)/2*.94;s+=brush([(a[0]+nx*w,a[1]+ny*w),(a[0]+nx*w*.4+dx/l*12,a[1]+ny*w*.4+dy/l*12),(a[0]-nx*w*.35+dx/l*10,a[1]-ny*w*.35+dy/l*10)],8,.03,.85,INK,.9)
    s+=tubi([(952,508),(976,556),(986,612)],lambda t:36,('#e8a070','#a04a30','#36121a'),410,14,terra=.3)   # l'anello del polso
    # la mano: il guanto e' strappato, le dita sono rimaste senza niente
    G=[(962,506),(1010,476),(1060,468),(1082,500),(1088,560),(1076,618),(1030,640),(978,618)];m=masc(cr(G,True));H=gonfia(m,46,700)
    for y in(514,552,590):solco(H,[(1090,y),(1050,y+2),(1010,y+6)],6,10,5,.1,.5)
    s+=fa(H+rm_(6,412)*1.4,m,TUTA,413,16,(10,20,14,.7),terra=.3)
    for j in range(4):
        y=486+j*42;P=[(1056,y+6),(1098,y-18+j*2),(1136,y-8+j*2),(1160,y+10)]
        s+=tubi(P[:2]+[(1112,y-16+j*2)],lambda t:44-6*t,TUTA,416+j*5,13,(6,12,8,.6))+tubi([(1106,y-15+j*2),(1136,y-10+j*2),(1160,y+12)],lambda t:22*(.8+.35*math.exp(-(t/.14)**2)+.30*math.exp(-((t-.52)/.12)**2)-.35*max(0,t-.7)),('#fbf2d8','#b8a282','#4a3640'),418+j*5,11,(6,12,8,.65))
        s+=brush([(1084,y-26+j*2),(1100,y-6+j*2),(1098,y+10+j*2)],7,.1,.3)
        for q in range(4):s+=brush([(1108+q*3,y-24+j*2+q*10),(1118+q*2,y-22+j*2+q*9)],5,.05,.8,'#d8ccc4')   # fili del guanto
    s+=tubi([(1010,630),(1050,662),(1094,664)],lambda t:44-10*t,TUTA,440,13,(6,12,8,.6))+tubi([(1086,663),(1120,662),(1140,676)],lambda t:22-8*t,('#fbf2d8','#b8a282','#4a3640'),443,11,(6,12,8,.6))
    # il casco
    cx,cy=430.,610.;r=np.hypot((XX-cx)/214,(YY-cy)/208);m=np.clip((1-r)*208+.5,0,1);H=np.sqrt(np.clip(1-r*r,0,1))*170+rm_(26,450)*3+rm_(5,451)*.7
    s+=tubi([(262,760),(350,806),(440,816),(530,800),(612,744)],lambda t:44,('#e8a070','#a04a30','#36121a'),446,15,(6,16,12,.6),terra=.3)
    s+=fa(H,m,fondi(BIAN,('#d8b8a0','#8a6a6a','#2c1c2e'),np.clip(rm_(44,452)*.5+.2,0,1)),453,18,(14,26,22,.6),bagno=.45,luc=26,terra=.5)
    vx,vy=404,624;V=[(262,612),(276,540),(330,496),(410,482),(490,496),(540,546),(548,622),(524,700),(462,746),(388,752),(318,726),(276,676)];ms=masc(cr(V,True));s+=fa(gonfia(np.clip(sfoca(ms,9)*4-.25,0,1),14,200),np.clip(sfoca(ms,9)*5-.3,0,1),FERRO,455,12,None,bagno=.4,luc=18)+posa(np.zeros((N,N,3),np.float32)+esa('#0b0612'),ms,8,456,None)
    # il teschio dentro
    t_=masc(cr([(300,600),(306,546),(350,512),(410,502),(470,514),(512,552),(518,606),(502,650),(486,672),(480,716),(440,736),(384,738),(340,720),(330,676),(310,650)],True));H=gonfia(t_,78,1200)
    for x in(356,456):bozza(H,x,606,36,34,-70,0,3.2)
    H-=masc(cr([(394,664),(406,632),(420,664),(407,672)],True))*24;bozza(H,356,558,40,14,14,-6);bozza(H,456,558,40,14,14,6);solco(H,[(340,686),(406,696),(474,684)],7,16,4,.1,.1);bozza(H,330,668,18,24,-16);bozza(H,486,664,18,24,-16)
    s+=fa(H+rm_(7,457)*1.2,t_*ms,('#fbf2d8','#b0997c','#3c2a36'),458,9,None,base=.26,forza=.60,terra=.4)
    for x in(356,456):s+=sf(x,608,28,27,'#07030a',.96,1)+sf(x+4,614,8,8,'#7fd8ff',.95,1)+f'<circle cx="{x+4}" cy="614" r="4.500" fill="#dff6ff"/>'
    s+=shape([(396,664),(406,636),(418,664),(407,670)],'#0c050c')
    for i in range(8):x=346+i*17.5;y=690+6*math.sin(i/7*math.pi);s+=brush([(x,y-13),(x+1,y),(x,y+15)],5,.1,.2)
    s+=brush([(336,688),(406,698),(478,686)],6,.1,.1)
    for q in([(452,510),(440,534),(456,552),(446,574)],[(456,552),(474,560)]):s+=brush(q,5.5,.05,.8)
    # il vetro rotto: schegge rimaste nell'orlo
    for P in([(262,612),(276,540),(330,496),(318,548),(296,560),(300,600)],[(548,622),(540,546),(506,508),(512,560),(536,584),(522,612)],[(276,676),(318,726),(388,752),(352,718),(330,716),(306,680)],[(462,746),(524,700),(540,650),(512,684),(500,706),(476,718)]):s+=shape(P,'#a8dcff',f'opacity=".34"',0)+brush(P[:3][::-1]+[],0.1,.1,.1)+''.join(brush([P[i],((P[i][0]+P[i+1][0])/2,(P[i][1]+P[i+1][1])/2),P[i+1]],4.4,.1,.1,'#e6f6ff',.9) for i in range(2,5))
    s+=sf(330,470,56,22,'#fffdf4',.9,1)+brush([(250,540),(270,480),(318,438)],12,.3,.4,'#fffdf4',.8)
    for a in range(18):   # tratteggio nel lato in ombra
        g=-.55+a*.105;s+=brush([(cx+214*.97*math.cos(g),cy+208*.97*math.sin(g)),(cx+214*.86*math.cos(g+.04),cy+208*.86*math.sin(g+.04)),(cx+214*(.74+.04*math.sin(a*2))*math.cos(g+.09),cy+208*(.74+.04*math.sin(a*2))*math.sin(g+.09))],7,.03,.9)
    s+=tubi([(232,690),(150,740),(120,840),(170,960)],lambda t:46-8*t,('#8a8aa8','#40405e','#121022'),470,14,(8,14,10,.6),lambda t,u,m:np.cos(t*150)*4)   # il tubo dell'aria
    return s
def fa_C(H,m,p,seme,**q):return luci(riempi(H,m),p,base=.30,forza=.58,cavo=.03,seme=seme,viola=.14,**q)
# ═══ QUELLO CHE E' SCIVOLATO: una lapide, uno stivale, una sveglia, un pezzo di qualcuno
LET={'T':[[(0,0),(1,0)],[(.5,0),(.5,1)]],'O':[[(.5,0),(.05,.3),(.05,.7),(.5,1),(.95,.7),(.95,.3),(.5,0)]],'R':[[(0,0),(0,1)],[(0,0),(.8,.05),(.85,.42),(0,.5)],[(.35,.5),(1,1)]],'N':[[(0,1),(0,0)],[(0,0),(.95,1)],[(.95,1),(.95,0)]],'S':[[(.95,.1),(.4,0),(.05,.25),(.5,.5),(.95,.75),(.6,1),(.02,.9)]],'U':[[(0,0),(.03,.75),(.5,1),(.92,.75),(.95,0)]],'B':[[(0,0),(0,1)],[(0,0),(.75,.08),(.7,.44),(0,.5)],[(0,.5),(.9,.6),(.8,.95),(0,1)]],'I':[[(.5,0),(.5,1)]],'E':[[(.9,0),(0,0),(0,1),(.9,1)],[(0,.5),(.7,.48)]],'D':[[(0,0),(0,1)],[(0,0),(.7,.12),(.9,.5),(.7,.9),(0,1)]],'P':[[(0,0),(0,1)],[(0,0),(.85,.08),(.8,.46),(0,.54)]],'G':[[(.95,.12),(.5,0),(.05,.3),(.05,.7),(.5,1),(.95,.8),(.95,.55),(.55,.55)]]}
def scritta(t,f,w=9,osso=0):   # incisa a colpi di chiodo; f porta (u,v) nel disegno, u in lettere; osso = dipinta chiara
    s=''
    for i,c in enumerate(t):
        for L in LET.get(c,[]):q=[f(i+x*.70+random.uniform(-.03,.03),y+random.uniform(-.03,.03)) for x,y in L];s+=(brush(q,w*2.1,.05,.05,INK)+f'<path d="M{q[0][0]:.1f} {q[0][1]:.1f}"/>' if osso else brush([(x+2.6,y+3.4) for x,y in q],w*.6,.1,.1,'#d8def6',.75)+brush(q,w,.08,.12,INK))
        if osso:s+=''.join(brush(q,w,.05,.1,'#efe4cc') for q in[[f(i+x*.70,y) for x,y in L] for L in LET.get(c,[])])
    return s
PIET=('#c6cae6','#6c7098','#20203e')
def mucchio():
    s='';Q=random.Random(5)
    # le costole di qualcuno
    s+=tubi([(690,1010),(760,900),(850,820),(960,790)],lambda t:44+6*math.cos(t*44),OSSA,500,13,segna=lambda t,u,m:np.cos(t*44)*5)
    for i in range(5):x,y=720+i*52,952-i*36;s+=tubi([(x,y),(x+80,y-66+i*4),(x+150,y+10+i*6),(x+140,y+130+i*8)],lambda t:30-13*t,OSSA,505+i*4,11,(8,14,9,.6))
    # la lapide
    a=math.radians(-13);R_=lambda x,y:(400+(x-400)*math.cos(a)-(y-1000)*math.sin(a),1000+(x-400)*math.sin(a)+(y-1000)*math.cos(a))
    P=[R_(*p) for p in [(190,1060),(196,760),(188,520),(222,420),(300,352),(404,330),(508,356),(584,424),(612,520),(604,640),(566,676),(606,716),(612,1060)]];md=masc(cr([(x+44,y-10) for x,y in P],True,5));s+=fa(rm_(20,530)*5+rm_(6,531)*3,md,PIET,532,17,(18,26,20,.7),base=.12,forza=.4)
    m=masc(cr(P,True,5));H=gonfia(m,26,200)+rm_(24,533)*5+rm_(6,534)*2.4+rm_(2.6,535)
    C_=[R_(*p) for p in((566,676),(500,700),(470,770),(400,800),(372,880))];solco(H,C_,8,26,6,.02,.6)
    s+=fa(H,m,fondi(PIET,('#8aa0a0','#40585c','#14202a'),np.clip(rm_(50,536)*.6+.1+.5*sm(860,1040,YY),0,1)),537,16,None)+brush(C_,11,.02,.8)
    for A,B in(((566,676),(540,640)),((470,770),(440,740)),((400,800),(420,850))):s+=brush([R_(*A),R_((A[0]+B[0])/2+6,(A[1]+B[1])/2),R_(*B)],6,.03,.8)
    s+=scritta('TORNO',lambda u,v:R_(246+u*64,470+v*84),15)+scritta('SUBITO',lambda u,v:R_(232+u*57,584+v*78),14)+brush([R_(240,440),R_(330,404),R_(404,392),R_(480,406),R_(556,444)],7,.2,.2)
    for k in range(20):y=470+k*28;A=R_(602-(12 if 620<y<730 else 0),y);B=R_(602-Q.uniform(36,80),y+20);s+=brush([A,((A[0]+B[0])/2,(A[1]+B[1])/2+3),B],7,.03,.9)
    # la sveglia, ferma
    cx,cy=800.,1010.;r=np.hypot((XX-cx)/112,(YY-cy)/116);m=np.clip((1-r)*112+.5,0,1)
    for sg in(-1,1):s+=tubi([(cx+sg*56,cy+76),(cx+sg*96,cy+140)],lambda t:26,FERRO,540+sg,11)+tubi([(cx+sg*20,cy-132),(cx+sg*56,cy-150),(cx+sg*98,cy-118),(cx+sg*106,cy-92)],lambda t:52*math.sin(math.pi*min(.94,max(.10,t)))**.7+6,('#e0a45a','#8a4a24','#2a1210'),544+sg,12)
    s+=fa(np.sqrt(np.clip(1-r*r,0,1))*50+10*np.exp(-((r-.9)/.06)**2)+rm_(9,548)*2,m,('#c85a4a','#7a2430','#240a14'),549,15,terra=.2,bagno=.5);q=np.clip((.76-r)*112+.5,0,1);s+=posa(luci(rm_(12,550)*2-sm(.5,.76,r)*22,('#f6ecc8','#b8a27a','#4a3a30'),base=.5,seme=551),q,8,552,None)
    for i in range(12):g=i*math.pi/6;s+=brush([(cx+math.cos(g)*76,cy+math.sin(g)*78),(cx+math.cos(g)*62,cy+math.sin(g)*64)],7,.1,.1)
    s+=brush([(cx-6,cy+4),(cx+20,cy-28),(cx+34,cy-46)],10,.1,.3)+brush([(cx,cy+6),(cx+4,cy-30),(cx+3,cy-58)],7,.1,.3)
    # lo stivale
    P=[(470,860),(560,846),(596,870),(602,980),(640,1024),(716,1044),(752,1082),(744,1120),(620,1128),(480,1124),(462,1060)];m=masc(cr(P,True));H=gonfia(m,50,700)
    for y in(900,940,980):solco(H,[(462,y),(530,y+10),(606,y-2)],7,14,7,.1,.1)
    s+=fa(H+rm_(8,560)*2,m,TUTA,561,16,(12,20,16,.7),terra=.2);b=masc([(456,1096),(620,1106),(756,1090),(756,1136),(620,1146),(458,1138)]);s+=fa(rm_(10,563)*2+10*np.sign(np.sin(XX/12)),b,('#8a8aa8','#40405e','#121022'),564,13,None)
    o=np.hypot((XX-532)/58,(YY-858)/20);m=np.clip((1-o)*20+.5,0,1);s+=posa(np.zeros((N,N,3),np.float32)+esa('#0a0610'),m,9,566,None)+tubi([(528,866),(532,820),(520,770)],lambda t:30-4*t,OSSA,567,11,None)+tubi([(502,752),(520,768),(544,756)],lambda t:30,OSSA,570,10,None)
    return s
OSSA=('#f6ead0','#a8927c','#382a38')
# ═══ I RIPIANI: lapidi stese, tenute in piano dalle zeppe perche' il suolo pende. y del foglio = (y della scena - DY)/.9
def lastra(K):
    s='';Q=random.Random(90+K);B,F_,SP=258,334,40;TAG=[(-40,300),(312,640),(652,930),(942,1240)] if K==1 else[(-40,216),(228,560),(572,884),(896,1240)]
    for i,(x0,x1) in enumerate(TAG):   # le zeppe: a sinistra il suolo e' piu' giu'
        alt=(74-8*i) if K==1 else 120
        for xc in(((x1+(TAG[i+1][0] if i<3 else x1))/2,) if K==1 else((x0+x1)/2-(x1-x0)*.27,(x0+x1)/2+(x1-x0)*.25)):
            if xc>1180:continue
            y=F_+SP-4;n=0
            while y<F_+SP+alt-14 and n<4:
                h=Q.uniform(20,32);l=Q.uniform(66,104)+n*12;q=Q.uniform(-9,9);P=[(xc+q-l/2,y+h),(xc+q-l*.46,y+4),(xc+q-l*.1,y-2),(xc+q+l*.40,y),(xc+q+l/2,y+h*.7),(xc+q+l*.40,y+h+4),(xc+q-l*.1,y+h+6)];m=masc(cr(P,True,5));s+=fa(gonfia(m,12,120)+rm_(8,600+K*40+i*8+n)*2.6+rm_(3,601+K*40+i*8+n)*1.4,m,fondi(PIET,('#c89a88','#6a4450','#201424'),Q.choice((0,0,.35,.7))),610+i*7+n,7,(6,10,8,.7),base=.30)+''.join(brush([(xc+q+l*(.47-.004*j),y+h*(.22+.17*j)),(xc+q+l*(.36-.02*j),y+h*(.27+.17*j)),(xc+q+l*(.24-.03*(j%3)),y+h*(.29+.17*j))],3.6,.03,.9) for j in range(5))+brush([(xc+q-l*.40,y+7),(xc+q-l*.1,y+3),(xc+q+l*.2,y+5)],3,.2,.4,'#e6ebff',.7);y+=h-1;n+=1
    for i,(x0,x1) in enumerate(TAG):
        n=8;inc=lambda x,v:600+(x-600)*(1-.05*(1-v));da=[(inc(x0+(x1-x0)*k/n,0),B+Q.uniform(-4,5)) for k in range(n+1)];di=[(inc(x0+(x1-x0)*k/n,1),F_+Q.uniform(-4,5)) for k in range(n+1)];sm_=[Q.uniform(.0,1.) for _ in range(2)]
        if i==1:di[-1]=(di[-1][0]-26,di[-1][1]-6);di[-2]=(di[-2][0]-6,di[-2][1]+3)
        fr=di+[(x+Q.uniform(-4,4),y+SP+Q.uniform(-7,8)) for x,y in di[::-1]];pal=(PIET,('#b8bcd0','#626684','#1c1c34'),('#c8bccc','#74647e','#241c34'),('#b4c4d8','#5a6c8c','#1a2238'))[(i+K)%4]
        m2=masc(fr);H=rm_(16,640+i+K*9)*5+rm_(5,650+i)*3+np.abs(rm_(9,655+i))*4;s+=fa(H,m2,pal,660+i+K*9,8,(6,16,12,.75),base=.16,forza=.5)
        for k in range(int((x1-x0)/9)):   # colpi di scalpello sull'orlo
            x=x0+10+k*9+Q.uniform(-3,3);y=F_+Q.uniform(4,12);l=Q.uniform(12,30);s+=brush([(x,y),(x-3,y+l*.5),(x-7,y+l)],5,.05,.85,INK,.9)
        Pt=da+di[::-1];m1=masc(Pt);H=rm_(20,670+i+K*9)*3+rm_(7,680+i)*2.6+rm_(2.2,690+i)*1.3+np.abs(rm_(10,695+i))*3+np.clip(sfoca(m1,6)*2-1,0,1)*9;v=(YY-B)/(F_-B)
        for _ in range(3):bozza(H,Q.uniform(x0+40,x1-40),Q.uniform(B+20,F_-16),Q.uniform(10,22),Q.uniform(4,8),-12)
        C_=[(x0+(x1-x0)*Q.uniform(.3,.7),B+2)]
        for _ in range(4):C_.append((C_[-1][0]+Q.uniform(-34,30),C_[-1][1]+Q.uniform(12,20)))
        solco(H,C_,5,14,5,.02,.5);s+=fa(H,m1,fondi(pal,('#8aa0a8','#445a66','#141e2c'),np.clip(rm_(44,700+i)*.5+.1,0,1)),710+i+K*9,8,None,base=.40+.0*0,forza=.55)+brush(C_,8,.02,.7)+brush([C_[2],(C_[2][0]+22,C_[2][1]+7),(C_[2][0]+40,C_[2][1]+18)],5,.03,.8)
        s+=brush([(x,y+1.5) for x,y in di],9,.03,.03)+brush([(x,y-5) for x,y in di],3.6,.1,.1,'#e6ebff',.75)
        for k in range(int((x1-x0)/7)):   # graffi dello scalpello, di traverso
            x,y=Q.uniform(x0+16,x1-30),B+8+(F_-B-16)*Q.random();l=Q.uniform(12,40)*(.6+.6*(y-B)/(F_-B));s+=brush([(x,y),(x+l*.5,y-1.5),(x+l,y-1)],Q.uniform(3,5),.15,.7,INK,Q.uniform(.6,.9))+(brush([(x+3,y+4),(x+l*.5,y+2.6),(x+l*.8,y+3)],2.6,.2,.6,'#e6ebff',.5) if k%3==0 else '')
        for k in range(9):   # spigolo di destra in ombra
            v=k/8;x=inc(x1,v)-(26*v if i==1 else 0);y=B+(F_-B)*v;l=Q.uniform(16,44);s+=brush([(x-4,y),(x-l*.5,y+2),(x-l,y+5)],5,.03,.9,INK,.9)
        for _ in range(12):x,y=Q.uniform(x0+20,x1-20),Q.uniform(B+12,F_-12);s+=f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{Q.uniform(1.6,3.2):.1f}" fill="{INK}" opacity=".8"/>'
    for (a0,b0),(a1,b1) in zip(TAG,TAG[1:]):   # graffe di ferro: tengono insieme i pezzi
        xm=(b0+a1)/2;s+=tubi([(xm-30,F_+12),(xm-27,F_+20),(xm,F_+18),(xm+27,F_+20),(xm+30,F_+12)],lambda t:14,fondi(FERRO,RUGG,np.clip(rm_(12,730)*.6+.5,0,1)),731,10,(4,10,6,.7))+f'<circle cx="{xm-30:.0f}" cy="{F_+12}" r="8" fill="#b8763f" stroke="{INK}" stroke-width="5"/><circle cx="{xm+30:.0f}" cy="{F_+12}" r="8" fill="#b8763f" stroke="{INK}" stroke-width="5"/>'
    # sul bordo niente scritte: nel gioco li' davanti stanno i cartellini dei vasi
    if K==1:   # la livella: qui non serve a niente, la bolla ti guarda
        P=[(700,346),(900,346),(904,378),(698,378)];m=masc(cr(P,True,2));s+=fa(gonfia(m,10,60)+rm_(14,740)*2,m,('#e0a45a','#8a4a24','#2a1210'),741,8,(6,12,8,.7),bagno=.4);e=np.hypot((XX-800)/50,(YY-361)/11.5);m=np.clip((1-e)*11.5+.5,0,1);s+=posa(rampa(('#f0ffb0','#a8d838','#3a5a18'),np.clip(.9-(YY-350)/26,0,1)),m,7,743,None);x=770;s+=f'<circle cx="{x}" cy="360" r="10.500" fill="{INK}"/><circle cx="{x}" cy="360" r="8.500" fill="#fdf6ea"/><circle cx="{x-2}" cy="361" r="4.600" fill="#c8342c"/><circle cx="{x-2}" cy="361" r="2.300" fill="{INK}"/>'+brush([(790,350),(790,371)],3,.05,.05)+brush([(816,350),(816,371)],3,.05,.05)+f'<ellipse cx="820" cy="354" rx="22" ry="2.400" fill="#fff" opacity=".7"/>'
    return s
def luce_casa():   # dove la casa e' accesa: finestre e fessura del portello
    M=np.zeros((N,N),np.float32)
    for k in(-1,1):M=np.maximum(M,masc(cr(TT([(600+k*(x-600),y) for x,y in((482,424),(574,440),(552,506),(512,508))]),True,3)))
    M=np.maximum(M,masc(TT([(538,546),(574,546),(568,610),(580,656),(538,654),(528,618)])));return immagine(np.ones((N,N,3),np.float32),M)
PZ={**{f'occhio{k}':(lambda k=k:occhio(k)) for k in range(1,5)},'luce':luce_casa,'mucchio':mucchio,'lastra1':lambda:lastra(1),'lastra2':lambda:lastra(2),'chiodo':chiodo,'occhio':occhio,'casa':casa,'caduto':caduto}
if __name__=='__main__':
    for n in sys.argv[1:]:random.seed(3000);import foglia,lumacosmo;lumacosmo._n[0]=3000000+list(PZ).index(n)*10000;salva(f'strati/lu-{n}.svg',1200,1200,PZ[n]())
