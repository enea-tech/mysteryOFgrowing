# le quattro fasi prima del Girasasso: per seguire il Sole la testa gira, sempre dalla stessa parte. 0: nel guscio, dritta. 1: si inclina. 2: e' di traverso. 3: e' a testa in giu'. Nel fiore ha fatto il giro intero.
# Nelle pupille ha il Sole, e la Luna glielo copre un pezzo alla volta. Nel cassetto, a ogni giro, c'e' piu' polvere. python3 girasasso_fasi.py [0 1 2 3] -> strati/girasasso-N.svg
import sys
import girasasso as g
from girasasso import *
F=0
CEN=((600,722),(606,576),(600,512),(602,404));KAP=(.60,.70,.78,.88);GIR=(0,30,105,191)   # dove sta la faccia, quanto e' grande, di quanto e' girata
luna_pezzi.LET['L']=[[(.05,0),(0,1),(.85,.98)]];luna_pezzi.LET['V']=[[(0,0),(.48,1),(.95,0)]];luna_pezzi.LET["'"]=[[(.16,-.10),(.10,.04),(.02,.16)]]
SCRITTE=('UN GIRO SOLO','ANCORA UNO',"L'ULTIMO",'STAVOLTA BASTA')
# ═══ LA VISTA: i pezzi del fiore sono scritti nelle loro coordinate; qui si spostano, si rimpiccioliscono e si girano, ma la luce resta quella del foglio
ORI={n:getattr(g,n) for n in('XX','YY','XD','YD','EF','LU','masc','brush','shape','clip','tubo_h','lin','solco','bozza','gonfia','posa','parole')}
def vista(c=None,C=None,k=1.,gr=0):
    for n,v in ORI.items():setattr(g,n,v)
    if c is None:return lambda p:p
    a=math.radians(gr);co,si=math.cos(a),math.sin(a);O=ORI;sp=k**.35
    def T(p):x,y=p[0]-c[0],p[1]-c[1];return C[0]+k*(x*co-y*si),C[1]+k*(x*si+y*co)
    TT=lambda P:[T(p) for p in P];dx,dy=XX-C[0],YY-C[1];g.XX,g.YY=(dx*co+dy*si)/k+c[0],(-dx*si+dy*co)/k+c[1];g.XD,g.YD=g.XX-g.CX0,g.YY-g.CY0;g.EF=np.hypot((g.XX-601)/156,(g.YY-376)/np.where(g.YY<376,190,GIU_[F]))
    g.LU=(LU[0]*co+LU[1]*si,-LU[0]*si+LU[1]*co,LU[2])
    g.masc=lambda P,z=3:O['masc'](TT(P),z);g.brush=lambda P,w,*q,**r:O['brush'](TT(P),w*sp,*q,**r);g.shape=lambda P,*q,**r:O['shape'](TT(P),*q,**r);g.clip=lambda D,s:O['clip'](TT(D),s)
    g.tubo_h=lambda P,W,sch=1.,n=14:O['tubo_h'](TT(P),lambda t:W(t)*k,sch,n)
    def lin_(P,pad,n=14,liscia=True):s,d,t,z=O['lin'](TT(P),pad*k,n,liscia);return s,d/k,t,z
    g.lin=lin_;g.solco=lambda H,P,w,h,*q,**r:O['solco'](H,TT(P),w*k,h,*q,**r);g.bozza=lambda H,x,y,rx,ry,h,rot=0,e=2.:O['bozza'](H,*T((x,y)),rx*k,ry*k,h,rot+gr,e);g.gonfia=lambda m,a,*q:O['gonfia'](m,a*k,*q)
    g.posa=lambda C_,m,w=9,seme=1,omb=(8,14,10,.6):O['posa'](C_,m,w*sp,seme,omb);g.parole=lambda t,x,y,h,l,w:O['parole'](t,*T((x,y)),h*k,l*k,w*k);return T
GIU_=(212,212,212,203)   # quanto scende il mento
def viso_v():return vista((601,376),CEN[F],KAP[F],GIR[F])
# ═══ QUELLO CHE CAMBIA
P_=g.PIEG;NASO=[([(566,452),(538,474),(523,504),(530,538)],7),([(640,446),(667,466),(684,500),(676,538)],7)]
RUGHE=(NASO+list(P_[2:3])+list(P_[4:5])+list(P_[6:9])+list(P_[10:17]),NASO+list(P_[2:17]),NASO+list(P_[2:17]),
 NASO+list(P_[2:6])+[([(494,280),(520,272),(548,276)],4.6),([(656,268),(690,264),(712,276)],4.6),([(508,240),(550,226),(590,232)],3.6)]+list(P_[12:17])+[([(494,470),(512,498),(514,524)],4.6),([(716,462),(700,494),(698,522)],4.6)])
CREPE=(g.SPACCO[1:2],g.SPACCO[:2],g.SPACCO[:2]+(([(700,440),(690,462),(704,478),(694,500)],4.2),),g.SPACCO[2:]+(([(700,440),(690,462),(704,478),(694,500)],4.4),([(556,196),(566,214),(552,232),(562,250)],4.4)))
COLLI=(None,([(612,620),(607,680),(594,744),(602,806),(600,872)],[150,150,112,100,116,146],10.),([(596,560),(598,628),(588,700),(608,762),(602,812),(600,872)],[150,150,116,98,100,124,156],21.),([(604,520),(606,600),(590,668),(612,734),(602,800),(600,872)],[176,166,120,96,94,122,172],36.))
FOGLIE=(None,([([(604,806),(556,764),(500,742),(444,752)],62,1),([(606,800),(654,748),(706,728),(764,744)],66,-1)]),([([(600,786),(538,724),(462,722),(396,770),(364,844)],98,1),([(614,796),(678,738),(738,748),(786,814)],82,-1)]),([([(600,790),(528,740),(448,744),(378,802),(338,898)],114,1),([(616,800),(684,746),(748,760),(794,830)],88,-1)]))
VERDE=('#bccd9c','#5c7a5c','#1a2a2c');ACERBO=('#e8dc90','#a08c3c','#2c241e')
INIZIO={n:getattr(g,n) for n in('GHI','MANCA','POL','GIU','DENTI','SEMI_','RD','ELL','CUR','LUN','LAR','TINTA','COL','CW','GIRI','FO2')}
def prepara(f):
    global F
    global _t,_s
    F=f;vista();g.__dict__.update(INIZIO);g._f=g._c=_t=_s=None;g.PIEG=RUGHE[f];g.SPACCO=CREPE[f];g.ANG=(-.93,.42,-.62,.74)[f];g.KH=KAP[f];g.SCR=SCRITTE[f];g.LARGO=(322,284,232,378)[f];g.VT=((.2,.4),(.34,.52),(.26,.42),(.24,.42))[f];g.TMIN=(.25,.42,.29,.25)[f]
    if f:g.COL,W,g.GIRI=COLLI[f];g.CW=lambda t:float(np.interp(t,np.linspace(0,1,len(W)),W));g.FO2=FOGLIE[f]
    g.CX0,g.CY0=601.,384.;g.ROTTI=();g.CREPATI=();g.FINE=12
    if f==1:g.ELL=1.16;g.LUN=((234,250),(0,1));g.LAR=((66,76),(1,2));g.CUR=.12;g.TINTA=[VERDE,VERDE]
    if f==2:g.ELL=1.15;g.LUN=((262,292),(226,250));g.LAR=((88,104),(58,72));g.CUR=.24;g.TINTA=[VERDE,ACERBO]
    if f==3:g.ELL=1.02;g.RD=214.;g.LUN=((288,314),(258,282));g.LAR=((74,90),(58,72));g.CUR=.52;g.TINTA=[g.OCRA,g.OCRA];g.ROTTI=((0,6),);g.CREPATI=()
    if f==0:g.GHI=[(414,852),(434,836),(462,828),(488,832),(520,842),(560,846),(600,848),(640,845),(680,840),(714,830),(742,826),(768,838),(788,852),(760,880),(600,890),(440,880)]
    if f==1:g.GHI=[(414,852),(436,838),(470,836),(510,840),(548,836),(576,842),(606,846),(640,840),(664,832),(700,838),(736,834),(768,838),(788,852),(760,880),(600,890),(440,880)]
# ═══ LA TESTA, tutt'una col collo
_t=None
def forma_f():
    global _t
    if _t is not None:return _t
    if F:vista();Hn,mn,T,S=g.collo()
    else:mn=np.zeros((N,N),np.float32);T=S=mn
    viso_v();k=KAP[F];X,Y,E=g.XX,g.YY,g.EF;an=np.arctan2((Y-384)/1.18,X-601)
    if F<3:orlo=1.075+.012*np.sin(an*7+1)+.009*np.sin(an*13+F);e=E/orlo;md=np.clip((orlo-E)*168*k+.5,0,1)
    else:orlo=1+.012*np.sin(an*23)+.010*np.sin(an*41+1);e=np.hypot(X-601,(Y-377)/1.03)/214/orlo;md=np.clip((1-e)*214*k+.5,0,1)
    Hd=np.where(e<1,88*k*np.sqrt(np.clip(1-e*e*.94,0,1)),-1e3).astype(np.float32);m=np.maximum(md,mn);H=Hd;tw=0*T
    if F:v=sm(*g.VT,T);tw=g.fase(T,S);tre=np.sqrt(np.abs(np.cos(tw/2))+1e-4);H=somma(Hd,np.where(mn>0,Hn+v*(tre*34-20)*(1-.35*np.abs(S)),-1e3),14)
    if F==3:q=sm(1.004,.988,e);H=np.maximum(Hd,-60)*q+(np.maximum(H,-60)-58*sm(1.34,1.,e))*(1-q)   # il disco sta davanti al collo
    H=np.maximum(H,-60)+(rm_(26,700)*3*k+rm_(9,701)*1.6+rm_(3.2,702)*1.1)*m;fu=mn*(sm(.90,1.04,e) if F<3 else sm(1.,1.01,e));se=np.zeros((N,N),np.float32)
    if F==3:
        se=sm(1.0,1.03,E+.022*rm_(14,703)+.012*rm_(5,704))*(1-fu);H-=12*se;H+=4.4*np.exp(-((E-.975)/.03)**2)*(1-fu)
        for x,y,a,kk,q in chicchi():w,u,z,e2=dentro_c(x,y,a,kk);H[w]+=np.where(e2<1,(np.clip(1-e2,0,1)**.62*11*kk*k if q>.12 else -14*np.clip(1-e2,0,1)**.8),0)
    Hv=np.zeros((N,N),np.float32);viso_v();g.viso(Hv);H=H+Hv*k*(1-fu);_t=(riempi(H,m),m,mn,T,S,se,tw,e,fu);return _t
_s=None
def chicchi():
    global _s
    if _s is None:
        R=random.Random(77);_s=[];b=math.radians(90-GIR[F])
        for n in range(20,420):
            r=11.4*math.sqrt(n);a=n*2.399963+.4
            if r>209:break
            x,y=601+r*math.cos(a),377+r*1.03*math.sin(a);e=math.hypot((x-601)/156,(y-376)/(190 if y<376 else GIU_[F]))+.03*math.sin(a*7);q=(a-b+math.pi)%(2*math.pi)-math.pi
            if e<1.03:continue
            _s.append((x,y,a,min(1.,.62+.9*(e-1.0)),R.random()))
    return _s
def dentro_c(x,y,a,kk):
    T=viso_v();X,Y=T((x,y));z=int(18*kk*KAP[F])+3;w=np.s_[int(Y)-z:int(Y)+z,int(X)-z:int(X)+z];dx,dy=g.XX[w]-x,g.YY[w]-y;u,v=(dx*math.cos(a)+dy*math.sin(a))/(13.6*kk),(-dx*math.sin(a)+dy*math.cos(a))/(8.6*kk);return w,u,v,u*u+v*v+.25*u*v*v
def testa_f():
    H,m,mn,T,S,se,tw,e,fu=forma_f();viso_v();X,Y=g.XX,g.YY;oc=sum(np.exp(-((X-x)/66)**2-((Y-y-8)/40)**2) for x,y in g.OC2)
    p=fondi(SASSO,OLIVA,np.clip(.34+.42*rm_(54*KAP[F],705)+.22*sm(380,520,Y)+.2*sm(700,560,X),0,1))
    p=fondi(p,CARNE,np.clip(.70*np.exp(-((X-608)/46)**2-((Y-440)/32)**2)+.50*oc+.45*np.exp(-((X-604)/90)**2-((Y-512)/30)**2)+.35*np.exp(-((X-600)/90)**2-((Y-240)/30)**2),0,.70))
    if F==3:
        p=fondi(p,('#94786a','#463038','#120a14'),np.clip(se*.95,0,1));Sm=np.zeros((N,N),np.float32);Cr=Sm.copy()
        for x,y,a,kk,q in chicchi():w,u,z,e2=dentro_c(x,y,a,kk);Sm[w]=np.maximum(Sm[w],np.clip((1-e2)*6,0,1));Cr[w]=np.maximum(Cr[w],np.clip((1-e2)*3,0,1)*(np.exp(-((np.abs(z)-.46)/.15)**2)+.55*np.exp(-(z/.10)**2)) if q>.12 else 0)
        p=fondi(p,g.SEME_,Sm);p=fondi(p,('#f0dcb0','#a8885c','#3a2424'),Cr*.8)
    C=luci(H,p,base=.32,forza=.67,cavo=.036,seme=706,viola=.26,bagno=.10,luc=18)
    bu=.42*sum(np.exp(-(((X-x)/66)**2+((Y-y+18)/30)**2)**1.3) for x,y in g.OC2)*(1-fu)+.34*np.exp(-((X-606)/90)**2-((Y-466)/12)**2)+.30*np.exp(-((X-514)/30)**2-((Y-512)/46)**2)*(1-fu)+.32*np.exp(-((X-694)/30)**2-((Y-512)/46)**2)*(1-fu)
    if F:bu=bu+.55*sm(.24,.40,T)*mn*np.clip(1-np.sqrt(np.abs(np.cos(tw/2))+1e-4)*1.25,0,1)+.78*mn*(sm(.94,1.03,e) if F<3 else sm(.99,1.012,e))*sm(1.42,1.08,e)+.30*sm(.2,.9,S)*mn*sm(1.,1.2,e)+.62*sm(796,862,YY)
    else:bu=bu+.55*sm(800,850,YY)
    C=C*(1-np.clip(bu,0,.82)[...,None]*(1-.25*esa('#5a4ab0')));return ORI['posa'](C,m,8.4,708,(10,18,16,.62))
def segni_f():
    R=random.Random(3);T=viso_v();s=g.china_viso();k=KAP[F]
    if F==3:
        lem=[(601+156*(1.012+R.uniform(-.018,.018))*math.cos(a),376+(190 if math.sin(a)<0 else GIU_[F])*(1.012+R.uniform(-.018,.018))*math.sin(a)) for a in np.linspace(0,2*math.pi,76)]
        for i in range(0,73,3):
            s+=g.brush(lem[i:i+4],R.uniform(2.6,5),.2,.3,INK,.9)
        for x,y,a,kk,q in chicchi():
            if q>.12 and R.random()<.8:s+=g.brush([(x+13*kk*math.cos(a+z)*c,y+13*kk*math.sin(a+z)*c) for z,c in((.3,1),(1.3,.72),(math.pi-.4,1))],2.2,.2,.4,INK,.85)
    # la guancia in ombra: sempre quella che sul foglio sta a destra
    rx,ry=(168,(204,228)) if F<3 else (156,(190,203));a0=math.radians(-GIR[F])
    for i in range(17):
        a=a0+math.radians(-24+i*4.4+R.uniform(-1,1));f=lambda z:T((601+rx*z*math.cos(a),376+ry[1 if math.sin(a)>0 else 0]*z*math.sin(a)));p,q=f(.975),f(.60);l=R.uniform(12,28)*(k+.15)/math.dist(p,q);s+=brush([p,(p[0]+(q[0]-p[0])*l*.5,p[1]+(q[1]-p[1])*l*.5+3),(p[0]+(q[0]-p[0])*l,p[1]+(q[1]-p[1])*l+6)],3.6,.03,.9,INK,.92)
    if F:
        # il bordo della testa passa davanti al collo: due segni che si assottigliano, senza chiudersi
        b=math.radians(90-GIR[F]);w=.62 if F<3 else .42;r3=(168,204,228) if F<3 else (214,220,220);cy=376 if F<3 else 377;u=lambda a:T((601+r3[0]*math.cos(a),cy+r3[2 if math.sin(a)>0 else 1]*math.sin(a)))
        s+=brush([u(b-w+i*w*.10) for i in range(7)],7,.05,.8,INK,.95)+brush([u(b+w-i*w*.12) for i in range(7)],7,.05,.8,INK,.95) if F<3 else brush([u(b-w+i*w*.125) for i in range(17)],7.6,.05,.05,INK,.95);vista();s+=g.china_torsione(R,CEN[F][1]+190*k)
    return s
# ═══ GLI OCCHI: il Sole, e la Luna che ci passa davanti
IRI=(('#d8c48c','#8c7444','#2a1c12'),('#b08a58','#5c3a2c','#180c10'),('#8a5244','#43202c','#12060e'),('#643044','#2e1228','#0c0410'))
AP=((.92,.84),(1.36,1.22),(1.16,1.42),(1.66,1.58))
def occhi_f():
    s='';T=viso_v();k=KAP[F];a=math.radians(GIR[F]);dx,dy=-.78,-.62;L=(6,8,8.5,9)[F];gx,gy=(dx*math.cos(a)+dy*math.sin(a))*L,(-dx*math.sin(a)+dy*math.cos(a))*L*.8
    for i,(x,y) in enumerate(g.OC2):
        v=1 if i==0 else -1;ap=AP[F][i];giu=(.92,1.05,1.12,1.22)[F];A=[(x+v*a_,y+(b*ap if b<0 else b*giu)) for a_,b in((-49,6),(-31,-12),(-4,-19),(25,-14),(46,5),(30,19),(2,23),(-27,18))];D=cr(A,True,8);m=g.masc(D);X,Y=g.XX,g.YY;r=np.hypot((X-x)/53,(Y-y+2)/46);H=np.sqrt(np.clip(1-r*r,0,1))*42*k;ix,iy,ri=x+gx,y+gy+(1 if F else 3),22.5;d=np.hypot(X-ix,(Y-iy)*1.02);an=np.arctan2(Y-iy,X-ix)
        p=fondi(('#f4eede','#b9a9a4','#4c3448'),('#dc8a80','#90363e','#2c1020'),np.clip(sm(20,50,d)*(.35+.17*F)+.2*rm_(9,720+i),0,1));fib=.5+.5*np.sin(an*26+d*.6);p=fondi(p,IRI[F],sm(ri+1.5,ri-1.5,d)*(.8+.2*fib));C=luci(H,p,base=.42,forza=.5,cavo=0,seme=722+i)
        rs=(6.,10.5,12.,12.6)[F];C=C*(1-sm(rs+3.6,rs+1.6,d)[...,None]*.96)   # la pupilla
        ox,oy=dx*math.cos(a)+dy*math.sin(a),-dx*math.sin(a)+dy*math.cos(a)   # verso il Sole vero
        if F==0:C=C*(1-sm(11.4,9.6,d)[...,None]*.96);ds=np.hypot(X-ix-ox*3.2,Y-iy-oy*3.2);sol=sm(6.4,5.,ds);alo=np.exp(-np.clip(ds-5.4,0,99)/2.4)*.6
        else:
            z=(0,99,9.5,3.7)[F];dl=np.hypot(X-ix+ox*z,Y-iy+oy*z);sol=sm(rs+.6,rs-.8,d)*sm(rs-.6,rs+.8,dl);alo=np.exp(-np.clip(d-rs,0,99)/(3.4+1.2*np.sin(an*7+i)))*sm(rs-1,rs+1,d)*(.75,.75,.62,.55)[F]*np.clip(.55+.6*((X-ix)*ox+(Y-iy)*oy)/np.maximum(d,1),.12,1);ds=d*.36
        om=sfoca(np.roll(1-m,int(9*k),0),7*k);C=C*(1-np.clip(om*1.2,0,.75))[...,None];C=C+(1-C)*np.clip(alo,0,1)[...,None]*esa('#ff9a2c');C=C*(1-sol[...,None])+sol[...,None]*rampa(('#fffbe4','#ffd050','#f07a1c'),np.clip(1.08-ds/5.4*.62 if F else 1.25-ds/7.5,0,1))
        if F>1:C=C*(1-(sm(rs+.6,rs-.8,d)*sm(rs+.8,rs-.6,dl))[...,None])   # la Luna davanti
        s+=immagine(C,m);R=random.Random(9+i);w='';n=(5,8,12,15)[F]
        for j in range(n):q=(j+R.uniform(.05,.8))*6.283/n;w+=g.brush([(x+math.cos(q)*49,y+math.sin(q)*22*max(1,ap*.8)),(ix+math.cos(q+.2)*32,iy+math.sin(q+.2)*22),(ix+math.cos(q+.05)*(ri+4),iy+math.sin(q+.05)*(ri+1))],2.4,.02,.8,'#a02434',.85)
        s+=g.clip(D,w+g.brush([(ix+ri*math.cos(q),iy+ri*.98*math.sin(q)) for q in np.linspace(0,6.6,24)],3.6,.05,.05,INK,.9))+g.brush(A[:5],12.5 if ap<1.3 else 9.5,.10,.10)+g.brush(A[4:]+[A[0]],5.2,.15,.15)+g.brush([(q[0]+1,q[1]+5) for q in A[4:]+[A[0]]],3.4,.25,.25,'#e89a90',.85)
        e=14*(ap-1)*.7;s+=g.brush([(x-v*47,y-9),(x-v*26,y-29-e),(x,y-36-e),(x+v*28,y-31-e),(x+v*50,y-8)],4.8,.2,.25)
        if ap<1.3:
            for j in range(7):t=(j+1)/8;q=at(cr(A[:5],False),t);s+=g.brush([(q[0],q[1]-5),(q[0]+v*(t-.5)*5,q[1]-9),(q[0]+v*(t-.5)*10,q[1]-13)],2.8,.05,.9,INK,.85)
    return s
# ═══ LE BOCCHE
def bocca_f():
    viso_v()
    if F==0:   # chiusa, sicura
        return g.labbro([(550,515),(578,522),(606,524),(636,521),(662,512)],lambda t:4+13*math.sin(math.pi*t)**.8,740)+g.labbro([(546,511),(574,503),(597,500),(608,504),(621,500),(644,503),(666,509)],lambda t:4+8*math.sin(math.pi*t)**.7,745)+g.brush([(540,513),(572,510),(606,513),(640,510),(672,511)],7,.12,.12)
    if F==1:   # ci prende gusto
        return g.labbro([(544,512),(572,524),(606,527),(640,518),(676,490)],lambda t:4+13*math.sin(math.pi*t)**.8,740)+g.labbro([(540,508),(568,503),(596,501),(608,505),(622,500),(650,494),(680,484)],lambda t:4+8*math.sin(math.pi*t)**.7,745)+g.brush([(534,508),(570,513),(606,515),(642,506),(686,480)],7,.12,.12)+g.brush([(688,468),(694,482),(686,496)],5,.2,.3)
    if F==2:g.MANCA=(4,);return g.bocca()
    # digrigna quelli che restano
    BU=[(538,502),(564,489),(606,486),(650,490),(674,503),(680,520),(664,538),(606,546),(554,539),(534,521)];D=cr(BU,True,8);m=g.masc(D);s=immagine(rampa(('#5a1c28','#240a16','#0c0308'),np.clip(.45+.12*rm_(12,731),0,1)),m);t='';R=random.Random(5);X=[540,559,580,606,631,653,674]
    for su in(0,1):
        for i in range(6):
            if (su,i) in((1,1),(1,4),(0,3)):continue
            a,b=X[i]+.6,X[i+1]-.6;q=(a+b)/2;c=515+(q-606)*.03+R.uniform(-1.4,1.4);y0,y1=(478,c) if su else (556,c+1);z=1 if su else -1;mt=g.masc(cr([(a,y0),(b,y0),(b+.5,(y0+y1)/2),(b-1.5,y1-2*z),(q+R.uniform(-3,3),y1+1.2*z),(a+1.5,y1-2*z),(a-.5,(y0+y1)/2)],True,5));t+=g.posa(luci(g.gonfia(mt,11,80)+rm_(4,732+i)*.6,fondi(('#f0e4c4','#a89670','#42302c'),('#b89058','#684628','#2a1414'),np.clip(.35+.3*rm_(12,733+i+su*7),0,1)),base=.38,forza=.58,seme=734+i,cavo=.03,bagno=.3,luc=26),mt,3.8,735+i,(1,3,3,.5))+g.brush([(q+R.uniform(-4,4),y0+14*z),(q+R.uniform(-4,4),y0+24*z)],2,.1,.7,INK,.6)
    s+=g.clip(D,t+nero(np.clip(sfoca(1-m,5)*1.5-.35,0,.8)*m,'#14060c'))
    return s+g.labbro([(532,518),(554,540),(606,550),(664,541),(684,518)],lambda t:5+9*math.sin(math.pi*t)**.8,740)+g.labbro([(530,514),(560,486),(596,480),(608,484),(622,480),(654,486),(688,514)],lambda t:5+7*math.sin(math.pi*t)**.7,745)
# ═══ IL GUSCIO: un seme di girasole di pietra, spaccato davanti
CREMA=('#f4ead0','#ac957c','#352430');NERO=('#5a4e66','#231a2e','#0a0610')
GU=[(606,506),(640,542),(690,606),(728,676),(746,744),(738,812),(708,866),(600,888),(494,866),(462,812),(454,744),(474,676),(516,602),(570,540)]
def scheggiato(P,seme):   # un orlo rotto: scaglie larghe e strette, mai uguali
    R=random.Random(seme);C_=cr(P,True,10);n=len(C_);o=[];i=0;v=1
    while i<n-2:
        a,b=C_[i],C_[(i+1)%n];l=math.hypot(b[0]-a[0],b[1]-a[1]) or 1;q=R.uniform(1,7)*v;o.append((a[0]-(b[1]-a[1])/l*q,a[1]+(b[0]-a[0])/l*q));i+=R.choice((1,2,2,3,5,7));v=-v if R.random()<.7 else v
    return [(p[0]+(q[0]-p[0])*k/4+R.uniform(-.7,.7),p[1]+(q[1]-p[1])*k/4+R.uniform(-.7,.7)) for p,q in zip(o,o[1:]+o[:1]) for k in range(4)]
AP_=scheggiato([(604,576),(634,612),(662,656),(684,704),(694,754),(692,806),(680,850),(668,900),(534,900),(524,850),(511,806),(507,754),(516,704),(540,652),(572,610)],23)
def fondale():return immagine(rampa(('#3a2838','#160c18','#050208'),np.clip(.30+.2*rm_(20,1000),0,1)),masc(cr(GU,True,8)))
def strisce(P,x0,x1,n,seme):   # righe che corrono lungo il seme: x0,x1 = i due orli, riga per riga
    c,h=(x0+x1)/2,np.maximum((x1-x0)/2,4);u=np.clip((XX-c)/h,-.999,.999);b=np.cos(np.arcsin(u)*n+rm_(46,seme)*.45+rm_(9,seme+1)*.10);return u,b
def orli(m):
    a=m>.5;v=a.any(1);x0=np.where(v,a.argmax(1),600).astype(np.float32);x1=np.where(v,N-a[:,::-1].argmax(1),600).astype(np.float32);k=np.exp(-np.linspace(-2,2,31)**2);k/=k.sum();f=lambda q:np.convolve(np.pad(q,15,mode='edge'),k,'valid')[:,None];return f(x0),f(x1)
def guscio():
    s='';mp=masc(cr(GU,True,8));mo=masc(AP_);b=sfoca(1-mo,9);buco=mo*sm(.19,.13,b+.04*rm_(9,1001));m=mp*(1-buco);u,st=strisce(GU,*orli(mp),6.6,1002);k=sm(-.12,.22,st);dentro_=mo*(1-buco)
    H=gonfia(mp,100,1600)+2.6*np.clip(st*2,-1,1)+rm_(16,1004)*2+rm_(5,1005)*1.5+rm_(2.4,1006)*.8-30*sm(.52,.14,b)*mo;Z=((520,650,7),(700,690,6),(478,770,7),(716,800,8),(560,566,5))
    for x,y,a in Z:q=np.hypot((XX-x)/a,(YY-y)/(a*.8));H+=-a*.8*np.clip(1-q**2.4,0,1)+a*.34*np.exp(-((q-1.14)/.2)**2)
    p=fondi(fondi(CREMA,SASSO,np.clip(.18+.3*rm_(30,1007),0,1)),NERO,k*.94);p=fondi(p,OSSO_,np.clip(dentro_*1.2,0,1));C=luci(H,p,base=.32,forza=.66,cavo=.034,seme=1008,viola=.26,bagno=.12+.14*k,luc=18);C=C*(1-(.55*sm(806,862,YY)+.26*sm(660,740,XX))[...,None]);s+=posa(C,m,8.4,1009,(9,14,10,.72));R=random.Random(1010)
    
    s+=''.join(brush(AP_[i:i+R.randint(14,26)],R.uniform(3,5),.15,.15,INK,.95) for i in range(0,len(AP_)-4,11) if max(y for _,y in AP_[i:i+14])<892)
    for q,w in(([(603,590),(597,570),(608,552),(601,534),(606,514)],5.4),([(692,752),(708,744),(714,760),(730,752)],4),([(512,694),(498,688),(494,702),(480,698)],4),([(690,694),(704,680),(702,664)],3.4),([(506,756),(494,766),(484,760)],3.4)):
        for i in range(len(q)-1):s+=brush([q[i],q[i+1]],w*(1-.45*i/len(q)),.1,.1)
    for x,y,a in Z:s+=brush([(x+a*math.cos(t),y+a*.8*math.sin(t)) for t in np.linspace(-3.3,.25,9)],3,.3,.3)
    for i in range(26):   # l'ombra sul fianco destro
        y=640+i*8.4;x=float(np.interp(y,[606,676,744,812,866],[690,728,746,738,708]));l=R.uniform(10,30);s+=brush([(x-2,y),(x-l*.5,y+5),(x-l,y+8)],3.6,.03,.9,INK,.92)
    for i in range(40):   # fibre
        t=R.uniform(-.85,.85);y=R.uniform(560,820);y2=y+R.uniform(16,46);w=lambda yy:float(np.interp(yy,[506,542,606,676,744,812,866],[2,34,86,126,145,138,106]));x,x2=600+t*w(y),600+t*w(y2)
        if abs(x-600)>w(y)*.0+ (92 if y>640 else 40):s+=brush([(x,y),((x+x2)/2+R.uniform(-1,1),(y+y2)/2),(x2,y2)],2.2,.2,.6,INK,.6)
    return s
MEZZI=(([(572,882),(512,872),(456,842),(420,798),(400,748),(394,700),(420,722),(452,752),(498,778),(544,812),(584,872)],[(404,716),(430,746),(462,770),(504,794),(540,824),(566,868),(528,858),(478,828),(438,790),(414,752)]),
 ([(628,880),(688,872),(738,846),(772,808),(790,770),(788,744),(768,752),(752,740),(738,762),(700,784),(660,816),(622,872)],[(780,762),(762,766),(748,758),(736,776),(702,798),(668,824),(640,866),(676,858),(722,832),(756,800)]))
def mezzi_gusci():   # i due pezzi, aperti e piantati nel pietrisco
    s=''
    for j,(P,I) in enumerate(MEZZI):
        m=masc(cr(P,True,5));q=masc(cr(I,True,5))*m;v=1 if j==0 else -1;t=np.arctan2(YY-700,(XX-600)*-v);r=np.hypot(XX-600,YY-700);st=np.cos(r*.16+rm_(30,1020+j)*.5+t*2.4);k=sm(-.12,.22,st);b=sfoca(q,5)
        H=gonfia(m,34,300)+2*np.clip(st*2,-1,1)*(1-q)+rm_(12,1022+j)*1.8+rm_(4,1024+j)*1.1-22*sm(.45,.95,b);p=fondi(fondi(CREMA,SASSO,np.clip(.18+.3*rm_(30,1026+j),0,1)),NERO,k*.94*(1-q));p=fondi(p,('#d8bfa0','#7c5c54','#22141f'),q);C=luci(H,p,base=.33,forza=.64,cavo=.04,seme=1028+j,viola=.24,bagno=.14*(1-q),luc=18);C=C*(1-(.45*sm(.4,1.,b)*q+.5*sm(826,868,YY))[...,None]);s+=posa(C,m,7.4,1030+j,(8,12,9,.6))+brush(cr(I,True,5),3,.05,.05,INK,.8);R=random.Random(1032+j)
        for i in range(12):g_=(i+.5)/12;a=at(I[:6],g_);b_=at(I[5:]+I[:1],1-g_);l=R.uniform(.3,.7);s+=brush([a,((a[0]+b_[0]*l+a[0]*(1-l))/2,(a[1]+b_[1]*l+a[1]*(1-l))/2+2),(a[0]+(b_[0]-a[0])*l,a[1]+(b_[1]-a[1])*l)],2.8,.05,.9,INK,.8)
    return s
# ═══ IL CASSETTO, sempre piu' aperto e piu' pieno
CAS=((997,.93),(1019,.95),(1036,.975),(1047,.99))
def fronte_f():
    vista((600,1054),(600,CAS[F][0]),CAS[F][1]);s=g.fronte();vista()
    if F==0:s=ombra(masc([(396,950),(804,950),(806,1046),(394,1046)]),3,8,6,.6)+s
    return s
def cassetto_f():
    vista()
    if F==1:g.POL=[(410,1010),(412,980),(440,968),(470,963),(530,957),(600,951),(660,955),(730,962),(780,975),(786,1010)];g.GIU=-14;g.SEMI_=((476,960,.2),(676,955,-.3));return g.vano()+(g.__dict__.update(DENTI=()) or g.denti())
    if F==2:g.POL=[(408,1016),(410,990),(440,974),(500,962),(566,952),(630,950),(690,960),(744,972),(780,988),(790,1016)];g.GIU=-6;g.DENTI=((492,956,-.5,1.),);g.SEMI_=((444,972,.2),(690,956,-.3),(724,970,.4));return g.vano()+g.denti()
    g.POL=[(392,1016),(398,990),(430,974),(480,964),(530,946),(580,940),(630,944),(676,952),(730,962),(770,978),(796,994),(800,1016)];s=g.vano();vista((690,908),(684,936),.96,-3);s+=g.piede();vista((600,980),(596,960),1.);s+=g.mucchio();vista();g.SEMI_=((448,972,.2),(556,944,-.3),(430,984,.5));return s+g.denti()
def petali_f(st,qu):viso_v();s=g.petali(st,qu);vista();return s
def foglie_f(i):   # la foglia esce da dietro il collo: tutto quello che ci finirebbe sopra si taglia li'
    vista();s=g.foglie(i);M=g.collo()[1]>.5;L=[(float(M[y].argmax()) if i==0 else float(N-M[y,::-1].argmax()),y) for y in range(int(CEN[F][1]+150),868,6) if M[y].any()];x=0 if i==0 else 1200;return ORI['clip']([(x,0),(L[0][0],0)]+L+[(L[-1][0],1200),(x,1200)],s)
def nudo(f):return lambda:(vista(),f())[1]
gruppi=lambda n,st,k=4:[lambda q=q:petali_f(st,q) for q in [tuple(range(i,min(n,i+k))) for i in range(0,n,k)]]
def parti(f):
    fa=[testa_f,segni_f,occhi_f,bocca_f];sotto=[nudo(g.manovella),nudo(g.cassa)];giu=[nudo(g.ghiaia),nudo(g.imbuto)];fo=[lambda:foglie_f(0),lambda:foglie_f(1),cassetto_f,fronte_f];d=[nudo(g.imbuto_dietro)]
    if f==0:return d+[fondale]+fa+[guscio]+sotto+giu+[fronte_f]
    if f==1:return d+[lambda:petali_f(0,(12,13)),lambda:petali_f(0,(14,0)),lambda:petali_f(0,(1,2,3))]+fa+sotto+[mezzi_gusci]+giu+fo
    return gruppi(15,0)+gruppi(13,1)+d+fa+sotto+giu+fo
def fai(q):
    f,k=q;prepara(f);import pezzi;pezzi.nid[0]=8000000+(f+1)*100000+k*3000;random.seed(4900+k);g.Q.seed(4950+k);return parti(f)[k]()
if __name__=='__main__':
    from multiprocessing import Pool
    ff=list(map(int,sys.argv[1:] or '0123'));L=[(f,k) for f in ff for k in range(len(parti(f)))]
    with Pool(4) as p:o=p.map(fai,L,chunksize=1)
    for f in ff:salva(f'strati/girasasso-{f}.svg',1200,1200,''.join(s for (h,_),s in zip(L,o) if h==f))
