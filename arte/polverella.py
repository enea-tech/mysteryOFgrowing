# La Polverella (Luna Storta): sulla Luna la polvere non se ne va mai. Lei e' rimasta ferma ad aspettare, la polvere l'ha coperta tutta e ormai la prendono per una statua.
# Qualcuno ci ha passato sopra le dita: sotto c'e' pelle viva, e un occhio che guarda. Sulla fronte, col dito, c'e' scritto LAVAMI; sul secchio, HO APPENA PULITO. python3 polverella.py -> strati/polverella.svg
import sys
from crateria import *
import luna_pezzi,muschio
nero=muschio.nero;OTTONE=muschio.OTTONE
luna_pezzi.LET.update({'L':[[(.05,0),(.05,1),(.85,.97)]],'V':[[(0,0),(.48,1),(.95,0)]],'H':[[(0,0),(0,1)],[(.95,0),(.95,1)],[(0,.5),(.95,.48)]]});LETT=luna_pezzi.LET
POLV=('#f2eff4','#b0acc0','#3e3856');VIVA=('#f8c8b4','#c27c74','#4a1a32');ROSA=('#e2a4aa','#98465c','#2e1026');VINO=('#cc7088','#782844','#240a1e');SMALTO=('#f6eeda','#bcae9c','#3e3242');BLU=('#94b4e0','#36568f','#10163a');CENERE=('#d2dccc','#728c80','#1c2c34');LEGNO=('#cda27a','#744a38','#1f1019')
# ═══ LA POLVERE: si posa su tutto quello che guarda in su
def posata(H,seme,a=.10,b=.52,q=5):   # quanta ce n'e', punto per punto
    nx,ny,nz=normali(sfoca(H,q));return np.clip(sfoca(sm(a,b,-ny+.07*rm_(9,seme)+.04*rm_(3,seme+1)),2.2),0,1)
def grana_(seme,k=1.):return (rm_(9,seme)*1.3+rm_(3.4,seme+1)*1.1+rm_(1.6,seme+2)*.6)*k
# ═══ I PETALI: larghi, stropicciati, come stoffa vecchia. (angolo, lunghezza, larghezza, quanto gira)
C0=(602.,452.)
PE=((210,298,236,-.12),(-38,306,226,.14),(172,314,220,.08),(3,312,228,-.05),(134,300,212,.12),(46,310,218,-.12))
def forma_petalo(P,w,seme,onda=9,n=34):   # contorno a onde lente, mai uguali
    C_=cr(P,False,16);R=random.Random(seme);f=[R.uniform(0,6.28) for _ in range(6)];A,B=[],[]
    for k in range(n+1):
        t=k/n;p,q=at(C_,max(0,t-.01)),at(C_,min(1,t+.01));dx,dy=q[0]-p[0],q[1]-p[1];l=math.hypot(dx,dy) or 1;nx,ny=-dy/l,dx/l;c=at(C_,t);z=w(t)/2;o=onda*min(1,t*1.6);A.append((c[0]+nx*(z+o*(math.sin(t*10+f[0])*.55+math.sin(t*33+f[1])*.45)),c[1]+ny*(z+o*(math.sin(t*10+f[0])*.55+math.sin(t*33+f[1])*.45))));B.append((c[0]-nx*(z+o*(math.sin(t*9+f[2])*.55+math.sin(t*35+f[3])*.45)),c[1]-ny*(z+o*(math.sin(t*9+f[2])*.55+math.sin(t*35+f[3])*.45))))
    e=C_[-1];d=(C_[-1][0]-C_[-5][0],C_[-1][1]-C_[-5][1]);l=math.hypot(*d) or 1;d=(d[0]/l,d[1]/l);a,b=A[-1],B[-1];cima=[]
    for k in range(1,9):   # la cima: tonda e increspata, con una tacca
        s=k/9;x,y=a[0]+(b[0]-a[0])*s,a[1]+(b[1]-a[1])*s;r=w(1)*.42*math.sin(math.pi*s)**.55+onda*(.45*math.sin(s*9+f[4])+.5*math.sin(s*21+f[5]));cima.append((x+d[0]*r,y+d[1]*r))
    return A+cima+B[::-1],C_
def petalo(P,w,seme,pal,alto=30,onda=9,lin_=6.4,buio=(.32,.06),velo=.5,vene=7,ombr=(8,14,12,.6),base=.32):
    F,C_=forma_petalo(P,w,seme,onda);m=masc(cr(F,True,4));ex=C_[-1];ey=C_[-6];l=math.hypot(ex[0]-ey[0],ex[1]-ey[1]);C2=C_+[(ex[0]+(ex[0]-ey[0])/l*k*12,ex[1]+(ex[1]-ey[1])/l*k*12) for k in range(1,9)];L1=sum(math.dist(a,b) for a,b in zip(C_,C_[1:]));sg,d,t,z=lin(C2,int(max(w(q/10) for q in range(11))*.62)+40,liscia=False);t=t*(L1+96)/L1;ww=np.interp(t,np.linspace(0,1,40),[max(6,w(g)/2) for g in np.linspace(0,1,40)]);u=np.zeros((N,N),np.float32);T=np.zeros((N,N),np.float32);u[sg]=np.clip(d/ww,0,1.4)*z;T[sg]=np.minimum(t,1.25);R=random.Random(seme);f=[R.uniform(0,6.28) for _ in range(4)]
    # pieghe a ventaglio, che si allargano verso l'orlo
    v=u+.10*np.sin(T*7+f[0])+.03*rm_(26,seme+3);H=alto*(1-.55*u*u)*np.clip(T*2.2+.35,0,1)+(6.5*np.sin(v*7.4+f[1])+3.2*np.sin(v*15+f[2]))*np.clip(.25+T,0,1)+2.2*np.sin(T*15+u*4+f[3])*np.abs(u)**2*T-8*np.exp(-(u/.07)**2)*sm(.92,.45,T)+grana_(seme+5,.45)+rm_(26,seme+4)*1.2
    H=riempi(np.where(m>.5,H,0),m);bd=np.clip(1-sfoca(m,15),0,1)*2;pz=posata(H,seme+8,.16,.62,8)*velo*np.clip(.30+1.1*bd,0,1);p=fondi(pal,VINO,np.clip(.95*sm(.78,.12,T)+.12*rm_(30,seme+6)+.14*np.sin(v*31+rm_(20,seme+9)*.6)*sm(.95,.3,T),0,1));p=fondi(p,('#e8c0b8','#b07478','#3a1a2c'),np.clip(sm(.62,1.02,np.maximum(T,np.abs(u)*.9)+.03*rm_(14,seme+7))*.75,0,.75));p=fondi(p,POLV,np.clip(pz*1.15,0,.92));H=H+pz*7
    C=luci(H,p,base=base,forza=.62,cavo=.05,seme=seme,viola=.22,bagno=.10*(1-pz),luc=16);C=C*(1-(.70*sm(*buio,T-.0)*1)[...,None]*(1-.25*esa('#5a3a90')));s=posa(C,m,lin_,seme+1,ombr)
    def pt(t,q):
        a,b=at(C_,max(0,t-.01)),at(C_,min(1,t+.01));l=math.hypot(b[0]-a[0],b[1]-a[1]) or 1;c=at(C_,t);z=w(t)/2*q;return (c[0]-(b[1]-a[1])/l*z,c[1]+(b[0]-a[0])/l*z)
    i=''
    for k in range(vene):   # nervature
        q=-.82+1.64*(k+R.uniform(.2,.8))/vene;t0,t1=.10+R.uniform(0,.12),R.uniform(.62,.98)*(1 if k%2 else .82);i+=brush([pt(t0+(t1-t0)*j/5,q*(.55+.45*j/5)+.03*math.sin(j*1.7+k)) for j in range(6)],R.uniform(2.,3.8),.12,.75,INK,.78)
    for sd in(1,-1):   # tratteggio dalla parte in ombra
        for k in range(24):
            t=.22+k*.032;a,b=pt(t,sd*.98),pt(t,sd*.9);nx,ny=a[0]-b[0],a[1]-b[1];l=math.hypot(nx,ny) or 1
            if (nx*LU[0]+ny*LU[1])/l>-.12:continue
            e=R.uniform(.12,.34);i+=brush([pt(t,sd*.985),pt(t+.012,sd*(1-e*.5)),pt(t+.03,sd*(1-e))],3.2,.03,.9,INK,.88)
    return s+clip(cr(F,True,4),i)
prof=lambda K,V,W:(lambda t:float(np.interp(t,K,V))*W)
def petalone(i):
    a,L,W,v=PE[i];a=math.radians(a);f=lambda r,g:(C0[0]+r*math.cos(a+g),C0[1]+r*math.sin(a+g)*.98);return petalo([f(96,0),f(96+(L-96)*.36,v*.2),f(96+(L-96)*.70,v*.6),f(L-22,v)],prof([0,.2,.45,.70,.88,1],[.50,.74,.95,1.,.90,.62],W),1100+i*20,ROSA,34,7.5,vene=13,base=.31)
# ═══ LA TESTA E IL GAMBO: una pelle sola
TES=[(470,300),(456,350),(448,400),(446,448),(444,500),(452,552),(466,600),(488,644),(520,682),(560,712),(604,722),(650,711),(690,680),(720,642),(742,598),(754,550),(762,500),(760,448),(756,400),(748,350),(732,300),(600,250)]
GAM=[(603,650),(607,744),(596,806),(600,884)];GW=lambda t:float(np.interp(t,[0,.2,.42,.7,1],[190,142,112,112,140]))
OC=((532,456),(672,452))
PIEG=(([(576,560),(552,582),(531,612),(528,648)],6.4,14,8),([(640,558),(664,580),(684,610),(688,646)],6.4,14,-8),([(484,482),(506,500),(538,506),(574,494)],4.8,11,6),([(628,490),(660,503),(694,499),(718,482)],4.8,11,6),([(500,508),(524,518),(552,515)],3.8,7,3),([(650,513),(680,514),(704,505)],3.8,7,3),([(584,404),(591,420),(586,438)],4.4,10,4),([(616,402),(610,420),(617,436)],4.4,10,-4),([(462,446),(472,458),(462,470)],3.8,7,0),([(744,440),(734,452),(744,465)],3.8,7,0),([(560,668),(586,676),(620,676),(646,667)],4.6,11,5),([(602,566),(601,582)],4.,7,0),([(492,560),(500,590),(518,622)],4.2,9,-5),([(720,556),(712,588),(696,620)],4.2,9,5))
# le dita passate sulla faccia: da sinistra, sopra l'occhio, giu' oltre il naso
SW=cr([(444,430),(488,440),(538,465),(592,507),(636,553),(672,602)],False,14)
DITA=((-50,.30,.88),(-17,.05,1.0),(17,.0,.95),(50,.05,.80))   # (di lato, da dove, fin dove)
def lungo(o,a,b,n=12):
    q=[]
    for k in range(n+1):t=a+(b-a)*k/n;p1,p2=at(SW,max(0,t-.02)),at(SW,min(1,t+.02));l=math.hypot(p2[0]-p1[0],p2[1]-p1[1]);c=at(SW,t);o_=o*(1+.26*t*t);q.append((c[0]-(p2[1]-p1[1])/l*o_+math.sin(t*9+o)*1.6,c[1]+(p2[0]-p1[0])/l*o_))
    return q
SCR='LAVAMI'
def lettere():
    R=random.Random(6);o=[]
    for i,c in enumerate(SCR):
        x0=524+(0,26,57,87,118,153)[i];dy=R.uniform(-2.5,2.5)
        for L in LETT[c]:o.append([(x0+x*(27 if c=='M' else 23 if c!='I' else 14)+R.uniform(-1,1),326+(((x0+x*24)-604)/104)**2*17+dy+(7 if c=='I' else 0)+y*40+R.uniform(-1,1)) for x,y in L])
    return o
LAC=[(512,482),(507,516),(500,556),(503,600),(516,640),(534,676),(545,704)]   # la strada della lacrima
_w=None
def pulito():   # dove la polvere non c'e' piu'
    global _w
    if _w is None:
        W=np.zeros((N,N),np.float32);J=rm_(5,1201)*1.6+rm_(14,1202)*1.6
        for o,a,b in DITA:
            s,d,t,z=lin(lungo(o,a,b),40,4);W[s]=np.maximum(W[s],np.clip((15.4-1.0*np.cos(t*20+o)-1.4*t-d+J[s]*.9)*.5+.5,0,1))
        for q in lettere():s,d,t,z=lin(q,20,5,len(q)>4);W[s]=np.maximum(W[s],np.clip((4.7-d+J[s]*.4)*.6+.5,0,1))
        s,d,t,z=lin(LAC,24,6);W[s]=np.maximum(W[s],np.clip((5.4+1.4*np.sin(t*17)-d+J[s]*.6)*.6+.5,0,1));_w=W
    return _w
_f=None
def forma():
    global _f
    if _f is not None:return _f
    md=masc(cr(TES,True,6));Hd=gonfia(md,112,2400);Hn,mn,T,S=tubo_h(GAM,GW,.80,20);m=np.maximum(md,mn);H=somma(np.where(md>.02,Hd,-1e3),Hn,20);H=riempi(np.maximum(H,-60),m)
    bozza(H,532,420,58,14,22,8,2.4);bozza(H,672,416,58,14,22,-8,2.4);bozza(H,601,428,22,20,8)
    for x,y in OC:bozza(H,x,y,58,36,-38,0,2.6)
    bozza(H,480,524,40,27,28,-26);bozza(H,728,520,40,27,28,26);bozza(H,502,606,28,50,-20,14);bozza(H,708,604,28,50,-20,-14)
    Hq,mq,tq,uq=tubo_h([(601,410),(595,460),(606,512),(608,556)],lambda t:34+38*min(1,t*1.3),1.);H+=np.where(mq>.01,np.clip(1-uq*uq,0,1)**1.6*(25+22*np.clip(tq*1.3,0,1))*sm(0,.26,tq)*sm(.98,.74,tq),0)
    bozza(H,608,547,29,22,34,0,2.4);bozza(H,579,552,14,13,20,0,2.4);bozza(H,638,550,14,13,20,0,2.4);bozza(H,604,616,78,36,12,3,3.);bozza(H,604,690,46,22,22,0,2.4)
    for q,w,h,l in PIEG:solco(H,q,w,h,l,.15,.25)
    for q in([(566,724),(576,770),(566,860)],[(604,744),(600,800),(606,870)],[(640,726),(630,780),(636,860)]):solco(H,q,6,15,8,.12,.1)
    _f=(H,m,mn,T,S);return _f
def testa():
    Hs,m,mn,T,S=forma();W=pulito();UP=posata(Hs,1210,.06,.50,7);capo=1-mn*sm(712,760,YY)
    D=10+15*UP+grana_(1212,.85)+rm_(26,1215)*1.2;ab=sfoca(W,4.5);cr_=6.5*np.exp(-((ab-.24)/.13)**2)*(1-W)   # la polvere spinta di lato fa un argine
    for o,a,b in DITA:x,y=lungo(o,a,b)[-1];x1,y1=lungo(o,a,b)[-2];l=math.hypot(x-x1,y-y1);bozza(D,x+(x-x1)/l*24,y+(y-y1)/l*24,20,12,13,math.degrees(math.atan2(y-y1,x-x1))+90,2.6)
    H=Hs+(D*(1-W)+cr_)*(.35+.65*capo)+W*(rm_(5,1216)*.9+rm_(2,1217)*.5)
    p=fondi(POLV,SASSO,np.clip(.24+.22*rm_(40,1218)-.55*UP+.30*sm(560,720,YY),0,1));p=fondi(p,OLIVA,np.clip(.02+.20*rm_(54,1219)+.12*sm(700,560,XX),0,.4));p=fondi(p,('#b8c4a0','#5c7060','#182428'),(1-capo)*.85)
    v=fondi(VIVA,('#e08a80','#8e3440','#320c1c'),np.clip(.75*np.exp(-((XX-608)/36)**2-((YY-548)/26)**2)+.6*np.exp(-((XX-532)/62)**2-((YY-466)/34)**2)+.25*rm_(12,1220),0,.85));v=fondi(v,('#c0a8c0','#6c5078','#261432'),np.clip(.30*rm_(18,1221)+.1,0,.45));v=fondi(v,('#b05a58','#7a2c38','#2a0a18'),np.clip(sm(392,384,YY)*sm(516,524,XX)*.95,0,1));p=fondi(p,v,W)
    C=luci(H,p,base=.325+.05*W,forza=.66,cavo=.040,seme=1222,bagno=.05+.42*W,luc=20);nx,ny,nz=normali(H);C=C+(1-C)*(np.clip((nx*.9-ny*.1-.42)/.5,0,1)*.24*(1-.8*W))[...,None]*esa('#8a5cf0')
    bu=.40*sum(np.exp(-(((XX-x)/64)**2+((YY-y+18)/28)**2)**1.3) for x,y in OC)+.34*sm(690,790,XX+rm_(20,1223)*8)*(YY<720)+.28*np.exp(-((XX-496)/32)**2-((YY-606)/50)**2)+.32*np.exp(-((XX-712)/34)**2-((YY-606)/50)**2)+.30*np.exp(-((XX-606)/70)**2-((YY-578)/10)**2)+.74*np.exp(-(np.maximum(0,YY-733+((XX-604)/84)**2*30)/40)**2)*mn*sm(722,731,YY+((XX-604)/84)**2*30)+.30*sm(.1,.9,S)*mn*sm(700,740,YY)+.5*sm(800,870,YY)
    C=C*(1-np.clip(bu,0,.80)[...,None]*(1-.25*esa('#5a4ab0')));s=posa(C,m,9,1224,(12,20,18,.65))
    og=np.clip(W-np.roll(np.roll(W,3,0),3,1),0,1)+.75*np.clip(np.roll(np.roll(W,-2,0),-2,1)-W,0,1)*0;return s+nero(np.clip(sfoca(og,.8)*1.25*(1+.35*rm_(8,1225)),0,1)*m)
def segni():
    s='';R=random.Random(3)
    for q,w,h,l in PIEG:s+=brush(q,w*.95,.2,.45,INK,.95)
    s+=shape([(583,560),(592,551),(604,556),(600,566),(590,568)],'#0c050c')+shape([(616,556),(628,550),(639,558),(630,567),(620,565)],'#0c050c')+brush([(599,569),(610,575),(622,568)],4.2,.2,.2)
    for k in range(17):y=470+k*12;x=float(np.interp(y,[450,500,560,600,650,690],[760,760,752,740,714,680]));l=R.uniform(12,30);s+=brush([(x,y),(x-l*.5,y+4),(x-l,y+8)],3.8,.03,.9)
    for q in([(566,730),(575,772),(567,850)],[(604,752),(600,800),(605,866)],[(641,732),(631,782),(637,856)]):s+=brush(q,5,.25,.3,INK,.92)
    s+=brush([(520,692),(540,708),(566,722),(604,730),(646,722),(672,706),(694,684)],7,.15,.15,INK,.96)
    for k in range(13):y=742+k*9;s+=brush([(657-k*.3,y),(645,y+4),(657-R.uniform(16,34),y+7)],3.4,.03,.9,INK,.9)
    for o,a,b in(DITA[0],DITA[3]):   # l'argine: segni corti fuori dalla strisciata
        q=lungo(o+(-1 if o<0 else 1)*24,a+.06,b,18)
        for k in range(1,17):
            if R.random()<.6:x,y=q[k];x1,y1=q[k+1];s+=brush([(x,y),((x+x1)/2+R.uniform(-1,1),(y+y1)/2+R.uniform(-2,2)),(x1,y1)],R.uniform(2,3.4),.3,.4,INK,.8)
    for o,a,b in DITA:   # dove le dita si sono fermate, la polvere si e' ammucchiata
        q=lungo(o,a,b);x,y=q[-1];x1,y1=q[-2];g=math.atan2(y-y1,x-x1);s+=brush([(x+24*math.cos(g+e)*1.0,y+24*math.sin(g+e)) for e in(-1.1,-.5,0,.5,1.1)],4,.25,.25,INK,.92)+brush([(x+38*math.cos(g+e),y+38*math.sin(g+e)) for e in(-.5,0,.45)],2.6,.3,.3,INK,.7)
    return s
# ═══ GLI OCCHI: uno e' una statua, l'altro no
def goccia(G,sd):   # chiara in basso, dove la luce esce, scura in alto; e un riflesso
    m=masc(cr(G,True,6));y0,y1=min(y for _,y in G),max(y for _,y in G);x0=min(x for x,_ in G);C=rampa(('#eef6fa','#9cb0c4','#4c4a68'),np.clip(.25+.75*sm(y0+3,y1-1,YY)+.10*sm(x0+4,x0+20,XX),0,1));e=np.exp(-((XX-x0-6.5)/2.6)**2-((YY-y0-(y1-y0)*.36)/4.2)**2);C=C+(1-C)*np.clip(e*1.5,0,1)[...,None];return ombra(m,3,5,4,.45)+contorno(m,2.4,sd)+immagine(C,m*.86)
def occhi():
    s='';x,y=OC[1]   # quello coperto: la polvere si e' posata anche sull'occhio aperto
    A=[(x-a,y+b) for a,b in((-49,6),(-31,-12),(-4,-18),(25,-14),(46,5),(30,18),(2,22),(-27,17))];D=cr(A,True,8);m=masc(D);r=np.hypot((XX-x)/53,(YY-y+2)/44);H=np.sqrt(np.clip(1-r*r,0,1))*44+grana_(1240,1.5);bozza(H,x+2,y+20,40,10,12,0,3.);C=luci(H,fondi(POLV,SASSO,np.clip(.42+.3*rm_(18,1243)-.6*np.exp(-((YY-y-17)/8)**2),0,1)),base=.27,forza=.68,cavo=.05,seme=1244);om=sfoca(np.roll(1-m,8,0),6);C=C*(1-np.clip(om*1.1,0,.75))[...,None]
    s+=immagine(C,m)+brush(A[:5],9.5,.10,.10)+brush(A[4:]+[A[0]],4.6,.15,.15)+brush([(x-40,y+10),(x-20,y+7),(x+4,y+9),(x+26,y+6),(x+42,y+9)],2.6,.3,.3,INK,.7)+brush([(x+47,y-10),(x+26,y-28),(x,y-35),(x-28,y-30),(x-50,y-8)],4.6,.2,.25)
    x,y=OC[0];A=[(x+a,y+b) for a,b in((-51,8),(-33,-13),(-5,-21),(26,-17),(49,5),(31,20),(3,25),(-28,21))];D=cr(A,True,8);m=masc(D);r=np.hypot((XX-x)/55,(YY-y+1)/52);H=np.sqrt(np.clip(1-r*r,0,1))*44;ix,iy,ri=x+5,y-1,19.;d=np.hypot(XX-ix,(YY-iy)*1.02);an=np.arctan2(YY-iy,XX-ix)
    p=fondi(('#fbf4e6','#c8b4ac','#523448'),('#e07c74','#983440','#2c0c1e'),np.clip(sm(25,54,d)*.80+.2*rm_(9,1250),0,1));fib=.5+.5*np.sin(an*24+d*.6);p=fondi(p,('#c4dca0','#4c7c6c','#0e2c30'),sm(ri+1.4,ri-1.4,d)*(.72+.28*fib));p=fondi(p,('#1c3a3a','#0c1c24','#050a10'),np.exp(-((d-ri)/3.2)**2)*.85);p=fondi(p,('#07060c',)*3,sm(7.6,6.2,d))
    C=luci(H,p,base=.47,forza=.48,cavo=0,seme=1252);om=sfoca(np.roll(1-m,8,0),6);C=C*(1-np.clip(om*1.15,0,.72))[...,None];C=C+(1-C)*np.clip(np.exp(-((XX-ix+7)**2+(YY-iy+8)**2)/13)*1.3+.5*np.exp(-((XX-ix-7)**2+(YY-iy-9)**2)/5),0,1)[...,None];s+=immagine(C,m);R=random.Random(9);w=''
    for k in range(15):g=(k+R.uniform(.05,.8))*6.283/15;w+=brush([(x+math.cos(g)*51,y+math.sin(g)*26),(ix+math.cos(g+.2)*33,iy+math.sin(g+.2)*24),(ix+math.cos(g+.05)*(ri+4),iy+math.sin(g+.05)*(ri+2))],2.5,.02,.8,'#b0202c',.85)
    s+=clip(D,w)+brush(A[:5],11.5,.10,.10)+brush(A[4:]+[A[0]],5.,.15,.15)+brush([(a+1,b+5) for a,b in A[4:]+[A[0]]],4,.25,.25,'#f0a096',.9)+brush([(x-48,y-9),(x-28,y-29),(x-1,y-37),(x+28,y-32),(x+51,y-9)],4.8,.2,.25)
    for k in range(8):t=(k+.7)/8.4;a=at(cr(A[:5],False),t);s+=brush([(a[0],a[1]-4),(a[0]+(t-.5)*6,a[1]-8),(a[0]+(t-.5)*13,a[1]-12)],3,.05,.9,INK,.9)
    # la lacrima: riempie la palpebra, scende, e si porta via la polvere
    s+=goccia([(500,476),(509,472),(519,475),(522,486),(516,497),(508,499),(501,491)],1260)
    for a,b in((.16,.42),(.50,.72),(.80,.97)):s+=brush([(q[0]-1.5,q[1]) for q in[at(cr(LAC,False),a+(b-a)*k/4) for k in range(5)]],3,.3,.3,'#ffffff',.75)
    return s+goccia([(545,702),(552,716),(551,727),(544,732),(537,728),(537,715)],1262)
# ═══ LA BOCCA, piena di polvere che trabocca
BU=[(543,614),(566,600),(600,595),(636,600),(664,617),(648,640),(608,651),(566,642)]
def bocca():
    D=cr(BU,True,8);m=masc(D);r=np.hypot((XX-604)/64,(YY-618)/30);s=immagine(rampa(('#6a2430','#2c0e1a','#0e040a'),np.clip(.6-.5*r+.12*rm_(12,1270),0,1)),m);t='';R=random.Random(5);X=[554,571,588,606,624,641,656]
    for i in range(6):
        a,b=X[i]+.8,X[i+1]-.8;q=(a+b)/2;y0=594+abs(i-2.5)*2;y1=y0+R.uniform(17,22);mt=masc(cr([(a,y0),(b,y0),(b+.5,(y0+y1)/2),(b-2,y1-2),(q+R.uniform(-2,2),y1+1),(a+2,y1-2),(a-.5,(y0+y1)/2)],True,5));t+=posa(luci(gonfia(mt,10,80)+rm_(4,1271+i)*.6,fondi(('#f0e4cc','#a8967c','#42302c'),POLV,np.clip(.35+.3*rm_(12,1272+i),0,1)),base=.38,forza=.58,seme=1273+i,cavo=.03,bagno=.2,luc=26),mt,3.8,1274+i,(2,5,4,.5))
    q=masc(cr([(546,632),(566,622),(590,617),(612,614),(634,618),(652,624),(664,634),(650,656),(560,656)],True,5));H=gonfia(q,20,200)+grana_(1280,1.2);t+=posa(luci(H,fondi(POLV,SASSO,np.clip(.2+.3*rm_(14,1281),0,1)),base=.38,forza=.6,cavo=.05,seme=1282),q,4,1283,(0,3,5,.5));s+=clip(D,t+nero(np.clip(sfoca(1-m,5)*1.4-.35,0,.75)*m))
    for P,W,q in(([(541,617),(564,641),(604,655),(646,642),(668,619)],lambda t:5+15*math.sin(math.pi*t)**.8,1290),([(538,615),(564,599),(590,591),(604,595),(618,591),(642,598),(670,618)],lambda t:5+11*math.sin(math.pi*t)**.7,1295)):
        H,ml,tt,u=tubo_h(P,W,.85);H=np.maximum(H,0);up=posata(H,q+1,.1,.5,3);H=H+up*4+grana_(q+2,.7);k=np.clip(.62+.5*up+.2*rm_(16,q+4),0,1);s+=posa(luci(H,fondi(('#d08c90','#8c3c4c','#2c0c1c'),POLV,k),base=.33,forza=.62,cavo=.05,seme=q+5,bagno=.1,luc=22,viola=.15),ml,4.4,q+6,(3,6,6,.5));C_=cr(P,False);R=random.Random(q)
        for g in(.16,.27,.39,.50,.61,.73,.85):a=at(C_,g+R.uniform(-.02,.02));w=W(g)*.5;v=1 if q==1290 else -1;s+=brush([(a[0],a[1]-v*w),(a[0]+R.uniform(-3,3),a[1]-v*w*.3),(a[0]+R.uniform(-3,3),a[1]+v*w*R.uniform(-.1,.5))],R.uniform(2.2,3.4),.06,.8,INK,.88)
    return s
def granelli(n,f,sd,g0=.8,g1=2.6):   # polvere in volo: schegge minuscole, mai tonde
    R=random.Random(sd);s=''
    for _ in range(n):
        x,y=f(R);a=g0+(g1-g0)*R.random()**2;g=R.uniform(0,3);e=[(x+a*R.uniform(.6,1.2)*math.cos(g+k*1.257),y+a*R.uniform(.5,1.1)*math.sin(g+k*1.257)) for k in range(5)];s+=f'<path d="{path(e)}" fill="{R.choice(("#f2eff4","#d6d2e0","#aaa5bc","#aaa5bc",INK,INK))}"/>'
    return s
def colata():   # trabocca dal labbro, scende dal mento e cade nel secchio sgranandosi
    m=masc(cr([(550,636),(564,652),(577,678),(585,712),(588,770),(582,826),(566,858),(652,858),(634,826),(626,770),(621,712),(628,678),(638,654),(646,636),(624,628),(598,634),(574,628)],True,6));giu=sm(690,810,YY);H=gonfia(m,17,260)+rm_(11,1300)*3.2+grana_(1302,1.7)+rm_(1.4,1303)*1.2;C=luci(H,fondi(POLV,SASSO,np.clip(.12+.3*rm_(14,1304)+.2*giu,0,1)),base=.38,forza=.56,cavo=.05,seme=1305,viola=.12)
    sg=.62*rm_(2.0,1306)+.42*rm_(4.2,1307)+.06*rm_(11,1308);d=1.6-1.25*giu+(.35+.55*giu)*sg+.9*sm(826,852,YY);a=np.clip(sfoca(m,2.4)*1.8-.5+.22*rm_(2.2,1309),0,1)*(m>.02)*np.clip((d-.40)*2.4,0,1)*sm(622,640,YY+rm_(5,1310)*4);s=ombra(a,8,7,6,.62)+contorno(a*(YY<742),4.0,1311)+immagine(C,a);R=random.Random(4)
    for k in range(20):y=R.uniform(650,770);x=float(np.interp(y,[648,684,770],[606,604,606]))+R.uniform(-22,22)*(1 if y<676 else .7);l=R.uniform(5,16);s+=brush([(x,y),(x+R.uniform(-1.5,1.5),y+l*.5),(x+R.uniform(-2,2),y+l)],R.uniform(1.4,2.6),.3,.6,INK,.66)
    def f(R):y=690+158*R.random()**.8;e=(y-690)/158;return 605+R.gauss(0,1)*(9+15*e),y
    return s+granelli(150,f,1312)+cumulo([(530,864),(556,851),(580,836),(597,823),(607,818),(618,824),(636,838),(660,852),(688,865),(646,870),(606,872),(566,869)],1320)+granelli(34,lambda R:(606+R.gauss(0,34),832-abs(R.gauss(0,12))),1321,.8,2.2)
# ═══ IL FAZZOLETTO: due petali che le girano attorno alla testa e si annodano sulla fronte
FZ=[(434,486),(420,430),(414,366),(432,300),(474,246),(534,210),(600,200),(664,210),(724,244),(768,298),(788,362),(786,430),(772,484),(764,436),(748,388),(710,342),(658,314),(602,303),(546,312),(496,344),(460,390),(444,438)]
PF=([(588,250),(530,262),(476,316),(436,424)],[(586,242),(518,238),(452,298),(424,390)],[(590,262),(548,284),(500,322),(458,384)],[(584,236),(530,220),(478,250),(438,304)],[(614,250),(672,262),(728,316),(770,424)],[(616,242),(684,238),(748,296),(780,390)],[(612,262),(654,284),(704,322),(748,386)],[(618,236),(674,220),(724,252),(764,308)],[(596,232),(580,214),(556,206)],[(608,230),(630,212),(654,208)])
def fazzoletto():
    m=masc(cr(FZ,True,6));H=gonfia(m,58,900)
    for k,q in enumerate(PF):solco(H,q,8 if k<8 else 6,15,9*(1 if k%2 else -1),.06,.16)
    H=riempi(H+rm_(22,1310)*2.4+grana_(1311,.8),m);up=posata(H,1312,.10,.56,6);H=H+up*9;ru=np.exp(-((np.hypot((XX-602)/152,(YY-470)/166)-1.03)/.07)**2)*(YY<480);p=fondi(ROSA,VINO,np.clip(.45+.3*rm_(30,1313)+.2*sm(300,460,YY),0,1));p=fondi(p,('#c8a880','#7a5040','#26121c'),np.clip(ru*.55,0,.6));p=fondi(p,POLV,np.clip(up*1.2,0,.95));C=luci(H,p,base=.31,forza=.66,cavo=.045,seme=1314,viola=.24,bagno=.12*(1-up),luc=16);C=C*(1-(.36*sm(690,800,XX)+.40*np.exp(-((XX-601)/60)**2-((YY-262)/30)**2))[...,None]);s=posa(C,m,8.4,1315,(4,14,11,.72));R=random.Random(12);i=''
    for k,q in enumerate(PF):i+=brush(q,R.uniform(4.4,6.4),.08,.55,INK,.94)
    for q in PF[:8]:   # nervature del petalo, sottili
        for e in(-13,12):i+=brush([(x+(y-250)*.02+e*(.3+.7*j/3),y+e*.35*(1+j*.4)) for j,(x,y) in enumerate(q)],R.uniform(1.8,2.8),.25,.7,INK,.62)
    for k in range(20):g=-.62+k*.052;x,y=602+186*math.cos(g),392+190*math.sin(g);l=R.uniform(12,36);i+=brush([(x+3,y),(x-l*.5,y+3),(x-l,y+8)],3.8,.03,.9,INK,.92)
    for k in range(26):   # dove la polvere e' appoggiata sopra, un orlo di puntini
        g=math.pi*(1.16+.68*k/25);x,y=601+164*math.cos(g),392+154*math.sin(g);i+=brush([(x-5,y+R.uniform(-2,2)),(x,y+R.uniform(0,3)),(x+R.uniform(4,9),y+R.uniform(-2,2))],R.uniform(1.8,3),.3,.4,INK,.6)
    return s+clip(cr(FZ,True,6),i)
def nodo():
    s=petalo([(588,226),(552,196),(520,156),(500,112)],prof([0,.25,.55,.8,1],[.42,.80,1.,.74,.20],74),1330,ROSA,18,5,6.,(.30,.04),.6,4,(5,9,8,.6))+petalo([(616,224),(660,200),(700,176),(742,170)],prof([0,.25,.55,.8,1],[.42,.80,1.,.74,.20],70),1340,ROSA,18,5,6.,(.30,.04),.7,4,(5,9,8,.6))
    K=[(556,240),(560,217),(575,204),(598,200),(622,195),(645,203),(655,221),(650,241),(636,253),(614,257),(592,265),(570,257)];m=masc(cr(K,True,5));H=gonfia(m,30,200);Z=([(563,222),(570,226),(577,232)],[(561,240),(570,243),(579,250)],[(648,212),(622,211),(588,222)],[(652,228),(624,226),(588,238)],[(645,244),(620,241),(594,251)],[(588,201),(578,220),(582,243),(596,263)]);solco(H,Z[-1],5,15,9,.05,.05);bozza(H,614,222,26,14,5,-8)
    for q in Z[:-1]:solco(H,q,3.4,8,4,.1,.4)
    H=H+grana_(1350,.7);up=posata(H,1351,.1,.55,4);H+=up*5;s+=posa(luci(H,fondi(fondi(ROSA,VINO,.4),POLV,np.clip(up*1.1,0,.9)),base=.32,forza=.66,cavo=.05,seme=1352,viola=.2,bagno=.1,luc=16),m,7,1353,(5,10,8,.7))
    for q in Z:s+=brush(q,3.6 if q is not Z[-1] else 6,.12,.5 if q is not Z[-1] else .15,INK,.94)
    for k in range(6):s+=brush([(648-k*1.2,214+k*6),(639-k,217+k*6),(631-k,221+k*6)],2.8,.03,.9,INK,.9)
    return s
# ═══ IL SECCHIO, smaltato, sbeccato
IX,IY,IRX,IRY=600.,856.,208.,34.
def secchio_dietro():
    r=np.hypot((XX-IX)/IRX,(YY-IY)/IRY);m=np.clip((1-r)*IRY+.5,0,1);s=posa(rampa(('#8a8494','#3a3244','#0e0a14'),np.clip(.6-.6*sm(IY-34,IY+20,YY)+.2*r,0,1)),m,9,1400,(6,12,12,.5));q=np.clip((1-np.abs(r-.95)/.06)*2,0,1)*m;return s+immagine(luci(rm_(8,1401)*1+np.sqrt(np.clip(1-((r-.95)/.06)**2,0,1))*7,BLU,base=.34,forza=.6,seme=1403,bagno=.4),q)
MU=[(402,866),(414,846),(446,834),(482,822),(520,806),(556,798),(600,800),(640,806),(676,812),(716,822),(752,836),(784,846),(798,864),(770,892),(600,902),(430,892)]
def mucchio():
    m=masc(cr(MU,True,6));H=gonfia(m,40,700)+rm_(26,1410)*4+rm_(10,1411)*2+grana_(1412,1.2);e=np.hypot((XX-608)/92,(YY-838)/22);H+=6*np.exp(-((e-1.15)/.25)**2)+16*np.exp(-(np.hypot((XX-608)/52,(YY-850)/20))**2);C=luci(H,fondi(POLV,SASSO,np.clip(.30+.3*rm_(24,1413),0,1)),base=.35,forza=.62,cavo=.045,seme=1414,viola=.18);C=C*(1-(.42*np.exp(-((XX-600)/74)**2-((YY-818)/16)**2)+.3*sm(700,800,XX))[...,None]);s=posa(C,m,6.4,1415,(2,4,9,.55));R=random.Random(1416)
    for k in range(60):x=R.uniform(420,782);y=float(np.interp(x,[402,446,520,600,700,784],[862,840,814,812,826,856]))+R.uniform(4,44);s+=brush([(x,y),(x+R.uniform(3,8),y+R.uniform(0,2)),(x+R.uniform(9,18),y)],R.uniform(1.6,3),.2,.6,INK,.7) if y<IY+30*math.sqrt(max(0,1-((x-IX)/IRX)**2)) else ''
    return s
FO=(436,764,1132)   # fondo: da x a x, e dove poggia
def secchio():
    s='';P=[(IX-IRX+3,IY),(404,900),(414,980),(426,1056),(434,1112),(436,1124),(470,1131),(530,1135),(600,1136),(670,1135),(730,1131),(764,1124),(766,1112),(774,1056),(786,980),(796,900),(IX+IRX-3,IY)]+[(IX+IRX*math.cos(g),IY+IRY*math.sin(g)) for g in np.linspace(.12,math.pi-.12,24)];m=masc(P);hw=np.interp(YY,[850,1130],[206,166]);u=(XX-IX)/hw;H=np.sqrt(np.clip(1-u*u,0,1))*96+rm_(40,1420)*2.4+rm_(12,1421)*.8
    for x,y,a,b,h in((466,1010,40,56,-15),(736,1076,34,30,-13),(706,958,28,20,-7),(520,1100,40,18,-9)):bozza(H,x,y,a,b,h)
    yc=lambda y:y+.16*(np.sqrt(np.clip(1-u*u,0,1))*34-20)
    for y0,h in((906,7),(1094,9)):e=(YY-yc(y0)-14)/6.;H+=h*np.exp(-e*e)
    sb=np.clip((.42*rm_(9,1423)+.36*rm_(3.6,1424)+.20*rm_(1.8,1429)-1.62+.75*sm(1108,1132,YY)+1.75*np.exp(-((XX-458)/20)**2-((YY-1024)/26)**2)+1.70*np.exp(-((XX-748)/20)**2-((YY-1078)/20)**2)+1.5*np.exp(-((XX-470)/16)**2-((YY-906)/10)**2)+1.4*np.exp(-((XX-560)/24)**2-((YY-1122)/10)**2)+1.3*np.exp(-((XX-690)/18)**2-((YY-1112)/10)**2))*6,0,1);al=np.clip(sfoca(sb,4)*1.8,0,1)*(1-sb);H-=4.5*sb
    p=fondi(SMALTO,('#d8d8e0','#8a88a0','#2c2840'),np.clip(.2+.3*rm_(50,1425)+.5*sm(.3,.95,u),0,1));p=fondi(p,('#d8a070','#94583a','#341818'),np.clip(al*.95,0,.9));p=fondi(p,('#74606a','#33262e','#0e080e'),sb*.96);p=fondi(p,RUGG,sb*np.clip(.35+.55*rm_(5,1433),0,.85));r_=rm_(30,1426);co=np.exp(-((XX-470+rm_(20,1427)*3)/7)**2)*sm(1012,1040,YY)*sm(1110,1060,YY)+np.exp(-((XX-742+rm_(20,1428)*3)/6)**2)*sm(1066,1080,YY);p=fondi(p,('#d08a58','#8a4a2c','#30141a'),np.clip(co*.7,0,.7))
    C=luci(H,p,base=.30,forza=.64,cavo=.035,seme=1430,viola=.26,bagno=.55*(1-sb)*(1-al*.6),luc=20);C=C*(1-(.40*sm(.45,1.,u)+.45*sm(894,872,YY-yc(0)+0)*0+.25*sm(1080,1136,YY))[...,None]);s+=posa(C,m,9,1431,(8,10,10,.55));ob=np.clip(sfoca(sb,1.2)*(1-sfoca(sb,1.2))*4-.35,0,1)*m;s+=nero(ob*.8);R=random.Random(1432)
    for k in range(44):y=896+k*5.2+R.uniform(-2,2);x=float(np.interp(y,[850,1130],[806,765]));l=R.uniform(8,46)*(1-.4*R.random());s+=brush([(x,y),(x-l*.5,y+3),(x-l,y+4)],3.8,.03,.9,INK,.92)
    for y0,h in((906,3.),(1094,3.6)):s+=brush([(IX+hh*q,y0+22+.16*(math.sqrt(1-q*q)*34-20)) for hh in(206-(y0-850)*.143,) for q in np.linspace(-.97,.97,13)],h,.15,.2,INK,.8)
    L=[(IX+IRX*math.cos(g),IY+IRY*math.sin(g)) for g in np.linspace(math.pi*1.02,-math.pi*.02,15)];Hh,mm,t,u_=tubo_h(L,lambda t:20,.9);sc=np.clip((rm_(9,1434)+.5*rm_(4,1435)-1.1)*5,0,1);s+=posa(luci(np.maximum(Hh,0)-3*sc,fondi(BLU,('#7a5a56','#38262c','#10080e'),sc),base=.36,forza=.64,seme=1436,bagno=.6*(1-sc),luc=22,viola=.15),mm,6.6,1437,(3,9,8,.65))
    for k in range(22):g=math.pi*(.05+.40*k/21);x,y=IX+IRX*math.cos(g)*.985,IY+IRY*math.sin(g)+13;l=R.uniform(8,24);s+=brush([(x,y),(x-2-l*.12,y+l*.5),(x-5-l*.25,y+l)],3.4,.03,.9,INK,.9)
    return s
MAN=[(398,884),(405,960),(440,1034),(508,1082),(600,1099),(692,1082),(760,1034),(795,960),(802,884)]
def manico():
    H,m,t,u=tubo_h(MAN,lambda t:10,.9);s=posa(luci(np.maximum(H,0)+rm_(4,1440)*.6,fondi(FERRO,RUGG,np.clip(.35+.5*rm_(18,1441),0,1)),base=.38,forza=.6,seme=1442,bagno=.3,luc=18),m,5.4,1443,(7,9,5,.6))
    for x in(398,802):
        P=[(x-15,866),(x+15,866),(x+17,888),(x+9,902),(x-9,902),(x-17,888)];q=masc(cr(P,True,5));s+=posa(luci(gonfia(q,9,60)+rm_(5,1444),fondi(FERRO,RUGG,.35),base=.34,forza=.64,seme=1445,bagno=.25,luc=18),q,5.6,1446,(4,6,5,.6))+f'<circle cx="{x}" cy="885" r="5.500" fill="{INK}"/><circle cx="{x-1.4}" cy="883.500" r="1.800" fill="#d8d0dc"/>'
    P=[(540,1092),(570,1096),(600,1098),(630,1096),(660,1092)];W=lambda t:float(np.interp(t,[0,.05,.3,.5,.7,.95,1],[17,23,25,29,25,23,17]));H,m,t,u=tubo_h(P,W,.95);H=np.maximum(H,0)+np.sin(YY*1.1+rm_(30,1450)*2)*1.2+rm_(3,1451)*.6
    for g in(.14,.86):H-=5*np.exp(-((t-g)/.012)**2)
    s+=posa(luci(H,fondi(LEGNO,('#e0c09a','#94684c','#2e1a1c'),np.clip(.2+.5*np.exp(-((t-.5)/.25)**2),0,1)),base=.34,forza=.64,seme=1452,bagno=.25,luc=18,viola=.2),m,6.4,1453,(6,10,7,.65));R=random.Random(1454)
    for k in range(12):x=R.uniform(552,630);y=1094+R.uniform(-6,9);s+=brush([(x,y),(x+8,y+R.uniform(-1,1)),(x+R.uniform(14,24),y)],1.9,.3,.6,INK,.7)
    for k in range(8):x=582+k*9;s+=brush([(x+3,1109-abs(k-3.5)*.6),(x,1104),(x-2,1099)],2.8,.03,.9,INK,.9)
    for g in(.14,.86):a=at(cr(P,False),g);s+=brush([(a[0],a[1]-11),(a[0]+2.5,a[1]),(a[0],a[1]+11)],3,.1,.1,INK,.9)
    return s
def dipinta(t,cx,y,h,largo,w,col='#3e68b8',lu='#9cc0f4'):   # a pennello, sullo smalto
    L=[.55 if c==' ' else .5 if c=='I' else .84 if c=='L' else 1. for c in t];u=largo/(sum(L)-.3);s='';x0=cx-largo/2;R=random.Random(len(t));giri=[]
    for i,c in enumerate(t):
        a=x0+u*sum(L[:i]);dy=R.uniform(-2.5,2.5)+(-.0009*((a-cx)**2))*1.0
        for q in LETT.get(c,[]):giri.append([(a+u*(.70*x-(.20 if c=='I' else 0))+R.uniform(-1,1),y+dy+v*h+R.uniform(-1,1)) for x,v in q])
    for q in giri:s+=brush([(x+2.4,v+3.2) for x,v in q],w*1.25,.05,.05,INK,.55)
    for q in giri:s+=brush(q,w*1.62,.05,.05,INK)
    for q in giri:s+=brush(q,w*.98,.05,.08,col)
    for q in giri:s+=brush([(x-1.6,v-1.4) for x,v in q],w*.24,.2,.3,lu,.5)
    return s
def scritte():random.seed(78);return dipinta('HO APPENA',592,958,38,266,8.8)+dipinta('PULITO',600,1015,41,200,9.4)
# ═══ LE FOGLIE: di cineraria, a lobi, grigie di polvere. Su una e' passato un dito
FL=(([(572,836),(510,790),(436,786),(372,828),(328,908)],176,5,1),([(636,826),(700,784),(776,776),(850,806),(884,846)],138,4,2))
def foglia(i):
    P,W,nl,sd=FL[i];C_=cr(P,False,16);R=random.Random(1500+i*9);A={1:[],-1:[]}
    def pt(t,z):a,b=at(C_,max(0,t-.01)),at(C_,min(1,t+.01));l=math.hypot(b[0]-a[0],b[1]-a[1]) or 1;c=at(C_,t);return (c[0]-(b[1]-a[1])/l*z,c[1]+(b[0]-a[0])/l*z)
    lobi=[]
    for v in(1,-1):
        A[v].append(pt(.0,v*12));A[v].append(pt(.16,v*9))
        for k in range(nl):
            t0=.22+.66*k/nl;e=.66/nl;z=W/2*(.72,1.,.96,.78,.56)[k+(0 if nl==5 else 0)]*R.uniform(.92,1.06);A[v]+=[pt(t0,v*11),pt(t0+e*.10,v*z*.55),pt(t0+e*.42,v*z*.96),pt(t0+e*.86,v*z*1.0),pt(t0+e*1.06,v*z*.74),pt(t0+e*.92,v*z*.42)];lobi.append((v,t0+e*.1,t0+e*.74,z))
        A[v]+=[pt(.89,v*12),pt(.93,v*W*.13),pt(.985,v*W*.10)]
    F=A[1]+[pt(1.,0)]+[C_[-1]]+A[-1][::-1];F=A[1]+[(C_[-1][0]+(C_[-1][0]-C_[-6][0])*.5,C_[-1][1]+(C_[-1][1]-C_[-6][1])*.5)]+A[-1][::-1];Fc=cr(F,True,5);m=masc(Fc);H=gonfia(m,26,240)+rm_(16,1501+i)*1.6;solco(H,P,4.4,12,6,.02,.2);ve=[]
    for v,t0,t1,z in lobi:q=[pt(t0-.02,0),pt((t0+t1)/2,v*z*.42),pt(t1,v*z*.84)];ve.append(q);solco(H,q,3.2,7,4,.04,.5)
    W_=np.zeros((N,N),np.float32)
    if i==0:s_,d,t,z=lin([(469,768),(462,750),(455,730),(452,714)],40,6);W_[s_]=np.clip((14-d+rm_(6,1505)[s_]*2)*.5+.5,0,1)
    H=riempi(H,m);up=posata(H,1506+i,-.05,.42,4);D=(3+8*up+grana_(1508+i,.8))*(1-W_);p=fondi(CENERE,('#a8c088','#4e7050','#162824'),np.clip(.4+.3*rm_(20,1510+i),0,1));p=fondi(p,POLV,np.clip(.22+.75*up,0,.9)*(1-W_));p=fondi(p,('#b4e078','#4e9040','#103018'),W_*.95);C=luci(H+D,p,base=.33,forza=.62,cavo=.045,seme=1512+i,bagno=.05+.45*W_,luc=20,viola=.18)
    al=m*np.clip(np.hypot((XX-P[0][0])/30,(YY-P[0][1])/16)-.35+.12*rm_(4,1514+i),0,1);s=posa(C,al,6.6,1515+i,(8,14,10,.6));w=brush([pt(t,0) for t in(.10,.3,.5,.7,.9,.99)],4.4,.05,.6)
    for q in ve:w+=brush(q,3,.05,.7,INK,.88)
    og=np.clip(W_-np.roll(np.roll(W_,3,0),3,1),0,1);w+=nero(np.clip(sfoca(og,.8)*1.3,0,1)*m) if i==0 else ''
    for k in range(0,len(Fc)-2,5):   # tratteggio lungo l'orlo in ombra
        a,b=Fc[k],Fc[k+2];dx,dy=b[0]-a[0],b[1]-a[1];l=math.hypot(dx,dy) or 1;nx,ny=(dy/l,-dx/l);nx,ny=(nx,ny) if m[int(min(1199,a[1]+ny*6)),int(min(1199,max(0,a[0]+nx*6)))]>.5 else(-nx,-ny)
        if -nx*LU[0]-ny*LU[1]<.0:e=R.uniform(7,17);w+=brush([a,(a[0]+nx*e*.5+dx/l*2,a[1]+ny*e*.5+dy/l*2),(a[0]+nx*e+dx/l*4,a[1]+ny*e+dy/l*4)],2.8,.03,.9,INK,.85)
    return s+clip(Fc,w)
# ═══ LA MANO: viene su da dentro, e si aggrappa. Le unghie sono sporche
DM_=((690,844,684,918,31,.02),(724,840,722,930,33,0),(758,841,760,924,31,0),(788,848,795,904,26,.04))
def mano():
    H=np.full((N,N),-1e3,np.float32);q=masc(cr([(680,858),(680,846),(692,836),(714,828),(744,826),(772,832),(790,844),(794,856),(786,866),(700,868)],True,6));H=np.where(q>.02,gonfia(q,30,300)-6,-1e3)
    for x0,y0,x1,y1,w,g in DM_:
        W=lambda t:w*float(np.interp(t,[0,.12,.30,.48,.62,.86,1],[.98,1.10,.96,.92,1.0,.88,.70]));Hd,md,t,u=tubo_h([(x0+2,y0-6),(x0,y0+2),((x0+x1)/2+2,(y0+y1)/2),(x1,y1-w*.36)],W,1.05);e=((XX-x1)/(w*.44))**2+((YY-y1+w*.36)/(w*.46))**2;Hd=np.maximum(Hd,np.where(e<1,np.sqrt(np.clip(1-e,0,1))*w*.46,-1e3));H=somma(H,np.where(Hd>-100,Hd+10+9*np.exp(-((YY-y0-4)/15)**2),-1e3),4)
    m=np.clip(sfoca((H>-100).astype(np.float32),1.1)*1.6-.3,0,1);H=riempi(H,m)+rm_(8,1600)*1.1+rm_(2.6,1601)*.8
    for (x0,y0,x1,y1,w,g) in DM_:
        for v,h in((.02,5),(.07,6),(.12,4),(.50,4),(.55,5)):y=y0+(y1-y0)*v+2;x=x0+(x1-x0)*v;solco(H,[(x-w*.36,y+2),(x,y-2.5),(x+w*.38,y+2)],2.2,h,0,.2,.2)
    solco(H,[(704,812),(700,828),(702,846)],4,9,4,.2,.2);solco(H,[(738,808),(739,826),(739,844)],4,9,4,.2,.2);solco(H,[(770,814),(772,830),(772,846)],4,9,4,.2,.2);W0=np.clip(sm(832,858,YY+rm_(9,1602)*7),0,1);up=posata(H,1603,.0,.5,4)*(1-W0*.75);H+=up*5
    p=fondi(VIVA,('#dc8078','#8c3440','#320c1c'),np.clip(.15+.25*rm_(14,1604)+.6*sum(np.exp(-((XX-x0)/14)**2-((YY-y0-6)/11)**2)+.7*np.exp(-((XX-x1)/14)**2-((YY-y1+6)/14)**2) for x0,y0,x1,y1,w,g in DM_),0,.85));p=fondi(p,('#b8a0b8','#64486c','#24122e'),np.clip(.25+.3*rm_(18,1605),0,.5));p=fondi(p,POLV,np.clip(up*1.2+.35*(1-W0),0,.92))
    C=luci(H,p,base=.33,forza=.66,cavo=.045,seme=1606,viola=.2,bagno=.22*W0,luc=20);C=C*(1-(.28*sm(740,810,XX)+.25*sm(900,950,YY))[...,None]);al=m;s=posa(C,al,6.6,1608,(9,11,9,.72));R=random.Random(1609)
    for k,(x0,y0,x1,y1,w,g) in enumerate(DM_):
        f=lambda u,v:(x1+u*w*.5+(x0-x1)*(-v)*.10,y1-w*.52+v*w*.62);U=[f(-.52,-.44),f(-.26,-.68),f(.26,-.68),f(.52,-.44),f(.52,.22),f(.36,.56),f(.0,.66),f(-.36,.54),f(-.52,.20)]
        if k==1:U[5:8]=[f(.44,.44),f(.12,.30),f(-.12,.66)]   # una si e' rotta
        n=masc(cr(U,True,5));sp=np.clip(sm(y1-w*.42,y1-w*.10,YY+rm_(4,1610+k)*2),0,1);s+=posa(luci(gonfia(n,8,60)+rm_(4,1611+k)*.5,fondi(('#ecd8c4','#a07c74','#3c2028'),('#5a4648','#2a1a22','#0c060c'),sp*.85),base=.36,forza=.6,seme=1612+k,bagno=.35,luc=20),n,2.4,1613+k,(1,2,2,.3))
        for v,a in((.02,3),(.08,3.4),(.13,2.4),(.50,2.4),(.56,3)):y=y0+(y1-y0)*v+2;x=x0+(x1-x0)*v;s+=brush([(x-w*.34,y+2.5),(x-2,y-2),(x+w*.36,y+2)],a,.25,.35,INK,.88)
        for j in range(9):v=.18+j*.085;x=x0+(x1-x0)*v+w*.46;y=y0+(y1-y0)*v;s+=brush([(x,y),(x-w*.15,y+3),(x-w*R.uniform(.22,.42),y+5)],2.6,.03,.9,INK,.88)
    for a,b in(((706,850),(702,904)),((741,848),(741,912)),((774,852),(779,898))):s+=brush([a,((a[0]+b[0])/2+1,(a[1]+b[1])/2),b],5,.2,.3,INK,.95)
    return s+cumulo([(646,854),(668,836),(690,818),(708,810),(731,803),(748,807),(774,813),(794,828),(810,846),(816,866),(799,853),(784,846),(774,852),(756,842),(742,848),(724,840),(708,848),(690,844),(676,852)],1630)
def cumulo(P,sd):   # polvere addosso a una cosa che ne esce: sopra ha il contorno, sotto si sfalda
    m=masc(cr(P,True,3));H=gonfia(m,15,240)+rm_(13,sd)*2.6+rm_(5,sd+8)*1.3+grana_(sd+1,1.7);C=luci(H,fondi(POLV,SASSO,np.clip(.46+.3*rm_(18,sd+4),0,1)),base=.325,forza=.64,cavo=.05,seme=sd+5,viola=.16);a=np.clip(sfoca(m,1.8)*1.6-.35+.16*rm_(2.6,sd+6),0,1)*(m>.02);y0=min(y for _,y in P);y1=max(y for _,y in P);xa=min(x for x,_ in P);xb=max(x for x,_ in P);R=random.Random(sd);s=ombra(a,3,7,5,.6)+contorno(a*np.clip((y0+(y1-y0)*.45-YY)/10,0,1),5.6,sd+7)+immagine(C,a)
    for k in range(int((xb-xa)/9)):x=R.uniform(xa+6,xb-6);c=[i for i in range(int(y0),int(y1)+1) if a[i,int(x)]>.5];y=(c[-1]-R.uniform(-1,9) if R.random()<.65 else R.uniform(c[0]+6,c[-1])) if c else None;e=R.uniform(-2.5,2.5);s+=brush([(x-R.uniform(2,8),y+e),(x,y+R.uniform(-1,1)),(x+R.uniform(2,10),y-e*.6)],R.uniform(1.6,3.4),.3,.4,INK,.78) if c else ''
    def f(R):x=R.uniform(xa+5,xb-5);c=[i for i in range(int(y0),int(y1)+1) if a[i,int(x)]>.5];return (x,(c[-1]+R.gauss(0,3.5)) if c else y0+8)
    return s+granelli(int((xb-xa)*.55),f,sd+9,.8,2.4)
PARTI=[lambda i=i:petalone(i) for i in range(6)]+[secchio_dietro,testa,segni,occhi,bocca,fazzoletto,nodo,mucchio,colata,secchio,manico,scritte,lambda:foglia(0)+cumulo([(510,857),(528,844),(543,829),(555,814),(567,807),(579,812),(591,827),(606,843),(622,861),(584,864),(546,863)],1640),lambda:foglia(1)+cumulo([(594,860),(608,845),(621,826),(632,809),(644,803),(657,810),(668,827),(682,845),(694,857),(656,860),(622,861)],1650),mano]
TESTA_=(0,1,2,3,4,5,7,8,9,10,11,12);GIRO='rotate(-4 603 790)'   # la testa e' appena piegata da un lato
def fai(k):
    import pezzi;pezzi.nid[0]=8000000+k*3000;random.seed(4300+k);Q.seed(4350+k);s=PARTI[k]();return f'<g transform="{GIRO}">{s}</g>' if k in TESTA_ else s
if __name__=='__main__':
    from multiprocessing import Pool
    with Pool(4) as p:salva('strati/polverella.svg',1200,1200,''.join(p.map(fai,range(len(PARTI)),chunksize=1)))
