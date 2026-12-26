# Orecchio d'Elefante, pianta della Tana. Tema: nomi veri di piante presi alla lettera. La pianta vera ha foglie grandi a cuore: qui le foglie sono le orecchie di un elefante morto, che sta uscendo dal vaso.
# Meta' faccia e' ancora pelle, con un occhio bianco; meta' e' gia' teschio. Una zampa e' gia' sull'orlo. Dal cranio rotto spunta una foglia nuova, e in un orecchio c'e' piantato un cornetto acustico: sente chi sta per bussare
import sys,multiprocessing as mp
from capelvenere import *
from capelvenere import _n
from valvola import orlo
MAL=('#d6b6c0','#7c5676','#1f0e28');MAS=('#a08098','#4a3056','#140820');AVO=('#f8e4b4','#b48c54','#34181e');AVV=('#d8a860','#7a4a2a','#24101a');COR=('#ff9c84','#b03a4c','#340a28');LUM=('#ffcf98','#f07a50','#741a38');CHI=('#f0c4b4','#b87478','#421830');VEE=('#8a2a4c','#480e34','#1a0518')
STE=('#b4bf6c','#566a34','#141c18');OTN=('#ffe490','#a8701c','#2c120e');NEC=('#b4b27c','#5c6242','#16181a');LIVI=('#9a6a94','#48264f','#14081e');OSS=('#f2e4b8','#a98a60','#33202a');CRU=('#e0605a','#7c1a30','#22061a')
VRD=('#8cc8a8','#40786a','#142628');ORO=('#fff0a8','#dc9e2c','#5a2a0c')
def sotto(m,M,dx=8,dy=13,s=9,k=.72):o=np.clip(M*(1-m),0,1);return ombra(m,dx,dy,s,k,o) if (sfoca(m,s+6)*o).max()>.02 else ''
# ═══ L'ORECCHIO, in coordinate sue: zero sul buco, x verso fuori, y in giu'
SAG=[(-44,-60),(-40,-130),(-4,-206),(62,-258),(140,-296),(226,-302),(312,-272),(368,-206),(396,-130),(386,-60),(400,8),(378,66),(382,128),(346,176),(334,232),(296,262),(284,316),(246,344),(226,398),(196,356),(182,306),(146,270),(134,222),(100,198),(84,214),(58,234),(24,232),(0,204),(-10,160),(-20,110),(-40,70),(-48,10)]   # in basso, vicino al gambo, il lobo
ORL=[(34,-18),(20,-58),(-14,-100),(-18,-160),(16,-220),(80,-262),(158,-286),(244,-286),(316,-252),(362,-190),(382,-116),(376,-52),(386,6)];ORW=[14,26,34,40,42,38,42,34,38,28,30,18,5]
NER=[-128,-101,-76,-52,-30,-9,12,33,53,72,94]   # gradi delle nervature principali; tra l'una e l'altra la pelle si gonfia, come nella foglia
class Orecchio:
    def __init__(s,O,sx,z,rot,seme):s.O,s.sx,s.z,s.seme=O,sx,z,seme;a=math.radians(rot);s.c,s.s=math.cos(a),math.sin(a);X,Y=(XX-O[0])/z,(YY-O[1])/z;s.U=(X*s.c+Y*s.s)*sx;s.V=-X*s.s+Y*s.c;s.r=np.hypot(s.U,s.V);s.th=np.arctan2(s.V,s.U)
    def T(s,x,y):x*=s.sx*s.z;y*=s.z;return s.O[0]+x*s.c-y*s.s,s.O[1]+x*s.s+y*s.c
    def L(s,P):return [s.T(*p) for p in P]
    def gira(s,r):return .10*np.sin(r/95.)+.04*np.sin(r/41.+1)
    def pol(s,a,r):b=math.radians(a)+float(s.gira(r));return s.T(math.cos(b)*r,math.sin(b)*r)
    def g(s,x,y,a,b,e=2.):return np.exp(-(((s.U-x)/a)**2+((s.V-y)/b)**2)**(e/2))
def vene(o,m,R):   # i vasi: uno grosso per nervatura, gli altri si staccano e vanno verso l'orlo, sempre piu' sottili
    im=Image.new('L',(2400,2400),0);d=ImageDraw.Draw(im);M2=m>.5
    def tratto(p,q,w):
        A,B=o.T(*p),o.T(*q);i,j=int(B[1]),int(B[0])
        if not(0<=i<N and 0<=j<N) or not M2[i,j]:return False
        z=w*o.z;c=int(140+115*min(1,w/5));d.line([(A[0]*2,A[1]*2),(B[0]*2,B[1]*2)],fill=c,width=max(2,int(z*2)));d.ellipse([B[0]*2-z,B[1]*2-z,B[0]*2+z,B[1]*2+z],fill=c);return True
    def ramo(x,y,a,w,k,verso):
        n=0;cu=-verso*R.uniform(.012,.035)
        while w>1.0:
            q=(x+math.cos(a)*8,y+math.sin(a)*8)
            if not tratto((x,y),q,w):return
            x,y=q;n+=1;a+=cu+R.uniform(-.09,.09);w*=.968
            if n>3 and R.random()<.16 and k<3:g=R.choice((-1,1));ramo(x,y,a+g*R.uniform(.4,.75),w*R.uniform(.55,.75),k+1,g);w*=.9;n=0
    for i,a0 in enumerate(NER[:-1]):
        w=R.uniform(6.5,8.5);p=None;v=R.choice((-1,1));n=0
        for rr in range(66,460,8):
            b=math.radians(a0)+float(o.gira(rr))+.018*math.sin(rr/17+i*2);q=(math.cos(b)*rr,math.sin(b)*rr)
            if p and not tratto(p,q,w):break
            p=q;w=max(1.3,w*.970);n+=1
            if rr>104 and n>=R.randint(3,5):ramo(q[0],q[1],b+v*R.uniform(.45,.80),w*R.uniform(.55,.8),1,v);v=-v;n=0
    return np.asarray(im.resize((N,N),Image.BOX),np.float32)/255
def efelidi(o,m,n,R):   # la pelle che ha perso il colore, con le lentiggini: ce l'hanno gli elefanti vecchi, sull'orlo
    im=Image.new('L',(2400,2400),0);d=ImageDraw.Draw(im)
    for _ in range(n):
        a=math.radians(R.uniform(-150,85));q=R.uniform(.55,1.)**.7;x,y=o.T(math.cos(a)*380*q,math.sin(a)*340*q);r=R.choice((1.4,2,2.6,3.6,5))*R.uniform(.7,1.2);d.ellipse([x*2-r*2,y*2-r*1.6,x*2+r*2,y*2+r*1.6],fill=R.randint(120,255))
    return np.asarray(im.resize((N,N),Image.BOX),np.float32)/255*m
def orecchio(o,gambo=None,strappi=(),fori=(),buco=1.,marcio=0.,morsi=()):
    """torna altezza, sagoma, colori e il gambo: l'orecchio e il suo picciolo sono una pelle sola"""
    R=random.Random(o.seme);U,V,r,th=o.U,o.V,o.r,o.th;z=o.z;P=cr(o.L(SAG),True,10);P=[(x+R.uniform(-1.6,1.6),y+R.uniform(-1.6,1.6)) for x,y in P];m=masc(P)
    for S in strappi:m=m*(1-masc(cr(o.L(S),True,6)))
    for S in morsi:   # carne che manca: l'orlo resta sfrangiato
        q=sfoca(masc(o.L(S)),2.5)+.16*rm_(9,o.seme+41)+.10*rm_(4,o.seme+42);m=m*(1-sm(.42,.58,q))
    for x,y,a,b in fori:g_=math.radians(x*7+y*3);X_,Y_=(U-x)*math.cos(g_)+(V-y)*math.sin(g_),(V-y)*math.cos(g_)-(U-x)*math.sin(g_);q=np.hypot(X_/a,Y_/b)+.24*rm_(13,o.seme+31)+.13*rm_(5,o.seme+32);m=m*np.clip((q-1)*a*z+.5,0,1)
    m=np.clip(sfoca(m,1.2)*1.9-.45,0,1);n1,n2,n3=rm_(46,o.seme),rm_(12,o.seme+1),rm_(3,o.seme+2);bor=np.clip((sfoca(m,9)-.5)*2,0,1)   # bor: 0 sull'orlo, 1 dentro
    lon=sm(70,330,r)
    # la membrana: una conca, gonfia tra una nervatura e l'altra; verso l'orlo si increspa
    fa=np.interp(np.degrees(th-o.gira(r)),NER,range(len(NER)));go=np.abs(np.sin(np.pi*fa))**.62;H=34*sm(20,360,r)+lon*(23*go+6*np.sin(fa*9.4+n1*1.3+r*.02))+n1*3-15*(1-bor)**2*sm(-60,40,V-60)
    VE=vene(o,m,R)*sm(60,110,r);ve=sfoca(VE,.9);H=H+ve*7.5+n2*1.5+n3*.45
    # dentro: la conchiglia dell'orecchio umano, che nella foglia non c'era
    an=None
    for P_,w,h_ in(([(58,168),(98,118),(128,48),(130,-26),(108,-96),(74,-150)],25,19),([(122,-52),(160,-92),(212,-116),(250,-120)],19,12),([(40,120),(70,96),(84,60)],14,8)):solco(H,o.L(P_),w*z,-h_,0,.35,.45)
    H=H-44*o.g(30,-4,62,86,3)-20*o.g(14,-54,26,30)+20*o.g(38,112,40,26)
    ri=Riga(o.L(ORL),[q*z for q in ORW],.86,12);h,kr,tr,ur=ri.h();h=h+4*np.sin(tr*ri.L/17+n2*1.5)*np.clip(1-ur*ur,0,1)*.5+n2*1.2;g1=np.exp(-(np.abs(np.sin(tr*ri.L/11+n1*1.6+n2*.8+ur*.7))/.30)**2)*sm(-.6,.8,rm_(20,o.seme+8)+.2);H=np.where(kr>.3,somma(H,h+30*sm(0,.22,tr)-8*(1-sm(0,.12,tr))-2.6*g1*np.sqrt(np.clip(1-ur*ur,0,1)),9),H);m=np.maximum(m,netta(kr,1.8)*sm(.10,.16,tr))
    H=H+34*o.g(-28,4,28,40,3)   # il trago: la linguetta davanti al buco
    # il picciolo: sale dalla terra e diventa orecchio
    G=Riga(gambo[0],gambo[1],.86) if gambo else Riga([(-300,-300),(-290,-290),(-280,-300)],[4,4,4]);h,kg,tg,ug=G.h() if gambo else (np.full((N,N),-1e3,np.float32),)+(np.zeros((N,N),np.float32),)*3;h=h+3.0*np.sin(tg*G.L/19+n1*1.2+ug*ug*1.6)*sm(1,.5,np.abs(ug))*.7+n2*1.2;H=np.where(np.maximum(m,kg)>.3,somma(np.where(m>.3,H,-60),np.where(kg>.3,h-10*sm(.6,1,tg),-1e3),26),H);m=np.maximum(m,netta(kg,1.8))*np.clip(riga(-3)-YY+.5,0,1);liv=np.clip(sm(.92,.52,tg+.05*n1+.03*n2)*(1-sm(.35,1.,np.abs(ug))*sm(.50,.70,tg)),0,1)*(kg>.3)
    q=np.hypot((U-9)/23,(V-2)/33);bu=np.clip(sm(1.18,.70,q),0,1)*buco;H=H-60*bu
    # colori
    p=fondi(COR,MAL,np.clip(sm(.85,.40,bor+.10*n2+.12*n1)*.8+.26*n1+.12*n2-.12,0,1));tra_=np.clip(lon*sm(.10,.8,bor)*(.25+.75*go)*(.75+.35*n1)*sm(300,60,V),0,1);p=fondi(p,LUM,tra_*.95)
    lob=o.g(34,176,62,70,4);p=fondi(p,CHI,lob*.55)
    b,i=squame(6.5,o.seme+3,1.3,.7,.05);sq=sm(.30,0,b);H=H-.8*sq;KR=kr*sm(.03,.2,tr)*sm(1.,.76,tr);us=ur*o.sx
    p=fondi(p,MAL,np.clip(KR*sm(1.05,.05,us+.30*n2+.25*n1)*1.1,0,1));p=fondi(p,MAS,np.clip(KR*(sm(-.45,-1.,us)*.5+.55*sm(.1,1.3,n1+.5*n2)),0,1));p=fondi(p,('#5a3660','#28102f','#0e0418'),np.clip(KR*g1*.55,0,1))
    dep=np.clip(sm(.85,.30,bor)*sm(.0,.9,n1+.35*n2+.35),0,1)*(r>120)*(1-lob);p=fondi(p,CHI,dep*.7);p=fondi(p,VEE,np.clip(ve*1.25,0,.96)*(1-.45*dep)*(1-kr));p=fondi(p,('#6c3c76','#38184a','#14081e'),efelidi(o,m,900,R)*np.clip(dep*1.4+.12,0,1)*.9)
    p=fondi(p,('#f0605c','#80142e','#22061a'),np.clip(o.g(34,2,80,100,3)*.92,0,1)*(1-kr*sm(.06,.2,tr)));p=fondi(p,('#4a0c20','#1c0410','#080208'),np.clip(bu*1.25,0,1))
    p=fondi(p,MAS,liv*.45*(1-sm(-1,1.,ug*o.sx+n1*.5))+0*liv);zeb=sm(.0,.45,np.sin(tg*G.L/7.5+n1*2.6+ug*1.3+n2*.9))*liv;p=fondi(p,STE,liv*np.clip(.92-.2*n1,0,1));p=fondi(p,('#5a3850','#2a1430','#100614'),zeb*.88)
    if marcio:   # le parti andate: verdi, poi brune sull'orlo
        ma=np.clip(sm(1.0,.10,bor+.25*n2)*.95*sm(-1.1,.3,rm_(34,o.seme+9)+.2)+sm(.15,1.1,rm_(40,o.seme+10)+.35*n2)*.85*sm(70,190,r),0,1)*marcio;p=fondi(p,LIVI,(.20+.35*sm(.2,1.2,rm_(30,o.seme+11)))*marcio*sm(50,150,r));p=fondi(p,NEC,ma*.88*(1-.5*ve));p=fondi(p,('#6a4428','#341a18','#120810'),np.clip(sm(.42,.05,bor+.12*n2)*1.05,0,1)*marcio*.85)
    p=fondi(p,('#5a3050','#2c1230','#12061a'),sq*.20);return dict(H=H,m=m,p=p,bor=bor,kr=kr,o=o,G=G,ri=ri,an=an,VE=ve,bu=bu)
def pelle_o(q,seme,w=9,**k):b=dict(base=.36,forza=.72,bagno=.26,luc=20,viola=.18,cavo=.050);b.update(k);return pezzo(sfoca(riempi(q['H'],q['m'],3),.9),q['m'],q['p'],seme,w,None,q=3,fino=1.4,**b)
def tratto(M,P,w,*k):   # il pezzo piu' lungo del tratto che sta dentro M
    Q=cr(P);ok=[M[min(N-1,max(0,int(y))),min(N-1,max(0,int(x)))]>.6 for x,y in Q];b=(0,0);i=0
    while i<len(Q):
        j=i
        while j<len(Q) and ok[j]:j+=1
        if j-i>b[1]-b[0]:b=(i,j)
        i=j+1
    Q=Q[b[0]:b[1]];return brush(Q[::max(1,len(Q)//5)],w,*k) if len(Q)>8 else ''
def china_o(q,seme):   # la china: pieghe che partono dalla conca, ombra sotto l'orlo, grinze sul gambo
    o=q['o'];R=random.Random(seme);s=''
    for i,a in enumerate(NER[2:-1]):   # la piega lungo la nervatura, dall'orlo verso il centro
        e=[rr for rr in range(120,470,6) if q['m'][min(N-1,max(0,int(o.pol(a,rr)[1]))),min(N-1,max(0,int(o.pol(a,rr)[0])))]>.6 and q['kr'][min(N-1,max(0,int(o.pol(a,rr)[1]))),min(N-1,max(0,int(o.pol(a,rr)[0])))]<.15]
        if not e:continue
        r1=e[-1];r0=max(e[0],r1-R.uniform(90,150));P=[o.pol(a+3.2,r1+(r0-r1)*k/5) for k in range(6)];s+=tratto(q['m'],P,R.uniform(4.4,6),.22,.75,'#3a0c26',.82)
        for dd,l in((-6.5,.55),(9,.42)):   # due tratti corti accanto, come fa la china
            P=[o.pol(a+dd*(1-.35*k/3),r1-8+(r0-r1)*l*k/3) for k in range(4)]
            if q['m'][min(N-1,int(P[0][1])),min(N-1,int(P[0][0]))]>.7:s+=tratto(q['m'],P,3.,.3,.7,'#4a1230',.62)
    ri=q['ri']
    for i in range(34):   # tratteggio sotto l'orlo arrotolato
        t=.20+.72*i/33+R.uniform(-.008,.008);v=-1 if o.sx<0 else 1;a=ri.p(t,v*1.0);b=ri.p(min(1,t+.012),v*(1.75+R.uniform(-.2,.55)));s+=tratto(q['m'],[a,((a[0]+b[0])/2+1,(a[1]+b[1])/2),b],3.0,.02,.85,'#24081e',.70)
    for i in range(44):   # grinze sull'orlo: girano attorno al rotolo, partono da fuori
        t=.13+.82*i/43+R.uniform(-.008,.008);v=1 if o.sx<0 else -1;a=v*.97;b=v*R.uniform(-.35,.55);s+=tratto(q['m']+0*XX,[ri.p(t,a),ri.p(t+.006,(a+b)/2),ri.p(t+.003,b)],R.uniform(2.2,3.4),.04,.85,'#1e0a26',.72)
    G=q['G']
    for i in range(24 if G.L>60 and G.P[0][0]>0 else 0):
        t=.06+.76*i/23+R.uniform(-.01,.01);v=R.choice((-1,1));a=v*.96;b=v*R.uniform(-.1,.5);s+=brush([G.p(t,a),G.p(t+.010,(a+b)/2),G.p(t+.006,b)],3.,.05,.8,'#1a0a1c',.75)
    return s
def peli(o,n,seme,cen=(9,2),r=30):   # setole che escono dal buco
    R=random.Random(seme);s=''
    for _ in range(n):
        a=R.uniform(-2.6,1.7);x,y=cen[0]+math.cos(a)*r*.62,cen[1]+math.sin(a)*r*.95;l=R.uniform(22,58);g=a*.45+R.uniform(-.5,.5);P=[o.T(x,y),o.T(x+math.cos(g)*l*.5,y+math.sin(g)*l*.5-3),o.T(x+math.cos(g+.35)*l,y+math.sin(g+.35)*l)];s+=brush(P,3.0,.1,.85,'#16060f',.9)+brush(P,1.3,.1,.85,R.choice(('#c89a94','#80506c','#4a2040')),.9)
    return s
# ═══ LA PROBOSCIDE
PRO=Riga([(598,436),(599,520),(597,610),(592,700),(588,790),(588,872),(598,944),(628,1006),(684,1034),(742,1014),(766,960),(748,912)],[70,132,142,130,114,100,86,72,60,51,45,44],.86,16)
def punta_p():   # la punta vista di lato: il labbro umido, il buio dentro, e il dito di carne che si piega sopra
    x,y=PRO.p(1.);d=PRO.dir(.985);a=math.degrees(math.atan2(d[1],d[0]));X,Y=loc(x,y,a);n1=rm_(8,720);n2=rm_(4,721);f=lambda u,v:(x+d[0]*u-d[1]*v,y+d[1]*u+d[0]*v)
    q=np.hypot((X+2-Y*.10)/10.5,(Y-2)/21.5)+.05*n1;m=np.clip((1-q)*10+.5,0,1);bu=sm(.80,.58,q+.05*n2)*(1-.30*np.exp(-((Y-2)/2.6)**2));H=np.where(m>.3,5+4*np.exp(-((q-.86)/.12)**2)-12*sm(.8,.5,q),-60.)
    g=Riga([f(-16,17),f(-3,20),f(10,19.5),f(22,12),f(27,0),f(25,-8)],[18,21,20,16,11,5],.95);h,k,t,u=g.h();k=netta(k,1.9);h=h+2+1.6*np.sin(t*21+n1)*np.sqrt(np.clip(1-u*u,0,1));H=np.where(np.maximum(m,k)>.3,somma(H,np.where(k>.3,h-7*(1-sm(0,.3,t)),-1e3),6),-1e3);m=np.maximum(m,k)
    p=fondi(('#d8908c','#80364e','#240820'),CHI,np.clip(.3+.4*n1,0,1));p=fondi(p,('#1a0410','#0a0308','#040205'),np.clip(bu*1.2,0,1)*(1-k));p=fondi(p,fondi(MAL,MAS,np.clip(.45+.3*n1,0,1)),np.clip(k*sm(.95,.40,t+.14*n1)*sm(.05,.42,t),0,1));s=pezzo(H+n2*.5,m*sm(-15,-5,X+2*n1),p,723,3.4,None,sm(-6,1,X),q=2,fino=1.2,base=.35,forza=.72,bagno=.5,luc=24)
    for q_ in(.30,.42,.55,.68):s+=brush([g.p(q_,-.85),g.p(q_+.02,-.2),g.p(q_+.01,.4)],2.6,.05,.8,'#1e0a26',.7)
    return s
# ═══ IL CORNETTO ACUSTICO: ottone vecchio, la campana a petali
CAN=Riga([(776,522),(779,476),(776,412),(772,348),(772,288),(780,230),(796,178)],[30,33,40,47,62,122,236],.9,16);BO=(804,158,148,94,11);PET=10
def campana():
    H,m,t,u=CAN.h();n1,n2=rm_(30,730),rm_(8,731);th=np.arcsin(np.clip(u,-1,1));X,Y=loc(*BO[:2],BO[4]);m=netta(m,1.9)*np.clip(sfoca((Y>-6).astype(np.float32),1),0,1);fl=sm(.60,.95,t);H=H+fl*9*np.abs(np.cos(th*5))+n2*.6
    for a,b,w in((.10,.012,5),(.135,.010,4),(.40,.012,6),(.60,.016,7),(.632,.009,4)):H=H+w*np.exp(-((t-a)/b)**4)*np.sqrt(np.clip(1-u*u,0,1))
    ve=np.clip(sm(.3,1.5,n1+.5*n2)*.75+sm(.45,.0,np.abs(np.cos(th*5)))*.45*fl,0,1);p=fondi(OTN,('#b87a30','#5c3018','#1e0c0e'),np.clip(.3+.3*n2,0,1));p=fondi(p,VRD,ve*.55);p=fondi(p,('#5a3014','#28120c','#100608'),sm(.32,0,np.abs(np.cos(th*5)))*fl*.8)
    p=fondi(p,('#fff6cc','#ffd870','#8a4c18'),np.exp(-((u+.38)/.10)**2)*.7);p=fondi(p,('#3a1c10','#1a0a0a','#0a0406'),np.exp(-((u-.42)/.16)**2)*.55)   # il metallo: una striscia chiara, una scura
    bu=sm(.085,.020,t+.006*n2);p=fondi(p,('#0a0308',)*3,bu)   # in fondo all'orecchio non arriva luce
    return pezzo(H-10*bu,m*sm(.012,.03,t),p,732,6,(12,18,11,.72),1.*(t>.07),q=2,base=.35,forza=.74,bagno=1.,luc=30,viola=.20,cavo=.05,scuro=.16*sm(.70,.95,t))
def bocca_c():
    x,y,a,b,r=BO;X,Y=loc(x,y,r);th=np.arctan2(Y/b,X/a);c=np.abs(np.cos(th*PET/2));lo=.90+.13*c**.55;q=np.hypot(X/a,Y/b)/lo;m=np.clip((1-q)*b*.9+.5,0,1);n1,n2=rm_(26,740),rm_(7,741);fx,fy=(X+12)/a,(Y-16)/b;f=np.hypot(fx,fy)   # f: distanza dalla gola, che sta piu' in basso
    H=-70*np.clip(1-q**1.6,0,1)**.8+9*c*sm(.2,.8,q)+8*np.exp(-((q-.955)/.04)**2)+n2*.5;go=sm(.40,.25,f);ri=np.exp(-(c/.13)**2)*sm(.30,.60,q)
    cs=np.cos(th-.95);p=fondi(('#e8a848','#8a4a18','#280e0c'),('#b86a34','#58241a','#1a080c'),sm(.95,.45,q)*.9);p=fondi(p,VRD,np.clip(sm(.5,1.5,n1+.4*n2)*.6*sm(.55,.9,q),0,1))
    p=fondi(p,('#fff2b8','#f0b84c','#8a4818'),np.clip(np.exp(-((q-.74-.05*c)/.065)**2)*sm(.0,.85,cs)*.95+np.exp(-((f-.47)/.035)**2)*sm(-.1,.8,cs)*.8,0,1));p=fondi(p,('#38160e','#180808','#080406'),np.clip(np.exp(-((q-.60)/.09)**2)*sm(-.4,.7,cs)*.55+sm(.3,-.6,cs)*sm(.95,.6,q)*.55,0,1))
    p=fondi(p,('#3a180e','#1a0a0a','#0a0406'),np.clip(ri*.9,0,1));p=fondi(p,('#070308',)*3,np.clip(go*1.4,0,1));p=fondi(p,OTN,sm(.90,.95,q))
    s=pezzo(H,m,p,742,8,None,q=2,base=.38,forza=.62,bagno=.8*(1-go),luc=30,viola=.08,cavo=.012)
    R=random.Random(74);c_,k=math.cos(math.radians(r)),math.sin(math.radians(r));P=lambda t,q_:(x+math.cos(t)*a*q_*c_-math.sin(t)*b*q_*k-6*(1-q_),y+math.cos(t)*a*q_*k+math.sin(t)*b*q_*c_+14*(1-q_))
    for i in range(PET):   # le pieghe tra un petalo e l'altro, a china
        t=(i+.5)/PET*2*math.pi;s+=brush([P(t,.90),P(t+.02,.70),P(t+.03,.50)],6,.10,.7,'#140608',.85)+brush([P(t+.05,.86),P(t+.06,.70),P(t+.07,.56)],2.2,.3,.5,'#ffeeb0',.5)
        for g in(.10,.19):s+=brush([P(t-g,.90),P(t-g*.8,R.uniform(.72,.80))],2.8,.05,.8,'#1c0a08',.6)
    return s
# ═══ LE ZANNE: escono dalla terra ai lati della proboscide, come se sotto ci fosse la testa
def zanna_e(P,W,seme,rotta=0,xc=0):   # xc: da li' in poi e' ancora dietro l'orlo del vaso
    A=Riga(P,W,.96,16);h,m,t,u=A.h();v=1 if P[-1][0]<P[0][0] else -1;m=netta(m,1.9)*np.where((XX-xc)*v>0,np.clip(riga(1)-YY+.5,0,1),1);n1,n2,n3=rm_(26,seme),rm_(7,seme+1),rm_(2.5,seme+2);s_=t*A.L;v=1 if P[-1][0]<P[0][0] else -1
    if rotta:m=np.clip(sfoca(m*(t<.950+.012*np.sin(u*5+1)+.006*n2),.7)*1.6-.3,0,1)
    ve=np.zeros((N,N),np.float32);R=random.Random(seme)
    for i in range(7):   # crepe lunghe, secondo la fibra
        a=R.uniform(.12,.6);b=min(.97,a+R.uniform(.18,.4));c=R.uniform(-.75,.75);q=[A.p(a+(b-a)*k/6,c+.10*math.sin(k*1.9+i)) for k in range(7)];g,d,tt,_=lin(q,8);ve[g]=np.maximum(ve[g],np.exp(-(d/R.uniform(1.2,2.2))**2)*punta(tt,.3,.5))
    an=np.exp(-(np.abs(np.sin(s_/9+n1*.8))/.25)**2)*sm(.45,.05,t);H=h-3.*ve-1.0*an+n2*.7+n3*.25
    p=fondi(AVO,AVV,np.clip(sm(.55,.0,t+.10*n1)*.9+.25*n1+.25*sm(.3,1,-u*v),0,1));p=fondi(p,('#5a2c1e','#280e12','#10060a'),np.clip(ve*.95,0,1));p=fondi(p,('#6a4230','#301a1a','#120a0c'),np.clip(sm(.20,.02,t+.05*n2)*.9+an*.25,0,1))
    s=pezzo(H,m,p,seme+3,7,(7,13,8,.70),q=2,fino=1.4,base=.38,forza=.72,bagno=.55,luc=26,viola=.22,cavo=.045)
    for i in range(16):   # tratteggio sul lato in ombra
        t_=.10+.78*i/15
        if A.p(t_,-v*.97)[1]>846+27*math.sqrt(max(0,1-((A.p(t_,-v*.97)[0]-600)/212)**2))-1 and (A.p(t_)[0]-xc)*v>-14:continue
        s+=brush([A.p(t_,-v*.97),A.p(t_+.02,-v*.62),A.p(t_+.05,-v*R.uniform(.15,.45))],3.2,.04,.85,'#2a1018',.72)
    if rotta:   # la punta spezzata: dentro si vede l'osso vivo
        x,y=A.p(.955);d=A.dir(.95);X,Y=loc(x,y,math.degrees(math.atan2(d[1],d[0])));w=A.w(.955)/2;q=np.hypot((X-1)/(w*.50),Y/(w*1.0))+.06*n2;k=np.clip((1-q)*7+.5,0,1);s+=pezzo(3*n2-6*sm(.6,.2,q),k,fondi(('#ffe8c8','#c07a60','#3c1420'),('#7a1c28','#3a0a18','#12040a'),sm(.62,.3,q)),seme+5,2.4,None,q=2,fino=1,base=.42,forza=.6,bagno=.4,luc=20)
    return s,m
# ═══ GLI ORECCHINI
def anello(x,y,r,w,seme,apre=0.,rot=0,sch=1.):   # cerchio d'oro infilato: il pezzo dietro non si vede
    a0=-90+apre;P=[(x+math.cos(math.radians(a))*r*sch,y+math.sin(math.radians(a))*r) for a in np.linspace(a0,a0+360-apre*2,15)];P=[(x+(a-x)*math.cos(math.radians(rot))-(b-y)*math.sin(math.radians(rot)),y+(a-x)*math.sin(math.radians(rot))+(b-y)*math.cos(math.radians(rot))) for a,b in P]
    q=Riga(P,[w]*len(P),1.);h,m,t,u=q.h();return pezzo(h+rm_(4,seme)*.3,m,ORO,seme,2.,(5,8,5,.6),q=2,fino=1,base=.40,forza=.72,bagno=1.1,luc=30,viola=.1)
def foro(x,y,r):return f'<ellipse cx="{x:.1f}" cy="{y:.1f}" rx="{r*1.5:.1f}" ry="{r*1.7:.1f}" fill="#8a1c34" opacity=".55"/><ellipse cx="{x:.1f}" cy="{y:.1f}" rx="{r:.1f}" ry="{r*1.15:.1f}" fill="#1a0410"/>'
def sonaglio(x,y,r,seme):   # un campanello: suona da solo quando arriva qualcuno
    X,Y=XX-x,YY-y;q=np.hypot(X,Y)/r;m=np.clip((1-q)*r+.5,0,1);H=np.sqrt(np.clip(1-q*q,0,1))*r;f=np.exp(-((X-Y*.10)/1.9)**2)*sm(r*.10,r*.24,Y);bu=sm(1.15,.8,np.hypot(X-1,Y-r*.20)/(r*.19));H=H-5*f-8*bu+3.4*np.exp(-((Y+r*.10-X*X*.006)/2.6)**2);p=fondi(ORO,('#caa04a','#74481c','#2a140e'),np.clip(.2+.3*rm_(8,seme),0,1));p=fondi(p,('#1c0a0a',)*3,np.clip(np.maximum(f,bu)*1.2,0,1));return pezzo(H,m,p,seme+1,2.6,(6,10,6,.65),q=2,fino=1,base=.40,forza=.72,bagno=1.1,luc=34,viola=.1)
def punti(o,P,n,seme):   # uno strappo ricucito
    R=random.Random(seme);Q=cr(o.L(P),False,12);s=brush([Q[int(i*(len(Q)-1)/8)] for i in range(9)],7,.1,.1,'#5a0e28',.9)+brush([Q[int(i*(len(Q)-1)/8)] for i in range(9)],2.6,.1,.1,'#1a0410')
    for i in range(n):
        k=(i+.6)/n*(len(Q)-2);a,b=Q[int(k)],Q[int(k)+1];d=math.hypot(b[0]-a[0],b[1]-a[1])+1e-6;nx,ny=-(b[1]-a[1])/d,(b[0]-a[0])/d;l=R.uniform(10,14);g=R.uniform(-4,4);p,q=(a[0]+nx*l+g,a[1]+ny*l),(a[0]-nx*l,a[1]-ny*l+g)
        for z in(p,q):s+=f'<circle cx="{z[0]:.1f}" cy="{z[1]:.1f}" r="2.8" fill="#1a0410"/>'
        s+=brush([(p[0]+1,p[1]+4),(a[0]+1,a[1]+3),(q[0]+1,q[1]+4)],5,.1,.1,'#1a0414',.5)+brush([p,(a[0],a[1]-2),q],5.4,.06,.06,'#1c0c24')+brush([p,(a[0],a[1]-2),q],3.,.06,.06,'#a884e0')
    return s
# ═══ TUTTO INSIEME
def sangue(P,W,seme,g=6):   # una riga scura che scende e finisce in goccia: bagnata, senza contorno, si scurisce dove si assottiglia
    A=Riga(P,W,.8);h,m,t,u=A.h();x,y=A.p(1.);q=np.hypot(XX-x,(YY-y)*.86)/g;k=np.clip((1-q)*g+.5,0,1);n=rm_(5,seme);h=np.where(np.maximum(m,k)>.3,somma(np.where(m>.3,h,-40),np.where(k>.3,np.sqrt(np.clip(1-q*q,0,1))*g*1.2,-1e3),4),-1e3);m=np.clip(sfoca(np.maximum(m,k),1.)*1.35-.12,0,1);bo=sm(.95,.45,sfoca(m,1.6))
    C=luci(riempi(h,m,2),fondi(('#c8283a','#6e0a1c','#24040e'),('#4a0814','#26040c','#100206'),np.clip(bo*.85+.18*n,0,1)),base=.36,forza=.6,bagno=1.5,luc=44,cavo=.02);return ombra(m,2,3,3,.45)+immagine(C,m*.95)
def forbicina(o,P,seme):   # l'insetto che dicono entri nelle orecchie. Ci sta entrando: si vedono solo la coda e le pinze
    A=Riga(o.L(P),[20,25,26,23,17],.9);h,m,t,u=A.h();m=netta(m,1.9);s_=t*7;c=np.clip(1-u*u,0,1);h=h+3.2*((s_%1))*np.sqrt(c)-3*np.exp(-(((s_+.5)%1-.5)/.07)**2);p=fondi(('#d08a48','#6a2e18','#1c0a0c'),('#8a4a2a','#3a1612','#100608'),np.clip(.5+.4*np.sin(s_*6.28),0,1));p=fondi(p,('#f0c070','#a05c28','#2c120e'),sm(.55,1,np.abs(u))*.7);s='';R=random.Random(seme)
    for t_,v in((.24,-1),(.27,1),(.42,-1),(.45,1)):
        a=A.p(t_,v*.8);d=A.dir(t_);n=(-d[1]*v,d[0]*v);g=24 if t_<.3 else 30;P_=[a,(a[0]+n[0]*g*.6-d[0]*4,a[1]+n[1]*g*.6-d[1]*4-4),(a[0]+n[0]*g+d[0]*12,a[1]+n[1]*g+d[1]*12+3)];s+=brush([(x+2,y+5) for x,y in P_],4,.1,.6,'#1a0414',.4)+brush(P_,4.6,.05,.6,'#14060a')+brush(P_,2.4,.05,.6,'#a86030')
    bu=sm(.26,.08,t);p=fondi(p,('#0c0308',)*3,bu);s+=pezzo(h-6*bu,m*sm(.02,.07,t),p,seme,2.4,(5,8,5,.7),1.*(t>.17),q=2,fino=1.2,base=.38,forza=.72,bagno=1.1,luc=34);d=A.dir(1.);e=A.p(1.)
    for v in(-1,1):   # le pinze
        f=lambda a,b:(e[0]+d[0]*a-d[1]*b*v,e[1]+d[1]*a+d[0]*b*v);q=Riga([f(-5,5),f(9,12),f(22,11),f(32,2)],[10,8.5,6,2.5],1.);h,m,_,_=q.h();s+=pezzo(h,m,('#e09a50','#7a3418','#200a0c'),seme+3+v,2.,(4,7,4,.6),q=2,fino=1,base=.40,forza=.7,bagno=1.2,luc=34)
    return s
def tunnel(o,x,y,r,seme):   # il lobo tirato da un anello largo: ci si vede attraverso il buio
    X,Y=o.T(x,y);q=np.hypot(XX-X,(YY-Y)*.86)/r;m=np.clip((1.22-q)*r+.5,0,1);H=8*np.sqrt(np.clip(1-((q-1.04)/.20)**2,0,1))-14*sm(.95,.8,q);p=fondi(ORO,('#0a040a',)*3,np.clip(sm(.96,.84,q)*1.2,0,1));return pezzo(H,m,p,seme,2.4,None,q=2,fino=1,base=.40,forza=.75,bagno=1.1*(q>.9),luc=30)
def gioielli(o,L,seme,m_):   # cerchietti infilati nell'orlo: il filo esce dal foro, scavalca l'orlo e gli passa dietro
    s='';A=Riga(o.L(ORL),[q*o.z for q in ORW]);v=1 if o.sx<0 else -1
    for i,(t,r) in enumerate(L):
        x,y=A.p(t,v*.18);bx,by=A.p(t,v);l=math.hypot(bx-x,by-y);n=((bx-x)/l,(by-y)/l);d=(-n[1],n[0]);g=(random.Random(seme+i).uniform(-.25,.25));cx,cy=x+n[0]*r*.92,y+n[1]*r*.92
        E=lambda a:(cx+n[0]*math.cos(a)*r+d[0]*math.sin(a)*r*.62+d[0]*g*math.cos(a)*r,cy+n[1]*math.cos(a)*r+d[1]*math.sin(a)*r*.62+d[1]*g*math.cos(a)*r)
        for die,(a0,a1) in((1,(math.pi*.98,math.pi*-.08)),(0,(-math.pi*.98,math.pi*.08))):   # prima l'arco dietro, nascosto dall'orecchio, poi quello davanti
            q=Riga([E(a0+(a1-a0)*k/9) for k in range(10)],[5.6]*10,1.);h,m,_,_=q.h();fu=1-np.clip(sfoca(m_,1)*1.4,0,1) if die else 1.;s+=('' if die else foro(x,y,2.8))+pezzo(h,m*fu,ORO,seme+i,2.,None if die else(3,6,3,.6),fu,q=2,fino=.9,base=.34 if die else .42,forza=.75,bagno=1.2,luc=30)
    return s
# ═══ LA TESTA
TS=[(462,486),(468,430),(488,384),(524,354),(562,344),(598,354),(636,342),(678,350),(714,380),(734,428),(740,486),(748,548),(748,612),(738,668),(722,720),(706,764),(698,806),(700,884),(504,884),(504,806),(490,762),(470,712),(454,656),(446,594),(452,536)]
TES=[(606,330),(612,392),(592,430),(616,470),(606,512),(630,548),(626,592),(652,622),(646,668),(670,700),(664,742),(700,760),(740,730),(770,640),(780,540),(770,440),(740,370),(690,320)]   # dove la pelle non c'e' piu'
OCC=dict(su=[(461,576),(480,556),(508,548),(538,552),(566,570)],giu=[(566,570),(546,588),(514,597),(483,592),(461,576)],c=(513,566),r=46,i=(519,566),ri=21);ORB=(686,556,43,36)
SO=dict(O=(437,506),sx=-1,z=.80,rot=-1,seme=800);SD=dict(O=(768,512),sx=1,z=.79,rot=-9,seme=850)
def lato(k):
    random.seed(1919+k);_n[0]=230000+k*20000
    if k==0:return orecchio(Orecchio(**SO),strappi=([(420,120),(372,112),(338,120),(316,118),(344,132),(376,136),(420,150)],),morsi=([(460,30),(352,44),(306,84),(326,124),(262,146),(284,190),(226,214),(252,262),(204,292),(222,330),(180,356),(196,430),(460,440)],[(300,-210),(262,-196),(244,-214),(222,-206),(236,-240),(300,-270)]),fori=((272,4,16,23),(252,44,8,11),(262,-62,9,13),(180,24,7,10),(206,196,9,15),(168,246,6,9)),marcio=1.)
    return orecchio(Orecchio(**SD),strappi=([(430,-70),(372,-58),(340,-62),(322,-56),(346,-46),(376,-40),(430,-34)],[(270,360),(244,316),(236,284),(228,300),(232,330),(246,372)]),morsi=([(440,20),(364,40),(318,32),(292,66),(316,98),(280,128),(322,152),(440,170)],[(60,-330),(92,-262),(112,-240),(130,-262),(152,-250),(150,-330)],),fori=((258,196,15,11),(286,226,8,10),(226,244,8,10),(238,72,12,15),(270,-60,9,12),(198,150,7,9)),marcio=1.)
def cranio(a,b):
    """testa, orecchie e proboscide: una pelle sola, che da un lato si e' strappata"""
    n1,n2,n3=rm_(44,900),rm_(11,901),rm_(3,902);mh=masc(cr(TS,True))*np.clip(riga(-3)-YY+.5,0,1);H=gonfia(mh,92,1300,5)+14*mh
    for q in((540,424,74,62,15),(654,420,70,60,13),(474,492,30,56,-22,8),(728,492,28,56,-20,-8),(513,566,64,50,-30),(ORB[0],ORB[1],60,50,-18),(598,372,16,40,-9)):bozza(H,*q)
    for P,w,h in(([(462,532),(494,508),(534,506),(572,530)],15,-19),([(634,526),(670,504),(712,508),(738,534)],14,-15),([(456,628),(490,640),(530,628)],16,-12),([(744,626),(710,640),(668,630)],15,-13),([(466,604),(500,614),(540,606)],6,7),([(470,618),(504,630),(546,618)],5,6)):solco(H,P,w,h)
    fo=np.zeros((N,N),np.float32)
    for P,W in(([(540,636),(526,684),(514,726)],[50,66,62]),([(660,640),(676,686),(688,726)],[48,62,58])):   # i foderi delle zanne
        g=Riga(P,W,.8);h,k,t,u=g.h();H=np.where(k>.3,somma(H,h-6+38*sm(.0,.75,t),26),H);fo=np.maximum(fo,k*sm(.80,1.,t));H=H+6*np.exp(-((t-.93)/.06)**2)*k
    # la proboscide nasce in mezzo agli occhi
    h,mt,t,u=PRO.h();mt=netta(mt,1.8);c=np.clip(1-u*u,0,1);st=np.cumsum(1/(1-.58*np.linspace(0,1,400)))/400*PRO.L;st=np.interp(t,np.linspace(0,1,400),st)-24*(1-np.sqrt(c))*(1-t)+n1*6+n2*2.4;gr=np.zeros((N,N),np.float32)
    for f,q,k in((27.,1.,0),(15.,.62,3)):v=np.abs(np.sin(st/f*math.pi+k+.9*n1));gr=np.maximum(gr,np.exp(-(v/(.21 if k==0 else .27))**2)*q*sm(-.9,.6,rm_(24,713+k)+.35+.5*(k==0)))
    gr=gr*sm(.10,.24,t)*(mt>.3);h=h+(np.abs(np.sin(st/27*math.pi+.9*n1))**.6*8.5-gr*4.6)*np.sqrt(c)*(1-.55*t)*sm(.08,.22,t);H=np.where(mt>.3,somma(np.where(mh>.3,H,-60),h+58*sm(.62,.10,t)-34*sm(.12,.0,t),18),H);m=np.maximum(mh,mt)
    gf=np.zeros((N,N),np.float32);yv=YY-.0016*(XX-560)**2+n1*9+n2*2.2
    for f,q,k in((31.,1.,0),(17.,.6,2)):v=np.abs(np.sin(yv/f*math.pi+k+.8*n1));gf=np.maximum(gf,np.exp(-(v/.17)**2)*q*sm(-.7,.7,rm_(30,740+k)+.25*(k==0)))
    gf=gf*mh*(1-qq(513,562,70,52))*(1-(mt>.3)*sm(.10,.24,t));H=H-4.4*gf;gr=np.maximum(gr,gf*.86)
    # orecchie: la carne passa dall'una all'altra senza stacco
    w=np.clip(sfoca(np.maximum(mh,mt),11)*1.9-.42,0,1);pe=[(esa(x) if isinstance(x,str) else x)+0*XX[...,None] for x in MAL]
    for q in(a,b):k=(q['m']>.4)&(m<.5);pe=[np.where((q['m']>.02)[...,None],y,x) for x,y in zip(pe,q['p'])];H=np.where(q['m']>.3,somma(np.where(m>.3,H,-60),q['H']-4,22),H);m=np.maximum(m,q['m'])
    # pelle: rete di rughe, lividi, verde, terra
    b1,i1=squame(17,903,1.25,.8,.06);b2,i2=squame(7,904,1.2,.8,.05);r1,r2=sm(.36,0,b1),sm(.3,0,b2);pt=np.maximum(mh,mt);H=H-(2.6*r1*(1-gr)+1.0*r2)*w*(1-.7*sm(.12,.3,t)*(mt>.3))+(n1*2.2+n2*1.5+n3*.6)*w
    p=fondi(MAL,MAS,np.clip(.45+.32*n1+.25*sm(560,760,XX),0,1));p=fondi(p,NEC,np.clip(sm(.10,1.3,rm_(38,905)+.35*n2)*.85,0,1));p=fondi(p,LIVI,np.clip(sm(.7,1.6,rm_(30,906)+.3*n2)*.75+qq(513,566,74,56)*.62,0,1));p=fondi(p,('#4c2e52','#200e2a','#0c0416'),np.clip(gr*.84+r1*.24*(1-sm(.12,.3,t)*(mt>.3))+r2*.16,0,1));p=fondi(p,CHI,np.clip(sm(.90,1.,t)*(mt>.3)*.8,0,1))
    p=fondi(p,('#7a563e','#3a241e','#140b10'),np.clip(sm(-.1,.9,rm_(20,907)+.5*n2)*sm(440,362,YY)*.95+sm(712,822,YY+n2*14)*(1-(mt>.3)*sm(.42,.5,t))*.88,0,1));p=fondi(pe,p,w)
    q=np.hypot((t-.585)/.070,(u+.16+.5*(t-.585)*4)/.44)+.34*rm_(17,914)+.10*n2+.06*rm_(4,915);W_=np.clip((1.02-q)*9+.5,0,1)*(mt>.4);lb=np.exp(-((q-1.12)/.11)**2)*(mt>.4);fu=u*13+n1*1.5+t*16+1.3*np.sin(t*41);fi=np.abs(np.sin(fu))**.55;H=H+W_*(gr*4.6*np.sqrt(c)*(1-.55*t)-15+7*fi)+5*lb
    pm=fondi(('#e08a70','#a03a42','#330c22'),('#c85c5c','#7a1e36','#200818'),np.clip(.5+.5*np.sin(fu*.5+n2),0,1));pm=fondi(pm,('#f4d0a8','#c0805e','#4a1a26'),np.clip(sm(.55,1.4,rm_(6,916)+.6*np.sin(fu*.33))*fi*.7,0,1));pm=fondi(pm,('#4a0c1c','#26060f','#0c0208'),np.clip(sm(.55,.05,fi)*.85+sm(.78,1.,q)*.85,0,1));p=fondi(p,pm,W_);p=fondi(p,CRU,lb*.7)
    # il teschio
    TB=np.clip(sfoca(masc(cr(TES,True,5)),3)+.13*n2+.07*rm_(5,908),0,1);B=sm(.46,.56,TB)*mh*(1-(mt>.3)*sm(.0,.5,np.sqrt(c)*sm(.05,.2,t)));B=np.clip(B,0,1);or_=np.clip(sfoca(B,5)*2,0,1)*(1-B)*w;fr=B*sm(.95,.45,sfoca(B,6));H=H-11*sfoca(B,1.2)+7*sm(.05,.7,or_)+B*(2.4*r1*(1-gr)+.8*r2+4.4*gf)
    ve=np.zeros((N,N),np.float32);R=random.Random(91)
    for P,q in(([(628,356),(640,392),(632,420),(650,452),(644,484)],2.6),([(640,392),(668,404),(690,396),(722,412)],1.9),([(650,452),(676,462),(694,484)],1.7),([(728,590),(716,622),(722,652),(706,682)],2.2),([(716,622),(692,634),(676,628)],1.6),([(706,430),(716,460),(734,470)],1.5)):
        g,d,tt,_=lin([(x+R.uniform(-3,3),y+R.uniform(-3,3)) for x,y in cr(P,False,4)],8,2);ve[g]=np.maximum(ve[g],np.exp(-(d/q)**2)*punta(tt,.1,.5))
    H=H-5*ve*B;po=sm(1.2,2.,rm_(4,909))*B;H=H-2.2*po;pb=fondi(OSS,('#cfa566','#75502f','#241219'),np.clip(.12+.34*n1+.20*n2,0,1));pb=fondi(pb,NEC,np.clip(sm(.9,1.9,rm_(24,910))*.45,0,1));H=np.where(B>.3,H*(1-.0)-(n2*1.1)*B,H);[solco(H,P,w,h) for P,w,h in(([(664,612),(700,606),(738,590)],13,9),([(668,634),(704,632),(738,618)],14,-13),([(660,520),(690,502),(728,514)],10,7),([(690,660),(712,690),(716,726)],10,-7))];pb=fondi(pb,('#5a2c1e','#28100f','#0e0508'),np.clip(ve*.95+po*.5,0,1));pb=fondi(pb,('#8a2a2c','#3e0c18','#14040c'),np.clip(fr*1.05,0,1));p=fondi(p,pb,B);p=fondi(p,CRU,np.clip(sm(.25,.95,or_)*.95,0,1))
    X,Y,rx,ry=ORB;q=np.hypot((XX-X)/rx,(YY-Y)/ry)+.05*n2;bu=sm(1.10,.72,q);H=H+8*np.exp(-((q-1.22)/.14)**2)-64*bu;p=fondi(p,('#6a1c20','#2a0a10','#0c0308'),np.clip(sm(1.25,.95,q),0,1)*.9);p=fondi(p,('#0a0408',)*3,np.clip(bu*1.3,0,1))
    X,Y=640,374;q=np.hypot((XX-X)/34,(YY-Y)/17)+.10*n2;bt=sm(1.1,.75,q);H=H-46*bt+5*np.exp(-((q-1.2)/.14)**2);p=fondi(p,('#12060a',)*3,np.clip(bt*1.25,0,1))   # il buco da cui esce la foglia nuova
    # l'occhio bianco
    E=masc(cr(OCC['su'],False,10)+cr(OCC['giu'],False,10));(ex,ey),er=OCC['c'],OCC['r'];sf_=np.sqrt(np.clip(1-((XX-ex)/(er*1.15))**2-((YY-ey)/(er*.92))**2,0,1));base=float(sfoca(H,14)[ey,ex]);H=np.where(E>.4,base-6+sf_*34,H);(ix,iy),ri=OCC['i'],OCC['ri'];q=np.hypot(XX-ix,(YY-iy)*1.03)/ri
    pe_=fondi(('#ecdca0','#b08a5c','#40202a'),('#c4685a','#6c2030','#240a18'),np.clip(sm(16,48,np.abs(XX-ex))*.95+.3*n2,0,1));pi_=fondi(('#f4fbe8','#a9c4b4','#3c4a50'),('#c8d8b0','#6c8a7c','#20282c'),np.clip(sm(.45,1.,q)*.8+.35*np.abs(np.sin(np.arctan2(YY-iy,XX-ix)*13+n2))*sm(.3,.8,q),0,1));pe_=fondi(pe_,pi_,sm(1.05,.93,q));pe_=fondi(pe_,('#30303a','#14141c','#06060a'),np.clip(np.exp(-((q-1.0)/.09)**2)*.9+sm(.44,.26,q)*.62,0,1));p=fondi(p,pe_,E)
    for P,w_,h_ in((OCC['su'],7,-13),([(x,y-15-3*math.sin(i)) for i,(x,y) in enumerate(OCC['su'])],5,8),(OCC['giu'][::-1],6,-9),([(x,y+13) for x,y in OCC['giu'][::-1]],5,7),([(x+(x-513)*.10,y+25) for x,y in OCC['giu'][::-1]],5,5)):
        k=np.zeros((N,N),np.float32);solco(k,P_:=[(x,y-(4 if h_==-13 else -4 if h_==-9 else 0)) for x,y in P],w_,h_,0,.2,.2);H=H+k*(1-E)
    H=np.where(m>.4,H,-1e3);return dict(W=W_,H=H,m=np.clip(m,0,1),p=p,t=t,u=u,mt=mt,mh=mh,B=B,E=E,fo=fo)
def occhio_china(seme=5):
    R=random.Random(seme);s='';(ex,ey),(ix,iy),ri=OCC['c'],OCC['i'],OCC['ri'];su,giu=cr(OCC['su']),cr(OCC['giu'])
    for i in range(20):   # vene rosse dagli angoli verso l'iride
        k=R.choice((-1,1));x,y=ex+k*R.uniform(38,46),ey+R.uniform(-8,14);P=[(x,y)]
        for j in range(4):P.append((P[-1][0]-k*R.uniform(4,7),P[-1][1]+R.uniform(-4.5,4.5)))
        s+=brush(P,R.uniform(1.6,3),.02,.9,R.choice(('#8a1420','#5a0c1c')),.85)
    s+=f'<path d="{path(cr(OCC["su"])+[(x,y+13) for x,y in cr(OCC["su"])[::-1]])}" fill="#14040c" opacity=".55"/>'   # la palpebra fa ombra
    s+=brush(OCC['su'],10,.15,.12)+brush(OCC['giu'],5.5,.2,.2,'#2a0a18')+f'<ellipse cx="{ix-7}" cy="{iy-3}" rx="5" ry="3.4" fill="#fffdf0" opacity=".95"/><circle cx="{ix+8}" cy="{iy+8}" r="1.8" fill="#fffdf0" opacity=".7"/>'
    for i in range(7):   # ciglia rade e lunghe
        t=.12+.80*i/6+R.uniform(-.05,.05);x,y=at(su,t);g=math.radians(-90+(t-.5)*96+R.uniform(-12,12));l=R.uniform(16,38);s+=brush([(x,y),(x+math.cos(g)*l*.5,y+math.sin(g)*l*.2+5),(x+math.cos(g)*l,y+math.sin(g)*l*.35+R.uniform(0,9))],3.,.02,.9,'#14060f')
    for i,(o,a,b) in enumerate(((22,.05,.95),(33,.15,.9),(45,.25,.8))):   # borse e grinze attorno
        s+=brush([(ex+(x-ex)*(1+o/70),y+o*.62) for x,y in giu[int(a*len(giu)):int(b*len(giu))][::6]],4.2-.6*i,.3,.4,'#1c0822',.75);s+=brush([(ex+(x-ex)*(1+o/80),y-o*.72) for x,y in su[int(a*len(su)):int(b*len(su))][::6]],4.4-.6*i,.3,.4,'#1c0822',.75)
    for k in range(5):   # zampe di gallina, verso la tempia
        g=math.radians(150+k*16);s+=brush([(462+math.cos(g)*8,568-math.sin(g)*8),(462+math.cos(g)*22,566-math.sin(g)*24),(462+math.cos(g)*36,562-math.sin(g)*46)],3.6,.1,.8,'#1c0822',.7)
    return s
def pelle_china(t_,seme=6):   # il resto della china: fronte, guance, bordo dello strappo, proboscide
    R=random.Random(seme);s=''
    for P in([(484,424),(518,412),(556,420),(588,414)],[(478,448),(514,438),(556,446),(590,440)],[(492,398),(524,386),(560,392)],[(474,474),(500,466),(540,472)],[(566,494),(580,512),(584,536)],[(560,508),(570,530),(570,552)],[(462,640),(484,652),(516,648)],[(462,664),(486,680),(512,676)],[(476,700),(490,722),(506,738)],[(500,746),(512,764),(516,790)]):s+=brush([(x+R.uniform(-3,3),y+R.uniform(-3,3)) for x,y in P],R.uniform(3.6,5),.25,.6,'#1a0822',.78)
    Q=cr(TES[:12],False,8)
    for i in range(0,len(Q)-2,2):   # fili di carne tesi tra pelle e osso
        if R.random()<.62:(x,y),(X,Y)=Q[i],Q[i+2];d=math.hypot(X-x,Y-y)+1e-6;nx,ny=-(Y-y)/d,(X-x)/d;l=R.uniform(9,22)*-1;k=R.uniform(-6,6);s+=brush([(x-nx*l*.4,y-ny*l*.4),(x+nx*l*.4+k*.4,y+ny*l*.4),(x+nx*l+k,y+ny*l+4)],R.uniform(2.6,4.6),.05,.8,R.choice(('#4a0c1c','#8a2030','#2a0612')),.9)
    for i in range(12):   # tratteggio sull'osso, lato in ombra
        y=404+i*14;s+=brush([(736-abs(y-480)*.06,y),(722,y+5),(706+R.uniform(-6,6),y+7)],3.2,.05,.85,'#3a1c20',.7)
    for a0,a1,n in((.22,.43,18),):
        for i in range(n):
            t=a0+(a1-a0)*(i+R.uniform(-.3,.3))/n;v=R.choice((-1,1,1));a=v*.97;b=v*R.uniform(-.7,.35);k=.012*(1-t*.5);s+=brush([PRO.p(t,a),PRO.p(t+k,a*.6+b*.4),PRO.p(t+k*1.2,a*.25+b*.75),PRO.p(t+k,b)],R.uniform(2.8,4.8),.03,.7,'#170720',.78)
            if i%5==0:c=R.uniform(-.9,.9);x,y=PRO.p(t,c);dx,dy=PRO.dir(t);g=R.uniform(12,26);w=1 if c>0 else -1;s+=brush([(x,y),(x+w*-dy*g*.5+dx*4,y+w*dx*g*.5+dy*4),(x+w*-dy*g+dx*12,y+w*dx*g+dy*12)],2.2,.05,.9,'#140610',.9)
    return s
# ═══ LA ZAMPA sull'orlo: il ginocchio in alto, il piede con le unghie rotte
def zampa():
    A=Riga([(470,712),(456,768),(446,826),(444,850)],[104,102,112,126],.72);H,m,t,u=A.h();n1,n2,n3=rm_(30,940),rm_(9,941),rm_(3,942);X,Y=XX-443,YY-850;q=np.hypot(X/72,Y/32);k=np.clip((1-q)*32+.5,0,1);H=np.where(np.maximum(m,k)>.3,somma(np.where(m>.3,H,-60),np.where(k>.3,np.sqrt(np.clip(1-q*q,0,1))*46,-1e3),14),-1e3);m=np.clip(netta(np.maximum(m,k),1.9)*np.clip((889+4*np.sin(XX/19)-YY)+.5,0,1),0,1)
    s_=(YY-700)+18*u*u;gr=np.maximum(np.exp(-(np.abs(np.sin(s_/19+n1*1.1))/.24)**2),.55*np.exp(-(np.abs(np.sin(s_/10.5+n1*1.6+2))/.26)**2))*sm(850,826,YY)*sm(-.9,.4,rm_(20,943)+.4);b,i=squame(13,944,1.2,.8,.06);sq=sm(.34,0,b);H=H-4.4*gr-2*sq+n1*2+n2*1.3+n3*.5
    p=fondi(MAL,MAS,np.clip(.45+.3*n1,0,1));p=fondi(p,NEC,np.clip(sm(-.1,1.1,rm_(26,945)+.3*n2)*.85,0,1));p=fondi(p,('#4c2e52','#200e2a','#0c0416'),np.clip(gr*.8+sq*.5,0,1));p=fondi(p,('#7a563e','#3a241e','#140b10'),np.clip(sm(.2,1.1,rm_(15,946)+.4*n2)*.8*sm(730,840,YY),0,1))
    for j,(x,y,a_,b_) in enumerate(((391,864,14,18),(421,871,17,20),(456,873,18,20),(490,867,15,18))):
        q=np.hypot((XX-x)/a_,(YY-y-(XX-x)**2*.006)/b_)+.04*n2;k=sm(1.05,.92,q)*(m>.4);H=np.where(k>.2,H+k*(9*np.sqrt(np.clip(1-q*q,0,1))+3),H)-5*np.exp(-((q-1.12)/.09)**2);cr_=np.exp(-((XX-x-3*np.sin(YY/5.+j)-(2 if j%2 else -4))/1.5)**2)*sm(y-b_*.2,y+b_*.5,YY)
        p=fondi(p,fondi(('#ecd6a4','#977250','#2e1722'),('#7a4a34','#38201e','#120a0e'),np.clip(sm(.2,1,(YY-y)/b_)*.7+.3*n2+cr_*.9*(j in(1,2)),0,1)),k);p=fondi(p,('#2a0e1c','#12060e','#060206'),np.clip(np.exp(-((q-1.10)/.08)**2)*.85,0,1)*(m>.4))
    s=pezzo(H,m,p,947,9,(6,14,10,.75),q=3,fino=1.4,base=.36,forza=.74,bagno=.22,luc=18,viola=.20,cavo=.052);R=random.Random(94)
    for i in range(20):y=700+i*6.6+R.uniform(-2,2);v=R.choice((-1,1));t_=min(.98,max(.02,(y-690)/165));s+=brush([A.p(t_,v*.96),A.p(min(1,t_+.03),v*.45),A.p(min(1,t_+.03),v*R.uniform(-.3,.2))],R.uniform(2.8,4.4),.04,.75,'#170720',.75)
    return s,m
def verme(P,W,seme):
    A=Riga(P,W,1.);h,m,t,u=A.h();c=np.clip(1-u*u,0,1);s_=t*A.L;h=h+1.6*np.sin(s_/2.3)*np.sqrt(c);p=fondi(('#f0a89c','#a2485a','#360e26'),('#c8788a','#6a2a4a','#22091e'),np.clip(.4+.5*np.sin(s_/2.3),0,1));p=fondi(p,('#f6c8a8','#c07a68','#4a1a2a'),np.exp(-((t-.40)/.07)**2)*.8);bu=sm(.12,.03,t);p=fondi(p,('#0c0408',)*3,bu)
    return pezzo(h,m*sm(.01,.05,t),p,seme,2.6,(4,8,5,.65),1.*(t>.10),q=2,fino=1.1,base=.40,forza=.68,bagno=1.2,luc=32)
def zolle(L,seme):   # pezzi di terra che rotolano giu': a strati, cosi' ognuno copre quelli dietro
    R=random.Random(seme);S=[]
    for x,y,z in L:
        k=R.choice((5,5,6,7));f=R.uniform(0,6);P=[(x+math.cos(a+f+R.uniform(-.34,.34))*z*R.uniform(.72,1.28),y+math.sin(a+f)*z*R.uniform(.52,.98)) for a in np.linspace(0,6.283,k+1)[:-1]];m=sfoca(masc(P),2.2)
        for c in S+[None]:
            if c is None:S.append([m.copy(),float(z)*(m>.02)])
            elif not ((c[0]>.02)&(sfoca(m,5)>.01)).any():c[0]+=m;c[1]+=z*(m>.02);break
            else:continue
            break
    s='';b,j=squame(8,seme,1.,.8,.05);n=rm_(5,seme+40)
    for i,(m,z) in enumerate(S):m=np.clip((m+.10*n*(m>.02)-.5)*4+.5,0,1);H=gonfia(m,16,160,2)+3*sm(0,.8,b)+n*.8;s+=pezzo(H,m,fondi(('#a87450','#543426','#180c10'),('#6e4632','#2e1b1a','#0e060a'),j),seme+i,3,(4,8,5,.7),q=2,fino=1.2,base=.36,forza=.66,bagno=.08,luc=14)
    return s
def zanne_t():
    z=zanna_e;return z([(520,700),(500,752),(452,784),(398,768),(362,718),(350,650)],[50,49,45,38,26,5],951,0,0)+z([(682,700),(704,752),(752,782),(802,762),(832,716)],[48,47,44,38,29],961,1,0)
def resto(k):
    random.seed(1939+k);_n[0]=290000+k*20000
    if k==0:return campana()+bocca_c()
    if k==1:return zampa()
    if k==2:return zanne_t()
    if k==3:return terra_([(390,868),(392,846),(416,828),(446,828),(478,828),(506,820),(522,804),(540,788),(566,796),(600,790),(640,796),(664,784),(690,770),(712,760),(736,768),(752,782),(774,784),(796,800),(812,824),(820,852),(814,876),(740,900),(600,910),(460,900)])
    if k==4:
        o=Orecchio(O=(558,222),sx=-1,z=.29,rot=14,seme=870);q=orecchio(o,([(640,384),(634,336),(612,296),(586,262),(570,238)],[21,17,15,16,20]));return pezzo(sfoca(riempi(q['H'],q['m'],2),.8),q['m']*sm(384,372,YY),q['p'],871,7,None,sm(380,366,YY),q=2,fino=1.2,base=.38,forza=.74,bagno=.26,luc=20,viola=.18,cavo=.05)+''.join(brush([o.pol(a,340),o.pol(a+4,270),o.pol(a+6,190)],2.8,.2,.8,'#3a0c26',.8) for a in NER[2:-2]),q['m']
    if k==6:return zolle([(530,353,13),(507,367,9),(553,347,8),(490,385,5),(545,366,5),(520,376,4),(708,366,8),(722,378,5)],976)
    if k==5:return zolle([(684,800,23),(744,802,33),(790,836,22),(706,846,24),(758,862,17),(806,866,13),(668,842,11),(728,836,9),(690,872,13),(738,884,14),(786,892,11),(716,896,8),(812,900,8),(766,908,7),(800,926,5),(531,890,10)],970)
def taglia(s,a,b):_n[0]+=1;return f'<clipPath id="tg{_n[0]}"><rect x="0" y="{a}" width="1200" height="{b-a}"/></clipPath><g clip-path="url(#tg{_n[0]})">{s}</g>'
def _uno(j):return j[0](j[1])
def pianta():
    with mp.get_context('fork').Pool(4) as P:a,b,sc,(sz,mz),(tl,ml,td,md),so,(sn,mn),zl,zt=P.map(_uno,[(lato,0),(lato,1)]+[(resto,k) for k in range(7)],1)
    random.seed(1977);_n[0]=450000;q=cranio(a,b);H,m,p,t=q['H'],q['m'],q['p'],q['t'];Hs=sfoca(riempi(H,m,3),.9);C=orlo(luci(Hs,p,base=.36,forza=.74,cavo=.052,bagno=.24+.5*q['E'],luc=20,viola=.18,seme=991,scuro=.20*sm(700,820,YY)*q['mh']*(1-(q['mt']>.3)*sm(.35,.5,t))),m,1,1.4);al=np.clip(sfoca(m,1)*1.25-.12,0,1)
    giu=q['mt']*sm(.415,.425,t);su=m*(1-(q['mt']>.3)*(t>.62));oa,ob=a['o'],b['o'];cm=CAN.h()[1];X,Y=loc(*BO[:2],BO[4]);mc=np.maximum(cm*(Y>-6),np.clip((1.0-np.hypot(X/BO[2],Y/BO[3]))*60,0,1))
    s=taglia(sz,0,804)+tinta_(INK,contorno_k(su,9,62)*np.clip(riga(-6)-YY,0,1))+sotto(su*(YY<770),mz*(YY>690),-8+8,14,10,.7)+immagine(C,al*(YY<riga(2)))+sotto(mn,su,5,7,5,.6)+sn+zt
    s+=china_o(a,811)+china_o(b,861)+peli(oa,11,821)+punti(oa,[(292,120),(246,96),(204,84),(166,60)],7,831)+forbicina(oa,[(6,8),(26,24),(46,44),(62,68),(70,92)],841)+gioielli(oa,((.50,15),(.565,14),(.63,13)),880,a['m'])+gioielli(ob,((.55,15),(.62,14)),890,b['m'])+tunnel(ob,34,190,15,875)
    x,y=oa.T(30,212);s+=foro(x,y,4)+anello(x-1,y+25,24,6.,845,rot=-4,sch=.74)+sonaglio(x,y+64,16,847)
    s+=peli(ob,8,871)+sc;k=b['m']*sm(1.05,.9,np.hypot((ob.U+30)/32,(ob.V-14)/44));s+=ombra(k,0,3,4,.7,np.clip(cm*(1-k),0,1))+immagine(C,k)+sangue([(774,528),(778,548),(773,574),(776,602),(770,636),(773,672)],[13,9,6,5,4.5,4],895,5.4)+sangue([(788,526),(796,544),(798,568)],[8,4.5,3],897,3.6)
    return q,C,al,s,(sz,mz,tl,ml,td,md,so,zl,giu,mc,mn,su)
def finale():
    q,C,al,s,(sz,mz,tl,ml,td,md,so,zl,giu,mc,mn,su)=pianta();m=q['m'];t=q['t']
    s+=occhio_china()+pelle_china(t)+sangue([(500,596),(496,620),(500,648),(494,676)],[8,6,5,4],898,4.4)+verme([(684,566),(700,584),(722,592),(734,614),(720,636),(700,634)],[13,15,15,14,12,6],981)
    M=np.maximum(np.maximum(su,mc),mn);terra=np.clip(YY-riga(-8),0,1)*np.clip(riga(60)-YY,0,1)*sm(196,180,np.abs(XX-600));s=tinta_(INK,contorno_k(M,12,61)*(1-terra)*(YY<riga(-4)))+s+so
    # zampa, zanne, proboscide: scavalcano la terra e l'orlo
    s+=taglia(tinta_(INK,contorno_k(mz,12,64)*np.clip((YY-790)/10,0,1))+sz,804,1200)+zl
    for zs,zm,(x,y) in((tl,ml,(518,712)),(td,md,(684,712))):   # la zanna esce dal fodero: il labbro di carne le torna davanti
        s+=sotto(zm,np.maximum(m,mz),8,12,9,.7)+zs;k=m*q['mh']*sm(1.08,.92,np.hypot((XX-x)/40,(YY-y+16)/24));s+=ombra(k,0,5,5,.7,np.clip(zm*(1-k),0,1))+immagine(C,k*al)
    for P in([(474,694),(486,710),(508,719),(530,716),(548,704)],[(664,704),(680,714),(702,718),(722,712)]):s+=brush(P,5.5,.35,.35,'#1a0822',.9)
    g=giu;np_=1-np.clip(q['mt']*(t<.5)*1.5,0,1);s+=ombra(g,9,13,9,.75,np.clip((1-g)*(YY>770)*np_,0,1))+tinta_(INK,contorno_k(g,10,65)*np.clip((YY-770)/16,0,1)*np_)+immagine(C,g*al)
    R=random.Random(6);return s+china_giu(1-q['W'])+punta_p()
def china_giu(V):
    R=random.Random(66);s=''
    for i in range(40):t=.44+.53*(i+R.uniform(-.3,.3))/40;v=R.choice((-1,1,1));a=v*.97;b=v*R.uniform(-.7,.35);k=.012*(1-t*.5);s+=tratto(V,[PRO.p(t,a),PRO.p(t+k,a*.6+b*.4),PRO.p(t+k*1.2,a*.25+b*.75),PRO.p(t+k,b)],R.uniform(2.8,4.8),.03,.7,'#170720',.78)
    return s
if __name__=='__main__':scrivi('pianta-orecchio',finale())
