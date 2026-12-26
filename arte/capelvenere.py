# Capelvenere, pianta della Tana. Tema: nomi veri di piante presi alla lettera. Una treccia di capelli di rame cresce dalla terra, ma i capelli sono di qualcuno:
# spunta solo la fronte, e due braccia magre che la treccia se la fanno da sole. Una mano stringe, l'altra tira su una ciocca e guarda le doppie punte.
# Dai capelli nasce la felce vera: gambi neri lucidi e foglioline a ventaglio
import sys
from dente import *
from resina import _n
RAME=('#ffa458','#a43a14','#330a1a');CUPO=('#c05424','#621a10','#1c0516');SECCO=('#fff0c4','#d2a064','#5a2c30')   # capelli: al sole, dentro, punte bruciate
PEL=('#dcd8b4','#85806e','#261a34');LIV=('#b09cc0','#574070','#170c28');ROT=('#e2a094','#8c4450','#280c20');UNG=('#efe0b4','#93704e','#26121a');SMA=('#f0605a','#8e1226','#24040e')
FEL=('#c6dc6c','#4c7a30','#0e1c12')
# ═══ ATTREZZI: una linea con le sue larghezze, punto per punto
class Riga:
    def __init__(s,P,W,sch=1.,n=14):
        s.P,s.Wi,s.sch,s.n=P,W,sch,n;s.Q=np.array(cr(P,False,n));d=np.hypot(*np.diff(s.Q,axis=0).T);s.t=np.r_[0,np.cumsum(d)]/d.sum();s.L=float(d.sum());s.ti=s.t[::n] if len(P)>2 else np.array([0,1.])
    def w(s,t):return float(np.interp(t,s.ti,s.Wi))
    def h(s):return tubo_h(s.P,s.w,s.sch,s.n)
    def p(s,t,u=0.):   # punto a meta' strada t, u = -1..1 da un bordo all'altro
        x,y=(np.interp(t,s.t,s.Q[:,k]) for k in(0,1));a,b=[np.array([np.interp(q,s.t,s.Q[:,k]) for k in(0,1)]) for q in(max(0,t-.02),min(1,t+.02))];d=(b-a)/(np.hypot(*(b-a))+1e-9);return x-d[1]*u*s.w(t)/2,y+d[0]*u*s.w(t)/2
    def dir(s,t):a,b=s.p(max(0,t-.04)),s.p(min(1,t+.04));l=math.dist(a,b);return (b[0]-a[0])/l,(b[1]-a[1])/l
    def bordo(s,u,a,b,k=14):return [s.p(a+(b-a)*i/k,u) for i in range(k+1)]
_g=np.random.default_rng(4242).standard_normal((1024,1024)).astype(np.float32)
def _tess(a,b):f=np.fft.fftfreq(1024)*2*np.pi;q=np.fft.ifft2(np.fft.fft2(_g)*np.exp(-.5*(f*b)**2)[:,None]*np.exp(-.5*(f*a)**2)[None]).real;return (q/q.std()).astype(np.float32)
TF,TG=_tess(1.0,2.2),_tess(1.5,3.0)
def camp(T_,x,y):   # legge il tessuto tra un punto e l'altro
    x0,y0=np.floor(x).astype(int),np.floor(y).astype(int);f,g=x-x0,y-y0;a=lambda i,j:T_[(y0+j)%1024,(x0+i)%1024];return (a(0,0)*(1-f)+a(1,0)*f)*(1-g)+(a(0,1)*(1-f)+a(1,1)*f)*g
def fibre(S,T,larg,L,seme,fine=2.3,grossa=9.):   # capelli veri: corrono lungo la ciocca, si stringono con lei, qualcuno attraversa
    s=np.arcsin(np.clip(S,-1,1))/1.5708*larg/2;s=s+3*np.sin(T*L/46+seme)+2*np.sin(T*L/21+seme*2.3);return camp(TF,s/fine+seme*37.3,T*L/34+seme*11.7),camp(TG,s/grossa*1.5+seme*17.9,T*L/60+seme*5.1)
class Chioma:   # tanti rilievi in uno: chi sta davanti si vede, gli altri passano sotto
    def __init__(s):z=lambda v=0.:np.full((N,N),v,np.float32);s.H,s.M,s.I,s.F,s.G,s.K,s.Lu,s.Bu,s.MP,s.H0,s.Sc,s.Ch=z(-1e3),z(),z(-1),z(),z(),z(),z(),z(),z(),z(-1e3),z(),z();s.n=0
    def metti(s,r,z,seme,secco=None,luce=None,cupo=0.,fg=(2.3,9.),liscia=1.,punte=False):   # z = quanto sta in alto lungo la ciocca
        q_=np.linspace(0,1,60);wm=max(r.w(q) for q in q_);f_,d,t,lato=lin(r.P,wm/2+5,r.n);w=np.interp(t,q_,[r.w(q)/2 for q in q_]);u=np.clip(d/w,0,1)*lato;m=np.clip(w-d+.5,0,1).astype(np.float32)
        h=np.sqrt(np.clip(1-u*u,0,1))*w*r.sch+np.interp(t,q_,[z(q) for q in q_]);f,g=fibre(u,t,wm,r.L,seme,*fg);a=np.minimum(1,w/7);h0=np.where(m>.45,h,-1e3);h=h+(f*1.25+g*3.2*np.minimum(1,w/18))*a*liscia;h=np.where(m>.45,h,-1e3);v=h0>s.H0[f_];s.H0[f_]=np.where(v,h0,s.H0[f_]);s.n+=1
        k=np.zeros(t.shape) if secco is None else np.clip(np.interp(t,q_,[secco(q) for q in q_])+g*.10*(t>.4),0,1);l=np.zeros(t.shape)
        for a_,b,c in(luce or ()):l=np.maximum(l,c*np.exp(-((t-a_+.035*g+.03*f)/b)**2)*np.clip(1.15-u*u*1.3,0,1))
        R=random.Random(seme*7+s.n);sc,ch=np.zeros(t.shape,np.float32),np.zeros(t.shape,np.float32);nl=max(2,int(wm/3.6)) if wm>9 else 0
        for j in range(nl):   # capello per capello: una riga di china o di luce che segue la ciocca, comincia e finisce dove vuole
            c=-.90+1.80*(j+R.uniform(.1,.9))/nl;a0=R.uniform(-.1,.50);a1=a0+R.uniform(.30,.75);v_=c+.07*np.sin(t*R.uniform(4,9)+R.uniform(0,6));o=np.exp(-((u-v_)*w/R.uniform(.95,1.45))**2)*sm(a0,a0+.12,t)*sm(a1,a1-.22,t)*np.minimum(1,w/9)
            if j%5 in(1,3):ch=np.maximum(ch,o*R.uniform(.5,1))
            else:sc=np.maximum(sc,o*R.uniform(.55,1))
        for A,x in((s.Sc,sc),(s.Ch,ch),(s.H,h),(s.I,s.n),(s.F,f),(s.G,g),(s.K,k),(s.Lu,l),(s.Bu,cupo)):A[f_]=np.where(v,x,A[f_])
        s.M[f_]=np.maximum(s.M[f_],m)
        if not punte:s.MP[f_]=np.maximum(s.MP[f_],m)   # senza le punte: il contorno grosso si ferma prima
        return r
    def orli(s,w=1.2):   # l'inchiostro tra una ciocca e l'altra
        I=s.I;e=np.zeros((N,N),np.float32)
        for d,ax in((1,0),(1,1),(-1,0),(-1,1)):e=np.maximum(e,(np.roll(I,d,ax)!=I)*(s.H>-900)*(.45+.55*sm(.5,2.4,np.abs(np.roll(s.H0,d,ax)-s.H0))))
        return np.clip(sfoca(e.astype(np.float32),w)*2.3-.10+.22*rm_(9,517),0,1)*(s.M>.4)
    def dipingi(s,seme,w=8,scuro=0.,dove=1):
        H,M=np.where(s.M>.4,s.H,0),netta(s.M,1.5);H=np.where(H<-900,0,H);H=np.where(s.M>.4,sfoca(riempi(H,s.M,3),.8),0);s.F,s.G,s.K,s.Lu,s.Bu=(sfoca(q,.8) for q in(s.F,s.G,s.K,s.Lu,s.Bu));Hr=riempi(H,s.M,3);cav=np.clip((sfoca(Hr,10)-H)/24,0,1)
        p=fondi(RAME,CUPO,np.clip(.30-.30*s.G-.10*s.F+.70*cav+s.Bu+.12*rm_(40,518),0,1));p=fondi(p,SECCO,s.K);p=fondi(p,('#ffcf88','#cc6428','#4a1620'),np.clip(sm(.5,1.7,s.F)*.70*(1-cav),0,1))
        p=fondi(p,('#fff2c0','#ffb45c','#92301a'),np.clip(s.Lu*(.42+.75*s.F+.30*s.G),0,1));ch=np.clip(sm(.35,1.10,-s.F)*.70+sm(.70,1.40,-s.G)*.95,0,1)*(1-.60*s.K);p=fondi(p,('#5a1a12','#260812','#10030c'),np.clip(ch*1.05,0,1));p=fondi(p,('#ffe0a4','#f29a4c','#7a2a18'),np.clip(s.Ch*.80*(1-.6*cav),0,1));p=fondi(p,('#3c0f12','#1e0710','#10030c'),np.clip(s.Sc*.90,0,1));p=fondi(p,('#1c0610',)*3,s.orli())
        return pezzo(H,M,p,seme,w,None,dove,q=2,base=.40,forza=.56,bagno=.26*(1-s.K),luc=22,viola=.20,cavo=.050,scuro=.26*cav+scuro)
# ═══ LA TRECCIA: tre ciocche che si scavalcano. Le mezze lune sono i giri che si vedono da davanti
ASSE=Riga([(600,712),(588,632),(596,548),(616,462),(606,366)],[162,164,152,136,116])
def oltre(t,n_):   # un punto della treccia, anche un po' prima e un po' dopo
    c=min(1,max(0,t));P=ASSE.p(c,n_);d=ASSE.dir(min(.99,max(.01,c)));return P[0]+d[0]*(t-c)*ASSE.L,P[1]+d[1]*(t-c)*ASSE.L
def treccia(C):
    n=8;pa=1/n
    for i in range(-1,n):   # ogni giro sono tre mazzetti di capelli, non un salsicciotto
        sg=1 if i%2 else -1;t0=i*pa;W=lambda t:ASSE.w(min(1,max(0,t)))/164
        for j,(dn,dk,wj) in enumerate(((.0,-.34,.74),(.0,.34,.74),(-.02,.02,1.))):
            q=lambda n_,k:oltre(t0+(k+dk*(1-.25*k))*pa,n_+sg*dn)
            r=Riga([q(sg*.42,-.55),q(sg*.80,-.10),q(sg*.95,.62),q(sg*.74,1.50),q(sg*.26,2.20),q(-sg*.26,2.78),q(-sg*.52,3.10)],[v*W(t0+pa)*wj for v in(26,46,60,62,56,40,18)],.62)
            C.metti(r,lambda t,j=j:-32+(48+3*(j==2))*float(sm(0,.32,t))-50*float(sm(.58,1,t)),i*3+j+20,luce=((.40,.09,1.),(.60,.04,.5)),cupo=.12 if sg>0 else 0.,fg=(1.9,6.5))
HL=[(600+q*122,y) for q,y in((-1.0,852),(-.97,828),(-.88,804),(-.74,786),(-.57,774),(-.40,769),(-.25,772),(-.11,781),(.02,790),(.14,782),(.28,773),(.43,769),(.60,775),(.76,788),(.89,806),(.97,830),(1.0,852))]   # l'attaccatura, con la punta in mezzo
K_HL=HL
def tirati(C,dy=0):   # i capelli tirati dalla fronte alla treccia: a punta dove nascono
    for g in range(2):
        for i,(x,y) in enumerate([(x,min(852,y+dy)) for x,y in(HL if g==0 else [((a[0]+b[0])/2,(a[1]+b[1])/2-5) for a,b in zip(HL,HL[1:])])]):
            k=(x-600)/122;b=(600+k*64,704+abs(k)*18);m_=((x*.62+b[0]*.38)+k*24,(y*.50+b[1]*.50)-15*(1-abs(k)));C.metti(Riga([(x+k*2,min(y+9,846)),(x*.92+m_[0]*.08,y*.86+m_[1]*.14),m_,b,(600+k*34,672)],[3,20,29,27,20],.50),lambda t,k=k,g=g:4+30*math.sqrt(max(0,1-k*k))+12*float(sm(0,.4,t))+g*3-64*float(sm(.68,1,t)),i+60+g*30,luce=((.44+.05*k,.08,1.),(.62,.04,.4)),cupo=.10*abs(k)+.06*(k>.2),fg=(1.8,5.5))
# ═══ CIOCCHE SCIOLTE: un fascio solo che si apre, e in fondo ogni capello si spacca in due
def sciolta(C,P,W,n,seme,z0=0,sec=.74,fili=5,fino=.80,da=.44,sparsi=1.,lung=1.,gr=1.):   # gr: quanto sono grossi i ciuffetti in punta
    # n mazzetti che si incrociano piano; da meta' strada escono i capelli singoli: seguono la stessa onda, si assottigliano, e in fondo si spaccano in due
    R=random.Random(seme);A=Riga(P,W)
    for i in range(n):
        o=(i-(n-1)/2)/max(1,(n-1)/2);f=R.uniform(0,6.28);of=lambda q:o*.50+.22*math.sin(q*5.2+f);tk=(0,.15,.30,.45,.60,.75,.90,1);K=[A.p(q*fino,of(q)) for q in tk];w=[A.w(q*fino)*(1.9/n+.10)*v for q,v in zip(tk,(1,1,1,.98,.90,.74,.48,.16) if fili else (1,)*8)];zz=z0+9*math.cos(f+2)-4*abs(o)
        C.metti(Riga(K,w,.62),lambda t,zz=zz,f=f:zz+5*math.sin(t*5.2+f+1.6),seme*3+i,secco=(lambda t:.55*float(sm(sec,1.05,t))) if fili else None,luce=((.24+.04*o,.055,1.),(.52+.05*o,.06,1.)),fg=(1.9,6.))
    for j in sorted(range(fili),key=lambda j:-abs(j-(fili-1)/2)):   # la fine della ciocca: ciuffetti a pennello, ognuno finisce in una lingua di serpente
        o=(j-(fili-1)/2)/((fili-1)/2);te=(.98-.13*abs(o)*R.uniform(.5,1.3))*1.;t0=da+R.uniform(0,.12);q=[t0+(te-t0)*k/5 for k in range(6)];f=R.uniform(0,6.28);K=[A.p(k,o*(.62+.42*float(sm(.55,1,k)))+.07*math.sin(k*11+f)) for k in q];d=A.dir(min(.985,te));g=math.atan2(d[1],d[0]);zz=z0+6+6*(1-abs(o))+R.uniform(-3,3);l=R.uniform(40,72)*lung
        for k in(1,2):a=g+o*sparsi*(.22*k);e=K[-1];K.append((e[0]+math.cos(a)*l/2,e[1]+math.sin(a)*l/2))
        C.metti(Riga(K,[v*gr for v in(1,8,17,24,24,21,17,12.5)],.70),lambda t,zz=zz:zz-3+9*float(sm(0,.5,t)),seme*5+j,secco=lambda t:.92*float(sm(.52,.96,t)),luce=((.34,.07,.9),(.60,.06,.8)),fg=(1.8,5.),punte=True)
        e=K[-1];D=(math.cos(a),math.sin(a));b=(e[0]-D[0]*13,e[1]-D[1]*13)
        for s_ in(-1,1):
            c=a+s_*R.uniform(.24,.36);ll=R.uniform(44,64)*lung;m_=(e[0]+math.cos(c)*ll*.45,e[1]+math.sin(c)*ll*.45);C.metti(Riga([b,e,m_,(m_[0]+math.cos(c+s_*.55)*ll*.55,m_[1]+math.sin(c+s_*.55)*ll*.55)],[v*gr for v in(9,11,9.6,4.2)],.80),lambda t,zz=zz,s_=s_:zz+3+s_,seme+j*2+(s_>0),secco=lambda t:1.,fg=(1.8,5.),punte=True)
def ribelli(A,n,seme,a=.03,b=.95,lun=(30,90)):   # i capelli che scappano dalla treccia
    R=random.Random(seme);s=''
    for i in range(n):
        t=R.uniform(a,b);sg=R.choice((-1,1));p=A.p(t,sg*R.uniform(.55,.90));d=A.dir(t);g=math.atan2(d[1],d[0])+sg*R.uniform(.12,.55);l=R.uniform(*lun);c=sg*R.uniform(-.2,1.);q=[p]
        for k in range(1,4):h=g+c*(k/3);q.append((q[-1][0]+math.cos(h)*l/3,q[-1][1]+math.sin(h)*l/3))
        s+=brush(q,4.8,.40,.6,'#1c0812',.9)+brush(q,2.5,.40,.65,R.choice(('#e88a40','#c05a22','#ffbc70')))
    return s
# ═══ LE BRACCIA: pelle e ossa. Braccio, mano e dita sono una pelle sola
def braccio(P,W,DORSO,DITA,gomito,seme,nocche,verso):
    vuoto=lambda v=0.:np.full((N,N),v,np.float32);A=Riga(P,W,.92) if P else None;H,m,t,u=A.h() if P else(vuoto(-1e3),vuoto(),vuoto(),vuoto());m=netta(m,1.8) if P else m;gx,gy,gr=gomito or(0,-900,1)
    # ossa sotto la pelle: due nell'avambraccio, la punta del gomito, i tendini del polso
    H=np.where(m>.3,H,-1e3);am=(sm(.50,.58,t) if gomito else sm(.02,.14,t))*sm(1,.90,t);H=H-am*10*np.exp(-((u-.06)/.17)**2)+am*6*np.exp(-((u+.40)/.20)**2)+am*5*np.exp(-((u-.50)/.18)**2);br=sm(.02,.1,t)*sm(.42,.34,t)*(gomito is not None);H=H+br*7*np.exp(-((u+.12)/.24)**2)-br*7*np.exp(-((u-.34)/.17)**2)-br*4*np.exp(-((u+.62)/.16)**2)
    go=np.exp(-(((XX-gx)**2+(YY-gy)**2)/gr**2)**1.3);d_=np.clip((gr*1.08-np.hypot(XX-gx,YY-gy))+.5,0,1);m=np.maximum(m,netta(d_,1.8));H=np.where(d_>0,somma(H,np.sqrt(np.clip((gr*1.08)**2-(XX-gx)**2-(YY-gy)**2,0,None))*.92,16),H)+go*5
    mD=masc(cr(DORSO,True)) if DORSO else vuoto();hD=gonfia(mD,24,700,4)+10 if DORSO else mD;H=np.where(mD>.4,somma(H,np.where(mD>.4,hD,-1e3),12),H);m=np.maximum(m,mD)*np.clip(riga(-3)-YY+.5,0,1);noc=go*.9;dd=[]
    for i,(P_,W_) in enumerate(DITA):
        r=Riga(P_,W_,.94);h,k,t_,u_=r.h();k=netta(k,1.8);ps=[float(q) for q in r.ti[1:-1]]
        for j,q in enumerate(ps):x,y=r.p(q);z=W_[j+1]*.62;b=np.exp(-((XX-x)**2+(YY-y)**2)/(z*z));h=h+b*(4.5 if j else 5.5);noc=np.maximum(noc,b*.8)
        h=np.where(k>.3,h+8+3*(i%2)+5*np.exp(-(t_/.16)**2),-1e3);H=np.where(k>.3,somma(H,h,9),H);H=np.where((k>.3)&(t_>.30),np.maximum(H,h),H);m=np.maximum(m,k);x,y=r.p(0);noc=np.maximum(noc,.75*np.exp(-((XX-x)**2+(YY-y)**2)/(W_[0]*.6)**2));dd.append((r,k,t_,u_))
    for a,b in nocche:   # tendini: dal polso a ogni nocca
        s_,d,tt,_=lin([a,((a[0]+b[0])/2,(a[1]+b[1])/2-2),b],22);H[s_]+=5.5*np.exp(-(d/5)**2)*punta(tt,.25,.12)*(m[s_]>.4)
    ve=np.zeros((N,N),np.float32);R=random.Random(seme)
    for u0,a,b in((-.30,.05,.36),(.26,.12,.40),(-.08,.56,.92),(.40,.60,.86))[:4 if P else 0]:
        q=[A.p(a+(b-a)*k/6,u0+.24*math.sin(k*1.7+u0*9)) for k in range(7)];s_,d,tt,_=lin(q,16);ve[s_]=np.maximum(ve[s_],np.exp(-(d/3.6)**2)*punta(tt,.2,.3))
        z=q[3];q=[z,(z[0]+R.uniform(8,16)*verso,z[1]-14),(z[0]+R.uniform(14,26)*verso,z[1]-34)];s_,d,tt,_=lin(q,12);ve[s_]=np.maximum(ve[s_],.8*np.exp(-(d/2.6)**2)*punta(tt,.1,.6))
    if not P:m=m*np.clip(riga(-3)-YY+.5,0,1)
    n1,n2,n3=rm_(30,seme),rm_(7,seme+1),rm_(3,seme+2);H=np.where(m>.4,H+ve*4+n1*1.4+n2*.9+n3*.55,-1e3);H=np.where(m>.4,sfoca(riempi(H,m,3),1.1),-1e3)
    for q in range(5 if gomito else 0):   # grinze del gomito
        a=.5+(q-2)*.012;solco(H,[(gx+verso*(-18+q*3),gy-22+q*11),(gx+verso*4,gy-26+q*13),(gx+verso*24,gy-18+q*9)],3.2,4,2)
    p=fondi(PEL,LIV,np.clip(.36+.30*n1+.30*sm(.1,1,u*verso*(t<.99))-.3*noc,0,1));p=fondi(p,ROT,np.clip(noc*.74,0,1));p=fondi(p,('#7a5a9a','#3a2458','#140a24'),ve*.72);p=fondi(p,('#6a4a3a','#33201e','#120a10'),np.clip(sm(790,858,YY+n1*10)*.8*sm(.0,.5,n2+.8),0,1))   # terra addosso
    nx,ny,_z=normali(sfoca(H,2.5));lx=np.clip(nx*.62+ny*.50,0,1);ta=sm(.34,.62,lx)*sm(.40,.85,np.sin(t*(A.L if P else 0)*(.40+.05*np.sin(t*17))+u*2.6+n1*1.6+n2*.5))*(m>.4)*sm(.03,.08,t)*sm(1.,.93,t);p=fondi(p,('#5a4668','#2a1a3a','#10081a'),ta*.80)
    ma=sm(1.1,1.9,rm_(9,seme+9))*.5;p=fondi(p,('#a87a6a','#5c3a3c','#1c0e18'),ma)
    fi=np.zeros((N,N),np.float32)
    for r,k,t_,u_ in dd:fi=np.maximum(fi,k*sm(.70,1.,t_));
    p=fondi(p,('#b48a8a','#5a2c44','#1a0a1c'),fi*.55);return A,H,m,p,dd
def ossa_china(A,verso,solo=False):   # solo = c'e' soltanto l'avambraccio
    z=.05 if verso>0 else 0.   # la china sulle braccia: segue le ossa, non il bordo
    s=''
    for u,a,b,w in((.06,.56+z,.80,5),(-.52,.62,.86,3.6),(.58,.55+z,.70,3.4),(.34,.10,.36,5),(-.60,.14,.30,3.4),(-.16,.84,.95,3.4),(.22,.86,.96,3.2)):
        if solo:
            if a<.5:continue
            a,b=a*2-1,b*2-1
        s+=brush([A.p(a+(b-a)*k/6,u+.05*math.sin(k*2.1)) for k in range(7)],w,.35,.45,'#1a0c1e',.85)
    for u,a,b in((-.30,.60,.82),(-.10,.12,.34)):
        if solo:a,b=a*.9,b*.9
        s+=brush([A.p(a+(b-a)*k/5,u) for k in range(6)],3.4,.4,.5,'#fbf6da',.42)
    return s
def avvolti(A,giri,seme):   # capelli stretti attorno al polso, come braccialetti
    R=random.Random(seme);s=''
    for t,k in giri:
        for _ in range(k):a=t+R.uniform(-.012,.012);b=a+R.uniform(-.035,.035);q=[A.p(a,-1.02),A.p((a*2+b)/3-.012,-.4),A.p((a+b*2)/3-.012,.4),A.p(b,1.02)];s+=brush([(x+1,y+4) for x,y in q],4.4,.05,.05,'#1a0814',.55)+brush(q,4.6,.02,.02,'#1c0812')+brush(q,2.5,.02,.02,R.choice(('#e88a40','#c05a22','#ffbc70')))
    return s
def pelle_(H,m,p,seme,w=8,**k):b=dict(base=.39,forza=.64,bagno=.16,luc=18,viola=.30,cavo=.046);b.update(k);return pezzo(H,m,p,seme,w,None,q=3,**b)
def unghia(r,l,w,seme,smalto=1.,g=0.,da=.80):   # lunga, storta, con lo smalto che se ne va
    a=r.p(da);b=r.p(1.);d=r.dir(.97);R=random.Random(seme);e=lambda u,n:(b[0]+d[0]*u-d[1]*(n+g*max(0,u/l)**2),b[1]+d[1]*u+d[0]*(n+g*max(0,u/l)**2));L=-math.dist(a,b);Q=cr([e(L,-w*.20),e(L*.7,-w*.46),e(0,-w*.52),e(l*.5,-w*.46),e(l*.86,-w*.26),e(l,-w*.02),e(l*.90,w*.24),e(l*.72,w*.34),e(l*.5,w*.46),e(0,w*.52),e(L*.7,w*.46),e(L,w*.20)],True,6);m=masc(Q)
    X=(XX-b[0])*d[0]+(YY-b[1])*d[1];Y=-(XX-b[0])*d[1]+(YY-b[1])*d[0]-g*np.clip(X/l,0,1)**2;q=(X-L)/(l-L);H=np.sqrt(np.clip(1-(Y/(w*.56))**2,0,1))*w*.42+3*np.sin(np.clip(q,0,1)*3.14)+rm_(5,seme)*.25;p=fondi(UNG,('#8a6a58','#4a2c30','#180a14'),np.clip(sm(.25,.0,q)*.5+sm(.78,1.,q)*.55+rm_(6,seme+1)*.12,0,1))
    sc=sm(.10,.32,q-.12*rm_(8,seme+2)-.06*rm_(3,seme+3))*sm(1.02,.80,q+.14*rm_(6,seme+4))*smalto;p=fondi(p,SMA,np.clip(sc*1.5-.2,0,1));H=H+1.1*np.clip(sc*1.5-.2,0,1);return pezzo(H,m,p,seme+5,4.2,None,q=2,base=.42,forza=.60,bagno=.95,luc=26,viola=.15,cavo=.05),m
def dita_china(dd,da=(.26,.26,.26,.26,.2)):   # il contorno di ogni dito, aperto dove nasce, e le grinze sulle nocche
    s=''
    for i,(r,k,t_,u_) in enumerate(dd):
        a=da[i%len(da)]
        for u in(-1,1):s+=brush(r.bordo(u,a,.985),5.2,.30,.05)
        for q in r.ti[1:-1]:
            q=float(q)
            for dq in(-.030,.0,.030):s+=brush([r.p(q+dq+.010,-.52),r.p(q+dq-.006,0),r.p(q+dq+.010,.50)],2.4,.4,.4,'#2a1024',.72)
            s+=brush([r.p(q-.05,-.25),r.p(q,-.38),r.p(q+.05,-.25)],2.6,.3,.5,'#fbf4d6',.55)
    return s
SX=dict(P=[(452,890),(388,798),(306,706),(246,618),(300,548),(366,494),(430,444)],W=[58,50,48,62,58,50,42],gomito=(238,620,31),seme=600,verso=-1,DORSO=[(414,430),(446,392),(484,350),(520,330),(538,352),(534,400),(528,446),(504,468),(462,474),(426,470)],
    DITA=[([(478,392),(494,338),(524,300),(566,284)],[34,26,27,19]),([(516,350),(570,318),(630,322),(676,346)],[31,27,24,17]),([(518,386),(578,358),(642,366),(692,394)],[32,28,25,17]),([(514,420),(574,398),(634,408),(680,436)],[31,26,23,16]),([(506,448),(556,436),(606,446),(642,468)],[28,23,20,14])],nocche=[((430,434),(514,348)),((434,444),(516,384)),((436,454),(512,418)),((438,462),(504,446))])
DX=dict(P=[(752,890),(820,798),(902,694),(962,588),(938,502),(904,424),(872,352)],W=[58,50,48,62,58,50,42],gomito=(972,590,31),seme=640,verso=1,DORSO=[(850,362),(826,330),(808,290),(812,262),(836,246),(866,244),(888,258),(898,296),(896,340),(888,372)],
    DITA=[([(838,334),(800,316),(768,284),(748,250)],[34,27,27,18]),([(822,272),(806,218),(774,204),(744,226)],[31,27,24,16]),([(840,256),(832,194),(808,152),(778,128)],[31,27,23,15]),([(862,252),(872,184),(862,134),(840,96)],[30,26,22,15]),([(882,266),(914,212),(926,164),(920,120)],[27,22,20,13])],nocche=[((868,350),(824,276)),((874,346),(842,260)),((880,346),(862,256)),((886,348),(880,268))])
# ═══ LA FRONTE: quello che spunta. Sotto le sopracciglia, meglio non scavare
def fronte(dy=0,ciglia=True):
    HL=[(x,min(852,y+dy)) for x,y in K_HL];g=lambda P:[(x,y+dy) for x,y in P]
    m=masc(cr(g([(480,900),(476,846),(484,806),(508,772),(550,748),(600,740),(650,748),(692,772),(716,806),(724,846),(720,900)]),True))*np.clip(riga(-8)-YY+.5,0,1);H=gonfia(m,92,900,4);bozza(H,546,822+dy,42,15,15,-6);bozza(H,654,822+dy,42,15,15,6);bozza(H,600,836+dy,14,20,-10)
    for P,w,h in(([(506,806),(550,797),(600,803),(650,797),(694,806)],4.2,8),([(500,788),(540,783),(566,786)],3.6,5),([(588,840),(591,822),(586,808)],4,9),([(612,840),(609,822),(614,808)],4,9)):solco(H,g(P),w,h,5)
    n1,n2=rm_(26,660),rm_(6,661);ve=np.zeros((N,N),np.float32)
    for P,w in(([(490,846),(502,822),(497,804),(512,790)],4),([(502,822),(516,814),(522,800)],3),([(710,846),(699,822),(704,804),(690,790)],4),([(699,822),(684,814)],3)):s_,d,t,_=lin(g(P),16);ve[s_]=np.maximum(ve[s_],np.exp(-(d/w)**2)*punta(t,.2,.3))
    att=np.zeros((N,N),np.float32)
    for x,y in HL[1:-1]:att=np.maximum(att,np.exp(-(((XX-x)/15)**2+((YY-y-8)/12)**2)))
    H=H+ve*4+n1*1.2+n2*.8+rm_(3,662)*.5+5*att;p=fondi(PEL,LIV,np.clip(.30+.30*n1+.35*sm(640,760,XX),0,1));p=fondi(p,ROT,np.clip(att*.95+.25*np.exp(-((YY-836-dy)/20)**2),0,1));p=fondi(p,('#7a5a9a','#3a2458','#140a24'),ve*.75);p=fondi(p,('#6a4a3a','#33201e','#120a10'),np.clip(sm(826,850,YY+n1*8)*.8,0,1))
    s=pelle_(H,m,p,663,8)
    R=random.Random(5)
    for x,y in HL[1:-1]:   # dove la pelle tira: puntini di sangue e radici in vista
        for _ in range(3):a,b=x+R.uniform(-13,13),y+R.uniform(4,13);s+=f'<ellipse cx="{a:.1f}" cy="{b:.1f}" rx="{R.uniform(1.6,3.1):.1f}" ry="{R.uniform(1.8,3.6):.1f}" fill="#7a0c20" opacity=".9"/><circle cx="{a-.7:.1f}" cy="{b-1:.1f}" r=".9" fill="#ff9a90" opacity=".8"/>'
        for _ in range(5):a,b=x+R.uniform(-15,15),y+R.uniform(6,16);s+=brush([(a,b),(a+(600-a)*.03,b-9),(a+(600-a)*.07,b-20)],2.2,.5,.2,'#7a2c18',.9)
    for sg in(-1,1):   # le sopracciglia, aggrottate, mezze sotto terra
        for i in range(46 if ciglia else 0):
            k=i/45;x=600+sg*(20+k*84)+R.uniform(-3,3);y=836+dy-18*math.sin(min(1,k*1.25)*1.9)+k*12+R.uniform(-5,5);g=math.radians(-62+48*k+R.uniform(-9,9));l=R.uniform(15,24)*(1-.3*k);s+=brush([(x,y),(x+sg*math.cos(g)*l*.5,y+math.sin(g)*l*.5+1),(x+sg*math.cos(g)*l+sg*2,y+math.sin(g)*l+5)],4.2,.15,.7,R.choice((INK,'#3a1016','#6a2414','#a8501e','#d47a34')),.95)
    return s,m
# ═══ LA FELCE: gambi neri come fil di ferro, ventagli con l'orlo arricciato
def felce_v(P,n,z,seme,dove=None):
    R=random.Random(seme);A=Riga(P,[2.2]+[6.5]*(len(P)-2)+[2.5]);H=np.full((N,N),-1e3,np.float32);M=np.zeros((N,N),np.float32);I=M-1;V=M*0;O=M*0;s='';U=[]
    for i in range(n):
        t=.20+.80*i/(n-1);x,y=A.p(t);d=A.dir(t);sg=1 if i%2 else -1;g=math.atan2(d[1],d[0])+(sg*R.uniform(.80,1.15) if i<n-1 else 0);l=z*(.55+.10*R.random());b=(x+math.cos(g)*l*.55,y+math.sin(g)*l*.55);U.append((b,g+R.uniform(-.16,.16),z*(1.12-.40*t)*R.uniform(.88,1.12),R.uniform(.82,1.02),i));s+=brush([(x,y),((x+b[0])/2,(y+b[1])/2+1),b],3.6,.05,.2,'#160810')
    for b,g,r,ap,i in U:
        a0,a1,b0,b1=int(max(0,b[1]-r*1.3)),int(min(N,b[1]+r*1.3)),int(max(0,b[0]-r*1.3)),int(min(N,b[0]+r*1.3));f=np.s_[a0:a1,b0:b1];X,Y=XX[f]-b[0],YY[f]-b[1];q=np.hypot(X,Y);th=np.arctan2(-X*math.sin(g)+Y*math.cos(g),X*math.cos(g)+Y*math.sin(g));k=np.clip(1-(np.abs(th)/ap)**3.2,0,1);Rr=r*(k**.30)*(1+.045*np.cos(th*9+i)-.10*np.exp(-((th-.12*(i%3-1))/.07)**2)-.07*np.exp(-((np.abs(th-.02*i)-.46)/.06)**2));mm=np.clip((Rr-q)+.5,0,1)*(np.abs(th)<ap)
        h=9*np.clip(q/r,0,1)-7*np.clip(q/r,0,1)**4*1.3+1.6*np.cos(th*26)*sm(.15,.5,q/r)+5*np.cos(th/ap*1.5)+(i%3)*5;h=np.where(mm>.4,h,-1e3);v=h>H[f];H[f]=np.where(v,h,H[f]);I[f]=np.where(v,i,I[f]);V[f]=np.where(v,np.exp(-((np.cos(th*13)-1)/.10)**2)*sm(.1,.4,q/r),V[f]);O[f]=np.where(v,sm(.80,.95,q/np.maximum(Rr,1)),O[f]);M[f]=np.maximum(M[f],mm)
    e=np.zeros((N,N),np.float32)
    for d_,ax in((1,0),(1,1),(-1,0),(-1,1)):e=np.maximum(e,(np.roll(I,d_,ax)!=I)*(H>-900))
    if dove is not None:M=M*dove
    p=fondi(FEL,('#7ea04a','#28542a','#0a160e'),np.clip(.35+.4*rm_(18,seme),0,1));p=fondi(p,('#e8f0a0','#7ea03c','#24361a'),V*.5);p=fondi(p,('#c08a4a','#6a3c1e','#201010'),O*.80);p=fondi(p,(INK,)*3,np.clip(sfoca(e,1.2)*2.4-.15,0,1))
    st=brush(A.P,7.5,.30,.5,'#160810')+brush([(x-1.4,y-1.4) for x,y in A.P],2.2,.2,.6,'#a88cc0',.75);return tinta_(INK,contorno_k(np.maximum(M,netta(A.h()[1])),7,seme+4))+st+s+pezzo(H,M,p,seme+3,5,None,q=2,base=.42,forza=.58,bagno=.35,luc=22,viola=.15,cavo=.05),np.maximum(M,netta(A.h()[1]))
# ═══ TUTTO INSIEME
def sotto(m,M,dx=8,dy=13,s=9,k=.72):return ombra(m,dx,dy,s,k,np.clip(M*(1-m),0,1))   # ombra solo su quello che c'e' dietro, mai nel vuoto
def terra_(P=None,dove=1.):   # la terra smossa: si alza dove qualcosa sta uscendo
    P=P or [(398,868),(402,848),(418,838),(440,834),(466,838),(486,846),(520,840),(556,845),(600,841),(640,846),(682,841),(714,846),(736,838),(760,834),(782,838),(797,848),(800,868),(740,900),(600,910),(460,900)];m=masc(cr(P,True,8))*np.clip(riga()-YY+.5,0,1)*dove;b,i=squame(12,701,1.,.74,.05,XX+rm_(9,702)*3,YY+rm_(9,703)*3);H=gonfia(m,16,400,3)+7*sm(0,.9,b)**.6+rm_(5,704)*1.2
    p=fondi(('#a06c46','#4e3024','#160b0f'),('#6e4632','#2e1b1a','#0e060a'),np.clip(i*1.3-.1,0,1));p=fondi(p,('#e0c08a','#94683e','#321c18'),(i>.90)*sm(.1,.5,b)*.8);return pezzo(H,m,p,705,4,None,1.*(YY<riga(-9))*dove,q=2,base=.36,forza=.60,bagno=.10,luc=16)
def intera():
    fs,fm=fronte();C=Chioma()
    sciolta(C,[(586,376),(556,298),(498,230),(420,196),(336,206),(274,262),(262,322),(286,366)],[66,66,64,62,58,56,58,62],4,3,z0=16)
    sciolta(C,[(604,372),(596,300),(622,226),(614,152),(562,100),(494,84),(440,98)],[60,60,58,54,52,54,58],4,5,z0=34)
    sciolta(C,[(624,376),(664,320),(706,274),(744,238)],[56,44,34,26],3,7,z0=26,fili=0,fino=1.);treccia(C);v=YY>738;C.H[v]=C.H0[v]=-1e3;C.M[v]=C.MP[v]=0;C.I[v]=-1;tirati(C)   # la treccia non scende mai sulla fronte
    cap=C.dipingi(700,4.4);M=np.maximum(fm,C.MP);V=np.maximum(fm,C.M)   # M: contorno grosso; V: tutto quello che si vede
    a_s=braccio(**SX);a_d=braccio(**DX);T_=Chioma();sciolta(T_,[(730,250),(744,230),(744,200),(734,166)],[22,26,40,62],4,9,z0=10,sec=.30,fino=.62,da=.06,sparsi=1.15,lung=.80);tuft=T_.M.copy()
    U=lambda dd,q:[unghia(r,*v) for (r,*_),v in zip(dd,q)]
    us=U(a_s[4],((26,17,801,1.,3.),(32,16,802,1.,5.),(36,16,803,1.,6.),(22,15,804,0.,2.),(30,13,805,1.,5.)));ud=U(a_d[4],((26,16,811,1.,-3.),(28,15,812,1.,-4.),(36,15,813,1.,-6.),(38,14,814,1.,-5.),(32,12,815,0.,-5.)))
    s=fs+sotto(C.M,fm,4,10,6,.6)+cap+ribelli(ASSE,13,37,lun=(34,84))+ribelli(Riga([(556,298),(498,230),(420,196),(336,206)],[66]*4),7,32,lun=(40,90))
    f1,m1=felce_v([(552,560),(500,556),(444,590),(412,646)],8,44,901);f2,m2=felce_v([(656,500),(706,520),(748,570),(764,636)],8,42,902);f3,m3=felce_v([(316,216),(282,172),(234,146),(178,148)],7,40,903);f4,m4=felce_v([(660,668),(706,676),(742,712)],6,34,904)
    for f,k in((f1,m1),(f2,m2),(f3,m3),(f4,m4)):s+=sotto(k,V,6,10,7,.65)+f;V=np.maximum(V,k)
    for (A,H,m,p,dd),us_,sd in((a_s,us,620),(a_d,ud,650)):
        s+=sotto(m,V)+pelle_(H,m,p,sd)+ossa_china(A,1 if sd==650 else -1)+avvolti(A,((.90,4),(.79,2)) if sd==650 else ((.62,3),),sd)+dita_china(dd)
        if sd==650:   # la ciocca passa tra indice e pollice
            dv=1-np.clip(sfoca(np.maximum(dd[0][1]*sm(.35,.45,dd[0][2]),dd[1][1]*sm(.30,.40,dd[1][2])),1.2)*1.3,0,1);s+=sotto(tuft,np.maximum(V,m)*dv,5,8,5,.6);T_.M=T_.M*dv;s+=T_.dipingi(710,4,dove=dv)
        M=np.maximum(M,m);s+=''.join(a for a,_ in us_)
        for _,k in us_:M=np.maximum(M,k)
        V=np.maximum(V,M)
    return M,np.maximum(V,tuft),s
def pianta():
    M,V,s=intera();terra=np.clip(YY-riga(-8),0,1)*np.clip(riga(60)-YY,0,1)*sm(196,180,np.abs(XX-600));return tinta_(INK,contorno_k(M,12,61)*(1-terra))+s+terra_()
if __name__=='__main__':random.seed(1818);_n[0]=190000;scrivi('pianta-capel',pianta())
