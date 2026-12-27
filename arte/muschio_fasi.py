# le quattro fasi prima del Muschio Grigio Topo: come ci e' entrato, il topo? E intanto sulla valigia la partenza slitta.
# 0: spunta sicuro di se'; dietro l'orlo c'e' gia' un clandestino. 1: il topo gli e' salito in testa. 2: gli rosicchia l'orlo dell'occhio, faccia a faccia.
# 3: e' mezzo dentro, si vede solo il didietro, e l'occhio e' rotolato nel muschio. python3 muschio_fasi.py [0 1 2 3] -> strati/muschio-N.svg
import sys
import muschio as m
from muschio import *
import china
F=0;SP=1.
KAPPA=(.72,.83,.93,1.);TAGLIO=((604,650,606,922),(604,752,606,922),(604,900,606,926),(600,600,600,600))   # il punto della testa che tocca la polvere, e dove sta la polvere
m_posa,m_QT,m_PIEG,m_CREPA=m.posa,m.QT,m.PIEG,m.CREPA
def brush(P,w,*a,**k):return china.brush(P,w*SP,*a,**k)   # la china resta grossa uguale anche quando il pezzo e' rimpicciolito
def posa(C,q,w=9,seme=1,omb=(8,14,10,.6)):return m_posa(C,q,w*SP,seme,omb)
def T(p):x,y,X,Y=TAGLIO[F];k=KAPPA[F];return X+(p[0]-x)*k,Y+(p[1]-y)*k
def gruppo(s,x,y,X,Y,k,g=0):return f'<g transform="translate({X} {Y}) rotate({g}) scale({k}) translate({-x} {-y})">{s}</g>'
def in_testa(f):
    def g():
        global SP
        SP=1/KAPPA[F]**.8;s=f();SP=1.;x,y,X,Y=TAGLIO[F];return clip([(0,-60),(1200,-60),(1200,1000),(0,1000)],gruppo(s,x,y,X,Y,KAPPA[F])) if F<3 else s
    return g
# ═══ QUANTO MUSCHIO, E DOVE
CAP=([(548,276),(572,244),(616,228),(662,232),(700,254),(712,284),(676,300),(628,298),(584,300)],
 [(536,276),(570,236),(626,216),(690,222),(748,246),(796,288),(826,346),(822,398),(794,404),(766,364),(722,340),(676,330),(640,308),(590,306)],
 [(462,296),(500,246),(566,218),(652,212),(724,230),(788,270),(836,326),(858,396),(850,456),(844,510),(826,546),(804,538),(792,504),(780,470),(752,440),(716,410),(672,376),(626,346),(580,338),(536,314),(492,322)],
 [(448,302),(466,262),(516,232),(580,214),(652,214),(724,232),(788,270),(836,326),(858,396),(856,462),(882,520),(886,590),(866,640),(872,700),(846,744),(806,738),(776,700),(790,660),(800,620),(794,560),(782,502),(756,458),(722,440),(692,412),(660,376),(622,352),(588,340),(552,310),(510,318),(478,326)])
BAR3=[(424,850),(470,874),(530,896),(610,902),(690,892),(752,860),(800,824),(850,830),(872,866),(900,896),(932,910),(940,938),(880,956),(800,962),(716,970),(660,984),(604,990),(548,982),(490,964),(400,957),(300,954),(264,936),(284,906),(330,884),(376,856)]
CHIAZZE=([(700,936),(738,908),(786,892),(850,896),(908,914),(938,940),(900,956),(820,962),(744,962),(708,952)],[(264,942),(288,918),(338,904),(392,910),(424,932),(404,954),(330,957),(278,954)])
def cappa_g():return muschio(CAP[F],1100+F*7,(12,14,16,16)[F],(26,38,46,50)[F],1.,verde=(.5,.4,.3,.26)[F])
def isole_g():return ''.join(muschio(ISOLE[i],1420+i*20,6,(15,15,9)[i],1.,verde=.40,omb=(3,7,6,.6),w=3.4,fitto=.60) for i in((),(2,),(1,2),(0,1,2))[F])
def barba_g():return muschio(BAR3,1200,14,40,1.16,su=.06,verde=.30,fitto=.62) if F==3 else ''.join(muschio(P,1240+i*9,11,26,1.1,su=.05,verde=.42,fitto=.62) for i,P in enumerate(CHIAZZE)) if F==2 else ''
def angolo():return m.assaggio() if F==3 else muschio([(238,1118),(234,1096),(246,1076),(262,1072),(276,1088),(296,1100),(308,1120),(270,1124)],1530,6,14,1.,verde=.45,omb=(4,7,6,.6),w=4,fitto=.60) if F==2 else ''
STE=([None,None,None,([(634,262),(626,206),(648,162)],14,30,4),None],
 [None,([(676,250),(672,170),(704,122),(754,126),(770,162)],15,31,2),None,([(786,296),(800,244),(828,212)],11,22,4),None],
 [([(500,280),(484,214),(446,184),(404,196),(388,234)],14,29,1),([(618,240),(604,160),(626,104),(676,92),(706,124)],15,33,2),None,([(556,250),(546,202),(530,166)],10,19,4),None],
 [STELI[0],([(596,240),(584,156),(608,96),(662,82),(700,114)],16,35,2),None,STELI[3],STELI[4]])
# ═══ LA FACCIA ancora intera: tutti e due gli occhi
SPEC=lambda q:[(1204-x,y) for x,y in q]
def pieghe():
    b=[q for i,q in enumerate(m_PIEG) if i not in(16,17)]
    if F==3:return [q for i,q in enumerate(m_PIEG) if i not in(18,19)]+[([(520,800),(504,822),(508,856)],5.4),([(696,800),(712,822),(706,856)],5.4)]
    b+=[(SPEC(q),w) for q,w in m_PIEG[2:5]];return b if F==2 else [q for q in b if max(y for _,y in q[0])<(645,735)[F]]
def crepe():
    if F==3:return m_CREPA
    if F==2:return m_CREPA[1:]+(([(716,512),(726,496),(720,480),(732,462)],4.4),([(726,496),(742,490)],3),([(690,508),(678,492),(682,478)],3.6))
    return m_CREPA[4:] if F else m_CREPA[4:5]
def fossa(H):
    if F<3:bozza(H,698,566,68,40,-38,0,2.6);bozza(H,696,546,52,16,18,0,2.4)
    else:bozza(H,607,826,92,52,-20,0,3.)
def testa_g():
    s=m.testa()
    if F<3:q=masc(cr(TE_,True,4));s+=nero(q*(.40*np.exp(-(((XX-698)/74)**2+((YY-546)/32)**2)**1.3)),'#1a1030')
    return s
VERDE_=('#e2ecc4','#8a9a62','#262f1c')
def occ(x,y,v,ap,ix,iy,ri,pup,seme,giu=1.):   # ap: quanto e' alzata la palpebra
    A=[(x+v*a,y+(b*ap if b<0 else b*giu)) for a,b in((-56,7),(-34,-9),(-4,-15),(28,-12),(53,5),(34,22),(2,27),(-30,21))];D=cr(A,True,8);q=masc(D);r=np.hypot((XX-x)/60,(YY-y+2)/52);H=np.sqrt(np.clip(1-r*r,0,1))*46;ix+=x;iy+=y;d=np.hypot(XX-ix,(YY-iy)*1.03);an=np.arctan2(YY-iy,XX-ix);iri=sm(ri+1.5,ri-1.5,d+np.sin(an*9)*.5);pu=sm(pup+.9,pup-.9,d);fib=.5+.5*np.sin(an*30+d*.5)
    p=fondi(('#f4eede','#b9a9a4','#4c3448'),('#d89088','#8a3c48','#2c1020'),np.clip(sm(24,62,d)*(.55+.12*F)+.2*rm_(9,seme),0,1));p=fondi(p,VERDE_,iri*(.6+.4*fib));p=fondi(p,('#0a0a14',)*3,pu);C=luci(H,p,base=.44,forza=.5,cavo=0,seme=seme+1);om=sfoca(np.roll(1-q,10,0),7);C=C*(1-np.clip(om*1.3,0,.80))[...,None];s=immagine(C,q);R=random.Random(seme);w=''
    for k in range(7+4*F):g=(k+R.uniform(.05,.75))*6.283/(7+4*F);w+=brush([(x+math.cos(g)*55,y+math.sin(g)*26*max(1,ap*.7)),(ix+math.cos(g+.2)*36,iy+math.sin(g+.2)*26),(ix+math.cos(g+.05)*(ri+5),iy+math.sin(g+.05)*(ri+2))],2.6,.02,.8,'#a02434',.8)
    s+=clip(D,w+brush([(ix+ri*math.cos(g),iy+ri*.97*math.sin(g)) for g in np.linspace(0,6.6,24)],3.8,.05,.05,INK,.9)+f'<ellipse cx="{ix-7}" cy="{iy-6}" rx="5" ry="4" fill="#fff" opacity=".95"/>')+brush(A[:5],13 if ap<1.4 else 9,.10,.10)+brush(A[4:]+[A[0]],5.5,.15,.15)+brush([(a+1,b+5) for a,b in A[4:]+[A[0]]],3,.25,.25,'#e8b0a8',.8)
    e=15*(ap-1)*.55;s+=brush([(x-v*54,y-8),(x-v*30,y-28-e),(x,y-35-e),(x+v*32,y-30-e),(x+v*56,y-8)],5.4,.2,.25)
    if ap<1.4:
        for k in range(8):t=(k+1)/9;a=at(cr(A[:5],False),t);s+=brush([(a[0],a[1]-5),(a[0]+v*(t-.5)*6,a[1]-10),(a[0]+v*(t-.5)*12,a[1]-15)],3,.05,.9,INK,.85)
    return s
def occhi_g():
    if F==0:return occ(OX,OY,1,1.15,6,1,21,8.5,2100)+occ(698,566,-1,1.0,-2,1,21,8.5,2110)
    if F==1:return occ(OX,OY,1,1.75,-3,-8,21,8,2120)+occ(698,566,-1,1.55,-14,-7,21,8,2130)   # alza gli occhi: c'e' qualcuno, lassu'
    if F==2:return occ(OX,OY,1,1.5,27,1,20,6.5,2140)+occ(698,568,-1,2.35,5,-7,18,4.2,2150,1.18)   # quello di destra si trova un muso davanti
    return occ(OX,OY,1,2.0,24,0,19,4.4,2160,1.12)
# ═══ LA BOCCA
def bocca():   # stretta: non si muove, magari se ne va da solo
    LS=[(516,808),(550,792),(584,787),(607,791),(632,787),(664,792),(698,810)];LG=[(520,812),(556,812),(606,810),(656,812),(694,814)]
    return m.labbro([(x,y+4) for x,y in LG],lambda t:5+15*math.sin(math.pi*t)**.8,1650)+brush([(508,816),(544,805),(582,801),(607,804),(636,801),(670,805),(706,818)],8.5,.12,.12)+m.labbro(LS,lambda t:5+11*math.sin(math.pi*t)**.7,1655)
def grido():
    BU=[(534,824),(546,800),(576,786),(607,790),(640,786),(670,800),(684,826),(676,856),(646,874),(607,878),(570,873),(542,854)];D=cr(BU,True,8);q=masc(D);r=np.hypot((XX-607)/74,(YY-834)/44);s=immagine(rampa(('#8a2c3c','#3c1022','#0e040c'),np.clip(.60-.55*r+.12*rm_(12,371),0,1)),q);t='';R=random.Random(12)
    Hl,ml,_,_=tubo_h([(560,884),(607,858),(654,884)],lambda t:38,.8);t+=posa(luci(np.maximum(Hl,0)+rm_(5,372)*1.6,('#c88890','#74303e','#240a16'),base=.28,forza=.60,seme=373,bagno=.3,luc=24),ml,4.6,374,(2,4,5,.5))+brush([(606,848),(609,858),(605,872)],3.6,.2,.5)
    for i,(x,w,r_,h) in enumerate(((566,19,0,30),(590,20,0,24),(652,18,0,27),(578,17,1,22),(640,19,1,25))):   # gliene restano cinque
        y0,y1=(780,790+h) if not r_ else (888,872-h);k=1 if not r_ else -1;mt=masc(cr([(x-w/2,y0),(x+w/2,y0),(x+w/2+1,(y0+y1)/2),(x+w/2-2,y1-3*k),(x+R.uniform(-3,3),y1+1.5*k),(x-w/2+2,y1-3*k),(x-w/2-1,(y0+y1)/2)],True,5));t+=posa(luci(gonfia(mt,12,90)+rm_(4,340+i)*.6,fondi(('#f0e4c4','#a89670','#42302c'),('#b89058','#684628','#2a1414'),np.clip(.4+.3*rm_(12,341+i),0,1)),base=.36,forza=.58,seme=342+i,cavo=.03,bagno=.3,luc=26),mt,4.6,343+i,(2,5,4,.5))+brush([(x+4,y0+12*k),(x+5,(y0+y1)/2)],2.4,.2,.6,INK,.7)
    s+=clip(D,t+nero(np.clip(sfoca(1-q,8)*1.5-.35,0,.8)*q,'#14060c'))
    return s+m.labbro([(532,832),(546,862),(574,879),(607,883),(642,879),(672,863),(686,834)],lambda t:7+9*math.sin(math.pi*t)**.8,1650)+m.labbro([(528,830),(544,800),(576,783),(607,788),(640,783),(672,800),(690,832)],lambda t:7+8*math.sin(math.pi*t)**.7,1655)
# ═══ LA POLVERE di Luna dentro la valigia
def polvere():
    P=[(276,964),(268,952),(278,934),(324,918),(392,908),(452,892),(524,902),(607,910),(690,902),(756,890),(816,906),(880,918),(926,932),(936,950),(928,964),(800,966),(600,966),(400,966)];q=masc(cr(P,True,6));tx=masc(cr([T(p) for p in TE_],True,4));H=gonfia(q,40,700)+rm_(26,2200)*5+rm_(7,2201)*2.4+rm_(2.4,2202)*1.3
    C=luci(H,fondi(SASSO,TOPO,np.clip(.35+.3*rm_(30,2203),0,1)),base=.30,forza=.62,cavo=.05,seme=2204,viola=.25,luc=12);C=C*(1-.52*np.exp(-((XX-640)/(190+20*F))**2-((YY-906)/22)**2))[...,None]
    s=nero(np.clip(sfoca(np.roll(q,-6,0),12)*1.1,0,.72)*tx,'#120a20')+posa(C,q,7,2205,(0,0,3,.01));R=random.Random(2206)
    for k in range(46):x=R.uniform(280,920);y=R.uniform(912,944);s+=brush([(x,y),(x+R.uniform(4,9),y+2),(x+R.uniform(9,20),y+1)],R.uniform(2,3.4),.2,.6,INK,.8)
    for k in range(12):x=R.uniform(290,910);y=R.uniform(916,938);a=R.uniform(3,6.5);s+=shape([(x-a,y),(x-a*.3,y-a*.8),(x+a*.8,y-a*.4),(x+a,y+a*.4),(x,y+a*.7)],'#a8a4b8',f'stroke="{INK}" stroke-width="2.400"')
    return s
# ═══ IL TOPO
PELO=('#c2b6ba','#6a606c','#15101c')
def pelo(q,H,dire,seme,n,l0=10,l1=20):   # ciuffi che seguono il corpo: chiari dove batte la luce, inchiostro in ombra; quelli sul bordo escono
    R=random.Random(seme);nx,ny,nz=normali(sfoca(H,3));LL=nx*LU[0]+ny*LU[1]+nz*LU[2];ys,xs=np.where(q>.6);a='';b=''
    for _ in range(n):
        i=R.randrange(len(xs));x,y=float(xs[i]),float(ys[i]);e=dire(x,y)+R.gauss(0,.16);l=R.uniform(l0,l1);v=float(LL[int(y),int(x)])+R.gauss(0,.08);f=[(x,y),(x+math.cos(e+.14)*l*.5,y+math.sin(e+.14)*l*.5),(x+math.cos(e)*l,y+math.sin(e)*l)]
        if v<.40:a+=brush(f,R.uniform(2.6,4),.05,.85,INK,.92)
        elif v<.58:a+=brush(f,R.uniform(1.8,2.8),.08,.8,(INK,'#8a7e8a')[R.random()<.5],.8)
        else:b+=brush(f,R.uniform(1.6,2.4),.1,.8,('#e0d6d6','#b8acb2')[R.random()<.5],.75)
    return b+a
def zampetta(x,y,an,k,seme,n=4):   # palmo e dita ossute in un'unica pelle, con le unghie piantate
    R=random.Random(seme);H=np.full((N,N),-1.,np.float32);q=np.zeros((N,N),np.float32);un='';gi=''
    for j in range(n+1):
        if j==n:P=[(x-math.cos(an)*12*k,y-math.sin(an)*12*k),(x,y),(x+math.cos(an)*13*k,y+math.sin(an)*13*k)];h,e,_,_=tubo_h(P,lambda t:k*(17+4*t),1.);H=np.maximum(H,h);q=np.maximum(q,e);break
        a=an+(-.72+1.44*j/(n-1))+R.uniform(-.06,.06);l=k*R.uniform(36,43)*(1-.20*abs(j-(n-1)/2)/((n-1)/2));o=k*(-7+14*j/(n-1));bx,by=x+math.cos(an)*8*k-math.sin(an)*o,y+math.sin(an)*8*k+math.cos(an)*o;P=[(bx,by),(bx+math.cos(a)*l*.5-math.sin(a)*1.5,by+math.sin(a)*l*.5+math.cos(a)*1.5),(bx+math.cos(a+.10)*l,by+math.sin(a+.10)*l)];h,e,_,_=tubo_h(P,lambda t:k*7.8*(1-.26*t+.32*math.exp(-((t-.52)/.13)**2)),1.);H=np.maximum(H,h);q=np.maximum(q,e)
        z=lambda r,o,P=P,a=a:(P[2][0]+math.cos(a)*r*k-math.sin(a)*o*k,P[2][1]+math.sin(a)*r*k+math.cos(a)*o*k);un+=shape([z(-2,-3.2),z(-2,3.2),z(6,2.2),z(14,1),z(6,-2)],'#efe2c2',f'stroke="{INK}" stroke-width="2"')
        for g in(.46,.60):c_=at(cr(P,False),g);gi+=brush([(c_[0]+math.sin(a)*3.4*k,c_[1]-math.cos(a)*3.4*k),(c_[0]+math.cos(a),c_[1]+math.sin(a)),(c_[0]-math.sin(a)*3.4*k,c_[1]+math.cos(a)*3.4*k)],1.8,.2,.2,INK,.8)
    return un+posa(luci(np.maximum(H,0)+rm_(2.4,seme)*.5,fondi(ROSA,TOPO,np.clip(.36+.3*rm_(9,seme+3),0,1)),base=.31,forza=.62,cavo=.05,seme=seme,bagno=.18,luc=20),q,3.2,seme+9,(3,5,4,.6))+gi
def coda_g(P,k=1.):m.CODA=P;return m.coda()
def dorso(P0,P1,W,capo,seme,piega=0.):   # visto da dietro: P0 il collo, P1 la groppa
    dx,dy=P1[0]-P0[0],P1[1]-P0[1];L=math.hypot(dx,dy);dx/=L;dy/=L
    f=lambda a,b:(P0[0]+dx*a*L-dy*(b*W+piega*math.sin(math.pi*max(0,a))*W),P0[1]+dy*a*L+dx*(b*W+piega*math.sin(math.pi*max(0,a))*W))
    pr=[(-.02,.50),(.18,.70),(.40,.74),(.60,.92),(.80,1.),(.95,.74),(1.04,.30)];pts=[f(a,b) for a,b in pr]+[f(a,-b) for a,b in pr[::-1]]
    if capo:pts=[f(-.50,.0),f(-.46,.13),f(-.34,.24),f(-.20,.44),f(-.08,.50)]+pts+[f(-.08,-.50),f(-.20,-.44),f(-.34,-.24),f(-.46,-.13)]
    q=masc(cr(pts,True,6));H=gonfia(q,W*.95,900)+rm_(9,seme)*2+rm_(3,seme+1)*1.
    for b in(1,-1):x,y=f(.72,.52*b);bozza(H,x,y,W*.52,W*.62,16,math.degrees(math.atan2(dy,dx))-90,2.4)
    solco(H,[f(.10,0),f(.45,.04),f(.92,0)],5,-5,0,.2,.3)
    if capo:
        x,y=f(-.12,0);bozza(H,x,y,W*.44,W*.44,12);solco(H,[f(-.06,.46),f(-.02,0),f(-.06,-.46)],6,7,0,.2,.2)
    C=luci(H,fondi(PELO,MUS,np.clip(.10+.2*rm_(24,seme+2),0,1)),base=.24,forza=.68,cavo=.05,seme=seme+3,viola=.28,bagno=.08,luc=14);dire=lambda x,y:math.atan2(dy,dx)+.55*max(-1,min(1,(-(x-P0[0])*dy+(y-P0[1])*dx)/W))
    s=posa(C,q,6,seme+4,(7,12,9,.65))+pelo(q,H,dire,seme+5,int(L*W/34))
    if capo:
        for i,b in enumerate((1,-1)):   # le orecchie, da dietro: una e' mangiata
            c_=[(-.10,.34),(-.13,.62),(-.03,.86),(.12,.88),(.18,.66),(.08,.42)] if i else [(-.10,.34),(-.14,.60),(-.07,.80),(-.02,.72),(.04,.88),(.13,.84),(.17,.62),(.08,.42)];e=masc(cr([f(a,v*b) for a,v in c_],True,5));x,y=f(.02,.62*b);h=gonfia(e,9,120);bozza(h,x,y,W*.17,W*.17,-9,0,2.4);s+=posa(luci(h+rm_(4,seme+20+i)*.6,fondi(('#d09a98','#7c4654','#28101c'),PELO,.30),base=.30,forza=.62,seme=seme+21+i,viola=.2,bagno=.2,luc=20),e,5,seme+23+i,(4,7,5,.65))+brush([f(-.02,.50*b),f(.04,.62*b),f(.09,.70*b)],2.4,.1,.7,INK,.8)
        x,y=f(-.50,0);s+=shape([f(-.55,0),f(-.53,.10),f(-.47,.12),f(-.45,0),f(-.47,-.12),f(-.53,-.10)],'#a85868',f'stroke="{INK}" stroke-width="2.600"')
        for v in(1,-1):
            for k,(a,l) in enumerate(((.25,.50),(-.05,.62),(-.35,.52))):s+=brush([f(-.42,.12*v),f(-.42-a*.2,(.12+l*.55)*v),f(-.40-a*.45,(.12+l)*v)],1.9,.05,.6,'#d8d0dc',.85)
    return s
def topo_0():   # il clandestino: occhi sopra l'orlo
    global SP
    K=1.44;SP=1/K**.85;g=masc(cr([(626,640),(632,590),(656,556),(700,546),(748,556),(772,592),(778,640)],True,6));H=gonfia(g,40,600)+rm_(8,2300)*1.6;s=posa(luci(H,PELO,base=.12,forza=.55,seme=2301,viola=.35),g,5,2302,(4,8,8,.6))+pelo(g,H,lambda x,y:math.atan2(y-600,x-701),2303,170,8,16)+m.ratto();SP=1.
    return clip([(600,600),(1000,600),(1000,956),(600,956)],gruppo(s,701,602,832,930,K,3))
def dita_0():
    global SP
    K=1.24;SP=1/K**.85;z=m.zampa();SP=1.;return gruppo(z,654,592,752,944,K,2)+f'<g transform="translate(908 944) scale({-K} {K}) translate(-654 -592)">{z}</g>'
def topo_1():   # accucciato sul cranio, si sporge a guardarlo
    global SP
    X,Y=T((520,300));s=coda_g([(X-70,Y-40),(X-112,Y-30),(X-128,Y+24),(X-108,Y+84),(X-124,Y+134),(X-160,Y+140),(X-172,Y+112),(X-150,Y+98)])
    s+=zampetta(X-36,Y+27,1.80,1.12,2320)+zampetta(X+54,Y+25,1.32,1.12,2340)+zampetta(X-92,Y+16,2.30,1.05,2360)
    g=masc(cr([(X-88,Y+8),(X-98,Y-44),(X-72,Y-100),(X-14,Y-126),(X+48,Y-108),(X+80,Y-56),(X+76,Y+2),(X+30,Y+16),(X-40,Y+18)],True,6));H=gonfia(g,64,1200)+rm_(9,2310)*2+rm_(3,2311);bozza(H,X-58,Y-28,36,42,14,0,2.4);s+=posa(luci(H,fondi(PELO,MUS,np.clip(.08+.2*rm_(24,2312),0,1)),base=.24,forza=.68,cavo=.05,seme=2313,viola=.28,bagno=.08,luc=14),g,6.4,2314,(8,14,10,.7))+pelo(g,H,lambda x,y:math.atan2(y-Y+10,x-X-6)-.25,2315,330)
    K=1.30;SP=1/K**.85;t=m.ratto();SP=1.
    return s+gruppo(t,701,600,X+14,Y+8,K,-5)
def denti():   # morsi sulla pietra: solchi corti a coppie, storti, uno diverso dall'altro
    s='';R=random.Random(2395)
    for x,y,a in((652,520,2.3),(668,503,2.0),(688,497,1.75),(738,503,1.25),(757,514,.95),(676,519,2.1),(748,524,1.1)):
        for o in(-3.4,3.2):
            l=R.uniform(5,11);b=a+R.uniform(-.2,.2);o+=R.uniform(-.8,.8);P=[(x-math.sin(a)*o-math.cos(b)*l,y+math.cos(a)*o-math.sin(b)*l),(x-math.sin(a)*o,y+math.cos(a)*o),(x-math.sin(a)*o+math.cos(b)*l,y+math.cos(a)*o+math.sin(b)*l)];s+=brush([(u+2.2,v+1.6) for u,v in P],2,.2,.6,'#e6e2f0',.7)+brush(P,R.uniform(2.8,4.4),.15,.7,INK,.95)
    return s
def topo_2():   # a testa in giu', i denti sull'orlo dell'occhio
    A,B=(722,436),(772,300);s=coda_g([(774,306),(812,262),(866,262),(906,310),(916,380),(938,430),(974,426),(976,396),(954,392)]);an=math.atan2(A[1]-B[1],A[0]-B[0])
    return s+denti()+zampetta(668,410,an+.70,1.10,2400)+zampetta(790,434,an-.85,1.10,2420)+zampetta(708,322,an+1.5,1.15,2440)+zampetta(826,350,an-1.3,1.15,2460)+dorso(A,B,66,1,2480)
def tana_g():   # la tana, vuota: il topo sta entrando
    r,z=m.ratto,m.zampa;m.ratto=m.zampa=lambda:'';s=m.tana();m.ratto,m.zampa=r,z;return s
def topo_3():
    A,B=(700,556),(746,706);s=coda_g([(746,704),(776,756),(822,786),(870,776),(896,736),(934,726),(958,752),(948,784),(924,782)]);s+=zampetta(668,672,2.55,1.2,2500)+zampetta(800,654,.25,1.2,2520)
    d=dorso(A,B,68,0,2540,.0);buio=np.clip(1.12-np.hypot((XX-698)/84,(YY-548)/62),0,1)*1.5;q=masc(cr([(630,560),(660,520),(740,520),(776,570),(800,640),(812,720),(740,740),(670,720),(640,640)],True,6))
    s+=clip([(600,540),(640,522),(700,512),(750,522),(840,560),(840,760),(600,760)],d)+nero(np.clip(sm(616,572,YY+rm_(10,2560)*5)*sfoca(masc(cr([(630,530),(660,508),(740,508),(778,560),(790,630),(630,630)],True,5)),9)*1.15,0,.97)*np.clip(sfoca(masc(cr(TANA,True,3)),1.2)*1.4-.4,0,1),'#0a0610')
    R=random.Random(2570)
    for k in range(15):x=644+k*9.4+R.uniform(-4,4);y=622-abs(k-7)*1.6+R.uniform(-8,9);l=R.uniform(9,19);s+=brush([(x,y),(x+l*.2,y+l*.5),(x+l*.35+R.uniform(-3,3),y+l)],R.uniform(2.4,3.8),.05,.85,INK,.88)   # il pelo schiacciato contro l'orlo rotto
    return s
def palla():   # l'occhio, rotolato nel muschio: guarda ancora
    x,y,r=346,872,37;s=nero(.75*np.exp(-(((XX-x-8)/44)**2+((YY-y-32)/13)**2)**1.2),'#0a0812');Hn,mn,tn,un=tubo_h([(x+26,y+10),(x+58,y+22),(x+74,y+4),(x+100,y+14),(x+112,y+32)],lambda t:17*(1-.6*t),.9);s+=posa(luci(np.maximum(Hn,0)+rm_(4,2600)*.8,('#e0808a','#8c2c40','#2c0a18'),base=.34,forza=.62,seme=2601,bagno=.3,luc=22),mn,5,2602,(5,8,6,.65))
    q=masc([(x+r*math.cos(g)*1.02,y+r*math.sin(g)) for g in np.linspace(0,6.283,48)[:-1]]);d0=np.hypot(XX-x,YY-y)/r;H=np.sqrt(np.clip(1-d0*d0,0,1))*r;ix,iy=x+3,y-6;d=np.hypot((XX-ix),(YY-iy));an=np.arctan2(YY-iy,XX-ix);p=fondi(('#f6f0e0','#b9a9a4','#4c3448'),('#d89088','#8a3c48','#2c1020'),np.clip(sm(20,40,d)*.7+.2*rm_(8,2603),0,1));p=fondi(p,VERDE_,sm(18.5,16,d+np.sin(an*9)*.5)*(.6+.4*(.5+.5*np.sin(an*30+d*.5))));p=fondi(p,('#0a0a14',)*3,sm(7.4,5.8,d));s+=posa(luci(H,p,base=.34,forza=.62,cavo=0,seme=2604,luc=26,viola=.15),q,6,2605,(7,9,8,.6));R=random.Random(2606);w=''
    for k in range(15):g=(k+R.uniform(.05,.75))*6.283/15;w+=brush([(x+math.cos(g)*r,y+math.sin(g)*r),(ix+math.cos(g+.22)*28,iy+math.sin(g+.22)*28),(ix+math.cos(g+.05)*20,iy+math.sin(g+.05)*20)],2.4,.02,.8,'#a02434',.85)
    s+=clip([(x+r*math.cos(g),y+r*math.sin(g)) for g in np.linspace(0,6.283,48)[:-1]],w)+brush([(ix+17.5*math.cos(g),iy+17.5*math.sin(g)) for g in np.linspace(0,6.6,24)],3.4,.05,.05,INK,.9)+f'<ellipse cx="{x-9}" cy="{y-15}" rx="6" ry="4.600" fill="#fff" opacity=".95"/>'
    for k in range(30):
        a=x+R.uniform(-38,40);u=abs(a-x)/40;b=y+math.sqrt(max(0,r*r-(a-x)**2))*.96+R.uniform(0,7);l=R.uniform(6,15)+7*u*R.random();e=-math.pi/2+(a-x)*.022+R.uniform(-.5,.5);s+=brush([(a,b+4),(a+math.cos(e)*l*.5,b+math.sin(e)*l*.5),(a+math.cos(e+.3)*l,b+math.sin(e+.3)*l)],R.uniform(2.2,3.8),.05,.85,(INK,'#7f916a','#a9b98c',INK)[k%4],.95)
    return s
# ═══ METTERE INSIEME
def prepara(f):
    global F
    F=f;m.brush=brush;m.posa=posa;m.CAVA=int(f==3);m.PIU=fossa;m.QT=m_QT if f==3 else m_QT+9;m.SCR=('PARTO SUBITO','PARTO TRA POCO','PARTO STASERA','PARTO STANOTTE')[f];m.PIEG=pieghe();m.CREPA=crepe();m.STELI=STE[f];m.forma.cache_clear()
def parti(f):
    t=in_testa;a=[m.dietro,t(m.steli),t(testa_g),t(m.segni),t(isole_g),t(occhi_g)]
    if f==0:return a+[t(cappa_g),polvere,topo_0,m.valigia,dita_0]
    if f==1:return a+[t(cappa_g),topo_1,polvere,m.valigia]
    if f==2:return a+[t(m.ciglio),t(bocca),t(cappa_g),t(topo_2),polvere,m.valigia,angolo,barba_g]
    return a+[m.ciglio,tana_g,grido,cappa_g,topo_3,m.valigia,angolo,barba_g,palla]
def fai(q):
    f,k=q;prepara(f);import pezzi;pezzi.nid[0]=6000000+(f+1)*100000+k*3000;random.seed(2900+k);return parti(f)[k]()
if __name__=='__main__':
    from multiprocessing import Pool
    ff=list(map(int,sys.argv[1:] or '0123'));L=[(f,k) for f in ff for k in range(len(parti(f)))]
    with Pool(4) as p:o=p.map(fai,L,chunksize=1)
    for f in ff:salva(f'strati/muschio-{f}.svg',1200,1200,''.join(s for (g,_),s in zip(L,o) if g==f))
