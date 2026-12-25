# Tarantola 404: sarta dell'interno 404, quello che nel palazzo nessuno trova. Scende dal condotto appesa al suo filo: l'addome sta su dietro la testa, le zampe escono dai giromanica del gilet che si sta cucendo addosso
S_=open('sgrinfio.py').read();exec(S_[:S_.index('# ═══ IL GUSCIO ═══')])
exec(S_[S_.index('DEF=T_['):S_.index('# ═══ LA FACCIA')]);exec(S_[S_.index('def fili('):S_.index('def faccia():')]);exec(S_[S_.index('def pieghe('):S_.index('def cappotto():')])
random.seed(404)
# ═══ IL PELO: ogni pelo e' una lama sottile che nasce dalla pelle; si disegna dalla punta alla radice, come le tegole
FU=('#a08aa6','#38243f','#0b0510');AR=('#f0a050','#a8461a','#2a0c1c')
def pelo(x,y,ux,uy,l,w,c,cv=0):
    nx,ny=-uy,ux;mx,my=x+ux*l*.55+nx*cv*l,y+uy*l*.55+ny*cv*l;ex,ey=x+ux*l+nx*cv*l*2.2,y+uy*l+ny*cv*l*2.2;h=w/2
    return f'<path d="M{x-nx*h:.1f} {y-ny*h:.1f}Q{mx-nx*h*.8:.1f} {my-ny*h*.8:.1f} {ex:.1f} {ey:.1f}Q{mx+nx*h*.8:.1f} {my+ny*h*.8:.1f} {x+nx*h:.1f} {y+ny*h:.1f}Z" fill="{c}"/>'
def ris(P,passo=5):
    Q=np.array(cr(P,False,30));d=np.r_[0,np.cumsum(np.hypot(*np.diff(Q,axis=0).T))];k=np.linspace(0,d[-1],max(8,int(d[-1]/passo)));return np.stack([np.interp(k,d,Q[:,0]),np.interp(k,d,Q[:,1])],1)
def giunti(J,k=26):   # punti fitti attorno alle articolazioni: il segmento resta quasi dritto, la piega sta tutta nel giunto
    P=[J[0]]
    for a,b,c in zip(J,J[1:],J[2:]):
        for q,r in((a,-1),(c,1)):
            d=math.dist(b,q);t=min(k,d*.4)/d;p=(b[0]+(q[0]-b[0])*t,b[1]+(q[1]-b[1])*t);P.append(p)
    return P+[J[-1]]
class Zampa:   # J = articolazioni; W = larghezza di ogni segmento (inizio, fine); ar = quanto arancio su ogni giunto
    def __init__(s,J,W,ar,seme,punta=0,lu=0,den=1.,su=1):
        s.Q=ris(giunti(J));s.n=len(s.Q);T=np.gradient(s.Q,axis=0);T=np.stack([np.convolve(np.pad(T[:,k],2,mode='edge'),np.ones(5)/5,'valid') for k in(0,1)],1);T/=np.hypot(*T.T)[:,None];s.T=T;s.N=np.stack([-T[:,1],T[:,0]],1);t=np.linspace(0,1,s.n);s.t=t;s.seme,s.lu,s.den,s.punta,s.su=seme,lu,den,punta,su
        g=[int(np.argmin(np.hypot(*(s.Q-np.array(p)).T))) for p in J];g[0],g[-1]=0,s.n-1;w=np.zeros(s.n);s.giu=[]
        for k,(a,b) in enumerate(zip(g,g[1:])):
            x=np.linspace(0,1,b-a+1);w0,w1=W[k];w[a:b+1]=(w0+(w1-w0)*x)*(1+.16*np.sin(np.pi*x**.75))*(1-.10*np.exp(-(x/.05)**2))*(1-.12*np.exp(-((1-x)/.05)**2))
        s.gi=[(t[q],a) for q,a in zip(g[1:-1],ar)]
        if punta:w=w*np.sqrt(np.clip(1-((t-.965)/.035).clip(0,1)**2,.04,1))
        s.w=w/2
    def q(s,i,m):i=max(0,min(s.n-1,int(i)));p=s.Q[i]+s.N[i]*s.w[i]*m;return (float(p[0]),float(p[1]))
    def arancio(s,t):return max([0]+[b*math.exp(-(((t-a-.010)/(.016+.020*b))**2)**1.7) for a,b in s.gi])
    def luce(s,i,m):n=s.N[i];k=sum(math.exp(-((s.t[i]-a)/.009)**2) for a,b in s.gi);return .27+.72*(m*n[0]*LU[0]+m*n[1]*LU[1]+math.sqrt(max(0,1-m*m))*LU[2])+s.lu-.26*k
    def disegna(s):
        R=random.Random(s.seme);n=s.n;D=[s.q(i,1) for i in range(n)]+[s.q(i,-1) for i in range(n)][::-1]
        o=f'<path d="{path([(x+10,y+18) for x,y in D])}" fill="#0c0514" opacity="{.6*s.su}" filter="url(#b0)"/><path d="{path(D)}" fill="{INK}" stroke="{INK}" stroke-width="11" stroke-linejoin="round"/>';I=C=''
        for i in range(0,n-1):   # la pelle sotto
            p=tra(FU,AR,s.arancio(s.t[i]));j=min(n-1,i+2)
            for k in range(6):a,b=-1+k/3,min(1,-1+(k+1.4)/3);C+=f'<path d="{path([s.q(i,a),s.q(j,a),s.q(j,b),s.q(i,b)])}" fill="{tinta(p,max(0,min(1,s.luce(i,(a+b)/2)-.10)))}"/>'
        L=''
        for i in range(n-1,-1,-1):
            T,N,w=s.T[i],s.N[i],s.w[i];a_=s.arancio(s.t[i]);p=tra(FU,AR,a_)
            for _ in range(max(2,int(s.den*w*.34))):
                m=math.sin(R.uniform(-1.5,1.5));x,y=s.q(i,m*.97);k=m*.62+R.gauss(0,.13);u=T+N*k;u=u/math.hypot(*u);l=R.uniform(13,27)*(.72+w/70)*(1+.2*a_);c=tinta(p,max(0,min(1,s.luce(i,m)+R.gauss(.0,.15))))
                if abs(m)>.86 and R.random()<.75:I+=pelo(x,y,u[0],u[1],l*1.22+6,8.5,INK,R.uniform(-.05,.05))
                L+=pelo(x,y,u[0],u[1],l,R.uniform(2.6,4.6),c,R.uniform(-.06,.06))
            if R.random()<.55:   # setole lunghe, rigide
                m=R.choice((-1,1))*R.uniform(.55,1);x,y=s.q(i,m);u=T+N*m*R.uniform(.7,1.2);u=u/math.hypot(*u);l=R.uniform(30,62)*(.7+w/80);cv=-m*R.uniform(.0,.04);I+=pelo(x,y,u[0],u[1],l+4,7,INK,cv);L+=pelo(x,y,u[0],u[1],l,2.8,'#a8dc4a' if s.N[i][0]*m>.7 and R.random()<.17 else tinta(p,max(.1,min(.98,s.luce(i,m*.7)+R.choice((.34,.1,-.3))))),cv)
        return o+I+C+L
    def unghie(s,k=1):   # due unghie nere e lucide che escono dal cuscinetto
        p,T,N=s.Q[-1],s.T[-1],s.N[-1];o=''
        for m,l in((-.5,1),(.55,.92)):
            f=lambda a,b:(float(p[0]+T[0]*a*k+N[0]*(m*20*k+b*k)),float(p[1]+T[1]*a*k+N[1]*(m*20*k+b*k)));P=[f(-10,0),f(10*l,m*8),f(24*l,m*2),f(31*l,-m*13)];o+=brush(P,15*k,.05,.75,INK)+brush([(x-1.5,y-2) for x,y in P[:3]],4.6*k,.2,.7,'#9a84b4',.9)
        return o
def ciuffi(p,T,N,w,seme):   # il pelo che si chiude attorno a quello che la zampa tiene
    R=random.Random(seme);o=''
    for _ in range(46):
        m=R.uniform(-1,1);x,y=p[0]+N[0]*m*w-T[0]*R.uniform(0,16),p[1]+N[1]*m*w-T[1]*R.uniform(0,16);u=T+N*m*.5;u=u/math.hypot(*u);o+=pelo(x,y,u[0],u[1],R.uniform(12,24),R.uniform(2.6,4.4),tinta(FU,max(.05,min(.95,.45-m*.2+R.gauss(0,.12)))))
    return o
# ═══ L'ADDOME, sollevato dietro la testa, con le righe da tarantola
AD=dict(c=(742,318),a=262,b=186,an=-58)
def addome():
    R=random.Random(9);cx,cy=AD['c'];an=math.radians(AD['an']);u=np.array([math.cos(an),math.sin(an)]);v=np.array([-u[1],u[0]]);a,b=AD['a'],AD['b'];P=lambda s,m:np.array([cx,cy])+u*s*a+v*m*b*(1+.10*s*-1)
    E=[tuple(P(math.cos(k/60*6.283),math.sin(k/60*6.283))) for k in range(60)];o=f'<path d="{path(E)}" fill="{INK}" stroke="{INK}" stroke-width="12"/>'+clip(E,f'<path d="{path(E)}" fill="#2a1838"/>')
    I=L='';H=[]
    for _ in range(9500):
        s,m=R.uniform(-1,1),R.uniform(-1,1)
        if s*s+m*m<.995:H.append((s,m))
    for s,m in sorted(H,key=lambda k:-k[0]+R.uniform(-.05,.05)):
        z=math.sqrt(1-s*s-m*m);n=u*s+v*m;l=.24+.76*(n[0]*LU[0]+n[1]*LU[1]+z*LU[2]);f=(s*3.1-abs(m)*1.25+.12*math.sin(m*17)+R.gauss(0,.04))%1;riga=float(sm(.0,.12,f)*(1-sm(.26,.40,f)))*float(sm(.05,.16,abs(m)))*(1-float(sm(.72,.98,abs(m))))*float(1-sm(.80,.95,s));p=tra(FU,AR,riga*.95)
        d=u*(.55+z*.3)+n*(.62-.3*z)+np.array([R.gauss(0,.13),R.gauss(0,.13)]);d=d/math.hypot(*d);x,y=P(s*.99,m*.99);g=R.uniform(22,42);e=z<.30
        if e and R.random()<.7:I+=pelo(x,y,d[0],d[1],g*1.15+7,9,INK,R.uniform(-.05,.05))
        L+=pelo(x,y,d[0],d[1],g,R.uniform(3,5.2),tinta(p,max(0,min(1,l+R.gauss(.0,.14)))),R.uniform(-.06,.06))
        if R.random()<.035:h=R.uniform(48,74);I+=pelo(x,y,d[0],d[1],h+4,7,INK) if e else '';L+=pelo(x,y,d[0],d[1],h,3,'#a8dc4a' if n[0]>.55 and z<.5 and R.random()<.5 else tinta(p,max(.1,min(1,l+.2))),R.uniform(-.05,.05))
    return o+I+L,tuple(P(1.0,0)),u
def filo(P,w=8,c=('#f4eefa','#a996c0','#3a2a4c')):   # seta ritorta: due capi che si avvolgono
    Q=ris(P,3);T=np.gradient(Q,axis=0);T/=np.hypot(*T.T)[:,None];N=np.stack([-T[:,1],T[:,0]],1);o=f'<path d="{path([tuple(q) for q in Q],False)}" fill="none" stroke="{INK}" stroke-width="{w+7}" stroke-linecap="round"/><path d="{path([tuple(q) for q in Q],False)}" fill="none" stroke="{c[1]}" stroke-width="{w}" stroke-linecap="round"/>'
    for i in range(0,len(Q)-3,3):a=Q[i]+N[i]*w*.42;b=Q[min(len(Q)-1,i+3)]-N[i]*w*.42;o+=f'<path d="M{a[0]:.1f} {a[1]:.1f}L{b[0]:.1f} {b[1]:.1f}" stroke="{c[0] if N[i][0]*LU[0]+N[i][1]*LU[1]<.9 else c[1]}" stroke-width="{w*.30:.1f}" stroke-linecap="round"/><path d="M{a[0]+2:.1f} {a[1]+2.4:.1f}L{b[0]+2:.1f} {b[1]+2.4:.1f}" stroke="{c[2]}" stroke-width="{w*.13:.1f}" stroke-linecap="round" opacity=".8"/>'
    return o
W5=[(74,72),(66,64),(62,50),(46,38),(36,34)]
ZA={   # dal fondo verso di noi: coscia, ginocchio, tibia, metatarso, tarso
 'A1':Zampa([(500,900),(262,296),(196,268),(104,560),(66,900),(60,1260)],W5,[1,1,.75,.45],1,lu=-.05),
 'A2':Zampa([(720,900),(1000,470),(1040,398),(1020,226),(944,120),(872,66)],[(74,68),(62,60),(54,44),(40,34),(32,30)],[1,1,.75,.45],2,punta=1,lu=-.03),
 'B1':Zampa([(470,930),(270,560),(206,548),(168,800),(160,1040),(164,1260)],W5,[1,1,.75,.45],3),
 'B2':Zampa([(740,930),(1034,580),(1096,574),(1136,820),(1140,1050),(1132,1260)],W5,[1,1,.75,.45],4,lu=-.05),
 'C1':Zampa([(450,990),(326,832),(268,836),(262,1040),(270,1260)],[(74,68),(60,58),(56,46),(42,40)],[1,1,.7],5),
 'C2':Zampa([(760,990),(930,838),(988,846),(1016,1050),(1014,1260)],[(74,68),(60,58),(56,46),(42,40)],[1,1,.7],6,lu=-.04),
}

W3=[(78,70),(64,60),(56,42),(38,32)]
ZD={'D1':Zampa([(470,1050),(264,1024),(214,968),(266,816),(350,734)],W3,[1,1,.6],7,punta=1,lu=.03),'D2':Zampa([(740,1050),(948,1022),(1000,962),(954,808),(880,738)],W3,[1,1,.6],8,punta=1,lu=.0)}
# ═══ METALLO E ALTRE COSE DA SARTA
AC=('#f2f4f6','#7f88a0','#1c1a30');OT=('#ffe6a0','#b07a2c','#34181e')
def lama(P,pal,l0=.55):   # poligono con smusso: due facce, filo chiaro, graffi
    Q=cr(P,True,8);return Q
def forbici(cx,cy,rt,sc):
    o=''
    for sg,an in((1,9),(-1,-9)):   # due lame: dietro quella di destra
        M=lambda x,y:(lambda a:(x*math.cos(a)-y*math.sin(a),x*math.sin(a)+y*math.cos(a)))(math.radians(an))
        Q=[M(-sg*x,y) for x,y in [tuple(p) for p in cr([(-16,20),(-21,-30),(-22,-100),(-17,-170),(-7,-226),(2,-246)],False,8)]+[(5,-244),(12,-120),(16,20)]]
        g=''.join(f'<path d="{path([M(-26,y),M(26,y),M(26,y-13),M(-26,y-13)])}" fill="{tinta(AC,.62-.22*math.sin(y*.021+sg)+random.gauss(0,.02))}"/>' for y in range(20,-244,-12))
        g+=f'<path d="{path([M(-sg*x,y) for x,y in((5,24),(3,-100),(1,-250),(30,-250),(30,24))])}" fill="{'#dfe4ea' if sg>0 else '#535a74'}" opacity=".7"/>'+brush([M(-sg*5,18),M(-sg*3,-100),M(-sg*1,-236)],3,.05,.2,'#ffffff',.95)+brush([M(-sg*-15,-10),M(-sg*-16,-100),M(-sg*-7,-206)],4.4,.2,.3,'#ffffff' if sg<0 else '#3a3c58',.7)
        for _ in range(16):x,y=random.uniform(-16,12),random.uniform(-210,0);g+=brush([M(x,y),M(x+random.uniform(-3,3),y-random.uniform(8,26))],1.6,.3,.5,random.choice(('#ffffff','#2a2840')),.5)
        g+=dots(*M(0,-40),16,46,12,1.4,3.6,'#8a4a2a',.55)
        # gambo e anello
        A=M(sg*-44,112);G=[M(0,6),M(sg*-8,34),M(sg*-20,62)];rg=an+sg*14
        an_=f'<g transform="translate({A[0]:.1f} {A[1]:.1f}) rotate({rg})">';E=lambda w,c,op=1,d='':f'<ellipse rx="29" ry="44" fill="none" stroke="{c}" stroke-width="{w}" opacity="{op}" {d}/>'
        h=brush(G,40,.0,.0,INK,mn=.9)+brush(G,27,.0,.0,'#2c2036',mn=.9)+brush([(x-6,y-1) for x,y in G],6,.2,.3,'#8f7aa6',.9)
        o+=f'<path d="{path([(x+9,y+13) for x,y in Q])}" fill="#0a0614" opacity=".6" filter="url(#b0)"/><path d="{path(Q)}" fill="{INK}" stroke="{INK}" stroke-width="11" stroke-linejoin="round"/>'+clip(Q,g)+an_+E(33,INK)+E(20,'#2c2036')+'<path d="M-31 -14A29 44 0 0 1 4 -44" fill="none" stroke="#a892c0" stroke-width="6" stroke-linecap="round" opacity=".9"/><path d="M29 6A29 44 0 0 1 6 43" fill="none" stroke="#6a5480" stroke-width="4" stroke-linecap="round" opacity=".7"/><path d="M-23 10A22 36 0 0 0 0 37" fill="none" stroke="#0e0814" stroke-width="6" stroke-linecap="round" opacity=".8"/></g>'+h
    o+=f'<circle r="15" fill="{INK}"/><circle r="10" fill="{OT[1]}"/><circle cx="-2" cy="-3" r="5.5" fill="{OT[0]}"/><path d="M-6 4L6 -4" stroke="{INK}" stroke-width="3"/>'
    return f'<g transform="translate({cx} {cy}) rotate({rt}) scale({sc})">{o}</g>'
def ago(a,b,w=9):   # punta in a, cruna in b
    P=[(a[0]+(b[0]-a[0])*k/8,a[1]+(b[1]-a[1])*k/8) for k in range(9)];d=math.dist(a,b);u=((b[0]-a[0])/d,(b[1]-a[1])/d);n=(-u[1],u[0]);e=(b[0]-u[0]*19,b[1]-u[1]*19);r=math.degrees(math.atan2(u[1],u[0]))
    return brush(P,w+9,.45,.04,INK,mn=.3,j=0)+brush(P,w,.5,.04,AC[1],mn=.2,j=0)+brush([(x+n[0]*2.2*(1 if n[0]*LU[0]+n[1]*LU[1]>0 else -1),y+n[1]*1.5*(1 if n[0]*LU[0]+n[1]*LU[1]>0 else -1)) for x,y in P],w*.42,.5,.1,'#ffffff',j=0)+f'<ellipse cx="{e[0]:.1f}" cy="{e[1]:.1f}" rx="13" ry="3.6" transform="rotate({r:.0f} {e[0]:.1f} {e[1]:.1f})" fill="{INK}"/>',e
CIF={'0':[[(.5,0),(.9,.16),(1,.5),(.9,.84),(.5,1),(.1,.84),(0,.5),(.1,.16),(.5,0)]],'1':[[(.2,.22),(.58,0),(.58,1)]],'2':[[(0,.24),(.3,0),(.8,.06),(.92,.34),(.5,.68),(0,1),(1,1)]],'3':[[(0,.1),(.5,0),(.95,.22),(.45,.46),(1,.74),(.5,1),(0,.88)]],'4':[[(.74,1),(.74,0),(0,.68),(1.05,.68)]],'5':[[(.95,0),(.15,0),(.08,.44),(.6,.38),(1,.68),(.6,1),(0,.9)]],'6':[[(.85,.04),(.25,.3),(0,.7),(.4,1),(.95,.8),(.7,.5),(.1,.6)]],'7':[[(0,0),(1,0),(.4,1)]],'8':[[(.5,.46),(.1,.24),(.5,0),(.9,.24),(.5,.46),(0,.74),(.5,1),(1,.74),(.5,.46)]],'9':[[(.95,.36),(.5,.5),(.05,.28),(.5,0),(.95,.3),(.8,.7),(.3,1)]]}
def cifra(ch,x,y,w,h,sp_,c,op=1,liscia=1):
    o=''
    for P in CIF[ch]:
        Q=[(x+a*w,y+b*h) for a,b in P];Q=cr(Q,False,5) if ch not in '147' else Q;o+=f'<path d="{path(Q,False)}" fill="none" stroke="{c}" stroke-width="{sp_}" stroke-linecap="round" stroke-linejoin="round" opacity="{op}"/>'
    return o
ME=('#fff0b0','#d3a040','#4a2622')
def metro(P,w,da,verso,seme):   # metro da sarta: nastro cerato, tacche e numeri
    R=random.Random(seme);Q=ris(P,4);T=np.gradient(Q,axis=0);T/=np.hypot(*T.T)[:,None];N=np.stack([-T[:,1],T[:,0]],1);q=lambda i,m:tuple(Q[max(0,min(len(Q)-1,i))]+N[max(0,min(len(Q)-1,i))]*w/2*m);n=len(Q);D=[q(i,1) for i in range(n)]+[q(i,-1) for i in range(n)][::-1];c=''
    for i in range(n-1):
        for k in range(5):a=-1+k*.4;l=.56+.10*math.sin(i*.06+seme)+.16*(-(a+.2)*(N[i][0]))+R.gauss(0,.012);c+=f'<path d="{path([q(i,a),q(i+2,a),q(i+2,a+.55),q(i,a+.55)])}" fill="{tinta(ME,max(0,min(1,l)))}"/>'
    for i in range(2,n-1,3):h=.62 if (i//3)%5 else .1;c+=f'<path d="{path([q(i,verso),q(i,verso*h)],False)}" stroke="#2a1420" stroke-width="{2.2 if (i//3)%5 else 3}"/>'
    z=da
    for i in range(10,n-4,15):
        a=math.degrees(math.atan2(T[i][1],T[i][0]))-90;p=q(i+4,-verso*.34);t=str(z);g=''.join(cifra(ch,-(len(t)*8.5)/2+k*9.4,-8,7,15,2.6,'#2a1420') for k,ch in enumerate(t));c+=f'<g transform="translate({p[0]:.1f} {p[1]:.1f}) rotate({a:.0f})">{g}</g>';z+=1
    return f'<path d="{path([(x+7,y+11) for x,y in D])}" fill="#0a0614" opacity=".65" filter="url(#b0)"/><path d="{path(D)}" fill="{INK}" stroke="{INK}" stroke-width="11" stroke-linejoin="round"/>'+clip(D,c+brush([q(i,.86) for i in range(0,n,4)],3,.1,.1,'#fff6cc',.7)+brush([q(i,-.86) for i in range(0,n,4)],4,.1,.1,'#7a4a24',.7))
# ═══ LA TARGA: smalto bianco scheggiato, appuntata con due spille da balia
def spilla(x,y,r,l):
    P=[(0,0),(l*.5,-3),(l,0)];S=[(0,0),(l*.45,11),(l,3)];return f'<g transform="translate({x} {y}) rotate({r})">'+brush(S,9,.05,.05,INK,mn=.7)+brush(S,4,.05,.05,OT[1],mn=.7)+brush(P,10,.05,.05,INK,mn=.7)+brush(P,5,.05,.05,OT[1],mn=.7)+brush([(a,b-1.4) for a,b in P],2,.1,.1,OT[0])+f'<circle r="8" fill="none" stroke="{INK}" stroke-width="9"/><circle r="8" fill="none" stroke="{OT[1]}" stroke-width="4"/><path d="M{l-8} -7Q{l+12} -10 {l+9} 4Q{l+4} 12 {l-7} 8Z" fill="{OT[1]}" stroke="{INK}" stroke-width="5"/><path d="M{l-4} -4Q{l+6} -6 {l+5} 0" fill="none" stroke="{OT[0]}" stroke-width="2.6"/></g>'
def targa(x,y,r):
    R=random.Random(4);w,h=88,49;B=[(-w+8,-h),(0,-h-2),(w-8,-h),(w,-h+9),(w+1,0),(w,h-9),(w-8,h),(0,h+2),(-w+8,h),(-w,h-9),(-w-1,0),(-w,-h+9)];Q=cr(B,True,6);c=''
    for i in range(22):
        for j in range(12):
            a,b=-1+i/11,-1+j/6;l=.80-.16*a-.20*b-.18*max(abs(a)**6,abs(b)**5)+R.gauss(0,.008);c+=f'<path d="{path([(a*w-1,b*h-1),(a*w+w/11+2,b*h-1),(a*w+w/11+2,b*h+h/6+2),(a*w-1,b*h+h/6+2)])}" fill="{tinta(("#fffdf2","#bfb4b8","#4a3a58"),max(0,min(1,l)))}"/>'
    I_=cr([(a*.86,b*.80) for a,b in B],True,6);c+=f'<path d="{path(I_)}" fill="none" stroke="#28305e" stroke-width="6"/>'
    for k,ch in enumerate('404'):X=-62+k*46;c+=cifra(ch,X+1.5,-24+2.5,32,50,13,'#8a86a0',.6)+cifra(ch,X,-24,32,50,12.5,'#28305e')+cifra(ch,X-3.6,-27,32,50,2,'#6a78b8',.6)
    for a,b,q in((-84,-46,17),(85,-44,20),(74,44,17),(-86,34,12),(8,-52,9),(-30,50,8)):   # smalto saltato ai bordi: ferro nudo e ruggine
        V=[(a+math.cos(t*.483)*q*R.uniform(.55,1.25),b+math.sin(t*.483)*q*R.uniform(.5,1.1)) for t in range(13)];c+=sf(a,b,q*1.7,q*1.5,'#b9693a',.55,0)+f'<path d="{path([(p+(p-a)*.16+1.5,z+(z-b)*.16+2) for p,z in V])}" fill="#fffef6"/><path d="{path(V)}" fill="#2c1620"/><path d="{path([(a+(p-a)*.78+1,b+(z-b)*.78+2) for p,z in V])}" fill="#6a3420"/>'+dots(a,b,q*.7,q*.6,12,.8,2.2,'#c8783e',.85)
    c+=brush([(-70,-20),(-68,4),(-71,26)],4,.1,.8,'#a8572c',.55)+brush([(72,-18),(74,6),(72,20)],3.4,.1,.8,'#a8572c',.5)+brush([(-20,-46),(-14,-20),(-24,0),(-17,22)],1.8,.1,.6,'#6a5a70',.7)+sf(-34,-34,40,7,'#ffffff',.9,0)
    return f'<g transform="translate({x} {y}) rotate({r})"><path d="{path([(a+7,b+13) for a,b in Q])}" fill="#0a0614" opacity=".7" filter="url(#b0)"/><path d="{path(Q)}" fill="{INK}" stroke="{INK}" stroke-width="13" stroke-linejoin="round"/>'+clip(Q,c)+spilla(-71,-34,-64,40)+spilla(71,-33,-118,40)+'</g>'
# ═══ IL GILET: tweed oliva ancora da finire, imbastito a mano con la sua seta
TW=('#a9a75e','#50552f','#15101c')
def tweed(Q,n,seme):
    r=random.Random(seme);xs=[p[0] for p in Q];ys=[p[1] for p in Q];q=dentro(Q);o='';x0,x1,y0,y1=min(xs),max(xs),min(ys),min(1210,max(ys))
    for y in range(int(y0),int(y1),9):   # spina di pesce
        for x in range(int(x0),int(x1),9):
            if not q(x,y):continue
            g=1 if (x//54)%2 else -1;l=.44-(x-600)/760+(.20 if (y//9)%2 else -.20)+r.gauss(0,.10);o+=f'<path d="M{x+r.uniform(-1,1):.1f} {y+r.uniform(-1,1):.1f}l{6.5*g} 7" stroke="{tinta(TW,max(0,min(1,l+.10)))}" stroke-width="{r.uniform(3,4.4):.1f}" stroke-linecap="round" opacity="{r.uniform(.7,1):.2f}"/>'
    for _ in range(n):
        x,y=r.uniform(x0,x1),r.uniform(y0,y1)
        if q(x,y):o+=f'<path d="M{x:.0f} {y:.0f}q{r.uniform(-3,3):.1f} {r.uniform(-3,3):.1f} {r.uniform(-5,5):.1f} {r.uniform(-4,4):.1f}" fill="none" stroke="{r.choice(("#e0a050","#c8c48a","#7a5a8a","#d8d0b0"))}" stroke-width="{r.uniform(1.4,2.4):.1f}" opacity=".75" stroke-linecap="round"/>'
    return o
def punti(P,passo=25,c='#f6f0fa',w=5):   # imbastitura: punti lunghi, uno dentro e uno fuori, la stoffa tira
    Q=ris(P,passo/3);o='';R=random.Random(int(P[0][0]+P[-1][1]))
    for i in range(0,len(Q)-3,4):
        a,b=Q[i]+np.array([R.uniform(-1.6,1.6),R.uniform(-1.6,1.6)]),Q[i+2]+np.array([R.uniform(-1.6,1.6),R.uniform(-1.6,1.6)]);m=(a+b)/2;o+=brush([tuple(a+2.2),tuple(m+np.array([2.4,4])),tuple(b+2.2)],w+2.6,.2,.2,'#120a14',.8)+brush([tuple(a),tuple(m+np.array([0,-.6])),tuple(b)],w,.12,.12,'#a996c0',mn=.6,j=0)+brush([tuple(a+np.array([-.4,-.8])),tuple(m+np.array([-.4,-1.4])),tuple(b+np.array([-.4,-.8]))],w*.45,.15,.15,c)+''.join(f'<circle cx="{p[0]:.1f}" cy="{p[1]:.1f}" r="1.7" fill="#120a14"/>' for p in(a,b))
    return o
GS=[(516,900),(456,914),(396,946),(414,1000),(424,1056),(412,1112),(378,1152),(366,1210),(362,1300),(640,1300),(622,1200),(584,1108),(548,1010)];GD=[(692,900),(752,914),(814,948),(798,1002),(790,1058),(802,1112),(834,1150),(846,1210),(850,1300),(580,1300),(604,1200),(640,1100),(672,1004)]
def pezza(P,seme,L):
    Q=cr(P,True,10);xs=[p[0] for p in Q];mx=sum(xs)/len(xs);c=f'<path d="{path(Q)}" fill="{TW[1]}"/>'+sf(min(xs)+70,1000,60,130,'#8b8c4c',.8,2)+sf(max(xs)-30,1120,50,160,'#1c1524',.85,2)
    return f'<path d="{path([(x+8,y+14) for x,y in Q])}" fill="#0a0614" opacity=".6" filter="url(#b0)"/><path d="{path(Q)}" fill="{INK}" stroke="{INK}" stroke-width="16" stroke-linejoin="round"/>'+clip(Q,c+tweed(Q,240,seme)+''.join(L))
def gilet():
    om=f'<g filter="url(#b1)" opacity=".85">'+brush([(392,950),(408,1000),(416,1056),(404,1112),(370,1156)],46,.2,.2,'#0a0412')+brush([(818,950),(806,1002),(798,1058),(810,1112),(842,1156)],46,.2,.2,'#0a0412')+'</g>'
    ri=lambda P,sg:brush([(x+sg*13,y) for x,y in P],6,.2,.2,'#120a16',.85)+brush([(x+sg*17,y-2) for x,y in P],3.4,.2,.2,'#a9a75e',.6)
    AS=[(396,946),(414,1000),(424,1056),(412,1112),(378,1152)];AD_=[(814,948),(798,1002),(790,1058),(802,1112),(834,1150)];VS=[(516,900),(548,1010),(584,1108),(622,1200),(640,1300)];VD=[(692,900),(672,1004),(640,1100),(604,1200),(580,1300)]
    cam=cr([(500,900),(520,1000),(560,1120),(590,1230),(640,1230),(660,1120),(696,1000),(716,900)],True);b=f'<path d="{path(cam)}" fill="#b9ab94"/>'+sf(560,980,30,110,'#efe4c8',.9,1)+sf(676,1000,34,130,'#3a2848',.85,2)
    for k in range(9):x=536+k*17;b+=brush([(x-(604-x)*.25,900),(x,1040),(604+(x-604)*.5,1230)],5,.1,.1,'#4a3850',.75)+brush([(x-4-(604-x)*.25,900),(x-4,1040),(600+(x-604)*.5,1230)],3,.1,.1,'#fff6dc',.6)
    b+=sf(606,920,120,46,'#1c0f28',.9,2);o=f'<path d="{path(cam)}" fill="{INK}"/>'+clip(cam,b)
    o+=pezza(GD,5,[ri(AD_,-1),ri(VD,1),pieghe([([(796,1130),(740,1150),(690,1190)],26,1),([(700,930),(730,980),(776,1000)],20,0)],'#8b8c4c','#120d16','#d8d49a'),punti([(x+30,y) for x,y in VD]),punti([(x-32,y) for x,y in AD_]),hatch([(842,1120),(846,1290)],[(790,1140),(796,1290)],16,5,.05,lo=.3,hi=.9)])
    o+=pezza(GS,6,[ri(AS,1),ri(VS,-1),pieghe([([(412,1130),(470,1140),(520,1180)],26,1),([(500,930),(470,980),(440,1000)],20,0)],'#8b8c4c','#120d16','#d8d49a'),punti([(x-30,y) for x,y in VS]),punti([(x+32,y) for x,y in AS]),hatch([(520,1000),(560,1100),(600,1210)],[(490,1020),(530,1120),(560,1220)],16,4.6,.05,lo=.3,hi=.8)])
    return om,o

# ═══ LA TESTA: pelle color osso, zigomi alti, bocca stretta; i capelli sono lo stesso pelo delle zampe, tirati su nel gomitolo
PE=('#f3e6bc','#a99866','#2a1838')
VISO=[(600,338),(668,350),(722,392),(756,462),(770,540),(772,606),(758,672),(730,730),(698,784),(664,830),(630,858),(598,864),(566,856),(532,826),(500,782),(470,732),(444,674),(430,608),(432,538),(446,460),(480,392),(534,350)];VQ=cr(VISO,True)
def pelle():
    r='';na,nr=110,24;cx,cy=601,590
    for i in range(na):
        for j in range(nr):
            a,b=j/nr,min(1,(j+1.35)/nr);p=lambda t,k:(cx+(at(VQ,t%1)[0]-cx)*k,cy+(at(VQ,t%1)[1]-cy)*k);t0,t1=i/na,(i+1.35)/na;c=p((i+.5)/na,(a+b)/2);x=(c[0]-cx)/182;y=(c[1]-cy)/282;m=math.hypot(x,y);k=min(.985,m)*.94/(m or 1);x*=k;y*=k
            l=.46+.56*(x*LU[0]+y*LU[1]+math.sqrt(max(0,1-x*x-y*y))*LU[2])-.03+random.gauss(0,.01);r+=f'<path d="{path([p(t0,a),p(t1,a),p(t1,b),p(t0,b)])}" fill="{tinta(PE,max(0,min(1,l)))}"/>'
    return r
OM,OS,LC='#4a2c50','#2c1638','#fff4d2'
def occhietto(x,y,r,rt,su=1):   # occhio piccolo: una goccia nera infilata nella pelle, con la palpebra che gli gira attorno
    L=lambda P:[(x+a*r*math.cos(math.radians(rt))-b*r*math.sin(math.radians(rt)),y+a*r*math.sin(math.radians(rt))+b*r*math.cos(math.radians(rt))) for a,b in P]
    o=sf(x+r*.15,y+r*.25,r*1.75,r*1.6,OM,.75,1)+f'<ellipse cx="{x}" cy="{y+1}" rx="{r*1.22:.1f}" ry="{r*1.12:.1f}" fill="#7c5a5e"/>'+f'<ellipse cx="{x-r*.2:.1f}" cy="{y+r*.95:.1f}" rx="{r*.85:.1f}" ry="{r*.34:.1f}" fill="#d9c890" opacity=".9" filter="url(#b0)"/>'
    o+=f'<ellipse cx="{x}" cy="{y}" rx="{r}" ry="{r*.92:.1f}" fill="#0a0410"/><path d="{path(cr(L([(-.72,.28),(-.3,.74),(.35,.74),(.78,.2),(.3,.52),(-.3,.5)]),True))}" fill="#7a3060"/><path d="{path(cr(L([(-.4,.5),(.1,.68),(.5,.46),(.1,.56)]),True))}" fill="#e0663a"/>'
    o+=f'<ellipse cx="{x-r*.34:.1f}" cy="{y-r*.32:.1f}" rx="{r*.27:.1f}" ry="{r*.2:.1f}" fill="#fff8e8" transform="rotate(-30 {x-r*.34:.1f} {y-r*.32:.1f})"/><circle cx="{x+r*.36:.1f}" cy="{y+r*.2:.1f}" r="{r*.09:.1f}" fill="#e8c8f0"/>'
    o+=brush(L([(-1.3,.28),(-1.02,-.5),(-.2,-.98),(.7,-.82),(1.24,-.1)]),r*.40,.2,.25)+brush(L([(-1.16,.36),(-.5,1.02),(.4,1.0),(1.16,.24)]),r*.22,.3,.35)+brush(L([(-1.3,-.55),(-.5,-1.42),(.6,-1.32),(1.3,-.6)]),r*.17,.4,.5)+brush(L([(-1.2,-.40),(-.45,-1.2),(.5,-1.1)]),r*.14,.4,.5,LC,.6)
    return o+brush(L([(-.8,1.28),(0,1.5),(.8,1.2)]),r*.14,.4,.5)
def spilli():
    o=''
    for a,b,c in(((628,788),(712,838),('#ff9a4a','#c4481c')),((638,786),(742,812),('#d8f0e4','#3f8a7c')),((646,783),(738,776),('#fff4d0','#c49a4c'))):
        P=[a,((a[0]+b[0])/2,(a[1]+b[1])/2),b];o+=(brush([(x+3,y+7) for x,y in P],6,.1,.1,'#1c0a1c',.55)+brush(P,8.5,.05,.05,INK,mn=.8,j=0)+brush(P,4,.05,.05,'#c4c8d8',mn=.8,j=0)+brush([(x,y-1) for x,y in P],1.4,.1,.1,'#ffffff')+f'<circle cx="{b[0]}" cy="{b[1]}" r="13" fill="{INK}"/><circle cx="{b[0]}" cy="{b[1]}" r="9.5" fill="{c[1]}"/><circle cx="{b[0]-2}" cy="{b[1]-2.4}" r="5.4" fill="{c[0]}"/><circle cx="{b[0]-3}" cy="{b[1]-3.6}" r="1.7" fill="#ffffff"/>')
    LS=[(540,786),(562,777),(584,769),(596,767),(604,772),(613,767),(626,769),(646,775),(668,782),(644,787),(620,790),(604,791),(584,790),(562,788)];Q=cr(LS,True);i=nuovo()   # il labbro di sopra torna sopra gli spilli: li stringe davvero
    return o+f'<clipPath id="c{i}"><path d="M606 740H700V786.5L640 789L606 791Z"/></clipPath><g clip-path="url(#c{i})">'+shape(LS,'#581830')+sf(630,777,14,3,'#8a3a50',.8,0)+hatch([(604,789),(658,782)],[(604,774),(642,776)],8,2.6,.02,lo=.4,hi=.9,c='#24081c')+brush([(604,770),(613,765),(628,767),(648,773)],3.6,.3,.3)+'</g>'+brush([(606,792),(636,789),(672,784)],7,.2,.2)
def faccia():
    F=[pelle()]
    # zigomi, guance scavate, orbite, tempie, mento
    F.append(sf(474,676,34,22,'#fff0c8',.9,1)+sf(716,674,28,18,'#d8c48c',.8,1)+sf(500,748,22,56,OM,.8,1)+sf(706,744,28,62,OS,.95,1)+sf(602,836,34,16,'#e6d49c',.85,1)+sf(600,812,48,9,OM,.8,1)+sf(570,420,84,42,'#f6e8c0',.7,2)+sf(520,606,72,48,OM,.62,2)+sf(684,604,72,48,OS,.62,2)+sf(748,520,26,90,OS,.8,2)+sf(448,540,14,60,OM,.5,1))
    F.append(sf(560,520,50,20,'#8a5a78',.4,2)+sf(660,520,60,30,'#6a3a6c',.45,2)+sf(486,706,30,20,'#b4604a',.38,1)+sf(716,702,26,20,'#8a3a4a',.42,1)+sf(540,820,24,24,'#8a5a78',.35,2)+sf(660,806,26,34,OS,.6,1))
    F.append(dots(480,668,30,30,14,1.2,2.8,'#6a3c4c',.45)+dots(610,430,100,40,22,1.2,3,'#6a3c4c',.35)+dots(706,690,34,40,14,1.2,2.8,OS,.45)+dots(560,410,50,20,10,1,2,'#fffbe6',.8))
    F.append(hatch([(764,470),(768,600),(744,704),(676,824)],[(722,490),(720,610),(700,716),(648,806)],50,5,.06))
    # fronte: due rughe che girano attorno agli occhi piccoli
    for P,w in(([(500,452),(526,404),(566,398)],5),([(640,398),(678,406),(704,450)],5),([(586,436),(603,428),(620,437)],5),([(590,530),(597,556),(590,584)],7),([(616,530),(609,556),(615,584)],7),([(603,512),(604,530),(602,548)],4)):F.append(brush([(x,y+4) for x,y in P],w*.8,.3,.6,LC,.6)+brush(P,w,.35,.5))
    for x,y,r,a in((537,434,11,-12),(669,433,11,14),(492,492,14,-18),(713,490,14,20),(566,492,20,-6),(640,491,20,8)):F.append(occhietto(x,y,r,a))
    # gli occhi grandi
    p1=('#6a3e58','#b08a86');p2=('#4c2850','#86627a')
    F.append(occhio(522,612,55,43,9,20,'#ffc266','#c64a18',(5,5),-1,1.15,1,p1)+occhio(684,610,54,41,-10,20,'#ffc266','#c64a18',(-2,5),1,1.15,2,p2))
    for P,w in(([(476,650),(520,668),(566,652)],6),([(488,666),(524,682),(556,672)],4.5),([(640,652),(686,668),(730,646)],6),([(652,670),(688,682),(722,666)],4.5),([(458,628),(446,640),(440,654)],4.5),([(748,622),(758,632),(763,644)],4.5)):F.append(brush([(x-1,y+5) for x,y in P],w*.7,.4,.5,LC,.6)+brush(P,w,.35,.45))
    # naso lungo e dritto
    F.append(sf(594,628,8,40,LC,.95,1)+sf(600,694,9,26,LC,.95,1)+sf(626,660,13,60,OS,.9,1)+sf(605,716,20,14,'#d8a070',.8,1)+sf(599,708,7,6,'#fffdf0',.95,0)+sf(606,744,30,7,OM,.85,1)
     +hatch([(622,590),(634,650),(640,700)],[(608,598),(616,650),(620,700)],15,4.4,.05)+brush([(578,594),(580,636),(586,676),(576,706),(574,722),(588,732)],7,.5,.2)+brush([(586,732),(598,741),(610,744),(622,740),(631,730)],8,.2,.2)+brush([(630,732),(640,727),(641,712),(633,692),(629,664)],8,.2,.7)+shape([(584,729),(594,722),(603,731),(595,737)],INK)+shape([(616,732),(626,723),(634,728),(627,737)],INK)+brush([(586,598),(602,604),(618,597)],5,.4,.5)+brush([(590,614),(603,618),(616,612)],3.6,.4,.5))
    # pieghe severe ai lati della bocca
    for P,w in(([(570,736),(546,760),(532,792),(536,818)],8),([(642,734),(664,754),(680,786),(678,812)],9),([(462,694),(482,716),(494,752),(490,776)],6),([(742,690),(726,714),(718,744),(720,764)],7)):F.append(brush([(x-5,y-1) for x,y in P],w*.7,.4,.6,LC,.55)+brush(P,w,.4,.55))
    # ── bocca: labbro di sotto, spilli, labbro di sopra che li stringe
    F.append(sf(604,784,58,18,OM,.55,1)+brush([(598,750),(601,760),(600,768)],5,.3,.4,OM,.8)+brush([(608,750),(607,760),(608,768)],4,.3,.4,OM,.7))
    F.append(shape([(548,784),(576,789),(603,791),(632,788),(660,782),(646,800),(624,812),(602,815),(580,811),(560,799)],'#7a2440')+sf(592,801,24,5,'#e08a90',.95,0)+sf(640,797,12,6,'#3c0e2a',.8,0)+hatch([(560,789),(603,794),(650,787)],[(572,803),(603,811),(636,803)],14,2.6,.02,lo=.4,hi=.9,c='#3c0e2a')+brush([(556,798),(580,812),(604,817),(628,812),(650,799)],6,.35,.35))
    LS=[(540,786),(562,777),(584,769),(596,767),(604,772),(613,767),(626,769),(646,775),(668,782),(644,787),(620,790),(604,791),(584,790),(562,788)]
    F.append(f'<path d="{path([(x+1,y+5) for x,y in cr(LS,True)])}" fill="#1c0414" opacity=".6" filter="url(#b5)"/>'+shape(LS,'#581830')+sf(582,777,17,3,'#b05a68',.9,0)+sf(630,777,14,3,'#8a3a50',.8,0)+hatch([(552,785),(604,789),(658,782)],[(566,778),(604,774),(642,776)],15,2.6,.02,lo=.4,hi=.9,c='#24081c')+brush([(536,790),(562,788),(590,790),(606,792),(636,789),(672,784)],7,.2,.2)+brush([(536,790),(528,796),(526,806)],6.5,.2,.7)+brush([(672,784),(680,790),(682,800)],6.5,.2,.7)+brush([(562,776),(584,767),(596,765),(604,770),(613,765),(628,767),(648,773)],3.6,.3,.3))
    # sopracciglia sottili, di setole
    for P in([(584,584),(560,566),(534,553),(498,549),(458,570)],[(620,583),(644,565),(670,552),(710,547),(748,567)]):
        Q=ris(P,2);n=len(Q);T=np.gradient(Q,axis=0);T/=np.hypot(*T.T)[:,None];r=random.Random(int(P[0][0]))
        for _ in range(230):
            k=r.random();i=int(k*(n-1));w=7.5*math.sin(math.pi*min(1,k*.8+.2))**.7;m=r.uniform(-1,1);x,y=Q[i]+np.array([0,m*w]);u=T[i]+np.array([0,-.45*(1-k)+.25*m]);u=u/math.hypot(*u);F.append(pelo(x,y,u[0],u[1],r.uniform(12,22)*(1-.3*k),r.uniform(2.2,3.8),tinta(FU,max(0,min(1,.12-m*.10+abs(r.gauss(0,.16))))),r.uniform(-.05,.05)))
    # peluria sulle guance, verso il mento
    R=random.Random(5)
    for _ in range(330):
        sg=R.choice((-1,1));y=R.uniform(640,850);x=next((a for a,b in VQ if abs(b-y)<5 and (a-600)*sg>0),None)
        if x is None:continue
        d=R.random()**2*(30-(y-640)*.07);x-=sg*d;l=max(.1,min(.9,.5-sg*.16+R.gauss(0,.2)));F.append(pelo(x,y,-sg*.35+R.gauss(0,.12),.94,R.uniform(12,26)*(1-(y-640)/420),R.uniform(1.8,3.2),tinta(FU,l),R.uniform(-.05,.05)))
    return f'<path d="{path(VQ)}" fill="{INK}" stroke="{INK}" stroke-width="16" stroke-linejoin="round"/>'+clip(VQ,''.join(F))
HL=[(458,712),(446,664),(438,600),(442,530),(456,462),(488,408),(534,376),(576,366),(603,388),(630,366),(674,376),(720,406),(750,462),(764,530),(768,600),(762,660),(750,706)]
HO=[(454,722),(424,664),(410,596),(412,516),(430,430),(468,352),(522,292),(570,262),(608,254),(646,262),(700,292),(752,350),(788,428),(802,516),(800,598),(786,664),(756,716)]
def capelli():
    R=random.Random(21);A,B=np.array(cr(HL,False,20)),np.array(cr(HO,False,20));n=len(A)-1;pt=lambda t,k:tuple(A[int(max(0,min(1,t))*n)]*(1-k)+B[int(max(0,min(1,t))*n)]*k);Q=[tuple(p) for p in A]+[tuple(p) for p in B[::-1]]
    o=f'<path d="{path([tuple(p) for p in A],False)}" fill="none" stroke="#2c1638" stroke-width="26" opacity=".7" filter="url(#b1)"/><path d="{path([tuple(p) for p in B],False)}" fill="none" stroke="{INK}" stroke-width="15" stroke-linecap="round"/><path d="{path(Q)}" fill="#1c0e26"/>';L=[]
    for _ in range(2300):   # ciocche tirate: partono dalla fronte e corrono tutte al nodo
        t=R.random();k=R.random()**.75-.03;c=.5+(t-.5)*.16;f_=lambda q:t+(c-t)*q
        P=[pt(t,k)]
        for q in(.12,.30,.55,.80,1):P.append(pt(f_(q**1.15),min(.97,k+(.97-k)*(q**.8))))
        j=.25+.45*R.random();x,y=pt(f_(j),min(.97,k+(.97-k)*j));nx,ny=(x-604)/214,(y-540)/300;m=min(.97,math.hypot(nx,ny));l=.20+.66*(nx*LU[0]+ny*LU[1]+math.sqrt(1-m*m)*LU[2])+.16*math.sin(t*95)+R.gauss(0,.13);st=.95*math.exp(-((t-.245)/.020)**2)+.8*math.exp(-((t-.775)/.012)**2);L.append((-k+R.uniform(-.1,.1),brush(P,R.uniform(2.6,5.6),.03,.2,tinta(tra(FU,AR,min(1,st)),max(0,min(1,l))),mn=.2)))
    o+=''.join(q for z,q in sorted(L,key=lambda z:z[0]))
    for _ in range(900):   # attaccatura: ogni pelo esce dalla pelle, rado davanti e fitto dietro
        t=R.random();i=int(t*n);d=B[i]-A[i];h=math.hypot(*d)+.1;d=d/h;x,y=A[i]-d*abs(R.gauss(0,5))+np.array([R.gauss(0,1.5),R.gauss(0,1.5)]);v=A[max(0,min(n,i+(8 if t<.5 else -8)))]-A[i];v=v/(math.hypot(*v)+.01);u=v*(.9*abs(t-.5)*2)+d*.6+np.array([0,-.35]);u=u/math.hypot(*u);st=.9*math.exp(-((t-.245)/.022)**2);o+=pelo(x,y,u[0]+R.gauss(0,.12),u[1]+R.gauss(0,.12),R.uniform(14,34),R.uniform(1.8,3.4),tinta(tra(FU,AR,st),max(0,min(1,.34-(x-600)/520+R.gauss(0,.2)))),R.uniform(-.05,.05))
    for _ in range(260):   # contorno: setole che scappano
        t=R.random();i=int(t*n);x,y=B[i];j=B[min(n,i+6)]-B[max(0,i-6)];j=j/math.hypot(*j)*(1 if t<.5 else -1);u=j+np.array([(x-604)/260,(y-560)/330])*.55;u=u/math.hypot(*u);l=R.uniform(12,36);o+=pelo(x,y,u[0],u[1],l+4,6,INK)+pelo(x,y,u[0],u[1],l,2.6,tinta(FU,max(.05,min(.95,.45-(x-600)/420+R.gauss(0,.15)))))
    for sg,i in((-1,0),(1,n)):   # basetta: il pelo si sfina lungo la mascella
        for _ in range(90):
            q=R.random();x,y=A[i]*(1-q*.5)+B[i]*q*.5+np.array([R.gauss(0,5),R.uniform(-34,14)]);o+=pelo(x,y,-sg*.22+R.gauss(0,.12),.97,R.uniform(22,48),R.uniform(2,3.6),tinta(FU,max(.05,min(.9,.34-sg*.14+R.gauss(0,.18)))),R.uniform(-.05,.05))
    return o
SE=('#fffaff','#b3a0c8','#33224a')
def gomitolo(cx,cy,r,ry):   # seta avvolta a mano: fasci di giri che si incrociano, ognuno sopra il precedente
    R=random.Random(31);o=f'<ellipse cx="{cx+6}" cy="{cy+ry*.80:.0f}" rx="{r*1.05:.0f}" ry="24" fill="#0a0412" opacity=".85" filter="url(#b1)"/>';V=np.array([0,0,1.]);fas=[(.2,.1,1.),(1.5,.25,1.),(.8,.15,1.),(2.4,.2,.9),(-.35,.55,.42),(1.15,.75,.34),(2.75,.6,.36),(.45,.45,.30),(1.85,.9,.26)]
    inc=g=''
    for az,el,am in fas:
        nv=np.array([math.cos(az)*math.cos(el),math.sin(az)*math.cos(el),math.sin(el)]);u=np.cross(nv,V);u/=np.linalg.norm(u);v=np.cross(nv,u);dd=np.arange(-am,am+.01,.128)
        for e,d in enumerate(dd):
            d=d*.97+R.uniform(-.014,.014);q=math.sqrt(max(.01,1-d*d))*(1+R.uniform(-.004,.018));w=[]
            for a in np.linspace(0,6.283,121):
                p=nv*d+(u*math.cos(a)+v*math.sin(a))*q
                if p[2]>-.05:w.append(p)
            if len(w)<9:continue
            w=sorted(w,key=lambda p:float(p@(np.cross(nv,[0,0,1.])/np.linalg.norm(np.cross(nv,[0,0,1.])))));P=[(float(cx+p[0]*r),float(cy+p[1]*ry)) for p in w][::3]
            if len(P)<4:continue
            inc+=f'<path d="{path(P,False)}" fill="none" stroke="{INK}" stroke-width="17" stroke-linecap="round" stroke-linejoin="round"/>';g+=f'<path d="{path([(x+1.6,y+2.6) for x,y in P],False)}" fill="none" stroke="#1c1028" stroke-width="{13 if e in(0,len(dd)-1) else 11.5}" stroke-linecap="round" stroke-linejoin="round"/>'
            for a in range(len(P)-1):
                m=w[min(len(w)-1,a*3+1)];l=.10+.74*float(m@LU)+R.gauss(0,.04);x,y=P[a];z=P[a+1];g+=f'<path d="M{x:.1f} {y:.1f}L{z[0]:.1f} {z[1]:.1f}" stroke="{tinta(SE,max(0,min(1,l)))}" stroke-width="5.8" stroke-linecap="round"/>'
                ex,ey=z[0]-x,z[1]-y;h=math.hypot(ex,ey)+.01;g+=f'<path d="M{x-ey/h*1.6:.1f} {y+ex/h*1.6:.1f}L{z[0]+ey/h*1.6:.1f} {z[1]-ex/h*1.6:.1f}" stroke="{tinta(SE,max(0,min(1,l+.30)))}" stroke-width="1.8" stroke-linecap="round"/>'
    return o+inc+g+sf(cx+r*.62,cy+ry*.55,r*.46,ry*.46,'#1c1030',.55,1)
def ciuffo(cx,cy,r,ry):   # i capelli entrano nel gomitolo: le punte salgono sopra i primi giri
    R=random.Random(12);o=''
    for _ in range(190):
        a=R.uniform(.12,.88)*math.pi;x,y=cx+math.cos(a)*r*1.02,cy+math.sin(a)*ry*1.08+R.uniform(0,9);u=np.array([(cx-x)/r*.6+R.gauss(0,.12),-1.]);u=u/math.hypot(*u);o+=pelo(x,y,u[0],u[1],R.uniform(12,30),R.uniform(2.6,4.4),tinta(FU,max(0,min(1,.34-(x-cx)/r*.22+R.gauss(0,.17)))),R.uniform(-.06,.06))
    return o
def testa():
    TT='<g transform="translate(-6 26) rotate(-2.2 600 860)">'
    collo=cr([(536,800),(538,880),(524,940),(604,980),(690,940),(672,880),(670,800)],True);Y=lambda x:926+26*(1-((x-606)/96)**2)
    g=f'<path d="{path(collo)}" fill="{INK}" stroke="{INK}" stroke-width="12"/>'+clip(collo,f'<path d="{path(collo)}" fill="#8a7a54"/>'+sf(566,900,22,50,'#dccb94',.85,1)+sf(606,866,90,40,'#1c0c28',.95,2)+sf(652,906,30,70,'#1c0c28',.85,1)+''.join(brush(P,w,.3,.6) for P,w in(([(566,880),(576,914),(594,946)],8),([(646,880),(636,914),(616,946)],10)))+hatch([(664,870),(672,940)],[(630,880),(640,944)],9,4,.05))
    CO=cr([(516,892),(508,926),(512,952),(560,976),(606,984),(654,975),(700,950),(702,922),(692,890),(700,930),(654,948),(606,955),(558,948),(518,926)],True)   # colletto alto
    co=cr([(514,888),(506,930),(512,962),(558,986),(606,994),(656,985),(702,960),(706,926),(696,886),(684,918),(650,940),(606,948),(560,941),(528,920)],True)
    c=f'<path d="{path(co)}" fill="#c4b698"/>'+sf(540,960,40,20,'#f4ead0',.9,1)+sf(680,950,30,40,'#4a3458',.8,1)+hatch([(516,930),(560,950),(606,956),(654,949),(700,926)],[(512,960),(558,984),(606,992),(656,983),(702,958)],26,3.4,.02,lo=.7,hi=1)+brush([(514,952),(558,977),(606,985),(656,976),(702,951)],4,.1,.1,'#fff8e0',.7)
    lac=f'<path d="{path([(x+4,y+10) for x,y in co])}" fill="#0a0614" opacity=".6" filter="url(#b0)"/><path d="{path(co)}" fill="{INK}" stroke="{INK}" stroke-width="12" stroke-linejoin="round"/>'+clip(co,c)
    K=(612,216);A,B=(496,272),(744,142);sp1,_=ago(A,B,10);gm=gomitolo(K[0],K[1],72,60)
    i=nuovo();ma=f'<clipPath id="c{i}"><path d="M0 0H550V400H0ZM676 0H1200V400H676Z"/></clipPath><g clip-path="url(#c{i})">{sp1}</g>'   # lo spillone passa sotto i giri
    of=sf(553,243,9,11,'#140a1e',.85,0)+sf(674,179,9,11,'#140a1e',.85,0)
    return (g+lac+f'<g filter="url(#b1)" opacity=".6"><ellipse cx="606" cy="884" rx="96" ry="26" fill="#0a0614"/></g>'+TT+faccia()+capelli()+spilli()+'</g>',TT+gm+ciuffo(K[0],K[1],72,60)+of+ma+'</g>')

def filiera(p,u,w,seme):   # la punta dell'addome: il pelo si stringe a pennello e il filo esce dal mezzo
    R=random.Random(seme);n=np.array([-u[1],u[0]]);I=L=''
    for _ in range(420):
        k=R.random();m=R.uniform(-1,1);r=w*(1-k*.86);q=np.array(p)+u*(k*46-26)+n*m*r;d=u*1.1-n*m*.55*(1-k*.4);d=d/math.hypot(*d);l=R.uniform(14,26);a=max(0,min(1,.34+.42*(n[0]*m*LU[0]+n[1]*m*LU[1])+.12+R.gauss(0,.13)))
        if abs(m)>.8:I+=pelo(q[0],q[1],d[0],d[1],l+7,9,INK)
        L+=(pelo(q[0],q[1],d[0],d[1],l,R.uniform(2.6,4.4),tinta(FU,a)))
    return I+L
if __name__=='__main__':
    ad,cu,ua=addome();om,gi=gilet();SC=1.1;OX,OY=606,1030;sg_=lambda x,y:(OX+(x-OX)*SC,OY+(y-OY)*SC);G_=f'<g transform="translate({OX} {OY}) scale({SC}) translate({-OX} {-OY})">'
    p0=(cu[0]+ua[0]*20,cu[1]+ua[1]*20);su_=filo([(cu[0]-ua[0]*6,cu[1]-ua[1]*6),(p0[0]-2,p0[1]-6),(886,30),(890,-40)],8)
    an,e=ago((918,890),(846,572),12)
    lento=filo([sg_(606,264),sg_(664,282),sg_(730,326),(806,400),(836,480),(e[0]-9,e[1]-34),(e[0]-1,e[1]-1)],5);coda=filo([(e[0],e[1]),(e[0]+15,e[1]+8),(e[0]+25,e[1]+34),(e[0]+20,e[1]+66),(e[0]+30,e[1]+92)],4)
    D1,D2=ZD['D1'],ZD['D2'];ta,tb=testa()
    s=ad+su_+filiera(cu,ua,30,3)+''.join(ZA[k].disegna() for k in('A1','A2'))+ZA['A2'].unghie()+''.join(ZA[k].disegna() for k in('B1','B2','C1','C2'))
    s+=forbici(322,640,-9,1.0)+coda+an+D1.disegna()+D2.disegna()+D1.unghie(1.1)+D2.unghie(1.1)
    s+=G_+om+gi+metro([(572,884),(516,896),(478,942),(466,1030),(470,1120),(460,1210),(462,1300)],40,39,1,1)+metro([(640,884),(698,896),(736,942),(748,1030),(742,1120),(752,1210),(746,1300)],40,10,-1,2)+targa(606,1062,-4)+ta+'</g>'+lento+G_+tb+'</g>'
    open('strati/tarantola.svg','w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 1200" width="1200" height="1200"><defs>{DEF}</defs>{s}</svg>');print(len(s)//1000,'KB')
