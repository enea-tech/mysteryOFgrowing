# Spirale Golosa: felce carnosa arrotolata su se stessa, in mezzo la faccia di un adulto ingordo; sta in una vecchia pentola smaltata
from china import *
from china import occhio
from pezzi import *
import re
FASE=globals().get('FASE',4)   # 0 germoglio chiuso, 1 dorme a pancia vuota, 2 sente l'odore, 3 primo boccone, 4 matura (vedi golosa_fasi.py)
S0,TH,PF,GR,GF,MG=((1,.6,.1,1,1,1),(.64,.7,.12,.8,.72,.84),(.77,.78,.4,.5,.26,.93),(.9,.92,.8,.14,.1,1),(1,1,1,0,0,1))[FASE]   # grandezza, ciccia, pieghe, verde del corpo, verde del viso, viso scavato
random.seed(52)
mix=lambda a,b,k:'#'+''.join(f'{max(0,min(255,round(int(a[i:i+2],16)*(1-k)+int(b[i:i+2],16)*k))):02x}' for i in(1,3,5))
# tre toni per ogni zona: luce, colore, ombra. Il gambo nasce verde e diventa prugna e poi carne, come il rabarbaro
VE=('#c9c766','#7f8a3e','#36402a');PR=('#e29aa0','#9c4a68','#3f1c3e');CA=('#f2bda6','#c06a70','#57264a')
def tinta(P,d):   # d da 0 (ombra) a 1 (luce)
    return mix(P[2],P[1],d/.5) if d<.5 else mix(P[1],P[0],(d-.5)/.5)
def tra(P,Q,k):return tuple(mix(a,b,max(0,min(1,k))) for a,b in zip(P,Q))
# da giovane la pelle e' ancora verde: ogni tinta scivola verso il verde della stessa luminosita'
SV=((.0,'#1c2418'),(.12,'#33422a'),(.32,'#657a38'),(.55,'#a3ae58'),(.78,'#dcd994'),(1.01,'#fbf7da'))
def verdino(h,k):
    L=(.3*int(h[1:3],16)+.59*int(h[3:5],16)+.11*int(h[5:7],16))/255
    if L<.075:return h
    for (a,p),(b,q) in zip(SV,SV[1:]):
        if a<=L<=b:return mix(h,mix(p,q,(L-a)/(b-a)),k)
verde=lambda t:re.sub('#[0-9a-f]{6}',lambda m:verdino(m[0],GR),t) if FASE<4 else t
if FASE<4:PR=tuple(verdino(h,GR) for h in PR);CA=tuple(verdino(h,GF) for h in CA)
LU=(-.5,-.62,.6)
def luce(nx,ny,nz):return max(0,min(1,.5+.56*(nx*LU[0]+ny*LU[1]+nz*LU[2])-.06))
# ── un tubo di pelle: due bordi appaiati (fuori, dentro). punto(t,s) ci cammina sopra, t lungo, s di traverso
class Tubo:
    def __init__(s,FU,DE,n=10):s.F=cr(FU,False,n);s.D=cr(DE,False,n);s.N=len(s.F);s.w=lambda t:t
    def p(s,t,k):t=s.w(t);a=at(s.F,max(0,min(1,t)));b=at(s.D,max(0,min(1,t)));return (a[0]+(b[0]-a[0])*k,a[1]+(b[1]-a[1])*k)
    def riga(s,k,a,b,n=9,o=0):return [s.p(a+(b-a)*i/(n-1),k+o*math.sin(i*1.4+k*20)) for i in range(n)]
    def pelle(s,pal,nt=120,ns=9,t0=0,t1=1,fus=lambda t:0,sfuma=0):
        r=''
        for i in range(nt):
            a,b=t0+(t1-t0)*i/nt,t0+(t1-t0)*(i+1.35)/nt
            for j in range(ns):
                c,d=j/ns,(j+1.2)/ns;A,B=s.p(a,0),s.p(a,1);l=math.hypot(A[0]-B[0],A[1]-B[1]) or 1;x=((c+d)/2-.5)*2;x=max(-1,min(1,x));z=fus(a);x=x*(1-z)+(x-1)/2*.85*z
                nx,ny=(A[0]-B[0])/l*-x,(A[1]-B[1])/l*-x;q=[s.p(a,c),s.p(b,c),s.p(b,min(1,d)),s.p(a,min(1,d))]
                r+=f'<path d="{path(q)}" fill="{tinta(pal(a),luce(nx,ny,math.sqrt(max(0,1-x*x)))+random.gauss(0,.018))}"'+(f' opacity="{max(0,min(1,a/sfuma))**1.5:.2f}"' if sfuma and a<sfuma else '')+'/>'
        return r
    def giro(s):return s.F+s.D[::-1]
# ── la spirale: un raggio che si stringe girando attorno alla faccia (angoli in gradi, antiorari da destra)
CX,CY=560,482
RG=cr([(-30,368),(0,378),(30,394),(60,388),(90,358),(120,328),(150,308),(180,296),(210,297),(240,308),(262,314),(285,308),(305,288),(330,250),(345,234),(360,224),(390,207),(420,206),(450,208),(480,203),(510,203),(540,212),(570,222),(600,238),(625,262),(645,286),(660,304)],False,10)
PIE=((22,13,9),(52,11,8),(80,12,8),(103,9,7),(126,10,7),(150,8,6),(174,7,6))   # pieghe: angolo, profondita', larghezza
if MG<1:RG=[(a,b*(1-(1-MG)*max(0,min(1,(a-318)/24))*max(0,min(1,(618-a)/60)))) for a,b in RG]   # viso stretto e lungo: il mento resta giu', guance e fronte rientrano
if FASE<4:PIE=tuple((a,b*PF,c_) for a,b,c_ in PIE)
def crudo(g):return next(a[1]+(b[1]-a[1])*(g-a[0])/(b[0]-a[0]+1e-9) for a,b in zip(RG,RG[1:]) if a[0]<=g<=b[0])
def raggio(g):
    for a,b in zip(RG,RG[1:]):
        if a[0]<=g<=b[0]:R=a[1]+(b[1]-a[1])*(g-a[0])/(b[0]-a[0]+1e-9);break
    else:R=RG[-1][1]
    if g<300:
        for q,p_,l in PIE:R-=p_*math.exp(-((g-q)/l)**2*2.2)
        R+=3*math.sin(g*.11)
        if FASE<4:R=crudo(g+360)+(R-crudo(g+360))*TH   # magra: il giro e' piu' sottile
    elif 372<g<560:
        for q,p_,l in PIE:R+=p_*.55*math.exp(-((g-360-q)/l)**2*2.2)
    return R
def po(g,k=1,r=None):r=raggio(g)*k if r is None else r;return (CX+math.cos(math.radians(g))*r,CY-math.sin(math.radians(g))*r)
ANG=list(range(0,301,5))
FU=[(822,985),(818,900),(830,826),(858,748),(896,656),(922,560)]+[po(g) for g in ANG]
DE=[(566,985),(574,900),(604,838),(666,768),po(324),po(342)]+[po(g+360) for g in ANG]
if FASE<4:
    for i,k in enumerate((.5,.5,.45,.25,0,0)):
        (a,b_),(c,d)=FU[i],DE[i];m=(c+(a-c)*k,d+(b_-d)*k);FU[i]=(m[0]+(a-m[0])*TH,m[1]+(b_-m[1])*TH);DE[i]=(m[0]+(c-m[0])*TH,m[1]+(d-m[1])*TH)
CO=Tubo(FU,DE);CO.w=lambda t:(t*26 if t*26<6 else 6+(t*26-6)*3)/66   # t scorre regolare anche se la spirale ha piu' punti
tg=lambda g:(5+ANG.index(0)+1+g/15)/26   # da angolo a posizione lungo il tubo
def pal(t):
    if t<.38:return tra(VE,PR,(t-.12)/.26)
    return tra(PR,CA,(t-.62)/.38)
ESTERNA=[(818,960),(818,900),(830,826),(858,748),(896,656),(922,570)]+[po(g) for g in range(0,301,5)]
INTERNA=[po(g) for g in range(285,541,5)]+[po(g,1,q) for g,q in((552,210),(566,206),(580,204),(594,206),(608,212))]   # si perde nella guancia: il mento e' gia' collo
GAMBO=[(568,960),(574,900),(604,838),(644,792),(668,768)]
if FASE<4:ESTERNA[:6]=[(FU[1][0],960)]+FU[1:6];GAMBO=[(DE[1][0]-4,960),DE[1],DE[2],((DE[2][0]+DE[3][0])/2+4,(DE[2][1]+DE[3][1])/2-6),DE[3]]
VISO=[po(g) for g in range(300,661,6)]
UN=nuovo();o=[]
CORPO=f'<clipPath id="c{UN}"><path d="{path(CO.giro())}"/><path d="{path(cr(VISO,True,4))}"/></clipPath>'
# ── riccioli: germogli della stessa felce, nati dalla schiena del corpo
def filo(x,y,g,A,w,verso,giri=1.3,curva=0,k=.17):
    P=[(x,y)];Wd=[w*1.75];n=12;g=math.radians(g)
    for i in range(n):
        t=(i+1)/n;g+=math.radians(curva)/n;P.append((P[-1][0]+math.cos(g)*A/n,P[-1][1]+math.sin(g)*A/n));Wd.append(w*(1+.75*max(0,1-t*2.1)**2))
    R0=w*1.12;c=(P[-1][0]-math.sin(g)*R0*verso,P[-1][1]+math.cos(g)*R0*verso);a0=math.atan2(P[-1][1]-c[1],P[-1][0]-c[0]);m=int(giri*22)
    for i in range(1,m+1):
        f=i/m*giri*6.283;R=R0*math.exp(-k*f);P.append((c[0]+math.cos(a0+f*verso)*R,c[1]+math.sin(a0+f*verso)*R));Wd.append(w*(1-.08*min(1,f))*math.exp(-k*f*.8)*(1 if i<m-2 else .8))
    return P,Wd,c
def tubo_da(P,Wd):
    F,D=[],[];N=len(P)
    for i,(x,y) in enumerate(P):
        u=P[min(N-1,i+1)];v=P[max(0,i-1)];dx,dy=u[0]-v[0],u[1]-v[1];d=math.hypot(dx,dy) or 1;h=Wd[i]/2;F.append((x+dy/d*h,y-dx/d*h));D.append((x-dy/d*h,y+dx/d*h))
    return Tubo(F,D,2)
def ricciolo(x,y,g,A,w,verso,pl,giri=1.3,curva=0):
    P,W,C0=filo(x,y,g,A,w,verso,giri,curva);T=tubo_da(P,W);e=P[-1];z=W[-1]*.62
    giu=f'<path d="{path(T.giro())}" fill="{INK}" stroke="{INK}" stroke-width="{10+w*.2:.0f}" stroke-linejoin="round"/><circle cx="{e[0]:.0f}" cy="{e[1]:.0f}" r="{z+9:.0f}" fill="{INK}"/>'
    ex,ey=e[0]*.62+C0[0]*.38,e[1]*.62+C0[1]*.38;z=w*.27;giu+=f'<circle cx="{ex:.0f}" cy="{ey:.0f}" r="{z+9:.0f}" fill="{INK}"/>'
    dn=dentro(CO.giro());a=next(i for i in range(len(T.F)) if not dn(*T.F[i]))/len(T.F);b=next(i for i in range(len(T.D)) if not dn(*T.D[i]))/len(T.D)
    n=len(P);su=T.pelle(lambda t:tra(pl,VG,t*3.2),int(n*1.4),6,sfuma=max(.02,min(a,b)*.85))+f'<circle cx="{ex:.0f}" cy="{ey:.0f}" r="{z:.0f}" fill="{VG[1]}"/>'+sf(ex-z*.3,ey-z*.35,z*.5,z*.4,VG[0],1,0)
    su+=brush(T.riga(0,max(0,a-.03),1,26),5+w*.12,.1,.03)+brush(T.riga(1,max(0,b-.03),1,26),5+w*.12,.1,.03)
    su+=brush(T.riga(.36,.06,.9,18),w*.1,.3,.4)+brush(T.riga(.68,.1,.72,14),w*.09,.3,.4)+brush(T.riga(.5 if verso>0 else .22,.2,.5,8),w*.12,.4,.4,'#fff0de',.85)
    lato=1 if verso<0 else 0;su+=hatch(T.riga(.99,.12,.7),T.riga(.6,.14,.7),int(A/11)+6,4,.05,lo=.3,hi=.8)
    return giu,su
RI=[]
def sch(g,A,w,v,rot=0,giri=1.3,cu=0):x,y=po(g,.93);RI.append(ricciolo(x,y,-g+rot,A,w,v,pal(tg(g)),giri,cu))
VG=('#f0f0a0','#9fb74e','#4a6633')
for g,w,ro,gi,al in((8,62,14,1.3,1.35),(38,48,-10,1.15,1.75),(66,41,12,1.35,1.3),(92,28,-14,.95,1.5),(114,35,4,1.3,1.6),(138,25,-10,1.1,1.45),(161,27,8,1.2,1.35))[:(0,0,3,6,7)[FASE]]:x,y=po(g,.88);w*=(0,0,.62,.86,1)[FASE];RI.append(ricciolo(x,y,-g+4+ro,w*al+24,w,-1,pal(tg(g)),gi,-24+ro))
if FASE>2:x,y=CO.p(.158,.34);RI.append(ricciolo(x,y,-12,112,36,-1,pal(.15),1.05,-26))
o+=[a for a,b in RI]
# ── pelle del corpo ──
sm=lambda a,b,x:(lambda k:k*k*(3-2*k))(max(0,min(1,(x-a)/(b-a))))
c=CO.pelle(pal,190,11,fus=lambda t:sm(tg(188),tg(240),t))
# viso: stessa pelle, gonfia come una palla
def viso_pelle():
    r='';na,nr=60,9
    for i in range(na):
        g,h=300+360*i/na,300+360*(i+1.3)/na
        for j in range(nr):
            a,b=j/nr,min(1,(j+1.2)/nr);m=(a+b)/2*(.7-.62*sm(545,600,g)-.62*(1-sm(300,318,g)));d=(math.cos(math.radians(g))*m,-math.sin(math.radians(g))*m);r+=f'<path d="{path([po(g,a),po(h,a),po(h,b),po(g,b)])}" fill="{tinta(CA,luce(d[0],d[1],math.sqrt(1-d[0]**2-d[1]**2))-.03+random.gauss(0,.015))}"/>'
    return r
ombra_viso=''.join(sf(*po(g,1.0),26,26,'#4a2044',.34,1) for g in range(440,560,9))
c=verde(c)+viso_pelle()
o.append(CORPO)
g_=''
# nervature lungo il gambo e i giri: solchi con accanto il filo di luce
for s,seg in((.17,((.02,.2),(.23,.47),(.5,.72))),(.36,((.0,.3),(.34,.62),(.66,.78))),(.56,((.03,.24),(.27,.52),(.55,.7))),(.77,((.0,.16),(.2,.44),(.47,.62)))):
    for a,b in seg:L=CO.riga(s,a,b,16,.014);g_+=brush(L,10,.2,.35)+brush([(x-5,y-6) for x,y in L],4.5,.25,.4,pal((a+b)/2)[0],.75)
for _ in range(150):   # fibre sottili
    a=random.uniform(0,.86);s=random.uniform(.04,.96);g_+=brush(CO.riga(s,a,a+random.uniform(.02,.06),4),random.uniform(2.5,4.5),.3,.6,pal(a)[random.choice((0,2,2))],.6)
# pieghe di grasso dove il collo si piega: nascono dal bordo interno
for i,(g,p_,l_) in enumerate(PIE):
    if FASE<3 and (FASE<2 or i%2):continue
    t=tg(g);A=(.36,.15,.13,.17,.3,.14,.16)[i];B=(.15,.13,.17,.12,.15,.13,.12)[i]
    P=[CO.p(t+(.05*A+.004)*(k/5)**1.6,A*k/5) for k in range(6)];g_+=brush(P,13,.05,.75)+brush([(x-7,y-3) for x,y in P[:5]],6,.1,.7,pal(t)[0],.45)
    P=[CO.p(t-.004+.014*(k/5)**1.6,1-B*k/5) for k in range(6)];g_+=brush(P,11,.05,.75)
    g_+=sf(*CO.p(t+.006,.12),13,20,'#4a1f42',.4,0)
for t,l in((.1,.3),(.125,.44),(.2,.34),(.225,.22)):P=[CO.p(t+.01*(k/5)**2,l*k/5) for k in range(6)];g_+=brush(P,11,.05,.7)
g_+=hatch(CO.riga(.995,.0,.44,14),CO.riga(.7,.01,.44,14),0,5)
g_+=hatch(CO.riga(.01,.0,.46,16),CO.riga(.26,.01,.46,16),46,6,.05,lo=.2,hi=.75)+hatch(CO.riga(.99,.5,.78,14),CO.riga(.74,.5,.78,14),26,4,-.05,lo=.3,hi=.8)+hatch(CO.riga(.01,.78,1,12),CO.riga(.34,.78,.99,12),36,6,.05,lo=.3,hi=.95)
for _ in range(46):
    t=random.uniform(.2,.98);x,y=CO.p(t,random.uniform(.05,.95));g_=sf(x,y,random.uniform(12,34),random.uniform(9,24),random.choice(('#7a2f55','#d98a86','#5e2a50','#c97a7a','#8a8a4e')),.36,1)+g_
for _ in range(26):
    t=random.uniform(.22,.62);x,y=CO.p(t,random.uniform(.0,.24));g_=sf(x,y,random.uniform(16,34),random.uniform(12,22),'#8f9350',.5,1)+g_
for _ in range(70):   # porosita'
    x,y=CO.p(random.uniform(.05,.95),random.uniform(.08,.92));g_+=f'<ellipse cx="{x:.0f}" cy="{y:.0f}" rx="{random.uniform(1.6,3.6):.1f}" ry="{random.uniform(1.4,2.8):.1f}" fill="{INK}" opacity=".55"/>'
# unto: strisce di luce spezzate sul lato che guarda la lampada
def lustro(g):return .5-.27*math.cos(math.radians(g-128))
for a,b,w in((34,58,10),(80,112,14),(116,124,9),(150,178,13),(184,192,8),(206,228,10)):P=[CO.p(tg(a+(b-a)*i/7),lustro(a+(b-a)*i/7)) for i in range(8)];g_+=brush(P,w,.4,.4,'#fff1e0',.9)
for a,b,s,w in((.17,.25,.7,9),(.05,.1,.74,8)):g_+=brush(CO.riga(s,a,b,6),w,.4,.4,'#fbf3d0',.75)
tubo_mask=f'<mask id="mt" maskUnits="userSpaceOnUse" x="0" y="0" width="1200" height="1200"><rect width="1200" height="1200" fill="#fff"/><path d="{path(cr(VISO,True,4))}" fill="#000"/></mask>'
c+=verde(f'<g mask="url(#mt)">{g_}</g>')
for _ in range(34):x,y=CO.p(abs(random.gauss(.05,.03)),random.uniform(0,1));c+=sf(x,y,random.uniform(12,28),random.uniform(8,18),random.choice(('#6b4a34','#543826','#4a3040')),.5,1)   # base sporca di terra
c+=ombra_viso
for k,a,b_,w in((.93,306,420,9),(.85,312,372,8)):
    L=[po(a+(b_-a)*i/11,k-.02*math.sin(i)*.4) for i in range(12)];c+=brush(L,w,.12,.6)+brush([(x-5,y-5) for x,y in L],4,.2,.6,CA[0],.6)
o.append(f'<g clip-path="url(#c{UN})">{c}</g>')
o.append(brush(GAMBO,19,.02,.25)+brush(ESTERNA,23,.02,.1)+brush(INTERNA,13,.06,.34))
o+=[b for a,b in RI]
# ── faccia ──
F=[];pl=('#c98074','#f3bfa6');pd=('#aa5f66','#dc9a8e')
VQ=cr(VISO,True,4);FY=20;GI=math.radians((0,-3,4,5,5)[FASE]);inv=lambda x,y:(560+(x-560)*math.cos(GI)+(y-FY-482)*math.sin(GI),482-(x-560)*math.sin(GI)+(y-FY-482)*math.cos(GI));nel=lambda s:clip([inv(x,y) for x,y in VQ],s);nelv=lambda s:clip(VQ,s)
# guance piene, occhiaie, naso rosso
F.append(nel(sf(560,290,150,40,'#a99a5c',.3,1)+sf(690,560,44,46,'#ea9a8c',.75,1)+sf(672,536,18,14,'#fff0dc',.7,0)+sf(418,548,22,18,'#fff4e2',.85,0)+sf(424,566,46,50,'#ffd6b8',.8,1)+sf(414,590,60,70,'#e08a80',.5,1)+sf(676,556,60,56,'#d8807e',.55,1)+sf(474,474,70,30,'#7a3a50',.55,1)+sf(650,470,66,30,'#66304c',.6,1)+sf(560,330,110,40,'#f6c9ae',.55,1)+sf(566,700,120,34,'#7a3654',.5,1)))
NV=[]   # pezzi che non diventano verdi: occhi, denti, lingua, sugo, briciole
def vivo(t):NV.append(len(F));F.append(t)
if FASE==4:vivo(occhio(476,430,58,46,7,24,'#d6d24e','#6f7d2c',(17,8),1,1.05,1,pl)+occhio(648,424,56,46,-8,23,'#d6d24e','#6f7d2c',(15,9),-1,1.05,2,pd))
pv,pw=[tuple(verdino(h,GF) for h in p) if FASE<4 else p for p in(pl,pd)]
if FASE==3:vivo(occhio(476,430,58,46,7,24,'#d6d24e','#6f7d2c',(-15,10),1,1.05,1,pv)+occhio(648,424,56,46,-8,23,'#d6d24e','#6f7d2c',(-15,11),-1,1.05,2,pw))
if FASE==2:vivo(occhio(476,428,60,54,5,25,'#d6d24e','#6f7d2c',(18,4),1,1.05,1,pv)+chiuso(648,434,56,44,-7,-1,pw))
if FASE<2:vivo(chiuso(478,444,58,46,6,1,pv)+chiuso(646,438,56,44,-7,-1,pw))
def sopr(P,n,l):   # sopracciglia di peli, non strisce
    Q=cr(P);z='';dx=1 if P[-1][0]>P[0][0] else -1
    for i in range(n):
        t=i/(n-1)*.96;x,y=at(Q,t);x2,y2=at(Q,min(1,t+.06));g=math.atan2(y2-y,x2-x);e=l*(.6+.5*math.sin(t*3.1))*random.uniform(.8,1.2);h=g-dx*random.uniform(.25,.75);z+=brush([(x,y+random.uniform(-3,5)),(x+math.cos(h)*e*.6,y+math.sin(h)*e*.6),(x+math.cos(h+dx*.3)*e,y+math.sin(h+dx*.3)*e)],7.5,.05,.7)
    return z
if FASE>2:F.append(sopr([(402,390),(434,366),(484,358),(534,374)][::-1],17,34)+sopr([(718,386),(690,362),(642,354),(594,372)][::-1],17,34))
if FASE==2:F.append(sopr([(398,366),(432,338),(484,330),(534,350)][::-1],13,28)+sopr([(716,392),(690,370),(642,364),(596,380)][::-1],13,28))   # uno su, uno giu': ha sentito qualcosa
if FASE<2:F.append(sopr([(408,392),(440,376),(484,372),(526,384)][::-1],11,20)+sopr([(712,388),(684,372),(642,368),(602,380)][::-1],11,20))
for P,w in()if FASE<3 else(([(430,334),(480,316),(534,326)],7),([(688,328),(640,314),(590,324)],7),([(488,284),(556,272),(626,282)],6),([(546,378),(555,396),(549,418)],7),([(574,382),(567,398),(573,414)],6)):F.append(brush(P,w,.3,.45))
# naso grosso, da mangione
k0=len(F)
N=[(538,424),(530,462),(506,490),(492,520),(504,546),(530,548),(560,562),(592,548),(620,544),(630,516),(614,486),(592,462),(584,424)]
F.append(shape([(500,540),(560,566),(626,540),(630,562),(562,588),(500,564)],'#5a2648','opacity=".6" filter="url(#b1)"')+shape(N,CA[1])+clip(cr(N,True),sf(544,500,34,34,'#ffd2b6',.95,1)+sf(606,506,26,50,'#7a3654',.75,1)+sf(562,552,50,12,'#6a2c48',.8,1)+sf(560,520,40,26,'#d8606a',.5,1)+hatch([(588,440),(606,490),(626,540)],[(562,450),(576,494),(594,544)],16,6,.05)
  +''.join(brush([(x,y),(x+a,y+b),(x+a*2.1,y+b*1.3)],3.4,.1,.7,'#8f2436',.8) for x,y,a,b in((520,500,9,8),(536,524,10,-5),(586,510,8,9),(566,488,-8,9),(512,522,9,6),(596,528,9,-6)))+brush([(520,498),(530,484),(546,480)],9,.3,.4,'#fff6e8',.95)))
F.append(brush([(536,430),(529,464),(505,490),(490,520),(503,547),(528,547)],13,.45,.2)+brush([(526,546),(560,564),(594,547)],10,.2,.2)+brush([(594,547),(621,545),(632,516),(614,485),(594,462)],13,.2,.5)+shape([(512,534),(526,526),(538,536),(524,545)],INK)+shape([(590,534),(604,525),(616,532),(604,543)],INK))
if FASE<3:F[k0:]=[f'<g transform="translate(560 {(500,492)[FASE-1]}) scale({(.8,.92)[FASE-1]}) translate(-560 -500)">'+''.join(F[k0:])+'</g>'] if FASE else F[k0:]
# solchi del viso: guance che spingono sulla bocca
if FASE<2:   # guance scavate, bocca piccola e stretta
    F.append(nel(sf(428,590,34,62,'#6a4a50',.6,1)+sf(700,584,32,60,'#5a3a48',.6,1)+''.join(brush(P,w,.35,.5) for P,w in(([(408,520),(432,560),(440,606),(428,648)],10),([(718,514),(694,556),(688,602),(698,640)],10),([(500,548),(482,570),(478,596)],7),([(622,546),(642,568),(646,592)],7)))))
    F.append(nel(''.join(sf(random.uniform(410,710),random.uniform(290,690),random.uniform(18,44),random.uniform(12,30),random.choice(('#7a3a50','#8a5a4a','#ffe0c0','#a0525c')),random.uniform(.16,.34),1) for _ in range(34))+''.join(brush([(x,y),(x+(x-560)*.03,y+l*.5),(x+(x-560)*.09,y+l)],random.uniform(2.2,3.6),.3,.6,random.choice(('#7a3654','#8f4a52')),.5) for x,y,l in[(random.uniform(420,700),random.choice((random.uniform(280,350),random.uniform(560,680))),random.uniform(16,44)) for _ in range(46)])+dots(560,480,150,190,60,1.2,2.6,INK,.4)+brush([(520,318),(560,310),(604,316)],6,.4,.5)+brush([(500,342),(556,332),(622,340)],7,.35,.5)))
    LB=[(510,618),(536,610),(562,615),(590,609),(618,614),(602,632),(564,640),(526,634)];F.append(shape(LB,'#b07a6a')+clip(cr(LB,True),sf(550,629,40,5,'#e6bfa0',.9,0)+sf(604,630,24,10,'#5a3a40',.7,0)+hatch([(512,619),(562,617),(616,615)],[(526,634),(564,640),(604,632)],14,3.6,.04,lo=.4,hi=.9))+brush([(496,622),(528,616),(562,620),(596,614),(632,617)],12,.2,.2)+brush([(520,638),(564,648),(608,636)],7,.35,.4)+nel(brush([(500,704),(562,716),(624,702)],7,.35,.5)))
for P,w in()if FASE<2 else(([(494,540),(462,556),(446,588),(452,632)],13),([(630,536),(664,548),(690,574)],13),([(388,512),(420,498),(456,506)],9),([(408,520),(432,512)],5),([(668,500),(704,492),(734,506)],9),([(384,540),(380,580),(394,622)],7)):F.append(nel(brush(P,w,.3,.5)))
for _ in range((0,0,0,170,420)[FASE]):   # barba di due giorni sul mento
    g=random.uniform(205,335);k=random.uniform(.6,.98);x,y=po(g+360 if g<300 else g,k);y-=FY
    if y>680 and 450<x<704:F.append(nel(brush([(x,y),(x+random.uniform(-2,3),y+random.uniform(5,10))],3.6,.1,.6,INK,.75)))
# bocca: labbra grasse, socchiuse mentre mastica
BO=[(476,604),(516,594),(560,600),(610,592),(664,592),(662,622),(630,646),(570,654),(512,644),(484,626)]
LS=[(462,604),(482,584),(520,570),(548,568),(564,576),(582,566),(614,564),(654,574),(682,592),(660,598),(612,598),(562,606),(514,600),(480,610)]
if FASE==2:BO=[(476,604),(516,597),(560,602),(610,595),(664,592),(658,614),(624,630),(570,634),(512,628),(484,618)]
LI=[(470,612),(490,628),(520,640),(570,648),(624,640),(660,616),(678,606),(676,634),(648,668),(600,688),(552,690),(504,676),(476,648)]
if FASE==2:LI=[(x,y-12*math.sin(max(0,min(1,(x-470)/208))*3.14)-2) for x,y in LI]
LA=('#e8a896','#a8565a','#5a2636')
def labbro(P,su):
    x=[p[0] for p in P];y=[p[1] for p in P];a,b,c_,d=min(x),max(x),min(y),max(y);m=(a+b)/2
    return shape(P,LA[1])+clip(cr(P,True),sf(m-30,c_+(d-c_)*(.3 if su else .55),(b-a)*.34,(d-c_)*.22,LA[0],.95,0)+sf(m,d,(b-a)*.5,(d-c_)*.22,LA[2],.85,1)+sf(b,c_+(d-c_)*.5,34,30,LA[2],.7,1)+''.join(brush([(q,c_+2),(q+(q-m)*.05,(c_+d)/2),(q+(q-m)*.1,d)],3.6,.3,.5,LA[2],.75) for q in range(int(a)+14,int(b)-8,13)))+brush(P,10,closed=True)
dn_=''
for x,y,w,h,c_ in((492,594,24,20,'#cdbb82'),(518,594,28,24,'#dccd96'),(548,597,27,25,'#e2d6a0'),(577,595,28,24,'#d3c48a'),(607,591,24,21,'#c4b277')):dn_+=shape([(x,y),(x+w*.5,y-3),(x+w,y),(x+w-2,y+h*.75),(x+w*.55,y+h),(x+2,y+h*.75)],c_,f'stroke="{INK}" stroke-width="4.5" stroke-linejoin="round"')
if FASE<4:LA=tuple(verdino(h,GF*.8) for h in LA)
if FASE>1:vivo(shape([(470,650),(540,700),(620,696),(684,640),(680,676),(610,716),(530,714)],'#4a1f40','opacity=".55" filter="url(#b1)"')+shape(BO,'#1a0a14')+clip(cr(BO,True),(dn_ if FASE>2 else '')+sf(566,640,70,14,'#7a2c40',.8,0))+labbro(LS,1)+labbro(LI,0))
# lingua: esce dall'angolo e sale verso il boccone
LN=[(580,628),(612,616),(648,614),(684,600),(706,572),(716,546),(732,536),(748,546),(750,576),(738,612),(708,646),(664,662),(620,656),(590,646)]
LQ=cr(LN,True)
if FASE in(2,4):vivo(shape([(x+4,y+12) for x,y in LN],'#2c1026','opacity=".5" filter="url(#b2)"')+shape(LN,'#cf4f5c')+clip(LQ,sf(690,600,34,40,'#f4908a',.9,1)+sf(720,640,40,26,'#6e1f3a',.85,1)+sf(596,636,26,30,'#3a0f22',.9,1)+brush([(604,638),(654,636),(700,612),(728,564)],7,.2,.4,'#5e1a30')+dots(690,610,50,40,46,1.4,2.8,'#ffc0b0',.7)+brush([(660,622),(694,604),(714,572)],7,.4,.4,'#fff0e4',.9)+hatch([(740,590),(712,640),(660,660)],[(722,584),(698,622),(652,642)],14,4,.05))+brush(LN[1:],12,.25,.25))
# mento, colate d'unto e di sugo
def sugo(P,w):return brush(P,w+9,.1,.03,mn=.6)+brush(P,w,.1,.03,'#b8441f',mn=.6)+f'<ellipse cx="{P[-1][0]}" cy="{P[-1][1]}" rx="{w*.66:.1f}" ry="{w*.85:.1f}" fill="#b8441f"/>'+brush([(x-w*.2,y) for x,y in P],w*.3,.2,.3,'#ffb27a',.95)
if FASE>2:F.append(nel(sf(566,752,110,16,'#5a2648',.5,1)+brush([(446,694),(486,728),(546,746),(612,742),(668,716),(704,674)],12,.35,.4)+brush([(470,730),(530,758),(604,756)],7,.4,.6,'#f6c2aa',.8)+brush([(506,772),(560,780),(618,772)],7,.4,.5)))
if FASE==3:vivo(sugo([(500,668),(497,684),(499,700)],12))
if FASE==4:vivo(sugo([(500,668),(497,694),(500,722)],13)+sugo([(528,684),(528,698),(529,708)],10))
if FASE>2:vivo(nel(''.join(shape([(x-z,y),(x-z*.3,y-z*.8),(x+z*.9,y-z*.5),(x+z,y+z*.5),(x-z*.3,y+z*.7)],random.choice(('#e6bd7a','#c98f4c','#f1d7a0')),f'stroke="{INK}" stroke-width="2.5"') for x,y,z in((470,582,5),(462,626,6),(486,690,6),(454,664,5),(700,664,5),(560,724,6),(604,730,5),(444,612,4))[:(0,0,0,5,8)[FASE]])))
if FASE<4:GR=GF;F=[x if i in NV else verde(x) for i,x in enumerate(F)]
o.append(f'<g transform="translate(0 {FY}) rotate({(0,-3,4,5,5)[FASE]} 560 482)">'+''.join(F)+'</g>')
# ── viticci che imboccano ──
def viticcio(P,w0,w1,pl,nasce=1):
    Q=cr(P,False,14);n=len(Q);T=tubo_da(Q,[w0*(1+1.7*nasce*max(0,1-i/n*4)**2)+(w1-w0)*i/n for i in range(n)]);k=int(n*.1) if nasce else 0
    k0=int(n*.05) if nasce else 0;H=T.F[k:]+T.D[k:][::-1];G=[(x+7,y+14) for x,y in T.F[k*2:]+T.D[k*2:][::-1]];om=f'<path d="{path(G)}" fill="#1d0c20" opacity=".55" filter="url(#b2)"/>'
    r=clip(CO.giro(),om)+nelv(om) if nasce else ''
    if nasce:r+=T.pelle(lambda t:tra(pl,VG,t*3),int(n*1.2),5,sfuma=.09)+brush(T.F[k0::4],11,.3,.02)+brush(T.D[k0::4],11,.3,.02)
    else:r+=f'<path d="{path(T.giro())}" fill="{INK}" stroke="{INK}" stroke-width="15" stroke-linejoin="round"/>'+T.pelle(lambda t:VG,int(n*1.2),5)
    return r+brush(T.riga(.3,.16,.95,n//3),min(w1,14)*.26,.2,.3,'#f6f3c4',.9)+brush(T.riga(.74,.12,.95,n//3),w1*.22,.2,.3,VG[2],.8)
def pane(x,y,z,rot,seme=1,sp=1):   # fetta di pane a cassetta gia' morsa, intinta nel sugo
    st=random.getstate();random.seed(seme);f=lambda a,b:(x+(a*sp*math.cos(rot)-b*math.sin(rot))*z,y+(a*sp*math.sin(rot)+b*math.cos(rot))*z)
    cr_=[(-.88,.12),(-1.02,-.22),(-.92,-.64),(-.44,-.88),(0,-.76),(.42,-.9),(.94,-.62),(1.02,-.2),(.86,.14),(.84,.6),(.8,.92),(.4,.98),(.08,.96)];mo=[(.1,.72),(-.1,.62),(-.3,.66),(-.36,.42),(-.56,.34),(-.76,.4)]
    q=cr([f(*p) for p in cr_+mo],True);r=f'<path d="{path([(a+5,b+10) for a,b in q])}" fill="#1d0c20" opacity=".5" filter="url(#b2)"/><path d="{path(q)}" fill="{INK}" stroke="{INK}" stroke-width="14" stroke-linejoin="round"/><path d="{path(q)}" fill="#efd9a4"/>'
    d=sf(*f(-.3,-.3),z*.5,z*.4,'#fff0c8',.9,0)+sf(*f(.6,.4),z*.4,z*.6,'#b98f58',.7,0)
    for _ in range(22):a,b=random.uniform(-.75,.75),random.uniform(-.65,.75);d+=f'<ellipse cx="{f(a,b)[0]:.1f}" cy="{f(a,b)[1]:.1f}" rx="{z*random.uniform(.03,.08):.1f}" ry="{z*random.uniform(.02,.06):.1f}" fill="#a87a44"/>'
    d+=shape([f(*p) for p in((-1.2,.1),(-.8,.12),(-.5,.02),(-.24,.3),(.06,.3),(.2,.56),(.34,1.1),(-.6,1.2))],'#b8441f')+brush([f(*p) for p in((-.72,.22),(-.5,.14),(-.28,.4),(.02,.42))],z*.07,.3,.4,'#ffb27a',.95)
    d+=brush([f(*p) for p in cr_],z*.36,.02,.02,'#8a4a22',mn=.9)+brush([f(*p) for p in cr_[1:7]],z*.12,.2,.4,'#d9974e',.95)
    random.setstate(st);return r+clip(q,d),q
random.seed(77)
def presa(q,P,w=14,z=1.05):   # il giro davanti: attraversa il pane da bordo a bordo
    G=tubo_da(cr(P,False,12),[w]*(12*(len(P)-1)+1));m=[(sum(p[0] for p in q)/len(q),sum(p[1] for p in q)/len(q))][0];Q=[(m[0]+(x-m[0])*z,m[1]+(y-m[1])*z) for x,y in q]
    return clip(Q,f'<path d="{path([(x+4,y+9) for x,y in G.giro()])}" fill="#3a1a14" opacity=".6" filter="url(#b0)"/><path d="{path(G.giro())}" fill="{INK}" stroke="{INK}" stroke-width="13"/>'+G.pelle(lambda t:VG,36,6)+brush(G.riga(.3,.1,.9),4,.2,.3,'#f6f3c4',.9))
A_=lambda L:[(x-14,y+22) for x,y in L]
pa,qa=pane(406,634,50,-.3,3);pb,qb=pane(778,508,60,.3,8)
va=viticcio([(304,520),(288,574),(290,636),(322,682),(362,680),(390,646)],30,19,pal(tg(186)))+viticcio(A_([(420,600),(410,566),(390,548),(372,556),(378,570)]),12,5,PR,0)+pa+presa(qa,A_([(384,652),(412,628),(424,596),(416,556)]))
vb=viticcio([(778,812),(822,756),(852,690),(850,628),(822,580),(790,540)],32,20,pal(.12))+viticcio([(780,500),(764,452),(778,424),(802,424),(802,442)],12,5,PR,0)+pb+presa(qb,[(826,566),(802,534),(776,494),(764,436)],15)+presa(qb,[(858,528),(822,500),(802,470),(796,430)],13,1.0)
if FASE==3:vb=''
if FASE<3:va=vb=''
if FASE==2:   # il primo viticcio e' ancora vuoto: annusa anche lui
    X,Y=CO.p(.125,.5);va=viticcio([(X,Y),(X+46,Y-58),(X+88,Y-122),(X+104,Y-190),(X+82,Y-246),(X+36,Y-262),(X+8,Y-232),(X+30,Y-206),(X+52,Y-222)],34,13,pal(.125))
if FASE==0:   # germoglio: un ricciolo solo, chiuso stretto, col cuore che comincia a farsi prugna
    P,W,C0=filo(700,972,-80,150,84,-1,1.5,-6,.155);T=tubo_da(P,W);e=P[-1];z=24;G0=T.giro();BU=('#e6b0a0','#b0647a','#5a2a4c');BV=('#dfe08c','#93a548','#3f522c')
    ex,ey=e[0]*.6+C0[0]*.4,e[1]*.6+C0[1]*.4;g=T.pelle(lambda t:tra(tra(VE,BV,t*3),BU,(t-.5)/.6),170,10)
    for k,a,b_ in((.2,.0,.62),(.42,.04,.8),(.63,.0,.56),(.82,.06,.42)):L=T.riga(k,a,b_,18,.012);g+=brush(L,8,.2,.4)+brush([(x-4,y-5) for x,y in L],4,.25,.4,BV[0],.8)
    for _ in range(60):a=random.uniform(0,.8);k=random.uniform(.05,.95);g+=brush(T.riga(k,a,a+random.uniform(.03,.07),4),random.uniform(2.4,4),.3,.6,random.choice((BV[0],BV[2],'#6d7c36')),.6)
    for _ in range(26):x,y=T.p(random.uniform(.02,.9),random.uniform(.1,.9));g+=f'<ellipse cx="{x:.0f}" cy="{y:.0f}" rx="2.4" ry="2" fill="{INK}" opacity=".5"/>'
    g+=hatch(T.riga(.99,.1,.62,12),T.riga(.7,.1,.62,12),34,5,.05,lo=.3,hi=.9)+brush(T.riga(.24,.34,.47,7),10,.4,.4,'#fffbe0',.9)+brush(T.riga(.22,.5,.55,5),7,.4,.4,'#fffbe0',.85)+brush(T.riga(.3,.1,.22,6),8,.4,.4,'#fbf3d0',.8)
    for _ in range(18):x,y=T.p(abs(random.gauss(.12,.05)),random.uniform(0,1));g+=sf(x,y,random.uniform(10,20),random.uniform(6,12),random.choice(('#6b4a34','#543826')),.5,1)
    o=[f'<path d="{path(G0)}" fill="{INK}" stroke="{INK}" stroke-width="22" stroke-linejoin="round"/><circle cx="{ex:.0f}" cy="{ey:.0f}" r="{z+10}" fill="{INK}"/>'+clip(G0,g)+f'<circle cx="{ex:.0f}" cy="{ey:.0f}" r="{z}" fill="{BU[1]}"/>'+sf(ex-7,ey-8,12,9,BU[0],1,0)+sf(ex+8,ey+9,12,9,BU[2],.8,0)+brush(T.riga(0,.0,1,40),15,.02,.04)+brush(T.riga(1,.0,1,40),15,.02,.04)]
# ── pentola: smalto vecchio, bordo nero scheggiato, manico bruciato ──
random.seed(31)
PX,PY,PRX,PRY=606,908,292,42
el=lambda a0,a1,rx=PRX,ry=PRY,cy=PY,n=30:[(PX+math.cos(math.radians(a0+(a1-a0)*k/n))*rx,cy+math.sin(math.radians(a0+(a1-a0)*k/n))*ry) for k in range(n+1)]
SM=('#7f9fb0','#3d5a72','#1c2738')
V=[(314,908),(316,960),(334,1010),(326,1062),(344,1118),(398,1150),(500,1164),(610,1168),(724,1162),(822,1146),(868,1112),(886,1050),(894,970),(898,908)]
q=cr(V)+el(0,180)[1:-1]
b=f'<path d="{path(q)}" fill="{SM[1]}"/>'+sf(420,1010,66,120,SM[0],.85)+sf(408,980,20,60,'#c9dbe0',.8,1)+sf(840,1040,100,170,SM[2],.95)+sf(600,1176,320,44,'#120c14',.95,1)+sf(338,1020,26,40,SM[2],.8,1)+sf(372,1022,16,46,'#a9c2cc',.7,1)
for _ in range(230):   # smalto punteggiato
    x,y=random.uniform(318,894),random.uniform(940,1140);z=random.uniform(1.3,4.2);b+=f'<ellipse cx="{x:.0f}" cy="{y:.0f}" rx="{z:.1f}" ry="{z*random.uniform(.6,1):.1f}" fill="{"#dfe6e0" if x<720 else "#8fa3b4"}" opacity="{random.uniform(.5,.95):.2f}"/>'
for x,y,z in((436,1104,22),(806,1106,18),(724,972,13)):
    P=[(x+math.cos(k/11*6.283)*z*random.uniform(.55,1.3)*1.25,y+math.sin(k/11*6.283)*z*random.uniform(.45,.95)) for k in range(11)]
    b+=shape([(a+2,c_+3) for a,c_ in P],'#c4d6da')+shape(P,'#2b2228')+clip(cr(P,True),sf(x-z*.3,y-z*.4,z*.7,z*.3,'#120c12',.9,0)+dots(x+z*.3,y+z*.35,z*.9,z*.3,20,1.4,3.6,'#7a4128',.95)+dots(x,y,z,z*.6,8,1,2.2,'#b06a3c',.8))+brush([(x+z*.2,y+z*.6),(x+z*.25,y+z*1.3),(x+z*.15,y+z*1.9)],7,.1,.8,'#6b3a26',.7)
for _ in range(60):x=random.uniform(330,884);l=random.uniform(16,60);b+=brush([(x,1172),(x+random.uniform(-5,5),1172-l*.5),(x+random.uniform(-9,9),1172-l)],random.uniform(6,14),.05,.8,'#120c14',.7)   # fuliggine
b+=sf(356,1014,17,50,'#16202e',.85,1)+sf(384,1020,11,46,'#d6e6ea',.85,1)+brush([(346,970),(362,1012),(352,1062)],6,.45,.5)
b+=hatch([(894,930),(888,1050),(862,1130)],[(820,950),(812,1050),(794,1140)],34,6,.05,lo=.3,hi=1)+sf(600,952,280,14,'#0f0a14',.6,1)
# manico
MA=[(872,966),(930,948),(1010,926),(1090,900),(1126,884)]
MT=tubo_da(cr(MA,False,10),[(54-8*math.sin(i/40*3.1)+(12*max(0,(i-30)/10)) if i<38 else 52) for i in range(41)]);LG=('#b98658','#6b4229','#22130f')
mh=f'<path d="{path(MT.giro())}" fill="{INK}" stroke="{INK}" stroke-width="22" stroke-linejoin="round"/>'+MT.pelle(lambda t:tra(('#4a3a38','#241a1c','#0f0a10'),LG,(t-.3)/.4),60,7)
for s in(.14,.3,.45,.6,.76,.88):a=random.uniform(.05,.3);mh+=brush(MT.riga(s,a,random.uniform(.7,.98),12,.05),random.uniform(4,7),.2,.5,INK,.8)
mh+=brush(MT.riga(.26,.5,.94,8),6,.3,.4,'#e8bd86',.9)+f'<ellipse cx="1096" cy="898" rx="13" ry="10" transform="rotate(-20 1096 898)" fill="{INK}"/>'+brush([(1084,904),(1096,910),(1109,902)],4,.3,.3,'#e8bd86',.8)
for _ in range(16):t=random.uniform(.1,.55);x,y=MT.p(t,random.uniform(.1,.9));z=random.uniform(4,10);mh+=shape([(x-z,y),(x-z*.2,y-z*.7),(x+z,y-z*.2),(x+z*.4,y+z*.6)],random.choice(('#120c10','#3a2a28','#6a4a3c')))
FE=[(846,944),(872,934),(908,930),(938,930),(950,946),(946,970),(922,984),(886,994),(850,998),(840,972)]
mh2=clip(q,sf(846,984,40,36,'#0a0810',.75,1))+shape(FE,'#67646f',f'stroke="{INK}" stroke-width="11" stroke-linejoin="round"')+clip(cr(FE,True),sf(884,942,46,8,'#d2cfda',.95,0)+sf(892,990,56,12,'#241f2c',.9,0)+sf(944,958,10,30,'#2a2432',.8,0)+dots(890,966,44,24,34,1.4,4,'#8a4a2a',.7)+brush([(928,932),(921,956),(926,984)],6,.15,.2)+brush([(934,934),(928,956),(932,980)],4,.2,.3,'#d2cfda',.8))+''.join(shape([(x-9,y),(x-5,y-8),(x+4,y-8),(x+9,y-1),(x+5,y+7),(x-5,y+7)],'#96929e',f'stroke="{INK}" stroke-width="5"')+f'<ellipse cx="{x-2}" cy="{y-3}" rx="3.4" ry="2.4" fill="#f4f2f7"/>' for x,y in((868,956),(870,980)))
# bordo e terra
dietro=f'<path d="{path(el(0,360))}" fill="#120c12"/>'+brush(el(180,360),30,.02,.02,mn=.9)+brush(el(180,360),14,.02,.02,'#2f2b38',mn=.9)+brush([(x,y-3) for x,y in el(200,290)],4,.3,.3,'#8d8a9c',.8)
XB,HW,YL,DP=694,124,900,21
if FASE<4:HW,DP=((50,14),(48,13),(74,16),(105,19))[FASE]
if FASE==0:XB=708
YB=905;YG=905;PT='' if FASE in(0,4) else f'translate({XB} {YG}) scale({S0}) translate({-XB} {-YB})'   # il corpo giovane rimpicciolisce attorno alla base
gruppo=lambda t:f'<g transform="{PT}">{t}</g>' if PT else t
def attacco(x):t=max(0,1-((x-XB)/HW)**2);return YL+DP*math.sqrt(t)+2.5*math.sin(x*.09)+2*math.sin(x*.23+1)
inte=el(0,360,268,31,912)
def fondo_t(x):k=max(0,1-((x-PX)/268)**2);return 912+31*math.sqrt(k)
def cima_t(x):k=max(0,1-((x-PX)/268)**2);return 912-31*math.sqrt(k)
bocca_t=clip(inte,f'<path d="{path(inte)}" fill="#3a2318"/>'+terra(cima_t and (lambda x:(cima_t(x),fondo_t(x))),340,872,300,3,8.5))
bocca_t+=clip(inte,sf(520 if FASE==4 else XB-174*S0,902,150 if FASE==4 else (50,96,118,138)[FASE],16,'#120a10',.6,1))   # ombra della spirale sulla terra
FT=[(338+i*13.4,attacco(338+i*13.4)) for i in range(41)]
davanti=clip(inte,f'<path d="{path(FT+[(900,980),(320,980)])}" fill="#3a2318"/>'+sf(XB,928,112 if FASE==4 else HW*.9,8,'#160b0c',.75,0)+terra(lambda x:(attacco(x)+4,max(attacco(x)+6,fondo_t(x))),340,872,260,3,10)+''.join(zolla(x,attacco(x)+random.uniform(-3,4),random.uniform(4,10)) for x in[XB-HW-14+k*(8.4 if FASE==4 else (2*HW+28)/33)+random.uniform(-4,4) for k in range(33)]))
ombra=clip(CO.giro(),''.join(sf(x,attacco(x)-4,24,11,'#1d1014',.55,1) for x in range(XB-HW+4,XB+HW,20))) if FASE==4 else clip(G0 if FASE==0 else CO.giro(),''.join(sf(XB+(x-XB)/S0,YB+(attacco(x)-4-YG)/S0,20/S0,10/S0,'#1d1014',.55,1) for x in range(XB-HW+4,XB+HW,16)))
bric=''.join(zolla(x,attacco(x)-abs(random.gauss(0,12))-3,random.uniform(1.6,3.8)) for x in[random.uniform(XB-110*HW/124,XB+110*HW/124) for _ in range(28 if FASE==4 else int(8+20*HW/124))])
bordo_=brush(V,21,.02,.02)+brush(el(180,0),30,.02,.02,mn=.9)+brush(el(180,0),15,.02,.02,'#2f2b38',mn=.9)+brush([(x,y-3) for x,y in el(168,96)],5,.25,.35,'#a9a6b8',.9)
# sugo colato: prima una macchia larga che scavalca il bordo, poi le gocce che ne scendono
orlo=lambda x,d=0:PY+PRY*math.sqrt(max(0,1-((x-PX)/PRX)**2))+d
SU=[(398,orlo(398,-6)),(424,orlo(424,-22)),(462,orlo(462,-29)),(510,orlo(510,-26)),(556,orlo(556,-30)),(604,orlo(604,-24)),(640,orlo(640,-18)),(658,orlo(658,2)),(654,orlo(654,26)),(640,1000),(628,1004),(620,986),(604,978),(594,1000),(586,1058),(574,1082),(560,1074),(552,1040),(544,996),(526,984),(508,990),(500,1022),(488,1036),(476,1026),(472,994),(456,982),(438,990),(428,986),(422,968),(404,956)]
SQ=cr(SU,True);sg=clip(q,f'<path d="{path([(x+7,y+12) for x,y in SQ])}" fill="#0a0810" opacity=".6" filter="url(#b0)"/>')+shape(SU,'#a83a1c')+clip(SQ,brush([(x,orlo(x,17)) for x in range(400,670,20)],16,.1,.1,'#6a1c10',.75)+brush([(x,orlo(x,-1)) for x in range(410,660,18)],13,.25,.25,'#e4703a',.95)+brush([(x,orlo(x,-3)) for x in range(440,560,15)],6,.35,.4,'#ffe0b8',.95)+brush([(x,orlo(x,-3)) for x in range(588,632,10)],5,.35,.4,'#ffe0b8',.9)
  +sf(578,1060,14,26,'#6a1c10',.8,0)+sf(498,1016,10,20,'#6a1c10',.75,0)+brush([(562,994),(560,1034),(566,1062)],7,.25,.4,'#ffc48c',.95)+brush([(482,996),(482,1018)],5,.25,.4,'#ffc48c',.9)+brush([(634,970),(634,988)],5,.25,.4,'#ffc48c',.85)+dots(530,orlo(530,-16),110,8,26,2,5,'#5e2414',.7))
sg+=brush([(x,y) for x,y in SQ if y>orlo(x,-4)][::5],12,.12,.12)+brush([(x,y) for x,y in SQ if y<orlo(x,-10)][::5],5,.3,.3)
random.seed(4);sg+=''.join(zolla(x,orlo(x,-28)+random.uniform(-5,4),random.uniform(3,7)) for x in[random.uniform(414,640) for _ in range(26)])
b=clip(q,b)
tutto=mh+dietro+bocca_t+gruppo(''.join(o)+ombra)+bric+davanti+b+bordo_+mh2+sg+gruppo(va+vb)
F_='<filter id="{}" x="-60%" y="-60%" width="220%" height="220%"><feGaussianBlur stdDeviation="{}"/></filter>'
open('strati/golosa'+('' if FASE==4 else f'-{FASE}')+'.svg','w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 1200" width="1200" height="1200"><defs>{tubo_mask}{F_.format("b0",4)}{F_.format("b1",9)}{F_.format("b2",6)}{F_.format("b3",34)}<filter id="al" x="-5%" y="-5%" width="110%" height="110%" color-interpolation-filters="sRGB"><feGaussianBlur in="SourceAlpha" stdDeviation="6" result="a"/><feComponentTransfer in="a" result="i"><feFuncA type="linear" slope="16" intercept="-2.6"/></feComponentTransfer><feFlood flood-color="{INK}"/><feComposite in2="i" operator="in" result="ne"/><feMerge><feMergeNode in="ne"/><feMergeNode in="SourceGraphic"/></feMerge></filter></defs><g transform="translate(-62 14) scale(.965)" filter="url(#al)">{tutto}</g></svg>')
