# Ninfea Miope: vive in un copertone, porta due fondi di bottiglia legati col fil di ferro e continua a non vedere niente
from scultura import *
from rilievo import masc,gonfia,bozza,lin
import sys
from finitura import sfoca as _sf
CX,CY,SF,CF=600,1036,.31,.951   # il copertone sta per terra (sul molo): centro, e quanto lo si guarda dall'alto
mondo=lambda x,Y,z:(CX+x,CY-Y*CF+z*SF,z*CF+Y*SF)   # x a destra, Y in alto, z verso chi guarda
RC,RA,RB,YW=350,60,72,104
pw=lambda v,e:np.sign(v)*np.abs(v)**e
def copertone(S):
    N0=int(2*np.pi*(RC+RA)*G*1.35);ns=int(560*G*1.3);T=tile(1.3,3,3,200);u=np.linspace(0,2*np.pi,40001);pr=np.c_[RA*pw(np.cos(u),.62),RB*pw(np.sin(u),.66)];l=np.r_[0,np.cumsum(np.hypot(*np.diff(pr,axis=0).T))];s=np.interp(np.linspace(0,l[-1],ns),l,u)   # passi uguali lungo il profilo
    for c in np.array_split(np.linspace(0,2*np.pi,N0),10):
        c=np.r_[c,c[-1]+(c[1]-c[0])] ;th,ss=np.meshgrid(c,s,indexing='ij');co,si=np.cos(ss),np.sin(ss);R=RC+RA*pw(co,.62);Y=RB+RB*pw(si,.66)
        # battistrada: tasselli consumati; fianco: cordoni e tacche; e qualche botta
        fu=sm(.55,.80,co);y=(Y-RB)/RB;k=th*46/(2*np.pi)+.32*np.abs(y)*2;t=np.abs(np.mod(k,1)-.5)*2;can=np.maximum(sm(.70,.86,t)*sm(.16,.26,np.abs(y)),sm(.10,.035,np.abs(np.abs(y)-.18)));us=.75+.35*samp(T,th*160,y*60+200)
        fi=sm(.70,.92,np.abs(si))*(1-fu);r_=(R-RC)/RA;co_=.55*np.cos(r_*17)*sm(1,.8,np.abs(r_));ta=sm(.42,.55,np.abs(np.mod(th*120/(2*np.pi),1)-.5)*2)*sm(.13,.05,np.abs(r_-.52))
        d=-7.5*fu*can*np.clip(us,.3,1.1)+fi*(1.3*co_+1.6*ta)+.34*samp(T,th*110,ss*40)+.05*samp(T,th*900,ss*380)
        nx_,ny_=pw(co,1.38),pw(si,1.34);q=np.hypot(nx_,ny_)+1e-6;R=R+d*nx_/q;Y=Y+d*ny_/q;X_,Y_,D_=mondo(R*np.cos(th),Y,R*np.sin(th));S.mesh(X_,Y_,D_,1,1,can*fu+2*fi,th,due=False,Nn=orienta(X_,Y_,D_,nx_/q,ny_/q,th))
def orienta(X,Y,D,nr,ny,th):   # normale vera, girata verso fuori
    P=np.dstack([X,Y,D]).astype(np.float32);N_=norm3(np.cross(np.gradient(P,axis=0),np.gradient(P,axis=1)));e=np.dstack([nr*np.cos(th),-ny*CF+nr*np.sin(th)*SF,nr*np.sin(th)*CF+ny*SF]);return N_*np.sign((N_*e).sum(-1).mean())
def su_gomma(R):   # quanto e' alta la gomma a quella distanza dal centro
    k=np.abs((R-RC)/RA);return RB+RB*np.clip(1-np.clip(k,0,1)**(2/.62),0,1)**.33
def acqua(S):
    y=np.linspace(-300,300,int(620*G*.6));x=np.linspace(-300,300,int(620*G*1.4));z,x=np.meshgrid(y,x,indexing='ij');ok=np.hypot(x,z)<RC-RA+26
    h=.9*np.cos(np.hypot(x-8,(z-12))/9.5)*np.exp(-np.hypot(x-8,z-12)/70);X,Y,D=mondo(x,np.where(ok,YW+h,-900),z);D=np.where(ok,D,-1e5);S.mesh(X,Y,D,2,2,x,z)
def foglia(S,oid,xc,zc,r,gira,alza,seme,taglio=.20):   # foglia galleggiante: disco con lo spacco, orlo che si alza, si appoggia sulla gomma
    R=np.random.default_rng(seme);f=R.uniform(0,6.3,6);nr,na=int(r*G*2.5),int(6.3*r*G*1.5);u,a=np.meshgrid(np.linspace(0,1,nr),np.linspace(taglio,2*np.pi-taglio,na),indexing='ij')
    k=np.minimum(a-taglio,2*np.pi-taglio-a);spa=(1-.86*np.exp(-k/.10)*0)*sm(-.02,.30,k)**.35;rr=r*u*(1+.030*np.sin(a*5+f[0])+.022*np.sin(a*9+f[1])+.012*np.sin(a*17+f[2]))*(.80+.20*spa)
    x,z=xc+rr*np.cos(a+gira),zc+rr*np.sin(a+gira);W=np.hypot(x,z);or_=u**7
    Y=YW+2.2+alza*or_*(1+.45*np.sin(a*4+f[3])+.35*np.sin(a*7+f[4]))+2.2*u*np.sin(a*3+f[5])*u;ap=YW+2+(2*RB+8-YW-2)*sm(RC-RA-74,RC-22,W)-np.clip(W-RC-RA*.45,0,400)**1.35*.16
    g=sm(RC-RA-74,RC-RA-10,W);Y=Y*(1-g)+(ap+alza*.6*or_*(np.sin(a*4+f[3])+.5)+1.5*np.sin(a*3+f[5])*u)*g
    ve=np.abs(np.mod(a*11/np.pi+.5,1)-.5)*2;Y=Y+1.5*(sm(.0,.22,ve)-1)*(1-u*.55)*sm(.03,.12,u)-3.2*np.exp(-(u/.10)**2)+.35*np.sin(u*40+3*np.sin(a*22))*.6
    X,Y_,D=mondo(x,Y,z);S.mesh(X,Y_,D,3,oid,u,ve+10*np.floor(a*11/np.pi+.5))
# ═══ il fiore ═══
CFI=np.array((604,436,70.));AX=norm3(np.array((-.10,-.20,.97)));E1=norm3(np.cross(np.array((0,1.,0)),AX));E2=np.cross(AX,E1)
LARG=np.array(cr([(0,.40),(.10,.52),(.28,.80),(.48,1.0),(.66,.95),(.80,.72),(.90,.44),(.97,.17),(1,.0)],False,8))
def petalo(S,oid,a,L,W,r0,b0,b1,coppa,seme,f0=-14,torce=0.,mat=4,piega=0.):
    R=np.random.default_rng(seme);f=R.uniform(0,6.3,6);nu,nv=int(L*G*1.55),int(W*2*G*1.6);u=np.linspace(0,1,nu);v=np.linspace(-1,1,nv);be=np.radians(b0+(b1-b0)*u**1.25);du=L/(nu-1);ro=r0+np.cumsum(np.cos(be))*du;fo=f0+np.cumsum(np.sin(be))*du
    w=W*np.interp(u,LARG[:,0],LARG[:,1]);sb=piega*L*.10*np.sin(u*2.6)*u;U,V=np.meshgrid(u,v,indexing='ij');w=w[:,None];wv=w*V*(1+.03*np.sin(U*13+f[0]+V)+.018*np.sin(U*29+f[1]))
    c=coppa*w*(np.abs(V)**2.1)*(1-.35*U)*sm(.02,.42,U)+w*torce*V*U+1.9*np.sin(U*9+f[2]+V*2.2)*np.abs(V)**2+w*.06*np.sin(V*5.5+f[3])*(U)-w*.10*np.exp(-(V/.10)**2)*(1-U)**.6
    ve=.55*np.cos(V*w*1.05+.8*np.sin(U*6+f[4]))*(1-np.abs(V)**4);c=c+ve*.55
    ro,fo,be=ro[:,None],fo[:,None],be[:,None];ro_=ro-c*np.sin(be);fo_=fo+c*np.cos(be);ca,sa=math.cos(a),math.sin(a);t=wv+sb[:,None];pa=ro_*ca-t*sa;pb=ro_*sa+t*ca;gi=np.clip(pb,0,None)**1.5*.0;P=CFI+pa[...,None]*E1+(pb+gi)[...,None]*E2+fo_[...,None]*AX;S.mesh(P[...,0],P[...,1],P[...,2],mat,oid,U,V)
def fiore(S):
    R=random.Random(12);oid=20
    for nn,L,W,r0,b0,b1,cop,off,mat in((9,300,66,84,16,-10,.30,.12,5),(10,272,64,92,34,2,.36,.42,4),(9,214,56,104,56,20,.42,.05,4)):
        for i in range(nn):
            a=2*math.pi*(i+off)/nn+R.gauss(0,.055);s_=math.sin(a);l=L*R.uniform(.90,1.07)*(1-.10*max(0,s_));gi=max(0,s_)**2;petalo(S,oid,a,l*(1-.06*gi),W*R.uniform(.90,1.10),r0+58*gi*(b0>40)+16*gi,(b0+R.gauss(0,4))*(1-.42*gi),b1+R.gauss(0,7)-14*max(0,s_),cop*R.uniform(.8,1.2),oid,f0=(-50+22*gi if b0>40 else -92+26*gi if b0>20 else -116),torce=R.gauss(0,.12),mat=mat,piega=R.gauss(0,.55));oid+=1
# ═══ la faccia (rilievo): la polpa del fiore, che strizza gli occhi da una vita ═══
FX,FY,FR=602,440,math.radians(-5)
FS=1.10;fp=lambda x,y:(FX+(x*math.cos(FR)-y*math.sin(FR))*FS,FY+(x*math.sin(FR)+y*math.cos(FR))*FS);fP=lambda L:[fp(*p) for p in L]
TE=[(4,-186),(84,-172),(136,-118),(152,-40),(150,44),(136,112),(96,168),(34,200),(-30,200),(-92,170),(-134,112),(-150,40),(-152,-40),(-132,-120),(-80,-172)]
OC=((-66,-30,41),(66,-37,40))
def solco(H,P,w,h,lab=0,a=.3,b=.4,lw=1.5):   # come quello di rilievo.py, ma le punte sfumano: la piega non finisce con uno scalino
    s,d,t,z=lin(P,w*(4+3*lw));k=sm(0,1,np.minimum(t/a,(1-t)/b));H[s]-=h*np.exp(-(d/w)**2)*k
    if lab:H[s]+=abs(lab)*np.exp(-((d*z*np.sign(lab)-w*1.9*lw)/(w*1.5*lw))**2)*k
def faccia():
    m=masc(cr(fP(TE),True));H=gonfia(m,128);b=lambda x,y,rx,ry,h,r=0,e=2.:bozza(H,*fp(x,y),rx*FS,ry*FS,h,r+math.degrees(FR),e);s=lambda P,*k,**q:solco(H,fP(P),*k,**q)
    b(0,-120,92,46,12);b(-66,-78,56,20,20,-6);b(68,-86,56,19,22,8)          # fronte, arcate: una piu' su dell'altra
    for x,y,a in OC:b(x,y+2,a*1.35,38,-36);b(x,y+1,a*.98,26,32,e=2.6)
    b(-2,-20,16,56,18);b(-4,24,22,40,26);b(-6,52,31,26,40,e=2.4);b(-35,60,17,15,22);b(24,60,17,15,22)   # naso grosso, a patata
    b(-88,34,40,30,20,20);b(90,30,40,30,20,-20);b(-98,96,34,44,22,12);b(98,92,34,44,22,-12);b(-60,86,20,34,-12,20);b(58,84,20,34,-12,-20)
    b(-4,112,58,30,18);b(-4,105,44,9,9);b(-4,126,40,10,14);b(-4,143,40,9,-9);b(-4,168,42,24,24);b(-2,86,9,13,-6)
    s([(-54,122),(-34,115),(-14,113),(-4,115),(8,112),(28,113),(50,121)],4.5,15,4,.2,.2)
    s([(-54,120),(-62,130),(-64,142)],5,11,0,.3,.6);s([(50,119),(58,129),(61,140)],5,11,0,.3,.6)
    s([(-44,58),(-62,84),(-76,112),(-78,140)],7,17,5,.5,.5);s([(34,58),(54,82),(70,108),(73,136)],7,17,-5,.5,.5)
    s([(-15,-64),(-19,-48),(-14,-30)],6,13,-4);s([(12,-66),(17,-50),(12,-32)],6,13,4);s([(-1,-74),(0,-60),(-2,-46)],4,7,0)
    for y,k in((-112,1),(-130,.8),(-146,.55)):s([(-84*k,y+8),(-44*k,y-2),(-8,y+5),(40*k,y-4),(86*k,y+3)],5,8*k,5)
    for x,y,a in OC:
        g=-1 if x<0 else 1;s([(x-g*a*1.1,y+3),(x-g*a*.5,y-15),(x+g*a*.2,y-18),(x+g*a*1.0,y-8),(x+g*a*1.35,y+3)],4,11,4*g);s([(x-g*a*1.05,y+9),(x-g*a*.3,y+22),(x+g*a*.6,y+21),(x+g*a*1.25,y+8)],4.5,9,-5*g);s([(x-g*a*.8,y+22),(x,y+35),(x+g*a*.9,y+29)],5,8,-5*g)
        for q in range(4):s([(x+g*(a*1.35),y-4+q*6),(x+g*(a*1.35+16),y-10+q*9),(x+g*(a*1.35+32),y-13+q*13)],3,5.5,0,.2,.6)
    for x in(-38,-24,-10,3,16,30):s([(x*.9,88),(x*1.02,107)],3.6,2.0,0,.6,.2)
    r=np.random.default_rng(5).standard_normal((1200,1200)).astype(np.float32);H=H+_sf(r,14)*22+_sf(r,4)*2.4
    return np.where(m>.02,H,0),m
def stami(S):   # gli stami nascono dalla pelle, sopra e ai lati, a ciuffi, e si arricciano
    R=random.Random(31);oid=60;Dm=S.D.reshape(n,n)
    for giro,(q,nn,l0) in enumerate(((.985,34,66),(.90,30,84),(.80,17,92))):
        for i in range(nn):
            a=math.radians(166+(i+.5+R.uniform(-.34,.34))*208/nn);k=q*R.uniform(.96,1.02);x,y=fp(150*k*math.cos(a),186*k*math.sin(a));z=float(Dm[int(y*G),int(x*G)])-15
            if min(math.hypot(150*k*math.cos(a)-u,186*k*math.sin(a)-w)-r for u,w,r in LE)<13:continue
            l=l0*R.uniform(.62,1.2);d=np.array((math.cos(a),math.sin(a)*1.05,0));g=R.gauss(0,.55);t_=np.array((-d[1],d[0],0));p=np.array((x,y,z));la=abs(math.cos(a))**4;al=(.30,.55,.80)[giro]*(1+.9*la)
            if la>.72:continue
            P=[p,p+d*l*.20+np.array((0,0,l*.40*al*1.6)),p+d*l*.60+t_*g*l*.18+np.array((0,0,l*.62*al*1.4)),p+d*l*.94+t_*g*l*.55+np.array((0,0,l*.52*al*1.4))];sp=R.uniform(.85,1.15);X=tubo3(P,lambda t:(3.7+4.2*math.exp(-t*9)-1.2*t)*sp);w_=X[3]>.25;h_=S.D[np.clip((X[1][w_]*G).astype(int),0,n-1)*n+np.clip((X[0][w_]*G).astype(int),0,n-1)]>X[2][w_]+3
            if h_.mean()>.10:continue   # resterebbe mezzo nascosto da un petalo
            S.mesh(X[0],X[1],X[2],6,oid,X[3],X[4])
            e=norm3(P[3]-P[2]);c=R.choice((-1,1))*R.uniform(4,12);Q=[P[3]-e*7,P[3]+e*7,P[3]+e*20+t_*c*.4,P[3]+e*(30+R.uniform(0,8))+t_*c];X=tubo3(Q,lambda t:(2.2+3.6*math.sin(math.pi*min(1,.16+t*.80))**.7)*sp,rilievo=lambda t,a:-.20*np.exp(-((np.mod(a,np.pi)-1.57)/.28)**2));S.mesh(X[0],X[1],X[2],7,oid+1000,X[3],X[4]);oid+=1
LE=((-65,-29,60),(67,-35,58))   # le lenti: centro e raggio, nelle misure della faccia
def occhiali(S):   # montatura d'ottone inverdito, appoggiata sulla gobba del naso; il ponte rotto e' fasciato col nastro
    Dm=S.D.reshape(n,n);z=lambda x,y:float(Dm[int(fp(x,y)[1]*G),int(fp(x,y)[0]*G)]);z0=z(0,-22)+7
    for i,(x,y,r) in enumerate(LE):
        P=[(*fp(x+r*math.cos(a),y+r*math.sin(a)),z0-6-10*abs((x+r*math.cos(a))/126)**2) for a in np.linspace(0,2*math.pi,37)];X=tubo3(P,lambda t:6.6);S.mesh(X[0],X[1],X[2],11,1200+i,X[3],X[4])
        g=-1 if x<0 else 1;X=tubo3([(*fp(x+g*(r+3),y-10),z0-19),(*fp(x+g*(r+14),y-13),z0-26),(*fp(x+g*(r+36),y-15),z0-74),(*fp(x+g*(r+58),y-14),z0-150)],lambda t:5.6);S.mesh(X[0],X[1],X[2],11,1204+i,X[3],X[4])
    X=tubo3([(*fp(-13,-34),z0-10),(*fp(-5,-35),z0-5),(*fp(8,-35.5),z0-5),(*fp(17,-36),z0-10)],lambda t:12.2-.8*abs(2*t-1)**4,rilievo=lambda t,a:.05*(lambda p:sm(0,.16,p)*(1-.75*p))(np.mod(t/10.5+a*.10+.35,1)));S.mesh(X[0],X[1],X[2],12,1209,X[3],X[4])
def fusto(S):
    x0,y0,d0=mondo(6,YW-30,6);T=tile(1.2,9,4,120);P=[(x0,y0,d0),(x0-10,870,42),(x0-14,800,48),(x0+2,720,40),(x0+8,640,30),(x0+2,560,20)];X=tubo3(P,lambda t:37-9*math.sin(min(1,t*1.5)*math.pi/2)+14*max(0,t-.62),rilievo=lambda t,a:.035*np.cos(a*13+.6*np.sin(t/50))+.03*samp(T,a*60,t*.8));S.mesh(X[0],X[1],X[2],8,8,X[3],X[4])
def corda(S):   # la cima che lo tiene al molo: tre giri e un capo
    R=random.Random(4);oid=90
    def giro(P,oid):X=tubo3(P,lambda t:9.6,rilievo=lambda t,a:.16*np.abs(np.cos(1.5*a+t*.17))-.08);S.mesh(X[0],X[1],X[2],9,oid,X[3],X[4])
    for k in range(3):
        th=math.radians(116+k*4.4);P=[]
        for s in np.linspace(-1.15,3.9,26):c_,s_=math.cos(s),math.sin(s);r=RC+(RA+8)*float(pw(np.float64(c_),.62));Y=RB+(RB+8)*float(pw(np.float64(s_),.66));t2=th+.018*math.sin(s*2+k);P.append(mondo(r*math.cos(t2),Y,r*math.sin(t2)))
        giro(P,oid+k)
    a=mondo((RC+RA+16)*math.cos(math.radians(121)),104,(RC+RA+16)*math.sin(math.radians(121)));giro([(a[0]-26,a[1]+4,a[2]+2),(a[0]-8,a[1]-3,a[2]+14),(a[0]+16,a[1]+2,a[2]+14),(a[0]+38,a[1]-3,a[2]+4)],oid+4);giro([(a[0]+4,a[1]-6,a[2]+8),(a[0]+2,a[1]+14,a[2]+16),(a[0]+9,a[1]+44,a[2]+13),(a[0]+4,a[1]+62,a[2]+15)],oid+5)
    for k in range(9):f=R.gauss(0,1);X=tubo3([(a[0]+4+k%3*3-3,a[1]+54,a[2]+15+k%2*4),(a[0]+4+f*4,a[1]+66,a[2]+17),(a[0]+3+f*8,a[1]+76+R.uniform(0,9),a[2]+15)],lambda t:2.7-1.5*t);S.mesh(X[0],X[1],X[2],9,oid+6+k,X[3],X[4])
def costruisci():
    S=Scena();copertone(S);acqua(S);fusto(S)
    for o,x,z,r,g,al,se in((10,-226,-96,104,.4,10,1),(11,206,-120,112,2.6,11,2),(12,-214,112,138,-.7,11,3),(13,262,74,128,3.9,10,4),(14,66,168,92,2.0,9,5)):foglia(S,o,x,z,r,g,al,se)
    fiore(S);H,m=faccia();S.campo(H,m,CFI[2]-6,10,15);occhiali(S);stami(S);corda(S);return S.chiudi()
# ═══ colore ═══
def loc():a,b=(xx-FX)/FS,(yy-FY)/FS;return a*math.cos(FR)+b*math.sin(FR),-a*math.sin(FR)+b*math.cos(FR)
def dipingi(S):
    q=Quadro(S);U,V,R_,M,I=S.U,S.V,S.R,S.M,S.I;var=np.random.default_rng(8).random(3000).astype(np.float32)[I]-.5
    # gomma vecchia: nera, polverosa in cima, verde dove l'acqua ci sbatte
    m=M==1;po=np.clip(rum(60,11,4)*.5+.35,0,1);q.tinta(m,[mc('#06030b','#08060e',po),mc('#120c1b','#191322',po),mc('#251d31','#332b3c',po),mc('#443a50','#5a5160',po),mc('#7d7488','#9a9290',po)],tono=-.02,om=.20,luc=.30,dur=11,luna=.20,viola=.40)
    mu=sm(.35,1.25,rum(46,12,4)+1.1*np.exp(-((yy-1130)/36)**2)+.5*sm(.3,1,q.su)-.55)*m;F1,F2,Ic,dx,dy=cellule(xx/3.1+.5*rum(9,41,2),yy/2.5+.5*rum(9,42,2),13);mu=mu*sm(.05,.45,mu+.5*(Ic-.5));hm=sfoca(mu,2.6)+.45*sfoca(mu,7);gy_,gx_=np.gradient(hm*G*9);q.velo('#07040c',m*np.clip(np.roll(hm,(int(4*G),int(3*G)),(0,1))-hm,0,1)*1.5);q.velo(rampa(['#0e121a','#2a3626','#55663a','#8d9c55','#c9cf86'],np.clip(q.l*.62+.15+.55*np.clip(-gx_*.5-gy_*.8,-.7,.7)-.30*F1+.20*(Ic-.5)+.07*rum(14,43,3)-.2*q.o,0,1)),mu*np.clip(1.15-.45*F1,0,.94))
    # acqua viola con la lenticchia
    m=M==2;F1,F2,Ic,dx,dy=cellule(U/11+40+.3*samp(tile(1.5,14,3,40),U*2,V*2),V/11+40,15);zo=sm(-.15,.10,samp(tile(1.6,16,3,30),U+300,V)*.5+.9*np.exp(-((np.hypot(U,V)-275)/46)**2)+.95*np.exp(-((np.hypot((U-8)/1.0,(V-8))-54)/17)**2)*(.6+.4*samp(tile(1.6,17,2,20),U*2,V*2+90))-.42+.5*(Ic-.5));fo=sm(.46,.36,F1)*zo;ri=np.cos(np.hypot(U-8,V-12)/9.5+.6)*np.exp(-np.hypot(U-8,V-12)/90)
    q.tinta(m,['#0b0518','#1d0f38','#3a2168','#5f4592','#a99ad0'],tono=.05*ri-.08,om=.20,luna=0,viola=0);sp=sm(38,26,np.abs(U-6-3*np.sin(V/7.5)))*sm(20,34,V)*sm(210,60,V)*m;q.velo(rampa(['#141226','#2c3a3a','#556a40'],np.clip(.55-.014*(U-6)+.10*np.sin(V/7.5),0,1)),sp*.62);q.velo(INK,m*zo*sm(.62,.44,F1)*.85);q.velo(rampa(['#1c2a26','#3f5638','#7b8f48','#c5cd84'],np.clip(.42+.45*(-dx*.5-dy*.8)+.35*(Ic-.5)-.28*q.o,0,1)),m*fo);q.luce('#d9dca0',m*(1-fo)*sm(.55,1.,ri)*.40*(1-q.o))
    d_=np.hypot((U-6)/1.0,(V-6)/1.0);q.velo('#0d0618',m*np.exp(-((d_-37)/7)**2)*.75);q.luce('#cfd39a',m*(1-fo)*np.exp(-((d_-49-1.5*np.sin(np.arctan2(V-6,U-6)*5))/2.6)**2)*.55*(.5+.5*np.sin(np.arctan2(V-6,U-6)*2+2.)));q.luce('#b9bfd8',m*(1-fo)*np.exp(-((d_-66-2*np.sin(np.arctan2(V-6,U-6)*4+1))/2.2)**2)*.28)
    # foglie
    m=M==3;ro=R_<0;ne=sm(.30,.02,V-np.floor(V/10)*10);e=sm(.80,1.,U);ma=np.clip(rum(16,17,4)*.35+.4,0,1);k=np.clip(e*.75+ne*.28*(1-U*.4)+.25*ma*sm(.4,1,U),0,1)
    q.tinta(m&~ro,[mc('#0f141c','#1c0e22',k),mc('#24352a','#3c1f3c',k),mc('#4d6636','#6b3d5a',k),mc('#8a9c50','#a3707c',k),mc('#d2d892','#e0bfae',k)],tono=.05*ma-.05*ne+var*.10,luc=.20,dur=26);q.tinta(m&ro,['#160a1c','#3d1d3c','#74405f','#ab7684','#e2c3b2'],tono=var*.1-.02*ne,luc=.06)
    # fusto
    m=M==8;st=samp(tile(1.3,18,2,60,1.,5.),V*220,U*150);k=np.clip(.40*sm(-.2,1.6,st)+.55*sm(.62,1.0,U)+.25*sm(.30,.10,U),0,.8);q.tinta(m,[mc('#10131a','#1c0c20',k),mc('#2f3f2c','#44233c',k),mc('#66793e','#7a4660',k),mc('#a3b05e','#b98892',k),mc('#e0e4a4','#ecd2c0',k)],luc=.16,dur=24,tono=-.10*sm(.5,.8,U)-.16*sm(.27,.10,U)+.03*st);q.velo('#2c3d28',m*sm(930,948,yy+3*np.sin(xx/6))*.7)
    # petali: alla base hanno il colore della pelle, poi crema, poi prugna in punta
    for mat,(b,c,p),sc in((4,('#dcd98e','#f1e8cf','#a0689c'),('#2c1838','#6c4a74')),(5,('#c9c684','#cdb3bf','#7d4684'),('#22122f','#523460'))):
        m=(M==mat);st=samp(tile(1.0,19+mat,6,100),V*70+I*37,U*22);k=sm(*((.60,1.10) if mat==4 else (.42,1.02)),U+.08*st+var*.12);g=sm(.42,.02,U);B=mc(mc(c,b,g),p,k);bu=mc(sc[0],'#2a2420',g*.6);om=mc(mc(sc[1],'#7c6e48',g*.8),'#4a2356',k*.45);lu=B+(1-B)*.52
        q.tinta(m&(R_>0),[bu,om,B*.80+om*.20,B,lu],tono=.02*st+var*.05-.03,om=.20,luc=.05,dur=14,luna=.20,viola=.28)
        ol=np.clip(.55+.35*st-.3*np.abs(V),0,1);q.tinta(m&(R_<0),[mc('#170d20','#14161a',ol),mc('#4c3054','#37432e',ol),mc('#8c6490','#74824a',ol),mc('#c3a3b8','#b1b678',ol),mc('#efe0dc','#e6e6b4',ol)],tono=var*.05,om=.20,luna=.24,viola=.25);q.velo('#6b3a70',m*sm(.86,1.,np.abs(V))*.30*sm(.1,.5,U))
    # stami e antere
    m=M==6;k=sm(.0,.45,U);q.tinta(m,['#3a1a1e',mc('#8a6c44','#8a4a1c',k),mc('#cfc37e','#d8952c',k),mc('#ece2a6','#f6c65a',k),'#fff0b6'],tono=var*.10,om=.22,luc=.2,dur=20,luna=.15,viola=.2);m=M==7;q.tinta(m,['#3a1410','#8c4212','#cf7f1c','#f4b944','#ffe9a0'],tono=var*.14+.03*samp(tile(.8,21,20,200),U*60+I*9,V*60),om=.22,luc=.25,dur=16,luna=.15,viola=.2)
    # corda
    m=M==9;q.tinta(m,['#1d1218','#554234','#957c58','#c9b488','#f0e4bc'],tono=.05*samp(tile(.9,22,20,200),U*300,V*90)-.12*sm(1060,1150,yy),luna=.2)
    # ottone inverdito e nastro
    m=M==11;k=np.clip(.75*sm(.1,1.1,q.giu*1.3+.16*rum(9,31,4))+.12*rum(5,32,2),0,.8);q.tinta(m,[mc('#170c0e','#0c1a1e',k),mc('#4e3216','#1f4a48',k),mc('#96702c','#4a8274',k),mc('#d9b35c','#8fbca0',k),mc('#fff0b4','#dcecc8',k)],luc=.65,dur=34,luna=.10,viola=.35);m=M==12;tr=.5*np.sin(V*150)*np.sin(U*62);st=np.mod(U*31/10.5+V*.628+.35,1);q.tinta(m,['#2c1f2a','#6e5c54','#ad9c7e','#d9cba6','#f6eed2'],tono=.05*tr-.42*sm(.84,.97,st)+.06*sm(.25,.0,st)-.02,luna=.06);q.velo('#7a5a48',m*np.clip(rum(9,34,3)*.3,0,.35))
    # pelle: la stessa polpa dei petali, arrossata sul naso e sulle guance
    m=M==10;X,Y=loc();g=lambda x,y,a,b:np.exp(-((X-x)/a)**2-((Y-y)/b)**2);ro=.62*g(-6,46,36,24)+.42*g(-92,48,40,26)+.40*g(92,44,38,26)+.30*g(-66,-18,54,24)+.30*g(66,-24,54,24)+.55*g(-4,121,52,13)+.10*rum(12,23,3);ro=np.clip(ro,0,.85);bo=sm(.82,1.02,np.hypot(X/152,Y/192));t=np.clip(rum(7,24,3)*.10,-.2,.2)
    B=lambda a,b,c:mc(mc(a,b,ro),c,bo*.55);q.tinta(m,[B('#22131f','#2c1024','#1f1722'),B('#6e5a4a','#7e4450','#6a6440'),B('#b9ac76','#bd7a72','#b2b06a'),B('#e6deab','#e4b49c','#dcdc98'),B('#fcf8dc','#fae0cc','#f8f6d0')],tono=.02*rum(4,25,2)+t*.15-.02,om=.26,luc=.16,dur=18,luna=.16,viola=.30);return q
def contatti(S,q):
    f=(S.M==10).astype(np.float32);p=((S.M==4)|(S.M==5)).astype(np.float32);a,b=sfoca(f,1.3),sfoca(p,1.3);r=np.clip(np.minimum(a,b)*2.6-.12,0,1);A,B=sfoca(f,7),sfoca(p,7);q.velo('#2a1230',np.clip(np.minimum(A,B)*1.5-.10,0,.62)*S.m);q.velo(INK,r*S.m*.92)
def occhi(S,q):
    X,Y=loc();E=[];pe=(S.M==10).astype(np.float32);v0=q.C.copy()
    for i,(x,y,a) in enumerate(OC):
        g=-1 if x<0 else 1;T_=lambda L:fP([(x+g*u*a,y+v*a) for u,v in L]);su=[(-1.02,.16),(-.62,-.16),(-.05,-.27),(.55,-.19),(1.06,.08)];gi=[(1.06,.08),(.58,.36),(0,.43),(-.58,.37),(-1.02,.16)];P=cr(su,False,8)+cr(gi,False,8);m=poli(T_(P),False)
        ix,iy=x-6.5,y+3.5;d=np.hypot(X-ix,Y-iy);r=14.;an=np.arctan2(Y-iy,X-ix);bi=rampa(['#4b2c3a','#a88a72','#e4d8ae','#f8f2d8'],np.clip(.80-.55*np.abs((X-x)/a)**2-.50*sm(y+4,y-13,Y),0,1));q.C=q.C*(1-m[...,None])+bi*m[...,None]
        ra=samp(tile(.6,26,10,120),an*60,d*2);ir=rampa(['#1c2a1c','#4d6a34','#94a84c','#dcdf8c'],np.clip(.42+.20*ra+.38*(Y-iy)/r-.35*sm(.72,1.0,d/r)+.2*sm(.6,.3,d/r),0,1));k=sm(r+.6,r-.6,d)*m;q.C=q.C*(1-k[...,None])+ir*k[...,None];q.velo(INK,np.exp(-((d-r)/1.3)**2)*m*.8);q.velo('#07040a',sm(5.6,4.6,d)*m);q.velo('#1b0f1e',sm(y-3,y-12,Y)*m*.55)
        q.velo('#fffdf0',sm(3.1,2.2,np.hypot(X-ix+4.6,(Y-iy+5.0)*1.1))*m);q.velo('#e9f2c0',sm(1.6,.9,np.hypot(X-ix-5,Y-iy-5.5))*m*.8)
        E+=[(T_(su),6.2,.18,.12),(T_(gi),2.6,.25,.35),(T_([(-1.10,-.10),(-.62,-.44),(-.02,-.56),(.60,-.46),(1.20,-.06)]),2.8,.35,.3),(T_([(-.82,.62),(-.1,.80),(.66,.66)]),2.2,.4,.4),(T_([(-1.02,.16),(-1.12,.22),(-1.2,.22)]),2.0,.1,.5)]
    q.velo(INK,segno(E)*.95)
    # sopracciglia: tre strati di peli, folti all'attacco e radi in fuori
    R=random.Random(9);L=[[],[],[]]
    for g,Q in((-1,[(-20,-94),(-48,-108),(-84,-111),(-120,-92)]),(1,[(17,-100),(46,-120),(84,-125),(121,-104)])):
        C_=cr(Q,False,20)
        for k in range(170):
            t=(k/169)**1.1;x,y=C_[int(t*(len(C_)-1))];y+=R.uniform(-8,7)*(1-.62*t);l=R.uniform(12,19)*(1-.30*t);an=-1.25+t*1.35+R.gauss(0,.13);dx,dy=math.cos(an)*g,math.sin(an);L[0 if k%5<3 else 1 if k%5==3 else 2].append((fP([(x,y+2),(x+dx*l*.5-g*.6,y+dy*l*.5),(x+dx*l+g*2,y+dy*l*.9+1)]),R.uniform(2.0,3.2)*(1.1-.3*t),.2,.8))
    q.velo('#220d22',segno(L[0])*.92);q.velo('#5d3355',segno(L[1])*.92);q.velo('#a67c98',segno(L[2])*.70)
    # segni sulla pelle
    s=lambda P,w,a=.3,b=.5:(fP(P),w,a,b);L=[s([(-56,121),(-36,114.5),(-14,112),(-4,114),(8,111),(28,112),(52,120)],4.6,.25,.25),s([(-57,121),(-64,131),(-65,142)],2.6),s([(53,120),(60,129),(62,139)],2.6),s([(-30,137),(-4,141),(24,136)],2.2,.4,.4),s([(-46,62),(-60,80),(-73,104),(-77,128)],3.4,.35,.6),s([(36,62),(52,80),(66,102),(71,124)],3.0,.35,.6),s([(-15,-66),(-20,-50),(-15,-32)],2.8,.4,.5),s([(12,-68),(17,-52),(13,-34)],2.6,.4,.5),s([(-50,60),(-54,50),(-46,42)],2.6,.3,.5),s([(38,60),(43,50),(35,42)],2.4,.3,.5)]
    for y,k in((-118,1),(-135,.8),(-150,.5)):L.append(s([(-84*k,y+8),(-44*k,y-2),(-8,y+5),(40*k,y-4),(86*k,y+3)],2.6*k+.6,.35,.4))
    q.velo(INK,segno(L)*.86);X_=lambda x,y,a,b:sm(1.1,.75,np.hypot((X-x)/a,(Y-y)/b));q.velo('#140a16',X_(-26,68,8.5,4.6)*.95+X_(16,68.5,8.5,4.6)*.95)
    H=[]   # tratteggio sul lato in ombra
    for k in range(13):y=26+k*10.5+R.uniform(-2,2);x=149-max(0,y-60)**1.5*.052;H.append(s([(x,y),(x-10,y+5),(x-20-R.uniform(0,9),y+7)],2.6,.05,.8))
    q.velo(INK,segno(H)*.8);q.C=q.C*pe[...,None]+v0*(1-pe[...,None])
def lenti(S,q):
    pe=((S.M==10)|(S.M==4)).astype(np.float32);k=sfoca(pe,5);Cb=np.where(pe[...,None]>0,q.C,np.dstack([sfoca(q.C[...,c]*pe,5)/np.maximum(k,.02) for c in range(3)]))   # vetro da miope vero: al centro tutto rimpicciolisce, verso l'orlo si schiaccia in cerchi
    for x,y,r in LE:
        cx,cy=fp(x,y);r=(r-5)*FS;dx,dy=xx-cx,yy-cy;d=np.hypot(dx,dy)/r;i=np.nonzero(d<1.02);u=np.clip(d[i],0,1);k=1+.36*(1-u*u);C=samp(Cb,(cx+dx[i]*k)*G-.5,(cy+dy[i]*k)*G-.5)
        q.C[i]=np.where(pe[i][:,None]>0,C,q.C[i]);m=((d<1.0)&((S.M==10)|(S.M==4))).astype(np.float32);a=(dx*.55+dy*.8)/r
        q.velo('#7fb09c',m*(.07+.34*sm(.45,1.,d)));q.velo('#160b1c',m*sum(k*np.exp(-((d-p)/.022)**2) for p,k in((.90,.55),(.79,.34),(.69,.20)))*np.clip(.62+.55*a,.15,1));q.velo('#fdf8da',m*sum(k*np.exp(-((d-p)/.022)**2) for p,k in((.85,.62),(.745,.36),(.65,.18)))*np.clip(.62-.62*a,.08,1))
        b=(dx*.80+dy*.60)/r;q.velo('#fffef0',m*(np.clip(1-np.abs(b+.60)/.085,0,1)**.6*sm(.84,.72,d)*.50+np.clip(1-np.abs(b+.41)/.03,0,1)**.6*sm(.78,.66,d)*.34));q.velo(INK,m*sm(.93,1.0,d)*.55)
if __name__=='__main__':
    S=costruisci();q=dipingi(S);occhi(S,q);l=S.segni();q.velo(INK,l*S.m);contatti(S,q);lenti(S,q)
    a=S.m;k=sfoca(a,4.4);k=k+.35*(np.roll(k,(int(2*G),int(2*G)),(0,1))-k);bo=np.clip((k-np.clip(.13+.05*rum(26,3),.05,.24))*9,0,1);A=np.maximum(bo,a);C=q.C*a[...,None]+INK*(1-a[...,None])
    Image.fromarray((np.dstack([np.clip(C,0,1),A])*255).round().astype('uint8'),'RGBA').resize((1200,1200),Image.LANCZOS).save('fin/ninfea.png')
