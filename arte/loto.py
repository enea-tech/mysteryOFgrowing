# Loto Stralunato: la prua di una barca affondata, piantata in piedi sul molo. dentro c'e' il traghettatore: la testa e' il baccello del loto, e nei fori dei semi stanno ancora i suoi passeggeri. un posto e' libero
from fumetto import *
from finitura import sfoca
random.seed(71)
FASE=globals().get('FASE',4)   # 0 il seme ha gia' una bocca; 1 il bocciolo, col volto che preme sotto i petali; 2 occhi chiusi, tre a bordo; 3 si sveglia e ti guarda, cinque a bordo; 4 il traghettatore
LE=('#d9c8a4','#7a6352','#1d141f')        # legno slavato
AL=('#a9b46a','#445a3c','#0d1a1a')        # legno marcio d'alghe
RS=('#ea9468','#96402f','#2a0e1c')        # vernice rossa
PO=('#eef0cc','#96a274','#252c30')        # baccello
PV=('#d6bede','#745888','#1e1334')        # baccello che marcisce
SE=('#f6eccc','#b3a27c','#3a2c40')        # semi
LN=('#fbffb8','#cbe046','#56761e')        # luna
OT=('#f6d47c','#9c6a2a','#26131f')
VD=('#a2dcc0','#2f7d6e','#0b222c')
el=lambda cx,cy,rx,ry,a,b,n=40:[(cx+math.cos(math.radians(a+(b-a)*i/n))*rx,cy+math.sin(math.radians(a+(b-a)*i/n))*ry) for i in range(n+1)]
def rum(sh,s,seme):g=sfoca(np.random.default_rng(seme).normal(0,1,sh).astype(np.float32),s);return g/g.std()
def campo(box):Y,X=np.mgrid[box[1]:box[3],box[0]:box[2]].astype(np.float32);return X,Y
def dist(X,Y,P,n=6):
    d=np.full(X.shape,1e9,np.float32)
    for x,y in cr(P,False,n):d=np.minimum(d,(X-x)**2+(Y-y)**2)
    return d
cresta=lambda X,Y,P,w,h:h*np.exp(-dist(X,Y,P)/(w*w))
bolla_=lambda X,Y,x,y,a,b,h:h*np.sqrt(np.maximum(0,1-((X-x)/a)**2-((Y-y)/b)**2))
def ombra(P,w=26,o=.55,f='b1',dx=6,dy=12):return f'<path d="{path([(x+dx,y+dy) for x,y in P],False)}" fill="none" stroke="#0a0614" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round" opacity="{o}" filter="url(#{f})"/>'
def grana(u,v,seme,lu=5):   # venature: rumore stirato lungo la fibra. u di traverso, v lungo
    t=np.random.default_rng(seme).normal(0,1,(256,1024)).astype(np.float32);k=np.exp(-np.linspace(-2.2,2.2,2*lu+1)**2);k/=k.sum();t=np.apply_along_axis(lambda c:np.convolve(np.r_[c[-lu:],c,c[:lu]],k,'valid'),0,t);t/=t.std();return t[(np.floor(v).astype(int))%256,(np.floor(u).astype(int))%1024]
# ═══ LO SCAFO ═══
RL=cr([(606,42),(560,74),(478,150),(398,262),(332,410),(288,570),(266,720),(262,860),(272,1000),(292,1128)],False,8)
RR=cr([(606,42),(654,76),(738,152),(822,268),(890,412),(932,572),(952,722),(950,862),(934,1000),(908,1128)],False,8)
RE=cr([(612,40),(690,74),(792,158),(884,278),(954,418),(998,572),(1018,722),(1016,862),(996,1000),(962,1128)],False,8)
BB=(226,16,1040,1146);X,Y=campo(BB)
fx=lambda P:np.interp(Y,[p[1] for p in P],[p[0] for p in P]).astype(np.float32)
xl,xr,xe=fx(RL),fx(RR),fx(RE);S=np.clip((X-xl)/np.maximum(8,xr-xl)*2-1,-1.05,1.05);dr=np.sqrt(np.minimum(dist(X,Y,RL,3),dist(X,Y,RR,3)))
giro_=RL+RR[::-1];hull=RL+RE[::-1]
zc=-(xr-xl)*.17*np.sqrt(np.maximum(0,1-S*S))
NP=11;f=(S+1)/2*NP;fr=f-np.floor(f);seam=np.minimum(fr,1-fr)*(xr-xl)/NP
zp=zc+2.6*(1-(2*fr-1)**2)-6*np.exp(-(seam/2.4)**2);u_=(S+1)*300+np.floor(f)*77;gr=grana(u_,Y/9+np.floor(f)*31,3)*.62+grana(u_*1.9,Y/5,4)*.38
zp=zp+1.15*gr
COS=[(150,0),(462,1),(560,2),(658,3),(756,4),(854,5)];cost=np.zeros_like(X)
for y0,i in COS:   # le costole della barca: scendono ai lati come quelle di un petto
    e=(Y-y0-58*np.abs(S)**1.5-4*np.sin(S*7+i))/15;cost=np.maximum(cost,np.sqrt(np.maximum(0,1-e*e)))
zp=zp+cost*17+cost*1.2*grana(Y*5,(S+1)*30,5)
marcio=np.clip(.5+.42*rum(X.shape,24,6)+.2*rum(X.shape,7,7)+sm(560,980,Y)*.5-cost*.35,0,1)
DENTRO=pelle_unica(zp,BB,(LE,AL,lambda x,y:marcio),.34,.50,.014,1.0,.012*rum(X.shape,2,8)-.05*sm(0,1,1-np.abs(S)))
# falchetta e fianco dipinto
zb=np.where(dr<27,34*np.sqrt(np.maximum(0,1-(dr/27)**2)),0)+3*np.sin(np.clip(dr,0,27)/27*9.4);un=np.where(X<606,dr*np.sign(xl-X),dr*np.sign(X-xr));gb=grana(un*6+400,Y/11,9);zb=zb+1.3*gb
S2=np.clip((X-xr)/np.maximum(6,xe-xr),0,1);f2=S2*4;fr2=f2-np.floor(f2);zf=44*np.sqrt(np.maximum(0,1-(S2*.96)**2))+4*(1-fr2)-5*np.exp(-(np.minimum(fr2,1-fr2)*(xe-xr)/4/2)**2)+1.1*grana(S2*400+np.floor(f2)*90,Y/9,10)
scr=rum(X.shape,16,11)*.7+rum(X.shape,5,12)*.5+.35*gb;vern=np.clip(sm(-.35,-.05,scr)-sm(1010,1110,Y)*.9,0,1);zb=zb+1.4*vern;zf=zf+1.4*vern
BORDO=pelle_unica(zb,BB,(LE,RS,lambda x,y:vern),.47,.56,.012,1.0,.012*rum(X.shape,2,8))
FIANCO=pelle_unica(zf,BB,(LE,RS,lambda x,y:vern),.46,.52,.012,1.0,.012*rum(X.shape,2,13)-.10*S2)
at_s=lambda s,y:(lambda a,b:a+(b-a)*(s+1)/2)(float(np.interp(y,[p[1] for p in RL],[p[0] for p in RL])),float(np.interp(y,[p[1] for p in RR],[p[0] for p in RR])))
R=random.Random(4);barca=nero(hull,17)+clip(RR+RE[::-1],FIANCO)+clip(giro_,DENTRO)
c=''
for k in range(1,NP):   # fessure tra le assi
    s=k/NP*2-1;ys=[90+R.uniform(0,30)+i*(1010/12) for i in range(13)];c+=brush([(at_s(s,y)+1.2*math.sin(y*.05+k),y) for y in ys],3.8,.04,.04,INK,.85,.30)
for y0,i in COS:
    e=[(s,y0+58*abs(s)**1.5+4*math.sin(s*7+i)) for s in np.linspace(-1,1,26)];c+=brush([(at_s(s,y),y+16) for s,y in e],8.5,.02,.02,INK,.95)+brush([(at_s(s,y),y-15) for s,y in e],5,.02,.02,INK,.9)+''.join(brush([(at_s(s,y)+R.uniform(-2,2),y+14),(at_s(s,y)-3,y+R.uniform(-2,7))],3.4,.1,.8,INK,.85) for s,y in [(s+R.uniform(-.02,.02),y0+58*abs(s)**1.5) for s in np.linspace(-.96,.96,44)])
    c+=''.join(f'<circle cx="{at_s(s,y0+58*abs(s)**1.5):.1f}" cy="{y0+58*abs(s)**1.5:.1f}" r="4.6" fill="#8a5a3c" stroke="{INK}" stroke-width="3.4"/>' for s in(-.82,-.45,.45,.82))
c+=f'<path d="{path(RL,False)}" fill="none" stroke="#06040e" stroke-width="120" opacity=".62" filter="url(#b2)"/><path d="{path(RR,False)}" fill="none" stroke="#06040e" stroke-width="56" opacity=".42" filter="url(#b1)"/>'+sf(604,700,330,340,'#070410',.62,3)+sf(604,900,320,260,'#070410',.5,3)
barca+=clip(giro_,c)
c=''
for k in(1,2,3):c+=brush([(float(np.interp(y,[p[1] for p in RR],[p[0] for p in RR]))*(1-k/4)+float(np.interp(y,[p[1] for p in RE],[p[0] for p in RE]))*k/4,y) for y in np.linspace(100,1130,14)],5,.1,.02,INK,.9,.15)
c+=''.join(brush([(xe_-1,y+R.uniform(-6,6)),(xe_-R.choice((9,14,30,42)),y+R.uniform(-6,9))],R.uniform(3,5),.05,.85) for y in range(150,1125,26) for xe_ in [float(np.interp(y,[p[1] for p in RE],[p[0] for p in RE]))])
barca+=clip(RR+RE[::-1],c+f'<path d="{path(RR,False)}" fill="none" stroke="#0a0614" stroke-width="62" opacity=".5" filter="url(#b1)"/>')
# ═══ IL BUCO: di qui e' entrata l'acqua, e adesso entra la luna ═══
CX,CY=604,292;RB=random.Random(9);n=26;su=[];gi=[]
for i in range(n+1):
    u=-1+2*i/n;h=math.sqrt(max(0,1-u*u))**.8;j=RB.uniform(-9,9)+(17 if i%3==1 else -9 if i%3==2 else 0);x=CX+u*158;su.append((x+RB.uniform(-2,2),CY-10-h*142+j));gi.append((x,CY+10+h*146+RB.uniform(-14,14)))
HO=su+gi[::-1];HI_=[(CX+(x-CX)*.955-1,CY+(y-CY)*.945+5) for x,y in HO]
luna=f'<rect x="400" y="100" width="420" height="420" fill="#241a52"/>'+sf(604,306,165,160,'#4a3a80',.45,1)+sf(604,306,146,146,'#d8f060',.55,0)
LU_=cerchio(604,306,130,130,60);luna+=nero(LU_,9)+clip(LU_,volume(LU_,LN,(596,296),(165,165),70,12,.60,.42)+''.join(nero(cerchio(x,y,a,b,20),4.5)+f'<path d="{path(cerchio(x,y,a,b,20))}" fill="#6c8420"/>'+brush(el(x,y,a*.8,b*.8,20,150,10),b*.36,.3,.3,'#f8ffb0',.9,0)+hatch(el(x,y,a,b,190,350,8),el(x+2,y+3,a*.5,b*.5,190,350,8),7,2.6,0,lo=.5,hi=1) for x,y,a,b in((540,246,20,14),(604,206,13,8),(660,238,24,17),(574,290,10,7),(690,296,13,11),(512,312,12,13)))+''.join(brush(el(604,306,126-k*7,126-k*7,300+k*4,392-k*6,12),3.6,.2,.4,INK,.75) for k in range(4)))
if FASE<4:   # la luna cresce con lui: nuova, falce, mezza, gobba, piena
    tm=(-.86,-.42,.08,.56)[FASE];rl_=lambda P:[(604+(x-604)*.94-(y-306)*-.34,306+(x-604)*-.34+(y-306)*.94) for x,y in P];LS=rl_(el(604,306,134,134,-90,90,40)+el(604,306,134*tm,134,90,-90,40));luna+=clip(LU_,f'<path d="{path(LS)}" fill="#2d235c"/>'+brush(rl_(el(604,306,134*tm,134,90,-90,30)),5,.05,.05,INK,.9)+hatch(rl_(el(604,306,134*tm,134,80,-80,24)),rl_(el(604,306,134*tm+22,130,80,-80,24)),40,3.4,0,INK,.75,lo=.3,hi=1)+clip(LS,''.join(brush(el(x,y,a,b,0,350,14),2.6,.1,.1,'#41367e',.9) for x,y,a,b in((604,206,13,8),(660,238,24,17),(690,296,13,11),(640,352,20,13),(596,392,14,9))[:5 if FASE==0 else 3])))
stel=''.join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#efeaff"/>' for x,y,r in((470,220,2.4),(482,190,1.6),(734,206,2),(746,250,1.6),(742,330,2.2),(462,340,2)))
barca+=ombra(HO+HO[:1],20,.7,'b1',3,8)+nero(HO,13)+clip(HO,f'<path d="{path(HO)}" fill="#8f7a5a"/>'+hatch(su,[(x,y+26) for x,y in su],52,3,0,lo=.4,hi=1)+brush([(x+2,y+7) for x,y in su],5,.05,.05,'#f4f0b0',.9))+nero(HI_,7)+clip(HI_,luna+stel)+sf(604,230,180,100,'#e6ff7a',.07,3)
barca+=''.join(brush([(at_s(s,y),y),(at_s(s,y)+R.uniform(-4,4),y-l*.5),(at_s(s,y)+R.uniform(-5,5),y-l)],4.6,.1,.8) for s,y,l in((-.32,172,34),(.05,146,28),(.36,178,40),(-.6,238,44),(.64,250,50)))
# ═══ FALCHETTA, anello e campana ═══
ST=lambda P,a:[(x+a*n_[0],y+a*n_[1]) for (x,y),n_ in zip(P,[(lambda d:(-(d[1])/math.hypot(*d),d[0]/math.hypot(*d)))((P[min(len(P)-1,i+1)][0]-P[max(0,i-1)][0],P[min(len(P)-1,i+1)][1]-P[max(0,i-1)][1])) for i in range(len(P))])]
def falca(P,v):
    A,B=ST(P,-25*v),ST(P,25*v);Q=A+B[::-1];s=ombra(B if v>0 else A,20,.6,'b1',6,8)+nero(Q,14)+clip(Q,BORDO+brush([p for p in ST(P,9*v)][::4],4.4,.05,.05,INK,.85)+hatch(ST(P,-24 if v<0 else 24)[::4],ST(P,-2 if v<0 else 2)[::4],64,4,.05,lo=.12,hi=1.15))
    return s+''.join(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="6.4" fill="#c08a52" stroke="{INK}" stroke-width="4.4"/><circle cx="{x-2:.0f}" cy="{y-2:.0f}" r="2" fill="#ffe8b0"/>' for x,y in [ST(P,-8*v)[i] for i in range(8,len(P)-3,11)])
falche=falca(RR,-1)+falca(RL,1)
TP=cr([(566,34),(584,6),(606,-10),(632,8),(650,38),(674,84),(640,108),(604,118),(570,106),(536,82)],True,6);falche+=ombra(TP[len(TP)//3:len(TP)*4//5],16,.6,'b1',2,8)+nero(TP,13)+clip(TP,volume(TP,lambda x,y:tra(OT,VD,.55+.4*math.sin(x*.09+y*.13)),(604,54),(74,72),44,9,.46)+hatch([(664,50),(660,86),(620,108)],[(636,54),(632,78),(606,92)],14,4,.05,lo=.4,hi=1))+''.join(nero(cerchio(x,y,6,6,14),4)+f'<circle cx="{x-1}" cy="{y-1}" r="4.4" fill="#e8c070"/>' for x,y in((584,84),(630,86)))
CO_L=('#e6cf9c','#8d6f4a','#281a22')
AE=el(606,52,19,21,0,360,30);fune=ombra(AE[2:14],8,.6,'b0',2,5)+brush(AE,15,0,0,INK,1,.03,mn=1)+brush(AE,7.5,0,0,'#8c8a86',1,.03,mn=1)+brush(AE[12:22],3,.3,.3,'#e8f0e0',.9)+corda([(604,66),(588,58),(548,60),(470,92),(388,160),(322,214),(300,262),(296,300)],[15,15,15,15,15,15,14],CO_L,1,1,1,5.5)+''.join(brush([(x-6,y+4),(x+1,y-1),(x+7,y-5)],3.4,.2,.3) for x,y in cr([(560,58),(470,92),(388,160),(322,214),(300,262),(297,292)],False,8))
CP=cr([(280,300),(312,300),(326,320),(332,356),(340,386),(356,404),(296,416),(238,404),(254,386),(262,356),(268,320)],True,8);BC=el(297,404,59,14,0,360,40)
camp=ombra(CP[len(CP)//5:len(CP)//2],20,.0001)+nero(CP,12)+nero(BC,12)+f'<path d="{path(BC)}" fill="#140c18"/>'+corda([(298,392),(300,420),(302,434)],[8,8,24],OT,0,1,1,5)+clip(CP+[],volume(CP,lambda x,y:tra(OT,VD,sm(.2,.9,.5+.5*math.sin(x*.07+y*.045)+.25*math.sin(y*.16))),(292,352),(56,76),48,10,.46)+brush(el(297,382,46,10,175,5,14),5,.1,.1)+brush(el(297,374,42,9,175,5,14),3,.1,.1,'#ffe9a8',.8)+hatch([(322,316),(330,350),(344,396)],[(306,318),(312,352),(318,398)],20,3.8,.04,lo=.4,hi=1)+brush([(282,316),(276,350),(268,384)],7,.3,.4,'#fff6cc',.85))+f'<path d="{path(el(297,404,59,14,0,180,24)+el(297,404,50,8,180,0,24))}" fill="#c08a3a"/>'
exec(compile(open('loto_testa.py').read(),'loto_testa.py','exec'));exec(compile(open('loto_mano.py').read(),'loto_mano.py','exec'));exec(compile(open('loto_fiore.py').read(),'loto_fiore.py','exec'))
fune+=corda([(596,58),(598,74),(607,80)],[15,17,13],CO_L,1,1,1,5)
if FASE<4:exec(compile(open('loto_giovane.py').read(),'loto_giovane.py','exec'))
else:S_=barca+braccio+dietro_fiore+testa+davanti_fiore+falche+dita+davanti_barca+fune+camp+altare
salva(f'strati/loto{"" if FASE==4 else f"-{FASE}"}.svg',1200,1200,f'<g transform="translate(34 32) scale(.965)">{S_}</g>')
