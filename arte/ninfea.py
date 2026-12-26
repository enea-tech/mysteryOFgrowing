# Ninfea Miope: annegata da un pezzo. Un occhio e' cieco, l'altro non c'e' piu': cosi' gli stami ne hanno fatti crescere altri. Sta in un copertone pieno d'acqua nera
from foglia import *
import fumetto as fu
FASE=globals().get('FASE',4)   # 0 bocciolo che guarda, 1 qualcuno lo apre da dentro, 2 dorme con la bocca cucita, 3 si sveglia senza un occhio, 4 Ninfea (vedi ninfea_fasi.py)
S0,AC=((1,1),(1,.85),(.68,.42),(.86,.14),(1,0))[FASE]   # grandezza della pianta, quanto e' acerba (verde)
random.seed(77)
o=[]
LUC=(-.5,-.62,.6)
PE=('#eef6c8','#93b886','#22363a')      # pelle d'annegata: luce, colore, ombra
SAN='#6e1a30';OSSO=('#f0e5bd','#b09a70','#4a3840')
def riga(P,w,a=.25,b=.5,lu=None,dx=-4,dy=-5,k=.42,op=.75):   # piega: il nero, e accanto il filo di luce
    return brush(P,w,a,b)+(brush([(x+dx,y+dy) for x,y in P],w*k,a,b,lu,op) if lu else '')
class Tubo:   # due bordi appaiati: t lungo, s di traverso
    def __init__(s,P,W,n=14):
        Q=cr(P,False,n);w=cr([(i*50,v) for i,v in enumerate(W)],False,n);N=len(Q);s.A=[];s.B=[]
        for i,(x,y) in enumerate(Q):
            u=Q[min(N-1,i+1)];v=Q[max(0,i-1)];dx,dy=u[0]-v[0],u[1]-v[1];d=math.hypot(dx,dy) or 1;h=at(w,i/(N-1))[1]/2;s.A.append((x+dy/d*h,y-dx/d*h));s.B.append((x-dy/d*h,y+dx/d*h))
    def p(s,t,k):t=max(0,min(1,t));a,b=at(s.A,t),at(s.B,t);return (a[0]+(b[0]-a[0])*k,a[1]+(b[1]-a[1])*k)
    def r(s,k,a,b,n=9,j=0):return [s.p(a+(b-a)*i/(n-1),k+j*math.sin(i*1.4+k*20)) for i in range(n)]
    def giro(s):return s.A+s.B[::-1]
    def pelle(s,pal,nt=60,ns=8):
        q=''
        for i in range(nt):
            for j in range(ns):
                a,b,c,d=i/nt,(i+1.35)/nt,j/ns,min(1,(j+1.2)/ns);A,B=s.p(a,0),s.p(a,1);l=math.hypot(A[0]-B[0],A[1]-B[1]) or 1;x=((c+d)/2-.5)*2;nx,ny=(A[0]-B[0])/l*-x,(A[1]-B[1])/l*-x;L=.44+.56*(nx*LUC[0]+ny*LUC[1]+math.sqrt(max(0,1-x*x))*LUC[2])
                q+=f'<path d="{path([s.p(a,c),s.p(b,c),s.p(b,d),s.p(a,d)])}" fill="{tinta(pal(a),max(0,min(1,L+random.gauss(0,.015))))}"/>'
        return q
nero=lambda Q,w=16:f'<path d="{path(Q)}" fill="{INK}" stroke="{INK}" stroke-width="{w}" stroke-linejoin="round"/>'
cerchio=lambda x,y,rx,ry=None,n=26,a0=0,a1=360:[(x+math.cos(math.radians(a0+(a1-a0)*i/n))*rx,y+math.sin(math.radians(a0+(a1-a0)*i/n))*(ry or rx)) for i in range(n+(a1-a0<360))]
# ═══ PETALI: carne pallida, sangue alla base, neri e duri in punta come unghie ═══
PB=('#e8806c','#a02a3c','#300a20');PC=('#fff8d8','#e6c4aa','#7a3e54');PT=('#a07cb0','#54306a','#1a0c26')
if FASE<4:PB=tra(PB,('#c4cc80','#66803e','#1a2a26'),AC);PC=tra(PC,('#f4f8c4','#a8bd74','#38503e'),AC);PT=tra(PT,('#a59ab8','#5a5a72','#171c2c'),AC*.55);SAN=mix(SAN,'#35502c',AC*.75)
LARG=cr([(0,38),(12,62),(28,90),(44,100),(60,92),(75,70),(88,38),(96,14),(100,2)],False,10)
def larg(t):
    for a,b in zip(LARG,LARG[1:]):
        if a[0]<=t*100<=b[0]:return (a[1]+(b[1]-a[1])*(t*100-a[0])/(b[0]-a[0]+1e-9))/100
    return .02
def petalo(P,W,seme,lin=12,buio=0.,buco=(),strappo=(),lato=1):   # lato: da che parte sta l'ombra
    R=random.Random(seme);Q=cr(P,False,16);N=len(Q);A=[];B=[];f1,f2=R.uniform(0,6),R.uniform(0,6)
    for i,(x,y) in enumerate(Q):
        t=i/(N-1);u=Q[min(N-1,i+1)];v=Q[max(0,i-1)];dx,dy=u[0]-v[0],u[1]-v[1];d=math.hypot(dx,dy) or 1;w=W*larg(t);tg=lambda sg:1-sum(q*math.exp(-((t-c)/.022)**2) for c,q,z in strappo if z==sg)
        ha=w*(1+.035*math.sin(t*15+f1)+.02*math.sin(t*37+f2))*tg(-1);hb=w*(1+.035*math.sin(t*14+f2)+.02*math.sin(t*33+f1))*tg(1);A.append((x+dy/d*ha,y-dx/d*ha));B.append((x-dy/d*hb,y+dx/d*hb))
    def p(t,k):t=max(0,min(1,t));m,n=at(A,t),at(B,t);return (m[0]+(n[0]-m[0])*(k+1)/2,m[1]+(n[1]-m[1])*(k+1)/2)
    r=lambda k,a,b,n=9,cu=0:[p(a+(b-a)*i/(n-1),k*(1-cu*(i/(n-1))**2)) for i in range(n)]
    G=A+B[::-1];sc=lambda c:tuple(mix(x,'#1b0f2c',buio) for x in c);c='';nt,ns=46,12
    for i in range(nt):
        for j in range(ns):
            t=(i+.5)/nt;k=(j+.5)/ns*2-1;m,n=p(t,-1),p(t,1);l=math.hypot(m[0]-n[0],m[1]-n[1]) or 1;ax,ay=(n[0]-m[0])/l,(n[1]-m[1])/l
            e=k*1.02+(.55 if k<0 else -.55)*math.exp(-(k/.16)**2);z=-.62*e if abs(k)<.80 else .9*(1 if k>0 else -1)*(abs(k)-.74)*3   # a coppa, con la costa in mezzo e l'orlo che si arriccia
            L=.50+.50*(z*ax*LUC[0]+z*ay*LUC[1])+.10*math.sin(t*3.1)-.16*(1-t)**3-.06+R.gauss(0,.012);cc=tra(PB,PC,(t-.10-.05*abs(k))/.30) if t<.62 else tra(PC,PT,(t-.66+.07*abs(k))/.24)
            c+=f'<path d="{path([p(i/nt,j/ns*2-1),p((i+1.4)/nt,j/ns*2-1),p((i+1.4)/nt,min(1,(j+1.25)/ns*2-1)),p(i/nt,min(1,(j+1.25)/ns*2-1))])}" fill="{tinta(sc(cc),max(0,min(1,L)))}"/>'
    C=r(0,.0,.86,12);c+=brush([(x+3,y+4) for x,y in C],13,.02,.9)+brush(C,8,.02,.9,sc(PB)[1])+brush([(x-2,y-2) for x,y in C],3.6,.05,.8,sc(PC)[0],.85)   # costa
    for k,e in((-.64,.60),(-.36,.72),(.34,.74),(.66,.58)):   # poche vene, lunghe, che si dividono una volta
        e*=R.uniform(.9,1.08);q=r(k,.03,e,9,.30);c+=brush(q,6.5,.02,.85,mix(SAN,'#1b0f2c',buio),.9);t=.03+(e-.03)*.5;m=k*(1-.3*.25);c+=brush([p(t,m),p(t+.07,m+.10*(1 if k>0 else -1)),p(t+.17,m+.17*(1 if k>0 else -1))],4,.02,.85,mix(SAN,'#1b0f2c',buio),.8)
    for i in range(15):k=-.94+1.88*i/14+R.uniform(-.03,.03);l=R.uniform(.10,.24)*(1.3 if k*lato>.1 else .85);c+=brush([p(0,k),p(l*.5,k),p(l,k*.96)],R.uniform(6,9),.02,.9)
    for i in range(20):t=.16+.70*i/19+R.uniform(-.012,.012);c+=brush([p(t,.99*lato),p(t+.02,.8*lato),p(t+.035,(.99-R.uniform(.20,.46))*lato)],R.uniform(4.5,7),.02,.85)
    for i in range(7):t=.72+.2*i/6;c+=brush([p(t,-.97*lato),p(t+.02,-.8*lato),p(t+.03,-.62*lato)],R.uniform(3.5,5),.02,.85)
    c+=brush(r(-.86*lato,.30,.74,8),5,.3,.4,sc(PC)[0],.8)+brush(r(-.30*lato,.82,.97,5),5,.2,.5,'#d8c4d2',.75)   # luce sull'orlo e sulla punta dura
    for t,k,z in buco:
        x,y=p(t,k);q=[(x+math.cos(g/9*6.283)*z*R.uniform(.7,1.25),y+math.sin(g/9*6.283)*z*R.uniform(.6,1.1)) for g in range(9)];c+=shape([(x+(a_-x)*1.6,y+(b_-y)*1.6) for a_,b_ in q],'#5a2036','opacity=".7"')+shape(q,'#0b0612',f'stroke="{INK}" stroke-width="5"')+brush([(a_+1,b_+3) for a_,b_ in q[1:5]],3.4,.2,.3,'#f0d9b8',.8)
    return f'<path d="{path([(x+10,y+15) for x,y in G])}" fill="#120a1c" opacity=".5" filter="url(#b2)"/>'+nero(G,lin*1.7)+clip(G,c)+brush(A[::4]+[A[-1]],lin,.05,.12)+brush(B[::4]+[B[-1]],lin*1.15,.05,.12)
CX,CY=600,440
def raggio(g,r0,r1,cu):   # costa di un petalo: esce dalla testa e si incurva come un artiglio
    a=math.radians(g);q=[]
    for i in range(6):t=i/5;b=a+math.radians(cu)*t**2.2;r=r0+(r1-r0)*t;q.append((CX+math.cos(b)*r,CY-math.sin(b)*r))
    return q
FUORI=[(90,388,8),(62,404,-14),(118,404,15),(33,424,-15),(148,424,16),(5,430,-14),(176,432,15),(-24,416,-16),(205,416,17),(-50,404,-14),(231,404,15)]
if FASE==2:FUORI=[(90,322,5),(64,334,9),(116,330,-8),(38,340,18),(142,338,-17),(12,338,28),(168,336,-27),(-14,322,36),(194,322,-37)]   # mezza chiusa: i petali tornano verso l'alto
if FASE==3:FUORI=[(90,372,6),(62,384,-4),(118,380,5),(33,396,-5),(148,392,6),(5,394,-4),(176,392,5)]
for i in((0,1,2,3,4,5,6,9,10,7,8) if FASE==4 else range(len(FUORI))):g,l,cu=FUORI[i];o.append(petalo(raggio(g,110,l,cu),68,20+i,12,.42,[(.60,.3,12)] if i in(5,) else (),[(.62,.5,1)] if i in(4,7) else (),1 if math.cos(math.radians(g))>=0 else 1))
MEZZO=[(76,330,-10),(104,330,11),(48,350,-14),(133,350,15),(19,362,-15),(162,362,16),(-9,362,-15),(190,362,16),(-37,350,-15),(218,350,16)]
if FASE==2:MEZZO=[(78,282,6),(102,280,-6),(52,294,15),(128,292,-15),(26,300,26),(154,298,-25),(-2,298,34),(182,296,-33),(-30,284,40),(210,282,-40)]
if FASE==3:MEZZO=[(76,318,-3),(104,318,4),(48,334,-5),(133,334,5),(19,342,-5),(162,342,6),(-9,338,-4),(190,338,5),(-34,306,-7),(214,300,8)]
for i in((0,1,2,3,4,5,8,9,6,7) if FASE==4 else range(len(MEZZO))):g,l,cu=MEZZO[i];o.append(petalo(raggio(g,110,l,cu),66,40+i,12,0,{2:[(.62,-.3,12)],5:[(.60,.28,14),(.70,-.1,7)],8:[(.64,.2,11)]}.get(i,()),{3:[(.55,.45,-1)],6:[(.60,.5,1)]}.get(i,())))
dietro=''.join(o);o=[]
# ═══ GAMBO ═══
GA=(('#c4c987','#6f8250','#1e2a2c'),('#c79a94','#7a3a50','#26102a'))
ST=Tubo([(604,650),(610,730),(592,800),(590,868),(598,918),(600,990)],(104,84,78,88,108,132));g_=ST.pelle(lambda t:tra(GA[1],GA[0],t*1.9-.15),70,9)
for k,a,b in((.16,.02,.6),(.3,.2,.98),(.47,.0,.52),(.52,.6,1),(.66,.1,.9),(.83,.0,.7)):g_+=riga(ST.r(k,a,b,12,.02),11,.12,.3,'#e6e2a8')
g_+=hatch(ST.r(.99,.0,1),ST.r(.62,.02,1),44,6.5,.05,lo=.3,hi=.95)+hatch(ST.r(.01,.1,1),ST.r(.2,.1,1),20,5,-.05,lo=.3,hi=.8)
for t,k in((.42,.3),(.6,.55),(.78,.34),(.86,.7),(.52,.78)):x,y=ST.p(t,k);g_+=sf(x,y,17,11,SAN,.6,0)+brush([(x-13,y+2),(x,y-7),(x+13,y+1)],6,.3,.3)+brush([(x-9,y+5),(x,y+9),(x+10,y+4)],4,.3,.3)
SP=''   # spine
for t,k,l in((.36,-1,34),(.5,1,38),(.64,-1,40)):
    x,y=ST.p(t,.04 if k<0 else .96);u,v=ST.p(t+.10,.04 if k<0 else .96);q=[(x,y),(x+k*l*.55,y-2),(x+k*l*1.15,y-l*.55),(x+k*l*.5,y+15),(u,v)];SP+=nero(cr(q[:3],False)+cr(q[2:],False),14)+shape(q[:2]+[(x+k*l*1.05,y-l*.48)]+q[3:],'#8a7a58')+brush([(x,y+2),(x+k*l*.5,y+2),(x+k*l*.95,y-l*.42)],5,.1,.6,'#e8d9a4')
A_=[p for p in ST.A if p[1]<948];B_=[p for p in ST.B if p[1]<948];PI=A_+[(A_[-1][0]+(B_[-1][0]-A_[-1][0])*k/8,948+32*math.sin(k/8*3.1416)) for k in range(1,8)]+B_[::-1];g_+=''.join(brush([(x,982-(x-600)**2*.0085),(x+R_,962-(x-600)**2*.0085)],6,.05,.8) for x,R_ in((552,2),(566,-3),(580,2),(596,-2),(612,3),(628,-2),(644,2)))+sf(600,984,58,13,'#5a2468',.8,0)
gambo=SP+nero(PI,15)+clip(PI,g_)
# ═══ OCCHI SUGLI STAMI ═══
def globo(x,y,r,ir,lx,ly,c=('#e6e070','#7f9130'),pal='#8c4258',ch=.0,rot=0,seme=1):   # ch: quanto la palpebra e' abbassata
    R=random.Random(seme);Q=cerchio(x,y,r,r*.97);s=nero(Q,15);b=''
    for i in range(7,0,-1):k=i/7;b+=f'<circle cx="{x-r*.30*(1-k):.1f}" cy="{y-r*.32*(1-k):.1f}" r="{r*k*1.04:.1f}" fill="{mix("#fbf3d4","#8d6a72",k**2.6)}"/>'
    for i in range(11):
        a=R.uniform(0,6.283);p=[(x+math.cos(a)*r,y+math.sin(a)*r),(x+math.cos(a+.18)*r*.78,y+math.sin(a+.18)*r*.78),(x+math.cos(a-.05)*r*R.uniform(.45,.62),y+math.sin(a-.05)*r*R.uniform(.45,.62))];b+=brush(p,max(2.6,r*.09),.02,.9,'#a3232a',.9)+brush([p[1],(p[1][0]+R.uniform(-.2,.2)*r,p[1][1]+R.uniform(-.2,.2)*r)],max(2,r*.05),.05,.9,'#a3232a',.8)
    X,Y=x+lx,y+ly;b+=f'<circle cx="{X}" cy="{Y}" r="{ir+max(3,ir*.22):.1f}" fill="{INK}"/><circle cx="{X}" cy="{Y}" r="{ir}" fill="{c[1]}"/>'
    for i in range(20):a=i/20*6.283+R.uniform(-.1,.1);b+=brush([(X+math.cos(a)*ir*.96,Y+math.sin(a)*ir*.96),(X+math.cos(a)*ir*.5,Y+math.sin(a)*ir*.5)],ir*.17,.05,.8,c[0] if i%3 else INK,.9)
    b+=f'<ellipse cx="{X}" cy="{Y}" rx="{ir*.30:.1f}" ry="{ir*.52:.1f}" fill="#07040a"/><circle cx="{X-ir*.4:.1f}" cy="{Y-ir*.45:.1f}" r="{ir*.22:.1f}" fill="#fffceb"/>'
    b+=hatch(cerchio(x,y,r*.99,None,10,-20,95),cerchio(x,y,r*.74,None,10,-14,90),max(7,int(r/3)),max(3,r*.1),.05,lo=.4,hi=1)
    if ch:
        t=math.radians(rot);f=lambda u,v:(x+(u*math.cos(t)-v*math.sin(t))*r,y+(u*math.sin(t)+v*math.cos(t))*r);z=-1+2*ch;L=[f(-1.06,z*.6-.05),f(-.5,z+.14),f(0,z+.2),f(.5,z+.13),f(1.06,z*.6-.05)];q=cr(L)+[f(1.2,-1.3),f(-1.2,-1.3)];b+=f'<path d="{path(q)}" fill="{pal}"/>'+brush([f(-.7,-.62+.3*z),f(-.1,-.86+.3*z),f(.4,-.76+.3*z)],r*.18,.3,.4,mix(pal,'#f4c8b4',.6),.9)+hatch(L,[f(-.9,z-.3),f(-.45,z-.3),f(0,z-.24),f(.45,z-.32),f(.9,z-.4)],max(7,int(r/3)),max(3,r*.09),.05,lo=.4,hi=1)+brush(L,max(7,r*.24),.05,.05)
    return s+clip(Q,b)
def stelo(P,W,seme):
    T=Tubo(P,W);n=int(math.dist(P[0],P[-1])/9);s=nero(T.giro(),15)+clip(T.giro(),T.pelle(lambda t:tra(('#d9dcaa','#8a9a70','#2a3436'),('#d99a90','#8c3a50','#2c1028'),t*1.5),40,6)+riga(T.r(.34,.05,.95,10,.03),W[1]*.2,.2,.3,'#f3e6c0',-2,-3)+hatch(T.r(.98,.02,1),T.r(.45,.04,1),n+6,W[1]*.17,.05,lo=.4,hi=1)+hatch(T.r(.02,.1,.95),T.r(.3,.12,.95),n,W[1]*.13,-.05,lo=.4,hi=1));return s
STAMI=[  # curva, spessori, raggio dell'occhio, iride, sguardo, palpebra
 ([(520,276),(486,206),(428,166),(384,170)],(40,26,20,19),35,16,(-6,7),.0,0),
 ([(552,262),(536,180),(500,112),(496,86)],(38,25,19,18),31,14,(6,6),.34,-8),
 ([(604,258),(612,170),(596,104),(604,62)],(40,26,20,19),38,17,(-3,8),.0,0),
 ([(654,262),(680,186),(716,132),(726,108)],(38,25,19,18),30,13,(-7,5),.0,0),
 ([(690,282),(738,226),(796,196),(836,206)],(40,26,20,19),36,16,(5,6),.40,10),
 ([(716,318),(776,300),(836,300),(864,330)],(32,21,16,15),24,11,(3,5),.0,0),
 ([(488,314),(430,290),(372,288),(340,312)],(32,21,16,15),25,11,(-4,-3),.3,-14)]
if FASE<4:   # appena nati: corti, con le palpebre ancora pesanti
    q=.58 if FASE==2 else .68;Z=(1,3) if FASE==2 else (0,1,2,3,4);CH={0:.52,1:.60,2:.30,3:.62 if FASE==2 else .48,4:.60}
    STAMI=[([(P[0][0]+(x-P[0][0])*q,P[0][1]+(y-P[0][1])*q) for x,y in P],W,r*(.80 if FASE==2 else .86),ir*.84,lo_,CH[i],ro) for i,(P,W,r,ir,lo_,ch,ro) in enumerate(STAMI) if i in Z]
stami=''
for i,(P,W,r,ir,(lx,ly),ch,ro) in sorted(enumerate(STAMI),key=lambda k:(k[0] in(0,2,4))):stami+=stelo(P,W,i)+globo(P[-1][0],P[-1][1],r,ir,lx,ly,ch=ch,rot=ro,seme=90+i)
# ═══ TESTA: pelle tirata sul cranio ═══
VISO=[(600,226),(674,236),(736,280),(764,346),(758,404),(772,446),(760,500),(728,548),(716,604),(686,664),(640,704),(594,712),(548,698),(508,654),(484,598),(474,546),(440,500),(428,446),(442,404),(436,346),(464,280),(526,236)]
VQ=cr(VISO,True);F=[]
def pelle():
    r='';na,nr=80,16
    for i in range(na):
        for j in range(nr):
            a,b=j/nr,min(1,(j+1.3)/nr);p=lambda t,k:(600+(at(VQ,t%1)[0]-600)*k,462+(at(VQ,t%1)[1]-462)*k);t0,t1=i/na,(i+1.35)/na;c=p((i+.5)/na,(a+b)/2);x=(c[0]-600)/172;y=(c[1]-462)/246;m=math.hypot(x,y);k=min(.98,m)*.94/(m or 1);x*=k;y*=k
            l=.48+.54*(x*LUC[0]+y*LUC[1]+math.sqrt(max(0,1-x*x-y*y))*LUC[2])-.03+random.gauss(0,.013);r+=f'<path d="{path([p(t0,a),p(t1,a),p(t1,b),p(t0,b)])}" fill="{tinta(PE,max(0,min(1,l)))}"/>'
    return r
F.append(pelle())
F.append(sf(496,556,24,54,'#2c4048',.75,1)+sf(724,556,24,58,'#1f2e3a',.9,1)+sf(470,480,24,20,'#eef3cf',.8,1)+sf(742,470,16,18,'#c9d6b0',.55,1)+sf(560,280,80,30,'#f0f4d2',.6,1)+sf(700,300,50,40,'#5a6e70',.6,1)+sf(600,676,60,22,'#d6dfb4',.55,1)+sf(610,530,60,30,'#7a4a62',.35,1)+sf(516,356,70,24,'#5c4a6a',.5,1)+sf(690,348,66,26,'#40344e',.6,1)+sf(452,330,26,50,'#7f5f7c',.45,1))
for P,w in(([(470,300),(492,330),(484,362)],6),([(492,330),(514,340)],4),([(742,300),(724,334),(738,372)],6),([(724,334),(706,344)],4),([(626,240),(636,274),(622,300),(630,322)],6),([(636,274),(658,290)],4),([(556,244),(548,276),(562,304)],5),([(548,276),(530,290)],3.6),([(452,470),(472,506),(466,540)],5),([(752,486),(734,520),(740,548)],5),([(560,696),(566,674),(556,660)],4),([(640,698),(636,676),(650,662)],4)):F.append(brush([(x+2,y+3) for x,y in P],w,.1,.8,'#2a2440',.5)+brush(P,w,.05,.85,'#6b4a78',.85))   # vene livide
# fronte aggrottata
for P,w in(([(486,322),(536,306),(590,322),(622,318),(676,298),(722,310)],11),([(510,286),(560,274),(604,286),(650,272),(700,280)],9),([(548,254),(600,262),(650,252)],7)):F.append(riga(P,w,.3,.35,'#f4f6d8',-2,6))
for P,w in(([(592,392),(584,364),(570,346)],13),([(622,390),(628,362),(644,342)],13),([(607,384),(607,362),(603,346)],8)):F.append(riga(P,w,.1,.7,'#eef2cc',-6,0))
# guance scavate: tratteggio fitto sotto lo zigomo
F.append(brush([(452,506),(486,528),(502,566),(506,612)],15,.25,.6)+brush([(446,496),(482,516),(506,552)],6,.3,.5,'#f2f5d2',.8)+hatch([(470,524),(492,552),(500,600),(514,650)],[(510,530),(518,566),(516,604),(528,646)],11,7.5,.1,lo=.5,hi=1)
 +brush([(758,508),(722,532),(708,568),(706,612)],17,.25,.6)+brush([(756,496),(720,518),(700,548)],6,.3,.5,'#dfe8bc',.7)+hatch([(758,500),(728,556),(716,610),(686,664)],[(716,524),(702,566),(698,612),(664,656)],14,8.5,-.1,lo=.55,hi=1))
F.append(hatch([(764,330),(758,404),(770,446),(758,494)],[(716,338),(722,404),(734,446),(716,486)],22,7,.05,lo=.4,hi=1)+hatch([(440,340),(442,404),(430,446),(442,496)],[(462,340),(462,404),(456,446),(466,486)],14,5.5,-.05,lo=.4,hi=.9)+hatch([(560,702),(600,712),(642,702)],[(566,680),(602,688),(638,680)],13,6,.04,lo=.4,hi=1))
# naso: ossuto, la punta e' quasi andata
F.append(sf(626,500,20,54,'#3a4250',.8,1)+sf(596,506,12,40,'#f3f6d6',.85,1)+brush([(588,398),(580,440),(576,480),(562,512),(560,530),(572,540)],13,.4,.2)+brush([(630,396),(636,438),(640,482),(656,512),(658,530),(644,540)],14,.4,.2)+shape([(576,530),(584,514),(598,520),(604,538),(594,548),(580,544)],'#0b0610')+shape([(616,538),(622,520),(638,514),(646,530),(638,544),(624,548)],'#0b0610')+brush([(600,518),(608,546),(616,520)],8,.3,.3)+hatch([(632,410),(638,450),(642,492)],[(612,414),(616,452),(618,492)],14,7,.04,lo=.5,hi=1))
# occhi dietro le lenti
EA,EB=(518,430,80),(692,420,76)
oa=f'<circle cx="518" cy="430" r="84" fill="#6f8f78"/>'+sf(500,376,44,16,'#c9dcae',.9,0)+sf(560,470,40,30,'#33464c',.9,1)+sf(518,488,50,14,'#4a3a58',.8,0)+hatch(cerchio(518,430,82,None,20,-40,130),cerchio(518,430,66,None,20,-36,126),24,6,.05,lo=.4,hi=1)
oa+=globo(518,431,57,25,6,3,('#f4faf0','#a9c8c0'),ch=0,seme=5)+f'<circle cx="524" cy="434" r="21" fill="#eef7ec" opacity=".45" filter="url(#b0)"/><circle cx="524" cy="434" r="6" fill="#0a060c"/>'
oa+=brush(cerchio(518,431,59,None,20,196,346),17,.2,.2)+brush(cerchio(518,431,59,None,20,20,164),11,.25,.25)+brush([(452,408),(474,374),(518,360),(562,374),(586,406)],8,.3,.3)+brush([(462,474),(490,500),(524,506),(562,494)],7,.3,.4)
ob=sf(692,424,78,72,'#1c1226',1,1)
for r,c in((60,'#4a2440'),(52,'#2a1028'),(42,'#120816'),(32,'#050308')):q=[(692+math.cos(k/11*6.283)*r*random.uniform(.93,1.08),424+math.sin(k/11*6.283)*r*.9*random.uniform(.93,1.08)) for k in range(11)];ob+=shape(q,c)
ob+=hatch(cerchio(692,424,62,56,24),cerchio(692,424,34,30,24),44,7,.12,lo=.5,hi=1,b=.7)+brush([(632,408),(660,372),(700,362),(738,378),(752,404)],18,.2,.2)+brush([(634,440),(662,480),(700,490),(738,470),(750,440)],15,.2,.2)
if FASE==4:ob+=sf(684,432,20,18,'#9fc83a',.75,0)+f'<circle cx="684" cy="432" r="11" fill="{INK}"/><circle cx="684" cy="432" r="7.5" fill="#eaff8a"/>'
def nudo(x,y,r,ch,seme):   # occhio senza lenti: orbita livida, borsa sotto, palpebra gonfia
    g=sf(x,y+4,r*1.42,r*1.22,'#3a3150',.80,1)+sf(x,y-r*1.15,r*.9,r*.3,'#dfe8bc',.6,1)
    g+=hatch(cerchio(x,y,r*1.40,r*1.24,24,20,160),cerchio(x,y,r*1.10,r*1.05,24,20,160),20,6,.05,lo=.4,hi=1)+hatch(cerchio(x,y,r*1.36,r*1.26,24,200,340),cerchio(x,y,r*1.10,r*1.08,24,200,340),16,5.5,.05,lo=.4,hi=.9)
    g+=globo(x,y,r,r*.44,r*.10,r*.05,('#f4faf0','#a9c8c0'),pal='#98a28e',ch=ch,rot=-4 if x<600 else 5,seme=seme)
    if ch>.5:
        for d,w in((.50,6),(.76,4.5)):g+=riga([(x-r*.78,y+r*(d-.62)),(x-r*.3,y+r*(d-.36)),(x+r*.3,y+r*(d-.36)),(x+r*.78,y+r*(d-.62))],w,.35,.4,'#eef2cc',0,-4)
        g+=''.join(brush([(x+r*a,y-r*.86),(x+r*(a*1.15+.05),y-r*.55),(x+r*(a*1.1-.04),y-r*.2)],3.6,.05,.85,'#6b4a78',.8) for a in(-.4,.02,.45))
        for i in range(8):a=math.radians(28+i*17.5);u=(x+math.cos(a)*r*.93,y+math.sin(a)*r*.80);g+=brush([u,(u[0]+math.cos(a)*r*.2,u[1]+r*.20),(u[0]+math.cos(a)*r*.36,u[1]+r*.30)],r*.13,.05,.8)
    else:g+=f'<circle cx="{x+r*.10}" cy="{y+r*.05}" r="{r*.36}" fill="#eef7ec" opacity=".5" filter="url(#b0)"/><circle cx="{x+r*.10}" cy="{y+r*.05}" r="{r*.11}" fill="#0a060c"/>'
    return g+riga([(x-r*1.28,y-r*.30),(x-r*.7,y-r*1.12),(x,y-r*1.32),(x+r*.75,y-r*1.10),(x+r*1.24,y-r*.32)],10,.3,.3,'#eef2cc',-1,-6)+riga([(x-r*1.05,y+r*.80),(x-r*.3,y+r*1.34),(x+r*.45,y+r*1.32),(x+r*1.1,y+r*.74)],9,.3,.4,'#dfe8bc',0,6)
if FASE>2:F.append(clip(cerchio(*EA[:2],EA[2]),oa)+clip(cerchio(*EB[:2],EB[2]),ob))
else:F.append(nudo(518,436,58,.86 if FASE==2 else 0,5)+nudo(690,430,54,.86 if FASE==2 else .3,6))
def lente(x,y,r,k):
    s=f'<circle cx="{x}" cy="{y}" r="{r}" fill="#a9d6b4" opacity=".15"/>'
    for q,op in((.90,.5),(.80,.34)):s+=brush(cerchio(x,y,r*q,None,16,168,278),5,.3,.4,'#f2fbe0',op)+brush(cerchio(x,y,r*q,None,16,0,96),5,.3,.4,'#0f0a16',op+.15)
    if k==0:s+=clip(cerchio(x,y,r*.93),brush([(x-r*.72,y+r*.1),(x-r*.2,y-r*.72)],15,.1,.1,'#fdfff0',.55)+brush([(x-r*.55,y+r*.34),(x+r*.06,y-r*.62)],6,.1,.1,'#fdfff0',.45))
    else:   # vetro rotto: una scheggia manca
        S=[(x+.30*r,y-.30*r),(x+.98*r,y-.44*r),(x+.98*r,y+.12*r),(x+.46*r,y+.02*r)];s=clip(cerchio(x,y,r),s);C_=(x+.30*r,y-.30*r);w=''
        for a,l in((200,1.35),(236,.95),(262,.75),(150,1.2),(112,1.35),(172,.6),(300,.8)):
            a=math.radians(a);p=[C_];
            for i in(1,2,3):p.append((C_[0]+math.cos(a)*r*l*i/3+random.uniform(-5,5),C_[1]+math.sin(a)*r*l*i/3+random.uniform(-5,5)))
            w+=brush([(a_-2.5,b_-2.5) for a_,b_ in p],4,.05,.5,'#f6ffe6',.85)+brush(p,4.5,.05,.6)
        for q in(.34,.62):
            p=[(C_[0]+math.cos(math.radians(a))*r*q*random.uniform(.9,1.1),C_[1]+math.sin(math.radians(a))*r*q*random.uniform(.9,1.1)) for a in(112,150,172,200,236,262)];w+=''.join(brush([m,n],3.6,.1,.1) for m,n in zip(p,p[1:]) if random.random()<.8)
        s+=clip(cerchio(x,y,r*.96),w+f'<path d="{path(S)}" fill="#0a0610" opacity=".55"/>'+brush(S[:2],6,.05,.1,'#f6ffe6',.9)+brush([S[0],S[3],S[2]],6,.05,.1,'#f6ffe6',.8)+brush([(a_+2,b_+3) for a_,b_ in S[:2]],4,.05,.1))
    M=('#e2b765','#8d5a2c','#3a1c1c');s+=brush(cerchio(x,y,r+4),27,closed=True)+brush(cerchio(x,y,r+4),14,c=M[1],closed=True)+brush(cerchio(x-1,y-2,r+5,None,18,176,300),6,.2,.3,M[0],.95)+brush(cerchio(x+1,y+1,r+4,None,18,-10,110),7,.2,.3,M[2],.8)
    for a in(12,64,118,196,338):X,Y=x+math.cos(math.radians(a))*(r+4),y+math.sin(math.radians(a))*(r+4);s+=f'<circle cx="{X:.0f}" cy="{Y:.0f}" r="6.5" fill="{INK}"/><circle cx="{X-1:.0f}" cy="{Y-1:.0f}" r="3.4" fill="#f3d48c"/>'
    return s
lac=''   # lacrime nere: scendono da sotto le lenti
for P,w in(([(668,498),(664,522),(672,546),(668,566)],20),([(700,502),(704,528),(698,548)],14),([(540,510),(544,528),(540,544)],14),([(506,512),(502,540),(508,566),(504,590)],17)):
    e=P[-1];g=w*.62;lac+=sf(e[0]+3,e[1]-20,w*.9,34,'#1c2a34',.5,0)+brush(P,w,.06,.05,mn=.6)+f'<ellipse cx="{e[0]}" cy="{e[1]+3}" rx="{g:.0f}" ry="{g*1.35:.0f}" fill="{INK}"/>'+brush([(x-w*.16,y) for x,y in P[1:]],w*.24,.2,.3,'#b79ad0',.95)+f'<circle cx="{e[0]-w*.2:.1f}" cy="{e[1]:.0f}" r="{w*.17:.1f}" fill="#f4ecff"/>'
M=('#e2b765','#8d5a2c','#3a1c1c')
ponte=brush([(590,412),(604,394),(622,406)],26,.02,.02,mn=.9)+brush([(590,412),(604,394),(622,406)],13,.02,.02,M[1],mn=.9)+brush([(592,406),(604,391),(618,400)],5,.2,.2,M[0])
for k in range(5):x=594+k*6;ponte+=brush([(x-3,388+abs(k-2)*4),(x+1,402+abs(k-2)*3),(x+4,418+abs(k-2)*2)],7,.1,.1)+brush([(x-4,389+abs(k-2)*4),(x,402+abs(k-2)*3),(x+3,416+abs(k-2)*2)],3.4,.1,.1,'#d8c8a0')   # spago che tiene insieme il ponte
asta=brush([(438,420),(424,414),(404,416)],24,.02,.02,mn=.9)+brush([(438,420),(424,414),(404,416)],11,.02,.02,M[1],mn=.9)+brush([(772,408),(788,402),(806,404)],24,.02,.02,mn=.9)+brush([(772,408),(788,402),(806,404)],11,.02,.02,M[1],mn=.9)
# ═══ BOCCA: labbra ritirate, denti ad ago ═══
SU=[(508,598),(536,574),(572,570),(604,580),(640,568),(676,570),(704,592)];GI=[(704,592),(694,634),(652,660),(606,668),(560,662),(522,640),(508,598)]
BQ=cr(SU)+cr(GI);b=f'<path d="{path(BQ)}" fill="#12060e"/>'+brush([(514,596),(540,588),(574,586),(604,596),(640,586),(674,586),(698,594)],30,.1,.1,'#7c2036')+brush([(518,588),(544,578),(576,576),(604,586),(640,576),(672,578)],9,.2,.2,'#cf6a6a',.9)+brush([(522,632),(560,652),(606,658),(652,650),(690,626)],24,.1,.1,'#631a30')
def dente(x,y,l,w,st,gi):   # gi=1 verso il basso
    P=[(x-w/2,y),(x-w*.42+st*.3,y+gi*l*.5),(x+st,y+gi*l),(x+w*.40+st*.4,y+gi*l*.5),(x+w/2,y)];s=nero(P,8)+f'<path d="{path(P)}" fill="#d9cb94"/>'+f'<path d="{path([(x+w*.05,y),(x+st*.6+w*.1,y+gi*l*.55),(x+st,y+gi*l),(x+w*.40+st*.4,y+gi*l*.5),(x+w/2,y)])}" fill="#8d7650" opacity=".85"/>'+brush([(x-w*.22,y+gi*l*.12),(x-w*.12+st*.4,y+gi*l*.5),(x+st*.85,y+gi*l*.84)],w*.2,.1,.6,'#fff8d8')
    return s+brush([(x-w*.55,y-gi*2),(x,y+gi*w*.42),(x+w*.55,y-gi*2)],6,.2,.2,'#5a1428')
RD=random.Random(8)
for x,l in((534,30),(558,44),(582,30),(606,48),(630,34),(654,46),(678,32)):y=at(cr(GI),max(0,min(1,(704-x)/196*.80+.08)))[1]-8;b+=dente(x,y,l,15,RD.uniform(-6,6),-1)
for x,l in((522,26),(541,52),(562,38),(583,66),(604,40),(625,70),(646,42),(667,56),(687,30)):y=at(cr(SU),(x-508)/196)[1]+10;b+=dente(x,y,l,18,RD.uniform(-7,7),1)
for x0,y0,x1,y1 in((549,612,544,650),(630,622,634,656),(672,606,676,640)):b+=brush([(x0,y0),((x0+x1)/2+4,(y0+y1)/2),(x1,y1)],4,.02,.02,'#d6ecc0',.75,mn=.35)   # fili di bava
bocca=clip(BQ,b)+brush(SU,17,.12,.12)+brush(GI,15,.12,.12)+brush([(506,588),(538,560),(574,556),(604,566),(640,554),(680,556),(708,582)],6,.25,.3,'#eef2cc',.8)
for P,w in(([(510,598),(494,596),(480,582)],13),([(704,592),(720,586),(730,570)],13),([(498,570),(488,606),(500,640)],9),([(718,564),(726,604),(712,640)],9)):bocca+=brush(P,w,.1,.7)
bocca+=hatch([(530,566),(570,562),(604,572),(642,560),(684,564)],[(534,548),(572,544),(604,554),(642,542),(678,548)],17,5.5,.04,lo=.4,hi=1)+hatch([(534,658),(570,674),(606,680),(650,672),(686,646)],[(540,674),(574,690),(606,696),(644,688),(674,668)],17,5.5,.04,lo=.4,hi=1)
FILO=('#7d9440','#d6e58a')
def filo(P,w=10):return brush(P,w,.05,.12,mn=.6)+brush(P,w*.50,.05,.12,FILO[0],mn=.6)+brush([(x-w*.12,y-1) for x,y in P],w*.18,.1,.2,FILO[1],.9)
def buchino(x,y,su):return sf(x,y,13,9,SAN,.6,0)+f'<ellipse cx="{x:.0f}" cy="{y:.0f}" rx="6.5" ry="5" fill="{INK}"/>'+''.join(brush([(x+d*.5,y+su*3),(x+d,y+su*11)],4,.05,.8) for d in(-8,0,8))
RF=random.Random(4)
if FASE==2:   # bocca chiusa e cucita con un filo d'alga
    ML=[(504,604),(540,618),(574,611),(606,621),(642,610),(676,615),(708,596)];LS=[(508,602),(536,588),(572,582),(604,592),(640,580),(676,584),(704,597)];LI=[(704,600),(682,634),(642,648),(606,653),(566,648),(530,634),(508,606)];LQ=cr(LS)+cr(LI)
    bocca=nero(LQ,12)+clip(LQ,f'<path d="{path(LQ)}" fill="#8a5f74"/>'+brush([(522,600),(556,594),(604,601),(650,592),(690,597)],11,.2,.2,'#c79aa4',.9)+brush([(540,632),(580,636),(626,637),(662,630)],12,.25,.3,'#d5a9ae',.95)+hatch(ML,[(512,632),(540,644),(574,644),(606,648),(640,642),(674,640),(700,622)],26,5.5,.03,lo=.4,hi=.9)+hatch(ML,[(x,y-26) for x,y in ML],22,5,.03,lo=.4,hi=.9))+brush(ML,14,.15,.15)
    for P,w in(([(508,602),(494,594),(482,576)],12),([(704,596),(720,586),(730,566)],12),([(498,572),(490,606),(500,640)],8),([(718,566),(726,604),(712,640)],8)):bocca+=brush(P,w,.1,.7)
    for k in range(8):
        x=526+k*23+RF.uniform(-4,4);a,b=x+RF.uniform(-9,3),x+RF.uniform(-2,10);y0,y1=at(cr(LS),(a-508)/196)[1]-12,at(cr(LI),(704-b)/196)[1]+11;bocca+=buchino(a,y0,-1)+buchino(b,y1,1)+filo([(a,y0),((a+b)/2+3,(y0+y1)/2),(b,y1)],11)
    bocca+=filo([(708,626),(726,652),(716,690),(730,724)],9)+filo([(708,626),(738,640),(752,668)],7)+f'<circle cx="709" cy="625" r="10" fill="{INK}"/><circle cx="708" cy="624" r="5.5" fill="{FILO[0]}"/>'   # nodo
if FASE==3:   # i punti sono saltati: restano i fili appesi
    for x,l,d in((524,62,-10),(560,34,8),(596,84,-8),(637,40,10),(678,70,12)):y=at(cr(SU),(x-508)/196)[1]-16;bocca+=buchino(x,y,-1)+filo([(x,y),(x+d*.8,y+l*.35),(x-d*.4,y+l*.7),(x+d,y+l)],9)
    for x,l,d in((548,30,-9),(620,44,8),(668,26,10)):y=at(cr(GI),(704-x)/196)[1]+16;bocca+=buchino(x,y,1)+filo([(x,y),(x+d*.7,y+l*.4),(x+d*.3,y+l)],8.5)
COLA=[(566,664),(560,700),(566,738),(562,764)];cola=brush(COLA,15,.05,.05,mn=.5)+f'<ellipse cx="562" cy="768" rx="11" ry="15" fill="{INK}"/>'+brush([(x-2,y) for x,y in COLA],6,.05,.05,'#9fb85a',mn=.5)+'<ellipse cx="561" cy="767" rx="6" ry="9" fill="#9fb85a"/><circle cx="558" cy="763" r="2.6" fill="#f6ffd0"/>'
testa=nero(VQ,26)+clip(VQ,''.join(F))+brush(VISO[2:12],17,.3,.3)+(lac+asta+lente(*EA,0)+lente(*EB,1 if FASE==4 else 0)+ponte if FASE>2 else '')+bocca
# ═══ COLLETTO: petali davanti, sotto il mento ═══
coll=''.join(petalo(P,W,z,12,0,bu,st_) for P,W,z,bu,st_ in(([(556,668),(500,712),(448,762),(418,818),(424,866)],62,64,[(.62,-.2,11)],()),([(648,672),(704,712),(754,764),(782,822),(774,868)],62,62,(),[(.58,.5,-1)]),([(600,680),(592,740),(596,800),(612,856),(640,892)],66,63,(),())))
if FASE==2:coll=''.join(petalo(P,W,z,12,0,(),st_,l_) for P,W,z,st_,l_ in(([(596,905),(486,872),(412,786),(420,672)],60,64,(),-1),([(604,905),(716,872),(790,786),(780,668)],60,62,(),1),([(598,908),(524,868),(492,800),(520,722)],56,65,[(.6,.4,-1)],-1),([(602,908),(680,868),(708,800),(684,718)],56,66,(),1),([(600,912),(592,862),(606,806),(598,744)],58,63,(),1)))   # la coppa: petali davanti ancora in su
# ═══ COPERTONE ═══
TX,TY=600,946;RX,RY=404,112;IX,IY=292,64;AL=128
el=lambda rx,ry,a,b,n=30,dy=0:[(TX+math.cos(math.radians(a+(b-a)*i/n))*rx,TY+dy+math.sin(math.radians(a+(b-a)*i/n))*ry) for i in range(n+1)]
SI=[(TX-RX,TY-6),(TX-RX-13,TY+48),(TX-RX+6,TY+100)]+el(RX-22,RY-8,166,14,16,AL)+[(TX+RX-6,TY+100),(TX+RX+13,TY+48),(TX+RX,TY-6)]
FR=cr(SI,False,8)+el(RX,RY,0,180,30);TUT=cr(SI,False,8)+el(RX,RY,0,-180,30)
GO=('#8f8aa2','#4d495f','#17131f')
def fianco(t,q):   # t 0..1 da sinistra a destra lungo il davanti, q 0 spalla .. 1 terra
    a=math.radians(180-180*t);r=1+.034*math.sin(q*3.14);return (TX+math.cos(a)*(RX*r-20*q*q),TY+math.sin(a)*(RY-6*q)+AL*q)
f=''
for i in range(90):
    for j in range(12):
        t,q=(i+.5)/90,(j+.5)/12;a=math.radians(180-180*t);nx=math.cos(a);l=.50+.50*(nx*-.55+math.sin(a)*.18)-.42*(q-.22)**2*2.2-.10*q+random.gauss(0,.012);f+=f'<path d="{path([fianco(i/90,j/12),fianco((i+1.4)/90,j/12),fianco((i+1.4)/90,(j+1.3)/12),fianco(i/90,(j+1.3)/12)])}" fill="{tinta(GO,max(0,min(1,l)))}"/>'
for i in range(31):   # tasselli del battistrada: incisi a pennello, col filo di luce
    t=(i+.5)/31;d=.018
    for q0,q1,s in((.17,.44,1),(.58,.86,-1)):P=[fianco(t+s*d*(k/3-.5)*1.6,q0+(q1-q0)*k/3) for k in range(4)];w=17*(.35+.65*math.sin(t*3.1416));f+=brush(P,w,.06,.2)+brush([(x+w*.55,y+1) for x,y in P],w*.28,.1,.3,'#aaa6bc',.7 if t<.6 else .35)
for q,w in((.09,9),(.49,14),(.535,8),(.93,10)):P=[fianco(t/24,q+.006*math.sin(t*1.9)) for t in range(25)];f+=brush(P,w,.05,.05)+brush([(x,y+w*.7) for x,y in P[2:17]],4,.2,.4,'#a39fb6',.6)
f+=hatch([fianco(1-.01*k,k/9) for k in range(10)],[fianco(.86,k/9) for k in range(10)],26,9,.05,lo=.4,hi=1)+hatch([fianco(.8+.02*k,.98) for k in range(10)],[fianco(.8+.02*k,.66) for k in range(10)],18,8,0,lo=.4,hi=1)+hatch([fianco(.02*k,1) for k in range(41)],[fianco(.02*k,.86) for k in range(41)],46,7,0,lo=.3,hi=1)
# fianco di sopra: anello di gomma
AN=f'<path d="{path(el(RX,RY,0,360,50))}{path(el(IX,IY,360,0,50))}" fill-rule="evenodd" fill="{GO[1]}"/>'
s_=''
for i in range(96):
    for j in range(5):
        a0,a1=i*3.75,i*3.75+5.2;r=lambda k:(IX+(RX-IX)*k,IY+(RY-IY)*k);p=lambda a,k:(TX+math.cos(math.radians(a))*r(k)[0],TY+math.sin(math.radians(a))*r(k)[1]);k=(j+.5)/5;ca,sa=math.cos(math.radians(a0)),math.sin(math.radians(a0));l=.56-.22*ca*(k*2-1)-.30*sa*(k*2-1)*-1*(-1)+(.12 if k>.3 else -.1)+random.gauss(0,.012);s_+=f'<path d="{path([p(a0,j/5),p(a1,j/5),p(a1,(j+1.25)/5),p(a0,(j+1.25)/5)])}" fill="{tinta(GO,max(0,min(1,l)))}"/>'
an_=lambda k,a,b,n=20:[(TX+math.cos(math.radians(a+(b-a)*i/n))*(IX+(RX-IX)*k),TY+math.sin(math.radians(a+(b-a)*i/n))*(IY+(RY-IY)*k)) for i in range(n+1)]
for k,a,b,w in((.36,14,120,8),(.36,132,250,8),(.36,262,356,7),(.68,30,160,8),(.68,170,300,7)):s_+=riga(an_(k,a,b),w,.2,.2,'#b7b2c8',0,-6)
for a in range(0,360,7):s_+=brush([an_(.80,a,a+1,1)[0],an_(1.0,a+1.5,a+2,1)[0]],7,.05,.5)
sopra=clip(el(RX,RY,0,360,50),AN+s_)
# buco e acqua
AC=el(IX-8,IY-9,0,360,50,11);bu=nero(el(IX,IY,0,360,50),16)+clip(el(IX,IY,0,360,50),f'<rect x="250" y="850" width="700" height="200" fill="#1a1322"/>'+hatch(el(IX,IY,186,354),el(IX-8,IY-9,186,354,30,13),60,7,0,c='#4a4458')+f'<path d="{path(AC)}" fill="#481a5c"/>'+sf(460,950,110,20,'#8a3f86',.85,1)+sf(790,972,100,18,'#260c36',.8,1)+sf(610,1000,170,12,'#a04c84',.7,0)
 +''.join(brush([(600+math.cos(math.radians(a))*r,962+math.sin(math.radians(a))*r*.2) for a in range(a0,a1,8)],w,.3,.4,c,op) for r,a0,a1,w,c,op in((78,-10,200,7,INK,1),(84,20,170,4,'#d08aa8',.85),(116,10,150,6,INK,.9),(124,30,120,4,'#b0709a',.7),(166,160,260,6,INK,.8),(176,-40,60,6,INK,.8),(206,120,190,5,INK,.8),(214,130,170,3.5,'#b0709a',.6)))
 +''.join(f'<circle cx="{x}" cy="{y}" r="{r+3}" fill="{INK}"/><circle cx="{x}" cy="{y}" r="{r}" fill="#6a3a6c"/><circle cx="{x-r*.3:.1f}" cy="{y-r*.35:.1f}" r="{r*.32:.1f}" fill="#f6e6f6"/>' for x,y,r in((724,948,11),(748,958,7),(706,962,6),(812,960,9),(520,984,7)) if FASE>1 or x<700))+brush(el(IX,IY,0,360,50)[:-1],15,closed=True)
# melma che cola dal bordo
or_=lambda x,d=0:TY+IY*math.sqrt(max(0,1-((x-TX)/IX)**2))+d
ME_=[(628,or_(628,-8)),(650,or_(650,-20)),(684,or_(684,-15)),(712,or_(712,-24)),(746,or_(746,-18)),(776,or_(776,-22)),(800,or_(800,-6)),(806,1012),(800,1036),(804,1066),(798,1096),(788,1104),(779,1092),(780,1060),(768,1038),(752,1044),(747,1078),(744,1134),(732,1156),(718,1138),(715,1088),(704,1058),(688,1050),(676,1062),(672,1086),(662,1096),(653,1084),(652,1056),(640,1034),(626,1022)]
YM=(.24,.45,.62,.82,1)[FASE];ab=lambda P:[(x,y if y<1012 else 1012+(y-1012)*YM) for x,y in P];ME_=ab(ME_)   # la melma cola un po' di piu' a ogni fase
MQ=cr(ME_,True);ml=f'<path d="{path([(x+8,y+12) for x,y in MQ])}" fill="#0a0810" opacity=".6" filter="url(#b0)"/>'+nero(MQ,15)+shape(ME_,'#4f6a2c')+clip(MQ,sf(660,1016,60,16,'#a9c04e',.8,0)+sf(770,1040,50,30,'#26381f',.8,1)+brush([(x,or_(x,2)) for x in range(620,816,22)],15,.2,.2,'#b9d058',.95)+brush([(x,or_(x,-2)) for x in range(640,740,16)],6,.3,.4,'#f6ffc8',.95)+brush(ab([(722,1070),(722,1106),(724,1140)]),7,.2,.4,'#c9de6c',.95)+brush(ab([(790,1050),(790,1080),(792,1104)]),5,.2,.4,'#b9d058',.9)+brush(ab([(646,1062),(646,1084)]),5,.2,.4,'#c9de6c',.9)+hatch(ab([(740,1050),(742,1100),(736,1150)]),ab([(724,1056),(730,1100),(728,1148)]),9,4.5,.05)+dots(710,1024,80,12,16,2.5,5.5,'#22301a',.8))
# ═══ MANO D'OSSA: qualcuno sta provando a uscire ═══
def osso(a,b,w0,w1):   # falange: due teste e un collo sottile
    dx,dy=b[0]-a[0],b[1]-a[1];d=math.hypot(dx,dy) or 1;n=(-dy/d,dx/d);p=lambda t,k:(a[0]+dx*t+n[0]*k,a[1]+dy*t+n[1]*k);L=[p(-.10,w0*.3),p(.02,w0*.56),p(.2,w0*.40),p(.5,w0*.30),p(.8,w1*.38),p(.98,w1*.54),p(1.10,w1*.26)];R_=[p(1.10,-w1*.26),p(.98,-w1*.54),p(.8,-w1*.38),p(.5,-w0*.30),p(.2,-w0*.40),p(.02,-w0*.56),p(-.10,-w0*.3)];Q=cr(L+R_,True,8)
    return nero(Q,13)+clip(Q,f'<path d="{path(Q)}" fill="{OSSO[1]}"/>'+brush([(x-w0*.16,y-w0*.14) for x,y in(p(-.05,0),p(.5,0),p(1.05,0))],w0*.42,.1,.2,OSSO[0])+hatch([(x+w0*.55,y+w0*.25) for x,y in(p(0,0),p(.5,0),p(1,0))],[(x+w0*.05,y+w0*.05) for x,y in(p(0,0),p(.5,0),p(1,0))],7,4,.05,lo=.5,hi=1)+brush([p(.3,-2),p(.5,1),p(.62,-1)],3,.2,.6,OSSO[2],.8))
mano=''
DITA=[((348,968),(330,1000),(322,1040),(330,1074)),((386,966),(374,1006),(370,1056),(380,1096)),((424,970),(420,1014),(420,1066),(430,1104)),((462,980),(464,1020),(468,1062),(478,1094))]
for D in DITA:mano+=osso(D[0],D[1],27,26)
for D in DITA:mano+=osso(D[1],D[2],25,22)
for D in DITA:
    a,c=D[2],D[3];mano+=osso(a,c,21,13);e=(c[0]+(c[0]-a[0])*.34,c[1]+(c[1]-a[1])*.34);u=[(c[0]-7,c[1]+2),(e[0]-4,e[1]),(e[0]+3,e[1]+8),(c[0]+8,c[1]+2)];mano+=nero(u,9)+shape(u,'#5a4450')+brush([(c[0]-3,c[1]+3),(e[0]-1,e[1])],3,.1,.5,'#c9b0a8')
mano+=osso((498,968),(516,992),23,20)+osso((516,992),(546,1000),20,12)
# il dorso della mano esce dall'acqua, dietro il bordo
def sasso(x,y,rx,ry,g):q=[(x+math.cos(k/8*6.283+g)*rx*random.uniform(.85,1.12),y+math.sin(k/8*6.283+g)*ry*random.uniform(.85,1.12)) for k in range(8)];Q=cr(q,True,6);return nero(Q,11)+clip(Q,f'<path d="{path(Q)}" fill="{OSSO[1]}"/>'+sf(x-rx*.3,y-ry*.4,rx*.6,ry*.5,OSSO[0],1,0)+hatch([(x+rx,y-ry*.3),(x+rx*.5,y+ry)],[(x+rx*.4,y-ry*.3),(x,y+ry*.5)],5,4,.05))
dorso=brush([(376,930),(396,908),(430,901),(466,907),(486,928)],7,.3,.3)+brush([(386,928),(404,913),(430,908),(460,913),(476,926)],5,.3,.3,'#f0a8c4',.9)+''.join(osso(a,b,22,25) for a,b in(((404,938),(352,964)),((418,940),(388,962)),((432,940),(424,964)),((446,940),(460,974)),((456,936),(494,964))))+sasso(406,926,13,10,.2)+sasso(428,920,13,11,1)+sasso(450,922,13,10,2)+sasso(416,938,11,8,.6)+sasso(440,936,12,8,1.4)
gomma=nero(TUT,22)+clip(FR,f)+sopra+bu
bordi=brush(cr(SI,False,3)[::2],20,.03,.03,mn=.7)+brush(el(RX,RY,4,176)[::2],12,.2,.2)
onda=brush([(518,948),(544,980),(600,995),(656,980),(684,946)],6.5,.35,.35,'#f4b0c8',1)+brush([(502,958),(540,993),(600,1006),(662,992),(702,952)],6,.35,.35)
tutto=gomma+dorso+gambo+onda+bordi+ml+mano+dietro+stami+coll+testa+cola
if FASE<4:exec(open('ninfea_giovane.py').read())
F_='<filter id="{}" x="-60%" y="-60%" width="220%" height="220%"><feGaussianBlur stdDeviation="{}"/></filter>'
open('strati/ninfea'+('' if FASE==4 else f'-{FASE}')+'.svg','w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 1200" width="1200" height="1200"><defs>{F_.format("b0",4)}{F_.format("b1",9)}{F_.format("b2",6)}{F_.format("b3",34)}<filter id="al" x="-5%" y="-5%" width="110%" height="110%" color-interpolation-filters="sRGB"><feGaussianBlur in="SourceAlpha" stdDeviation="6" result="a"/><feComponentTransfer in="a" result="i"><feFuncA type="linear" slope="16" intercept="-2.6"/></feComponentTransfer><feFlood flood-color="{INK}"/><feComposite in2="i" operator="in" result="ne"/><feMerge><feMergeNode in="ne"/><feMergeNode in="SourceGraphic"/></feMerge></filter></defs><g transform="translate(26 18) scale(.955)" filter="url(#al)">{tutto}</g></svg>')
