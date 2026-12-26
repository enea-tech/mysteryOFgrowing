# ═══ LA TESTA: un baccello di loto con la faccia del traghettatore ═══
HX,HY,AN=602,600,math.radians(-2.5);q=lambda a,b:(HX+a*math.cos(AN)-b*math.sin(AN),HY+a*math.sin(AN)+b*math.cos(AN));qq=lambda L:[q(a,b) for a,b in L]
EA,EB,EC=214,92,-204   # il piatto del baccello: semiassi e altezza
lob=lambda t:1+.030*abs(math.sin(t*6.5+.6))+.012*math.sin(t*3+1)
piat=[(math.cos(t)*EA*lob(t),EC+math.sin(t)*EB*lob(t)) for t in np.linspace(0,2*math.pi,121)]
su_=[p for p in piat if p[1]<EC+4]
FA=cr(qq([(-218,-196),(-214,-164),(-198,-118),(-182,-70),(-170,-24),(-158,24),(-138,76),(-114,126),(-84,170),(-44,202),(2,213),(48,202),(86,170),(115,124),(138,74),(160,22),(173,-26),(185,-72),(200,-120),(215,-164),(218,-196)]),False,7)+[q(*p) for p in sorted(su_,key=lambda p:-math.atan2(-(p[1]-EC-6),p[0]))][::-1]
FA=cr(qq([(-218,-196),(-214,-164),(-198,-118),(-182,-70),(-170,-24),(-158,24),(-138,76),(-114,126),(-84,170),(-44,202),(2,213),(48,202),(86,170),(115,124),(138,74),(160,22),(173,-26),(185,-72),(200,-120),(215,-164),(218,-196)]),False,7)+[q(math.cos(t)*EA*lob(t),EC+math.sin(t)*EB*lob(t)) for t in np.linspace(0,-math.pi,60)]
BF=(360,276,850,830);X,Y=campo(BF);U=(X-HX)*math.cos(AN)+(Y-HY)*math.sin(AN);V=-(X-HX)*math.sin(AN)+(Y-HY)*math.cos(AN)
D=lambda a,b,ra,rb,h:h*np.sqrt(np.maximum(0,1-((U-a)/ra)**2-((V-b)/rb)**2));N_=lambda a,b,ra,rb,h:h*np.exp(-((U-a)/ra)**2-((V-b)/rb)**2);K=lambda L,w,h:cresta(U,V,L,w,h)
TH=np.arctan2(V-EC,U);LB=1+.030*np.abs(np.sin(TH*6.5+.6))+.012*np.sin(TH*3+1);er=np.hypot(U/EA,(V-EC)/EB)/LB
z=gonfia([FA],BF)*.80
# costole del baccello: dal labbro scendono verso il mento, e si perdono dove comincia il viso
ang=U/np.maximum(40,(330-V)*.52);z=z+3.4*np.cos(ang*21)*np.clip(sm(-60,-108,V)+sm(108,150,np.abs(U)+.25*V)*.9,0,1)*sm(210,120,V)
# occhi rovesciati, palpebre, borse
z=z-N_(-78,-30,56,42,27)-N_(82,-30,58,44,29)+D(-78,-31,52,41,36)+D(82,-31,54,42,37)
z=z+K([(-138,-44),(-104,-82),(-58,-92),(-22,-104)],20,15)+K([(22,-104),(60,-93),(108,-84),(144,-46)],20,15)
z=z-K([(-126,4),(-88,24),(-44,14)],10,9)-K([(46,14),(92,25),(132,4)],10,9)
# naso lungo, da santo: un osso solo dalla fronte alla punta
z=z+K([(0,-96),(3,-40),(5,16)],19,30)+D(5,50,31,36,44)+D(-23,60,21,18,20)+D(33,60,21,18,20)
# zigomi alti e guance succhiate dentro
z=z+D(-116,34,46,32,22)+D(122,34,46,32,22)-N_(-92,100,30,46,26)-N_(98,100,30,46,26)-K([(-44,70),(-62,96),(-70,130)],11,12)-K([(52,70),(70,96),(78,130)],11,12)
z=z+D(4,120,72,40,24)+D(2,176,42,24,20)-N_(2,154,40,9,10)
kf=rum(X.shape,22,41)*.55+rum(X.shape,8,42)*.35
MK=np.clip(-.12-(4-FASE)*.07+.24*kf+sm(120,200,np.abs(U))*.42+np.exp(-((U-82)/74)**2-((V+30)/56)**2)*.45+np.exp(-((U+78)/70)**2-((V+30)/52)**2)*.36+np.exp(-((np.abs(U-2)-94)/34)**2-((V-104)/52)**2)*.5+sm(150,205,V)*.4,0,1)
# il piatto, che guarda la luna, e il labbro tutto attorno
FORI=[(2,-64,34,20),(-164,-20,34,24),(-60,-24,43,29),(62,-28,43,29),(172,-26,33,23),(-114,30,50,34),(2,50,54,32),(112,32,50,34)]   # il settimo e' vuoto
zl=float(z[int(HY-112-BF[1]),int(HX-BF[0])]);piatto=zl-6+.62*(V-(EC+EB));m=er<1
z=np.where(m,piatto+1.6*rum(X.shape,6,43),z);z=z+17*np.sqrt(np.maximum(0,1-((er-1)*92/15)**2))
for a,b,ra,rb in FORI:e=np.hypot((U-a)/ra,(V-EC-b)/rb);z=z+10*np.sqrt(np.maximum(0,1-((e-1.10)*(ra+rb)/2/10)**2))-40*np.sqrt(np.maximum(0,1-(e/1.02)**2))
PELLE=pelle_unica(z,BF,(PO,PV,lambda x,y:np.where(m,np.clip(.12+.3*kf,0,1),MK)),.45,.58,.013,1.2,.018*rum(X.shape,2.5,44)+.05*m)
PF=PO[0];rg=lambda L,w,a=.3,b=.5,c=PF,dx=-3,dy=-5:riga(qq(L),w,a,b,c,dx,dy)
G=PELLE+sf(*q(82,-30),80,56,'#2c1840',.30,1)+sf(*q(-78,-30),74,50,'#2c1840',.18,1)+sf(*q(-92,102),30,46,'#1e1434',.42,1)+sf(*q(100,102),32,48,'#160e2c',.55,1)+sf(*q(6,40),40,40,'#9a5a72',.18,1)
# ── occhi: l'iride tramonta sotto la palpebra e ne resta una falce, come la luna
def occhio(O,ex,ey,r,seme,dx=0,dy=-27):
    R=random.Random(seme);A=cr(qq(O),True,8);x0,y0=q(ex,ey);s=f'<path d="{path(A)}" fill="#f1f0da"/>'+sf(x0+16,y0+22,46,16,'#8a7aa8',.45,0)+sf(x0-10,y0+4,30,14,'#ffffff',.65,0)
    for i in range(17):   # capillari: tutti verso la falce
        g=R.uniform(-.2,3.35);a,b=x0+math.cos(g)*58,y0+math.sin(g)*42;k=R.uniform(.35,.6);s+=brush([(a,b),(a+(x0-a)*k*.5+R.uniform(-5,5),b+(y0-22-b)*k*.5+R.uniform(-3,3)),(a+(x0-a)*k,b+(y0-22-b)*k)],3.1,.05,.9,'#a83a4e',.85,0)
    cx,cy=x0+dx,y0+dy;I=cerchio(cx,cy,29,29,40);J=cerchio(cx-1,cy-9,25,24,40) if FASE!=3 else cerchio(cx,cy,14,15,30)
    s+=sf(cx,cy+16,40,26,'#d8f04a',.55,1)+nero(I,7)+f'<path d="{path(I)}" fill="#e8ff6a"/>'+clip(I,hatch(el(cx,cy,29,29,10,170,14),el(cx,cy,20,20,10,170,14),24,2.2,0,'#6c8a1e',.9,lo=.5,hi=1)+brush(el(cx,cy,24,24,40,130,12),4,.3,.3,'#ffffe0',.95,0))+clip(I,nero(J,1)+f'<path d="{path(J)}" fill="#0c0a18"/>'+(brush(el(cx-4,cy-3,14,14,150,290,12),4.6,.35,.35,'#fdffdc',1,0) if FASE==3 else ''))
    return nero(A,9)+clip(A,s+f'<path d="{path(A[:len(A)//2+2],False)}" fill="none" stroke="#1a1030" stroke-width="22" opacity=".6" filter="url(#b0)"/>')
O1=[(-132,-24),(-116,-52),(-80,-66),(-44,-54),(-24,-24),(-46,2),(-80,12),(-112,2)];O2=[(28,-24),(48,-55),(84,-68),(122,-53),(138,-22),(116,4),(84,13),(50,3)]
if FASE==3:O1,O2=[(-132,-20),(-116,-37),(-80,-44),(-44,-37),(-24,-19),(-46,6),(-80,15),(-112,6)],[(28,-19),(48,-38),(84,-46),(122,-37),(138,-18),(116,8),(84,16),(50,7)]
G+=occhio(O1,-78,-28,1,5,2)+occhio(O2,83,-29,1,6,-3) if FASE!=3 else occhio(O1,-78,-22,1,5,3,8)+occhio(O2,83,-23,1,6,-4,8)
if FASE==2:   # palpebre abbassate: da sotto filtra gia' la luce
    G='';O1,O2=[],[]
    G=PELLE+sf(*q(82,-26),84,58,'#2c1840',.42,1)+sf(*q(-78,-26),78,54,'#2c1840',.28,1)+sf(*q(-92,102),30,46,'#1e1434',.42,1)+sf(*q(100,102),32,48,'#160e2c',.55,1)+sf(*q(6,40),40,40,'#9a5a72',.18,1)
    for m_,sg in((-79,-1),(83,1)):
        LP=qq([(m_-53,-20),(m_-34,-4),(m_,6),(m_+34,-3),(m_+54,-19)]);G+=sf(*q(m_-8,-34),32,16,'#fbffe0',.55,1)+sf(*q(m_,10),44,12,'#d8f04a',.55,0)+brush(LP,14,.1,.1,INK,1,.05)+brush([(x,y+2.4) for x,y in LP],3.6,.35,.35,'#e4ff5c',1,.25)
        G+=''.join(brush(qq([(m_+a,9-abs(a)*.42),(m_+a*1.05,14-abs(a)*.36),(m_+a*1.12+3*math.sin(a),17+l_-abs(a)*.34)]),3.4,.1,.85) for a,l_ in((-45,3),(-36,8),(-30,2),(-19,6),(-6,3),(4,9),(17,2),(26,7),(39,5),(46,1)))
        G+=rg([(m_-52,-34),(m_-28,-60),(m_,-68),(m_+30,-60),(m_+54,-34)],6,.25,.3,PF,0,-5)+rg([(m_-44,30),(m_-14,39),(m_+18,38),(m_+42,28)],5.6,.3,.5,PF,0,6)+''.join(brush(qq(P),2.6,.3,.7,'#7a4a6e',.75) for P in([(m_-30,-44),(m_-22,-28),(m_-26,-14)],[(m_-22,-28),(m_-10,-18)],[(m_+22,-50),(m_+14,-32),(m_+20,-14)],[(m_+14,-32),(m_+2,-24)]))
for O,sg in((O1,-1),(O2,1)) if FASE!=2 else ():
    G+=brush(qq(O[:5]),12,.12,.12,INK,1,.04)+brush(qq([O[4],O[5],O[6],O[7],O[0]]),6.5,.2,.2)
    m_=(O[0][0]+O[4][0])/2;G+=rg([(m_-58,-46),(m_-34,-74),(m_,-85),(m_+34,-75),(m_+58,-46)],6,.25,.3,PF,0,-5)+rg([(m_-46,12),(m_-20,25),(m_+14,26),(m_+44,13)],6.5,.3,.4,PF,0,6)+rg([(m_-36,30),(m_-8,40),(m_+24,34)],5,.3,.6,PF,0,6)+rg([(m_-22,46),(m_+2,51),(m_+18,46)],3.6,.3,.6,PF,0,5)
    G+=''.join(brush(qq([(m_+a,9-abs(a)*.12),(m_+a*1.12,19-abs(a)*.12)]),3,.1,.8) for a in(-34,-22,-10,4,16,30))
# rughe d'estasi: le sopracciglia si alzano al centro
G+=rg([(-150,-58),(-118,-92),(-70,-104),(-24,-116)],7.5,.3,.3,PF,-1,-6)+rg([(24,-116),(70,-105),(122,-94),(158,-60)],7.5,.3,.3,PF,-1,-6)+rg([(-13,-108),(-9,-88),(-16,-64)],6.5,.25,.6,PF,-4,0)+rg([(16,-108),(13,-88),(21,-64)],6.5,.25,.6,PF,5,0)
# naso
G+=rg([(24,-72),(20,-30),(24,8),(40,36),(52,58),(44,74)],8.5,.35,.2,None)+hatch(qq([(23,-60),(22,-20),(27,14),(42,40),(52,60)]),qq([(4,-56),(8,-16),(12,14),(24,36),(36,56)]),21,4,.05,lo=.35,hi=.95)+rg([(-20,-20),(-20,14),(-32,40),(-43,58),(-36,75)],6.5,.7,.25,PF,-4,-1)
G+=''.join(nero(qq(P),5)+sf(*q(a,66),9,5,'#000',.8,0) for a,P in((-20,[(-32,67),(-22,59),(-9,65),(-12,74),(-25,75)]),(29,[(18,65),(31,59),(42,67),(35,76),(22,74)])))+rg([(-12,78),(4,87),(20,78)],6.5,.3,.3,PF,0,5)+brush(qq([(-4,-40),(-2,6),(-6,36)]),5,.4,.5,'#fffde6',.75)+sf(*q(-4,42),11,14,'#fffde6',.8,0)
# pieghe e guance
G+=rg([(-46,72),(-64,98),(-72,128),(-66,156)],7.5,.25,.5,PF,-5,-1)+rg([(56,72),(73,98),(81,128),(75,156)],7.5,.25,.5,None)
G+=hatch(qq([(-148,48),(-124,92),(-96,132),(-70,160)]),qq([(-106,56),(-88,90),(-72,124),(-54,150)]),26,4.4,.06,lo=.35,hi=1)+hatch(qq([(166,24),(142,78),(114,124),(82,164)]),qq([(112,48),(96,86),(80,120),(56,152)]),40,5,.06,lo=.4,hi=1)+hatch(qq([(176,-40),(166,0),(158,30)]),qq([(146,-34),(140,4),(130,30)]),14,4.4,.05,lo=.4,hi=1)
# il labbro del baccello
lab=lambda k,t0,t1,n=60,d=0:[q(math.cos(t)*EA*lob(t)*k,EC+d+math.sin(t)*EB*lob(t)*k) for t in np.linspace(t0,t1,n)]
G+=f'<path d="{path(lab(1.02,-.05,math.pi+.05,60,18),False)}" fill="none" stroke="#1a1030" stroke-width="20" opacity=".45" filter="url(#b0)"/>'+brush(lab(1.0,-.02,math.pi+.02,40,15),8,.05,.05)+hatch(lab(1.0,.04,math.pi-.04,40,17),[(HX+(x-HX)*.86,y+46) for x,y in lab(1.0,.04,math.pi-.04,40,17)],62,4.4,.02,lo=.18,hi=.95)+brush(lab(.985,.3,math.pi-.1,40,2),4.6,.2,.2,'#fffff0',.9)+brush(lab(.93,-3.2,3.2,70,0),4.5,.02,.02,INK,.8,.2)
G+=''.join(brush([q(a,b),q(a+c,b+d)],3.4,.3,.6,INK,.8)+brush([q(a-1.5,b+3),q(a+c-1.5,b+d+3)],2,.3,.6,PF,.8) for a,b,c,d in((-30,-262,20,-6),(44,-256,22,4),(-106,-232,16,-8),(108,-236,18,6),(-196,-196,8,10),(190,-190,-8,12),(-60,-140,18,5),(66,-142,-16,6)))
# ═══ LA MONETA per la traversata, stretta tra i denti ═══
GB=G;G=''
BO=cr(qq([(-54,126),(-40,107),(-14,97),(5,101),(24,97),(47,108),(63,128),(56,156),(36,174),(6,180),(-26,174),(-47,156)]),True,8);BI=cr(qq([(-46,127),(-32,112),(-10,105),(5,108),(20,105),(40,113),(54,129),(48,152),(32,166),(6,171),(-22,166),(-40,152)]),True,8)
G+=sf(*q(4,186),50,10,'#1e1434',.55,0)+nero(BO,7)+clip(BO,volume(BO,('#cfc0ae','#75566a','#1e1028'),q(5,138),(70,46),44,8,.46)+''.join(brush(qq([(6+math.cos(t)*60,138+math.sin(t)*44),(6+math.cos(t)*50,138+math.sin(t)*34)]),2.6,.1,.6,INK,.8) for t in np.linspace(.1,3.04,15)))+nero(BI,5)+f'<path d="{path(BI)}" fill="#08040c"/>'
LG=cr(qq([(-33,166),(-30,146),(-16,136),(6,133),(28,136),(42,147),(43,166),(6,186)]),True,6);G+=clip(BI,nero(LG,6)+clip(LG,volume(LG,('#a87890','#4c2446','#14081a'),q(5,156),(44,30),30,7,.46)+''.join(brush(qq([(a,142+abs(a-5)*.3),(a*1.06,150+abs(a-5)*.3)]),2.6,.2,.5,'#c89ab0',.6) for a in(-22,-12,18,28))+brush(qq([(6,136),(7,150),(6,170)]),4,.2,.2,INK,.6)))
# l'obolo: argento vecchio, con la falce incisa, posato sulla lingua
mx,my=q(5,151);gm=-.10;ME=lambda a,b,dx=0,dy=0,n=40,t0=0,t1=6.283:[(mx+dx+math.cos(t)*a*math.cos(gm)-math.sin(t)*b*math.sin(gm),my+dy+math.cos(t)*a*math.sin(gm)+math.sin(t)*b*math.cos(gm)) for t in np.linspace(t0,t1,n)]
MO=ME(28,15.5);MS=ME(28,15.5,1,6);AG=('#fdffe8','#a9b4a2','#2c3240');mon=ombra(ME(28,15.5,0,6,16,.3,2.9),9,.8,'b0',1,5)+nero(MS,6)+nero(MO,6)+clip(MS,f'<path d="{path(MS)}" fill="#6c7470"/>'+hatch(ME(28,15.5,0,0,30,-.1,3.24),ME(28,15.5,1,7,30,-.1,3.24),30,2,0,lo=.9,hi=1))+brush(ME(28,15.5,0,.5,30,-.1,3.24),2.6,.1,.1)+clip(MO,volume(MO,AG,(mx,my),(36,20),44,8,.54)+brush(ME(23,12.2),2.2,0,0,INK,.85,.05,mn=1)+brush(ME(25.6,14,0,0,14,3.4,4.9),2.4,.3,.3,'#ffffff',1))
fa_=ME(15,8.6,0,.3);fb_=ME(13,7.2,6,-2.2);mon+=clip(fa_,f'<path d="{path(fa_)}" fill="#2c3038"/>'+f'<path d="{path(fb_)}" fill="#cfd6c4"/>')+brush([(x-1,y+1.6) for x,y in ME(15,8.6,0,.3,16,1.2,4.3)],2,.2,.2,'#ffffff',.95)+sf(mx+12,my-5,7,3.6,'#ffffff',.6,0)
den=''
for a,w,h,c in((-35,11,13,'#b8a46c'),(-22,13,17,'#d8c890'),(-7,16,19,'#e6daa8'),(12,16,17,'#dccd98'),(28,13,11,'#c4b27a'),(41,10,12,'#a8945c')):T_=cr(qq([(a-w/2,100),(a+w/2,100),(a+w*.50,100+h*.6),(a+w*.34,102+h),(a-w*.20,104+h),(a-w*.50,100+h*.6)]),True,5);den+=nero(T_,4.6)+clip(T_,volume(T_,('#f6f0cc',c,'#4a3038'),q(a,108),(w*.62,h*.7),16,5,.48)+brush(qq([(a-w*.12,104),(a-w*.06,102+h*.7)]),1.8,.2,.6,'#5a3a2a',.8))
G+=clip(BI,den+mon)+brush(qq([(-58,130),(-42,108),(-14,96),(5,101),(24,96),(49,108),(67,131)]),7,.2,.2)+rg([(-30,180),(6,187),(38,180)],4,.3,.4,PF,0,4)
G+=rg([(-64,122),(-74,136)],5,.3,.6,None)+rg([(74,124),(84,138)],5,.3,.6,None)
if FASE in(2,3):exec(compile(open('loto_bocche.py').read(),'loto_bocche.py','exec'))
BOCCA=G;G=GB+BOCCA
# lacrime di luna: gli hanno scavato due solchi
LU_P=('#fdffd0','#d6ee58','#5e7e1e')

for P,g in(([(-102,8),(-109,34),(-101,62),(-104,92),(-96,118),(-88,140)],7),([(-58,11),(-60,28),(-55,46)],5),([(102,9),(108,30),(101,54),(103,84),(95,108)],6.5))[slice(*{4:(0,3),3:(1,2)}.get(FASE,(0,0)))]:   # non tubicini: un velo sottile che segue la guancia, e la goccia in fondo
    L_=qq(P);x,y=L_[-1];G+=''.join(sf(a,b,11,15,'#dcf860',.30,0) for a,b in L_)+brush([(a+1.6,b+1) for a,b in L_],g+3.6,.25,.05,'#33401c',.85,.18)+brush(L_,g,.25,.05,'#c6e04e',1,.22)+brush([(a-g*.22,b) for a,b in L_],g*.36,.3,.2,'#fdffdc',.95,.2)
    B_=cr([(x,y-g*1.7),(x+g*.8,y-g*.1),(x+g*.62,y+g*.85),(x,y+g*1.15),(x-g*.62,y+g*.85),(x-g*.8,y-g*.1)],True,5);G+=ombra(B_[8:22],5,.6,'b0',2,3)+f'<path d="{path(B_)}" fill="#33401c" stroke="#33401c" stroke-width="4"/>'+clip(B_,volume(B_,('#f4ff9a','#b4d83c','#4a6c1c'),(x,y),(g*1.1,g*1.5),18,5,.58))+f'<circle cx="{x-g*.25:.1f}" cy="{y:.1f}" r="{g*.24:.1f}" fill="#fff"/>'
# una sanguisuga, attaccata allo zigomo
GS=G
SG=qq([(116,30),(131,37),(136,54),(126,70),(130,88)]);G+=ombra(SG,14,.6,'b0',4,5)+corda(SG,[7,14,17,14,5],('#8a5a6e','#3c2036','#0e0616'),0,1,1,4.4)+''.join(brush(qq([(a-19-w,b+8),(a-19,b+5),(a-19+w,b+8)]),2.4,.2,.2,INK,.9) for a,b,w in((146,27,5),(152,36,7),(154,46,8),(150,56,7),(145,66,6)))+brush(qq([(127,37),(130,53),(123,67)]),2.6,.3,.4,'#e0b0c4',.85)+sf(*q(114,28),8,6,'#7a1a30',.8,0)
if FASE<4:G=GS   # la sanguisuga arriva per ultima
# ═══ I PASSEGGERI ═══
exec(compile(open('loto_passeggeri.py').read(),'loto_passeggeri.py','exec'))
NK=corda([(604,760),(598,826),(606,900),(604,960)],[104,86,92,104],lambda t:tra(PO,PV,.25+.2*math.sin(t*9)),0,1,1,6)
NK+=sf(604,800,62,34,'#120a24',.75,1)+hatch([(652,770),(642,830),(650,900)],[(612,776),(606,830),(612,900)],26,4.6,.05,lo=.4,hi=1)
NK+=hatch([(552,800),(556,850),(552,900)],[(572,806),(574,850),(572,896)],12,3.6,.05,lo=.3,hi=.9)
testa=NK+ombra(FA[20:110],34,.55,'b2',8,20)+nero(FA,16 if FASE==4 else 19)+clip(FA,G)+passeggeri
