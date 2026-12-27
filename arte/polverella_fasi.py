# le quattro fasi prima della Polverella: qualcuno si avvicina. 0: dorme, la polvere tirata su fino al mento. 1: nella polvere c'e' un'orma, prima non c'era; l'ombra le tocca la fronte e lei guarda per terra.
# 2: due orme, l'ombra le e' scesa sugli occhi. 3: tre orme; si butta di lato, per questo lo scarpone ne prendera' solo meta'. A ogni passo la polvere salta e non ricade: diventera' la corolla.
# python3 polverella_fasi.py [0 1 2 3] -> strati/polverella-N.svg
import sys
import polverella as g
from polverella import *
F=0
CEN=((602,792),(600,702),(604,592),(664,500));KAP=(.58,.66,.78,.87);GIR=(-3,-5,3,17)   # dove sta la faccia (il suo 602,500), quanto e' grande, quanto e' piegata
luna_pezzi.LET["'"]=[[(.26,-.16),(.24,.08),(.06,.34)]];luna_pezzi.LET['!']=[[(.22,0),(.20,.66)],[(.18,.93),(.22,1.0)]]
SCRITTE=(('CHE PACE',0),("CHI C'E?",6.10),('OCCUPATO',0),('ASPETTA!',0));ORME_=g.ORME
# ═══ LA VISTA: i pezzi sono scritti nelle coordinate del fiore; qui si spostano, si rimpiccioliscono e si piegano, la luce resta quella del foglio
ORI={n:getattr(g,n) for n in('XX','YY','LU','masc','brush','shape','clip','tubo_h','lin','solco','bozza','gonfia','posa','luci','immagine','path')}
def vista(c=None,C=None,k=1.,gr=0):
    O=ORI;Z=dict(O);T=lambda p:p;omb=lambda C_:C_*(1-buio()[...,None]*(1-.22*esa('#5a4ab0')))
    if c is None:
        if F:Z['posa']=lambda C_,m,*q,**r:O['posa'](omb(C_),m,*q,**r)
    else:
        a=math.radians(gr);co,si=math.cos(a),math.sin(a);sp=k**.40
        def T(p):x,y=p[0]-c[0],p[1]-c[1];return C[0]+k*(x*co-y*si),C[1]+k*(x*si+y*co)
        TT=lambda P:[T(p) for p in P];dx,dy=XX0-C[0],YY0-C[1];Z['XX'],Z['YY']=(dx*co+dy*si)/k+c[0],(-dx*si+dy*co)/k+c[1];Z['LU']=(LU0[0]*co+LU0[1]*si,-LU0[0]*si+LU0[1]*co,LU0[2])
        Z['masc']=lambda P,z=3:O['masc'](TT(P),z);Z['brush']=lambda P,w,*q,**r:O['brush'](TT(P),w*sp,*q,**r);Z['shape']=lambda P,*q,**r:O['shape'](TT(P),*q,**r);Z['clip']=lambda D,s:O['clip'](TT(D),s);Z['path']=lambda Q,z=True:O['path'](TT(Q),z)
        Z['tubo_h']=lambda P,W,sch=1.,n=14:O['tubo_h'](TT(P),lambda t:W(t)*k,sch,n)
        def lin_(P,pad,n=14,liscia=True):s,d,t,z=O['lin'](TT(P),pad*k,n,liscia);return s,d/k,t,z
        Z['lin']=lin_;Z['solco']=lambda H,P,w,h,*q,**r:O['solco'](H,TT(P),w*k,h,*q,**r);Z['bozza']=lambda H,x,y,rx,ry,h,rot=0,e=2.:O['bozza'](H,*T((x,y)),rx*k,ry*k,h,rot+gr,e);Z['gonfia']=lambda m,a_,*q:O['gonfia'](m,a_*k,*q)
        Z['posa']=lambda C_,m,w=9,seme=1,om=(8,14,10,.6):O['posa'](omb(C_),m,w*sp,seme,om);Z['luci']=lambda H,*q,**r:O['luci'](H*k**.7,*q,**r);Z['immagine']=lambda C_,m,*q:O['immagine'](C_*(1-.34*buio()[...,None]*(1-.22*esa('#5a4ab0'))),m,*q)
    for n,v in Z.items():setattr(g,n,v);globals()[n]=v
    return T
XX0,YY0,LU0=XX,YY,LU
viso_v=lambda:vista((602,500),CEN[F],KAP[F],GIR[F])
# ═══ L'OMBRA DELLA SUOLA: la stessa dell'impronta, prima che arrivi. Scende e si fa netta
OM=(None,((546,594),(606,150),.98,2.6,.76),((536,694),(604,246),1.0,3.6,.76),((534,742),(606,262),1.16,1.8,.82))   # tacco, punta, larghezza, sfocatura, quanto e' scura
def suola(X,Y):
    (ax,ay),(bx,by),w,b,k=OM[F];l=math.dist((ax,ay),(bx,by));ux,uy=(bx-ax)/l,(by-ay)/l;t=((X-ax)*ux+(Y-ay)*uy)/l;o=-(X-ax)*uy+(Y-ay)*ux;T=np.linspace(0,1,60);h=np.interp(np.clip(t,0,1),T,[hw(q) for q in T])*w
    h=h*(1+.060*np.tanh(np.cos(2*np.pi*t*NB)*4)*(np.abs(t-.33)>.06));e=np.maximum(np.abs(o)-h,np.maximum(-t-.02-.012*(1-(o/70)**2),t-1.0-.035*(1-(o/80)**2))*l);r=.5+.5*np.tanh(np.cos(2*np.pi*(t+.030*(1-(o/np.maximum(h,1))**2))*NB)*2.2);return np.clip(.5-e/(2*b),0,1),r*sm(0,-14,e),e
_b=None
def buio():
    global _b
    if not F:return np.zeros((N,N),np.float32)
    if _b is None:m,r,e=suola(XX0,YY0);_b=(m*(OM[F][4]-(0,.20,.22,.25)[F]*(1-r))).astype(np.float32)
    return _b
# ═══ LA FACCIA INTERA: quella che era prima
TE=[(642,214),(700,228),(748,262),(784,304),(814,360),(823,430),(809,490),(816,540),(802,600),(770,650),(748,704),(722,756),(676,788),(612,800),(546,790),(500,762),(464,706),(438,652),(402,600),(387,540),(396,488),(382,428),(391,356),(424,300),(462,254),(514,226),(580,212)]
OCC=((514,448),(690,448));sp_=lambda P,d=0:[(1204-x+d,y) for x,y in P]   # il lato sinistro, allo specchio
NASO=([(652,552),(684,584),(706,630),(702,684)],7,18,-9);BORSE=([(642,492),(668,506),(706,506),(736,488)],5,13,6),([(664,522),(698,523),(724,508)],4.2,9,4)
FUORI=([(752,430),(768,420),(784,424)],4.4,10,4),([(752,454),(772,456),(788,466)],4.4,10,4),([(750,476),(766,486),(776,500)],4,8,3);GUA=([(766,560),(764,600),(748,640)],4.4,10,-5)
MENTO=([(566,728),(602,738),(644,726)],6,14,6),([(604,748),(603,766)],5,10,0)
FRO=([(470,352),(520,340),(560,350),(602,358),(648,350),(700,340),(748,352)],5,13,6),([(486,318),(540,304),(602,314),(660,304),(724,316)],5,12,6),([(520,286),(566,276),(618,284),(680,276)],4.4,9,5)
SU_=([(452,356),(486,326),(530,322),(572,340),(602,352)],5,13,6),([(606,352),(640,334),(690,318),(736,326),(768,352)],5,13,6),([(480,300),(526,288),(576,300)],5,12,6),([(632,300),(684,284),(734,300)],5,12,6),([(540,264),(602,256),(664,264)],4.4,9,5)   # la fronte tirata su
CIP=([(588,396),(592,416),(586,434)],5,13,4),([(618,394),(613,414),(620,434)],5,13,4)
sn=lambda q:(sp_(q[0]),q[1],q[2],-q[3])
def pieghe():
    B=[NASO,sn(NASO),*MENTO,GUA,sn(GUA)];b=[*BORSE,sn(BORSE[0]),sn(BORSE[1])]
    if F==0:return B[2:]+[(NASO[0][:3],5,12,-6),(sp_(NASO[0][:3]),5,12,6)]+[BORSE[0],sn(BORSE[0])]+[FUORI[0],sn(FUORI[1])]+[FRO[0],FRO[2]]
    if F==1:return B+b+[*FUORI[:2],sn(FUORI[0])]+[*CIP]+[SU_[1],SU_[3],FRO[2]]+[([(480,366),(520,374),(566,388)],5,13,6)]
    if F==2:return B+b+[*FUORI,*map(sn,FUORI)]+[*CIP]+list(SU_)
    return B+[BORSE[0],BORSE[1],sn(BORSE[0]),sn(BORSE[1])]+[*map(sn,FUORI)]+[*CIP,SU_[0],SU_[2],SU_[4]]+[([(640,384),(690,366),(746,372),(790,392)],5,13,6),([(660,356),(704,342),(752,350)],4.6,11,5),([(748,452),(776,440),(802,436)],5,13,5),([(748,462),(778,464),(804,472)],5,13,5),([(744,474),(768,490),(786,508)],5,12,4),([(640,452),(624,440),(616,424)],5,12,4)]
BUCHE_=((788,540,15),(780,392,12),(738,706,9),(704,752,12),(650,774,7),(752,300,13),(722,262,6),(744,574,5),(790,470,6),(410,466,8),(436,284,10),(430,640,8),(486,736,8),(424,566,6),(566,246,7))
COLLI=(None,([(600,800),(604,850),(600,900),(602,960)],[116,112,116,122],30),([(604,730),(600,800),(596,880),(604,960)],[150,126,120,132],40),([(612,690),(592,770),(584,860),(606,960)],[190,150,140,156],52))
_f=None
def forma_f():
    global _f
    if _f is not None:return _f
    vista();k=KAP[F]
    if F:P,W,_=COLLI[F];Hn,mn,T,S=tubo_h(P,lambda t:float(np.interp(t,np.linspace(0,1,len(W)),W)),.74,20)
    else:Hn=np.full((N,N),-1e3,np.float32);mn=T=S=np.zeros((N,N),np.float32)
    if F:
        for o in(-.46,.06,.50):C_=cr(P,False);t0=min(.8,float(np.interp(CEN[F][1]+302*KAP[F]*math.cos(math.radians(GIR[F])),[p[1] for p in C_],np.linspace(0,1,len(C_)))));q=[at(C_,t0+(.97-t0)*t) for t in(0,.33,.66,1)];w=float(np.mean(W))/2;solco(Hn,[(x+o*w*(1 if i else .8),y) for i,(x,y) in enumerate(q)],6*k+1,14*k,8,.12,.1)
    viso_v();md=masc(cr(TE,True,5));Hd=gonfia(md,120,2400);V=np.zeros((N,N),np.float32)
    for v in(-1,1):
        X=lambda x:602+v*(x-602)
        bozza(V,X(700),404,66,17,28,-6*v,2.4);bozza(V,X(690),448,64,40,-44,0,2.6);bozza(V,X(760),560,48,38,26,18*v);bozza(V,X(722),664,34,48,-16,-10*v);bozza(V,X(632),552,18,18,28,0,2.4)
    Hq,mq,tq,uq=tubo_h([(602,392),(600,456),(604,522),(603,606)],lambda t:44+56*min(1,t*1.35),1.);V+=np.where(mq>.01,np.clip(1-uq*uq,0,1)**1.6*(34+30*np.clip(tq*1.3,0,1))*sm(0,.26,tq)*sm(.98,.74,tq),0)
    bozza(V,603,540,36,29,50,0,2.4);bozza(V,604,648,96,42,-14,0,3.);bozza(V,604,744,62,24,22,0,2.4)
    if F==0:
        for x,y in OCC:bozza(V,x,y-4,52,30,40,0,2.4);solco(V,[(x-48,y+7),(x-26,y+17),(x+2,y+21),(x+28,y+17),(x+48,y+6)],6,20,4,.1,.1)
    if F==3:x,y=OCC[1];bozza(V,x+2,y-18,54,18,34,4,2.4);bozza(V,x,y+20,54,17,34,-4,2.4);solco(V,[(x-54,y+12),(x-30,y+1),(x-6,y+6),(x+16,y+1),(x+40,y-5),(x+66,y-20)],8,30,4,.1,.1)
    for q,w,h,l in pieghe():solco(V,q,w,h,l,.15,.25)
    for x,y,a in BUCHE_:q=np.hypot((g.XX-x)/a,(g.YY-y)/(a*.80));V+=-a*.85*np.clip(1-q**2.4,0,1)+a*.36*np.exp(-((q-1.14)/.2)**2)
    m=np.maximum(md,mn);H=somma(np.where(md>.02,Hd,-1e3),Hn,18) if F else np.where(md>.02,Hd,-1e3);H=riempi(np.maximum(H,-60),m)+V*k*(1-.6*mn*(1-md))+(rm_(26,800)*3*k+rm_(9,801)*1.6+rm_(3.2,802)*1.1)*m;_f=(H,m,md,mn,T,S);return _f
def testa_f():
    H,m,md,mn,T,S=forma_f();viso_v();X,Y=g.XX,g.YY;k=KAP[F]
    p=fondi(SASSO,OLIVA,np.clip(.32+.42*rm_(56*k,810)+.28*sm(560,780,Y)+.16*sm(700,560,X),0,1));oc=sum(np.exp(-((X-x)/68)**2-((Y-456)/42)**2) for x,_ in OCC);p=fondi(p,CARNE,np.clip(.40*np.exp(-((X-603)/40)**2-((Y-552)/24)**2)+.48*oc+.42*np.exp(-((X-606)/90)**2-((Y-650)/32)**2),0,.66))
    p=fondi(p,GHIACCIO,np.clip(.30*sm(420,215,Y)+.16*rm_(14,811),0,.45)*md);C=ORI['luci'](H,p,base=.31,forza=.68,cavo=.038,seme=813,viola=.26,bagno=.09,luc=20);C=C+(1-C)*(.28*np.exp(-((X-596)/13)**2-((Y-508)/44)**2)+.24*np.exp(-((X-596)/20)**2-((Y-534)/13)**2))[...,None]*esa('#d8d4e4')
    gi=np.maximum(0,Y-790+((X-606)/110)**2*22);bu=.40*sum(np.exp(-(((X-x)/70)**2+((Y-429)/31)**2)**1.3) for x,_ in OCC)*(.5 if F==0 else 1)+.34*sm(735,835,X+rm_(20,814)*8)*(Y<770)*md+.28*np.exp(-((X-706)/40)**2-((Y-664)/50)**2)+.20*np.exp(-((X-604)/60)**2-((Y-592)/10)**2)+.72*np.exp(-(gi/46)**2)*mn*(1-md)+.30*sm(.1,.9,S)*mn*(1-md)+(.55*sm(890,960,YY0) if F else .62*sm(700,800,Y))
    # l'ombra segue i rilievi: sul naso sale, nell'orbita scende
    if F:q=H-sfoca(H,34);o,r,e=suola(XX0-.30*q,YY0-.55*q);C=C*(1-(o*(OM[F][4]-(0,.20,.22,.25)[F]*(1-r)))[...,None]*(1-.22*esa('#5a4ab0')))
    C=C*(1-np.clip(bu,0,.80)[...,None]*(1-.25*esa('#5a4ab0')));return ORI['posa'](C,m,8.8,815,(11,18,16,.64))
def segni_f():
    s='';R=random.Random(4);T=viso_v();k=KAP[F]
    for q,w,h,l in pieghe():s+=brush(q,w,.2,.45,INK,.95)
    s+=shape([(615,564),(628,555),(640,561),(632,571),(619,570)],'#0c050c')+shape([(590,565),(577,556),(565,562),(573,572),(586,571)],'#0c050c')+brush([(588,575),(603,582),(619,574)],4.8,.2,.2)+brush([(650,538),(658,552),(651,568),(638,575)],5.4,.2,.3)+brush([(555,540),(547,554),(554,570),(567,577)],5.4,.2,.3)+brush([(600,590),(598,602)],3.2,.1,.7)+brush([(616,588),(618,600)],3.2,.1,.7)
    for x,y,a in BUCHE_:el=lambda q,z=1.:(x+a*z*math.cos(q),y+a*.8*z*math.sin(q));s+=brush([el(q) for q in np.linspace(-3.3,.25,9)],min(5,2.2+a*.15),.3,.3)+brush([el(q,1.02) for q in np.linspace(.5,2.6,7)],2.,.3,.3,'#eef0ff',.7)
    c=cr(TE,True,6);dx=[p for p in c if p[0]>700];ys=np.array([p[1] for p in dx]);o=np.argsort(ys);xd=np.array([p[0] for p in dx])[o];ys=ys[o]
    for j in range(34):t=j/33;y=316+t*424;x=float(np.interp(y,ys,xd))-4;l=R.uniform(16,42)*(1 if j%3 else 1.3);s+=brush([(x,y),(x-l*.5,y+3+t*3),(x-l,y+8+t*6)],4.4,.03,.9)
    for j in range(12):t=j/11;y=520+t*220;x=float(np.interp(y,[414,482,540,600,652,706,762],[386,394,389,402,438,464,500]))+4;l=R.uniform(8,18);s+=brush([(x,y),(x+l*.5,y+3),(x+l,y+7)],3.6,.03,.9,INK,.85)
    if F:
        s+=brush([(506,766),(546,789),(580,797),(612,800),(646,795),(678,786),(716,760)],7.4,.12,.12,INK,.96);vista();P,W,_=COLLI[F];C_=cr(P,False);w=float(np.mean(W))/2;y0=T((610,806))[1]
        for o in(-.46,.06,.50):q=[at(C_,t) for t in np.linspace(.2,.97,6)];q=[(x+o*w,y) for x,y in q if y>y0+2];s+=brush(q,5*k+.6,.25,.3,INK,.92) if len(q)>2 else ''
        n=int((950-y0)/8.4)
        for j in range(n):
            y=y0+4+j*8.4;t=float(np.interp(y,[p[1] for p in C_],np.linspace(0,1,len(C_))));x=at(C_,t)[0]+float(np.interp(t,np.linspace(0,1,len(W)),W))/2-3;l=R.uniform(18,46)*k;s+=brush([(x,y),(x-l*.5,y+4),(x-l,y+6)],4,.03,.9,INK,.92)
            if j<n*.7:x=at(C_,t)[0]-float(np.interp(t,np.linspace(0,1,len(W)),W))/2+3;l=R.uniform(10,20)*k;s+=brush([(x,y),(x+l*.5,y+3),(x+l,y+5)],3.4,.03,.9,INK,.85)
        # tratteggio lungo l'orlo dell'ombra, solo sulla faccia
        s+=tratti_ombra()
    vista();return s
def tratti_ombra():   # la china dentro l'ombra: segue i ramponi che verranno
    H,m,md,mn,T,S=forma_f();vista();(ax,ay),(bx,by),w,b,k=OM[F];l=math.dist((ax,ay),(bx,by));ux,uy=(bx-ax)/l,(by-ay)/l;f=lambda t,u:(ax+ux*t*l-uy*u*hw(min(1,max(0,t)))*w,ay+uy*t*l+ux*u*hw(min(1,max(0,t)))*w);q_=H-sfoca(H,34);R=random.Random(33+F);s=''
    for n in range(0,10):
        q=[]
        for u in np.linspace(-.92,.92,27):
            t=(n-.25)/NB-.030*(1-u*u);x,y=f(t,u);i,j=int(np.clip(y,0,N-1)),int(np.clip(x,0,N-1));d=float(q_[i,j]);x,y=x+.30*d,y+.55*d;i,j=int(np.clip(y,0,N-1)),int(np.clip(x,0,N-1))
            q.append((x,y) if 0<t<1 and m[i,j]>.9 else None)
        c=[]
        for p in q+[None]:
            if p and not any(math.dist(p,viso_p(o))<52*KAP[F] for o in OCC) :c.append(p)
            else:
                if len(c)>3:s+=brush(c[::2],3.4*KAP[F]+.6,.2,.3,'#0a0614',(0,.34,.42,.50)[F])
                c=[]
    return s
def viso_p(p):a=math.radians(GIR[F]);co,si=math.cos(a),math.sin(a);x,y=p[0]-602,p[1]-500;return CEN[F][0]+KAP[F]*(x*co-y*si),CEN[F][1]+KAP[F]*(x*si+y*co)
# ═══ GLI OCCHI: gia' uno giallo e uno chiaro, come nel fiore
AZ=('#e0ecf4','#7e9cb4','#1c2c48');GI=('#f4e08a','#b0781c','#3a1c08')
#      (apertura sopra, sotto, sguardo x, y, pupilla, vene, rossore)
SG=(None,((.72,.92,-20,9,8,8,.62),(1.25,1.0,-20,10,8,8,.62)),((1.50,1.05,-10,-10,6.4,12,.85),(1.62,1.05,-14,-11,6.8,12,.80)),((2.05,1.28,-8,-9,4.8,19,1.05),None))
CI=(None,(([(-46,-20),(-18,-30),(20,-38),(58,-40),(80,-32)],0),([(-46,-40),(-18,-64),(20,-74),(58,-64),(84,-42)],0)),(([(-46,-60),(-18,-68),(20,-68),(58,-54),(82,-34)],0),([(-46,-62),(-18,-72),(20,-72),(58,-58),(82,-36)],0)),(([(-46,-70),(-18,-82),(20,-82),(58,-64),(82,-40)],0),([(-52,-20),(-22,-34),(16,-42),(58,-46),(86,-54)],0)))
def occhi_f():
    s='';viso_v()
    for i,(x,y) in enumerate(OCC):
        v=1 if i else -1
        if F==0:   # chiusi, in pace
            L=[(x+v*a,y+b) for a,b in((-50,4),(-28,16),(0,21),(28,17),(52,4))];s+=brush(L,9.5,.12,.12)+brush([(a,b+7) for a,b in L[1:4]],2.6,.3,.3,'#d8a49c',.55)+brush([(x+v*a,y+b) for a,b in((-46,-12),(-22,-25),(4,-28),(30,-22),(50,-9))],4.6,.2,.3)+brush([(x+v*a,y+b) for a,b in((-46,-38),(-16,-52),(22,-56),(60,-46),(84,-28))],8,.18,.5,INK,.95)
            for j in range(9):t=(j+.7)/9.4;a=at(cr(L,False),t);s+=brush([(a[0],a[1]+4),(a[0]+v*(t-.5)*8,a[1]+10),(a[0]+v*(t-.5)*17,a[1]+15)],3,.05,.9,INK,.9)
            continue
        P,_=CI[F][i];s+=brush([(x+v*a,y+b) for a,b in P],9,.18,.5,INK,.95)
        if SG[F][i] is None:   # strizzato: aspetta il colpo
            L=[(x-54,y+12),(x-30,y+1),(x-6,y+6),(x+16,y+1),(x+40,y-5),(x+66,y-20)];s+=brush(L,12,.12,.20)+brush([(x-44,y-8),(x-16,y-20),(x+18,y-19),(x+50,y-30)],5.4,.2,.4)+brush([(x-42,y+25),(x-10,y+31),(x+24,y+26),(x+54,y+10)],5.4,.2,.4)
            for a,b,c in(((-34,-2),(-30,-9),(-22,-14)),((-10,2),(-7,-6),(1,-12)),((14,-2),(18,-9),(27,-14)),((-22,10),(-18,17),(-10,22)),((4,9),(9,16),(18,20)),((30,2),(36,9),(46,11))):s+=brush([(x+a[0],y+a[1]),(x+b[0],y+b[1]),(x+c[0],y+c[1])],3.6,.05,.85,INK,.9)   # la pelle strizzata
            continue
        ap,gi,ox,oy,pu,ve,ro=SG[F][i];A=[(x+v*a,y+(b*ap-(ap-1)*1.5 if b<0 else b*gi)) for a,b in((-50,7),(-32,-8),(-4,-13),(26,-11),(49,3),(31,19),(2,24),(-28,19))];q,D=bulbo(x,y,A,x+ox,y+2+oy,20,AZ if i else GI,pu,820+10*i,ve,ro,1.0);s+=q
        P=A[:5];s+=brush(P,12.5 if ap<1.4 else 10.5,.10,.10)+brush(A[4:]+[A[0]],5.2,.15,.15)+brush([(a+1,b+5) for a,b in A[4:]+[A[0]]],3.6,.25,.25,'#e89a90',.85);e=13*(ap-1)*.8;s+=brush([(x-v*49,y-10-e*.3),(x-v*28,y-26-e),(x,y-31-e),(x+v*28,y-27-e),(x+v*52,y-9-e*.3)],5,.2,.25)
        if ap<1.4:
            for j in range(8):t=(j+.7)/8.4;a=at(cr(P,False),t);s+=brush([(a[0],a[1]-4),(a[0]+v*(t-.5)*5,a[1]-8),(a[0]+v*(t-.5)*10,a[1]-12)],3,.05,.9,INK,.9)
    vista();return s
# ═══ LE BOCCHE. I denti ci sono ancora quasi tutti: quelli che mancheranno se ne vanno col colpo
def dentatura(BU,X,c,y0_,y1_,via,sm_):
    D=cr(BU,True,8);m=masc(D);s=immagine(rampa(('#5e2030','#260c18','#0c0409'),np.clip(.5+.12*rm_(12,860),0,1)),m);t='';R=random.Random(sm_)
    for r_ in(1,0):
        for i in range(len(X)-1):
            if (r_,i) in via:continue
            d=2.5*r_;a,b=X[i]+.8+d,X[i+1]-.8+d;q=(a+b)/2;e=c(q)[r_]+R.uniform(-1.6,1.6);y0=y1_ if r_ else y0_;z=-1 if r_ else 1;mt=masc(cr([(a,y0),(b,y0),(b+.5,(y0+e)/2),(b-1.5,e-2*z),(q+R.uniform(-3,3),e+1.4*z),(a+1.5,e-2*z),(a-.5,(y0+e)/2)],True,5))
            t+=posa(luci(gonfia(mt,11,80)+rm_(4,861+i)*.6,fondi(('#f0e4c4','#a89670','#42302c'),('#b89058','#684628','#2a1414'),np.clip(.32+.3*rm_(12,862+i+r_*9),0,1)),base=.37,forza=.58,seme=863+i,cavo=.03,bagno=.3,luc=26),mt,4,864+i,(2,4,4,.5))
    return s+clip(D,t+nero(np.clip(sfoca(1-m,6*KAP[F])*1.5-.35,0,.8)*m,'#14060c'))
def bocca_f():
    viso_v();v=lambda b,a:(lambda t:b+a*math.sin(math.pi*t)**.8)
    if F==0:s=labbro_f([(548,651),(576,662),(604,666),(634,661),(662,648)],v(6,13),870)+labbro_f([(544,647),(572,647),(597,645),(607,648),(617,645),(640,645),(666,643)],v(5,9),875)+brush([(532,640),(548,649),(576,655),(604,657),(634,654),(664,645),(680,634)],7.4,.14,.14)+brush([(530,630),(526,642),(533,654)],4.4,.2,.4)+brush([(682,625),(687,637),(681,650)],4.4,.2,.4)
    if F==1:s=labbro_f([(550,663),(578,664),(606,664),(638,660),(666,660)],v(6,12),870)+labbro_f([(546,657),(574,650),(598,648),(608,651),(620,647),(644,647),(670,655)],v(5,9),875)+brush([(536,667),(550,659),(578,656),(606,657),(638,653),(668,656),(684,667)],7.4,.14,.14)
    if F==2:
        BU=[(526,642),(556,636),(604,640),(650,634),(682,638),(672,660),(642,672),(604,675),(566,673),(538,662)];s=dentatura(BU,[526,545,564,584,606,628,648,667,684],lambda q:(656+(q-604)*-.02,657+(q-604)*-.02),620,690,((1,2),),11)
        s+=g.labbro([(524,652),(552,672),(604,682),(652,672),(684,648)],v(6,10),870)+g.labbro([(518,640),(552,630),(592,632),(606,635),(620,631),(656,627),(690,634)],v(6,7),875)+brush([(512,628),(507,642),(515,656)],4.8,.2,.4)+brush([(697,622),(703,636),(696,650)],4.8,.2,.4)
    if F==3:
        BU=[(520,672),(540,642),(576,628),(606,630),(638,624),(672,630),(700,656),(690,694),(652,708),(606,712),(562,712),(530,700)];s=dentatura(BU,[522,543,565,588,611,634,657,679,700],lambda q:(662-abs(q-608)*.03,674+abs(q-608)*.02),606,732,((1,5),),12)
        s+=g.labbro([(516,694),(546,714),(604,722),(660,716),(700,690)],v(7,11),870)+g.labbro([(512,676),(538,640),(574,625),(598,624),(608,628),(618,622),(646,618),(680,628),(708,658)],v(7,8),875)+brush([(504,664),(499,686),(508,706)],4.8,.2,.4)+brush([(716,644),(724,666),(716,692)],4.8,.2,.4)
    vista();return s
# ═══ LA POLVERE CHE SALTA: a ogni passo un po' di piu'. (angolo, quanto esce dalla testa, larghezza, piega)
LEM=((),((140,58,120,.12),(164,54,118,.10),(40,54,120,-.12),(16,50,116,-.10),(118,46,104,.06),(64,44,104,-.08)),
 ((-128,62,166,-.10),(-52,54,160,.10),(150,66,160,.12),(-162,74,172,.06),(26,52,156,-.08),(-14,58,160,.10),(-90,60,168,-.05)),
 ((-126,92,168,-.12),(-50,80,170,.12),(150,96,164,.12),(28,74,164,-.08),(-162,104,176,.06),(-12,84,168,.10),(-88,88,172,-.05),(126,92,156,.10),(60,64,150,-.14)))
SAS=({},{1:((.10,40,9),)},{3:((.20,40,10),(-.35,66,7)),0:((-.1,44,8),)},{4:((.25,40,12),(-.30,74,9)),2:((.05,44,10),),0:((-.2,46,9),)})
def raggio(a):
    p=np.array(cr(TE,True,6));x,y=p[:,0]-604,(p[:,1]-486)/.97;q=(np.arctan2(y,x)-math.radians(a)+math.pi)%(2*math.pi)-math.pi;i=np.argmin(np.abs(q));return float(math.hypot(x[i],y[i]))
def lembo_f(i):viso_v();s=g.lembo(i);vista();return s
# ═══ SOLO ALL'INIZIO: la polvere fino al mento, e quella che le e' rimasta in testa
def manto(P,giu,seme,sfuma=True,amp=22):
    xs,ys=zip(*cr(P,False,6));m=masc(cr(P,False,6)+giu);z=np.clip(YY-np.interp(XX,xs,ys).astype(np.float32),0,90);H=amp*(1-np.exp(-z/9))-z*.05+rm_(12,seme)*3.4+grana_(seme+1,1.1);return xs,ys,m,z,H
def coperta():   # il lembo piegato sotto il mento, come un lenzuolo
    P=[(414,1008),(438,988),(466,966),(494,950),(522,944),(556,951),(596,957),(640,954),(676,944),(708,942),(736,956),(766,978),(792,1008)];xs,ys,m,z,H=manto(P,[(792,1040),(414,1040)],940);H+=9*np.exp(-((z-13)/9)**2)-8*np.exp(-((z-30)/6)**2)+4*np.sin(XX*.05+rm_(30,947)*3)*np.exp(-((z-34)/16)**2)
    C=luci(H,fondi(SASSO,GHIACCIO,np.clip(.42+.3*rm_(40,935),0,1)),base=.35,forza=.64,cavo=.045,seme=944);C=C*(1-(.34*np.exp(-((z-31)/6)**2))[...,None]);s=nero(np.clip(sfoca(np.roll(m,-9,0),7)*.62,0,1)*sm(420,470,XX)*sm(785,735,XX),'#0c0514')+immagine(C,m*sm(74,52,z)*np.clip((XX-416)/26,0,1)*np.clip((790-XX)/26,0,1))+brush(P[1:-1],6,.25,.25,INK,.94);R=random.Random(16);f=lambda x:float(np.interp(x,xs,ys))
    for a,b in((446,536),(552,640),(654,762)):s+=brush([(x,f(x)+27+3*math.sin(x*.09)) for x in np.linspace(a,b,7)],4.6,.4,.5,INK,.88)
    for j in range(24):x=446+j*14+R.uniform(-4,4);y=f(x)+R.uniform(30,34);s+=brush([(x,y),(x+R.uniform(-3,3),y+7),(x+R.uniform(-4,4),y+R.uniform(11,19))],3,.05,.8,INK,.8)
    for x,y,a in((470,1000,8),(742,1000,10),(640,1006,6)):s+=sf(x+3,y+5,a*1.4,a*.6,'#0c0818',.7,0)+shape([(x-a,y),(x-a*.6,y-a*.8),(x+a*.2,y-a),(x+a,y-a*.3),(x+a*.8,y+a*.4),(x-a*.5,y+a*.4)],'#8f9cb8',f'stroke="{INK}" stroke-width="3.500"')+brush([(x-a*.5,y-a*.5),(x+a*.2,y-a*.7)],2.4,.2,.4,'#eef0ff',.9)
    return s
CRO=(([(414,318),(432,266),(468,238),(494,262),(486,300),(450,336)],(-.5,.1)),([(752,300),(764,262),(790,268),(818,312),(812,352),(778,340)],(.7,.3)),([(462,256),(474,200),(528,170),(600,180),(626,216),(604,262),(566,270),(520,288)],(-.25,-.35)),([(604,236),(626,186),(690,164),(752,198),(768,250),(726,290),(684,276),(646,284)],(.45,-.05)),([(548,186),(562,138),(618,116),(668,136),(660,180),(612,200),(574,208)],(-.1,-.5)))
def crosta():   # le lastre di polvere dura che ha rotto venendo su
    viso_v();s='';X,Y=g.XX,g.YY;R=random.Random(43)
    for n,(P,(px,py)) in enumerate(CRO):
        Q_=[]
        for a,b in zip(P,P[1:]+P[:1]):
            l=math.dist(a,b);h=max(2,int(l/13))
            for q in range(h):u=q/h;e=R.uniform(-3.4,3.4)*(q>0);Q_.append((a[0]+(b[0]-a[0])*u-(b[1]-a[1])/l*e,a[1]+(b[1]-a[1])*u+(b[0]-a[0])/l*e))
        cx,cy=sum(q[0] for q in P)/len(P),sum(q[1] for q in P)/len(P);base=[(x+2,y+17) for x,y in Q_];mb=np.maximum(masc(base,1),masc([(x+1,y+8) for x,y in Q_],1));m=masc(Q_,1)
        s+=posa(luci(rm_(5,1110+n)*2+grana_(1115+n,1.2)+3*np.sin(Y*.55+rm_(20,1112+n)*3),fondi(SASSO,('#6a6484','#34304c','#120e20'),np.clip(.55+.3*rm_(14,1113+n),0,1)),base=.20,forza=.52,cavo=.05,seme=1114+n),mb,6.6,1116+n,(5,12,9,.70))
        H=gonfia(m,9,60)+(X-cx)*px*.30+(Y-cy)*py*.30+rm_(26,1120+n)*4+rm_(9,1121+n)*2+grana_(1122+n,1.1);s+=posa(luci(H,fondi(SASSO,GHIACCIO,np.clip(.45+.35*rm_(30,1124+n),0,1)),base=.36,forza=.64,cavo=.045,seme=1125+n,viola=.22)*(1-(.20*sm(640,820,X))[...,None]),m,3.6,1126+n,None);k_=''
        x,y=cx+R.uniform(-14,4),cy-24;
        for _ in range(2 if n>1 else 1):   # una crepa che non l'ha ancora spezzata
            q=[(x,y)];
            for _ in range(3):x+=R.uniform(-12,16);y+=R.uniform(9,17);q.append((x,y))
            k_+=brush([q[0],((q[0][0]*.4+q[1][0]*.6),(q[0][1]*.4+q[1][1]*.6)),q[1],((q[1][0]*.4+q[2][0]*.6),(q[1][1]*.4+q[2][1]*.6)),*q[2:]],4.6,.1,.6,INK,.92)
            x,y=cx+R.uniform(20,40),cy-R.uniform(10,26)
        for _ in range(12):a=(cx+R.uniform(-60,60),cy+R.uniform(-40,40));k_+=brush([a,(a[0]+1.6,a[1]+1)],R.uniform(2.4,4.4),.3,.3,INK,.8)
        for a,b in zip(Q_,Q_[1:]):   # tratti sul bordo in ombra
            if (a[0]+b[0])/2>cx and R.random()<.75:l=R.uniform(10,26);k_+=brush([a,(a[0]-l*.5,a[1]+R.uniform(-2,4)),(a[0]-l,a[1]+R.uniform(0,7))],3.4,.03,.9,INK,.88)
        s+=clip(Q_,k_)
    for x,y,a in((446,372,9),(430,400,5),(642,318,8),(664,336,5),(792,378,7),(548,312,6)):s+=shape([(x-a,y),(x-a*.5,y-a*.8),(x+a*.4,y-a*.9),(x+a,y),(x+a*.5,y+a*.7),(x-a*.5,y+a*.7)],'#a9b6cc',f'stroke="{INK}" stroke-width="3"')
    vista();return s
def labbro_f(P,W,q):   # chiuse e piccole: poche grinze, senno' sembrano denti
    b=g.brush;g.brush=lambda *a,**r:'';s=g.labbro(P,W,q);g.brush=b;C_=cr(P,False);v=1 if q==870 else -1
    for u in(.22,.40,.60,.79):a=at(C_,u);w=W(u)*.5;s+=brush([(a[0],a[1]-v*w*.9),(a[0]+2,a[1]-v*w*.3)],3,.06,.8,INK,.7)
    return s
FO=((),(([(584,966),(540,928),(502,916),(460,934)],50,1),([(630,966),(668,922),(712,906),(756,924)],54,-1)),(([(576,968),(520,908),(456,890),(394,910),(350,964)],86,1),([(640,968),(692,894),(758,860),(824,866),(876,908)],94,-1)),(([(570,968),(508,904),(434,888),(366,916),(316,980)],106,1),([(646,968),(704,884),(780,842),(854,850),(916,900)],114,-1)))
INI={n:getattr(g,n) for n in('PE','BRI','FG','SCR','ACC','ORME')}
def prepara(f):
    global F,_f,_b
    F=f;_f=_b=None;g._f=None;vista();g.PE=tuple((a,max(130,raggio(a)+e),w,v) for a,e,w,v in LEM[f]);g.BRI=SAS[f];g.FG=FO[f];g.SCR,g.ACC=SCRITTE[f];g.ORME=ORME_[:f]
def nudo(q):return lambda:(vista(),q())[1]
def parti(f):
    fa=[testa_f,segni_f,occhi_f,bocca_f];L=[lambda i=i:lembo_f(i) for i in range(len(LEM[f]))];fo=[nudo(lambda i=i:g.foglia(i)) for i in range(len(FO[f]))]
    return L+[nudo(g.gamba),nudo(g.dietro),nudo(g.polvere)]+fa+([crosta] if not f else [])+fo+[nudo(g.cumulo) if f else coperta,nudo(g.piatto),nudo(g.targa)]
def fai(q):
    f,k=q;prepara(f);import pezzi;pezzi.nid[0]=9100000+(f+1)*100000+k*3000;random.seed(6900+k);g.Q.seed(6950+k);return parti(f)[k]()
if __name__=='__main__':
    from multiprocessing import Pool
    ff=list(map(int,sys.argv[1:] or '0123'));L=[(f,k) for f in ff for k in range(len(parti(f)))]
    with Pool(4) as p:o=p.map(fai,L,chunksize=1)
    for f in ff:salva(f'strati/polverella-{f}.svg',1200,1200,''.join(s for (h,_),s in zip(L,o) if h==f))
