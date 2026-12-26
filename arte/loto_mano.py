# ═══ LA MANO: si e' aggrappato alla falchetta. sta per alzarsi ═══
MX,MY={3:(16,112),2:(38,262)}.get(FASE,(0,0));BM=(776,372,1060,800);Xd,Yd=campo(BM)   # nelle fasi giovani e' piu' in basso: sale lungo la falchetta
DO=cr([(838,478),(852,456),(876,452),(896,474),(904,510),(900,546),(884,572),(860,582),(840,566),(830,524)],True,8)
AV=Tubo([(796,790),(814,716),(836,640),(858,560),(866,520)],(58,48,40,46,50),seme=2,nodi=.02)
DM=[([(850,490),(845,456),(855,422),(868,400),(878,380)],(30,36,20,28,12)),
    ([(872,476),(902,441),(938,419),(967,420),(992,433),(1010,454)],(27,38,19,33,16,11)),
    ([(880,504),(916,478),(956,461),(985,465),(1010,482),(1025,507)],(28,39,20,34,17,11)),
    ([(884,532),(920,516),(960,506),(988,514),(1010,535),(1021,563)],(28,38,20,33,16,11)),
    ([(880,560),(912,556),(946,552),(970,563),(987,583),(995,608)],(25,33,17,28,14,10))]
TM=[Tubo(P,W,seme=i+3,nodi=.03) for i,(P,W) in enumerate(DM)];PM=[cerchio(*T.p(.985,.5),W[-1]*.54,W[-1]*.54,18) for T,(P,W) in zip(TM,DM)];zm=gonfia([DO,AV.giro()]+[(lambda k:T.A[:k]+T.B[:k][::-1])(int(len(T.A)*.42)) for T in TM],BM)*1.0;noc=np.zeros_like(Xd)
for i,(T,(P,W),pu) in enumerate(zip(TM,DM,PM)):
    v=gonfia([T.giro(),pu],BM)*1.08
    for j in((1,3) if i else (1,)):x,y=P[j];r=W[j]*.5;v=np.where(v>0,v+bolla_(Xd,Yd,x-2,y-2,r,r*.86,7),v);noc=np.maximum(noc,np.exp(-((Xd-x)**2+(Yd-y)**2)/(r*r*.6)))
    zm=np.maximum(zm,v)
for P,_ in DM[1:]:zm=zm+cresta(Xd,Yd,[P[1],((P[1][0]+862)/2,P[1][1]*.6+540*.4),(852,P[1][1]*.35+560*.65)],6,6)*(Xd<P[1][0]+4)   # tendini
zm=zm+cresta(Xd,Yd,[(846,584),(832,650),(816,716),(800,780)],5,5)+cresta(Xd,Yd,[(862,590),(848,640),(836,690)],4,4)
kd=.5*rum(Xd.shape,12,8)+.35*rum(Xd.shape,4,9)
MANO=pelle_unica(zm,BM,(PO,PV,lambda x,y:np.clip(.22+.3*kd+noc*.55+sm(560,700,Yd)*.5,0,1)),.46,.60,.013,1.0,-.30*sm(560,720,Yd)-.16*sm(900,850,Xd)+.05*noc)
def artiglio(T,l,w,g):   # unghia lunga e scheggiata: nasce da sotto la pelle
    a,b=T.p(.90,.5),T.p(1,.5);d=math.dist(a,b);f=((b[0]-a[0])/d,(b[1]-a[1])/d);e=lambda u,n:(b[0]+f[0]*u-f[1]*(n+g*(u/l)**2*(u>0)),b[1]+f[1]*u+f[0]*(n+g*(u/l)**2*(u>0)))
    Q=cr([e(-7,-w*.42),e(4,-w*.52),e(l*.5,-w*.44),e(l*.88,-w*.22),e(l*1.0,w*.02),e(l*.86,w*.12),e(l*.80,w*.26),e(l*.4,w*.46),e(4,w*.52),e(-7,w*.42)],True,5);return nero(Q,6.5)+clip(Q,volume(Q,('#ead8a8','#86664c','#221018'),e(l*.36,0),(l*.62,w*.7),22,5,.48)+hatch([e(2,-w*.1),e(l*.7,0)],[e(2,w*.5),e(l*.7,w*.3)],6,2.4,0,lo=.5,hi=1)+brush([e(0,-w*.24),e(l*.45,-w*.22),e(l*.8,-w*.06)],2.8,.2,.6,'#fff2cc',.9))+brush([e(-4,-w*.56),e(1,-w*.1),e(-3,w*.56)],4.4,.2,.2)
vene_=''.join(brush(P,3.6,.2,.6,'#4a3a66',.7) for P in([(850,600),(838,644),(842,676),(824,730)],[(838,644),(826,668)],[(876,540),(862,524),(868,500)]))
braccio=ombra(AV.B,26,.6,'b1',4,8)+nero(AV.giro(),13)+clip(AV.giro(),MANO+vene_+AV.tratti(44,5,.3,.8,.05,.85))
dita=''.join(ombra([T.p(t,.8) for t in(.3,.6,.85,1)],20,.62,'b0',3,12) for T in TM[1:])+ombra([TM[0].p(t,.6) for t in(.3,.7,1)],16,.5,'b0',5,8)+nero(DO,12)+''.join(nero(T.giro(),11)+nero(pu,11) for T,pu in zip(TM,PM))
SOP=[(776,372),(1060,372),(1060,590),(776,590)];dita+=clip(DO,MANO+vene_)+clip(SOP,nero(AV.giro(),.1)+clip(AV.giro(),MANO+vene_+AV.tratti(44,5,.3,.8,.05,.85)))
dita+=clip(DO,hatch([(900,500),(898,540),(880,572)],[(874,506),(872,538),(860,560)],12,3.6,.05,lo=.4,hi=1))
for i,T in enumerate(TM):
    A_,B_=T.A[int(len(T.A)*.17):],T.B[int(len(T.B)*.17):];dita+=artiglio(T,(20,31,35,31,26)[i],(12,13,14,13,12)[i],(2,5,7,6,4)[i])
    dita+=brush(A_,10,.25,.02,INK,1,0)+brush(B_,10,.25,.02,INK,1,0)+nero(PM[i],8)+clip(PM[i],MANO)+clip(T.giro(),MANO+T.tratti(26,4,.25,.8,.16,.97))
    for t in((.30,.36,.42,.74,.80) if i else (.36,.44)):dita+=riga([T.p(t+.012,.12),T.p(t-.012,.48),T.p(t+.012,.84)],3.8,.35,.35,PO[0],-1,-3,op=.75)

if FASE in(2,3):dita=ombra(AV.A,24,.5,'b1',-6,8)+nero(AV.giro(),13)+clip(AV.giro(),MANO+vene_+AV.tratti(44,5,.3,.8,.05,.85))+dita;braccio=''   # qui il braccio esce dall'acqua davanti ai petali di dietro
if FASE in(2,3):sposta=lambda t:f'<g transform="translate({MX} {MY})">{t}</g>';braccio,dita=sposta(braccio),sposta(dita)
