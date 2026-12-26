# Capelvenere, pianta della Tana. Tema: nomi veri di piante presi alla lettera. Una treccia di capelli di rame cresce dalla terra, ma i capelli sono di qualcuno:
# spunta solo la fronte, e due braccia magre che la treccia se la fanno da sole. Una mano stringe, l'altra tira su una ciocca e guarda le doppie punte.
# Dai capelli nasce la felce vera: gambi neri lucidi e foglioline a ventaglio
import sys
from dente import *
from resina import _n
RAME=('#ffa458','#a43a14','#330a1a');CUPO=('#c05424','#621a10','#1c0516');SECCO=('#ffe6ac','#dc9a54','#5e2622')   # capelli: al sole, dentro, punte bruciate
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
    def __init__(s):z=lambda v=0.:np.full((N,N),v,np.float32);s.H,s.M,s.I,s.F,s.G,s.K,s.Lu,s.Bu,s.MP,s.H0,s.Sc,s.Ch,s.To=z(-1e3),z(),z(-1),z(),z(),z(),z(),z(),z(),z(-1e3),z(),z(),z();s.n=0;s.fini=''   # To: il tono di ogni ciocca; fini: i capelli singoli, disegnati per ultimi
    def metti(s,r,z,seme,secco=None,luce=None,cupo=0.,fg=(2.3,9.),liscia=1.,punte=False):   # z = quanto sta in alto lungo la ciocca
        q_=np.linspace(0,1,60);wm=max(r.w(q) for q in q_);f_,d,t,lato=lin(r.P,wm/2+5,r.n);w=np.interp(t,q_,[r.w(q)/2 for q in q_]);u=np.clip(d/w,0,1)*lato;m=np.clip(w-d+.5,0,1).astype(np.float32)
        h=np.sqrt(np.clip(1-u*u,0,1))*w*r.sch+np.interp(t,q_,[z(q) for q in q_]);f,g=fibre(u,t,wm,r.L,seme,*fg);a=np.minimum(1,w/7);h0=np.where(m>.45,h,-1e3);h=h+(f*.80+g*1.7*np.minimum(1,w/18))*a*liscia;h=np.where(m>.45,h,-1e3);v=h0>s.H0[f_];s.H0[f_]=np.where(v,h0,s.H0[f_]);s.n+=1
        k=np.zeros(t.shape) if secco is None else np.clip(np.interp(t,q_,[secco(q) for q in q_])+g*.10*(t>.4),0,1);l=np.zeros(t.shape)
        for a_,b,c in(luce or ()):l=np.maximum(l,c*np.exp(-((t-a_+.035*g+.03*f)/b)**2)*np.clip(1.15-u*u*1.3,0,1))
        R=random.Random(seme*7+s.n);sc,ch=np.zeros(t.shape,np.float32),np.zeros(t.shape,np.float32);nl=max(2,int(wm/2.0)) if wm>7 else 0
        for j in range(nl):   # capello per capello: una riga di china o di luce che segue la ciocca, comincia e finisce dove vuole
            c=-.90+1.80*(j+R.uniform(.1,.9))/nl;a0=R.uniform(-.25,.42);a1=a0+R.uniform(.45,1.);v_=c+.07*np.sin(t*R.uniform(4,9)+R.uniform(0,6));o=np.exp(-((u-v_)*w/R.uniform(.62,1.02))**2)*sm(a0,a0+.12,t)*sm(a1,a1-.22,t)*np.minimum(1,w/9)
            if j%2:ch=np.maximum(ch,o*R.uniform(.5,1))
            else:sc=np.maximum(sc,o*R.uniform(.55,1))
        for A,x in((s.Sc,sc),(s.Ch,ch),(s.H,h),(s.I,s.n),(s.F,f),(s.G,g),(s.K,k),(s.Lu,l),(s.Bu,cupo),(s.To,R.uniform(-1,1))):A[f_]=np.where(v,x,A[f_])
        s.M[f_]=np.maximum(s.M[f_],m)
        s.MP[f_]=np.maximum(s.MP[f_],m*sm(3.6,8.5,w))   # il contorno grosso si spegne da solo dove la ciocca si assottiglia
        return r
    def orli(s,w=1.2):   # l'inchiostro tra una ciocca e l'altra
        I=s.I;e=np.zeros((N,N),np.float32)
        for d,ax in((1,0),(1,1),(-1,0),(-1,1)):e=np.maximum(e,(np.roll(I,d,ax)!=I)*(np.roll(I,d,ax)>=0)*(s.H>-900)*(.45+.55*sm(.5,2.4,np.abs(np.roll(s.H0,d,ax)-s.H0))))
        return np.clip(sfoca(e.astype(np.float32),w)*2.3-.10+.22*rm_(9,517),0,1)*(s.M>.4)
    def dipingi(s,seme,w=8,scuro=0.,dove=1):
        H,M=np.where(s.M>.4,s.H,0),np.clip(sfoca(s.M,.6)*1.5-.20,0,1);H=np.where(H<-900,0,H);H=np.where(s.M>.4,sfoca(riempi(H,s.M,3),.8),0);s.F,s.G,s.K,s.Lu,s.Bu,s.To=(sfoca(q,.8) for q in(s.F,s.G,s.K,s.Lu,s.Bu,s.To));Hr=riempi(H,s.M,3);cav=np.clip((sfoca(Hr,10)-H)/24,0,1)
        p=fondi(RAME,CUPO,np.clip(.26-.15*s.G-.08*s.F+.24*s.To+.70*cav+s.Bu+.10*rm_(40,518),0,1));p=fondi(p,SECCO,s.K);p=fondi(p,('#ffcf88','#cc6428','#4a1620'),np.clip((sm(.4,1.7,s.F)*.42+.30*sm(.2,1.,-s.To))*(1-cav),0,1))
        p=fondi(p,('#fff2c0','#ffb45c','#92301a'),np.clip(s.Lu*(.62+.34*s.F+.18*s.G),0,1));ch=np.clip(sm(.55,1.40,-s.F)*.40+sm(.95,1.75,-s.G)*.70,0,1)*(1-.60*s.K);p=fondi(p,('#5a1a12','#260812','#10030c'),np.clip(ch*1.05,0,1));p=fondi(p,('#ffe0a4','#f29a4c','#7a2a18'),np.clip(s.Ch*.86*(1-.6*cav),0,1));p=fondi(p,('#3c0f12','#1e0710','#10030c'),np.clip(s.Sc*.84,0,1));p=fondi(p,('#1c0610',)*3,s.orli())
        return pezzo(H,M,p,seme,w,None,dove,q=2,fino=.7,base=.40,forza=.56,bagno=.26*(1-s.K),luc=22,viola=.20,cavo=.050,scuro=.26*cav+scuro)+s.fini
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
            r=Riga([q(sg*.42,-.55),q(sg*.80,-.10),q(sg*.95,.62),q(sg*.74,1.50),q(sg*.26,2.20),q(-sg*.26,2.78),q(-sg*.52,3.10)],[v*W(t0+pa)*wj for v in(8,38,60,62,56,34,6)],.62)
            C.metti(r,lambda t,j=j:-32+(48+3*(j==2))*float(sm(0,.32,t))-50*float(sm(.58,1,t)),i*3+j+20,luce=((.40,.09,1.),(.60,.04,.5)),cupo=.12 if sg>0 else 0.,fg=(1.9,6.5))
HL=[(600+q*122,y) for q,y in((-1.0,852),(-.97,828),(-.88,804),(-.74,786),(-.57,774),(-.40,769),(-.25,772),(-.11,781),(.02,790),(.14,782),(.28,773),(.43,769),(.60,775),(.76,788),(.89,806),(.97,830),(1.0,852))]   # l'attaccatura, con la punta in mezzo
K_HL=HL
def tirati(C,dy=0):   # i capelli tirati dalla fronte alla treccia: a punta dove nascono
    for g in range(2):
        for i,(x,y) in enumerate([(x,min(852,y+dy)) for x,y in(HL if g==0 else [((a[0]+b[0])/2,(a[1]+b[1])/2-5) for a,b in zip(HL,HL[1:])])]):
            k=(x-600)/122;b=(600+k*64,704+abs(k)*18);m_=((x*.62+b[0]*.38)+k*24,(y*.50+b[1]*.50)-15*(1-abs(k)));C.metti(Riga([(x+k*2,min(y+9,846)),(x*.92+m_[0]*.08,y*.86+m_[1]*.14),m_,b,(600+k*34,672)],[3,20,29,27,20],.50),lambda t,k=k,g=g:4+30*math.sqrt(max(0,1-k*k))+12*float(sm(0,.4,t))+g*3-64*float(sm(.68,1,t)),i+60+g*30,luce=((.44+.05*k,.08,1.),(.62,.04,.4)),cupo=.10*abs(k)+.06*(k>.2),fg=(1.8,5.5))
# ═══ CIOCCHE SCIOLTE: un fascio solo che si apre, e in fondo ogni capello si spacca in due
def filo(Q,w,R,scuro=False):   # un capello solo: ombra d'inchiostro, corpo, un filo di luce
    return brush(Q,w+1.9,.30,.70,'#1c0812',.80)+brush(Q,w,.30,.72,R.choice(('#e88640','#cc6428','#f6ac60','#b84e1e')))
def coda(Q,w,R):   # la fine della ciocca, ripassata: inchiostro sotto, rame sopra, un filo di luce. Comincia a punta, quindi si fonde con la ciocca
    c,l=R.choice((('#d87836','#ffc67e'),('#c25a24','#f4a45a'),('#e48e46','#ffdb9e'),('#a9461c','#e58a46')));return brush(Q,w+2.2,.55,.62,'#1c0812',.88)+brush(Q,w,.55,.62,c)+brush([(x-w*.14,y-w*.16) for x,y in Q],max(1.1,w*.34),.60,.75,l,.92)
def sciolta(C,P,W,n,seme,z0=0,sec=.74,fili=9,fino=.80,da=.44,sparsi=1.,lung=1.,gr=1.,apre=1.):
    # fili ciocche sottili che s'intrecciano piano per tutta la lunghezza, ognuna finisce dove vuole e si assottiglia fino a sparire. Due su tre si aprono in due: e' la stessa ciocca che si divide, senza giunture
    R=random.Random(seme);A=Riga(P,W);chiuso=not fili;m=fili or n+2;S=np.linspace(0,1,13)
    for j in sorted(range(m),key=lambda j:-abs(j-(m-1)/2)+R.uniform(-1.6,1.6)):
        o=(j-(m-1)/2)/((m-1)/2)+R.uniform(-.09,.09);f=R.uniform(0,6.28);g_=R.uniform(4.2,6.4);te=1. if chiuso else R.uniform(.80,.97)-.07*o*o;of=lambda q:o*(.60+.26*sparsi*float(sm(.55,1,q)))+.17*math.sin(q*g_+f)*(1-.4*q)
        K=[np.array(A.p(q*te,of(q))) for q in S];wz=[A.w(q*te)*(1.55/m+.13)*gr for q in S]
        if not chiuso:   # oltre la fine: segue la curva, si apre a ventaglio
            d=A.dir(min(.985,te));g=math.atan2(d[1],d[0]);l=R.uniform(64,136)*lung;cu=R.uniform(-.30,.30)
            for k in range(1,6):a=g+(o*sparsi*.42+cu)*(k/5);K.append(K[-1]+np.array((math.cos(a),math.sin(a)))*l/5)
            wz+=[wz[-1]]*5
        L=len(K);T=np.linspace(0,1,L);wz=[w if chiuso else max(2.6,w*(1-float(np.clip((t-.46)/.54,0,1))**1.25)) for w,t in zip(wz,T)];zz=z0+8*math.cos(f+2)-5*abs(o);z=lambda t,zz=zz,f=f:zz+5*math.sin(t*g_+f+1.6);se=None if chiuso else (lambda t:.92*float(sm(.50,.97,t)))
        lu=((.24+.03*o,.05,.95),(.47+.05*o,.055,1.),(.70,.04,.45));D=[K[min(L-1,i+1)]-K[max(0,i-1)] for i in range(L)];Nn=[np.array((-d[1],d[0]))/(math.hypot(*d)+1e-9) for d in D]
        i0=int(L*.42)
        if chiuso or j%3==1:
            C.metti(Riga([tuple(p) for p in K],[max(w,1.) for w in wz],.66),z,seme*7+j,secco=se,luce=lu,fg=(1.5,4.6),punte=not chiuso)
            if not chiuso:C.fini+=coda([tuple(p) for p in K[i0:]],wz[i0]*.62,R)
            continue
        ts=R.uniform(.66,.78);ap=R.uniform(15,27)*lung*apre
        for s_ in(-1,1):
            Q=[tuple(p+k*s_*(w*.21+ap*float(np.clip((t-ts)/(1-ts),0,1))**1.55)) for p,k,w,t in zip(K,Nn,wz,T)]
            C.metti(Riga(Q,[max(w*.66,2.4) for w in wz],.70),lambda t,z=z,s_=s_:z(t)+.8*s_,seme*7+j*2+(s_>0)+40,secco=se,luce=lu,fg=(1.5,4.6),punte=True);C.fini+=coda(Q[i0:],wz[i0]*.44,R)
    if chiuso:return
    for i in range(int(13*lung)):   # i capelli singoli, sopra a tutto: qualcuno esce dal fascio
        t0=R.uniform(.12,.62);o=R.uniform(-1.05,1.05);te=R.uniform(.86,1.);f=R.uniform(0,6);Q=[A.p(t0+(te-t0)*k/6,o*(.72+.30*k/6)+.16*math.sin(k*.9+f)) for k in range(7)];d=A.dir(min(.985,te));g=math.atan2(d[1],d[0]);l=R.uniform(40,120)*lung;c=o*.45*sparsi+R.uniform(-.35,.35)
        for k in range(1,5):a=g+c*k/4;Q.append((Q[-1][0]+math.cos(a)*l/4,Q[-1][1]+math.sin(a)*l/4))
        C.fini+=filo(Q,1.9,R)
        if i%2:   # anche il capello da solo ha la doppia punta
            e,b=Q[-1],Q[-2]
            for s_ in(-1,1):h=a+s_*.34;C.fini+=filo([b,((b[0]+e[0])/2,(b[1]+e[1])/2),(e[0]+math.cos(h)*9,e[1]+math.sin(h)*9),(e[0]+math.cos(h+s_*.3)*20,e[1]+math.sin(h+s_*.3)*20)],1.6,R)
def ribelli(A,n,seme,a=.03,b=.95,lun=(30,90)):   # i capelli che scappano: lunghi, sottili, curvi
    R=random.Random(seme);s=''
    for i in range(int(n*1.7)):
        t=R.uniform(a,b);sg=R.choice((-1,1));p=A.p(t,sg*R.uniform(.45,.86));d=A.dir(t);g=math.atan2(d[1],d[0])+sg*R.uniform(.04,.34);l=R.uniform(*lun)*1.25;c=sg*R.uniform(-.5,1.3);q=[p]
        for k in range(1,6):h=g+c*(k/5)**1.4;q.append((q[-1][0]+math.cos(h)*l/5,q[-1][1]+math.sin(h)*l/5))
        s+=brush(q,3.7,.45,.70,'#1c0812',.85)+brush(q,1.8,.45,.75,R.choice(('#e88a40','#c05a22','#ffbc70')))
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
    # una fronda vera: il gambo nero manda rametti sottili, e ogni rametto porta tre ventagli attaccati al loro picciolo
    R=random.Random(seme);A=Riga(P,[2.4]+[5.6]*(len(P)-2)+[2.]);H=np.full((N,N),-1e3,np.float32);z0=lambda v=0.:np.full((N,N),v,np.float32);M,I,V,O,B,G,So=z0(),z0(-1),z0(),z0(),z0(),z0(),z0();U=[];gam=[]
    for i in range(n):
        t=.16+.84*i/(n-1);x,y=A.p(t);d=A.dir(t);g0=math.atan2(d[1],d[0]);sg=1 if i%2 else -1;fine=i==n-1;g=g0+(0 if fine else sg*R.uniform(.72,1.0));l=z*(1.10-.55*t)*R.uniform(.92,1.12)*(.5 if fine else 1);cu=-sg*.35;Q=[(x,y)]
        for k in range(1,4):a=g+cu*k/3;Q.append((Q[-1][0]+math.cos(a)*l/3,Q[-1][1]+math.sin(a)*l/3))
        gam.append(Q);r=z*(.98-.34*t)
        for w_,k,s2 in((.52,1,-1),(.78,2,1),(1.,3,0)):   # due ai lati, uno in cima
            if fine and k==1:continue
            p=Q[k];h=g+cu*k/3+s2*R.uniform(.75,1.05);c=(p[0]+math.cos(h)*r*(.20 if s2 else .05),p[1]+math.sin(h)*r*(.20 if s2 else .05))
            if s2:gam.append([p,((p[0]+c[0])/2+1,(p[1]+c[1])/2),c])
            U.append((c,h+R.uniform(-.14,.14),r*(1. if not s2 else .84)*R.uniform(.90,1.10),R.uniform(.84,1.10),R.choice((3,3,4)),R.random(),k))
    U.sort(key=lambda q:q[6]+q[5]*.8)
    for i,(b,g,r,ap,lo,tn,_) in enumerate(U):
        a0,a1,b0,b1=int(max(0,b[1]-r*1.2)),int(min(N,b[1]+r*1.2)),int(max(0,b[0]-r*1.2)),int(min(N,b[0]+r*1.2));f=np.s_[a0:a1,b0:b1];X,Y=XX[f]-b[0],YY[f]-b[1];q=np.hypot(X,Y);th=np.arctan2(-X*math.sin(g)+Y*math.cos(g),X*math.cos(g)+Y*math.sin(g));e=np.clip(th/ap,-1.2,1.2);k=np.clip(1-np.abs(e)**4.5,0,1)
        fa=np.abs(np.cos(e*1.5708*lo+(0 if lo%2 else 1.5708)));Rr=r*k**.34*(.77+.23*fa**.50)*(1+.05*np.sin(e*5+i*1.7));mm=np.clip((Rr-q)*1.1+.5,0,1)*(np.abs(e)<1);u=q/np.maximum(Rr,1)
        nv=lo*2+1;v1=1-np.abs(np.cos(e*1.5708*nv));v2=1-np.abs(np.cos(e*3.1416*nv));ve=np.maximum(np.exp(-(v1*r*u/2.0)**2)*0+np.exp(-((np.abs(np.sin(e*1.5708*nv)))*u*r*ap/nv/.80)**2)*sm(.10,.3,u),np.exp(-((np.abs(np.sin(e*3.1416*nv)))*u*r*ap/nv/2/.65)**2)*sm(.52,.66,u)*.8)
        h=7*np.sin(np.clip(u,0,1)*2.2)+2.6*fa*u-1.0*ve+i*.9-5*np.clip(e*math.cos(g+1.57)+0,-1,1)*u;h=np.where(mm>.4,h,-1e3);vv=h>H[f]
        so=np.exp(-((u-.90)/.045)**2)*sm(.80,.95,fa)*sm(.95,.80,np.abs(e))
        for T_,x in((H,h),(I,i),(V,ve),(O,sm(.88,.98,u)),(B,sm(.46,.0,u)),(G,tn),(So,so)):T_[f]=np.where(vv,x,T_[f])
        M[f]=np.maximum(M[f],mm)
    e=np.zeros((N,N),np.float32)
    for d_,ax in((1,0),(1,1),(-1,0),(-1,1)):e=np.maximum(e,(np.roll(I,d_,ax)!=I)*(H>-900))
    if dove is not None:M=M*dove
    Hs=np.where(M>.4,sfoca(riempi(np.where(H<-900,0,H),M,3),.7),0);cav=np.clip((sfoca(riempi(Hs,M,3),5)-Hs)/9,0,1)
    p=fondi(('#c4e07c','#5a9440','#12281a'),('#7fae52','#2f6234','#0a1812'),np.clip(.15+.75*G+.5*cav+.25*rm_(20,seme),0,1));p=fondi(p,('#5c7a48','#28402e','#120c18'),B*.75);p=fondi(p,('#eef6b4','#9cc456','#2c4a20'),np.clip(V*.62*(1-B),0,1));p=fondi(p,('#e6ec9a','#94a844','#33401c'),O*.55);p=fondi(p,('#b06a34','#5a2a18','#1c0c0e'),np.clip(So*1.1,0,.92));p=fondi(p,('#0f1a14',)*3,np.clip(sfoca(e,.9)*1.9-.12,0,.94))
    st=''.join(brush(q,5.4,.02,.12,'#120810') for q in gam)+brush(A.P,8.4,.30,.15,'#120810');lu=''.join(brush([(x-.7,y-.7) for x,y in q],2.3,.05,.2,'#94709a',.95) for q in gam)+brush([(x-1.3,y-1.3) for x,y in A.P],3.,.2,.3,'#a98cb8',.95)
    return tinta_(INK,contorno_k(np.maximum(M,netta(A.h()[1])),4.6,seme+4))+st+lu+pezzo(Hs,M,p,seme+3,2.6,None,q=2,base=.44,forza=.62,bagno=.30,luc=24,viola=.12,cavo=.06),np.maximum(M,netta(A.h()[1]))
# ═══ TUTTO INSIEME
def sotto(m,M,dx=8,dy=13,s=9,k=.72):return ombra(m,dx,dy,s,k,np.clip(M*(1-m),0,1))   # ombra solo su quello che c'e' dietro, mai nel vuoto
def terra_(P=None,dove=1.):   # la terra smossa: si alza dove qualcosa sta uscendo
    P=P or [(398,868),(402,848),(418,838),(440,834),(466,838),(486,846),(520,840),(556,845),(600,841),(640,846),(682,841),(714,846),(736,838),(760,834),(782,838),(797,848),(800,868),(740,900),(600,910),(460,900)];m=masc(cr(P,True,8))*np.clip(riga()-YY+.5,0,1)*dove;b,i=squame(12,701,1.,.74,.05,XX+rm_(9,702)*3,YY+rm_(9,703)*3);H=gonfia(m,16,400,3)+7*sm(0,.9,b)**.6+rm_(5,704)*1.2
    p=fondi(('#a06c46','#4e3024','#160b0f'),('#6e4632','#2e1b1a','#0e060a'),np.clip(i*1.3-.1,0,1));p=fondi(p,('#e0c08a','#94683e','#321c18'),(i>.90)*sm(.1,.5,b)*.8);return pezzo(H,m,p,705,4,None,1.*(YY<riga(-9))*dove,q=2,base=.36,forza=.60,bagno=.10,luc=16)
def intera():
    fs,fm=fronte();C=Chioma()
    sciolta(C,[(586,376),(556,298),(498,230),(420,196),(336,206),(274,262),(262,322),(286,366)],[66,66,64,62,58,56,58,62],4,3,z0=16)
    sciolta(C,[(604,372),(596,300),(622,226),(614,152),(562,100),(494,84),(440,98)],[60,60,58,54,52,54,58],4,5,z0=34)
    sciolta(C,[(624,376),(664,320),(706,274),(744,238)],[56,44,34,26],3,7,z0=26,fili=0);treccia(C);v=YY>738;C.H[v]=C.H0[v]=-1e3;C.M[v]=C.MP[v]=0;C.I[v]=-1;tirati(C)   # la treccia non scende mai sulla fronte
    cap=C.dipingi(700,3.2);M=np.maximum(fm,C.MP);V=np.maximum(fm,C.M)   # M: contorno grosso; V: tutto quello che si vede
    a_s=braccio(**SX);a_d=braccio(**DX);T_=Chioma();sciolta(T_,[(729,252),(743,232),(745,200),(734,158),(718,124)],[21,25,40,58,70],4,9,z0=10,fili=7,sparsi=1.35,lung=.60,gr=1.05,apre=1.7);tuft=T_.M.copy()
    U=lambda dd,q:[unghia(r,*v) for (r,*_),v in zip(dd,q)]
    us=U(a_s[4],((26,17,801,1.,3.),(32,16,802,1.,5.),(36,16,803,1.,6.),(22,15,804,0.,2.),(30,13,805,1.,5.)));ud=U(a_d[4],((26,16,811,1.,-3.),(28,15,812,1.,-4.),(36,15,813,1.,-6.),(38,14,814,1.,-5.),(32,12,815,0.,-5.)))
    s=fs+sotto(C.M,fm,4,10,6,.6)+cap+ribelli(ASSE,7,37,lun=(40,84))+ribelli(Riga([(556,298),(498,230),(420,196),(336,206)],[66]*4),7,32,lun=(40,90))
    f1,m1=felce_v([(552,560),(500,556),(444,590),(412,646)],7,46,901);f2,m2=felce_v([(656,500),(706,520),(748,570),(764,636)],7,44,902);f3,m3=felce_v([(316,216),(282,172),(234,146),(178,148)],6,42,903);f4,m4=felce_v([(660,668),(706,676),(742,712)],5,36,904)
    for f,k in((f1,m1),(f2,m2),(f3,m3),(f4,m4)):s+=sotto(k,V,6,10,7,.65)+f;V=np.maximum(V,k)
    for (A,H,m,p,dd),us_,sd in((a_s,us,620),(a_d,ud,650)):
        s+=sotto(m,V)+pelle_(H,m,p,sd)+ossa_china(A,1 if sd==650 else -1)+avvolti(A,((.90,4),(.79,2)) if sd==650 else ((.62,3),),sd)+dita_china(dd)
        if sd==650:   # la ciocca passa tra indice e pollice
            dv=1-np.clip(sfoca(np.maximum(dd[0][1]*sm(.35,.45,dd[0][2]),dd[1][1]*sm(.30,.40,dd[1][2])),1.2)*1.3,0,1);s+=sotto(tuft,np.maximum(V,m)*dv,5,8,5,.6);T_.M=T_.M*dv;s+=T_.dipingi(710,3.2,dove=dv)
        M=np.maximum(M,m);s+=''.join(a for a,_ in us_)
        for _,k in us_:M=np.maximum(M,k)
        V=np.maximum(V,M)
    return M,np.maximum(V,tuft),s
def pianta():
    M,V,s=intera();terra=np.clip(YY-riga(-8),0,1)*np.clip(riga(60)-YY,0,1)*sm(196,180,np.abs(XX-600));return tinta_(INK,contorno_k(M,12,61)*(1-terra))+s+terra_()
if __name__=='__main__':random.seed(1818);_n[0]=190000;scrivi('pianta-capel',pianta())
