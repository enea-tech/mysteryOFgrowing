# Fungo Palombaro: un casco di rame rimasto nella palude, col tubo tagliato. Un fungo e' cresciuto nella forma della faccia di chi lo portava; un occhio e' ancora il suo
from fumetto import *
from finitura import sfoca
random.seed(61)
FASE=globals().get('FASE',4)   # 0 quel che resta di lui; 1 la muffa rimette insieme i pezzi; 2 apre un occhio; 3 il vetro cede; 4 fuori
RA=('#eeb070','#92472f','#220f22')        # rame
VD=('#a2dcc0','#2f7d6e','#0b222c')        # verderame
OT=('#f6d47c','#9c6a2a','#26131f')        # ottone
FU=('#f4ead0','#b39c92','#2c1d3a')        # carne di fungo
FB=('#e8c49c','#96604c','#2a1430')        # fungo che scurisce, bruno e prugna
CR=('#fbf4de','#c2b2ae','#3e2f52')        # criniera
IN=('#7a6a92','#2a2038','#0a0612')        # inchiostro
DM=('#a698a8','#4c4058','#120c1c')        # dita di morto
TL=('#d8c79c','#86704c','#241a26')        # tela del tubo
el=lambda cx,cy,rx,ry,a,b,n=40:[(cx+math.cos(math.radians(a+(b-a)*i/n))*rx,cy+math.sin(math.radians(a+(b-a)*i/n))*ry) for i in range(n+1)]
def rum(sh,s,seme):g=sfoca(np.random.default_rng(seme).normal(0,1,sh).astype(np.float32),s);return g/g.std()
def campo(box):Y,X=np.mgrid[box[1]:box[3],box[0]:box[2]].astype(np.float32);return X,Y
def maschera(Q,box,b=0):
    from PIL import Image,ImageDraw
    M=Image.new('L',(box[2]-box[0],box[3]-box[1]));ImageDraw.Draw(M).polygon([(x-box[0],y-box[1]) for x,y in Q],fill=255);m=np.asarray(M,np.float32)/255;return sfoca(m,b) if b else m
def cresta(X,Y,P,w,h):
    d=np.full(X.shape,1e9,np.float32)
    for x,y in cr(P,False,6):d=np.minimum(d,(X-x)**2+(Y-y)**2)
    return h*np.exp(-d/(w*w))
def crepe(X,Y,passo,seme):   # celle spaccate come sul cappello di un fungo vecchio: distanza dal bordo della cella
    R=np.random.default_rng(seme);x0,y0,x1,y1=X.min(),Y.min(),X.max(),Y.max();P=[(x+R.uniform(-.42,.42)*passo,y+R.uniform(-.42,.42)*passo) for x in np.arange(x0-passo,x1+passo*2,passo) for y in np.arange(y0-passo,y1+passo*2,passo)]
    a=np.full(X.shape,1e9,np.float32);b=a.copy()
    for x,y in P:d=np.hypot(X-x,Y-y).astype(np.float32);b=np.where(d<a,a,np.minimum(b,d));a=np.minimum(a,d)
    return b-a
toro=lambda X,Y,cx,cy,rx,ry,w,h:(lambda r:h*np.sqrt(np.maximum(0,1-(r/w)**2)))((np.hypot((X-cx)/rx,(Y-cy)/ry)-1)*(rx+ry)/2)
bolla_=lambda X,Y,x,y,a,b,h:h*np.sqrt(np.maximum(0,1-((X-x)/a)**2-((Y-y)/b)**2))
def clip_e(A,B,s):i=nuovo();return f'<clipPath id="c{i}"><path d="{path(A)}{path(B)}" clip-rule="evenodd"/></clipPath><g clip-path="url(#c{i})">{s}</g>'
def ombra(P,w=26,o=.55,f='b1',dx=6,dy=12):return f'<path d="{path([(x+dx,y+dy) for x,y in P],False)}" fill="none" stroke="#0e0818" stroke-width="{w}" stroke-linecap="round" opacity="{o}" filter="url(#{f})"/>'
def goccia(P,W,pal=IN,**k):return corda(P,W,pal,0,1,1,5)+brush([(x-W[len(W)//2]*.2,y+2) for x,y in P[-2:]],3.4,.3,.4,'#cbb8ea',.9)   # inchiostro che cola
def sfuma(P,Q,F):   # colore che cambia lungo una linea: F = (quanto, colore, copertura)
    i=nuovo();return f'<linearGradient id="g{i}" gradientUnits="userSpaceOnUse" x1="{P[0]:.1f}" y1="{P[1]:.1f}" x2="{Q[0]:.1f}" y2="{Q[1]:.1f}">'+''.join(f'<stop offset="{a}" stop-color="{c}" stop-opacity="{o}"/>' for a,c,o in F)+'</linearGradient>',f'url(#g{i})'
def aculeo(P,w,k=0,pelle='#cdbcb0',punta=None,radice=1,orlo=0):   # aculeo di idno: largo dove nasce, a punta di spillo in fondo. nasce dalla pelle, senza attacco: nero e colore compaiono piano
    orlo=orlo or 2.9+min(2.3,w*.16);C=cr(P,False,7);N=len(C);L=[];M=[];c=tra(CR,('#b9a8c2','#6c5c80','#1e1232'),k)
    for i,(x,y) in enumerate(C):
        a=C[max(0,i-1)];b=C[min(N-1,i+1)];dx,dy=b[0]-a[0],b[1]-a[1];d=math.hypot(dx,dy) or 1;t=i/(N-1);h=w/2*max(.05,(1-t)**.68*(1+.22*(1-t)**5));L.append((x+dy/d*h,y-dx/d*h));M.append((x-dy/d*h,y+dx/d*h))
    m=N//3
    if (L[m][0]-M[m][0])*.5+(L[m][1]-M[m][1])*.62>0:L,M=M,L   # L guarda la luna
    Q=L+M[::-1];p=punta or mix(c[0],'#c89a5c',.42);o=0 if radice else 1
    d1,g1=sfuma(C[0],C[-1],((0,INK,o),(.03,INK,o),(.15,INK,1),(1,INK,1)));d2,g2=sfuma(C[0],C[-1],((0,pelle,1),(.10,pelle,1),(.26,mix(pelle,c[1],.75),1),(.50,mix(c[0],c[1],.30),1),(.82,mix(c[0],c[1],.06),1),(1,p,1)))
    f=lambda k,a,b:[(l[0]+(r[0]-l[0])*k,l[1]+(r[1]-l[1])*k) for l,r in list(zip(L,M))[int(a*(N-1)):int(b*(N-1))+1]]
    s=d1+d2+f'<path d="{path(Q)}" fill="{g1}" stroke="{g1}" stroke-width="{orlo}" stroke-linejoin="round"/><path d="{path(Q)}" fill="{g2}"/>'
    if w>5.5:s+=brush(f(.24,.16,.92),w*.24,.35,.7,mix(c[0],'#ffffff',.55),.92,0,mn=.02)+brush(f(.80,.10,.80),w*.26,.3,.7,c[2],.62,0,mn=.02)
    if w>11:s+=brush(f(.55,.12,.46),2.2,.3,.7,INK,.6,0)
    return s
# ═══ CASCO: rame sbalzato, tutto un pezzo con i suoi cerchi ═══
PX,PY,RX,RY=548,592,214,222                 # l'oblo' davanti, che non c'e' piu'
HB=cr([(610,238),(736,258),(846,326),(916,440),(936,570),(914,690),(862,780),(842,856),(610,884),(378,856),(358,780),(306,690),(284,570),(304,440),(374,326),(484,258)],True,8)
BH=(270,220,950,900);X,Y=campo(BH)
z=gonfia([HB],BH)*.86
for x,y,a,b,h in((742,470,60,40,-16),(420,330,54,30,-13),(800,700,40,54,-14),(690,330,40,26,-9)):z=z+h*np.exp(-((X-x)/a)**2-((Y-y)/b)**2)   # botte prese in tanti anni
AN_=toro(X,Y,PX,PY,RX,RY,30,34)+toro(X,Y,PX,PY,RX+27,RY+27,9,10)
zf=z+AN_;z=z+AN_+toro(X,Y,556,290,92,60,18,20)+toro(X,Y,868,560,50,112,20,24)
BUL=[(PX+math.cos(math.radians(g))*(RX+13),PY+math.sin(math.radians(g))*(RY+13)) for g in(-172,-141,-112,-68,-38,-8,24,172,143)]
z=z+cresta(X,Y,[(610,240),(690,250),(770,300)],7,6)+cresta(X,Y,[(330,770),(400,800),(470,818)],8,7)+cresta(X,Y,[(700,822),(780,806),(868,770)],8,7)
nz=rum(z.shape,20,4)*.8+rum(z.shape,6,14)*.45+rum(z.shape,2.2,15)*.22;cava=np.clip((sfoca(z.astype(np.float32),18)-z)/14,0,1)
col=np.zeros_like(X)
for x,y0,y1,w in((330,520,760,16),(372,700,860,20),(780,360,560,15),(700,800,880,24),(905,680,800,16),(822,640,800,13),(470,800,880,18),(640,250,300,18),(450,330,400,14)):col=np.maximum(col,np.exp(-((X-x-5*np.sin(Y/17))/w)**2)*sm(y0-16,y0+10,Y)*(1-sm(y1-60,y1,Y)))
verde=np.clip(sm(.75,1.15,nz+cava*1.1+col*1.5*(.7+.3*rum(z.shape,5,16))+sm(790,880,Y)*.5)*.95,0,1)
CASCO=pelle_unica(z,BH,(RA,VD,lambda x,y:verde),.46,.56,.012,1.4,.022*rum(z.shape,2,6)-.10*cava)
OTT=pelle_unica(z,BH,(OT,VD,lambda x,y:np.clip(verde*.8-.12,0,1)),.48,.56,.012,1.2,.02*rum(z.shape,2,7))
cf=np.clip((sfoca(zf.astype(np.float32),18)-zf)/14,0,1)*0;OTF=pelle_unica(zf,BH,(OT,VD,lambda x,y:np.clip(verde*.7-.12,0,1)*(1-np.exp(-((x-556)/90)**2-((y-362)/26)**2))),.48,.56,.012,1.2,.02*rum(z.shape,2,7))
anello=lambda cx,cy,rx,ry,w:(cerchio(cx,cy,rx+w,ry+w,60),cerchio(cx,cy,rx-w,ry-w,60))
FO,FI_=anello(PX,PY,RX,RY,30);TO,TI=anello(556,290,92,60,17);LO,LI_=anello(868,560,50,112,19)
elmo=nero(HB,18)+clip(HB,CASCO)
def cerchione(O,I,cx,cy,rx,ry,n=30,w=12,pel=None):   # l'orlo di ottone: tratteggio in basso a destra fuori, in alto a sinistra dentro
    s=ombra(el(cx,cy,rx+18,ry+18,-20,120),20,.5,'b1')+f'<path d="{path(O)}{path(I)}" fill="{INK}" fill-rule="evenodd" stroke="{INK}" stroke-width="{w}" stroke-linejoin="round"/>'+clip_e(O,I,pel or OTT)
    s+=hatch(el(cx,cy,rx+w*2.2,ry+w*2.2,-30,130),el(cx,cy,rx+w*.6,ry+w*.6,-30,130),n,4.6,.05,lo=.4,hi=1)+brush(el(cx,cy,rx+3,ry+3,190,290),5,.3,.4,'#fff6d0',.85)
    return s
# il rame battuto: pieghe, graffi, tratteggio sul lato in ombra
F=hatch(cr([(792,290),(884,390),(930,500),(932,620),(900,720),(856,800)],False,8),cr([(752,320),(832,404),(872,500),(884,640),(858,712),(816,790)],False,8),46,6,.05,lo=.3,hi=1)
F+=hatch([(846,850),(740,872),(610,878)],[(838,816),(740,842),(620,850)],22,5,.05,lo=.4,hi=1)+hatch([(306,690),(340,762),(372,850)],[(328,684),(358,752),(394,838)],14,4.6,-.05,lo=.3,hi=.9)
for P,w in(([(700,446),(744,436),(790,452)],7),([(712,494),(752,508),(792,494)],5),([(384,316),(420,306),(458,316)],6),([(776,676),(806,664),(832,684)],6),([(318,470),(334,430),(362,392)],5),([(660,300),(700,312),(730,330)],5)):F+=riga(P,w,.35,.5,RA[0],0,5)
for x,y,l,g in((760,560,40,.4),(770,574,30,.5),(812,380,34,.9),(350,730,30,-.5),(362,742,24,-.4),(640,268,30,.1)):F+=brush([(x,y),(x+l*math.cos(g),y+l*math.sin(g))],2.6,.2,.6,INK,.8)+brush([(x+1,y+3),(x+l*math.cos(g),y+3+l*math.sin(g))],1.8,.2,.6,'#ffe0b0',.8)
rt=random.Random(12)
for r in range({4:3,3:2}.get(FASE,0)):
    for g in range(2):
        x0=(778,764,750)[r]+g*41;y0=692+r*40-g*7
        for m in range(4 if (r,g)!=(2,1) else 3):x=x0+m*7.4;d=rt.uniform(-2,2);F+=brush([(x+d+1.8,y0+2),(x+1.6,y0+27+d)],2.6,.1,.4,'#ffc890',.85)+brush([(x+d,y0),(x,y0+26+d)],3.8,.1,.4)
        if (r,g)!=(2,1):F+=brush([(x0-6,y0+21),(x0+29,y0+5)],4,.1,.4)+brush([(x0-5,y0+23.5),(x0+30,y0+7.5)],2.2,.1,.4,'#ffc890',.8)
elmo+=clip(HB,F)
elmo+=brush([(330,452),(350,396),(396,336)],13,.3,.5,'#fff0cc',.75)+brush([(322,520),(320,492),(326,470)],7,.4,.4,'#fff0cc',.7)
# ═══ CORSALETTO: la spalla di rame che poggia sulle assi ═══
BC=(130,820,1090,1140);Xc,Yc=campo(BC)
CO=cr([(372,868),(318,896),(238,936),(176,990),(150,1050),(154,1096),(196,1112),(400,1124),(610,1128),(820,1124),(1024,1112),(1066,1096),(1070,1050),(1044,990),(982,936),(902,896),(848,868),(610,850)],True,8)
zc=gonfia([CO],BC)*.72;arc=lambda x,b,a:b+a*np.sqrt(np.maximum(0,1-((x-610)/474)**2))
bn=np.abs(Yc-arc(Xc,1040,44));zc=zc+16*(1-sm(24,34,bn))+10*np.exp(-((Yc-arc(Xc,1002,44))/7)**2)
BU2=[(x,float(arc(np.float32(x),1040,44))) for x in(196,290,392,500,610,720,828,930,1024)]
for x,y in BU2:zc=zc+bolla_(Xc,Yc,x,y,15,14,17)
for x,y,a,b,h in((330,960,60,24,-12),(880,952,50,26,-10)):zc=zc+h*np.exp(-((Xc-x)/a)**2-((Yc-y)/b)**2)
cc=np.clip((sfoca(zc.astype(np.float32),16)-zc)/12,0,1);vr=np.zeros_like(Xc)
for x,y0,y1,w in((420,880,1010,22),(300,960,1100,16),(760,880,1040,20),(960,980,1110,18),(560,900,1100,26)):vr=np.maximum(vr,.95*np.exp(-((Xc-x-5*np.sin(Yc/15))/w)**2)*sm(y0-10,y0+16,Yc)*(1-sm(y1-50,y1,Yc)))
vc=np.clip(sm(.80,1.2,rum(zc.shape,22,9)*.8+rum(zc.shape,6,17)*.45+rum(zc.shape,2.2,18)*.22+cc*1.1+vr*1.4*(.7+.3*rum(zc.shape,5,19))+sm(1060,1120,Yc)*.6)*.95,0,1)
CORS=pelle_unica(zc,BC,(RA,VD,lambda x,y:vc),.46,.55,.012,1.4,.022*rum(zc.shape,2,10)-.10*cc)
arcP=lambda b,x0=150,x1=1070,n=40:[(x0+(x1-x0)*i/n,float(arc(np.float32(x0+(x1-x0)*i/n),b,44))) for i in range(n+1)]
cors=nero(CO,18)+clip(CO,CORS+riga(arcP(1012),7,.05,.05,RA[0],0,6)+riga(arcP(1068),6,.05,.05,RA[0],0,-5)+hatch(arcP(1090,560),arcP(1070,560),44,5,.05,lo=.4,hi=1)+hatch([(990,944),(1046,1000),(1066,1050)],[(956,960),(1004,1008),(1024,1044)],16,6,.05,lo=.3,hi=1)
 +hatch(arcP(1012,640,1050),arcP(996,640,1040),34,4.4,.05,lo=.3,hi=1)+riga([(264,952),(330,938),(392,950)],6,.3,.5,RA[0],0,5)+riga([(836,946),(884,932),(934,948)],6,.3,.5,RA[0],0,5)+brush([(196,990),(236,952),(300,918)],10,.3,.5,'#fff0cc',.75))
def borchia(x,y,r,pal=OT):Q=cerchio(x,y,r,r,22);return ombra(el(x,y,r,r,0,120,10),9,.6,'b0',2,4)+nero(Q,7)+clip(Q,volume(Q,pal,(x,y),(r*1.05,r*1.05),26,6,.50))+brush(el(x,y,r*.55,r*.55,190,280,8),3.4,.3,.4,'#fff8dc',.95)+brush(el(x,y,r*.72,r*.72,10,100,8),2.6,.3,.3)
def bullone(x,y,r):return brush(el(x,y,r,r,-40,150,14),5,.3,.3)+brush(el(x,y,r,r,150,320,14),3,.3,.3,INK,.8)+brush(el(x,y,r*.55,r*.55,190,280,8),3.4,.3,.4,'#fff8dc',.95)+brush(el(x+3,y+4,r*1.25,r*1.25,0,110,10),4,.4,.4,INK,.45)
cors+=''.join(borchia(x,y,14,tra(OT,RA,.5)) for x,y in BU2)
def galletto(x,y,g,k=1):   # dado a farfalla
    Q=lambda P:[(x+k*(a*math.cos(g)-b*math.sin(g)),y+k*(a*math.sin(g)+b*math.cos(g))) for a,b in P];s=''
    for m in(-1,1):
        A=cr(Q([(m*5,-7),(m*13,-20),(m*24,-33),(m*38,-37),(m*46,-26),(m*41,-12),(m*27,-2),(m*9,5)]),True,6);c=Q([(m*28,-20)])[0];H=[Q([(m*31+math.cos(t)*7,-22+math.sin(t)*7)])[0] for t in np.linspace(0,6.283,16)]
        s+=ombra(Q([(m*46,-26),(m*41,-12),(m*27,-2),(m*9,5)]),10,.6,'b0',3,6)+nero(A,9)+clip(A,volume(A,OT,c,(26*k,24*k),34,7,.52)+hatch(Q([(m*45,-24),(m*40,-12),(m*26,-3)]),Q([(m*38,-24),(m*33,-14),(m*20,-7)]),9,3,0,lo=.4,hi=1)+brush(Q([(m*16,-19),(m*26,-30),(m*36,-33)]),3.2,.3,.4,'#fff8dc',.9))+f'<path d="{path(H)}" fill="#160c18" stroke="{INK}" stroke-width="3"/>'
    B=cr(Q([(-13,-9),(0,-14),(13,-9),(14,9),(0,15),(-14,9)]),True,5);V=cerchio(*Q([(0,-1)])[0],6*k,6*k,14);return s+nero(B,9)+clip(B,volume(B,OT,(x,y),(17*k,17*k),30,6,.5))+nero(V,5)+clip(V,volume(V,RA,(x,y-2),(7*k,7*k),14,5,.5))+brush(Q([(-8,-8),(0,-11)]),3,.3,.3,'#fff8dc')
cors+=galletto(BU2[2][0],BU2[2][1]+3,-.34,1.02)+galletto(BU2[6][0],BU2[6][1]+3,.42,1.02)
# collare: due giri di ottone tra casco e spalla
def giro(cy,rx,ry,w,seme,pal=OT):
    T=Tubo(el(610,cy,rx,ry,184,-4,30),[w]*31,nodi=.02,seme=seme);c=T.pelle(lambda t:tra(pal,VD,.55*max(0,math.sin(t*19+seme))**2),80,8,.47);return nero(T.giro(),13)+clip(T.giro(),c+(T.tratti(60,4.6,.35,.85) if pal is OT else '')+brush(T.r(.28,.06,.42,16),4,.3,.5,'#fff6d0',.85))
collare=ombra(el(610,880,250,40,170,10),30,.6,'b1',0,16)+giro(884,254,36,40,2)+giro(848,240,34,34,5,RA)
for i in range(9):g=math.radians(170-i*20);x,y=610+math.cos(g)*254,884+math.sin(g)*36;collare+=brush([(x-2,y-17),(x+1,y),(x-1,y+16)],5,.1,.1)
# ═══ TUBO DELL'ARIA: tagliato. Dal taglio hanno ricominciato a respirare dei funghi ═══
TP=[(392,372),(330,306),(254,252),(172,240),(110,284),(92,364),(104,436),(134,494)];TT_=Tubo(TP,[56,58,58,58,58,58,58,60],nodi=.03,seme=3)
def tela():
    c=TT_.pelle(lambda t:tra(TL,VD,.5*max(0,math.sin(t*23))**3),90,8,.47);n=30
    for i in range(n):   # la spira di filo sotto la tela
        t=(i+.5)/n;P=[TT_.p(t-.012+.024*abs(k-.5)*0+.014*math.sin(k*3.14),k) for k in(0,.2,.4,.6,.8,1)];c+=brush(P,5.4,.1,.1)+brush([(x-3,y-2) for x,y in P[:4]],3,.2,.6,TL[0],.8)
    return nero(TT_.giro(),14)+clip(TT_.giro(),c+TT_.tratti(80,5,.3,.9))+brush(TT_.r(.2,.30,.62,14),5,.3,.5,'#fff6dc',.7)
FLU=('#f4ffb8','#9cc23e','#20381e')
def lamelle(cx,cy,rx,ry,n,c0,c1):return ''.join(brush([(cx+math.cos(a)*rx*.18,cy+math.sin(a)*ry*.1),(cx+math.cos(a)*rx*.97,cy+math.sin(a)*ry*.97)],2.6,.1,.1,c0 if i%2 else c1,.9) for i,a in enumerate(np.linspace(0,6.283,n,endpoint=False)))
def funghetto(P,w,h,g,seme,pal=FLU,gambo=('#f6f2d0','#a8a878','#2a2c34')):   # gambo che nasce dal buio, cappello con le lamelle sotto
    R=random.Random(seme);x,y=P[-1];c=math.cos(g);s_=math.sin(g);L=lambda a,b:(x+a*c-b*s_,y+a*s_+b*c)
    s=tubo(P,[w*.40]+[w*.26]*(len(P)-2)+[w*.30],gambo,8,seme,9,2.8,.05,14)
    SO=[L(math.cos(t)*w,math.sin(t)*w*.27+2) for t in np.linspace(0,6.283,30)];CA_=cr([L(-w,2),L(-w*.94,-h*.42),L(-w*.55,-h*.86),L(0,-h),L(w*.55,-h*.84),L(w*.95,-h*.40),L(w,2),L(w*.6,w*.16),L(0,w*.20),L(-w*.6,w*.16)],True,7)
    s+=nero(SO,8)+f'<path d="{path(SO)}" fill="{pal[2]}"/>'+clip(SO,''.join(brush([L(math.cos(a)*w*.2,math.sin(a)*w*.05),L(math.cos(a)*w,math.sin(a)*w*.27+2)],2.2,.1,.1,pal[0] if i%2 else pal[1],.85) for i,a in enumerate(np.linspace(.05,3.1,17))))
    bd=[L(a*w*(1.02+.03*math.sin(a*9+seme)),3+w*.05*math.sin(a*7+seme*2)-(1-a*a)*w*.12+R.uniform(-1.2,1.2)) for a in np.linspace(1,-1,13)]
    CT=cr([L(-w*.97,-h*.36),L(-w*.74,-h*.66),L(-w*.40,-h*.80),L(-w*.13,-h*.98),L(w*.10,-h*1.0),L(w*.36,-h*.82),L(w*.74,-h*.64),L(w*.97,-h*.34)]+bd,True,6);ap=L(0,-h*.96)
    def pc(x,y):d=min(1,math.hypot((x-ap[0])/(w*1.25),(y-ap[1])/(h*1.05)));return tra(tra(('#8a9a4a','#4c5a2a','#1a2018'),pal,min(1,d/.38)),('#fbffd6','#c8e86a','#46602c'),max(0,(d-.62)/.38))
    s+=nero(CT,8)+clip(CT,volume(CT,pc,L(0,-h*.4),(w*1.08,h*.86),50,12,.54,.40)+''.join(brush([L(a*w*.98,-(1-a*a)*w*.10),L(a*w*.90,-h*.34),L(a*w*.62,-h*.60*(1+.2*(1-a*a)))],2.5,.1,.8,'#2c3c1c',.9)+brush([L(a*w*.98+2.4,-(1-a*a)*w*.10),L(a*w*.90+2,-h*.32)],1.8,.1,.8,'#fbffdc',.8) for a in np.linspace(-.93,.93,13))+hatch([L(w*.97,-h*.34),L(w*.70,-h*.68)],[L(w*.80,-h*.32),L(w*.54,-h*.60)],7,2.6,.05,lo=.4,hi=1)+brush([L(-w*.62,-h*.52),L(-w*.44,-h*.70)],4.4,.3,.4,'#ffffff',.9)+f'<ellipse cx="{L(-w*.30,-h*.5)[0]:.1f}" cy="{L(-w*.30,-h*.5)[1]:.1f}" rx="2.6" ry="2" fill="#fff" opacity=".9"/>')
    return s
fine=[(136+math.cos(t)*31*.93+math.sin(t)*4,498+math.sin(t)*13-math.cos(t)*10) for t in np.linspace(0,6.283,26)];tubo_a=tela()+nero(fine,10)+f'<path d="{path(fine)}" fill="#0c0a14"/>'
R=random.Random(4)
for i in range(15):a=3.14-i*.224;x,y=136+math.cos(a)*29,498+math.sin(a)*13-math.cos(a)*10;l=R.uniform(8,20);d=R.uniform(-6,6);tubo_a+=brush([(x,y-6),(x+d*.4,y+l*.5),(x+d,y+l)],6.4,.05,.6)+brush([(x,y-6),(x+d*.4,y+l*.5),(x+d,y+l*.86)],3.4,.05,.6,TL[0] if i%3 else TL[1])
TUB0=tubo_a;tubo_a+=funghetto([(126,500),(106,536),(70,544),(44,520)],38,46,-.42,1)+funghetto([(148,494),(170,526),(196,526),(210,492)],26,33,.26,4)+funghetto([(136,500),(130,566),(146,616),(174,622),(186,596)],42,54,.10,2)+funghetto([(130,500),(112,572),(88,608),(68,596)],23,30,-.55,3)+funghetto([(142,500),(150,528),(158,544),(160,540)],11,14,.3,5)+funghetto([(122,502),(114,524),(104,570),(96,556)],9,12,-.3,6)
att=Tubo([(414,394),(372,350),(338,316)],[86,80,74],seme=2);ATT=nero(att.giro(),14)+clip(att.giro(),att.pelle(lambda t:tra(OT,VD,.35),26,8,.48)+att.tratti(22,5,.3,.9)+''.join(brush([att.p(t,k) for k in(0,.25,.5,.75,1)],7,.05,.05) for t in(.34,.62,.90)));tubo_a+=ATT
# ═══ OBLO' IN ALTO: l'altro occhio e' salito fin qui ═══
def globo(x,y,r,ir,gx,gy,seme,vene=16):
    R=random.Random(seme);C=cerchio(x,y,r,r,30);ix,iy=x+gx*r*.42,y+gy*r*.42;s=nero(C,8)+clip(C,volume(C,('#fff6e2','#d2b8a4','#5a3a54'),(x,y),(r*1.05,r*1.05),40,7,.54)+''.join(brush([(x+math.cos(a)*r,y+math.sin(a)*r),(x+math.cos(a+.2)*r*.74,y+math.sin(a+.2)*r*.74),(x+math.cos(a+.05)*r*.52,y+math.sin(a+.05)*r*.52)],r*.09,.05,.9,'#a8303a',.85) for a in [R.uniform(0,6.28) for _ in range(vene)]))
    return s+iride(ix,iy,r*.50,ir)
def iride(x,y,r,ir=('#ffc65a','#b8541c')):
    return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r*1.14:.1f}" fill="{INK}"/><circle cx="{x:.1f}" cy="{y:.1f}" r="{r:.1f}" fill="{ir[0]}"/>'+''.join(brush([(x+math.cos(a)*r*.98,y+math.sin(a)*r*.98),(x+math.cos(a)*r*.5,y+math.sin(a)*r*.5)],r*.17,.05,.8,ir[1] if i%2 else '#fff0b0',.9) for i,a in enumerate(np.arange(0,6.28,.33)))+f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r*.42:.1f}" fill="#0a0610"/><ellipse cx="{x-r*.36:.1f}" cy="{y-r*.38:.1f}" rx="{r*.24:.1f}" ry="{r*.17:.1f}" fill="#fff"/>'
acqua=lambda I,g,x,y,a,b:f'<path d="{path(I)}" fill="#0c1a18"/>'+clip(I,sf(x,y,a,b,g,.75,2)+sf(x-a*.3,y+b*.3,a*.5,b*.4,'#c8e060',.35,1))
alto=nero(TI,6)+acqua(TI,'#7fae3c',556,296,64,34)+clip(TI,f'<path d="{path(TI)}" fill="none" stroke="#050a0c" stroke-width="16" opacity=".6" filter="url(#b0)"/>'+globo(566,292,33,('#ffc65a','#b8541c'),-.10,.55,3)+brush([(484,268),(520,273),(556,269),(596,273),(630,268)],4.4,.1,.1,'#e4f6b0',.75)+''.join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="none" stroke="#e4f6b0" stroke-width="2.4" opacity=".85"/>' for x,y,r in((506,292,6),(520,306,4),(616,290,5),(610,308,3.4))))+cerchione(TO,TI,556,290,92,60,24,11)+brush(el(556,290,64,36,196,246),7,.4,.5,'#f0ffe0',.75)+''.join(borchia(556+math.cos(g)*92,290+math.sin(g)*60,8) for g in(-2.9,-2.2,-1.57,-.94,-.25))
# ═══ LO STRAPPO nel rame, e i coprini che si sciolgono in inchiostro ═══
SX,SY,SG=778,306,.42;SL=lambda a,b:(SX+a*math.cos(SG)-b*math.sin(SG),SY+a*math.sin(SG)+b*math.cos(SG))
buco=[SL(math.cos(t)*74*(1+.07*math.sin(3*t)),math.sin(t)*30*(1+.1*math.sin(4*t+1))) for t in np.linspace(0,6.283,40)]
def petalo(t,l,w,seme):   # lembo di rame piegato in fuori
    a=(math.cos(t),math.sin(t));B0=SL(math.cos(t-w)*74,math.sin(t-w)*30);B1=SL(math.cos(t+w)*74,math.sin(t+w)*30);M=SL(a[0]*74+a[0]*l*.9,a[1]*30+a[1]*l*.7-l*.42);P=cr([B0,((B0[0]*.5+M[0]*.5)+4,(B0[1]*.5+M[1]*.5)-5),M,((B1[0]*.5+M[0]*.5)-3,(B1[1]*.5+M[1]*.5)-3),B1,SL(a[0]*62,a[1]*24)],True,7);c=((B0[0]+B1[0]+M[0])/3,(B0[1]+B1[1]+M[1])/3)
    return nero(P,10)+clip(P,volume(P,tra(RA,('#ffd9a4','#c0704a','#3a1a2a'),.6),c,(l*.9,l*.7),30,6,.52)+hatch([B1,M],[((B1[0]+c[0])/2,(B1[1]+c[1])/2),c],8,3.4,.05,lo=.4,hi=1)+riga([B0,c,M],4,.2,.7,'#ffe8c0',-2,-3))
dietro=''.join(petalo(t,l,w,i) for i,(t,l,w) in enumerate(((-2.7,34,.30),(-2.0,44,.32),(-1.25,38,.30),(-.5,46,.34))));davanti=''.join(petalo(t,l,w,i+9) for i,(t,l,w) in enumerate(((.25,34,.30),(2.95,32,.30),(1.0,26,.32),(2.25,30,.34),(1.62,22,.28))))
def coprino(bx,by,g,H0,hc,wc,seme,gio=0):   # gio: ancora chiuso, tutto crema, niente inchiostro
    R=random.Random(seme);c,s_=math.cos(g),math.sin(g);L=lambda a,b:(bx+a*c+b*s_,by+a*s_-b*c);inv=lambda x,y:((x-bx)*s_-(y-by)*c-H0)/hc
    s=tubo([L(0,-26),L(-wc*.05,H0*.3),L(0,H0+hc*.3)],[wc*.62,wc*.50,wc*.40],('#fbf4e2','#bba9a6','#33244a'),9,seme,16,3,.04,20)
    an=L(0,H0*.45);s+=brush([L(-wc*.26,H0*.42),L(0,H0*.34),L(wc*.26,H0*.42)],7,.1,.1)+brush([L(-wc*.25,H0*.46),L(0,H0*.38),L(wc*.22,H0*.45)],3.6,.1,.3,'#fff8e6')
    G0=L;L=lambda a,b:G0(a,H0+b)
    SO=[L(math.cos(t)*wc*.98,math.sin(t)*wc*.20+2) for t in np.linspace(0,6.283,30)];s+=nero(SO,9)+f'<path d="{path(SO)}" fill="#0c0714"/>'+clip(SO,''.join(brush([L(math.cos(a)*wc*.3,math.sin(a)*-wc*.06),L(math.cos(a)*wc,math.sin(a)*-wc*.2)],2,.1,.1,'#6a5a86',.8) for a in np.linspace(.1,3.05,19)))
    sotto=[];n=13
    for i in range(n+1):a=1-2*i/n;sotto.append(L(a*wc*1.03,(-1.0 if i%2 else .5)*hc*.030*R.uniform(.6,1.5)-math.sqrt(max(0,1-a*a))*wc*.17))
    Q=cr([L(-wc*1.0,hc*.14),L(-wc*.95,hc*.34),L(-wc*.80,hc*.62),L(-wc*.50,hc*.88),L(0,hc),L(wc*.50,hc*.88),L(wc*.80,hc*.62),L(wc*.95,hc*.34),L(wc*1.0,hc*.14)]+sotto,True,6)
    CH=('#fbf2da','#c4aa98','#3a2444');BR=('#d6a878','#8a5a48','#2a1230');RS=('#dca8ae','#86546c','#241030')
    pal=lambda x,y:(lambda t:tra(tra(RS,CH,.35),CH,t/.3) if gio and t<.30 else tra(IN,RS,(t-.09)/.13) if t<.22 else tra(RS,CH,(t-.22)/.16) if t<.66 else tra(CH,BR,(t-.74)/.24))(inv(x,y))
    s+=nero(Q,12)+clip(Q,volume(Q,pal,L(0,hc*.42),(wc*1.04,hc*.66),70,12,.49));sc=''
    kk=max(.62,wc/66)
    for b in np.linspace(.90,.30,int(15*kk+4)):   # ciuffi di pelle che si arricciano in fuori, mai in fila
        w=wc*math.sqrt(max(.03,1-((b-.12)/.90)**2.4))*.97
        for j in range(int(9*kk+2)):
            a=R.uniform(-.98,.98)
            if R.random()<.30:continue
            x0=a*w;d=wc*R.uniform(.05,.13);h=hc*R.uniform(.045,.085);bb=(b+R.uniform(-.03,.03))*hc-(1-a*a)*wc*.12;o=a*.8;P=[L(x0-d,bb+h*.3),L(x0-d*.3+o*h*.3,bb-h*.55),L(x0+o*h,bb-h*1.0),L(x0+d*.5+o*h*.4,bb-h*.35),L(x0+d,bb+h*.35)];cc_=pal(*L(x0,bb));sc+=f'<path d="{path(cr(P,True,4))}" fill="{tinta(cc_,.80)}"/>'+brush(P[:3],3.4*kk,.4,.1)+brush(P[2:],2.8*kk,.1,.5)+brush([(u-1,v-3) for u,v in(P[0],P[1])],2.4*kk,.3,.5,'#fffaf0',.7)
    s+=clip(Q,sc+hatch([L(wc,hc*.2),L(wc*.8,hc*.62),L(wc*.4,hc*.92)],[L(wc*.72,hc*.2),L(wc*.58,hc*.58),L(wc*.26,hc*.84)],int(hc/8),4,.05,lo=.3,hi=1)+''.join(brush([L(a*wc,hc*.02-math.sqrt(1-a*a)*wc*.15),L(a*wc*.97,hc*R.uniform(.10,.20)-math.sqrt(1-a*a)*wc*.12)],3.4,.05,.7) for a in np.linspace(-.92,.92,13))+brush([L(-wc*.70,hc*.40),L(-wc*.60,hc*.62),L(-wc*.38,hc*.82)],7*wc/66,.3,.5,'#fffbe8',.75))
    for a,l in () if gio else ((-.86,1.0),(-.42,.62),(-.05,1.25),(.34,.8),(.78,1.1)):x,y=L(a*wc,-math.sqrt(1-a*a)*wc*.16);l*=wc*.52;s+=goccia([(x,y-8),(x+1,y+l*.4),(x,y+l)],[wc*.17,wc*.10,wc*.19])
    return s
cop=coprino(828,340,.62,46,112,40,5)+coprino(728,300,-.34,34,84,31,6)+coprino(774,312,.07,70,176,64,4)
def rivolo(P,W):return goccia(P,W)
inch=''.join(rivolo(P,W) for P,W in(([(716,300),(706,342),(712,392),(706,430)],[16,11,9,17]),([(792,336),(800,392),(794,462),(800,540)],[22,14,11,21]),([(846,372),(862,414),(864,462)],[18,11,18]),([(752,326),(758,360),(756,386)],[18,11,16])))
# ═══ OBLO' DI LATO: si e' aperto da dentro ═══
def disco(cx,cy,rx,ry,g):
    P=lambda a,b,n=44:[(cx+math.cos(t)*a*math.cos(g)-math.sin(t)*b*math.sin(g),cy+math.cos(t)*a*math.sin(g)+math.sin(t)*b*math.cos(g)) for t in np.linspace(0,6.283,n)];E=P(rx,ry);I=P(rx*.62,ry*.80);D=[(x+13,y+5) for x,y in E]
    s=nero(D,13)+f'<path d="{path(D)}" fill="{OT[1]}"/>'+clip(D,hatch([(x+13,y+5) for x,y in E[-14:]+E[:16]],E[-14:]+E[:16],34,4,0,lo=.7,hi=1))
    s+=nero(E,9)+clip_e(E,I,volume(E,lambda x,y:tra(OT,VD,.25+.3*math.sin(y*.05)),(cx,cy),(rx*1.1,ry*1.1),60,9,.50))+nero(I,6)+f'<path d="{path(I)}" fill="#12302c"/>'+clip(I,sf(cx-6,cy-30,rx*.4,ry*.4,'#7fb08a',.6,1)+''.join(brush(L_,3,.05,.6,'#dff4e0',.9) for L_ in([(cx+4,cy+8),(cx-6,cy-26),(cx-18,cy-60)],[(cx+4,cy+8),(cx+14,cy-20),(cx+20,cy-34)],[(cx+4,cy+8),(cx+2,cy+40),(cx-8,cy+74)],[(cx+4,cy+8),(cx-14,cy+20),(cx-26,cy+22)],[(cx-6,cy-26),(cx+8,cy-50)]))+brush([(cx-14,cy-54),(cx-17,cy-20),(cx-14,cy+10)],5,.4,.4,'#ffffff',.55))
    return s
porta=disco(992,556,48,100,.05)
cern=nero(cr([(916,528),(950,524),(958,540),(956,580),(946,594),(914,590)],True,5),9)+clip(cr([(916,528),(950,524),(958,540),(956,580),(946,594),(914,590)],True,5),volume(cr([(916,528),(950,524),(958,540),(956,580),(946,594),(914,590)],True,5),OT,(936,558),(26,38),30,6,.46)+brush([(918,548),(956,546)],4,.1,.1)+brush([(918,570),(956,570)],4,.1,.1))
lato=nero(LI_,6)+acqua(LI_,'#6f9a38',862,600,30,70)+clip(LI_,f'<path d="{path(LI_)}" fill="none" stroke="#050a0c" stroke-width="24" opacity=".6" filter="url(#b0)"/>')+cerchione(LO,LI_,868,560,50,112,30,12)
# la mano: dita di morto. crosta nera spaccata su carne bianca, nocche d'osso, unghie cresciute per mesi; un anello che non si sfila piu'
BD=(780,400,1130,820);Xd,Yd=campo(BD)
DR=cr([(836,522),(862,498),(898,492),(932,498),(956,526),(962,562),(956,598),(934,622),(904,640),(868,646),(838,622)],True,8)
DD=[([(880,604),(894,642),(892,682),(880,708),(856,734),(838,752)],(44,40,30,35,24,14)),([(896,602),(944,604),(980,610),(1004,622),(1024,646)],(32,33,24,28,21)),([(900,578),(960,570),(1004,560),(1036,566),(1062,588),(1072,606),(1076,634)],(34,37,26,33,22,26,13)),([(900,546),(958,530),(1004,508),(1036,504),(1068,518),(1084,536),(1094,564)],(34,39,27,35,23,27,13)),([(900,518),(944,492),(984,466),(1012,458),(1042,466),(1060,482),(1076,510)],(34,37,26,33,22,26,13))]
TD=[Tubo(P,W,seme=i+3,nodi=.03) for i,(P,W) in enumerate(DD)];PUN=[cerchio(*T.p(.985,.5),W[-1]*.54,W[-1]*.54,18) for T,(P,W) in zip(TD,DD)];zd=gonfia([DR],BD)*1.05;tip=np.zeros_like(Xd);noc=np.zeros_like(Xd)
for i,(T,(P,W),pu) in enumerate(zip(TD,DD,PUN)):
    v=gonfia([T.giro()]+([pu] if i!=1 else []),BD)*1.08
    for j in((1,3) if i==1 else (1,3,5) if i else (1,3)):x,y=P[j];r=W[j]*.5;v=np.where(v>0,v+bolla_(Xd,Yd,x-2,y-2,r,r*.86,6),v);noc=np.maximum(noc,np.exp(-((Xd-x)**2+(Yd-y)**2)/(r*r*.55)))
    zd=np.maximum(zd,v);x,y=P[-1];tip=np.maximum(tip,(1-sm(8,34,np.hypot(Xd-x,Yd-y)))*(v>0)*(i!=1))
for P,_ in DD[1:]:   # tendini tirati sul dorso
    zd=zd+cresta(Xd,Yd,[P[1],((P[1][0]+862)/2,(P[1][1]*.7+570*.3)),(850,P[1][1]*.45+570*.55)],6,5)*sm(846,884,Xd)*(Xd<P[1][0]+4)
kd=crepe(Xd,Yd,17,3)+1.3*rum(Xd.shape,2.4,8);spac=np.exp(-(np.maximum(0,kd)/2.1)**2)*np.clip(.35+noc*1.1+.5*rum(Xd.shape,16,9),0,1)*(1-tip);zd=zd-3.4*spac;buio=1-sm(846,892,Xd-.18*(Yd-560))
DITA=pelle_unica(zd,BD,(('#a79ab0','#443a54','#0f0918'),('#fff4dc','#cdae9e','#4a2c44'),lambda x,y:np.clip(tip*.95+spac*1.15+.10*rum(x.shape,9,3),0,1)),.49,.60,.013,1.0,-.40*np.clip(buio,0,1)*(Yd<650)-.05*spac+.04*noc)
VIA=[(1200,300),(868,300)]+el(868,560,31,93,-90,-222,20)+[(842,650),(796,700),(780,830),(1200,830)]
def artiglio(T,l,w,g):   # unghia lunga, curva, scheggiata: nasce da sotto la pelle della punta
    a,b=T.p(.90,.5),T.p(1,.5);d=math.dist(a,b);f=((b[0]-a[0])/d,(b[1]-a[1])/d);e=lambda u,n:(b[0]+f[0]*u-f[1]*(n+g*(u/l)**2*(u>0)),b[1]+f[1]*u+f[0]*(n+g*(u/l)**2*(u>0)))
    Q=cr([e(-7,-w*.42),e(4,-w*.52),e(l*.5,-w*.44),e(l*.88,-w*.22),e(l*1.0,w*.02),e(l*.86,w*.12),e(l*.80,w*.26),e(l*.4,w*.46),e(4,w*.52),e(-7,w*.42)],True,5);return nero(Q,6.5)+clip(Q,volume(Q,('#e6d2a0','#86664c','#221018'),e(l*.36,0),(l*.62,w*.7),22,5,.46)+hatch([e(2,-w*.1),e(l*.7,0)],[e(2,w*.5),e(l*.7,w*.3)],6,2.4,0,lo=.5,hi=1)+brush([e(0,-w*.24),e(l*.45,-w*.22),e(l*.8,-w*.06)],2.8,.2,.6,'#fff2cc',.9))+brush([e(-4,-w*.56),e(1,-w*.1),e(-3,w*.56)],4.4,.2,.2)
dita=''.join(ombra([T.p(t,.8) for t in(.35,.6,.85,1)],20,.6,'b0',3,13) for T in TD[1:])+ombra([TD[0].p(t,.7) for t in(.3,.6,.85,1)],20,.55,'b0',8,10)+nero(DR,12)
for i,(T,pu) in enumerate(zip(TD,PUN)):dita+=nero(T.giro(),11)+(nero(pu,11) if i!=1 else '')
dita+=clip(DR,DITA)
for i,T in enumerate(TD):
    A_,B_=T.A[int(len(T.A)*.17):],T.B[int(len(T.B)*.17):];dita+=(artiglio(T,(30,0,24,29,25)[i],(14,0,14,14,14)[i],(-3,0,5,6,5)[i]) if i!=1 else '')
    dita+=brush(A_,10,.25,.02,INK,1,0)+brush(B_,10,.25,.02,INK,1,0)+(nero(PUN[i],8)+clip(PUN[i],DITA) if i!=1 else '')+clip(T.giro(),DITA+T.tratti(26,4,.25,.8,.16,.97))
    for t in((.42,.50,.58) if i==1 else (.50,.56) if i==0 else (.455,.50,.545,.80,.85)):   # pieghe sulle nocche
        dita+=riga([T.p(t+.012,.12),T.p(t-.012,.48),T.p(t+.012,.84)],3.8,.35,.35,'#e2d2dc',-1,-3,op=.7)
    if i==2:   # la fede
        AQ=cr([T.p(.265,-.10),T.p(.262,.5),T.p(.265,1.10),T.p(.335,1.12),T.p(.342,.5),T.p(.335,-.12)],True,5);dita+=ombra([T.p(.36,.1),T.p(.36,.95)],7,.6,'b0',2,2)+nero(AQ,6.5)+clip(AQ,volume(AQ,('#fff0a0','#d08e24','#4a2412'),T.p(.30,.42),(15,22),24,5,.54)+brush([T.p(.285,.1),T.p(.283,.6)],3,.3,.4,'#fffbe0',.95))
        for k in(-.02,1.02):x,y=T.p(.245,k);dita+=clip(T.giro(),sf(x,y,9,7,'#120a1e',.5,0))
T=TD[1];x,y=T.p(1,.5);g=math.atan2(T.p(1,.5)[1]-T.p(.94,.5)[1],T.p(1,.5)[0]-T.p(.94,.5)[0]);M_=lambda a,b,n=22:[(x+math.cos(t)*a*math.cos(g)-math.sin(t)*b*math.sin(g),y+math.cos(t)*a*math.sin(g)+math.sin(t)*b*math.cos(g)) for t in np.linspace(0,6.283,n)]   # il mignolo si e' spezzato: dentro e' bianco come un fungo, ma con l'osso
SPZ=[(a+R.uniform(-1.4,1.4),b+R.uniform(-1.4,1.4)) for R in(random.Random(3),) for a,b in M_(7.5,12.5)];dita+=nero(SPZ,8)+clip(SPZ,volume(SPZ,('#fff8e4','#d8b8a6','#6a3a50'),(x,y),(9,14),24,5,.55))+nero(M_(2.8,5),4.5)+f'<path d="{path(M_(2.8,5))}" fill="#e8d8b0"/><path d="{path(M_(1.3,2.4))}" fill="#3a1020"/>'+goccia([(x+1,y+10),(x+2,y+26),(x+1,y+40)],[9,6,11])
dita=clip(VIA,dita)
# ═══ LA FACCIA: carne di fungo, spinta fuori dall'oblo' ═══
AN=math.radians(-4);q=lambda a,b:(554+a*math.cos(AN)-b*math.sin(AN),584+a*math.sin(AN)+b*math.cos(AN));qq=lambda L:[q(a,b) for a,b in L]
FA=cr(qq([(-6,-204),(62,-198),(124,-166),(172,-112),(196,-40),(206,36),(196,104),(166,164),(120,206),(60,236),(0,244),(-62,236),(-122,206),(-168,162),(-198,100),(-208,30),(-198,-44),(-172,-116),(-128,-168),(-68,-198)]),True,8)
BF=(330,370,780,850);X,Y=campo(BF);U=(X-554)*math.cos(AN)+(Y-584)*math.sin(AN);V=-(X-554)*math.sin(AN)+(Y-584)*math.cos(AN)
z=gonfia([FA],BF)*.74;D=lambda a,b,ra,rb,h:h*np.sqrt(np.maximum(0,1-((U-a)/ra)**2-((V-b)/rb)**2));N_=lambda a,b,ra,rb,h:h*np.exp(-((U-a)/ra)**2-((V-b)/rb)**2);K=lambda L,w,h:cresta(U,V,L,w,h)
z=z-N_(-92,-40,60,42,26)-N_(94,-40,66,56,34 if FASE==4 else 20)+(0 if FASE==4 else D(94,-40,54,42,38))+D(-92,-42,58,42,36)
z=z+K([(-4,-116),(0,-70),(4,-10)],27,30)+D(6,26,46,42,46)+D(-34,40,26,22,22)+D(44,40,26,22,22)
z=z+D(-140,38,58,44,24)+D(146,38,56,44,22)-N_(-126,112,44,46,26)-N_(134,112,42,46,26)
z=z-K([(-58,46),(-82,80),(-96,124)],13,15)-K([(66,46),(90,80),(104,124)],13,15)-K([(-178,-20),(-140,2),(-96,14),(-52,0)],11,9)
z=z+K([(-170,-78),(-120,-104),(-60,-104),(-24,-88)],24,16)+K([(24,-92),(64,-112),(130,-118),(178,-92)],24,16)   # l'arcata, da cui pendono gli aculei
BRA=[([(-186,30),(-184,62),(-170,96),(-146,122)],11),([(-163,28),(-159,62),(-144,94),(-120,116)],13),([(-139,32),(-133,62),(-118,88),(-98,104)],11)]   # tre branchie aperte nella guancia: ha imparato a respirare sotto
BRA=BRA if FASE==4 else [(L,w*.55) for L,w in BRA[1:]] if FASE==3 else []
for L,w in BRA:z=z+K([(a-7,b-5) for a,b in L],8,8)+K([(a+9,b+5) for a,b in L],7,7)-K(L,8,15)
kr=crepe(X,Y,31,11);zona=np.clip(sm(-120,-150,V)+D(-146,40,64,48,1)*1.4+D(150,42,62,48,1)*1.4+sm(150,190,np.abs(U))*.8,0,1);zona=zona*(1-np.clip(sum((K(L,18,1) for L,_ in BRA),0*U),0,1))*(1 if FASE>2 else .55);fes=np.exp(-(kr/2.3)**2)*zona;z=z-6*fes
sangue=np.exp(-((U+92)/86)**2-((V+30)/54)**2)
K_=np.clip(.22*rum(X.shape,18,5)+np.exp(-((U-94)/80)**2-((V+36)/70)**2)*.62+sm(170,212,np.hypot(U,V*.86))*.55+fes*.5,0,1)
PELLE=pelle_unica(z,BF,(FU,FB,lambda x,y:K_),.47,.58,.013,1.3,.02*rum(X.shape,3,8)-.20*fes)
G=PELLE;PF=FU[0];rg=lambda L,w,a=.3,b=.5,c=PF,dx=-3,dy=-5:riga(qq(L),w,a,b,c,dx,dy)
# attorno all'occhio vero e' rimasta un po' di pelle d'uomo
G+=sf(*q(-92,-20),84,46,'#d8705e',.38,1)+sf(*q(-92,-66),70,18,'#6a2c4a',.45,1)+sf(*q(-92,0),66,14,'#7a2c44',.45,0)+sf(*q(6,36),46,26,'#a8506a',.28,1)+sf(*q(-128,112),46,40,'#3a2250',.40,1)+sf(*q(136,112),46,44,'#24163c',.55,1)+sf(*q(94,-42),92,70,'#2c1840',.25,2)
# vene di marcio sotto la pelle: partono tutte dall'occhio perso
def vena(a,b,g,l,w,R,n=0):
    P=[(a,b)]
    for _ in range(6):g+=R.uniform(-.26,.26);a+=math.cos(g)*l/6;b+=math.sin(g)*l/6;P.append((a,b))
    s=brush(qq(P),w+4,.02,.9,'#6a4470',.30,0,mn=.03)+brush(qq(P),w*.72,.02,.9,'#2c1238',.80,0,mn=.03)
    for t in((2,4) if n<2 else ()):s+=vena(*P[t],g+R.choice((-1,1))*R.uniform(.5,.95),l*R.uniform(.42,.6),w*.62,R,n+1)
    return s
rv=random.Random(22);G+=''.join(vena(94+math.cos(math.radians(g))*58,-42+math.sin(math.radians(g))*56,math.radians(g),l,w,rv) for g,l,w in (() if FASE<3 else ((-128,112,6),(-104,96,7),(-74,88,6),(-150,96,5),(30,100,6),(62,112,7),(96,96,5),(6,80,5))))
# branchie
for L,w in BRA:
    C_=cr(L,False,16);n=len(C_);O=[];I_=[]
    for i,(a,b) in enumerate(C_):
        u=C_[min(n-1,i+1)];v=C_[max(0,i-1)];d=math.dist(u,v) or 1;h=w*1.05*math.sin(math.pi*i/(n-1))**.8;O.append((a-(u[1]-v[1])/d*h*.30,b+(u[0]-v[0])/d*h*.30));I_.append((a+(u[1]-v[1])/d*h*.70,b-(u[0]-v[0])/d*h*.70))
    Q=qq(O+I_[::-1]);G+=f'<path d="{path(qq([(a-3.4,b+2) for a,b in O]),False)}" fill="none" stroke="#5a2038" stroke-width="7" opacity=".45" filter="url(#b0)"/>'+nero(Q,5.6)+f'<path d="{path(Q)}" fill="#20050f"/>';fr=''
    for i in range(1,n-1):
        t=i/(n-1);e=(I_[i][0]-O[i][0],I_[i][1]-O[i][1]);k=.62+.16*math.sin(i*2.3);P=[I_[i],(I_[i][0]-e[0]*k*.5,I_[i][1]-e[1]*k*.5+1.4),(I_[i][0]-e[0]*k,I_[i][1]-e[1]*k+3.4)];fr+=brush(qq(P),2.7,.02,.6,('#8c2438','#c4485a','#ea8a86')[i%3],1,0,mn=.2)
    G+=clip(Q,fr+brush(qq([(a+1.5,b) for a,b in O]),5,.2,.2,'#12030a',.75,0))+brush(qq([(a+3.4,b-1.2) for a,b in I_[2:-2]]),4.4,.35,.45,'#fff4de',.95,0)+brush(qq([(a+7.5,b+.5) for a,b in I_[5:-5]]),2.6,.4,.5,'#9a6a70',.6,0)
# occhio d'uomo
A=cr(qq([(-148,-34),(-124,-58),(-92,-68),(-60,-60),(-38,-36),(-62,-18),(-94,-10),(-126,-18)]),True,8);ex,ey=q(-88,-40)
R=random.Random(9);oc=f'<path d="{path(A)}" fill="#f4e4cc"/>'+sf(*q(-92,-60),60,12,'#4a2844',.6,0)+sf(*q(-44,-36),12,12,'#c8606a',.7,0)+''.join(brush([q(-92+math.cos(a)*58,-38+math.sin(a)*32),q(-92+math.cos(a+.16)*44,-38+math.sin(a+.16)*24),q(-92+math.cos(a+.02)*31,-38+math.sin(a+.02)*18)],3.4,.05,.9,'#b02c38',.9) for a in [R.uniform(0,6.28) for _ in range(20)])+iride(ex,ey,21)
G+=nero(A,8)+clip(A,oc)+brush(qq([(-152,-32),(-126,-59),(-92,-69),(-58,-61),(-34,-34)]),11,.15,.15)+brush(qq([(-146,-33),(-124,-17),(-94,-9),(-62,-17),(-38,-35)]),6,.2,.3)
G+=rg([(-156,-46),(-128,-74),(-92,-83),(-56,-74),(-30,-48)],5.5,.3,.5,PF,0,-4)+rg([(-142,-10),(-104,6),(-66,2),(-40,-14)],6.5,.3,.5,PF,0,6)+rg([(-134,12),(-100,22),(-64,16)],5,.3,.6,PF,0,6)+brush(qq([(-120,-15),(-92,-8),(-66,-15)]),3.4,.3,.3,'#fff',.8)
for a0,b0,a1,b1 in () if FASE<3 else ((-148,-46,-118,-14),(-138,-58,-110,-11),(-151,-32,-122,-16),(-126,-65,-130,-18),(-50,-60,-42,-26),(-58,-64,-52,-17)):P=qq([(a0,b0),((a0+a1)/2+2.5,(b0+b1)/2+1),(a1,b1)]);G+=brush(P,3.5,.15,.15,INK,.75,0,mn=.4)+brush(P,1.7,.15,.15,'#fbf2e2',1,0,mn=.5)+f'<circle cx="{P[1][0]:.1f}" cy="{P[1][1]:.1f}" r="1.7" fill="#fff8ea"/>'
tx,ty=q(-98,-4);G+='' if FASE<4 else brush([(tx,ty),(tx-3,ty+30),(tx+1,ty+62)],5,.2,.1,'#e8f4e8',.65)+f'<ellipse cx="{tx+1:.0f}" cy="{ty+68:.0f}" rx="6" ry="8.4" fill="#dff4ea" stroke="{INK}" stroke-width="3"/><circle cx="{tx-1:.0f}" cy="{ty+65:.0f}" r="2" fill="#fff"/>'
# l'altro occhio: la palpebra si e' spaccata a stella e si e' rovesciata in fuori. dentro c'e' una vescia che respira
def marcio():
    rs=random.Random(31);R_=lambda g,r,k=.92:(94+math.cos(math.radians(g))*r,-40+math.sin(math.radians(g))*r*k);s=sf(*q(94,-34),92,74,'#1a0a28',.55,1)
    LE=((-150,-108,80,9),(-106,-62,88,-8),(-58,-16,84,9),(-13,31,102,-8),(34,74,90,9),(76,112,70,-7))   # lembi: da che angolo a che angolo, quanto lunghi, dove si piegano
    for g0,g1,l,cv in LE:
        gm=(g0+g1)/2;e=lambda t,r:R_(gm+(g1-g0)/2*t,r);pu=[e(cv*.030,l),e(cv*.052,l*.955)][::1 if cv>0 else -1];Q=cr([e(-1,41),e(-1.0,54),e(-.58+cv*.018,l*.76)]+pu+[e(.56+cv*.018,l*.76),e(1.0,54),e(1,41)],True,6);I=cr([e(-.84,40),e(-.80,54),e(-.42+cv*.012,l*.74),e(cv*.04,l*.91),e(.38+cv*.015,l*.70),e(.80,53),e(.84,40)],True,6);Q,I=qq(Q),qq(I);m=q(*e(0,l*.62))
        s+=f'<path d="{path([(x+5,y+11) for x,y in Q])}" fill="#160a22" opacity=".62" filter="url(#b0)"/>'+nero(Q,8)+clip(Q,volume(Q,tra(FU,FB,.25),m,(l*.52,l*.46),26,5,.54))   # la grossezza della pelle
        s+=clip(I,volume(I,lambda x,y:tra(('#f2a894','#9a3a4c','#2e0a20'),('#8a3048','#4a1430','#16040f'),1-min(1,max(0,(math.hypot(x-q(94,-40)[0],y-q(94,-40)[1])-40)/(l*.5)))),m,(l*.50,l*.42),32,7,.50,.46)+''.join(brush(qq([e(t*.8,44),e(t*.62+rs.uniform(-.1,.1),l*.62),e(t*.2,l*.86)]),2.8,.05,.75,'#5a1028',.85) for t in(-.62,-.22,.2,.6))+brush(qq([e(-.5,52),e(-.32,l*.66),e(-.02,l*.84)]),3.4,.3,.6,'#ffd8c4',.8,0))+brush(I[4:-4],2.6,.2,.2,INK,.55,0)
    H=qq([R_(g,46+3*math.sin(g*.11)) for g in range(0,360,12)]);s+=nero(H,6)+f'<path d="{path(H)}" fill="#0a0310"/>'
    c=q(93,-38);V_=[(c[0]+math.cos(t)*36*(1+.03*math.sin(t*5)),c[1]+math.sin(t)*34*(1+.03*math.cos(t*4))) for t in np.linspace(0,6.283,36)];p0=q(88,-47)
    b='';rg_=random.Random(6)
    for i in range(26):   # pieghe che corrono tutte verso il foro, come un'iride secca
        a=i/26*6.283+rg_.uniform(-.06,.06);r1=rg_.uniform(27,36);P=[(p0[0]+math.cos(a)*15,p0[1]+math.sin(a)*13),((p0[0]+c[0])/2+math.cos(a+.05)*(r1*.72),(p0[1]+c[1])/2+math.sin(a+.05)*r1*.68),(c[0]+math.cos(a+.1)*r1,c[1]+math.sin(a+.1)*r1*.95)];b+=brush(P,3.4,.05,.8,'#5c2a30',.85)+brush([(x-1.8,y-1.6) for x,y in P[:2]],1.9,.1,.7,'#fff0cc',.7,0)
    s+=nero(V_,8)+clip(V_,volume(V_,lambda x,y:tra(('#a85a34','#5c2430','#1c0818'),('#fbeecb','#c2937a','#34163c'),min(1,max(0,(math.hypot(x-p0[0],y-p0[1])-12)/16))),c,(37,35),46,12,.50,.50)+b+hatch(el(*c,36,34,-20,130),el(*c,26,25,-20,130),14,3.4,.05,lo=.3,hi=1)+f'<path d="{path(H)}" fill="none" stroke="#0a0310" stroke-width="16" opacity=".5" filter="url(#b0)"/>')
    N=18;rf=[rg_.uniform(.62,1.25) if i%2 else rg_.uniform(1.2,1.7) for i in range(N)];F_=[(p0[0]+math.cos(i/N*6.283)*11*rf[i],p0[1]+math.sin(i/N*6.283)*9.4*rf[i]) for i in range(N)]
    s+=f'<path d="{path(F_)}" fill="#08020c" stroke="{INK}" stroke-width="4.4" stroke-linejoin="round"/>'+f'<circle cx="{p0[0]+2:.1f}" cy="{p0[1]+2:.1f}" r="3" fill="#ffb648"/><circle cx="{p0[0]+2:.1f}" cy="{p0[1]+2:.1f}" r="7" fill="#ff8a2c" opacity=".35" filter="url(#b0)"/>'
    s+=brush([(c[0]-26,c[1]-8),(c[0]-22,c[1]-20),(c[0]-10,c[1]-28)],6,.35,.45,'#fffbe8',.9,0)+f'<ellipse cx="{c[0]-25:.1f}" cy="{c[1]+4:.1f}" rx="3" ry="4" fill="#fffbe8" opacity=".85"/>'
    for a,b_,l,w in((62,-6,70,10),(92,4,132,15),(120,0,40,9)):x,y=q(a,b_);s+=goccia([(x,y-10),(x+2,y+l*.3),(x-2,y+l*.65),(x+1,y+l)],[w*1.1,w*.62,w*.52,w*1.05])   # piange inchiostro
    return s
# naso: una pelle sola col viso
G+=rg([(-16,-84),(-22,-50),(-30,-10),(-54,18),(-60,42),(-40,60)],7,.6,.2,PF,-4,-2)+rg([(24,-86),(28,-52),(36,-12),(62,18),(70,42),(50,60)],7.5,.6,.2,PF,4,-2)
for m,x in((-1,-26),(1,38)):NQ=cr(qq([(x-14,50),(x-4,42),(x+12,44),(x+16,54),(x+4,62),(x-10,60)]),True,6);G+=nero(NQ,4)+f'<path d="{path(NQ)}" fill="#14060f"/>'
G+=brush(qq([(-10,60),(6,70),(22,60)]),5.5,.3,.3)+hatch(qq([(40,-30),(62,10),(70,40)]),qq([(20,-24),(40,12),(50,36)]),13,4.6,.05,lo=.4,hi=1)+rg([(-10,-86),(-16,-108),(-12,-132)],6,.2,.6)+rg([(16,-88),(20,-112),(14,-138)],6,.2,.6,PF,3,-2)+rg([(-120,-140),(-60,-152),(-14,-146)],5,.4,.5)+rg([(24,-150),(70,-158),(128,-148)],5,.4,.5)
G+=rg([(-62,50),(-88,82),(-104,126)],8,.3,.5)+rg([(74,50),(98,82),(112,126)],8,.3,.5,'#d8c4c8',4,0)+rg([(-186,66),(-160,92),(-140,132)],6,.3,.6)+rg([(190,64),(166,92),(148,132)],6,.3,.6,'#d8c4c8',4,0)
G+=hatch(qq([(204,30),(196,104),(166,164),(120,206)]),qq([(168,36),(160,98),(138,146),(104,180)]),30,5.6,.05,lo=.3,hi=1)+hatch(qq([(-206,40),(-196,104),(-166,164),(-122,206)]),qq([(-184,44),(-174,100),(-150,148),(-112,182)]),24,5,-.05,lo=.3,hi=1)+hatch(qq([(172,-112),(196,-40),(206,20)]),qq([(152,-104),(172,-38),(182,20)]),14,5,.05,lo=.3,hi=1)
# bocca: al posto dei denti, lamelle
G_prima=G
BO=cr(qq([(-60,152),(-50,120),(-30,102),(-10,95),(6,101),(24,95),(44,102),(62,120),(72,154),(72,190),(52,214),(8,222),(-38,213),(-60,188)]),True,8);GO=q(8,176);G+=nero(BO,11)+f'<path d="{path(BO)}" fill="#12060f"/>';lam='';rb=random.Random(8);nn=46
for i in range(nn):   # lamelle: scendono dal labbro di sopra e dai lati, lunghe e corte alternate, e finiscono nel buio
    t=BO[int(i/nn*len(BO))];dx,dy=t[0]-GO[0],t[1]-GO[1];su=max(0,min(1,(18-dy)/60))
    if dy>26:continue
    k=1-(1-(.34,.70,.50,.78)[i%4]*rb.uniform(.94,1.06))*(.35+.65*su);wv=rb.uniform(-2.5,2.5);P=[(GO[0]+dx*1.06,GO[1]+dy*1.06),(GO[0]+dx*(k+1)/2-dy*.02*wv,GO[1]+dy*(k+1)/2+dx*.02*wv),(GO[0]+dx*k,GO[1]+dy*k)];lu=max(0,min(1,.62-.45*dx/80))
    lam+=brush(P,10.4,.05,.6,INK)+brush(P,7.2,.05,.6,mix('#8e6a66','#f0dab2',lu))+brush([(x-1.6,y-.8) for x,y in P[:3]],2.8,.05,.5,'#fffae6',.4+.55*lu)+brush([(x+2,y+1) for x,y in P[1:3]],2.2,.1,.5,'#4a2438',.7)
def dente(a,b,w,h,g,pal):   # gli ultimi denti suoi
    c,s_=math.cos(math.radians(g)),math.sin(math.radians(g));T=cr(qq([(a+x*c-y*s_,b+x*s_+y*c) for x,y in((-w*.42,6),(-w*.52,-h*.45),(-w*.44,-h*.92),(-w*.05,-h),(w*.40,-h*.90),(w*.52,-h*.42),(w*.42,6))]),True,6);m=q(a,b-h*.5)
    return nero(T,7)+clip(T,volume(T,pal,m,(w*.62,h*.66),24,5,.50)+brush(qq([(a-w*.22,b-h*.8),(a-w*.28,b-h*.35)]),3,.3,.4,'#ffffff',.85)+brush(qq([(a+w*.18,b-h*.2),(a+w*.10,b-h*.5)]),2,.2,.6))
gen=cr(qq([(-60,196),(-34,196),(8,203),(46,197),(74,194),(70,226),(8,236),(-60,226)]),True,6)
G+=clip(BO,lam+sf(GO[0],GO[1]+8,30,30,'#0a0410',.9,1)+f'<path d="{path([(x,y) for x,y in BO])}" fill="none" stroke="#10061a" stroke-width="14" opacity=".5" filter="url(#b0)"/>'+dente(-24,206,21,30,-8,('#f6e6b4','#a8884e','#3a2230'))+dente(24,209,24,36,5,('#ffe27a','#c08420','#4a2412'))+dente(48,204,18,20,14,('#eedcaa','#9a7a4c','#3a2230'))+nero(gen,7)+clip(gen,volume(gen,('#d88a90','#8a4258','#2e1028'),q(4,200),(70,18),24,6,.5)))
if FASE==2:   # ancora chiusa: due labbra viola, sigillate
    G=G_prima+sf(*q(6,140),70,30,'#5a2a50',.40,1);LB=cr(qq([(-58,142),(-34,130),(-10,122),(6,127),(22,122),(46,130),(70,143),(40,158),(6,164),(-30,158)]),True,8);G+=nero(LB,6)+clip(LB,volume(LB,('#c89aa8','#7a4a68','#2a1236'),q(6,142),(66,24),40,7,.50)+''.join(brush(qq([(a,b),(a*1.02,b+12)]),2.4,.2,.6,INK,.6) for a,b in((-34,134),(-18,130),(4,132),(24,130),(42,136),(-24,148),(-4,150),(18,150),(36,146))))+brush(qq([(-64,141),(-30,140),(-6,136),(6,140),(20,136),(44,140),(76,142)]),6,.2,.2)+rg([(-34,176),(6,184),(48,176)],6,.4,.5,PF,0,5)
else:G+=rg([(-68,152),(-56,116),(-34,96),(-10,89),(6,95),(24,89),(46,96),(68,115),(80,152)],6.5,.3,.3,'#f6c4b0',0,-5)+rg([(-52,214),(-34,226),(8,232),(50,226),(68,212)],6,.4,.5,PF,0,5)
# sopracciglia: due file di stalattiti che spiovono sugli occhi
rc=random.Random(17);cig=''
def arcata(m,A0,n,buco=None):
    Z=cr(A0,False,12);L=[]
    for _ in range(n):
        t=rc.random()**.9;u=rc.random();a,b=at(Z,t);bz_=5*math.sin(t*17+m)+3*math.sin(t*41);b+=-22+bz_*(1-u)+25*u*(.62+.38*math.sin(min(1,t*3+.25)*1.57));l=(17+(31+30*t**2)*u**1.1)*rc.uniform(.8,1.2)*{2:.66,3:.80}.get(FASE,1);w=(4.6+9.5*min(1,l/56))*rc.uniform(.9,1.15);g=(.10+1.02*t**1.15)*(1-.30*u)+rc.uniform(-.10,.10);L.append((b,a,l,w,g,t,u))
    s='';L.sort(key=lambda r:-r[0])
    for b,a,l,w,g,t,u in L:
        x,y=q(a,b);d=lambda k,e=0:(x+m*math.sin(g-e)*l*k,y+math.cos(g-e)*l*k);s+=aculeo([(x,y),d(.30,-.10),d(.66,.02),d(1,.16)],w,min(1,(.30 if m>0 else .02)+.30*rc.random()+(.22 if u>.8 else 0)),mix(CR[0],CR[1],.55 if m<0 else .85))
    return s
NC_={2:44,3:70}.get(FASE,92);cig=arcata(-1,[(-20,-84),(-50,-102),(-92,-114),(-134,-106),(-170,-80)],NC_)+arcata(1,[(26,-86),(58,-108),(100,-124),(144,-116),(180,-84)],NC_)
def palpebra():   # l'altro occhio, prima di spaccarsi: una palpebra gonfia, cucita a stella
    E=[(94+math.cos(math.radians(g))*r,-40+math.sin(math.radians(g))*r*.8) for g,r in((-140,58),(-92,48),(-40,60),(4,62),(52,56),(100,48),(150,60),(196,54))];s=sf(*q(94,-38),62,48,'#5a2050',.30,1)+sf(*q(94,-52),40,20,'#fff0dc',.30,1)+brush(qq([(38,-34),(64,-24),(94,-20),(124,-24),(152,-36)]),8,.2,.2)+rg([(40,-46),(64,-70),(96,-78),(128,-70),(152,-46)],5.5,.3,.4,PF,0,-4)+rg([(48,-16),(76,-4),(110,-4),(142,-16)],5.5,.3,.5,PF,0,5)
    for k,(a,b) in enumerate(E):   # le crepe da cui si aprira'
        w=2.6 if FASE==2 else 5.4;s+=riga(qq([(94,-40),((a+94)/2+3*math.sin(k*2),(b-40)/2+3*math.cos(k)),(a,b)]),w,.05,.8,PF,2,-2,op=.6)
    for i in range(9):a=46+i*12;s+=brush(qq([(a,-30+7*math.sin(i/8*3.14)),(a+(a-94)*.10,-18+10*math.sin(i/8*3.14))]),3,.1,.8)   # ciglia
    if FASE==3:
        for a,b,l,w in((90,-20,70,10),(112,-22,34,7)):x,y=q(a,b);s+=goccia([(x,y-4),(x+1,y+l*.4),(x-1,y+l)],[w,w*.62,w*1.05])
    return s
G+=cig+(marcio() if FASE==4 else palpebra())
viso=ombra(FA+[FA[0]],34,.7,'b1',4,14)+nero(FA,15)+clip(FA,G)
# ═══ CRINIERA: barba di idno, aculei che pendono come ghiaccioli ═══
R=random.Random(23);righe_b=[];CIO=[-196,-150,-104,-60,-22,14,54,98,142,190]   # le ciocche: gli aculei vicini si cercano e finiscono insieme a punta
alto_b=lambda a:(236-.5*max(0,14-abs(a-6))) if abs(a-6)<62 else (lambda t:200-46*min(1,t/46) if t<46 else 154-(34 if a>0 else 4)*min(1,(t-46)/92))(abs(a-6)-62)
basso_b=lambda a:244*math.sqrt(max(0,1-(a/209)**2))+4
bz=lambda a:12*math.sin(a*.11+1)+8*math.sin(a*.27)+5*math.sin(a*.61)
for i_ in range({2:0,3:330}.get(FASE,560)):
    a=R.uniform(-203,203);t0,b0=alto_b(a)+bz(a)*(1 if abs(a)>82 else .45),max(alto_b(a)+16,basso_b(a));u=R.random()**.72;b=t0+(b0-t0)*u;cen=1-min(1,abs(a)/205)**1.7
    if abs(a)<76:u=R.random();b=t0+u*20
    lm=(70+178*cen)*(.74 if FASE==3 else 1);l=(7+(lm-7)*(u**1.7 if abs(a)>=76 else .14+.86*u))*R.uniform(.72,1.10);w=3.6+14.5*min(1,l/120)**.8*R.uniform(.85,1.15);x,y=q(a,b);c=min(CIO,key=lambda v:abs(v-a));dx=(c-a)*.62*min(1,l/130)+a*.10*l/120+R.uniform(-3,3);righe_b.append((b,x,y,l,w,dx,a,u))
for i_ in range(170 if FASE==2 else 70):   # la peluria che annuncia la barba sulle guance
    a=R.uniform(84,188)*(1 if i_%3 else -1);b=alto_b(a)+bz(a)-R.random()**1.6*(30 if a>0 else 14);x,y=q(a,b);l=R.uniform(6,12);G_=a*.02+R.uniform(-1,1);viso+=brush([(x,y),(x+G_*.4,y+l*.5),(x+G_,y+l)],3.6,.15,.8,INK,.85,0,mn=.1)+brush([(x-1.3,y+1),(x-1.3+G_*.4,y+l*.5),(x-1.3+G_,y+l*.9)],1.9,.15,.8,mix(CR[0],CR[1],.1+.5*(a>0)),1,0,mn=.1)
righe_b.sort(key=lambda r:-r[0]-(4*math.sin(r[1])));barba='';FILI=[]
for b,x,y,l,w,dx,a,u in righe_b:
    len_=len(barba);nero_=sm(60,84,a)*(1-sm(126,150,a))*(l>40)*(R.random()<.62);k=min(1,max(0,(a-20)/210)*.75+(.30 if u>.85 and R.random()<.4 else 0)+.10*R.random())
    barba+=aculeo([(x,y-2),(x+dx*.12+2*math.sin(y),y+l*.30),(x+dx*.52,y+l*.66),(x+dx,y+l)],w,k,mix(FU[0],FU[1],(.30 if a<-90 else .55)+.35*(a>40)),'#1a0e2c' if nero_ else None);FILI.append((x,y,barba[len_:]))
gb=random.Random(4);LU=sorted([r for r in righe_b if r[3]>150],key=lambda r:-(r[2]+r[3]))[:14:2]   # gocce in punta alle piu' lunghe
for b,x,y,l,w,dx,a,u in LU:gx_,gy_=x+dx,y+l;gr=gb.uniform(4.4,6.4);barba+=f'<path d="M{gx_:.1f},{gy_-gr*1.9:.1f} C{gx_+gr*.5:.1f},{gy_-gr*.7:.1f} {gx_+gr:.1f},{gy_-gr*.1:.1f} {gx_+gr:.1f},{gy_+gr*.5:.1f} A{gr:.1f},{gr:.1f} 0 1 1 {gx_-gr:.1f},{gy_+gr*.5:.1f} C{gx_-gr:.1f},{gy_-gr*.1:.1f} {gx_-gr*.5:.1f},{gy_-gr*.7:.1f} {gx_:.1f},{gy_-gr*1.9:.1f}Z" fill="{"#b6d85a" if a<60 else "#4a3a68"}" stroke="{INK}" stroke-width="3.4"/><ellipse cx="{gx_-gr*.35:.1f}" cy="{gy_+gr*.2:.1f}" rx="{gr*.24:.1f}" ry="{gr*.4:.1f}" fill="#fbffe4"/>'
baffi='';R=random.Random(9)
for m in(-1,1):
    for i in range(0 if FASE==2 else 17):   # dal largo verso il naso: chi nasce sotto le narici sta sopra
        t=1-i/16;x0=6+m*(5+t*62);y0=70+t*t*24+R.uniform(-3,3);l=(40+t*66)*R.uniform(.82,1.14);w=R.uniform(9,14.5);k=min(1,(.42 if m>0 else .04)+.2*R.random());P=qq([(x0-m*4,y0-4),(x0+m*(15+t*8),y0+l*.20),(x0+m*(32+t*16),y0+l*.60),(x0+m*(35+t*24),y0+l*1.12)]);baffi+=aculeo(P,w,k,mix(FU[0],FU[1],.5),'#1a0e2c' if m>0 and t>.35 and R.random()<.5 else None)
rp=random.Random(5);spore=''
for i in range(210):
    t=rp.random()**.62;x,y=q(88+t*66+20*math.sin(t*5)+rp.gauss(0,3+t*20),-50-t*150+rp.gauss(0,3+t*13));r=rp.uniform(.9,2.6)*(1-.25*t);spore+=(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r+1.3:.1f}" fill="{INK}" opacity=".6"/>' if i%4==0 else '')+f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r:.1f}" fill="{rp.choice(("#f4cf86","#c98a44","#ffeab4","#8a5a3c"))}" opacity="{1-.45*t:.2f}"/>'
spore=''.join(sf(*q(90+k*13+16*math.sin(k*.9),-58-k*24),9+k*4.5,12+k*3,'#d8a058',.34-.045*k,1) for k in range(6))+spore
BB=cr([(412,740),(424,840),(476,950),(530,1040),(590,1040),(650,950),(700,840),(706,740)],True,6);ombra_b=f'<path d="{path([(x+14,y+20) for x,y in BB])}" fill="#0e0818" opacity=".6" filter="url(#b1)"/>'
# ═══ targhetta: quanta aria aveva ═══
LET={'N':[[(0,1),(0,0)],[(.1,.1),(.9,.9)],[(1,1),(1,0)]],'O':[[(.38,0),(0,.2),(0,.8),(.38,1)],[(.62,0),(1,.2),(1,.8),(.62,1)]],'A':[[(0,1),(.42,0)],[(.58,0),(1,1)],[(.3,.66),(.7,.66)]],'R':[[(0,1),(0,0)],[(.14,0),(.9,.08),(.95,.40),(.16,.50)],[(.42,.56),(1,1)]],'I':[[(.5,0),(.5,1)]],'1':[[(.1,.25),(.55,0),(.55,1)]]}
tg=.23;TX,TY=872,966;tl=lambda a,b:(TX+a*math.cos(tg)-b*math.sin(tg),TY+a*math.sin(tg)+b*math.cos(tg)+a*a*.0007);TQ=cr([tl(*p) for p in((-102,-25),(-30,-27),(40,-26),(106,-24),(109,0),(106,25),(30,27),(-40,26),(-102,24),(-105,0))],True,6)
targa=ombra(TQ[len(TQ)//3:],12,.6,'b0',2,5)+nero(TQ,9)+clip(TQ,volume(TQ,lambda x,y:tra(OT,VD,.15+.3*max(0,math.sin(x*.05+y*.03))),(TX,TY),(118,42),50,7,.52));x=-81
for c in 'ARIA 1 ORA':
    if c==' ':x+=11;continue
    w=7 if c=='I' else 9 if c=='1' else 14
    for S_ in LET[c]:P=[tl(x+a*w,-11+b*22) for a,b in S_];targa+=brush([(u+1.2,v+1.6) for u,v in P],3,.02,.02,'#fff0c0',.8,mn=.8)+brush(P,4.4,.02,.02,INK,.92,mn=.8)
    x+=w+7
for a in(-93,101):targa+=f'<circle cx="{tl(a,0)[0]:.0f}" cy="{tl(a,0)[1]:.0f}" r="4.4" fill="{INK}"/>'
# ═══ l'acqua torbida che cola dall'orlo ═══
MU=('#e4f48c','#7f9c34','#1c2c1c');cola=''.join(corda(P,W,MU,0,1,1,5)+brush([(P[-1][0]-3,P[-1][1]-8),(P[-1][0]-3,P[-1][1]+1)],4,.3,.4,'#fbffd8',.9) for P,W in(([(396,752),(388,800),(392,850),(388,890)],[20,13,10,20]),([(716,744),(726,790),(722,834)],[18,11,18]),([(880,664),(884,714),(880,760)],[0,0,0])) if W[0])
dentro=nero(FI_,8)+acqua(FI_,'#4c7030',PX,PY+20,190,190)+clip(FI_,f'<path d="{path(FI_)}" fill="none" stroke="#04080a" stroke-width="60" opacity=".7" filter="url(#b1)"/>')
S=tubo_a+cors+targa+collare+elmo+alto+f'<path d="{path(buco)}" fill="#0a0810" stroke="{INK}" stroke-width="12"/>'+dietro+inch+cop+davanti+porta+lato+cern+dita+dentro+cerchione(FO,FI_,PX,PY,RX,RY,60,16,OTF)+''.join(borchia(x,y,11) for x,y in BUL)+cola+viso+spore+ombra_b+barba+baffi
if FASE<4:exec(compile(open('palombaro_giovane.py').read(),'palombaro_giovane.py','exec'))
salva(f'strati/palombaro{"" if FASE==4 else f"-{FASE}"}.svg',1200,1200,f'<g transform="translate(34 32) scale(.965)">{S}</g>')
