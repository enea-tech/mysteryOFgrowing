# attrezzi comuni al secondo mondo: tubi, volumi, ossa, tutto a china con la luce della luna da in alto a sinistra
from foglia import *
LUC=(-.5,-.62,.6)
OSSO=('#f2e8c4','#b7a27a','#4e3b46')
def riga(P,w,a=.25,b=.5,lu=None,dx=-3,dy=-4,k=.42,op=.75,c=INK):   # piega: il nero, e accanto il filo di luce
    return brush(P,w,a,b,c)+(brush([(x+dx,y+dy) for x,y in P],w*k,a,b,lu,op) if lu else '')
class Tubo:   # due bordi appaiati: t lungo, s di traverso
    def __init__(s,P,W,n=12,nodi=0,seme=0):
        Q=cr(P,False,n);w=cr([(i*50,v) for i,v in enumerate(W)],False,n);N=len(Q);s.A=[];s.B=[];R=random.Random(seme);f=R.uniform(0,6)
        for i,(x,y) in enumerate(Q):
            u=Q[min(N-1,i+1)];v=Q[max(0,i-1)];dx,dy=u[0]-v[0],u[1]-v[1];d=math.hypot(dx,dy) or 1;h=max(1,at(w,i/(N-1))[1]/2);a=h*(1+nodi*math.sin(i*.9+f));b=h*(1+nodi*math.sin(i*1.1+f*2));s.A.append((x+dy/d*a,y-dx/d*a));s.B.append((x-dy/d*b,y+dx/d*b))
    def p(s,t,k):t=max(0,min(1,t));a,b=at(s.A,t),at(s.B,t);return (a[0]+(b[0]-a[0])*k,a[1]+(b[1]-a[1])*k)
    def r(s,k,a,b,n=9,j=0):return [s.p(a+(b-a)*i/(n-1),k+j*math.sin(i*1.4+k*20)) for i in range(n)]
    def giro(s):return s.A+s.B[::-1]
    def pelle(s,pal,nt=40,ns=7,amb=.44):
        q='';P=pal if callable(pal) else (lambda t:pal)
        for i in range(nt):
            for j in range(ns):
                a,b,c,d=i/nt,(i+1.35)/nt,j/ns,min(1,(j+1.2)/ns);A,B=s.p(a,0),s.p(a,1);l=math.hypot(A[0]-B[0],A[1]-B[1]) or 1;x=((c+d)/2-.5)*2;nx,ny=(A[0]-B[0])/l*-x,(A[1]-B[1])/l*-x;L=amb+.56*(nx*LUC[0]+ny*LUC[1]+math.sqrt(max(0,1-x*x))*LUC[2])
                q+=f'<path d="{path([s.p(a,c),s.p(b,c),s.p(b,d),s.p(a,d)])}" fill="{tinta(P(a),max(0,min(1,L+random.gauss(0,.015))))}"/>'
        return q
    def ombra(s):   # il lato in ombra: quello che guarda in basso a destra
        a,b=s.p(.5,0),s.p(.5,1);return 1 if (b[0]-a[0])*.5+(b[1]-a[1])*.62>0 else 0
    def tratti(s,n,w,lo=.3,hi=.9,t0=0,t1=1,k=.55,c=INK):
        o=s.ombra();return hatch(s.r(o*.98+.01,t0,t1,12),s.r(k if o else 1-k,t0+.01,t1,12),n,w,.06 if o else -.06,lo=lo,hi=hi,c=c)
nero=lambda Q,w=14,c=INK:f'<path d="{path(Q)}" fill="{c}" stroke="{c}" stroke-width="{w}" stroke-linejoin="round"/>'
cerchio=lambda x,y,rx,ry=None,n=26,a0=0,a1=360:[(x+math.cos(math.radians(a0+(a1-a0)*i/n))*rx,y+math.sin(math.radians(a0+(a1-a0)*i/n))*(ry or rx)) for i in range(n+(a1-a0<360))]
def volume(Q,pal,c,r,na=56,nr=11,amb=.45,dif=.54,f=None):   # gonfia una sagoma chiusa come un mezzo uovo
    q='';P=pal if callable(pal) else (lambda x,y:pal)
    for i in range(na):
        for j in range(nr):
            a,b=j/nr,min(1,(j+1.3)/nr);p=lambda t,k:(c[0]+(at(Q,t%1)[0]-c[0])*k,c[1]+(at(Q,t%1)[1]-c[1])*k);t0,t1=i/na,(i+1.35)/na;m=p((i+.5)/na,(a+b)/2);x=(m[0]-c[0])/r[0];y=(m[1]-c[1])/r[1];h=math.hypot(x,y);g=min(.98,h)/(h or 1);x*=g;y*=g
            l=amb+dif*(x*LUC[0]+y*LUC[1]+math.sqrt(max(0,1-x*x-y*y))*LUC[2])+random.gauss(0,.013)+(f(*m) if f else 0);q+=f'<path d="{path([p(t0,a),p(t1,a),p(t1,b),p(t0,b)])}" fill="{tinta(P(*m),max(0,min(1,l)))}"/>'
    return q
def tubo(P,W,pal,w=11,seme=0,tr=0,tw=4,nodi=0,nt=0,extra=None,**k):   # tubo finito: contorno, pelle, tratteggio
    T=Tubo(P,W,nodi=nodi,seme=seme);n=nt or max(8,int(sum(math.dist(a,b) for a,b in zip(P,P[1:]))/7));return nero(T.giro(),w)+clip(T.giro(),T.pelle(pal,n,6)+(T.tratti(tr,tw,**k) if tr else '')+(extra(T) if extra else ''))
def osso(a,b,w0,w1,pal=OSSO,w=11):   # due teste e un collo sottile
    dx,dy=b[0]-a[0],b[1]-a[1];d=math.hypot(dx,dy) or 1;n=(-dy/d,dx/d);p=lambda t,k:(a[0]+dx*t+n[0]*k,a[1]+dy*t+n[1]*k);L=[p(-.08,w0*.3),p(.02,w0*.56),p(.2,w0*.36),p(.5,w0*.27),p(.8,w1*.34),p(.98,w1*.54),p(1.08,w1*.26)];R_=[p(1.08,-w1*.26),p(.98,-w1*.54),p(.8,-w1*.34),p(.5,-w0*.27),p(.2,-w0*.36),p(.02,-w0*.56),p(-.08,-w0*.3)];Q=cr(L+R_,True,8)
    return nero(Q,w)+clip(Q,f'<path d="{path(Q)}" fill="{pal[1]}"/>'+brush([(x-w0*.14,y-w0*.14) for x,y in(p(-.05,0),p(.5,0),p(1.05,0))],w0*.42,.1,.2,pal[0])+hatch([(x+w0*.5,y+w0*.25) for x,y in(p(0,0),p(.5,0),p(1,0))],[(x+w0*.05,y+w0*.05) for x,y in(p(0,0),p(.5,0),p(1,0))],max(6,int(d/7)),3.6,.05,lo=.5,hi=1))
FI='<filter id="{}" x="-60%" y="-60%" width="220%" height="220%"><feGaussianBlur stdDeviation="{}"/></filter>'
DEF=FI.format('b0',3)+FI.format('b1',8)+FI.format('b2',18)+FI.format('b3',40)
def salva(n,W,H,s,vb=None):open(n,'w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{vb or f"0 0 {W} {H}"}" width="{W}" height="{H}"><defs>{DEF}</defs>{s}</svg>')
def dito(T,pal,nocche=(.36,.68),tr=16,un=('#4c3a44','#cbbcd0'),luce='#fbffe0',nt=34):   # solo il ripieno: il contorno lo fa la mano intera
    c=T.pelle(pal,nt,7);W=lambda t:math.dist(T.p(t,0),T.p(t,1))
    for t in nocche:
        w=W(t);x,y=T.p(t-.03,.36);c+=sf(x,y,w*.34,w*.24,luce,.7,0)
        for d,a,b in((-.03,.22,.74),(.005,.14,.84),(.038,.26,.70)):c+=brush([T.p(t+d+.012,a),T.p(t+d-.008,(a+b)/2),T.p(t+d+.012,b)],w*.13,.35,.35)
    c+=T.tratti(tr,max(3,W(.5)*.15),.25,.75)+brush(T.r(.30,.06,.26,5),max(2.6,W(.1)*.11),.4,.5)
    return clip(T.giro(),c)
def unghia(T,l,un=('#4c3a44','#cbbcd0'),w=6):   # artiglio che nasce dalla punta del dito
    a,b=T.p(.90,.5),T.p(1,.5);dx,dy=b[0]-a[0],b[1]-a[1];d=math.hypot(dx,dy) or 1;dx/=d;dy/=d;h=math.dist(T.p(.92,0),T.p(.92,1))*.46;u=[(a[0]-dy*h*.8,a[1]+dx*h*.8),(b[0]-dy*h*.9,b[1]+dx*h*.9),(b[0]+dx*l*.6-dy*h*.4,b[1]+dy*l*.6+dx*h*.4),(b[0]+dx*l,b[1]+dy*l),(b[0]+dx*l*.5+dy*h*.6,b[1]+dy*l*.5-dx*h*.6),(b[0]+dy*h*.9,b[1]-dx*h*.9),(a[0]+dy*h*.8,a[1]-dx*h*.8)]
    return shape(u,un[0],f'stroke="{INK}" stroke-width="{w}" stroke-linejoin="round"')+brush([(a[0]+dy*h*.25,a[1]-dx*h*.25),(b[0]+dy*h*.25,b[1]-dx*h*.25),(b[0]+dx*l*.7,b[1]+dy*l*.7)],w*.6,.2,.7,un[1],.95)
def mano(D,dorso,pal,w=14,l=18,un=('#4c3a44','#cbbcd0'),polso=None,vol=None,extra='',tr=16):   # un contorno solo per tutta la mano: niente dita appoggiate sopra
    P=pal if callable(pal) else (lambda t:pal);TT=[Tubo(p,W,seme=i) for i,(p,W) in enumerate(D)];s=''.join(nero(T.giro(),w) for T in TT)+nero(dorso,w)+(nero(polso.giro(),w) if polso else '')
    b=P(0);c=(sum(x for x,y in dorso)/len(dorso),sum(y for x,y in dorso)/len(dorso));r=vol or (max(abs(x-c[0]) for x,y in dorso)*1.05,max(abs(y-c[1]) for x,y in dorso)*1.05)
    s+=clip(dorso,volume(dorso,b,c,r,44,8,.46)+extra)
    if polso:   # il braccio sfuma nel dorso: nessuna giuntura
        i=nuovo();u=polso.p(.42,.5);v=polso.p(1,.5);a=[p for p in polso.giro()+dorso];x0,y0,x1,y1=min(p[0] for p in a)-9,min(p[1] for p in a)-9,max(p[0] for p in a)+9,max(p[1] for p in a)+9
        s+=f'<linearGradient id="g{i}" gradientUnits="userSpaceOnUse" x1="{c[0]:.1f}" y1="{c[1]:.1f}" x2="{u[0]:.1f}" y2="{u[1]:.1f}"><stop offset="0" stop-color="#000"/><stop offset=".72" stop-color="#fff"/></linearGradient><mask id="m{i}" maskUnits="userSpaceOnUse" x="{x0:.0f}" y="{y0:.0f}" width="{x1-x0:.0f}" height="{y1-y0:.0f}"><rect x="{x0:.0f}" y="{y0:.0f}" width="{x1-x0:.0f}" height="{y1-y0:.0f}" fill="url(#g{i})"/></mask><g mask="url(#m{i})">{clip(polso.giro(),polso.pelle(b,30,8)+polso.tratti(24,5,.2,.7)+riga(polso.r(.36,.2,.8,8,.03),4.5,.4,.6,b[0])+riga(polso.r(.56,.3,1,8,.03),4.5,.4,.6,b[0]))}</g>'
    for i,T in enumerate(TT):
        s+=dito(T,pal,tr=tr);x,y=T.p(.03,.5);h=math.dist(T.p(.05,0),T.p(.05,1));s+=clip(dorso,sf(x,y,h*.62,h*.55,b[1],.9,0));z=T.p(.10,.45);q=(c[0]+(x-c[0])*.35,c[1]+(y-c[1])*.35);s+=clip(dorso+[],riga([z,((z[0]+q[0])/2,(z[1]+q[1])/2-2),q],h*.17,.35,.6,b[0],-2,-3))
    for i,T in enumerate(TT):s+=unghia(T,l,un,w*.45)
    return s
def immerso(s,y,a=3,x0=-60,x1=1140,f=0,arco=None):   # taglia al pelo dell'acqua, con l'onda
    g=arco or (lambda x:0);return clip([(x0,-200)]+[(x1,-200)]+[(x,y+g(x)+a*math.sin(x*.07+f)+a*.6*math.sin(x*.19+f*2)) for x in range(int(x1),int(x0),-8)],s)
def ciocca(x,y,l,w,seme,pal=('#c6d676','#6c8040','#33432a'),n=0,g=13):   # muschio: gira sopra al ramo (g = quanto sale) e cola in fili a punta, mai pari
    R=random.Random(seme);n=n or max(5,int(w/6));F=[]
    for i in range(n):k=(i+.5)/n-.5;h=l*(1.08-1.7*abs(k)**1.2)*R.uniform(.55,1.12);a=x+k*w;d=R.uniform(-6,6);F.append(([(a*.72+x*.28,y-g*(1-3.2*k*k)),(a*.97+x*.03,y-g*.1),(a+R.uniform(-3,3),y+h*.35),(a+d*.6,y+h*.72),(a+d,y+h)],w/n*1.9*R.uniform(.8,1.1)))
    s=''.join(brush(P,q+8,.22,.85,mn=.35) for P,q in F)
    for P,q in F:s+=brush(P,q,.22,.85,pal[1] if R.random()<.7 else mix(pal[1],pal[2],.5),mn=.3)
    for P,q in F:s+=brush([(a-q*.2,b+2) for a,b in P[:4]],q*.34,.15,.8,pal[0],.9)+brush([(a+q*.36,b+4) for a,b in P[1:4]],q*.26,.15,.8,INK,.8)
    return s
def tappeto(x,y,w,h,l,seme):   # muschio cresciuto sull'orlo di un'asse: una macchia larga, ciuffi corti, pochi fili che pendono
    R=random.Random(seme);n=9;su=[(x-w/2+w*i/n,y-h*(math.sin(3.14*i/n)**.7)*R.uniform(.55,1.1)) for i in range(n+1)];gi=[(x+w/2-w*i/n,y+R.uniform(5,20)*(1.1-abs(i/n-.5))) for i in range(1,n)];Q=cr(su+gi,True,6);s=''
    F=[(x+R.uniform(-.40,.40)*w,l*R.uniform(.35,1.1),R.uniform(7,10)) for _ in range(max(4,int(w/13)))]
    for c,k in((INK,8),('#6c8040',0)):s+=''.join(brush([(a,y),(a+2*math.sin(b),y+b*.5),(a-3*math.sin(b*2),y+b+8)],q+k,.05,.8,c,mn=.25) for a,b,q in F)
    s+=''.join(brush([(a-1.5,y+4),(a-1+2*math.sin(b),y+b*.5)],2.8,.2,.6,'#c6d676',.9) for a,b,q in F)+nero(Q,11)+clip(Q,volume(Q,('#b4cc58','#5f7a34','#26361f'),(x,y-h*.3),(w*.55,h*1.3),36,5,.44))
    for f in range(3):
        for i in range(int(w/9)):a=x+R.uniform(-.46,.46)*w;e=h*math.sqrt(max(0,1-(2*(a-x)/w)**2));b=y-e*(.85-.42*f)+R.uniform(-3,3);d=R.uniform(-6,6);z=R.uniform(6,12);s+=brush([(a,b+6),(a+d*.3,b),(a+d,b-z)],6,.1,.8)+brush([(a-1,b+5),(a-1+d*.3,b),(a-1+d,b-z*.7)],3.2,.1,.8,('#6f8c36','#94b24a','#cfe06a')[f])
    return s
def gonfia(PP,box):   # una o piu' sagome unite, gonfiate come un palloncino solo: dove si toccano non resta nessuna giuntura
    from PIL import Image,ImageDraw
    x0,y0,x1,y1=box;W,H=x1-x0,y1-y0;M=Image.new('L',(W,H));d=ImageDraw.Draw(M);u=None
    for Q in PP:d.polygon([(x-x0,y-y0) for x,y in Q],fill=255)
    for s,n in((8,700),(4,300),(2,160)):
        w,h=W//s,H//s;m=np.asarray(M.resize((w,h),Image.BOX),np.float32)/255;u=np.zeros((h,w),np.float32) if u is None else np.asarray(Image.fromarray(u).resize((w,h),Image.BILINEAR))*m
        for _ in range(n):p=np.pad(u,1);u=((p[:-2,1:-1]+p[2:,1:-1]+p[1:-1,:-2]+p[1:-1,2:]+s*s)/4*m).astype(np.float32)
    return 2*np.sqrt(np.maximum(0,np.asarray(Image.fromarray(u).resize((W,H),Image.BICUBIC))))
def pelle_unica(z,box,pal,amb=.47,dif=.55,ao=.012,mo=1.6,piu=0):   # il rilievo prende la stessa luce dappertutto; pal(x,y) -> 0..1 tra due tavolozze
    from PIL import Image;from finitura import sfoca;import io,base64
    x0,y0,x1,y1=box;P,Q,k=pal;z=sfoca(z.astype(np.float32),mo);gy,gx=np.gradient(z);n=np.sqrt(gx*gx+gy*gy+1);l=amb+dif*(-gx*LUC[0]-gy*LUC[1]+LUC[2])/n-np.clip((sfoca(z,15)-z)*ao,0,.30)
    r=np.random.default_rng(8);g=sfoca(r.normal(0,1,z.shape).astype(np.float32),7);l=np.clip(l+g/g.std()*.016+piu,0,1);Y,X=np.mgrid[y0:y1,x0:x1];K=np.clip(k(X,Y),0,1)[...,None]
    T=lambda p:np.array([[int(tinta(p,i/255)[j:j+2],16) for j in(1,3,5)] for i in range(256)],np.float32);i=(l*255).astype(int);c=T(P)[i]*(1-K)+T(Q)[i]*K;b=io.BytesIO();Image.fromarray(c.round().astype('uint8')).save(b,'PNG');return f'<image x="{x0}" y="{y0}" width="{x1-x0}" height="{y1-y0}" href="data:image/png;base64,{base64.b64encode(b.getvalue()).decode()}"/>'
def corda(P,W,pal,segni=1,china=1,colore=1,orlo=5.5):   # un tralcio tondo fatto di sfere: dove gira stretto resta tondo anche il contorno. pal(t) -> tavolozza
    pal_=pal if callable(pal) else (lambda t:pal);C=cr(P,False,16);w=cr([(i*50,v) for i,v in enumerate(W)],False,16);n=min(len(C),len(w));D=[0]
    for a,b in zip(C,C[1:n]):D.append(D[-1]+math.dist(a,b))
    m=max(2,int(D[-1]/2.6));L=[]
    for i in range(m+1):
        d=D[-1]*min(1,i/m);j=min(n-2,max(0,int(np.searchsorted(D,d))-1));f=(d-D[j])/((D[j+1]-D[j]) or 1);L.append((C[j][0]+(C[j+1][0]-C[j][0])*f,C[j][1]+(C[j+1][1]-C[j][1])*f,max(1.2,w[j][1]/2),i/m,(C[j+1][0]-C[j][0],C[j+1][1]-C[j][1])))
    s=f'<g fill="{INK}">'+''.join(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r+orlo:.1f}"/>' for x,y,r,_,_ in L)+'</g>' if china else ''
    if colore:
        for k in range(8):   # dal bordo in ombra al filo di luce
            for x,y,r,t,_ in L:s+=f'<circle cx="{x-r*.045*k:.1f}" cy="{y-r*.06*k:.1f}" r="{r*(1-.115*k):.1f}" fill="{tinta(pal_(t),.22+.085*k)}"/>'
    if segni:
        for i in range(2,len(L)-2,4):
            x,y,r,t,(dx,dy)=L[i];d=math.hypot(dx,dy) or 1;nx,ny=-dy/d,dx/d
            if nx*.5+ny*.62<0:nx,ny=-nx,-ny
            if nx*.5+ny*.62>.25:s+=brush([(x+nx*r*1.02,y+ny*r*1.02),(x+nx*r*(.5+.1*(i%3))+1,y+ny*r*(.5+.1*(i%3)))],3.8,.05,.85)
    return s
