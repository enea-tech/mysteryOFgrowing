# I regali dei quattro della Luna: il funerale del Sole di Donna Eclissi (corteo), la bocca del Ragioniere vista da dentro (denti e luna piena), la cornice di pelle di Luna della Sarta.
# Cosimo regala le sue stelle: i disegni sono gia' in prove_luna.py. python3 premi_luna.py corteo-a|...|tutti|nomi|esporta cartella/
import sys,io,base64
from PIL import Image,ImageDraw
from semi_luna import *
from semi_luna import _n
from rilievo import rumore
from lumacosmo import riempi
from prove_luna import polare,crepe
T2=2*np.pi
# pezzi piccoli e tanti: tutto si calcola solo nella finestra che serve
_ru={}
def giro_(lo,hi,seme):   # rumore uguale in ogni verso, che si richiude su se stesso ogni 1200 px
    c=(lo,hi,seme)
    if c not in _ru:
        k=np.hypot(np.fft.fftfreq(N)[:,None]*N,np.fft.rfftfreq(N)[None]*N);a=np.fft.irfft2(np.fft.rfft2(np.random.RandomState(seme).normal(size=(N,N)))*np.exp(-(k/hi)**2)*(1-np.exp(-(k/lo)**2))/(1+k/lo)**.6,s=(N,N));_ru[c]=(a/a.std()).astype(np.float32)
    return _ru[c]
def rm_(k,seme):return np.roll(giro_(1200/k/9,1200/k/2.6,7000+int(k*10)),(seme*37%N,seme*91%N),(0,1))*.55
def fin_(m,pad=26):y,x=np.where(m>.003);return np.s_[max(0,y.min()-pad):min(N,y.max()+pad),max(0,x.min()-pad):min(N,x.max()+pad)]
def masc(Q,z=3):
    Q=np.array(Q,np.float32);x0,y0=np.clip(np.floor(Q.min(0))-1,0,N-1).astype(int);x1,y1=np.clip(np.ceil(Q.max(0))+2,1,N).astype(int);w,h=max(1,x1-x0),max(1,y1-y0);o=np.zeros((N,N),np.float32);m=Image.new('L',(w*z,h*z),0);ImageDraw.Draw(m).polygon([((x-x0)*z,(y-y0)*z) for x,y in Q],fill=255);o[y0:y0+h,x0:x0+w]=np.asarray(m.resize((w,h),Image.BOX),np.float32)/255;return o
def gonfia(m,alto,giri=900,q=4):
    f=fin_(m,12);a=m[f];h,w=a.shape;k=(max(2,w//q),max(2,h//q));a=(np.asarray(Image.fromarray((a*255).astype('uint8')).resize(k,Image.BOX),np.float32)/255>.5)*1.;a=np.pad(a,2);u=np.zeros(a.shape,np.float32)
    for _ in range(min(giri,900)):u=a*(.25*(np.roll(u,1,0)+np.roll(u,-1,0)+np.roll(u,1,1)+np.roll(u,-1,1))+.01)
    u=np.sqrt(u[2:-2,2:-2]);u=np.asarray(Image.fromarray(u.astype(np.float32)).resize((w,h),Image.BICUBIC));o=np.zeros((N,N),np.float32);u=sfoca(u,2.4);o[f]=np.maximum(0,u/max(1e-6,u.max())*alto);return o
def im_(C,m,f,filo=0):   # come «immagine», dentro la finestra
    if filo:k=(1-sm(.62,.97,sfoca(m,2)))[...,None];C=C*(1-k)+esa(INK)*k
    b=io.BytesIO();Image.fromarray((np.dstack([np.clip(C,0,1),np.clip(m,0,1)])*255).round().astype('uint8'),'RGBA').save(b,'PNG',compress_level=3);return f'<image x="{f[1].start}" y="{f[0].start}" width="{m.shape[1]}" height="{m.shape[0]}" href="data:image/png;base64,{base64.b64encode(b.getvalue()).decode()}"/>'
def posa(C,m,w=5,seme=1,om=(5,9,8,.5),f=None):
    if f is None:f=fin_(m,44);C,m=C[f],m[f]
    pi=np.zeros(m.shape+(3,),np.float32);s=''
    if om:dx,dy,sg,k=om;o=sfoca(m,sg);o=np.pad(o,((dy,0),(dx,0)),mode='edge')[:m.shape[0],:m.shape[1]]*k;s+=im_(pi+esa('#0c0514'),o,f)
    k=sfoca(m,w*.8);k=k+.35*(np.pad(k,((2,0),(2,0)),mode='edge')[:m.shape[0],:m.shape[1]]-k);v=np.clip(.13+.04*rm_(26,seme)[f],.05,.25);return s+im_(pi+esa(INK),np.clip((k-v)*9,0,1),f)+im_(C,m,f,1)
# ═══ IL FUNERALE DEL SOLE: camminano tutti verso sinistra, il Sole e' vivo e li guarda da in alto a destra
SUOLO=1112.
def lon(H,m,p,seme,w=5,om=(5,9,8,.5),caldo=1.,base=.20,**q):   # figure controluce: quasi sagome, con l'orlo di sole e un filo di notte dall'altra parte
    f=fin_(m);H,m=H[f],m[f];p=[c if isinstance(c,str) or c.ndim<3 else c[f] for c in p];H=riempi(H,m);C=luci(H,p,base=base,forza=.42,cavo=.034,bagno=.08,luc=16,viola=.10,seme=seme,grana=.008,**q);nx,ny,nz=normali(sfoca(H,1.7));k=np.clip((nx*.66-ny*.76-.30)/.42,0,1)*.80*caldo;C=1-(1-C)*(1-k[...,None]*esa('#ff9c34'))
    k=np.clip((-nx*.92-ny*.2-.45)/.4,0,1)*.30;C=1-(1-C)*(1-k[...,None]*esa('#8f86f2'));k=(sm(1010,1130,YY[f])*.42)[...,None];return posa(C*(1-k)+esa('#2c1c34')*k,m,w,seme,om,f)
def tb(P,w,p,seme,rug=1.2,wo=4,om=(4,7,6,.5),**q):   # un braccio, un manico, un nastro
    Hb,mb,t,u=tubo_h(P,w if callable(w) else (lambda t:w));return lon(np.maximum(Hb,0)+rm_(6,seme)*rug,mb,p,seme+1,wo,om,**q)
VI_,BR_,BL_,NE_=('#64527a','#2c2240','#0d0916'),('#74564c','#36262e','#120b12'),('#4c5878','#232a44','#0b0d18'),('#483e56','#1c1726','#08060d')
PE_=('#a09a80','#565048','#1b161c');LG_=('#a06c40','#54301f','#1a0d0f');ME_=('#b89058','#5c4028','#1c1012')
def figura(x,s,flip=1):return lambda P:[(x+a*s*flip,SUOLO+b*s) for a,b in P]
QT=.170   # la testa: una su sei, gente adulta
def testa(X,s,cx,cy,g,tipo,seme,pal=PE_,occhiali=0):   # profilo verso sinistra; (cx,cy) = collo, g = quanto si china
    q=QT;c_,s_=math.cos(math.radians(-g)),math.sin(math.radians(-g));R=lambda P:X([(cx+(a*c_-b*s_)*q,cy+(a*s_+b*c_)*q) for a,b in P])
    F={'lungo':[(.30,.05),(.44,-.35),(.38,-.80),(.05,-1.04),(-.28,-.98),(-.45,-.74),(-.42,-.60),(-.58,-.44),(-.78,-.30),(-.70,-.23),(-.48,-.24),(-.54,-.14),(-.47,-.06),(-.51,.06),(-.34,.17),(-.12,.10),(-.08,.40),(.28,.42)],
       'tondo':[(.34,.05),(.50,-.35),(.42,-.82),(.06,-1.02),(-.30,-.96),(-.50,-.72),(-.48,-.58),(-.62,-.46),(-.68,-.36),(-.54,-.28),(-.58,-.18),(-.52,-.10),(-.60,.04),(-.40,.22),(-.10,.18),(-.06,.42),(.32,.44)],
       'cosimo':[(.26,.05),(.42,-.38),(.40,-.86),(.10,-1.16),(-.24,-1.14),(-.46,-.88),(-.44,-.62),(-.52,-.50),(-.70,-.28),(-.54,-.20),(-.46,-.20),(-.52,-.10),(-.46,-.02),(-.54,.16),(-.50,.44),(-.40,.84),(-.30,.44),(-.20,.24),(-.08,.12),(-.06,.42),(.24,.44)]}[tipo]
    P=R(F);m=masc(cr(P,True));H=gonfia(m,s*.046,500)+rm_(5,seme)*.7;k=s*q
    solco(H,R([(-.40,-.66),(-.30,-.70),(-.16,-.64)]),k*.045,5,3,.2,.4);solco(H,R([(-.44,-.24),(-.34,-.18),(-.30,-.02)]),k*.04,5,3,.2,.4);solco(H,R([(-.46,-.10),(-.36,-.08),(-.28,-.10)]),k*.03,5,0,.1,.4)
    if tipo=='cosimo':
        for a,b in((-.44,.20),(-.36,.24),(-.28,.20)):solco(H,R([(a,b),(a-.02,b+.2),(a-.03,b+.42)]),k*.03,4,0,.2,.4)
        for b in(-.96,-.86):solco(H,R([(-.36,b+.04),(-.16,b-.05),(.06,b)]),k*.035,4,2,.2,.4)
    s0=lon(H,m,pal,seme+1,4,(3,6,6,.5),base=.27);e=1.6 if tipo=='cosimo' else 1.;E=R([(.02,-.62),(.06,-.62-.12*e),(.16*e+.02,-.60-.12*e),(.20*e,-.46),(.12,-.32),(.05,-.30),(.03,-.44)]);mo=masc(cr(E,True));Ho=gonfia(mo,s*.02,200,3);solco(Ho,R([(.07,-.60),(.13*e,-.56),(.10,-.42)]),k*.04,4,0,.3,.3);s0+=lon(Ho,mo,pal,seme+2,3,(2,4,4,.5),base=.27)
    if not occhiali:s0+=brush(R([(-.42,-.52),(-.33,-.47),(-.22,-.50)]),k*.055,.2,.3)+brush(R([(-.40,-.46),(-.32,-.41),(-.23,-.44)]),k*.03,.2,.4)
    else:
        a,b=R([(-.38,-.52)])[0];mb,r,u,v=disco(a,b,k*.13,k*.15);s0+=brush(R([(-.30,-.55),(-.10,-.57),(.10,-.55)]),k*.05,.05,.1)+posa(rampa(('#6a5a7c','#171022','#050308'),np.clip(.42-.5*v,0,1)),mb,3.4,seme+3,None)+brush([(a-k*.05,b-k*.07),(a+k*.02,b-k*.10),(a+k*.07,b-k*.05)],k*.045,.3,.3,'#ffb850',.95)
    return s0,R
def cappello(R,tipo,s,seme,pal=NE_):
    k=s*QT*1.08
    if tipo=='cilindro':C_=[(-.42,-.80),(-.46,-1.50),(-.50,-1.92),(-.06,-1.98),(.40,-1.90),(.36,-1.50),(.36,-.78)];T=[(-.72,-.76),(-.34,-.84),(.10,-.84),(.62,-.70)]
    elif tipo=='bombetta':C_=[(-.46,-.78),(-.48,-1.06),(-.32,-1.32),(-.02,-1.40),(.28,-1.30),(.44,-1.04),(.42,-.74)];T=[(-.70,-.70),(-.40,-.82),(.10,-.84),(.62,-.68)]
    else:C_=[(-.56,-.74),(-.52,-.98),(-.28,-1.16),(.10,-1.18),(.44,-1.04),(.52,-.80),(.40,-.68)];T=[(-.84,-.62),(-.62,-.72),(-.40,-.76),(-.16,-.76)]
    m=masc(cr(R(C_),True));H=gonfia(m,s*.05,500)+rm_(4,seme)*.8
    if tipo!='coppola':solco(H,R([(-.50,-.98),(0,-1.02),(.46,-.94)]),k*.03,6,0,.05,.05)
    return lon(H,m,pal,seme+1,4,(3,5,5,.5))+tb(R(T),lambda t:k*.13*(.5+.5*math.sin(math.pi*min(1,max(0,t)))**.5),pal,seme+2,.5,3.4,(2,5,4,.5))
def cappotto(X,P,pieghe,s,pal,seme,h=.12,rug=.9,tr=(),**q):
    m=masc(cr(X(P),True));H=gonfia(m,s*h,900)
    for Q,w,d,l in pieghe:solco(H,X(Q),w*s/400,d*s/400,l*s/400,.2,.2)
    return lon(H+rm_(6,seme)*rug+rm_(2,seme+3)*.35,m,pal,seme+1,6,(6,10,9,.55),**q)+''.join(tratti(X,*t,s) for t in tr)
def tratti(X,A,B,l,n,s):   # tratteggio a china: segni corti e storti lungo il lato in ombra
    o='';R=random.Random(int(A[0]*1000)+int(B[1]*1000)+n)
    for i in range(n):t=(i+.5)/n+R.uniform(-.02,.02);x,y=A[0]+(B[0]-A[0])*t,A[1]+(B[1]-A[1])*t;k=l*R.uniform(.6,1.15);o+=brush(X([(x,y),(x+k*.55,y+k*.16),(x+k,y+k*.42)]),s*.0075,.05,.8,INK,.8)
    return o
def scarpa(X,x,g,s,seme):   # la punta verso sinistra; g = tallone alzato
    P=[(x+.055,-.055-g),(x+.06,-.005-g*.8),(x-.02,.004),(x-.135,.006),(x-.150,-.018),(x-.10,-.040),(x-.03,-.070-g*.6)];m=masc(cr(X(P),True));return lon(gonfia(m,s*.03,200,3),m,NE_,seme,4,None)
def terra_(X,x0,x1,s):   # l'ombra lunga, verso di noi
    a,b=X([(x0,0),(x1,0)]);cx=(a[0]+b[0])/2;w=abs(b[0]-a[0])/2;return immagine(np.zeros((N,N,3),np.float32)+esa('#0a0610'),np.clip(np.exp(-((XX-cx+(YY-SUOLO)*.8)/w)**4-((YY-SUOLO-8)/13)**2)*.75,0,1))
def pugno(X,x,y,s,seme,pal=PE_):
    a,b=X([(x,y)])[0];mb,r,u,v=disco(a,b,s*.036,s*.032);H=np.sqrt(np.clip(1-r*r,0,1))*s*.03;H=H+np.cos(v*8.5)*2.*(u<.2);return lon(H,mb,pal,seme,3.4,(2,4,4,.5),base=.27)
def cosimo_f(x,s):
    X=figura(x,s);t=terra_(X,-.22,.22,s);t+=scarpa(X,.16,.05,s,6001)+scarpa(X,-.10,0,s,6002)
    # la pala in spalla, con un pugno di terra ancora attaccato
    L=[(.225,-1.045),(.265,-1.005),(.325,-1.035),(.40,-1.10),(.455,-1.20),(.475,-1.315),(.36,-1.285),(.265,-1.225),(.215,-1.13)];m=masc(cr(X(L),True,6));H=gonfia(m,s*.03,300);solco(H,X([(.27,-1.06),(.34,-1.15),(.41,-1.24)]),5,-9,0,.1,.5);solco(H,X([(.30,-1.20),(.36,-1.245),(.42,-1.275)]),3,5,0,.3,.3);t+=tb(X([(-.27,-.47),(.0,-.77),(.30,-1.10)]),s*.030,LG_,6003,1.4)+lon(H+rm_(9,6004)*1.6,m,('#a8a4b8','#565068','#1a1624'),6005,5)
    t+=cappotto(X,[(-.13,-.03),(-.17,-.22),(-.15,-.44),(-.175,-.60),(-.145,-.72),(-.05,-.80),(.06,-.80),(.135,-.73),(.165,-.56),(.165,-.34),(.21,-.16),(.29,-.05),(.235,-.062),(.215,-.02),(.165,-.05),(.13,-.015),(.07,-.05),(.03,-.02),(-.03,-.055),(-.07,-.02)],[([(.02,-.50),(.06,-.26),(.14,-.06)],8,15,8),([(-.08,-.52),(-.07,-.28),(-.03,-.05)],8,13,-7),([(.11,-.44),(.15,-.24),(.22,-.07)],6,10,6),([(-.13,-.70),(-.10,-.58),(-.12,-.44)],6,10,5),([(.10,-.62),(.05,-.44),(.10,-.30)],5,8,4)],s,BR_,6006,tr=[((-.165,-.30),(-.13,-.07),.05,9),((-.16,-.56),(-.15,-.44),.04,4),((.02,-.20),(.05,-.06),.045,5)])
    k=X([(-.13,-.63)])[0];t+=immagine(np.zeros((N,N,3),np.float32)+esa('#ff9a34'),np.exp(-np.hypot((XX-k[0])/(.085*s),(YY-k[1])/(.10*s))**1.6)*.78);P=X([(-.165,-.70),(-.11,-.685),(.0,-.70),(.09,-.765),(.145,-.80),(.165,-.72),(.06,-.655),(-.08,-.635),(-.18,-.67)]);m=masc(cr(P,True));t+=lon(gonfia(m,s*.03,300,3)+rm_(5,6015),m,BR_,6016,4.4);c,R=testa(X,s,-.060,-.775,7,'cosimo',6010);t+=c
    return t+tb(X([(.06,-.70),(.085,-.55),(-.02,-.47),(-.17,-.545)]),lambda t:s*(.125-.045*t+.012*math.sin(t*19)),BR_,6018,1.5,5)+tratti(X,(.03,-.54),(-.10,-.49),.03,5,s)+pugno(X,-.205,-.558,s,6020)
def mano_su(X,B,s,pal,seme):
    t=tb(X(B),lambda t:s*(.112-.040*t+.010*math.sin(t*17+seme)),pal,seme+23,1.4,5)+tratti(X,(B[1][0]-.05,B[1][1]+.02),(B[2][0]+.01,B[2][1]+.035),.028,4,s);d=np.array(B[-1])-np.array(B[-2]);d=d/np.hypot(*d);e=np.array(B[-1]);return t+tb(X([tuple(e-d*.010),tuple(e+d*.012)]),s*.070,('#b8a8a8','#6c5e6a','#2a2032'),seme+25,.3,3,None)+pugno(X,e[0]+d[0]*.034,e[1]+d[1]*.034,s,seme+27)
def uomo(x,s,tipo,capp,seme,pal,pancia=0.,occhiali=0,braccio=None,calz=NE_,ant=''):
    X=figura(x,s);b=pancia;R_=random.Random(seme);j=lambda:R_.uniform(-.010,.010);t=terra_(X,-.18,.18,s)+scarpa(X,.165,.05,s,seme)+tb(X([(.05,-.42),(.095,-.24),(.165,-.06)]),lambda t:s*(.118-.045*t+.008*math.sin(t*23)),calz,seme+1,1.2,5)+scarpa(X,-.055,0,s,seme+3)+tb(X([(-.02,-.42),(-.055,-.24),(-.045,-.035)]),lambda t:s*(.125-.045*t+.008*math.sin(t*21+1)),calz,seme+4,1.2,5)
    t+=cappotto(X,[(-.135,-.27+j()),(-.155-b,-.41),(-.145-b*.7,-.55),(-.13,-.665),(-.06,-.735),(.06,-.75),(.135,-.69),(.165,-.55),(.15,-.42),(.165,-.32),(.215,-.225),(.165,-.245+j()),(.150,-.205),(.105,-.245+j()),(.08,-.215),(.03,-.255+j()),(-.01,-.225),(-.05,-.265+j()),(-.09,-.235)],[([(-.03,-.50),(-.02,-.38),(-.03,-.25)],7,12,6),([(.07,-.52),(.075,-.38),(.10,-.24)],7,12,6),([(-.10-b*.6,-.48),(-.09-b*.4,-.38),(-.09,-.26)],6,9,-5),([(.12,-.46),(.13,-.36),(.17,-.24)],5,10,5),([(-.11-b*.6,-.60),(-.08,-.56),(-.10,-.50)],5,8,4)],s,pal,seme+6,tr=[((-.15-b,-.44),(-.13,-.28),.045,7),((.03,-.40),(.04,-.27),.04,5)])
    for i,y in enumerate((-.585,-.495,-.405)):mb,rr,u,v=disco(*X([(-.095-b*(.62+.16*i),y)])[0],s*.013,s*.015);t+=lon(np.sqrt(np.clip(1-rr*rr,0,1))*4,mb,ME_,seme+9+i,2,None)
    P=X([(-.155,-.705),(-.085,-.675),(.0,-.685),(.06,-.735),(.115,-.765),(.140,-.70),(.05,-.635),(-.07,-.615),(-.15,-.645)]);m=masc(cr(P,True));t+=lon(gonfia(m,s*.028,300,3)+rm_(5,seme)*.8,m,pal,seme+13,4.4);c,R=testa(X,s,-.062,-.725,3,tipo,seme+15,PE_,occhiali);t+=c+(cappello(R,capp,s,seme+19) if capp else '')
    if ant:t+=ant
    if braccio:t+=mano_su(X,braccio,s,pal,seme)
    return t
def bara(cx,cy,r):   # la bara del Sole: tonda, di legno, con le assi a raggi e il suo viso intagliato che dorme
    s='';R=random.Random(66)
    for k in range(13):
        a=-1.50+k*T2/13+R.uniform(-.07,.07);l=r*R.uniform(.44,.60)*(1.1 if k%2 else .9);w=r*R.uniform(.19,.24);f=lambda d,o:polare(a,d,cx+math.cos(a+1.571)*o,cy+math.sin(a+1.571)*o);q=R.uniform(-6,6);P=[f(r*.8,-w),f(r*1.06,-w*1.02),f(r+l*.62,-w*.60),f(r+l,q),f(r+l*.60,w*.64),f(r*1.06,w*1.0),f(r*.8,w)]
        m=masc(P);H=np.clip(sfoca(m,3)*2-1,0,1)*13;u=(XX-cx)*-math.sin(a)+(YY-cy)*math.cos(a);H=H+np.cos(u/3.1+rm_(26,6100+k)*1.4)*1.3;s+=lon(H,m,LG_,6110+k,5,(4,8,7,.6));x,y=f(r*1.10,0);mb,rr,_u,_v=disco(x,y,5.5,5.5);s+=lon(np.sqrt(np.clip(1-rr*rr,0,1))*7,mb,ME_,6130+k,2.4,None)
    m,rr,u,v=disco(cx,cy,r,r);H=np.sqrt(np.clip(1-rr*rr,0,1))*r*.40+np.cos(XX/3.6+rm_(34,6141)*1.8)*1.1
    for x in(-.62,-.22,.20,.60):solco(H,[(cx+x*r,cy-r),(cx+x*r+3,cy),(cx+x*r-2,cy+r)],3.2,7,0,.02,.02)
    bozza(H,cx,cy+.02*r,.10*r,.26*r,13);bozza(H,cx,cy+.20*r,.17*r,.09*r,10)
    li=''
    for q in(-1,1):   # intaglio: ogni segno e' un solco con dentro l'inchiostro
        X=lambda P:[(cx+q*a*r,cy+b*r) for a,b in P];bozza(H,cx+q*.34*r,cy-.07*r,.20*r,.11*r,12)
        for Q,w,d in(([(.13,-.06),(.24,.04),(.40,.05),(.56,-.07)],6,13),([(.11,-.22),(.24,-.36),(.42,-.40),(.62,-.27)],7,12),([(.15,-.10),(.30,-.16),(.50,-.12)],3.4,7),([(.03,.33),(.16,.29),(.34,.36),(.50,.30),(.56,.18)],8,14),([(.05,.41),(.20,.40),(.36,.47),(.48,.44)],5,10),([(.64,.08),(.62,.28),(.50,.46)],4,8),([(.09,-.12),(.085,.08),(.15,.20)],4,9)):solco(H,X(Q),w,d,4,.15,.3);li+=brush(X(Q),w*.75,.15,.4,'#1c0c0c',.92)
        for j in range(5):Q=[(.19+j*.082,.04-abs(j-2)*.008),(.175+j*.098,.13-abs(j-2)*.012)];li+=brush(X(Q),4.2,.05,.8,'#1c0c0c',.92)
    for Q,w in(([(cx-.20*r,cy+.60*r),(cx,cy+.565*r),(cx+.20*r,cy+.60*r)],6),([(cx-.12*r,cy+.70*r),(cx,cy+.72*r),(cx+.12*r,cy+.70*r)],3.4),([(cx-.30*r,cy-.54*r),(cx,cy-.60*r),(cx+.32*r,cy-.55*r)],4.4),([(cx-.22*r,cy-.67*r),(cx,cy-.71*r),(cx+.24*r,cy-.68*r)],3.6)):solco(H,Q,w,10,3,.2,.2);li+=brush(Q,w*.7,.2,.3,'#1c0c0c',.9)
    s+=lon(H,m,('#b87c48','#643a24','#200f10'),6142,7,(6,11,9,.65),base=.27)+li
    m2=np.clip((1.-rr)*r+.5,0,1)*np.clip((rr-.895)*r+.5,0,1);H2=np.sqrt(np.clip(1-((rr-.948)/.053)**2,0,1))*8;a=np.arctan2(v,u);H2=H2+5*np.exp(-((np.mod(a/T2*26,1)-.5)*T2/26*r/4.2)**2-((rr-.948)*r/4.2)**2);return s+lon(H2,m2,ME_,6144,4,(2,4,4,.55),base=.24)
def ombrello(X,s,bx,by,R_,g,seme,pal=NE_,mano=None):   # parasole da lutto: spicchi tesi, orlo a smerli, puntale. (bx,by) = dove l'asta entra nella cupola
    a=math.radians(g);c_,s_=math.cos(a),math.sin(a);G=lambda P:X([(bx+(u*c_-v*s_)*R_,by+(u*s_+v*c_)*R_) for u,v in P]);t=''
    if mano:t+=tb(X([mano,((mano[0]+bx)/2+.004,(mano[1]+by)/2),(bx,by-.02)]),s*.020,LG_,seme,.8,3.4)
    n=6;b=[]
    for i in range(n):
        u0,u1=-1+2*i/n,-1+2*(i+1)/n;y=lambda u:.10*(1-u*u);b+=[(u0,y(u0)),((u0*2+u1)/3,y((u0*2+u1)/3)-.075),((u0+u1*2)/3,y((u0+u1*2)/3)-.075)]
    b.append((1,0));su=[(math.cos(q)*1.0,-math.sin(q)*.70) for q in np.linspace(.10,math.pi-.10,15)];P=G(b)+G(su)[0:];m=masc(P);H=gonfia(m,s*R_*.34,900)
    for i in range(1,n):u=-1+2*i/n;solco(H,G([(u,.09*(1-u*u)),(u*.90,-.30),(u*.52,-.58),(0,-.70)]),3.6*s/400,11*s/400,0,.02,.02)
    for i in range(n):u=-1+2*(i+.5)/n;q=G([(u*.86,-.26)])[0];bozza(H,q[0],q[1],s*R_*.13,s*R_*.26,5)
    t+=lon(H+rm_(5,seme+1)*.6,m,pal,seme+2,6,(5,10,9,.55));t+=tb(G([(0,-.68),(0,-.80),(.005,-.90)]),lambda q:s*.022*(1-.6*q),ME_,seme+4,.4,3,None)
    return t+''.join(brush(G([(u,.09*(1-u*u)),(u+R_*.02,.09*(1-u*u)+.09)]),3.6*s/400,.05,.7) for u in(-1+2*i/n for i in range(n+1)))   # le nappine
def velo_(X,s,P,pie,seme,viso=0):   # crespo nero: si vede attraverso, poco
    m=masc(cr(X(P),True));H=gonfia(m,s*.05,600)
    for Q,w,d in pie:solco(H,X(Q),w*s/400,d*s/400,4*s/400,.1,.1)
    H=riempi(H+rm_(4,seme)*.6,m);C=luci(H,NE_,base=.22,forza=.42,cavo=.034,bagno=.1,luc=14,viola=.12,seme=seme+1,grana=.012);nx,ny,nz=normali(sfoca(H,1.7));k=np.clip((nx*.66-ny*.76-.30)/.42,0,1)*.75;C=1-(1-C)*(1-k[...,None]*esa('#ff9c34'));or_=sfoca(m,5);o=contorno(m,3.4,seme+2)+immagine(C,m*np.clip(.72+.28*sm(.95,.6,or_)+.08*rm_(3,seme+3)-(.40*np.exp(-np.hypot((XX-X([(-.15,0)])[0][0])/(.10*s),(YY-X([(0,-.86)])[0][1])/(.12*s))**2) if viso else 0),0,1))
    Q=cr(X(P),True,6);L=[at(Q,t) for t in np.linspace(.36,.97,44)];return o+brush(L,3.2,.05,.05,'#b9a6c4',.42)+''.join(f'<circle cx="{x:.1f}" cy="{y-4:.1f}" r="2.300" fill="#cbb8d2" opacity=".5"/>' for x,y in L)   # il bordo di pizzo
def prefica(x,s,seme,pal,ombr=0,fazz=0):   # chi piange di mestiere
    X=figura(x,s);t=terra_(X,-.26,.26,s)+scarpa(X,-.14,0,s,seme)
    t+=cappotto(X,[(-.20,-.01),(-.19,-.18),(-.13,-.38),(-.115,-.50),(-.15,-.60),(-.13,-.70),(-.06,-.76),(.05,-.765),(.115,-.69),(.12,-.54),(.13,-.40),(.22,-.20),(.32,-.03),(.27,-.045),(.235,.0),(.18,-.035),(.13,.004),(.08,-.03),(.03,.0),(-.02,-.03),(-.07,.004),(-.12,-.025),(-.16,.0)],[([(-.04,-.46),(-.09,-.24),(-.12,-.02)],8,14,7),([(.02,-.46),(.03,-.24),(.05,-.03)],8,15,7),([(.08,-.46),(.13,-.24),(.20,-.03)],8,14,7)],s,pal,seme+2);c,R=testa(X,s,-.06,-.755,15,'tondo',seme+5);t+=c
    if fazz:t+=tb(X([(.03,-.68),(-.02,-.54),(-.16,-.60),(-.185,-.76)]),lambda t:s*(.092-.036*t),pal,seme+14,1.2,5);F=[(-.255,-.86),(-.19,-.875),(-.165,-.82),(-.18,-.74),(-.215,-.68),(-.245,-.74),(-.23,-.80)];m=masc(cr(X(F),True));H=gonfia(m,9,160,3);solco(H,X([(-.21,-.85),(-.205,-.78),(-.215,-.70)]),4,6,3,.2,.3);t+=lon(H,m,('#f0e4d4','#a898a4','#443850'),seme+16,3.4,base=.34)+pugno(X,-.19,-.775,s,seme+17)
    t+=velo_(X,s,[(-.188,-.850),(-.155,-.905),(-.10,-.945),(-.01,-.945),(.07,-.90),(.115,-.80),(.16,-.64),(.22,-.46),(.30,-.32),(.25,-.30),(.20,-.265),(.15,-.31),(.10,-.30),(.07,-.50),(.03,-.645),(-.03,-.625),(-.07,-.655),(-.12,-.60),(-.16,-.625),(-.205,-.60),(-.200,-.70),(-.222,-.772)] if not fazz else [(-.150,-.90),(-.09,-.955),(.0,-.95),(.075,-.90),(.12,-.79),(.17,-.62),(.26,-.45),(.36,-.35),(.30,-.335),(.25,-.285),(.19,-.325),(.12,-.32),(.08,-.52),(.04,-.69),(-.03,-.80),(-.09,-.865)],[([(.0,-.93),(.07,-.72),(.16,-.34)],5,8),([(.05,-.89),(.12,-.66),(.24,-.34)],5,8),([(-.05,-.93),(.0,-.84),(.05,-.68)],4,6)]+([([(-.10,-.93),(-.155,-.80),(-.165,-.64)],3.4,5),([(-.07,-.94),(-.085,-.78),(-.10,-.65)],3.4,6)] if not fazz else []),seme+20,not fazz)
    if ombr:t+=ombrello(X,s,.045,-1.07,.37,13,seme+24,mano=(-.13,-.57))+tb(X([(.06,-.68),(.05,-.53),(-.12,-.56)]),lambda t:s*(.092-.036*t),pal,seme+30,1.2,5)+pugno(X,-.135,-.575,s,seme+32)
    return t
def signore(x,s,seme):   # e' venuto al funerale del Sole con gli occhiali da sole
    X=figura(x,s);return uomo(x,s,'tondo','bombetta',seme,VI_,.085,1,((.05,-.64),(.06,-.50),(-.05,-.455),(-.125,-.49)),BR_,ombrello(X,s,.10,-1.17,.37,17,seme+30,('#5a3c50','#281622','#0c060c'),(-.165,-.44)))
def girasole(cx,cy,r,seme):
    s='';R=random.Random(seme)
    for g in range(2):
        for k in range(11):
            a=k*T2/11+g*.29+R.uniform(-.1,.1);l=r*(1.-.18*g)*R.uniform(.90,1.08);P=[polare(a-.34,r*.34,cx,cy),polare(a-.20,l*.70,cx,cy),polare(a+R.uniform(-.06,.06),l,cx,cy),polare(a+.20,l*.70,cx,cy),polare(a+.34,r*.34,cx,cy)];s+=shape(P,('#b4701c','#d8922c')[g],f'stroke="{INK}" stroke-width="2.200"')+brush([polare(a,r*.42,cx,cy),polare(a,l*.80,cx,cy)],2.,.1,.7,'#5c2a10',.8)
    mb,rr,u,v=disco(cx,cy,r*.46,r*.46);return s+lon(np.sqrt(np.clip(1-rr*rr,0,1))*r*.3+np.cos(u*11)*np.cos(v*11)*2.,mb,('#7a4a2c','#3a2018','#12080a'),seme,3,(2,3,3,.5))
def corona_(x,s,seme):   # regge la corona di girasoli infilata al braccio
    X=figura(x,s);t=uomo(x,s,'lungo','cilindro',seme,BL_,0.,0,None);cx,cy=X([(-.03,-.40)])[0];r=.235*s;m,rr,u,v=disco(cx,cy,r+15,r+15);d=np.abs(np.hypot(XX-cx,YY-cy)-r);an=np.arctan2(YY-cy,XX-cx);m=np.clip(17+4*np.sin(an*19)-d+.5,0,1);H=np.sqrt(np.clip(1-(d/21)**2,0,1))*16+np.sin(an*46+d*.4)*2.2;t+=lon(H,m,('#6a7a4a','#2e3c26','#0e140e'),seme+30,5)
    for q,P in((0,[(cx-6,cy+r),(cx-22,cy+r+22),(cx-12,cy+r+38),(cx-30,cy+r+56)]),(1,[(cx+8,cy+r),(cx+24,cy+r+18),(cx+20,cy+r+34),(cx+40,cy+r+50)])):t+=tb(P,lambda t:19-3*t,('#7a4a78','#38203c','#120a16'),seme+34+q,.6,4)
    for k in range(8):a=-1.2+k*T2/8+(.1 if k%2 else -.05);t+=girasole(cx+math.cos(a)*r,cy+math.sin(a)*r,(37,31)[k%2],seme+40+k)
    t+=tb(X([(.06,-.66),(.09,-.565),(.02,-.525),(-.045,-.585)]),lambda t:s*(.112-.036*t),BL_,seme+60,1.4,5);return t+pugno(X,-.065,-.605,s,seme+62)
def gallo(x,s,seme):   # senza il Sole e' rimasto senza lavoro: chiude il corteo col fiocco nero
    X=figura(x,s);t=terra_(X,-.24,.30,s);RO=('#a0562c','#54241a','#1a0a0c');TA=('#4a7478','#1c3040','#080e16');GI=('#c89a4c','#6e4820','#22120c');R=random.Random(9)
    for k,(P,w) in enumerate((([(.16,-.52),(.32,-.78),(.52,-.82),(.66,-.62),(.70,-.40)],.060),([(.16,-.50),(.34,-.68),(.52,-.68),(.62,-.50),(.63,-.30)],.060),([(.16,-.55),(.28,-.86),(.46,-.95),(.60,-.84),(.68,-.68)],.055),([(.17,-.48),(.34,-.58),(.48,-.55),(.55,-.40),(.54,-.22)],.056),([(.16,-.46),(.32,-.50),(.44,-.44),(.48,-.30),(.46,-.14)],.052))):
        Hb,mb,tt,u=tubo_h(X(P),lambda t,w=w:s*w*2*(.55+.65*math.sin(math.pi*min(1,t*1.1)))*(1-.35*t));H=np.maximum(Hb,0)*.6-5*np.exp(-(u/.10)**2)+np.sin(np.abs(u)*7-tt*70)*1.2;t+=lon(H,mb,TA,seme+k*2,4.4,(5,8,7,.5))
    for a,g in((.055,0),(-.075,1)):   # le zampe: una alzata a meta' passo
        Q=[(a+.03,-.34),(a+.02,-.20),(a+(.05 if g else .015),-.10),(a+(-.02 if g else 0),-.02)];t+=tb(X(Q),lambda t:s*(.075*(1-t)**1.6+.030),GI,seme+20+g,.8,4,(3,5,4,.5));x0,y0=Q[-1]
        for dx,dy in((-.13,.012),(-.10,-.018),(.085,.010)):t+=tb(X([(x0,y0),(x0+dx*.5,y0-.016),(x0+dx,y0+dy)]),lambda t:s*(.028-.016*t),GI,seme+24+int(dx*100)%9,.4,3.4,None)
        t+=tb(X([(a+.03,-.09),(a+.075,-.10),(a+.105,-.125)]),lambda t:s*(.024-.018*t),GI,seme+36+g,.3,3,None)
    P=[(-.20,-.54),(-.245,-.44),(-.20,-.31),(-.06,-.225),(.10,-.245),(.215,-.36),(.27,-.54),(.17,-.585),(.05,-.57),(-.01,-.64),(-.07,-.74),(-.11,-.84),(-.20,-.86),(-.245,-.78),(-.24,-.66)];m=masc(cr(X(P),True));H=gonfia(m,s*.12,900)
    for i in range(7):   # penne a scaglie sul petto e sull'ala
        for j in range(6):a,b=-.19+j*.055+(i%2)*.027,-.49+i*.036;q=X([(a-.02,b),(a,b+.022),(a+.024,b)]);solco(H,q,3,5,2,.1,.1)
    t+=lon(H,m,fondi(RO,GI,sm(.60,.80,-(YY-SUOLO)/s)),seme+40,6)
    al=[(-.09,-.47),(.02,-.50),(.14,-.47),(.26,-.36),(.20,-.335),(.08,-.32),(-.03,-.35)];m=masc(cr(X(al),True));H=gonfia(m,s*.05,400)
    for i in range(6):solco(H,X([(-.04+i*.035,-.46+i*.012),(.05+i*.035,-.41+i*.012),(.13+i*.022,-.335)]),4,8,2,.3,.05)
    t+=lon(H,m,fondi(RO,TA,sm(.0,.18,(XX-x)/s)),seme+42,5)
    for i in range(11):   # la collana di penne lunghe
        a=-.235+i*.021;t+=tb(X([(a*.62-.065,-.80+abs(i-5)*.004),(a*.9-.03,-.69),(a*1.25+.03,-.55+abs(i-5)*.008+R.uniform(-.02,.02))]),lambda t:s*.036*(1-.80*t**2),GI,seme+50+i*2,.5,2.8,(2,4,4,.45))
    # la testa china, la cresta afflosciata, i bargigli
    for k,(P,w) in enumerate((([(-.12,-.93),(-.13,-1.01),(-.20,-1.04),(-.255,-.985)],.055),([(-.16,-.92),(-.185,-.99),(-.25,-1.00),(-.295,-.935)],.055),([(-.20,-.90),(-.235,-.95),(-.285,-.945),(-.315,-.89)],.046),([(-.255,-.80),(-.27,-.74),(-.262,-.68)],.055),([(-.225,-.80),(-.232,-.74),(-.222,-.70)],.048))):t+=tb(X(P),lambda t,w=w:s*w*(.75+.55*math.sin(math.pi*min(1,t*1.15)))*(1-.3*t),('#c0444a','#6c1a28','#230810'),seme+80+k*2,1.,3.8,(3,5,4,.5))
    T=[(-.10,-.80),(-.075,-.88),(-.11,-.94),(-.18,-.945),(-.24,-.915),(-.275,-.86),(-.262,-.81),(-.21,-.78)];m=masc(cr(X(T),True));t+=lon(gonfia(m,s*.05,300)+rm_(5,seme+91)*1.2,m,('#b8604a','#642a26','#200c10'),seme+92,4.4,base=.26)
    B=[(-.262,-.885),(-.31,-.865),(-.365,-.80),(-.375,-.765),(-.32,-.785),(-.268,-.815)];m=masc(cr(X(B),True));H=gonfia(m,s*.028,160,3);solco(H,X([(-.262,-.838),(-.31,-.822),(-.365,-.775)]),3.6,7,0,.1,.1);t+=lon(H,m,GI,seme+94,4)
    a,b=X([(-.205,-.868)])[0];mb,rr,u,v=disco(a,b,s*.027,s*.027);t+=posa(rampa(('#ffd070','#c07020','#3a1608'),np.clip(.9-rr*.5,0,1)),mb,3.6,seme+95,None)+f'<circle cx="{a-1:.1f}" cy="{b+2:.1f}" r="{s*.013:.1f}" fill="#100a10"/>'+brush(X([(-.245,-.88),(-.205,-.898),(-.165,-.872)]),s*.026,.2,.2,'#3a1418')+brush(X([(-.215,-.838),(-.228,-.80),(-.222,-.77)]),s*.014,.1,.1,'#cfe2f4',.9)   # una lacrima
    for q in(-1,1):   # il fiocco nero
        F=[(-.155,-.665),(-.155+q*.055,-.735),(-.155+q*.125,-.725),(-.155+q*.118,-.655),(-.155+q*.055,-.625)];m=masc(cr(X(F),True));H=gonfia(m,s*.03,200,3);solco(H,X([(-.155+q*.02,-.668),(-.155+q*.06,-.68),(-.155+q*.095,-.69)]),4,8,3,.1,.4);t+=lon(H,m,('#5c5074','#231c30','#0a0710'),seme+96+q,4)+tb(X([(-.155,-.65),(-.155+q*.03,-.58),(-.155+q*.05,-.50)]),lambda t:s*(.040+.018*t),('#5c5074','#231c30','#0a0710'),seme+101+q,.6,3.6)
    mb,rr,u,v=disco(*X([(-.155,-.662)])[0],s*.03,s*.034);return t+lon(np.sqrt(np.clip(1-rr*rr,0,1))*10,mb,('#5c5074','#231c30','#0a0710'),seme+103,3.6)
def suolo():   # polvere e crateri accesi di taglio; si ripete ogni 1200 px, quasi piatto: ci si cammina sopra
    y=SUOLO-9+2.2*np.sin(XX*T2/1200*2+1)+1.4*np.sin(XX*T2/1200*7+2)+giro_(30,90,6503)*.5;m=np.clip(YY-y+.5,0,1);H=giro_(8,30,6504)*3.4+giro_(40,130,6505)*.8+26*sm(0,60,YY-y)
    for x,yy,a,b in((150,1160,74,14),(420,1146,40,7),(640,1172,92,15),(905,1150,52,9),(1080,1170,60,11)):H=crat(H,x,yy,a,b,.5)
    C=luci(H,('#a8785c','#4e3448','#150d1a'),base=.27,forza=.55,cavo=.03,seme=6500,grana=.01);nx,ny,nz=normali(sfoca(H,1.2));k=(np.clip((nx*.66-ny*.76-.12)/.5,0,1)*.65+.75*np.exp(-((YY-y-3)/4.5)**2))[...,None];C=1-(1-C)*(1-k*esa('#ff9c34'));f=sm(30,92,YY-y)[...,None];return contorno(m*sm(1199,1170,YY),5,6501)+immagine(C*(1-f)+esa('#0c0713')*f,m)
def corteo_a():
    s=cosimo_f(190,408);S_=372;ys=SUOLO-.775*S_
    s+=uomo(494,S_*.97,'tondo','coppola',6200,NE_,0,braccio=None)+uomo(1006,S_*.98,'lungo','bombetta',6230,NE_,0,braccio=None)
    s+=tb([(392,ys-14),(700,ys-20),(1096,ys-10)],15,LG_,6260,1.);s+=bara(742,ys-166,136)
    for q in(-1,1):   # le funi che la tengono su
        for a,b in((.95,1.32),(1.18,1.62)):P=[(742+q*136*math.sin(a),ys-166+136*math.cos(a)*-1*-1),(742+q*136*(a+b)/2,ys-70),(742+q*136*b,ys-14)];s+=tb(P,lambda t:9.5+1.6*abs(math.sin(t*40)),('#c8b088','#705a48','#261a22'),6262+int(a*9)+q,.4,3.4,(2,4,4,.5))
    P=[(604,ys-24),(880,ys-24),(890,ys+2),(876,ys+20),(610,ys+20),(596,ys+2)];m=masc(cr(P,True,4));H=np.clip(sfoca(m,5)*2-1,0,1)*20+np.cos(YY/2.6+rm_(34,6263)*1.5)*1.2;s+=lon(H,m,LG_,6264,6)
    G=((452,S_,6280,BL_),(1056,S_*1.01,6310,BR_));s+=uomo(*G[0][:2],'lungo','bombetta',*G[0][2:],.02)+uomo(*G[1][:2],'tondo','coppola',*G[1][2:],.05)+tb([(356,ys+16),(700,ys+10),(1122,ys+16)],18,LG_,6270,1.2,5)
    return s+''.join(mano_su(figura(x,k),((.05,-.63),(.05,-.485),(-.10,-.50),(-.165,-.665)),k,p,e) for x,k,e,p in G)
def corteo_b():return prefica(262,376,6350,NE_,0,1)+prefica(134,392,6400,VI_,1)+signore(476,384,6450)+corona_(742,410,6550)+gallo(968,318,6650)
# ═══ LA LUNA PIENA VISTA DA DENTRO LA BOCCA DEL RAGIONIERE: denti sotto, denti sopra, e fuori la notte. Le due file si ripetono ogni 1200 px
def per(seme,lo=2,hi=90,n=0,vert=0):return giro_(lo,hi,seme)*.55
def orlo_luna(C,H,su,f,forza=1.):   # luce della luna da fuori: accende gli orli che guardano verso il cielo
    nx,ny,nz=normali(sfoca(H,1.5));k=np.clip((.86-nz)/.5,0,1)*np.clip(.38-ny*su*.85,0,1)*forza;C=1-(1-C)*(1-np.clip(k,0,1)[...,None]*esa('#ffe3a6'));return C
def lum(H,m,p,seme,su,w=5,om=(4,9,8,.5),base=.22,forza=1.,**q):
    f=fin_(m,48);H,m=H[f],m[f];p=[c if isinstance(c,str) or c.ndim<3 else c[f] for c in p];H=riempi(H,m);d=dict(forza=.46,cavo=.036,bagno=.35,luc=20,viola=.10,grana=.008);d.update(q);return posa(orlo_luna(luci(H,p,base=base,seme=seme,**d),H,su,f,forza),m,w,seme,om,f)
SM_,TR_=('#b7a27c','#5c4434','#170e12'),('#fff3cc','#e2b469','#74431f')   # smalto controluce: scuro dove e' spesso, d'ambra dove passa la luna
def zanna(x,y,w,h,cu,su,seme,tipo=0):   # su=1: punta in alto; cu = quanto si piega; tipo: 0 canino, 1 incisivo a tre lobi, 2 premolare con le cuspidi
    G=lambda P:[(x+a*w+cu*h*b*b,y-su*b*h) for a,b in P]
    P={0:[(-.50,-.06),(-.52,.16),(-.44,.42),(-.30,.68),(-.14,.90),(.0,1.0),(.10,.90),(.28,.66),(.43,.40),(.52,.16),(.50,-.06)],1:[(-.42,-.08),(-.46,.30),(-.50,.64),(-.47,.86),(-.30,.90),(-.20,.84),(-.10,.98),(.08,1.0),(.20,.86),(.32,.91),(.47,.84),(.50,.62),(.45,.30),(.42,-.08)],2:[(-.52,-.06),(-.56,.24),(-.50,.46),(-.36,.52),(-.28,.44),(-.14,.80),(.02,1.0),(.14,.80),(.28,.42),(.40,.48),(.52,.36),(.55,.18),(.52,-.06)]}[tipo]
    m=masc(cr(G(P),True,9));H=gonfia(m,min(w,h)*.42,900);t=np.clip((y-YY)*su/h,-.1,1.05);R=random.Random(seme)
    solco(H,G([(-.22,.02),(-.24,.36),(-.10,.74)]),w*.045,w*.07,4,.1,.4);solco(H,G([(.24,.0),(.22,.34),(.10,.66)]),w*.04,w*.06,-4,.1,.4)
    for k in range(3):a=R.uniform(-.3,.3);b=R.uniform(.1,.5);solco(H,G([(a,b),(a+R.uniform(-.06,.06),b+.14),(a+R.uniform(-.08,.08),b+.26)]),2.,5,0,.1,.7)
    H=H+rm_(9,seme)*1.3*(1-t)+rm_(4,seme+1)*.6;f=fin_(m);so=np.zeros((N,N),np.float32);so[f]=1-H[f]/max(1,H[f].max())
    p=tinge(SM_,TR_,np.clip(.02+.62*sm(.25,1.05,t)+.62*so**1.5+.10*rm_(20,seme+2),0,1));p=tinge(p,('#8a7040','#4a3420','#140c0c'),sm(.30,.02,t+.07*rm_(12,seme+3))*.8);s=lum(H,m,p,seme+4,su,6,(6,9,9,.55) if su>0 else (6,12,9,.55))
    for k in range(2):a=R.uniform(-.24,.24);b=R.uniform(.28,.6);s+=brush(G([(a,b),(a+R.uniform(-.07,.07),b+.12),(a+R.uniform(-.09,.09),b+.24)]),2.6,.1,.8,'#3a2016',.7)
    return s
# x, larghezza, altezza, piega, tipo
DG=((96,150,176,.05,2),(246,136,226,.08,2),(392,122,430,.14,0),(500,72,150,.02,1),(580,76,166,-.02,1),(660,74,158,.03,1),(738,70,142,-.03,1),(852,124,404,-.13,0),(994,140,222,-.07,2),(1130,122,168,-.04,2))
DS=((70,126,150,.03,2),(206,146,214,.07,2),(338,130,430,.12,0),(452,74,138,.03,1),(536,80,160,-.02,1),(622,82,168,.02,1),(706,74,140,-.03,1),(800,116,300,-.08,0),(930,140,216,-.07,2),(1082,146,180,-.03,2))
def gola(D,y0,su,seme):   # la gengiva: sale a punta tra un dente e l'altro, bagnata, con le radici che gonfiano sotto
    X=XX[0];L=[(D[i][0]+D[i][1]/2+D[(i+1)%len(D)][0]+(1200 if i==len(D)-1 else 0)-D[(i+1)%len(D)][1]/2)/2 for i in range(len(D))];R=random.Random(seme);o=np.zeros(N,np.float32)
    dp=lambda c:np.minimum(np.abs(X-c),np.minimum(np.abs(X-c-1200),np.abs(X-c+1200)))
    for c in L:o+=R.uniform(26,42)*np.exp(-(dp(c)/R.uniform(15,21))**2)
    for x,w,h,c,t in D:o-=(9 if t==1 else 15)*np.exp(-(dp(x)/(w*.42))**2)
    y=y0-su*(o+6*np.sin(X*T2/1200*2+seme))[None,:];d=(YY-y)*su+per(seme,6,60,40)*1.6;m=np.clip(d+.5,0,1);H=30*(1-np.exp(-np.maximum(d,0)/13))-.055*np.maximum(d,0)
    for x,w,h,c,t in D:H=H+(w*.15)*np.exp(-(dp(x)/(w*.40))**2)[None,:]*np.exp(-((d-74)/62)**2)
    H=H+per(seme+1,3,14)*9*sm(6,60,d)+per(seme+2,30,110)*1.0+4.5*np.sin(d/9.5+per(seme+5,3,12)*2.6)*np.exp(-((d-118)/34)**2);ve=np.exp(-(per(seme+3,5,16)/.030)**2)*sm(20,56,d)*sm(.05,.5,per(seme+6,3,9));H=H+3.6*ve
    p=tinge(('#d88a86','#7c2c3c','#1c0812'),('#a05a78','#4a1c38','#12060e'),np.clip(.35+.45*per(seme+4,2,9),0,1));p=tinge(p,('#f0b4a0','#a85050','#30101a'),sm(22,2,d)*.8);p=tinge(p,('#8a4a86','#3c1a44','#10060f'),ve*.7)
    C=luci(H,p,base=.23,forza=.52,cavo=.036,bagno=.65,luc=22,viola=.12,seme=seme,grana=.008);C=orlo_luna(C,H,su,None,1.25);k=sm(70,190,d)[...,None];return C*(1-k)+esa('#0c0610')*k,m,d
def bagn(P,w,op=.55):return brush(P,w,.10,.10,'#dfe6ee',op)+brush([(x-w*.16,y) for x,y in P],w*.30,.1,.2,'#ffffff',min(1,op+.3))   # un filo di bava
def goccia_(x,y,r):mb,rr,u,v=disco(x,y,r,r*1.35);return im_(np.zeros((N,N,3),np.float32)[fin_(mb)]+esa('#e6ecf2'),(mb*np.clip(.30+.7*rr**2,0,1)*.8)[fin_(mb)],fin_(mb))+f'<circle cx="{x-r*.3:.1f}" cy="{y-r*.4:.1f}" r="{r*.24:.1f}" fill="#fff"/>'
COSE=1
def denti_giu():
    y0=1010;s=''.join(zanna(x,y0+34,w,h+34,c,1,6700+i*9,t) for i,(x,w,h,c,t) in sorted(enumerate(DG),key=lambda q:-abs(q[1][0]-600)))
    # una cravatta a righe, rimasta impigliata al canino: manca un collega
    C,mg,d=gola(DG,y0,1,6800)
    def stoffa(P,h,se,giro=0,pie=()):
        m=masc(cr(P,True,8));H=gonfia(m,h,400);u=XX*.62+YY*.78+(8*np.sin(XX/17)+giro);[solco(H,*q) for q in pie];k=np.clip(np.sin(u*T2/46)*5+.5,0,1);return lum(H+np.cos(u*T2/5.6)*.35+rm_(4,se)*.5,m,fondi(('#8a3a4c','#44182a','#14070e'),('#ccb074','#6e5634','#20140f'),k),se+1,1,4.6,(6,10,8,.6),bagno=.1)
    tie=stoffa([(864,866),(884,862),(880,900),(872,960),(858,1016),(846,1010),(852,940)],8,6824,9)+stoffa([(790,806),(822,824),(858,826),(888,812),(900,820),(902,842),(872,858),(830,858),(792,840),(782,822)],13,6820,0,[([(796,826),(840,843),(892,830)],4,8,5,.1,.3)])+stoffa([(886,856),(908,850),(922,900),(944,980),(960,1050),(950,1088),(926,1122),(896,1088),(880,1046),(876,960),(872,900)],17,6826,14,[([(892,862),(900,940),(916,1070)],4,9,6,.1,.4),([(908,862),(924,960),(938,1040)],3.4,7,-4,.1,.4)])+stoffa([(868,820),(892,812),(914,824),(916,850),(900,872),(876,872),(860,850)],17,6822,5,[([(876,824),(884,846),(882,868)],4,8,4,.2,.3),([(904,822),(900,846),(894,868)],3.4,7,-3,.2,.3)])
    s+=posa(C,mg,6,6811,None,np.s_[0:N,0:N])+(tie if COSE else '')
    # un bottone, tra due denti
    if COSE:
        x,y=318,944;mb,rr,u,v=disco(x,y,30,28);H=np.where(rr>.72,9*np.sqrt(np.clip(1-((rr-.86)/.15)**2,0,1)),2.)+rm_(5,6830)*.4;s+=lum(H,mb,('#c8b8a0','#6a584c','#1e1418'),6831,1,4.4,(4,7,6,.6));s+=''.join(f'<ellipse cx="{x+a}" cy="{y+b}" rx="3.800" ry="3.600" fill="#0c0610"/>' for a in(-8,8) for b in(-7,7))+brush([(x-8,y-7),(x+8,y+7)],3.2,.05,.05,'#7a3044')+brush([(x+8,y+7),(x+22,y+34),(x+10,y+66)],3,.05,.6,'#7a3044')
    s+=bagn([(470,900),(474,930),(470,962)],5)+bagn([(776,890),(772,926),(778,962)],5)+goccia_(1062,958,8)
    return s
def denti_su():
    y0=172;s=''.join(zanna(x,y0-34,w,h+34,c,-1,6900+i*9,t) for i,(x,w,h,c,t) in sorted(enumerate(DS),key=lambda q:-abs(q[1][0]-560)))
    # un modulo infilzato sul canino: righe e caselle, niente parole
    s+=foglio_()+punta_su() if COSE else '';C,mg,d=gola(DS,y0,-1,7000);s+=posa(C,mg,6,7011,(0,9,10,.6),np.s_[0:N,0:N])
    s+=bagn([(774,466),(777,530),(774,604)],6)+goccia_(774,620,11)+bagn([(536,328),(538,350),(535,378)],4)+goccia_(535,386,6.5);return s
def foglio_():
    P=[(288,330),(330,322),(372,326),(410,316),(456,322),(500,312),(508,372),(500,430),(512,492),(506,560),(516,622),(488,640),(440,632),(404,644),(352,634),(300,646),(282,634),(290,560),(280,490),(290,420),(282,372)];m=masc(cr(P,True,8));a=np.abs(XX-398-.03*(YY-480));b=np.abs(YY-478+.05*(XX-400));H=gonfia(m,5,200,3)*.5+.10*np.minimum(a,60)+.09*np.minimum(b,70)+7*np.sin(XX/70+YY/150+1)+5*np.sin(YY/64-XX/120)
    for Q,h in(([(286,364),(318,340),(340,324)],5),([(510,596),(486,612),(470,638)],5),([(298,600),(330,560),(396,480)],2.2),([(400,476),(450,420),(502,380)],2.2)):solco(H,Q,2.6,7,h,.05,.1)
    s=lum(H+rm_(3,7030)*.25,m,tinge(('#ece2c8','#9a8c80','#30263a'),('#c8a070','#7a5640','#2a1c24'),np.clip(rm_(60,7032)*1.2-.5,0,1)*.8),7031,-1,5,(8,14,10,.6),base=.34,bagno=.03,forza=.6);R=random.Random(5)
    for i in range(7):
        y=370+i*37;x0,x1=316,R.uniform(420,482);s+=brush([(x0+34,y),((x0+x1)/2,y-3+2*math.sin(i)),(x1,y+2)],4.2,.02,.2,'#2c2034',.8);s+=f'<rect x="{x0}" y="{y-9}" width="16" height="15" fill="none" stroke="#2c2034" stroke-width="2.800" transform="rotate({R.uniform(-4,4):.1f} {x0} {y})"/>'+(brush([(x0+2,y-2),(x0+6,y+5),(x0+19,y-14)],3.8,.1,.3,'#a02838') if i in(0,1,3,4) else '')
    return s
def punta_su():   # la punta del canino che buca il foglio: lo strappo si apre a petali
    x,w,h,c,t=DS[2];z=zanna(x,172-34,w,h+34,c,-1,6918,t);bu=[(322,470),(342,452),(334,432),(356,440),(372,418),(384,438),(408,428),(406,448),(432,458),(412,472),(418,492),(396,488),(372,496),(350,484),(334,492)]
    s=shape(cr(bu,True,2),'#120a18')+''.join(brush(P,4.4,.1,.8) for P in([(410,434),(432,416),(442,390)],[(424,460),(452,470),(472,492)],[(372,424),(376,404),(370,384)],[(330,476),(314,490),(306,512)]))
    s+=immagine(np.zeros((N,N,3),np.float32)+esa('#1c1026'),sfoca(masc([(350,470),(410,470),(404,560),(392,626),(376,560)]),9)*.42)   # l'ombra del dente sulla carta
    return s+f'<clipPath id="pnt"><path d="M338 456L352 450L372 446L394 448L412 456L440 480L470 720H290Z"/></clipPath><g clip-path="url(#pnt)">{z}</g>'+immagine(np.zeros((N,N,3),np.float32)+esa('#120a18'),masc([(336,440),(414,440),(410,500),(342,500)])*sm(500,452,YY)*.75*masc(cr(bu,True,2)))
def luna_piena():   # piena, gialla, e gia' assaggiata: i segni dei canini e una fila di incisivi
    m,r,u,v=disco(600,600,430,430);m=np.clip((sfoca(m,3)+.015*rm_(60,7101)-.5)*7+.5,0,1);H=np.sqrt(np.clip(1-np.minimum(r,1)**2,0,1))*250*(m>.02)+giro_(4,16,7102)*3.4+(giro_(20,60,7103)*1.0+giro_(90,240,7104)*.30)*sm(-1.2,.8,giro_(3,9,7110));ma=sm(-.2,.9,giro_(3,9,7105)+.5*giro_(12,40,7111)*.4-.8*np.hypot(u+.28,v-.02)+.55)
    for x,y,a,b in((410,400,84,72),(560,300,40,34),(770,350,64,54),(880,520,44,48),(330,620,52,58),(470,650,34,30),(690,560,96,86),(560,800,74,62),(780,780,58,50),(400,840,38,34),(690,930,46,30),(880,690,30,32),(620,440,26,22),(300,490,24,26),(500,500,22,20)):H=crat(H,x,y,a*(.94+.12*((x*7+y)%5)/5),b,1.25)
    for x,y,a,b in((912,392,46,40),(930,810,44,40)):H=crat(H,x,y,a,b,2.6);H=H-60*np.exp(-np.hypot((XX-x)/(a*.62),(YY-y)/(b*.62))**4)
    cre=[([(912,392),(850,410),(800,470),(730,480)],8),([(912,392),(890,300),(820,250)],7),([(930,810),(880,800),(840,850),(760,860)],8),([(930,810),(930,730),(950,650)],7)]
    for P,w in cre:solco(H,P,w,20,8,.03,.7)
    for i in range(6):a=-.27+i*.118;x,y=600+math.cos(a)*(376-abs(i-2.5)*6),600+math.sin(a)*(376-abs(i-2.5)*6);H=crat(H,x,y,19,23,2.);H=H-34*np.exp(-np.hypot((XX-x)/13,(YY-y)/16)**4)   # il morso degli incisivi
    p=tinge(('#fff4cc','#e0b464','#6a4028'),('#c0a988','#735c50','#2c1f2c'),ma*.72);p=tinge(p,('#fffbe6','#f4d48c','#9a6a3c'),sm(.2,1.8,giro_(3,12,7106))*.5);C=luci(H,p,base=.40,forza=.52,cavo=.040,seme=7107,grana=.006,viola=.10);k=np.clip(1-r,0,1)[...,None];C=C*(1-.30*(1-k)**5);s=posa(C,m,8,7108,None)
    return immagine(np.zeros((N,N,3),np.float32)+esa('#ffd98a'),np.clip(np.exp(-(np.maximum(0,np.hypot(XX-600,YY-600)-424)/66)**1.1)*.62,0,1)*sm(598,470,np.maximum(np.abs(XX-600),np.abs(YY-600))))+s+''.join(brush(P,w*.8,.03,.8,'#3a1c14',.9) for P,w in cre)+''.join(f'<ellipse cx="{x}" cy="{y}" rx="{a}" ry="{b}" fill="#1c0e14" opacity=".88"/>' for x,y,a,b in((912,392,25,22),(930,810,24,22)))+''.join(f'<ellipse cx="{600+math.cos(-.27+i*.118)*(376-abs(i-2.5)*6):.0f}" cy="{600+math.sin(-.27+i*.118)*(376-abs(i-2.5)*6):.0f}" rx="9" ry="12" fill="#1c0e14" opacity=".8"/>' for i in range(6))+bagn([(908,410),(902,470),(908,540),(900,600)],9,.5)+goccia_(899,616,13)+bagn([(926,828),(918,872),(922,926)],8,.5)+goccia_(922,940,11)+tratti_l()
def tratti_l():   # tratteggio che segue il bordo in ombra
    o='';R=random.Random(12)
    for q,n,op in((.975,34,.6),(.945,24,.45),(.915,15,.32)):
        for i in range(n):a=1.35+(i-n/2)*.052+R.uniform(-.015,.015);l=R.uniform(.045,.075);o+=brush([polare(a,430*q,600,600),polare(a+l*.5,430*(q-.004),600,600),polare(a+l,430*(q-.014),600,600)],3.2,.1,.7,'#3a1c14',op)
    return o
# ═══ LA CORNICE DELLA SARTA: pelle di Luna tagliata a mano, ripiegata e cucita. Tre per tre: i lati si ripetono (S3 = 400)
def giro3(b,r=60):   # distanza dal quadrato stondato (b dal bordo) e posto lungo il giro
    c=600;h=c-b-r;x,y=np.abs(XX-c)-h,np.abs(YY-c)-h;return np.hypot(np.maximum(x,0),np.maximum(y,0))+np.minimum(np.maximum(x,y),0)-r
def lato_(q,t,b):   # punto a distanza b dal bordo, t lungo il lato q (0 su, 1 destra, 2 giu', 3 sinistra)
    return [(t,b),(1200-b,t),(1200-t,1200-b),(b,1200-t)][q]
def lista_():   # la striscia di pelle: orlo di fuori tagliato storto, orlo di dentro ripiegato
    on=10*giro_(6,12,7201)*.6+4*giro_(18,34,7202)*.6;return -giro3(34,110)+on+4,giro3(352,24)+3*giro_(5,12,7203)*.5
def cucita():   # sul sito e' larga 26 pixel: tutto grosso, come cucito con lo spago
    d0,d1=lista_();m=np.clip(np.minimum(d0,d1)+.5,0,1);R=random.Random(72);q=np.minimum(d0,d1)
    H=52*(1-np.exp(-np.maximum(d0,0)/26))+44*(1-np.exp(-np.maximum(d1,0)/20))-20*np.exp(-((d1-78)/12)**2)+15*np.exp(-((d1-104)/20)**2)+giro_(4,12,7204)*8+giro_(14,40,7205)*2.6+giro_(60,160,7206)*.6
    for x,y,a,b in((500,128,50,44),(660,196,30,27),(1080,560,48,54),(1004,700,28,32),(560,1080,54,46),(716,1010,28,25),(118,640,46,52),(196,480,28,30)):H=crat(H,x,y,a,b,1.2)
    pu=[(lato_(k,t-20+R.uniform(-5,5),358+R.uniform(-3,6)),lato_(k,t+20+R.uniform(-5,5),226+R.uniform(-10,10))) for k in range(4) for t in(458,592,718)]+[((600+a*258,600+b*258),(600+a*340+c,600+b*340-c)) for a,b,c in((-1,-1,8),(1,-1,-6),(1,1,6),(-1,1,-8))]
    for a,b in pu:H=H-30*np.exp(-np.hypot((XX-b[0])/20,(YY-b[1])/20)**2);solco(H,[b,((a[0]*.3+b[0]*.7),(a[1]*.3+b[1]*.7))],6,12,0,.1,.9)
    p=tinge(('#dcd6c4','#86827a','#221d2a'),('#c0b28e','#6e6250','#1c1620'),np.clip(.4+.5*giro_(2,6,7207),0,1));p=tinge(p,('#b0a0c4','#5a4e72','#17111f'),sm(.3,1.6,giro_(2,5,7208))*.6);p=tinge(p,('#f4ecd8','#b4a896','#3a303a'),sm(22,4,q)*.6)
    C=luci(H,p,base=.34,forza=.60,cavo=.042,bagno=.16,luc=16,viola=.16,seme=7209,grana=.006);s=posa(C,m,12,7210,(8,16,14,.6),np.s_[0:N,0:N])
    for i,(a,b) in enumerate(pu):s+=filo_([a,tuple((np.array(a)+b)/2+R.uniform(-7,7)),b],37,7300+i*2,(8,13,10,.65),7)
    return s+bottone_(168,168)+falce_(1026,176)+toppa_(1030,1030)+ago_()
def lon_c(H,m,p,seme,w=5,om=(5,9,8,.5),base=.30,**q):
    f=fin_(m,44);H,m=H[f],m[f];p=[c if isinstance(c,str) or c.ndim<3 else c[f] for c in p];H=riempi(H,m);d=dict(forza=.52,cavo=.040,bagno=.2,luc=18,viola=.12,grana=.006);d.update(q);return posa(luci(H,p,base=base,seme=seme,**d),m,w,seme,om,f)
def filo_(P,w,seme,om=(3,6,5,.55),bo=2.8):Hb,mb,t,u=tubo_h(P,lambda t:w*(.70+.30*math.sin(math.pi*min(1,max(0,t)))**.5));n=sum(math.dist(*q) for q in zip(P,P[1:]))/w*3.3;return lon_c(np.maximum(Hb,0)*1.1+np.sin(t*n+u*2.4)*w*.10,mb,('#fbeecb','#c4a470','#3c2820'),seme,bo,om)
def bottone_(x,y):   # un cratere vero, staccato e usato da bottone
    mb,r,u,v=disco(x,y,130,126);mb=np.clip((sfoca(mb,3)+.05*giro_(10,24,7401)-.5)*6+.5,0,1);H=np.where(r<1.1,50*np.exp(-((r-.80)/.17)**2)+26*np.exp(-(r/.22)**2)+8,0)+giro_(12,40,7402)*2.4;s=lon_c(H,mb,tinge(('#dcd4c0','#827c76','#1e1a26'),('#bcae8c','#6e604c','#1a141c'),np.clip(.4+.5*giro_(4,12,7403),0,1)),7404,11,(10,18,14,.7),base=.34)
    fo=[(x-32,y-30),(x+34,y-32),(x+31,y+33),(x-34,y+31)];s+=''.join(f'<ellipse cx="{a}" cy="{b}" rx="16" ry="15" fill="#0c0812"/>' for a,b in fo);return s+filo_([fo[0],(x+1,y-4),fo[2]],25,7406,bo=5)+filo_([fo[1],(x-1,y+2),fo[3]],25,7408,bo=5)
def falce_(x,y):   # un ritaglio a falce, applicato
    P=[polare(a,134,x,y) for a in np.linspace(-2.38,1.98,18)]+[polare(a,100,x-50,y-6) for a in np.linspace(1.55,-1.96,16)];m=masc(cr(P,True,6));H=gonfia(m,46,400,3)+giro_(10,34,7411)*2.4
    for a,b,c in((x+82,y+26,20),(x+36,y+100,14),(x+52,y-86,15)):H=crat(H,a,b,c,c*.9,1.1)
    s=lon_c(H,m,('#ffe6a0','#b88e44','#38241e'),7412,10,(9,16,12,.65),base=.36)
    for i,a in enumerate((-1.95,-1.15,-.35,.45,1.25)):s+=filo_([polare(a,152,x,y),polare(a+.07,108,x,y)],20,7414+i*2,(4,7,6,.55),4.6)
    return s
def toppa_(x,y):   # una toppa quadra di notte con un pianeta ad anello
    P=[(x-128,y-116),(x-40,y-130),(x+60,y-122),(x+130,y-128),(x+136,y-20),(x+126,y+70),(x+132,y+130),(x+20,y+124),(x-70,y+134),(x-130,y+122),(x-124,y+16)];m=masc(cr(P,True,10));H=gonfia(m,26,300,3)*.8+np.cos(XX/5.4+giro_(6,20,7431)*.6)*1.3+np.cos(YY/5.4+giro_(6,20,7432)*.6)*1.3+giro_(6,16,7433)*3.;s=lon_c(H,m,('#8c86cc','#3a3468','#100c1e'),7434,10,(9,16,13,.7),base=.34)
    s+=''.join(brush([(x+a,y+b),(x+a+R*.9,y+b+20)],5,.05,.8,'#9a96d4',.85) for a,b,R in((-128,40,-13),(-129,70,-17),(132,-80,14),(130,20,16),(-50,130,-8)))
    A=[(x+92*math.cos(a)-20*math.sin(a)*.2,y+34*math.sin(a)-34*math.cos(a)) for a in np.linspace(.1,6.18,26)];K=filo_(A[12:]+A[:1],13,7436,(3,5,4,.5),4);s+=filo_(A[:14],13,7437,(3,5,4,.5),4) if 0 else K;mb,r,u,v=disco(x,y,52,50);H=np.sqrt(np.clip(1-r*r,0,1))*38+np.cos(u*13+v*4)*2.6;s+=lon_c(H,mb,('#ffe098','#cc8c38','#46201a'),7438,7,(5,10,8,.6),base=.36)+filo_(A[:14],13,7439,(3,5,4,.5),4)
    for i,(t,q) in enumerate([(t,q) for q in range(4) for t in(-70,60)]):c,sg=((1,0),(0,1),(-1,0),(0,-1))[q],((0,-1),(1,0),(0,1),(-1,0))[q];a=(x+c[0]*t+sg[0]*150,y+c[1]*t+sg[1]*150);b=(x+c[0]*(t+10)+sg[0]*98,y+c[1]*(t+10)+sg[1]*98);s+=filo_([a,b],20,7442+i*2,(4,7,6,.55),4.6)
    return s
def ago_():   # l'ago e' ancora infilato: la Sarta non ha finito
    s=filo_([(92,1080),(60,1010),(92,936),(170,944),(180,1010),(120,1070),(128,1140),(220,1146),(262,1080),(330,1052)],19,7470,(5,9,7,.6),5)
    Hb,mb,t,u=tubo_h([(52,1150),(130,1066),(208,990)],lambda t:44*(1-.12*t));H=np.maximum(Hb,0)*1.3-24*np.exp(-(u/.34)**2)*sm(.42,.32,t)*sm(.06,.14,t);s+=lon_c(H,mb,('#ffffff','#9498b0','#20202e'),7472,9,(9,15,11,.7),bagno=.8,base=.34)+brush([(72,1129),(106,1092)],16,.2,.2,'#0c0812')
    Hb,mb,t,u=tubo_h([(248,950),(296,902),(352,844)],lambda t:40*(1-t)**.8+3);s+=lon_c(np.maximum(Hb,0)*1.3,mb,('#ffffff','#9498b0','#20202e'),7474,9,(9,15,11,.7),bagno=.8,base=.34)
    return s+''.join(brush([(x-32,y-32),(x+3,y),(x+32,y+33)],17,.3,.3,'#0c0812',.92) for x,y in((214,984),(242,956)))
def nudi(f):
    global COSE
    COSE=0;s=f();COSE=1;return s
PL={'corteo-a':corteo_a,'corteo-b':corteo_b,'suolo':suolo,'denti-giu':lambda:nudi(denti_giu),'denti-su':lambda:nudi(denti_su),'denti-giu-c':denti_giu,'denti-su-c':denti_su,'luna-piena':luna_piena,'cucita':cucita}
def esporta(S):
    def scuro(i,k=.60):   # controluce: il corpo del dente va in ombra, l'orlo resta acceso
        a=np.asarray(i,np.float32).copy();l=(a[...,:3]@np.array([.3,.6,.1],np.float32))/255;a[...,:3]*=(k+(1-k)*sm(.62,.93,l))[...,None]*np.array([.97,.96,1.06],np.float32);return Image.fromarray(np.clip(a,0,255).astype('uint8'),'RGBA')
    from PIL import Image
    A=lambda n:Image.open(f'strati/pr-{n}.png').convert('RGBA');L=Image.LANCZOS;K=lambda *a:print(*a)
    o=Image.new('RGBA',(2400,1200));o.paste(A('corteo-a'),(0,0));o.paste(A('corteo-b'),(1200,0));o.crop((0,430,2400,1150)).resize((1440,432),L).save(S+'pr-corteo.webp',quality=84,method=6)
    A('suolo').crop((0,1080,1200,1200)).resize((720,72),L).save(S+'pr-suolo.webp',quality=84,method=6)
    scuro(A('denti-giu').crop((0,560,1200,1200))).resize((960,512),L).save(S+'pr-denti-giu.webp',quality=82,method=6);scuro(A('denti-su').crop((0,0,1200,660))).resize((960,528),L).save(S+'pr-denti-su.webp',quality=82,method=6);A('luna-piena').resize((560,560),L).save(S+'pr-lunapiena.webp',quality=86,method=6)
    o=Image.new('RGBA',(480,304));o.paste(scuro(A('denti-su-c').crop((240,280,540,660))).resize((240,304),L),(0,0));o.paste(scuro(A('denti-giu-c').crop((700,800,1000,1180))).resize((240,304),L),(240,0));o.save(S+'pr-impigliati.webp',quality=86,method=6)
    a=np.asarray(A('cucita'),np.float32).copy();k=np.linspace(0,1,36)[None,:,None];pm=a.copy();pm[...,:3]*=pm[...,3:]/255   # i lati si ripetono: la fine sfuma nell'inizio
    for g in range(2):
        for q in(0,800):r=np.s_[q:q+400,764:800];t=np.s_[q:q+400,364:400];pm[r]=pm[r]*(1-k)+pm[t]*k
        pm=pm.transpose(1,0,2)
    pm[...,:3]=np.where(pm[...,3:]>0,pm[...,:3]*255/np.maximum(pm[...,3:],1e-3),0);Image.fromarray(np.clip(pm,0,255).astype('uint8'),'RGBA').resize((288,288),L).save(S+'pr-cucita.webp',quality=90,method=6)
if __name__=='__main__':
    if sys.argv[1]=='esporta':esporta(sys.argv[2]);sys.exit()
    if sys.argv[1]=='nomi':print(*PL);sys.exit()
    for n in sys.argv[1:] if sys.argv[1]!='tutti' else PL:random.seed(6000);_n[0]=6000000+list(PL).index(n)*10000;salva(f'strati/pr-{n}.svg',1200,1200,PL[n]())
