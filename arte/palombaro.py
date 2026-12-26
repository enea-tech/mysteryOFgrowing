# Fungo Palombaro: un casco di rame rimasto nella palude, col tubo tagliato. Un fungo e' cresciuto nella forma della faccia di chi lo portava; un occhio e' ancora il suo
from fumetto import *
from finitura import sfoca
random.seed(61)
FASE=globals().get('FASE',4)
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
for r in range(3):
    for g in range((3,3,2)[r]):
        x0=742+g*41+r*7;y0=694+r*40-g*7
        for m in range(4 if (r,g)!=(2,1) else 2):x=x0+m*7.4;d=rt.uniform(-2,2);F+=brush([(x+d+1.8,y0+2),(x+1.6,y0+27+d)],2.6,.1,.4,'#ffc890',.85)+brush([(x+d,y0),(x,y0+26+d)],3.8,.1,.4)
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
tubo_a+=funghetto([(126,500),(106,536),(70,544),(44,520)],38,46,-.42,1)+funghetto([(148,494),(170,526),(196,526),(210,492)],26,33,.26,4)+funghetto([(136,500),(130,566),(146,616),(174,622),(186,596)],42,54,.10,2)+funghetto([(130,500),(112,572),(88,608),(68,596)],23,30,-.55,3)+funghetto([(142,500),(150,528),(158,544),(160,540)],11,14,.3,5)+funghetto([(122,502),(114,524),(104,570),(96,556)],9,12,-.3,6)
att=Tubo([(414,394),(372,350),(338,316)],[86,80,74],seme=2);tubo_a+=nero(att.giro(),14)+clip(att.giro(),att.pelle(lambda t:tra(OT,VD,.35),26,8,.48)+att.tratti(22,5,.3,.9)+''.join(brush([att.p(t,k) for k in(0,.25,.5,.75,1)],7,.05,.05) for t in(.34,.62,.90)))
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
def coprino(bx,by,g,H0,hc,wc,seme):
    R=random.Random(seme);c,s_=math.cos(g),math.sin(g);L=lambda a,b:(bx+a*c+b*s_,by+a*s_-b*c);inv=lambda x,y:((x-bx)*s_-(y-by)*c-H0)/hc
    s=tubo([L(0,-26),L(-wc*.05,H0*.3),L(0,H0+hc*.3)],[wc*.62,wc*.50,wc*.40],('#fbf4e2','#bba9a6','#33244a'),9,seme,16,3,.04,20)
    an=L(0,H0*.45);s+=brush([L(-wc*.26,H0*.42),L(0,H0*.34),L(wc*.26,H0*.42)],7,.1,.1)+brush([L(-wc*.25,H0*.46),L(0,H0*.38),L(wc*.22,H0*.45)],3.6,.1,.3,'#fff8e6')
    G0=L;L=lambda a,b:G0(a,H0+b)
    SO=[L(math.cos(t)*wc*.98,math.sin(t)*wc*.20+2) for t in np.linspace(0,6.283,30)];s+=nero(SO,9)+f'<path d="{path(SO)}" fill="#0c0714"/>'+clip(SO,''.join(brush([L(math.cos(a)*wc*.3,math.sin(a)*-wc*.06),L(math.cos(a)*wc,math.sin(a)*-wc*.2)],2,.1,.1,'#6a5a86',.8) for a in np.linspace(.1,3.05,19)))
    sotto=[];n=13
    for i in range(n+1):a=1-2*i/n;sotto.append(L(a*wc*1.03,(-1.0 if i%2 else .5)*hc*.030*R.uniform(.6,1.5)-math.sqrt(max(0,1-a*a))*wc*.17))
    Q=cr([L(-wc*1.0,hc*.14),L(-wc*.95,hc*.34),L(-wc*.80,hc*.62),L(-wc*.50,hc*.88),L(0,hc),L(wc*.50,hc*.88),L(wc*.80,hc*.62),L(wc*.95,hc*.34),L(wc*1.0,hc*.14)]+sotto,True,6)
    CH=('#fbf2da','#c4aa98','#3a2444');BR=('#d6a878','#8a5a48','#2a1230');RS=('#dca8ae','#86546c','#241030')
    pal=lambda x,y:(lambda t:tra(IN,RS,(t-.09)/.13) if t<.22 else tra(RS,CH,(t-.22)/.16) if t<.66 else tra(CH,BR,(t-.74)/.24))(inv(x,y))
    s+=nero(Q,12)+clip(Q,volume(Q,pal,L(0,hc*.42),(wc*1.04,hc*.66),70,12,.49));sc=''
    kk=max(.62,wc/66)
    for b in np.linspace(.90,.30,int(15*kk+4)):   # ciuffi di pelle che si arricciano in fuori, mai in fila
        w=wc*math.sqrt(max(.03,1-((b-.12)/.90)**2.4))*.97
        for j in range(int(9*kk+2)):
            a=R.uniform(-.98,.98)
            if R.random()<.30:continue
            x0=a*w;d=wc*R.uniform(.05,.13);h=hc*R.uniform(.045,.085);bb=(b+R.uniform(-.03,.03))*hc-(1-a*a)*wc*.12;o=a*.8;P=[L(x0-d,bb+h*.3),L(x0-d*.3+o*h*.3,bb-h*.55),L(x0+o*h,bb-h*1.0),L(x0+d*.5+o*h*.4,bb-h*.35),L(x0+d,bb+h*.35)];cc_=pal(*L(x0,bb));sc+=f'<path d="{path(cr(P,True,4))}" fill="{tinta(cc_,.80)}"/>'+brush(P[:3],3.4*kk,.4,.1)+brush(P[2:],2.8*kk,.1,.5)+brush([(u-1,v-3) for u,v in(P[0],P[1])],2.4*kk,.3,.5,'#fffaf0',.7)
    s+=clip(Q,sc+hatch([L(wc,hc*.2),L(wc*.8,hc*.62),L(wc*.4,hc*.92)],[L(wc*.72,hc*.2),L(wc*.58,hc*.58),L(wc*.26,hc*.84)],int(hc/8),4,.05,lo=.3,hi=1)+''.join(brush([L(a*wc,hc*.02-math.sqrt(1-a*a)*wc*.15),L(a*wc*.97,hc*R.uniform(.10,.20)-math.sqrt(1-a*a)*wc*.12)],3.4,.05,.7) for a in np.linspace(-.92,.92,13))+brush([L(-wc*.70,hc*.40),L(-wc*.60,hc*.62),L(-wc*.38,hc*.82)],7*wc/66,.3,.5,'#fffbe8',.75))
    for a,l in((-.86,1.0),(-.42,.62),(-.05,1.25),(.34,.8),(.78,1.1)):x,y=L(a*wc,-math.sqrt(1-a*a)*wc*.16);l*=wc*.52;s+=goccia([(x,y-8),(x+1,y+l*.4),(x,y+l)],[wc*.17,wc*.10,wc*.19])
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
porta=disco(992,552,48,112,.05)
cern=nero(cr([(916,528),(950,524),(958,540),(956,580),(946,594),(914,590)],True,5),9)+clip(cr([(916,528),(950,524),(958,540),(956,580),(946,594),(914,590)],True,5),volume(cr([(916,528),(950,524),(958,540),(956,580),(946,594),(914,590)],True,5),OT,(936,558),(26,38),30,6,.46)+brush([(918,548),(956,546)],4,.1,.1)+brush([(918,570),(956,570)],4,.1,.1))
lato=nero(LI_,6)+acqua(LI_,'#6f9a38',862,600,30,70)+clip(LI_,f'<path d="{path(LI_)}" fill="none" stroke="#050a0c" stroke-width="24" opacity=".6" filter="url(#b0)"/>')+cerchione(LO,LI_,868,560,50,112,30,12)
BD=(800,420,1060,800);Xd,Yd=campo(BD)
DD=[([(846,524),(884,482),(930,466),(974,482)],(44,40,37,31)),([(846,556),(892,524),(944,516),(988,534)],(44,41,38,32)),([(846,592),(894,570),(944,568),(984,590)],(44,40,37,31)),([(844,624),(888,616),(930,626),(958,652)],(42,37,33,28)),([(846,628),(862,672),(888,702),(904,734)],(40,41,38,33))]
TD=[Tubo(P,W,seme=i+3,nodi=.05) for i,(P,W) in enumerate(DD)];PUN=[cerchio(*T.p(.985,.5),W[-1]*.52,W[-1]*.52,22) for T,(P,W) in zip(TD,DD)];zd=np.zeros_like(Xd);chi=np.zeros(Xd.shape,int);tip=np.zeros_like(Xd)
for T,(P,W),pu in zip(TD,DD,PUN):   # ogni dito ha il suo gonfiore, le nocche, la punta che schiarisce
    v=gonfia([T.giro(),pu],BD)*1.0
    for t in(.42,.72):x,y=T.p(t,.45);v=np.where(v>0,v+bolla_(Xd,Yd,x,y,W[1]*.42,W[1]*.36,7),v)
    zd=np.maximum(zd,v);x,y=T.p(1,.5);tip=np.maximum(tip,(1-sm(10,46,np.hypot(Xd-x,Yd-y)))*(v>0))
kd=crepe(Xd,Yd,15,3);zd=zd-2.6*np.exp(-(kd/1.7)**2)*(1-tip);buio=1-sm(842,884,Xd)*1.0
DITA=pelle_unica(zd,BD,(DM,('#fbf2dc','#c8aaa0','#3c2a46'),lambda x,y:np.clip(tip*1.25,0,1)),.50,.58,.012,1.1,-.42*np.clip(buio,0,1)*(Yd<650)-.10*np.exp(-(kd/1.7)**2)*(1-tip))
VIA=[(1200,300),(868,300)]+el(868,560,31,93,-90,-215,20)+[(846,646),(800,700),(800,820),(1200,820)]
dita=''.join(ombra([T.p(t,.8) for t in(.35,.6,.85,1)],20,.5,'b0',2,12) for T in TD)
for T,pu in zip(TD,PUN):dita+=nero(T.giro(),12)+nero(pu,12)
for i,T in enumerate(TD):dita+=nero(T.giro()[6:-6],9)+nero(PUN[i],9)+clip(PUN[i],DITA)+clip(T.giro(),DITA+T.tratti(20,4.4,.3,.85,.1,.98))+''.join(riga([T.p(t+.02,.1),T.p(t-.02,.5),T.p(t+.02,.88)],4.4,.3,.3,'#cfc0d4',0,-4) for t in(.38,.47,.70))
dita=clip(VIA,dita)
# ═══ LA FACCIA: carne di fungo, spinta fuori dall'oblo' ═══
AN=math.radians(-4);q=lambda a,b:(554+a*math.cos(AN)-b*math.sin(AN),584+a*math.sin(AN)+b*math.cos(AN));qq=lambda L:[q(a,b) for a,b in L]
FA=cr(qq([(-6,-204),(62,-198),(124,-166),(172,-112),(196,-40),(206,36),(196,104),(166,164),(120,206),(60,236),(0,244),(-62,236),(-122,206),(-168,162),(-198,100),(-208,30),(-198,-44),(-172,-116),(-128,-168),(-68,-198)]),True,8)
BF=(330,370,780,850);X,Y=campo(BF);U=(X-554)*math.cos(AN)+(Y-584)*math.sin(AN);V=-(X-554)*math.sin(AN)+(Y-584)*math.cos(AN)
z=gonfia([FA],BF)*.74;D=lambda a,b,ra,rb,h:h*np.sqrt(np.maximum(0,1-((U-a)/ra)**2-((V-b)/rb)**2));N_=lambda a,b,ra,rb,h:h*np.exp(-((U-a)/ra)**2-((V-b)/rb)**2);K=lambda L,w,h:cresta(U,V,L,w,h)
z=z-N_(-92,-40,60,42,26)-N_(94,-40,64,50,26)+D(-92,-42,58,42,36)+D(94,-42,40,40,44)
z=z+K([(-4,-116),(0,-70),(4,-10)],27,30)+D(6,26,46,42,46)+D(-34,40,26,22,22)+D(44,40,26,22,22)
z=z+D(-140,38,58,44,24)+D(146,38,56,44,22)-N_(-126,112,44,46,26)-N_(134,112,42,46,26)
z=z-K([(-58,46),(-82,80),(-96,124)],13,15)-K([(66,46),(90,80),(104,124)],13,15)-K([(-178,-20),(-140,2),(-96,14),(-52,0)],11,9)
RG=[(g,l) for g,l in((-96,80),(-44,86),(6,78),(58,84),(112,76),(166,82),(218,84))]   # stella di terra: sette raggi di cuoio aperti attorno alla palla
stella=np.zeros_like(X)
for g,l in RG:
    c,s_=math.cos(math.radians(g)),math.sin(math.radians(g));a=(U-94)*c+(V+42)*s_;b=-(U-94)*s_+(V+42)*c;w=24*np.clip(1-(np.maximum(0,a-22)/(l-20))**1.6,0,1)*(a>22);m=(np.abs(b)<w)*(a>22)*(a<l);stella=np.maximum(stella,m*np.sqrt(np.maximum(0,1-(b/np.maximum(w,1))**2))*(1-.35*(a/l)))
z=z+K([(-170,-78),(-120,-104),(-60,-104),(-24,-88)],24,16)+K([(24,-92),(64,-112),(130,-118),(178,-92)],24,16)   # l'arcata, da cui crescono le mensole
kr=crepe(X,Y,31,11);zona=np.clip(sm(-120,-150,V)+D(-146,40,64,48,1)*1.4+D(150,42,62,48,1)*1.4+sm(150,190,np.abs(U))*.8,0,1);fes=np.exp(-(kr/2.3)**2)*zona;z=z-6*fes
sangue=np.exp(-((U+92)/86)**2-((V+30)/54)**2)
K_=np.clip(0+D(94,-42,40,40,1)*.8+.22*rum(X.shape,18,5)*(1-stella)+sm(170,212,np.hypot(U,V*.86))*.55+fes*.5,0,1)
PELLE=pelle_unica(z,BF,(FU,FB,lambda x,y:K_),.47,.58,.013,1.3,.02*rum(X.shape,3,8)-.20*fes)
G=PELLE;PF=FU[0];rg=lambda L,w,a=.3,b=.5,c=PF,dx=-3,dy=-5:riga(qq(L),w,a,b,c,dx,dy)
# attorno all'occhio vero e' rimasta un po' di pelle d'uomo
G+=sf(*q(-92,-20),84,46,'#d8705e',.38,1)+sf(*q(-92,-66),70,18,'#6a2c4a',.45,1)+sf(*q(-92,0),66,14,'#7a2c44',.45,0)+sf(*q(6,36),46,26,'#a8506a',.28,1)+sf(*q(-128,112),46,40,'#3a2250',.40,1)+sf(*q(136,112),46,44,'#24163c',.55,1)+sf(*q(94,-42),92,70,'#2c1840',.25,2)
# occhio d'uomo
A=cr(qq([(-148,-34),(-124,-58),(-92,-68),(-60,-60),(-38,-36),(-62,-18),(-94,-10),(-126,-18)]),True,8);ex,ey=q(-88,-40)
R=random.Random(9);oc=f'<path d="{path(A)}" fill="#f4e4cc"/>'+sf(*q(-92,-60),60,12,'#4a2844',.6,0)+sf(*q(-44,-36),12,12,'#c8606a',.7,0)+''.join(brush([q(-92+math.cos(a)*58,-38+math.sin(a)*32),q(-92+math.cos(a+.16)*44,-38+math.sin(a+.16)*24),q(-92+math.cos(a+.02)*31,-38+math.sin(a+.02)*18)],3.4,.05,.9,'#b02c38',.9) for a in [R.uniform(0,6.28) for _ in range(20)])+iride(ex,ey,21)
G+=nero(A,8)+clip(A,oc)+brush(qq([(-152,-32),(-126,-59),(-92,-69),(-58,-61),(-34,-34)]),11,.15,.15)+brush(qq([(-146,-33),(-124,-17),(-94,-9),(-62,-17),(-38,-35)]),6,.2,.3)
G+=rg([(-156,-46),(-128,-74),(-92,-83),(-56,-74),(-30,-48)],5.5,.3,.5,PF,0,-4)+rg([(-142,-10),(-104,6),(-66,2),(-40,-14)],6.5,.3,.5,PF,0,6)+rg([(-134,12),(-100,22),(-64,16)],5,.3,.6,PF,0,6)+brush(qq([(-120,-15),(-92,-8),(-66,-15)]),3.4,.3,.3,'#fff',.8)
tx,ty=q(-98,-4);G+=brush([(tx,ty),(tx-3,ty+30),(tx+1,ty+62)],5,.2,.1,'#e8f4e8',.65)+f'<ellipse cx="{tx+1:.0f}" cy="{ty+68:.0f}" rx="6" ry="8.4" fill="#dff4ea" stroke="{INK}" stroke-width="3"/><circle cx="{tx-1:.0f}" cy="{ty+65:.0f}" r="2" fill="#fff"/>'
# stella di terra
SE=('#d0a07c','#74434a','#1e0c26');rs=random.Random(31);raggi=sf(*q(94,-34),88,66,'#1c0c2a',.62,1)
for g,l,w0,cv in((-150,62,25,8),(-100,78,27,-9),(-48,84,26,10),(8,82,28,-8),(56,92,29,9),(104,84,28,-10)):
    c,s_=math.cos(math.radians(g)),math.sin(math.radians(g));L=lambda a,b:q(94+a*c-(b+cv*(a/60)**2)*s_,-42+a*s_+(b+cv*(a/60)**2)*c);w=lambda a:w0*max(0,1-(max(0,a-18)/(l-18))**1.55)*(1+.07*math.sin(a*.35+g))
    P=[L(a,w(a)) for a in np.linspace(18,l,10)];Q=[L(a,-w(a)) for a in np.linspace(18,l,10)];O=cr(P+Q[::-1],True,4);m=L(l*.50,0)
    raggi+=f'<path d="{path([(x+4,y+9) for x,y in O])}" fill="#160a22" opacity=".6" filter="url(#b0)"/>'+nero(O,8)+clip(O,volume(O,lambda x,y,m=m:tra(SE,FU,.05+.45*math.sin(x*.13+y*.21)**2*.6),m,(l*.55,w0*1.35),30,7,.50,.44)+brush([L(34,2),L(l*.62,rs.uniform(-3,3)),L(l*.9,0)],3.4,.2,.7)+''.join(brush([L(a,b),L(a+rs.uniform(6,14),b*1.12)],2.6,.2,.6) for a,b in((44,12),(50,-13),(60,8),(56,-6),(40,-17)))+brush([L(36,-w0*.5),L(l*.55,-w0*.42),L(l*.82,-w0*.12)],3.6,.3,.6,'#fff2d8',.8))
G+=raggi+f'<path d="{path(cerchio(*q(94,-38),47,46,30))}" fill="#160a22" opacity=".6" filter="url(#b0)"/>'
PAL_=cerchio(*q(94,-42),40,39,34);G+=nero(PAL_,8)+clip(PAL_,volume(PAL_,('#ffe8c0','#b07a68','#2a1036'),q(94,-42),(42,41),50,14,.50,.46)+''.join(brush([q(94+math.cos(a)*22,-44+math.sin(a)*21),q(94+math.cos(a+.1)*rs.uniform(27,34),-43+math.sin(a+.1)*rs.uniform(26,33))],2.4,.2,.6,INK,.75) for a in np.arange(0,6.2,.42)))
G+=hatch(el(*q(94,-42),39,39,-30,130),el(*q(94,-42),28,28,-30,130),18,4,.05,lo=.4,hi=1)
px,py=q(92,-45);PO=[(px+math.cos(t)*(9 if i%2 else 17),py+math.sin(t)*(8 if i%2 else 15)) for i,t in enumerate(np.linspace(0,6.283,17)[:-1])];G+=f'<path d="{path(PO)}" fill="{INK}" stroke="{INK}" stroke-width="4" stroke-linejoin="round"/>'+brush([(px-20,py-12),(px-6,py-22),(px+10,py-20)],3.6,.3,.4,'#fff0d0',.8)+brush(el(*q(94,-42),30,30,190,250),5,.3,.4,'#fff0d0',.8)
# naso: una pelle sola col viso
G+=rg([(-16,-84),(-22,-50),(-30,-10),(-54,18),(-60,42),(-40,60)],7,.6,.2,PF,-4,-2)+rg([(24,-86),(28,-52),(36,-12),(62,18),(70,42),(50,60)],7.5,.6,.2,PF,4,-2)
for m,x in((-1,-26),(1,38)):NQ=cr(qq([(x-14,50),(x-4,42),(x+12,44),(x+16,54),(x+4,62),(x-10,60)]),True,6);G+=nero(NQ,4)+f'<path d="{path(NQ)}" fill="#14060f"/>'
G+=brush(qq([(-10,60),(6,70),(22,60)]),5.5,.3,.3)+hatch(qq([(40,-30),(62,10),(70,40)]),qq([(20,-24),(40,12),(50,36)]),13,4.6,.05,lo=.4,hi=1)+rg([(-10,-86),(-16,-108),(-12,-132)],6,.2,.6)+rg([(16,-88),(20,-112),(14,-138)],6,.2,.6,PF,3,-2)+rg([(-120,-140),(-60,-152),(-14,-146)],5,.4,.5)+rg([(24,-150),(70,-158),(128,-148)],5,.4,.5)
G+=rg([(-62,50),(-88,82),(-104,126)],8,.3,.5)+rg([(74,50),(98,82),(112,126)],8,.3,.5,'#d8c4c8',4,0)+rg([(-186,66),(-160,92),(-140,132)],6,.3,.6)+rg([(190,64),(166,92),(148,132)],6,.3,.6,'#d8c4c8',4,0)
G+=hatch(qq([(204,30),(196,104),(166,164),(120,206)]),qq([(168,36),(160,98),(138,146),(104,180)]),30,5.6,.05,lo=.3,hi=1)+hatch(qq([(-206,40),(-196,104),(-166,164),(-122,206)]),qq([(-184,44),(-174,100),(-150,148),(-112,182)]),24,5,-.05,lo=.3,hi=1)+hatch(qq([(172,-112),(196,-40),(206,20)]),qq([(152,-104),(172,-38),(182,20)]),14,5,.05,lo=.3,hi=1)
# bocca: al posto dei denti, lamelle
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
G+=rg([(-68,152),(-56,116),(-34,96),(-10,89),(6,95),(24,89),(46,96),(68,115),(80,152)],6.5,.3,.3,'#f6c4b0',0,-5)+rg([(-52,214),(-34,226),(8,232),(50,226),(68,212)],6,.4,.5,PF,0,5)
def spina(x,y,l,w,d,k=0,g=None):
    P=[(x,y),(x+d*.25,y+l*.35),(x+d*.7,y+l*.72),(x+d,y+l)] if g is None else [(x+l*t*math.cos(g+t*.5*(1 if math.cos(g)>0 else -1)),y+l*t*math.sin(g+t*.5*(1 if math.cos(g)>0 else -1))) for t in(0,.35,.7,1)];c=tra(CR,('#d6c8d4','#8a7a98','#2a1c40'),k)
    return brush(P,w+6,.34,.97,mn=.12)+brush(P,w,.34,.97,c[1],mn=.03)+brush([(a-w*.2,b+1) for a,b in P],w*.42,.15,.9,c[0])+brush([(a+w*.30,b+4) for a,b in P[:3]],w*.24,.2,.9,c[2],.8)
rc=random.Random(17);cig=''
for m,A0 in((-1,[(-20,-78),(-46,-96),(-88,-110),(-130,-104),(-162,-80)]),(1,[(28,-80),(56,-102),(98,-122),(140,-114),(172,-86)])):
    cig+=f'<path d="{path(qq([(a,b+12) for a,b in A0]),False)}" fill="none" stroke="#1c0e2a" stroke-width="30" stroke-linecap="round" opacity=".45" filter="url(#b1)"/>';Z=cr(A0,False,10)
    for riga_ in(0,1,2):
        for i in range(21):
            t=(i+.5*(riga_%2)+rc.uniform(-.3,.3))/21;t=max(0,min(.999,t));a,b=Z[int(t*(len(Z)-1))];g=math.radians((78-62*t) if m>0 else 180-(78-62*t))+rc.uniform(-.16,.16);x,y=q(a,b-12*(riga_-1)*(-1)-6);l=(30+20*math.sin(t*2.8))*rc.uniform(.8,1.2);cig+=spina(x,y,l,rc.uniform(5.5,9),0,(.40 if m>0 else .12)+.25*rc.random(),g)
G+=cig
viso=ombra(FA+[FA[0]],34,.7,'b1',4,14)+nero(FA,15)+clip(FA,G)
# ═══ CRINIERA: barba di idno, aculei che pendono come ghiaccioli ═══
R=random.Random(23)
barba='';righe_b=[]
def fila(r,n_,y,hw,l0,l1,w0,w1,buco=0):
    n=max(6,int(hw/(w0+w1)*2.5))
    for i in range(n+1):
        a=(i/n-.5)*2+R.uniform(-.06,.06);x=560+a*hw+8*math.sin(y*.02);yy=y-abs(a)**2.2*n_+R.uniform(-13,13)*(1 if n_>10 else .5)
        if abs(a)<buco or(494<x<640 and yy<813):continue
        righe_b.append((yy,spina(x,yy,R.uniform(l0,l1)*(1-.30*abs(a)),R.uniform(w0,w1),a*(16-y*.004)+R.uniform(-5,5),max(0,a-.30)*.9)))
for r in range(14):   # dal basso verso l'alto: ogni fila copre l'attacco di quella sotto
    f=r/13;fila(r,34+44*f,952-f*178,64+100*math.sin(min(1,f*1.1)*1.57),78,132,12,19)
fila(14,70,772,152,60,96,9,14,.50);fila(15,66,760,154,46,74,7,11,.62);fila(15,8,820,66,40,70,7,11);fila(17,4,815,58,20,38,5,8)
barba=''.join(s for _,s in righe_b)
baffi=''
for m in(-1,1):
    for i in range(15):
        t=1-i/14;x0=5+m*(3+t*62);y0=72+t*t*20-3*math.sin(i*2.1);l=(26+t*50)*(1+.18*math.sin(i*1.7+m));P=qq([(x0,y0),(x0+m*(16+t*10),y0+l*.30),(x0+m*(30+t*18),y0+l*.72),(x0+m*(34+t*30),y0+l*1.2)]);w=9+5*math.sin(i*1.3)**2+3*t;k=.45 if m>0 and t>.5 else .1;c=tra(CR,('#d6c8d4','#8a7a98','#2a1c40'),k)
        baffi+=brush(P,w+5.6,.34,.95,mn=.12)+brush(P,w,.34,.95,c[1],mn=.03)+brush([(a-w*.2,b+1) for a,b in P],w*.42,.2,.9,c[0])
rp=random.Random(5);spore=''
for i in range(46):
    t=rp.random()**.7;x,y=q(92+t*52+rp.gauss(0,4+t*22),-52-t*96+rp.gauss(0,4+t*16));r=rp.uniform(1.8,4.6)*(1-.35*t);spore+=f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r+1.6:.1f}" fill="{INK}" opacity=".8"/><circle cx="{x:.1f}" cy="{y:.1f}" r="{r:.1f}" fill="{rp.choice((chr(35)+"f0c878",chr(35)+"d89a50",chr(35)+"ffe6a8"))}"/>'
spore=''.join(sf(*q(92+k*26,-62-k*44),9+k*8,8+k*6,'#e8b868',.40-.09*k,2) for k in(0,1,2))+spore
BB=cr([(420,760),(430,850),(478,970),(540,1050),(596,1050),(656,970),(700,850),(706,760)],True,6);ombra_b=f'<path d="{path([(x+14,y+20) for x,y in BB])}" fill="#0e0818" opacity=".6" filter="url(#b1)"/>'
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
salva('strati/palombaro.svg',1200,1200,f'<g transform="translate(34 32) scale(.965)">{S}</g>')
