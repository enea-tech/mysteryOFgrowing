# Le cose della Capelvenere: il seme (un bozzolo di capelli, e due dita che scostano la tenda da dentro), la treccia raccolta
# e le doppie punte da tagliare (una ciocca secca tra le lame di un paio di forbici vecchie)
import sys
import capelvenere as K
from capelvenere import *
from capelvenere_fasi import treccia4
from semi import guscio,gocce
from resina import _n
_f=K.fibre;K.fibre=lambda *a,**k:(lambda f,g:(f,g*.35))(*_f(*a,**k))   # visti da vicino i capelli sono piu' lisci: meno macchie scure
# ═══ IL SEME
def seme():
    X,Y,lo,w,m,H,W=guscio(600,628,366,478,12);rx,ry=366,478;Hs=H+rm_(26,951)*3
    def pt(l,y):q=math.sqrt(max(0,1-(y/ry)**2));k=max(1,rx*q**(1+.8*max(0,-y/ry)**1.5));return W(math.sin(l)*k,y),math.cos(l)*(k/rx)**.85*rx*.80
    pel=fondi(PEL,LIV,np.clip(.34+.30*rm_(30,952)+.4*sm(0,.9,lo),0,1));pel=fondi(pel,ROT,np.clip(sm(300,470,Y)*.45+rm_(18,953)*.12,0,1));s=tinta_(INK,contorno_k(m,17,954))+pezzo(Hs,m,pel,955,10,None,q=3,base=.36,forza=.62,bagno=.2,luc=18,viola=.3)
    # il buio dietro la tenda
    fe=lambda y:.50*max(0,math.sin(math.pi*min(1,max(0,(y+290)/600))))**1.1
    b=masc(cr([pt(-fe(y)*1.02-.03,y)[0] for y in range(-300,320,40)]+[pt(fe(y)*.86+.05,y)[0] for y in range(310,-310,-40)],True,6));s+=tinta_('#0a0410',np.clip(sfoca(b,5)*1.4,0,1)*m)
    R=random.Random(961)
    def tenda(sg,C):
        L=[-1.42,-1.18,-.95,-.73,-.52,-.33,-.17,-.05];n=len(L)
        for j,l in enumerate(L):
            l=abs(l);f=402+R.uniform(-70,30)-60*l;P=[];Z=[]
            for i in range(9):
                y=-452+(f+452)*i/8;q=l+(fe(y)*(1.0 if sg<0 else .86)+.02)*max(0,1-l/1.35)**.8;(px,py),z=pt(sg*min(1.45,q),y);P.append((px+R.uniform(-3,3),py));Z.append(z)
            ww=[8,46,62,70,72,70,60,40,3];C.metti(Riga(P,ww,.60),lambda t,Z=Z,j=j:float(np.interp(t,np.linspace(0,1,9),Z))+10+5*(j%2)-26*float(sm(.80,1.,t)),970+j+(20 if sg>0 else 0),secco=lambda t:float(sm(.74,1.04,t))*.62,luce=((.26,.08,1.),(.52,.05,.55)),cupo=.18*(l>.9)+.10*(sg>0),fg=(1.8,5.5))
            for u in(-.5,-.05,.45):r=Riga(P,ww,.6);C.fini+=filo([r.p(.62+.066*k,u*(1-.5*k/6)) for k in range(7)],2.4,R)
    A,B=Chioma(),Chioma();tenda(-1,A);tenda(1,B);A.G*=.6;B.G*=.6
    s+=sotto(A.M,m,6,12,9,.7)+A.dipingi(981,4)
    # due dita da dentro: prendono il lembo sinistro e lo scostano
    _a,H_,mm,p,dd=braccio(P=None,W=None,DORSO=None,gomito=None,seme=990,verso=1,nocche=[],DITA=[([(706,566),(610,512),(520,506),(452,552)],[88,84,78,58]),([(716,690),(618,640),(530,640),(466,690)],[84,80,74,54])])
    us=[unghia(r,*v) for (r,*_),v in zip(dd,((66,50,991,1.,-4.),(62,46,992,1.,-4.)))];s+=sotto(np.maximum(mm,np.maximum(us[0][1],us[1][1])),np.maximum(A.M,b),9,15,10,.8)+pelle_(H_,mm,p,993,9)+dita_china(dd)+''.join(a for a,_ in us)
    s+=sotto(B.M,np.maximum(m,mm),0,12,11,.80)+B.dipingi(985,4)
    # il ciuffo in cima: qui i capelli si chiudono
    T=Chioma();c=W(0,-438)
    for i,(dx,dy,g) in enumerate(((-96,-60,-1),(92,-74,1),(-34,-112,-1),(44,-108,1))):sciolta(T,[(c[0]+dx*.05,c[1]+26),(c[0]+dx*.26,c[1]+dy*.40),(c[0]+dx*.66,c[1]+dy*.86),(c[0]+dx*1.25,c[1]+dy*(.98 if abs(dx)>60 else 1.12))],[20,34,36,34],4,40+i,z0=i*4,fili=5,lung=.5,gr=1.2,apre=1.1)
    return s+tinta_(INK,contorno_k(T.M,11,62)*(1-m*.999))+sotto(T.M,m,4,9,6,.6)+T.dipingi(989,4)
# ═══ LA TRECCIA TAGLIATA
def treccia_():
    K.ASSE=Riga([(566,1010),(536,880),(552,730),(600,590),(612,470)],[262,286,270,232,170]);C=Chioma()
    sciolta(C,[(606,470),(574,376),(506,306),(420,276),(330,300),(272,372),(262,452)],[92,96,96,92,88,86,90],4,93,z0=10,fili=10,lung=.8,gr=1.35);sciolta(C,[(618,466),(640,372),(700,290),(790,240),(886,252),(952,320)],[88,94,96,94,92,96],4,95,z0=26,fili=10,lung=.9,gr=1.35);sciolta(C,[(612,466),(604,360),(622,256),(596,166),(540,112)],[80,86,84,80,82],4,97,z0=40,fili=9,lung=.8,gr=1.35)
    treccia4(C,7);cx,cy,a,bb=560,986,190,50;tg=cy-bb*.93*np.sqrt(np.clip(1-((XX-cx)/a)**2,0,1))+rm_(5,990)*2;C.G*=.6;v=YY>tg;C.M=C.M*np.clip(tg-YY+.5,0,1);C.MP=C.MP*np.clip(tg-YY+.5,0,1);C.H[v]=C.H0[v]=-1e3;C.I[v]=-1
    # il taglio: si vede dentro, ogni capello col suo puntino rosso
    d=np.hypot((XX-cx)/a,(YY-cy-6*np.sin(XX/30))/bb);t=np.clip((1-d)*bb+.5,0,1);b,i=squame(13,991,1.,.62,.04,XX,YY);hh=6*sm(0,.8,b)**.6+rm_(4,992)*1.4;pt=fondi(('#d8503e','#7a1420','#22040e'),('#f0a070','#a03a26','#30080e'),np.clip(i*1.2-.1,0,1));pt=fondi(pt,('#ffd0a0','#c86a3a','#4a1614'),(i>.80)*sm(.1,.5,b)*.9);pt=fondi(pt,('#6a0c1a','#30040e','#0c0206'),sm(.70,1.,d)*.7)
    M=np.maximum(C.MP,t);s=tinta_(INK,contorno_k(M,17,994))+pezzo(hh+10*(1-np.clip(d,0,1)**2),t,pt,995,9,None,q=2,base=.42,forza=.60,bagno=.85,luc=22,viola=.15)+sotto(C.M,t,0,12,7,.75)+C.dipingi(700,4)+ribelli(K.ASSE,7,37,lun=(50,90))
    from resina import goc
    s+=bava([(500,1024),(497,1060),(498,1106)],goc(15,9,24,.30),.97,1,('#ff8a80','#a81c30','#38040f'))+bava([(622,1022),(624,1044),(623,1066)],goc(11,7,15,.30),.97,1,('#ff8a80','#a81c30','#38040f'))
    # legata con un filo di seta viola
    for k,(y,g) in enumerate(((500,-5),(478,3),(456,-3))):
        P=[(520,y-6+g),(552,y+12),(612,y+20),(672,y+10),(704,y-10-g)];h,k_,t_,u_=tubo_h(P,lambda q:27,.95);h=h+3.2*np.sin(t_*62+u_*2.2);s+=pezzo(h,k_,('#dcc4ff','#7a54b4','#24103e'),1001+k,9,(4,9,6,.6),q=2,base=.42,forza=.60,bagno=.6,luc=22,scuro=.40*(sm(.16,0,t_)+sm(.84,1,t_)))
    f,k=felce_v([(664,742),(748,720),(830,752),(880,836)],7,68,905);return s+sotto(k,M,7,12,8,.65)+f
# ═══ LE DOPPIE PUNTE
def forbici():
    # una ciocca legata col filo: nasce stretta, si apre, e in fondo ogni ciuffo si spacca in due
    C=Chioma();P=[(118,846),(232,884),(352,842),(452,744),(530,620),(560,480),(540,360)];A=Riga(P,[40,92,128,146,160,190,230]);sciolta(C,P,[44,96,132,152,170,190,210],4,71,z0=8,fili=11,lung=1.05,gr=1.6,apre=2.2,sparsi=1.3);C.G*=.6
    capelli=tinta_(INK,contorno_k(C.M,15,72))+C.dipingi(730,5);R=random.Random(77)
    for i,(t,u,g,l,c) in enumerate(((.62,-.62,-150,300,.5),(.66,-.30,-128,330,.35),(.70,.02,-108,330,.10),(.68,.30,-84,340,-.05),(.64,.55,-62,320,-.25),(.60,.80,-40,270,-.35),(.56,-.85,-176,230,.55))):   # le doppie punte vere: capelli grossi e secchi, ognuno finisce in due
        x,y=A.p(t,u);g=math.radians(g);Q=[(x,y)]
        for z in range(1,6):a=g+c*(z/5-.4);Q.append((Q[-1][0]+math.cos(a)*l/5,Q[-1][1]+math.sin(a)*l/5))
        e=Q[-1];a0=math.atan2(e[1]-Q[-2][1],e[0]-Q[-2][0]);capelli+=brush(Q,25,.55,.16,INK)+''.join(brush([Q[-2],e]+[(e[0]+math.cos(a0+sg*(.40+.20*z))*l*.13*z,e[1]+math.sin(a0+sg*(.40+.20*z))*l*.13*z) for z in(1,2,3)],22,.2,.6,INK) for sg in(-1,1))
        k1,k2=(('#e08a44','#ffd89a'),('#c8662e','#f8b870'),('#eaa25c','#ffe8bc'))[i%3]
        for sg in(-1,1):f=[Q[-2],e]+[(e[0]+math.cos(a0+sg*(.40+.20*z))*l*.13*z,e[1]+math.sin(a0+sg*(.40+.20*z))*l*.13*z) for z in(1,2,3)];capelli+=brush(f,12,.2,.6,k1)+brush([(p-2,q-2) for p,q in f],5,.3,.6,k2)
        capelli+=brush(Q,14,.55,.16,k1)+brush([(p-2.5,q-2) for p,q in Q],5,.6,.2,k2)
    capelli+=ribelli(A,5,75,a=.25,b=.7,lun=(70,120))
    for k,x in enumerate((150,176,200)):
        w=A.w((x-118)/560);P_=[A.p((x-118)/620,u) for u in(-1.05,-.5,0,.5,1.05)];h,k_,t_,u_=tubo_h(P_,lambda q:25,.95);capelli+=pezzo(h+3*np.sin(t_*40+u_*2.2),k_,('#dcc4ff','#7a54b4','#24103e'),1150+k,9,(4,9,6,.6),q=2,base=.42,forza=.60,bagno=.6,luc=22,scuro=.35*(sm(.18,0,t_)+sm(.82,1,t_)))
    # le lame: ferro vecchio, molato mille volte. Aperte attorno alla ciocca
    FER=('#e6e4dc','#7c8090','#1c1a2c');RUG=('#d88a4a','#7a3818','#220c0e');pv=(810,690)
    def lama(g,l,sg,sd):
        c,q=math.cos(math.radians(g)),math.sin(math.radians(g));f=lambda x,y:(pv[0]+x*c-y*q,pv[1]+x*q+y*c);m=masc(cr([f(-60,-34*sg),f(60,-44*sg),f(l*.4,-46*sg),f(l*.8,-30*sg),f(l,-2*sg),f(l*.96,8*sg),f(l*.5,20*sg),f(60,32*sg),f(-50,38*sg)],True,8));x=(XX-pv[0])*c+(YY-pv[1])*q;y=(-(XX-pv[0])*q+(YY-pv[1])*c)*sg
        H=gonfia(m,16,300,4)+np.clip(8-np.abs(y-2)*.0,0,8)-10*sm(-2,16,y)+rm_(5,sd)*.5+.8*np.sin(x/3.2)*sm(0,8,y);p=fondi(FER,('#ffffff','#b8c0cc','#4a4c60'),sm(2,14,y)*.75);p=fondi(p,RUG,np.clip(sm(.35,1.4,rm_(26,sd+1)+.6*rm_(7,sd+2))+.55*sm(120,-20,x),0,1)*.9);return pezzo(H,m,p,sd+3,12,(10,18,10,.62),q=2,base=.38,forza=.66,bagno=.9,luc=24,viola=.2)
    def manico(g,sg,sd):
        c,q=math.cos(math.radians(g)),math.sin(math.radians(g));f=lambda x,y:(pv[0]+x*c-y*q,pv[1]+x*q+y*c);O=[f(150+84*math.cos(a),sg*20+66*math.sin(a)) for a in np.linspace(math.pi,3*math.pi,17)];h,k,t,u=tubo_h(O,lambda t:40,.95);h2,k2,t2,_=tubo_h([f(-20,0),f(30,sg*4),f(74,sg*14)],lambda t:56-10*t,.7);H=np.where(np.maximum(k,k2)>.3,somma(np.where(k>.3,h,-1e3),np.where(k2>.3,h2,-1e3),10),-1e3);m=np.maximum(k,k2)
        fl=sm(.30,.36,t)*sm(.74,.68,t)*(k>.3);H=H+fl*(4+4*np.sin(t*150+u*1.2));p=fondi(('#8a8494','#3c3a4c','#100c1a'),RUG,np.clip(rm_(20,sd)*.5+.2,0,1)*.7);p=fondi(p,('#ff8a78','#a8202c','#30060f'),fl);return pezzo(H,m,p,sd+5,13,(10,18,10,.62),q=2,base=.40,forza=.62,bagno=.7,luc=22,viola=.2)
    vi=np.hypot(XX-pv[0],YY-pv[1]);mv=np.clip(27-vi+.5,0,1);viti=pezzo(np.sqrt(np.clip(27**2-vi**2,0,None))*.8-7*np.exp(-((XX-pv[0]+(YY-pv[1])*.6)/4.5)**2),mv,('#fff0b8','#b8863a','#3a1c10'),1101,9,(3,6,5,.6),q=2,bagno=.9,luc=22)
    return lama(168,520,1,1110)+manico(-22+10,1,1120)+capelli+lama(212,500,-1,1130)+manico(44,-1,1140)+viti
COSE={'seme-capel':seme,'fiore-capel':treccia_,'doppie-punte':forbici}
if __name__=='__main__':n=sys.argv[1];random.seed(1919);_n[0]=210000+list(COSE).index(n)*4000;scrivi(n,COSE[n]())
