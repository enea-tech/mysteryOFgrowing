# I semi delle sei piante della Palude, quello che serve per curarle (la goccia di palude, la sanguisuga) e il loro posto sul bancone:
# una fetta di tronco e, quando e' vuota, un mucchio di fango con una mano che aspetta il seme. python3 semi_palude.py ninfea|canna|...
import sys
from premi import *
from premi import _n
from fumetto import salva
Y0,X0=YY,XX
def tinge(p,q,k):return fondi(p,q,np.clip(k,0,1))
def pelle(H,m,p,seme,w=9,om=(7,13,10,.6),**q):a=dict(base=.36,forza=.62,bagno=.25,luc=24,cavo=.038,viola=.30,verde=.06);a.update(q);return posa(rendi(H,m,p,seme=seme,**a),m,w,seme,om)
def disco(x,y,rx,ry=None,rot=0):
    ry=ry or rx;a=math.radians(rot);c,s=math.cos(a),math.sin(a);X,Y=(XX-x)*c+(YY-y)*s,-(XX-x)*s+(YY-y)*c;r=np.hypot(X/rx,Y/ry);return np.clip((1-r)*min(rx,ry)+.5,0,1),r,X/rx,Y/ry
def iride(x,y,r,pal,seme,velo=0.,pup=(.42,.42),gx=0,gy=0):   # bulbo oculare lucido, iride a raggi, vene
    m,q,u,v=disco(x,y,r);H=np.sqrt(np.clip(1-q*q,0,1))*r*.8;n=rm_(16,seme);ve=np.clip(1-np.abs(np.sin(np.arctan2(v,u)*9+n*1.6))*5,0,1)*sm(.45,1.,q);p=tinge(('#f6efd8','#cdbfa4','#6a4a58'),('#d0504a','#8a1e2c','#3a0c18'),ve*.85+.35*sm(.8,1.,q))
    r2=np.hypot(XX-x-gx,YY-y-gy)/(r*.52);ir=np.clip((1-r2)*r*.5+.5,0,1);a=np.arctan2(YY-y-gy,XX-x-gx);ra=.5+.5*np.cos(a*26+n*2);p=tinge(p,pal,ir);p=tinge(p,('#fff6c0',pal[0],pal[1]),ir*ra*.5*sm(1.,.5,r2));p=tinge(p,('#1a0c14','#0a0508','#050306'),ir*sm(.80,.98,r2)*.9)
    pu=np.clip((1-np.hypot((XX-x-gx)/(r*.52*pup[0]),(YY-y-gy)/(r*.52*pup[1])))*r*.2+.5,0,1);p=tinge(p,('#140a12','#080408','#040204'),pu);p=tinge(p,('#c8d0c8','#8a96a0','#4a5068'),ir*velo);C=rendi(H,m,p,base=.44,forza=.46,bagno=1.,luc=18,seme=seme,viola=.2,verde=0);l=np.exp(-((XX-x+r*.3)/(r*.16))**2-((YY-y+r*.36)/(r*.12))**2)[...,None];return posa(1-(1-C)*(1-np.clip(l*1.1,0,1)),m,6,seme,None)
# ═══ i sei semi
def ninfea():   # una noce di palude, palpebre pesanti, l'occhio appannato dietro mezzo monocolo rotto
    Q=[(600,160),(700,190),(812,270),(900,392),(944,540),(936,700),(872,850),(760,968),(600,1030),(440,968),(328,850),(264,700),(256,540),(300,392),(388,270),(500,190)];m=masc(cr(Q,True));H=gonfia(m,190,2200);n=rm_(40,2001);X=(XX-600)/344;Y=(YY-600)/430
    lo=np.arcsin(np.clip(X/np.sqrt(np.clip(1-Y*Y,.05,1)),-1,1))
    for i,a in enumerate(np.linspace(-1.25,1.25,9)):d=(lo-a-.10*np.sin(Y*5+i)-.05*n)*300*np.sqrt(np.clip(1-Y*Y,.05,1));H-=(11+3*(i%2))*np.exp(-(d/7)**2);H+=6*np.exp(-((d-22)/16)**2)
    H+=n*3+rm_(9,2002)*1.6+rm_(4,2003)*.7;p=fondi(('#c0a8d6','#6a4a8a','#1e1032'),('#b8c088','#5e6a3a','#161c14'),sm(-.4,1.5,n+Y*1.6));p=tinge(p,('#d88aa8','#8a3a60','#2a0e24'),sm(.55,.95,-Y+.15*n)*.8)
    lid=masc(cr([(338,590),(420,488),(520,446),(620,438),(730,466),(826,528),(880,600),(806,690),(700,744),(590,752),(470,722),(384,662)],True));bo=sfoca(lid,14);H=H+22*np.exp(-((bo-.30)/.18)**2)-46*sm(.5,.9,bo);p=tinge(p,('#8a3a4c','#4a1428','#16060e'),sm(.25,.7,bo)*.9)
    s=pelle(H,m,p,2004);s+=clip_m(lid,iride(612,600,166,('#b8d86a','#5a8a3a','#1c3418'),2010,.42,(.5,.5),6,10))
    for P,w in(([(330,592),(420,494),(520,452),(620,444),(730,472),(830,536),(890,606)],34),([(884,604),(806,694),(700,748),(590,756),(470,726),(380,664),(332,594)],24)):   # le palpebre, un rotolo di pelle
        Hb,mb,t,u=tubo_h(P,lambda t:w*(.45+.55*math.sin(math.pi*min(1,max(0,t)))));Hb=np.maximum(Hb,0)+rm_(6,2012)*1.2;s+=pelle(Hb,mb,('#b490b8','#6a4274','#200e2c'),2013,5,(4,10,8,.7))
    s+=''.join(brush([(x,y),(x+dx*.5,y-l*.6),(x+dx,y-l)],7,.05,.9,'#120812',.95) for x,y,dx,l in((400,500,-34,62),(470,462,-20,74),(548,442,-8,82),(630,436,6,82),(714,456,20,74),(790,496,34,62)))
    mo,r,u,v=disco(626,606,214,206,-8);an=np.clip(1-np.abs(r-.94)*214/15,0,1);Ha=np.sqrt(an)*16;s+=ombra((an>.02)*1.,6,12,7,.6)+contorno((an>.02)*1.,4,2020)+immagine(rendi(Ha,(an>.02)*1.,('#ffe08a','#b07a2c','#3a1e10'),base=.40,forza=.6,bagno=1.,luc=30,seme=2021),(an>.02)*1.)
    g=np.clip(sm(.12,.0,np.abs(u*.8+v*.5+.32)-.02)*.55+sm(.10,0,np.abs(u*.8+v*.5-.10))*.28,0,1)*(r<.90);s+=immagine(np.ones((N,N,3),np.float32)*esa('#e8f4ff'),g*.42)
    s+=''.join(brush(P,w,.05,.8,'#f4faff',.9) for P,w in(([(500,470),(560,560),(548,620),(620,690),(640,770)],5),([(560,560),(650,548),(740,500)],4),([(620,690),(720,670),(790,690)],4)))
    c=[(832,640),(880,720),(868,810),(906,890),(890,980)];return s+catenina(c)
def catenina(P):
    Q=cr(P,False);s='';L=[0]
    for a,b in zip(Q,Q[1:]):L.append(L[-1]+math.dist(a,b))
    n=int(L[-1]/21)
    for i in range(n+1):
        q=L[-1]*i/n;j=max(0,min(len(Q)-2,next((k for k in range(len(L)) if L[k]>=q),len(L)-1)-1));k=(q-L[j])/max(1e-6,L[j+1]-L[j]);x,y=Q[j][0]+(Q[j+1][0]-Q[j][0])*k,Q[j][1]+(Q[j+1][1]-Q[j][1])*k;m,r,u,v=disco(x,y,13,9,math.degrees(math.atan2(Q[j+1][1]-Q[j][1],Q[j+1][0]-Q[j][0])));m=m*np.clip((r-.35)*9,0,1);s+=ombra(m,3,5,3,.6)+contorno(m,2.6,2030+i)+immagine(rendi(np.sqrt(np.clip(1-r*r,0,1))*9,m,('#ffe08a','#a8702a','#3a1e10'),base=.42,forza=.6,bagno=1.,luc=16,seme=1),m)
    return s
def clip_m(M,s):   # s si vede solo dentro la maschera
    import io,base64;_n[0]+=1;b=io.BytesIO();from PIL import Image;Image.fromarray((np.clip(M,0,1)*255).astype('uint8')).save(b,'PNG');return f'<mask id="sp{_n[0]}" maskUnits="userSpaceOnUse" x="0" y="0" width="1200" height="1200"><image href="data:image/png;base64,{base64.b64encode(b.getvalue()).decode()}" width="1200" height="1200"/></mask><g mask="url(#sp{_n[0]})">{s}</g>'
def canna():   # il bozzolo peloso di una tifa: da una crepa esce la luce, e nella crepa ci sono i denti
    P=[(600,130),(690,190),(760,320),(786,480),(786,660),(752,830),(680,960),(600,1020),(520,960),(448,830),(414,660),(414,480),(440,320),(510,190)];m=masc(cr(P,True));m=np.clip((sfoca(m,5)+rm_(7,2101)*.10+rm_(3,2102)*.07-.5)*5+.5,0,1);H=gonfia(m,170,1700);n=rm_(30,2103)
    pe=np.sin((YY*.9+90*np.tanh((XX-600)/90)*np.sign(1)*.0+.10*np.abs(XX-600)+n*16)/5.2)+.7*np.sin((YY*.7-XX*.12+n*22)/8.3);H+=pe*2.6*sm(.05,.4,sfoca(m,12))+n*4;fa=np.zeros((N,N),np.float32)
    for y in(330,560,800):fa=np.maximum(fa,np.exp(-((YY-y-16*((XX-600)/190)**2-6*n)/15)**2))
    H-=20*fa;p=fondi(('#d69a5c','#7c4424','#200e10'),('#8a5a3c','#48261c','#12080c'),np.clip(.35+.5*n+.3*pe*.3+.8*fa,0,1))
    cr_=masc(cr([(640,300),(622,392),(668,470),(616,560),(664,660),(618,752),(648,846),(596,770),(560,668),(596,566),(552,470),(590,380)],True));bo=sfoca(cr_,12);H=H+24*np.exp(-((bo-.26)/.16)**2)-70*sm(.42,.9,bo);p=tinge(p,('#c89a80','#6a3a3a','#1a0c12'),np.exp(-((bo-.30)/.2)**2)*.8)
    C=rendi(H,m,p,seme=2104,base=.34,forza=.62,bagno=.10,luc=14,cavo=.040,viola=.3,verde=.05);lu=np.clip(sfoca(cr_,34)*1.5,0,1)[...,None];C=1-(1-C)*(1-lu*.62*esa('#38ffc4'));s=posa(C,m,9,2105)
    f=sm(.35,.8,sfoca(cr_,5));den=np.exp(-((XX-612-14*np.sin(YY/80))/60)**2);s+=contorno(cr_,6,2107)+immagine(rampa(('#f4fff0','#4affc4','#0a5a4c'),np.clip(1.06-den*1.05+.14*rm_(12,2106),0,1)),np.clip(cr_*1.,0,1))
    for i,(x,y,q,l) in enumerate(((628,372,1,50),(664,452,1,58),(622,548,1,52),(660,640,1,60),(620,734,1,48),(594,410,-1,46),(556,496,-1,56),(594,592,-1,50),(560,690,-1,54),(592,782,-1,44))):   # denti sui due orli
        T=[(x+q*4,y-19),(x-q*l*.6,y-3),(x-q*l,y+9),(x-q*l*.5,y+14),(x+q*6,y+19)];mt=masc(cr(T,True,5));s+=pelle(gonfia(mt,13,160,3),mt,('#fffbe4','#d0c090','#5a4634'),2110+i,3.4,(2,5,4,.6),bagno=1.,luc=14)
    A=[(600,150),(606,96),(580,60),(536,60),(516,96),(536,122)];Hb,mb,t,u=tubo_h(A,lambda t:13-6*t);Hb=np.maximum(Hb,0);return pelle(Hb,mb,('#a8b4b0','#56646c','#141a22'),2125,5,None,bagno=1.,luc=20)+s   # un amo: quello che esce di sopra
def alga():   # una vescichetta che si allena: labbra in fuori, un filo di bava, il nastro arricciato
    s=''
    for L,q in(([(470,330),(380,280),(300,300),(258,220),(180,210)],1),([(700,320),(800,250),(890,276),(934,190),(1010,196)],2),([(590,300),(570,210),(630,150),(600,70)],3)):
        Hb,mb,t,u=tubo_h(L,lambda t:(30+15*abs(math.sin(t*9+q)))*(1-.72*t));Hb=np.maximum(Hb,0)+3*np.sin(t*60)*sm(.2,.8,np.abs(u))+5*np.exp(-(u/.16)**2);s+=pelle(Hb,mb,('#a0ac64','#4a5e34','#10160f'),2200+q,6)
    Q=[(600,250),(740,282),(866,376),(934,520),(936,680),(860,836),(740,940),(600,972),(460,940),(340,836),(264,680),(266,520),(334,376),(460,282)];m=masc(cr(Q,True));H=gonfia(m,215,2400);n=rm_(50,2205);b,i=squame(30,2206,1.2,1.,.2);H+=n*3-2.2*sm(.3,0,b);p=fondi(('#b8c078','#55703a','#121c14'),('#b08a5c','#5a3a2a','#1a0e12'),sm(-.6,1.4,n+(YY-640)/260));p=tinge(p,('#7a5a78','#38243e','#100a16'),np.clip(sm(.4,0,b)*.4+.75*sm(.3,1.3,rm_(38,2231)),0,1))
    bo=masc(cr([(420,640),(500,566),(560,540),(600,556),(644,538),(706,566),(788,640),(720,730),(650,770),(600,776),(548,770),(480,730)],True));B=sfoca(bo,16);H=H+20*np.exp(-((B-.18)/.12)**2);C=rendi(H,m,p,seme=2207,base=.38,forza=.60,bagno=.9,luc=34,cavo=.034,viola=.3,verde=.08);s+=posa(C,m,9,2208)
    s+=lente(500,420,60,34,-24,.55)
    # le labbra: due rotoli carnosi, screpolati, e la gola buia
    g=masc(cr([(446,644),(520,596),(600,604),(684,596),(764,644),(690,712),(600,728),(512,714)],True));s+=immagine(np.zeros((N,N,3),np.float32)+esa('#12040a'),g)
    for P,w,k in(([(416,642),(484,582),(552,548),(600,572),(650,546),(720,580),(792,642)],54,1),([(412,640),(488,712),(560,752),(606,758),(660,750),(728,708),(796,640)],62,2)):
        Hb,mb,t,u=tubo_h(P,lambda t:w*(.30+.72*math.sin(math.pi*min(1,max(0,t)))));Hb=np.maximum(Hb,0)*.9;Hb-=5*np.clip(1-np.abs(np.sin(t*44+rm_(12,2210+k)))*4,0,1)*sm(1.,.5,np.abs(u));s+=pelle(Hb,mb,fondi(('#c89aa8','#7a4660','#200c1e'),('#a89ab8','#54446c','#150c20'),sm(-.4,1.4,rm_(22,2232))),2212+k,7,(5,12,10,.62),bagno=1.,luc=26)
        for i,(x,w,l) in enumerate(((522,30,34),(560,34,42),(602,38,40),(644,34,43),(684,30,32))):T=[(x-w/2,612),(x+w/2,612),(x+w*.42,612+l*.7),(x+w*.1,612+l),(x-w*.34,612+l*.86)];mt=masc(cr(T,True,5))*(YY>606);s+=pelle(gonfia(mt,12,160,3),mt,('#f8f0c8','#c0a868','#4e3a24'),2220+i,3.6,(2,6,5,.6),bagno=1.,luc=12)
    BA=[(700,716),(716,800),(708,880),(720,950)];Hb,mb,t,u=tubo_h(BA,lambda t:7+5*t+9*math.exp(-((t-.98)/.06)**2));return s+pelle(np.maximum(Hb,0),mb,('#eafff0','#9ad0b0','#3a6a5a'),2230,3,(3,6,5,.4),bagno=1.6,luc=12)
def lente(x,y,rx,ry,rot,k):m,r,u,v=disco(x,y,rx,ry,rot);return immagine(np.ones((N,N,3),np.float32)*esa('#ffffff'),np.clip(1-r,0,1)**.7*(r<1)*k)
def bollicina():   # una biglia di vetro tappata: dentro dorme un naso
    m,r,u,v=disco(600,640,348);H=np.sqrt(np.clip(1-r*r,0,1))*250;n=rm_(44,2301);s=ombra(m,10,18,14,.6)+contorno(m,10,2302)
    ac=sm(-.28,-.18,v+.05*np.sin(u*6)+.02*n);p=fondi(('#5a7c80','#263a48','#0a121e'),('#8ec8b0','#33685e','#0a1e20'),ac);s+=immagine(rampa(p,np.clip(.45+.35*v+.15*n+.35*sm(.6,1.,r),0,1)),m)
    # il naso: ponte, narici, pieghe, peli
    Q=[(560,410),(640,410),(660,500),(676,590),(742,660),(766,740),(724,806),(652,812),(600,838),(548,812),(476,806),(434,740),(458,660),(524,590),(540,500)];mn=masc(cr(Q,True));Hn=gonfia(mn,95,1500);Hn=bozza(Hn,600,730,96,84,44) if bozza(Hn,600,730,96,84,44) is not None else Hn
    for q in(-1,1):solco(Hn,[(600+q*70,676),(600+q*108,720),(600+q*104,780),(600+q*66,806)],10,15,8,.2,.2);solco(Hn,[(600+q*24,470),(600+q*18,500),(600+q*28,530)],6,9,5,.3,.3)
    Hn+=rm_(5,2310)*1.1+rm_(18,2311)*2.4;pn=fondi(('#e8c0b4','#9a6470','#2e1426'),('#d86a72','#8a2a42','#2a0a1c'),np.exp(-((XX-600)/120)**2-((YY-742)/80)**2)*.9+.25*rm_(20,2312));s+=pelle(Hn,mn,pn,2313,6,(10,16,12,.6),bagno=.5)
    for q in(-1,1):mh,_r,_u,_v=disco(600+q*58,786,34,19,q*14);s+=immagine(rampa(('#4a1424','#1c060e','#080204'),np.clip(.5+_v*.5,0,1)),mh)+contorno(mh,4,2316+q)+''.join(brush([(600+q*(50+i*7),790),(600+q*(54+i*9),816),(600+q*(52+i*13),834+i%2*8)],3.4,.05,.9,'#1a0a12',.95) for i in range(3))
    for x,y,a in((720,560,24),(768,470,17),(690,480,13),(486,560,15),(440,610,20),(770,600,11)):mb,rb,ub,vb=disco(x,y,a);s+=immagine(np.ones((N,N,3),np.float32)*esa('#d8fff4'),np.clip(np.exp(-((rb-.86)/.16)**2)*.8+np.exp(-((ub+.35)/.25)**2-((vb+.35)/.22)**2),0,1)*(rb<1.05)*.8)
    g=np.clip(sm(.78,1.,r)*.5,0,1)*m;s+=immagine(np.ones((N,N,3),np.float32)*esa('#062028'),g)+immagine(np.ones((N,N,3),np.float32)*esa('#c8fff0'),np.exp(-((r-.90)/.035)**2)*np.clip(-(u*.7+v*.7),0,1)**1.4*.85*m)+lente(452,470,70,34,-42,.85)+lente(768,820,86,22,-40,.35)
    # il tappo, legato con lo spago
    T=[(520,150),(680,150),(690,196),(668,300),(532,300),(510,196)];mt=masc(cr(T,True,4));Ht=gonfia(mt,52,700)+rm_(7,2320)*3+3*np.sin((YY-150)/9.);co=masc([(496,268),(704,268),(716,300),(700,334),(500,334),(484,300)]);co=sfoca(co,5);co=np.clip((co-.5)*6+.5,0,1);s+=pelle(gonfia(co,30,500),co,('#a8dcc8','#3f7a70','#0c2224'),2322,7,(5,9,8,.6),bagno=1.,luc=22)+pelle(Ht,mt,('#e0b07a','#8a5a34','#2c1612'),2323,8,(5,10,8,.7))
    for y0 in(286,304):Hb,mb,t,q_=tubo_h([(500,y0-6),(560,y0+8),(640,y0+8),(700,y0-6)],lambda t:9);s+=pelle(np.maximum(Hb,0)+2.6*np.sin(t*90+q_),mb,('#e8d8a8','#94784a','#33241c'),2326,3,(2,5,4,.6))
    return s
def palombaro():   # una bilia d'ottone con l'oblo', incrostata: qualcuno guarda fuori. Sopra e' gia' nato un funghetto
    s=''
    for x,y,h,k,g in((742,300,150,1.,16),(824,372,96,.66,34)):
        a=math.radians(g);G=lambda u,v:(x+(u*math.cos(a)-v*math.sin(a))*k,y+(u*math.sin(a)+v*math.cos(a))*k);Hb,mb,t,u=tubo_h([G(0,60),G(4,0),G(0,-90)],lambda t:(30-7*t)*k);s+=pelle(np.maximum(Hb,0)+1.5*np.sin(u*9),mb,('#e8dcc0','#96807a','#2c1a2a'),2400,5);mc=masc(cr([G(-104,-80),G(-86,-132),G(-40,-176),G(6,-188),G(52,-172),G(92,-128),G(106,-80),G(60,-66),G(0,-60),G(-60,-66)],True));Hc=gonfia(mc,60*k,700);s+=pelle(Hc+rm_(8,2404)*1.4,mc,fondi(('#d8a6b8','#7c4a6e','#220f28'),('#f0e0c8','#b09a88','#4a3440'),sm(.6,1.3,rm_(15,2403))),2405,6,(6,12,9,.62))
    m,r,u,v=disco(590,680,336,326);H=np.sqrt(np.clip(1-r*r,0,1))*230;n=rm_(36,2410);co=np.abs(np.arcsin(np.clip(u/np.sqrt(np.clip(1-v*v,.02,1)),-1,1)));H+=n*2.4+rm_(6,2411)*1.1
    p=fondi(('#f4c878','#a8682c','#30160e'),('#8ad0b0','#3a7c70','#0c2426'),sm(.15,1.,n+.5*sm(.3,1.,v)));p=tinge(p,('#c86a3a','#74301c','#200c0c'),sm(.6,1.4,rm_(24,2412))*.8);s+=pelle(H,m,p,2413,10,bagno=.9,luc=30)
    for a in range(0,360,40):
        x,y=590+math.cos(math.radians(a+12))*222,690+math.sin(math.radians(a+12))*216;mb,rb,_u,_v=disco(x,y,17);s+=posa(rendi(np.sqrt(np.clip(1-rb*rb,0,1))*15,mb,('#ffe0a0','#a8682c','#30160e'),base=.4,forza=.6,bagno=1.,luc=14,seme=2),mb,4,2420+a,(3,6,4,.6))
    mg,rg,ug,vg=disco(590,690,186,182);an=np.clip(1-np.abs(rg-.90)*184/25,0,1);ma=(an>.02)*1.;me=np.clip((.80-rg)*180+.5,0,1);s+=immagine(rampa(('#8ae0b8','#2c6a5e','#06181c'),np.clip(.45+.5*vg+.18*rm_(20,2431),0,1)),me)+clip_m(me,volto_v())+immagine(np.ones((N,N,3),np.float32)*esa('#d8fff0'),np.clip(np.exp(-((ug*.8+vg*.6+.42)/.07)**2)*.38+np.exp(-((ug*.8+vg*.6+.24)/.03)**2)*.25,0,1)*me)
    s+=ombra(ma,5,10,7,.65)+contorno(ma,5,2432)+immagine(rendi(np.sqrt(an)*24,ma,('#ffd88a','#a8662a','#2c140c'),base=.40,forza=.62,bagno=1.,luc=26,seme=2433),ma)
    for x,y,k,se in((330,800,1.,1),(382,874,.8,2),(300,716,.66,3),(446,934,.7,4)):   # denti di cane
        mb,rb,ub,vb=disco(x,y,46*k);Hb=np.clip(1-rb,0,1)*46*k*1.1+3*np.cos(np.arctan2(vb,ub)*11);bu,rq,_a,_b=disco(x,y,15*k);s+=pelle(Hb-30*k*bu,mb,('#efe8d4','#a89a94','#40303e'),2440+se,5,(4,8,6,.65))+immagine(np.zeros((N,N,3),np.float32)+esa('#12080e'),bu)
    return s
def volto_v():   # dietro il vetro: mezza faccia, un occhio aperto
    m=masc(cr([(500,560),(590,520),(690,560),(724,660),(700,780),(620,860),(540,850),(470,770),(456,650)],True));H=gonfia(m,80,1400);solco(H,[(596,640),(612,700),(590,744),(620,756)],9,14,8,.2,.2);solco(H,[(520,790),(580,776),(650,792)],10,14,8,.2,.2);H=H-34*np.exp(-((XX-524)/46)**2-((YY-664)/36)**2)-26*np.exp(-((XX-672)/40)**2-((YY-664)/34)**2)+rm_(7,2450)*1.2
    return pelle(H,m,('#b8d0b0','#5e7c70','#14242a'),2451,5,None,verde=.2)+iride(524,664,33,('#ffd860','#b07a1c','#3a1c08'),2452,0,(.4,.4),4,2)+immagine(np.zeros((N,N,3),np.float32)+esa('#0a0c12'),np.exp(-((XX-672)/30)**2-((YY-664)/22)**2)*.95)
def loto():   # la capsula secca del loto: in ogni buco un seme che ti guarda, uno dorme, uno e' gia' uscito
    s='';G_=[(600,800),(590,900),(620,990),(590,1090)];Hb,mb,t,u=tubo_h(G_,lambda t:52-12*t);s+=pelle(np.maximum(Hb,0)+2*np.sin(u*8)+rm_(6,2500),mb,('#b8a86a','#64582e','#1a1610'),2501,7)
    Q=[(246,430),(262,560),(330,700),(430,800),(540,852),(600,860),(660,852),(770,800),(870,700),(938,560),(954,430)];m=masc(cr(Q+[(800,360),(600,340),(400,360)],True));H=gonfia(m,170,1900);n=rm_(30,2503);lo=np.arcsin(np.clip((XX-600)/360,-1,1))
    for i,a in enumerate(np.linspace(-1.2,1.2,10)):H-=12*np.exp(-((lo-a-.05*n)*(330-(YY-430)*.5)/8)**2);H+=6*np.exp(-(((lo-a-.05*n)*(330-(YY-430)*.5)-20)/13)**2)
    s+=pelle(H+n*3+rm_(6,2504)*1.4,m,fondi(('#c8ae78','#76603a','#20160f'),('#9a8aa0','#4c3c56','#160e1e'),np.clip(.35+.45*n+sm(600,860,YY)*.5,0,1)),2505,9)
    mt,r,u,v=disco(600,430,362,176);Ht=26*np.sqrt(np.clip(1-r**6,0,1))+rm_(26,2506)*4+rm_(5,2507)*1.3-14*np.exp(-((r-.90)/.05)**2)+10*np.exp(-((r-.98)/.05)**2);BU=[(600,430,60,40),(440,400,56,36),(762,398,56,36),(520,328,46,26),(684,326,46,26),(500,508,60,38),(704,508,60,38),(330,452,40,28),(872,450,40,28),(602,554,50,24)]
    p=fondi(('#dcc88c','#8a7444','#281c14'),('#b098a8','#5a4460','#1a1024'),np.clip(.30+.5*rm_(20,2508),0,1));bb=np.zeros((N,N),np.float32)
    for x,y,a,b_ in BU:_m,q,_u,_v=disco(x,y,a,b_);Ht+=11*np.exp(-((q-1.16)/.14)**2);bb=np.maximum(bb,_m)
    p=tinge(p,('#5a3a34','#2a1618','#0c0608'),sm(.1,.8,sfoca(bb,7))*.6);s+=pelle(Ht,mt,p,2509,8,(4,12,10,.5));PA=(('#ffd860','#b8741c','#3c1808'),('#a8e070','#4a8a34','#142c14'),('#e88a7a','#a03034','#380a14'))
    for i,(x,y,a,b_) in enumerate(BU):
        _m,q,_u,_v=disco(x,y,a,b_);s+=immagine(rampa(('#4a2a30','#1c0c14','#070306'),np.clip(.4+_v*.6,0,1)),_m)+contorno(_m,4.5,2520+i)
        if i in(3,):mm,rr,uu,vv=disco(x,y+2,a*.74,b_*.8);s+=clip_m(_m,pelle(np.sqrt(np.clip(1-rr*rr,0,1))*30,mm,('#c0a0a8','#6a485a','#1e101e'),2530+i,3.5,None))+brush([(x-a*.5,y+3),(x,y+12),(x+a*.5,y+3)],4.5,.1,.2,'#120810',1)
        elif i!=8:s+=clip_m(_m,iride(x,y+b_*.10,b_*.98 if a>41 else b_*.9,PA[i%3],2540+i,0,(.34,.44),(600-x)*.05,5))
    x,y=872,450;s+=''.join(brush(P,w,.05,.5,'#6a1c2c',.95) for P,w in(([(872,456),(900,520),(908,600),(934,664)],9),([(872,456),(884,520),(896,590),(934,664)],5)))+iride(944,716,58,PA[0],2560,0,(.36,.36),-8,8)   # quello uscito penzola dal nervo
    return s
# ═══ per curarle
def goccia():   # acqua di palude: verde, spessa, con dentro la lisca di qualcuno
    Q=[(604,110),(640,240),(730,400),(840,570),(890,730),(850,890),(740,1000),(600,1036),(460,1000),(350,890),(310,730),(360,570),(470,400),(566,240)];m=masc(cr(Q,True));H=gonfia(m,190,2200);n=rm_(40,2601);p=fondi(('#d0e07c','#5c8c2a','#12301a'),('#8ac090','#1e6048','#061a18'),sm(420,960,YY)+.2*n);C=rendi(H,m,p,seme=2602,base=.42,forza=.5,bagno=1.4,luc=40,viola=.22,verde=.1);s=posa(C,m,12,2603)
    D='#0e2c1c';s+=''.join(brush(P,w,.1,.3,D,.8) for P,w in [([(470,800),(600,760),(720,770)],13)]+[([(x,y-l),(x+10,y),(x-6,y+l)],8) for x,y,l in((520,784,44),(568,770,56),(616,762,56),(664,764,42))]);me,rr,uu,vv=disco(764,774,58,48);s+=immagine(np.zeros((N,N,3),np.float32)+esa(D),me*.82)+immagine(np.zeros((N,N,3),np.float32)+esa('#c8f07a'),disco(776,764,14)[0]*.95)+''.join(brush(P,9,.1,.6,D,.8) for P in([(474,800),(430,764),(410,726)],[(474,800),(438,830),(424,872)]))
    return s+lente(470,620,40,110,18,.85)+lente(440,790,20,34,10,.6)
def sanguisuga():   # il corpo ad anelli, la ventosa con i denti da una parte, gonfia dall'altra
    P=[(250,860),(300,700),(450,620),(610,660),(740,760),(880,730),(930,580),(880,430),(770,350)];W=lambda t:float(np.interp(t,[0,.06,.2,.45,.7,.88,1.],[34,80,140,176,150,104,86]));H,m,t,u=tubo_h(P,W);H=np.maximum(H,0);L=1500.;H+=6*np.abs(np.sin(t*L/19.))**.6-5+rm_(9,2701)*1.3
    p=fondi(('#9a9a6a','#474a30','#12140f'),('#8a5a7c','#402040','#120814'),sm(-.5,1.3,rm_(40,2702)+u));p=tinge(p,('#ffa040','#b8501c','#3a120a'),np.exp(-((np.abs(u)-.52)/.12)**2)*sm(-.8,.6,np.sin(t*60)+.4)*.95);s=pelle(H,m,p,2703,11,(12,20,14,.6),bagno=1.1,luc=36)
    mt,r,q,v=disco(742,318,128,112,-34);Ht=np.where(r>.70,26*np.sqrt(np.clip(1-((r-.86)/.16)**2,0,1)),0)+4*np.cos(np.arctan2(v,q)*15);pt=tinge(('#d88a9a','#8a3048','#2a0a18'),('#4a1024','#1c040e','#080206'),sm(.74,.55,r));s+=pelle(Ht,mt,pt,2704,9,(6,12,9,.6),bagno=1.,luc=20)
    a0=math.radians(-34)
    for i in range(11):   # la corona dei denti, tutti verso il centro
        a=i/11*2*math.pi+.2;f=lambda k,da=0:(742+math.cos(a+da)*128*k*math.cos(a0)-math.sin(a+da)*112*k*math.sin(a0),318+math.cos(a+da)*128*k*math.sin(a0)+math.sin(a+da)*112*k*math.cos(a0));T=[f(.74,-.17),f(.52,-.08),f(.30,.02),f(.52,.10),f(.74,.17)];md=masc(cr(T,True,5));s+=pelle(gonfia(md,13,160,3),md,('#fff6d8','#cdb98c','#5a4430'),2710+i,3.6,(2,5,4,.6),bagno=1.,luc=12)
    return s
# ═══ il posto sul bancone
def ceppo():   # una fetta di tronco: anelli, spacchi, la corda attorno alla corteccia
    cx,cy,rx,ry,h=600.,960.,520.,118.,92.;m0,r,u,v=disco(cx,cy,rx,ry);n=rm_(40,2801);a=np.arctan2(v,u)
    X=(XX-cx)/rx;fr=cy+ry*np.sqrt(np.clip(1-X*X,0,1));mb=np.clip(rx-np.abs(XX-cx)+.5,0,1)*np.clip(YY-cy+.5,0,1)*np.clip(fr+h*(1+.02*np.sin(XX/37)+.012*n)-YY+.5,0,1);mb=np.maximum(mb,m0);lo=np.arcsin(np.clip(X,-1,1));Hb=np.sqrt(np.clip(1-X*X,0,1))*rx*.5+13*np.abs(np.sin(lo*24+n*.5))**.7+2*rm_(9,2802)+2*rm_(4,2803)
    s=pelle(Hb,mb,fondi(('#a8866a','#5a3c34','#180e14'),('#7c8a58','#38442c','#10160f'),sm(-.6,2.2,rm_(70,2804))),2805,11,(10,26,18,.7))
    for dy in(30,56):   # due giri di corda
        P=[(cx+rx*1.012*math.sin(q),cy+ry*math.cos(q)+dy) for q in np.linspace(-1.50,1.50,22)];Hc,mc,t,q_=tubo_h(P,lambda t:15.);s+=pelle(np.maximum(Hc,0)+4.2*np.sin(t*150+q_*1.4),mc,('#e8d2a0','#8f7048','#2e1f1a'),2810+dy,5,(4,9,7,.6))
    ri=r+.010*np.sin(a*3+1)+.005*np.sin(a*7)+.003*n;H=16*np.sqrt(np.clip(1-r**10,0,1))+2.6*np.sin(ri*62)+rm_(5,2820)*1.1;cr_=np.zeros((N,N),np.float32)
    for a0,l,w in((.5,.72,.030),(2.6,.60,.026),(-1.2,.66,.030),(-2.5,.45,.022),(1.6,.40,.02)):cr_=np.maximum(cr_,np.exp(-((np.angle(np.exp(1j*(a-a0-.10*np.sin(r*9))))*r)/w)**2)*sm(1-l,1.,r))
    p=fondi(('#d8b88a','#8c6444','#2a1816'),('#a87c58','#5c3c30','#1c1014'),np.clip(.5+.5*np.sin(ri*62),0,1)*.7);p=tinge(p,('#94a85a','#4a5a30','#141c12'),sm(-.2,2.4,rm_(80,2821)+1.2*sm(.55,1.,r))*.75);p=tinge(p,('#2a1412','#12080a','#060304'),cr_);s+=pelle(H-12*cr_,m0,p,2822,8,None,bagno=.35)
    return s
def fango():   # il posto vuoto: un mucchio di fango e una mano che aspetta il seme
    Q=[(210,1000),(270,930),(360,890),(430,840),(520,806),(600,800),(690,810),(770,846),(850,890),(930,936),(990,1000),(900,1046),(760,1072),(600,1080),(440,1072),(300,1046)];m=masc(cr(Q,True));m=np.clip((sfoca(m,4)+.05*rm_(18,2901)-.5)*7+.5,0,1);H=gonfia(m,120,1500);n=rm_(34,2902);b,i=squame(40,2903,1.5,.8,.3);H+=n*9+rm_(12,2904)*4+rm_(4,2905)*1.2-5*sm(.25,0,b);p=fondi(('#8a7a68','#40322e','#120c12'),('#8a9a4a','#3c4a24','#10150f'),sm(.0,1.3,rm_(50,2906)))
    A=[([(-34,-86),(-62,-140),(-74,-190),(-54,-226)],25),([(-10,-98),(-22,-172),(-22,-230),(2,-264)],27),([(16,-96),(30,-168),(44,-220),(72,-240)],26),([(38,-82),(72,-132),(98,-164),(122,-168)],22),([(-40,-26),(-88,-52),(-128,-66),(-150,-52)],28)]
    s=mano_f(606,700,1.36,-3,2920,1,A,polso=([(0,170),(0,60),(2,-30),(4,-84)],lambda t:60-12*math.sin(min(1,t*1.4)*math.pi)-22*sm(.6,1.,t)));s+=pelle(H,m,p,2907,10,(8,18,14,.6),bagno=.9,luc=22);lu=np.exp(-((YY-880-40*((XX-600)/200)**2)/14)**2)*np.exp(-((XX-600)/150)**2);s+=immagine(np.zeros((N,N,3),np.float32)+esa('#0a060a'),lu*.55)
    for x,y,a in((420,930,30),(470,970,17),(806,950,34),(752,1000,18),(330,980,15)):mb,rb,ub,vb=disco(x,y,a);s+=pelle(np.sqrt(np.clip(1-rb*rb,0,1))*a,mb,('#d8f08a','#6a8a34','#16200f'),2930+x,4,(3,6,5,.5),bagno=1.8,luc=12)
    return s
PZ={'seme-ninfea':ninfea,'seme-canna':canna,'seme-alga':alga,'seme-bollicina':bollicina,'seme-palombaro':palombaro,'seme-loto':loto,'goccia-palude':goccia,'sanguisuga':sanguisuga,'posto-ceppo':ceppo,'posto-fango':fango}
def esporta(S):   # i semi riempiono il quadrato come quelli della Tana; ceppo e fango restano nella stessa inquadratura delle piante
    from PIL import Image
    for n in PZ:
        a=Image.open(f'fin/{n}.png').convert('RGBA');W=a.width;t=208 if n[:5]=='seme-' else 192
        if n[:5]=='posto':a.resize((480,480),Image.LANCZOS).save(S+n+'.webp',quality=88,method=6);continue
        b=a.getchannel('A').point(lambda v:255*(v>70)).getbbox();l=max(b[2]-b[0],b[3]-b[1])*1.03;x,y=(b[0]+b[2])/2,(b[1]+b[3])/2;a.crop(tuple(round(v) for v in(x-l/2,y-l/2,x+l/2,y+l/2))).resize((t,t),Image.LANCZOS).save(S+n+'.webp',quality=90,method=6)
if __name__=='__main__':
    if sys.argv[1]=='nomi':print(*PZ);sys.exit()
    if sys.argv[1]=='esporta':esporta(sys.argv[2]);sys.exit()
    for n in sys.argv[1:] if sys.argv[1]!='tutti' else PZ:random.seed(2000);_n[0]=2000000+list(PZ).index(n)*10000;salva(f'strati/{n}.svg',1200,1200,PZ[n]())
