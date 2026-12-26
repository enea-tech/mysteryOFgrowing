# Le eta' della Capelvenere. 1: un ciuffo buca la terra. 2: la testa affiora, spettinata, e a sinistra spuntano le prime unghie.
# 3: la prima mano esce e afferra i capelli. 4: comincia la treccia, e la seconda mano cerca una ciocca. Poi l'adulta (capelvenere.py)
import capelvenere as K
from capelvenere import *
from resina import _n
def tra(D,s,da,a,rot=0.):   # la stessa mano, spostata: da -> a, con la sua scala
    c,q=math.cos(math.radians(rot)),math.sin(math.radians(rot));f=lambda p:(a[0]+s*((p[0]-da[0])*c-(p[1]-da[1])*q),a[1]+s*((p[0]-da[0])*q+(p[1]-da[1])*c));return dict(DORSO=[f(p) for p in D['DORSO']],DITA=[([f(p) for p in P],[w*s for w in W]) for P,W in D['DITA']],nocche=[(f(a_),f(b_)) for a_,b_ in D['nocche']])
class Foglio:   # quello che c'e' gia' sul foglio: M per il contorno grosso, V per tutto quello che si vede
    def __init__(s):s.M,s.V,s.s=np.zeros((N,N),np.float32),np.zeros((N,N),np.float32),''
    def testa(s,dy,ciglia):f,m=fronte(dy,ciglia);s.s+=f;s.M=np.maximum(s.M,m);s.V=np.maximum(s.V,m)
    def capelli(s,C,seme=700):s.s+=sotto(C.M,s.V,4,10,6,.6)+C.dipingi(seme,3.2);s.M=np.maximum(s.M,C.MP);s.V=np.maximum(s.V,C.M)
    def felci(s,*F):
        for q in F:f,k=felce_v(*q);s.s+=sotto(k,s.V,6,10,7,.65)+f;s.V=np.maximum(s.V,k)
    def mano(s,D,US,sd,giri=(),su=None):   # su: la ciocca che passa tra le dita, se c'e'
        A,H,m,p,dd=braccio(**D);solo=D['gomito'] is None;us=[unghia(r,*v) for (r,*_),v in zip(dd,US)];s.s+=sotto(m,s.V)+pelle_(H,m,p,sd)
        if A:s.s+=ossa_china(A,D['verso'],solo)+avvolti(A,giri,sd)
        s.s+=dita_china(dd)+''.join(a for a,_ in us);s.M=np.maximum(s.M,m)
        for _,k in us:s.M=np.maximum(s.M,k)
        s.V=np.maximum(s.V,s.M)
    def fine(s,P=None,C=None,seme=720):   # C: i capelli che ricadono fuori, davanti alla terra
        F=C.M if C else np.zeros((N,N),np.float32);terra=np.clip(YY-riga(-8),0,1)*np.clip(riga(60)-YY,0,1)*sm(196,180,np.abs(XX-600));zo=terra_(P);t=''
        if C:
            vaso=masc([(384,858),(388,922),(398,936),(410,1110),(780,1110),(812,936),(822,922),(824,858)]);fa=sm(650,748,YY+rm_(9,64)*7);t=ombra(F*fa,9,15,9,.70,np.clip(np.maximum(s.V,np.maximum(terra,vaso))*(1-F),0,1))+tinta_(INK,contorno_k(C.MP,9,62)*(1-s.V*.999)*fa)+tinta_(INK,contorno_k(C.MP,3.4,63)*fa)+C.dipingi(seme,3.2,dove=fa);t='<linearGradient id="cad" gradientUnits="userSpaceOnUse" x1="0" y1="636" x2="0" y2="742"><stop offset="0" stop-color="#000"/><stop offset="1" stop-color="#fff"/></linearGradient><mask id="mcad" maskUnits="userSpaceOnUse" x="0" y="0" width="1200" height="1200"><rect width="1200" height="1200" fill="url(#cad)"/></mask><g mask="url(#mcad)">'+t+'</g>';s.V=np.maximum(s.V,F)
        return tinta_(INK,contorno_k(s.M,12,61)*(1-terra))+s.s+zo+t
def cute():   # la cima della testa che affiora: pelle tirata, sangue dove nascono i capelli
    m=masc(cr([(512,900),(506,850),(522,818),(556,798),(600,791),(644,798),(678,819),(694,850),(688,900)],True))*np.clip(riga(-8)-YY+.5,0,1);n1,n2=rm_(22,670),rm_(6,671);H=gonfia(m,60,800,4)+n1*1.2+n2*.8+rm_(3,672)*.5;P=[(544,824),(560,814),(580,808),(600,806),(620,808),(640,814),(656,824)];a=np.zeros((N,N),np.float32)
    for x,y in P:a=np.maximum(a,np.exp(-(((XX-x)/13)**2+((YY-y-3)/11)**2)))
    ve=np.zeros((N,N),np.float32)
    for Q,w in(([(518,856),(530,838),(524,822)],3),([(682,858),(670,840),(676,824)],3)):s_,d,t,_=lin(Q,14);ve[s_]=np.maximum(ve[s_],np.exp(-(d/w)**2)*punta(t,.2,.3))
    p=fondi(PEL,LIV,np.clip(.30+.30*n1+.35*sm(620,690,XX),0,1));p=fondi(p,ROT,a*.95);p=fondi(p,('#7a5a9a','#3a2458','#140a24'),ve*.75);p=fondi(p,('#6a4a3a','#33201e','#120a10'),np.clip(sm(838,856,YY+n1*6)*.8,0,1));s=pelle_(H+5*a+3*ve,m,p,673,8);R=random.Random(12)
    for x,y in P:
        for _ in range(3):u,v=x+R.uniform(-11,11),y+R.uniform(4,15);s+=f'<ellipse cx="{u:.1f}" cy="{v:.1f}" rx="{R.uniform(1.6,3.1):.1f}" ry="{R.uniform(1.8,3.6):.1f}" fill="#7a0c20" opacity=".9"/><circle cx="{u-.7:.1f}" cy="{v-1:.1f}" r=".9" fill="#ff9a90" opacity=".8"/>'
    return s,m
def ciocca(C,P,W,seme,z=0,n=4,**k):   # una ciocca che nasce sottile dalla pelle; torna i capelli che le scappano
    k.setdefault('fili',8);sciolta(C,P,W,n,seme,z0=z,**k);return ribelli(Riga(P,[max(w,16) for w in W]),2,seme+900,a=.45,b=.86,lun=(26,58))
# ═══ 1. IL CIUFFO
def fase1():
    F=Foglio();s,m=cute();F.s+=s;F.M=F.V=m;C=Chioma();rb=''
    for i,(P,W) in enumerate((([(560,820),(540,764),(500,726),(450,716),(410,744)],[7,24,29,28,30]),([(642,820),(660,766),(700,732),(748,732),(784,766)],[7,24,28,27,29]),([(580,814),(566,744),(536,684),(488,650),(438,656)],[7,26,31,30,32]),([(622,814),(636,746),(668,690),(712,666),(756,682)],[7,25,29,28,30]),([(594,812),(590,740),(596,672),(576,614),(536,584)],[7,26,31,29,29]),([(608,812),(616,744),(622,682),(648,632),(692,612)],[7,24,28,27,28]))):rb+=ciocca(C,[(600+(x-600)*(1 if j==0 else .80),812+(y-812)*(1 if j==0 else .68)) for j,(x,y) in enumerate(P)],[w*.86 for w in W],31+i,z=4*i,lung=.42,sparsi=1.3,fili=6,gr=1.05,apre=.8)
    F.capelli(C);F.s+=rb;F.felci(([(556,838),(512,806),(462,804),(412,832)],4,31,911),([(646,838),(694,802),(744,800),(794,828)],5,31,912));return F.fine([(398,868),(402,850),(420,843),(450,846),(480,840),(512,843),(530,832),(552,846),(576,838),(602,847),(628,839),(652,847),(672,834),(694,844),(726,839),(756,845),(782,843),(797,850),(800,868),(740,900),(600,910),(460,900)])
# ═══ 2. LA TESTA AFFIORA: nessuno li ha ancora pettinati
def fase2():
    F=Foglio();F.testa(28,False);D=dict(P=None,W=None,DORSO=None,gomito=None,seme=605,verso=-1,nocche=[],DITA=[([(422,872),(418,838),(408,804)],[25,24,17]),([(450,876),(447,828),(438,782)],[26,25,17]),([(477,880),(478,836),(474,796)],[24,23,16])])
    F.mano(D,((20,16,821,1.,2.),(24,17,822,1.,2.),(22,15,823,0.,1.)),621);C=Chioma();rb=''
    for i,(P,W,z,q) in enumerate((   # la fontana spettinata: nasce lungo l'attaccatura, sale e ricade
        ([(676,800),(704,734),(752,690),(812,694),(850,744),(858,806)],[14,38,42,40,37,36],0,{}),([(528,800),(500,730),(450,680),(384,664),(334,700),(318,764)],[14,38,42,40,37,36],2,{}),
        ([(560,776),(536,690),(486,618),(416,584),(352,606),(330,664)],[16,42,48,45,42,40],10,{}),([(642,776),(664,690),(712,616),(778,590),(834,620),(850,676)],[16,42,46,44,41,40],12,{}),
        ([(612,768),(626,680),(660,590),(712,524),(772,508)],[16,42,48,46,42],20,{}),([(586,768),(576,680),(588,590),(566,508),(508,462)],[16,44,50,47,43],24,{}))):rb+=ciocca(C,P,W,51+i,z=z,n=5,lung=.72,sparsi=1.25,**q)
    for i,(x,y) in enumerate([(x,min(850,y+28)) for x,y in HL[2:-2]]):   # la radice dei capelli: ognuno si alza dal suo punto
        k=(x-600)/122;e=(0,46,14,70,28,90)[(i*5)%6];rr=C.metti(Riga([(x,y+9),(x+k*7,y-16),(x+k*3,y-54-e*.3),(600+k*(96+e*.3),718-e*.6),(600+k*(104+e*.7),690-e)],[3,18,24,18,3],.55),lambda t,k=k,i=i:24+13*math.sqrt(max(0,1-k*k))+4*(i%2)-34*float(sm(.50,1,t)),i+130,luce=((.36,.08,1.),(.62,.05,.5)),cupo=.10*abs(k),fg=(1.8,5.5))
        for u in(-.55,-.15,.25,.60):C.fini+=filo([rr.p(.10+.13*q+.03*math.sin(u*9+i),u*(1-.3*q/6)) for q in range(7)],1.7,random.Random(i*9+int(u*20)))
    F.capelli(C);F.s+=rb;F.felci(([(470,612),(424,562),(372,538),(318,544)],5,40,921),([(704,700),(746,752),(774,790)],4,36,922))
    G=Chioma();ciocca(G,[(634,622),(638,684),(664,738),(704,792),(726,858),(728,924)],[20,30,33,33,31,30],71,z=6,lung=.45,fili=6);ciocca(G,[(572,630),(570,686),(548,738),(518,794),(508,850),(514,898)],[18,26,28,27,25,24],73,z=4,n=3,lung=.42,fili=5)
    return F.fine(None,G)
# ═══ 3. LA PRIMA MANO: esce e se li prende tutti
US=((26,17,801,1.,3.),(32,16,802,1.,5.),(36,16,803,1.,6.),(22,15,804,0.,2.),(30,13,805,1.,5.))
def tronco(C,P,W,n=5,seme=80):   # i capelli raccolti nel pugno, prima di essere treccia
    A=Riga(P,W)
    for i in range(n):o=(i-(n-1)/2)/((n-1)/2);R=random.Random(seme+i);C.metti(Riga([A.p(q,o*.66+.10*math.sin(q*6+i*2)) for q in(0,.25,.5,.75,1)],[A.w(q)*.46 for q in(0,.25,.5,.75,1)],.62),lambda t,o=o,i=i:-34+44*float(sm(0,.34,t))+5*math.sin(i*2.4+t*4)-8*abs(o),seme*3+i,luce=((.36+.05*o,.07,1.),(.66,.05,.6)),fg=(1.9,6.))
def fase3():
    F=Foglio();F.testa(8,True);C=Chioma()
    sciolta(C,[(588,572),(566,500),(518,440),(446,410),(374,430),(334,490),(340,556)],[60,60,58,56,52,50,48],4,83,z0=16);sciolta(C,[(606,570),(604,494),(628,424),(612,352),(556,312),(490,316)],[56,56,54,50,48,46],4,85,z0=32);sciolta(C,[(624,574),(652,510),(700,458),(760,446),(806,482)],[48,48,46,43,40],3,87,z0=22,lung=.8)
    tronco(C,[(600,712),(596,640),(604,556)],[140,112,92]);tirati(C,8);F.capelli(C);F.s+=ribelli(Riga([(600,700),(598,640),(604,580)],[130,110,90]),8,43,lun=(30,70))+ribelli(Riga([(566,500),(518,440),(446,410)],[58]*3),5,44,lun=(36,80))
    F.felci(([(556,664),(510,656),(474,690),(452,734)],5,40,931),([(650,650),(700,644),(744,680),(760,730)],6,42,932),([(700,458),(738,404),(784,382)],4,38,933))
    da,a=(606,366),(606,574);h=tra(SX,.96,da,a);F.mano(dict(P=[(450,895),(420,822),(398,752),(404,694),(437,648)],W=[54,50,47,48,41],gomito=None,seme=600,verso=-1,**h),US,620,((.40,3),))
    F.mano(dict(P=None,W=None,DORSO=None,gomito=None,seme=645,verso=1,nocche=[],DITA=[([(736,880),(738,846),(744,810)],[25,24,17]),([(762,876),(766,836),(774,794)],[26,25,18]),([(784,868),(791,842),(802,814)],[23,22,16])]),((20,15,831,1.,-2.),(24,16,832,0.,-2.),(20,14,833,1.,-2.)),651)
    return F.fine()
# ═══ 4. LA SECONDA MANO: la treccia comincia
def fase4():
    F=Foglio();F.testa(3,True);K.ASSE=Riga([(600,712),(589,650),(597,582),(613,512),(606,440)],[162,160,148,132,114]);C=Chioma()
    sciolta(C,[(586,452),(558,382),(504,320),(430,290),(352,300),(300,350),(292,410),(318,456)],[64,64,62,60,56,54,54,56],4,93,z0=16);sciolta(C,[(604,446),(596,376),(620,304),(608,232),(554,186),(486,176),(436,196)],[58,58,56,52,50,51,54],4,95,z0=34);sciolta(C,[(624,450),(654,394),(668,334),(656,274),(676,222)],[48,46,43,40,38],3,97,z0=26,lung=.7)
    n0=8;treccia4(C,6);v=YY>741;C.H[v]=C.H0[v]=-1e3;C.M[v]=C.MP[v]=0;C.I[v]=-1;tirati(C,3);F.capelli(C);F.s+=ribelli(K.ASSE,11,45,lun=(34,84))+ribelli(Riga([(558,382),(504,320),(430,290),(352,300)],[64]*4),6,46,lun=(40,86))
    F.felci(([(552,610),(504,606),(456,640),(430,692)],6,45,941),([(656,570),(700,588),(730,632),(738,690)],6,44,942),([(338,310),(302,262),(256,240)],4,40,943))
    h=tra(SX,.97,(606,366),(607,446));F.mano(dict(P=[(452,890),(390,814),(318,740),(268,668),(316,604),(376,560),(436,522)],W=[57,49,47,60,56,48,41],gomito=(260,670,30),seme=600,verso=-1,**h),US,620,((.62,3),))
    F.mano(dict(P=[(752,895),(798,806),(836,712),(850,614)],W=[56,51,48,42],gomito=None,seme=640,verso=1,DORSO=[(828,626),(806,592),(790,552),(794,520),(818,502),(848,498),(874,510),(884,548),(880,596),(872,634)],nocche=[((846,612),(806,542)),((851,608),(820,516)),((857,608),(844,510)),((863,610),(870,520))],
        DITA=[([(818,600),(780,584),(750,548),(740,508)],[33,27,27,18]),([(804,530),(780,474),(766,420),(732,394)],[31,27,24,16]),([(822,512),(816,448),(802,384),(768,348)],[31,27,24,15]),([(846,508),(860,442),(860,378),(834,332)],[30,26,22,15]),([(868,522),(902,470),(918,416),(904,370)],[27,22,20,13])]),
        ((26,16,811,1.,-3.),(30,15,812,1.,-4.),(34,15,813,0.,-5.),(34,14,814,1.,-5.),(28,12,815,1.,-4.)),650,((.62,2),))
    return F.fine()
def treccia4(C,n):   # la stessa treccia, con meno giri
    pa=1/n;A=K.ASSE
    for i in range(-1,n):
        sg=1 if i%2 else -1;t0=i*pa;W=lambda t:A.w(min(1,max(0,t)))/164
        for j,(dn,dk,wj) in enumerate(((.0,-.34,.74),(.0,.34,.74),(-.02,.02,1.))):
            q=lambda n_,k:K.oltre(t0+(k+dk*(1-.25*k))*pa,n_+sg*dn);r=Riga([q(sg*.42,-.55),q(sg*.80,-.10),q(sg*.95,.62),q(sg*.74,1.50),q(sg*.26,2.20),q(-sg*.26,2.78),q(-sg*.52,3.10)],[v*W(t0+pa)*wj for v in(8,38,60,62,56,34,6)],.62);C.metti(r,lambda t,j=j:-32+(48+3*(j==2))*float(sm(0,.32,t))-50*float(sm(.58,1,t)),i*3+j+320,luce=((.40,.09,1.),(.60,.04,.5)),cupo=.12 if sg>0 else 0.,fg=(1.9,6.5))
if __name__=='__main__':n=int(sys.argv[1]);random.seed(1818+n);_n[0]=190000+n*4000;scrivi(f'pianta-capel-{n}',(fase1,fase2,fase3,fase4)[n-1]())
