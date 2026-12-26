# Orecchio d'Elefante, pianta della Tana. Tema: nomi veri di piante presi alla lettera. La pianta vera ha foglie grandi a cuore: qui le foglie sono le orecchie marce di un elefante morto.
# E' quasi tutto scheletro e sta uscendo storto dalla terra: il teschio, le zanne, la proboscide ridotta a vertebre, le dita di una zampa gia' aggrappate all'orlo. Di pelle restano brandelli. Niente oggetti: solo un campanello al lobo, che suona quando qualcuno sta per bussare
import sys,multiprocessing as mp
from capelvenere import *
from capelvenere import _n
from valvola import orlo
MAL=('#d6b6c0','#7c5676','#1f0e28');MAS=('#a08098','#4a3056','#140820');AVO=('#f8e4b4','#b48c54','#34181e');AVV=('#d8a860','#7a4a2a','#24101a');COR=('#ff9c84','#b03a4c','#340a28');LUM=('#ffcf98','#f07a50','#741a38');CHI=('#f0c4b4','#b87478','#421830');VEE=('#8a2a4c','#480e34','#1a0518')
STE=('#b4bf6c','#566a34','#141c18');OTN=('#ffe490','#a8701c','#2c120e');NEC=('#b4b27c','#5c6242','#16181a');LIVI=('#9a6a94','#48264f','#14081e');OSS=('#f2e4b8','#a98a60','#33202a');CRU=('#e0605a','#7c1a30','#22061a')
SEC=('#b8a468','#665230','#1c1416');ORO=('#fff0a8','#dc9e2c','#5a2a0c')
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
def orecchio(o,gambo=None,strappi=(),fori=(),buco=1.,marcio=0.,morsi=(),rete=0.):
    """torna altezza, sagoma, colori e il gambo: l'orecchio e il suo picciolo sono una pelle sola"""
    R=random.Random(o.seme);U,V,r,th=o.U,o.V,o.r,o.th;z=o.z;P=cr(o.L(SAG),True,10);P=[(x+R.uniform(-1.6,1.6),y+R.uniform(-1.6,1.6)) for x,y in P];m=masc(P)
    for S in strappi:m=m*(1-masc(cr(o.L(S),True,6)))
    for S in morsi:   # carne che manca: l'orlo resta sfrangiato
        q=sfoca(masc(o.L(S)),2.5);q=q+(.16*rm_(9,o.seme+41)+.10*rm_(4,o.seme+42))*sm(.01,.2,sfoca(q,6));m=m*(1-sm(.42,.58,q))
    for x,y,a,b in fori:g_=math.radians(x*7+y*3);X_,Y_=(U-x)*math.cos(g_)+(V-y)*math.sin(g_),(V-y)*math.cos(g_)-(U-x)*math.sin(g_);q=np.hypot(X_/a,Y_/b)+.24*rm_(13,o.seme+31)+.13*rm_(5,o.seme+32);m=m*np.clip((q-1)*a*z+.5,0,1)
    m=np.clip(sfoca(m,1.2)*1.9-.45,0,1);n1,n2,n3=rm_(46,o.seme),rm_(12,o.seme+1),rm_(3,o.seme+2);bor=np.clip((sfoca(m,9)-.5)*2,0,1)   # bor: 0 sull'orlo, 1 dentro
    lon=sm(70,330,r)
    # la membrana: una conca, gonfia tra una nervatura e l'altra; verso l'orlo si increspa
    fa=np.interp(np.degrees(th-o.gira(r)),NER,range(len(NER)));go=np.abs(np.sin(np.pi*fa))**.62;H=34*sm(20,360,r)+lon*(23*go+6*np.sin(fa*9.4+n1*1.3+r*.02))+n1*3-15*(1-bor)**2*sm(-60,40,V-60)
    VE=vene(o,m,R)*sm(60,110,r);ve=sfoca(VE,.9)
    if rete:   # la foglia ridotta alle sue nervature: tra l'una e l'altra non c'e' piu' niente
        lb,_=squame(23,o.seme+61,1.15,.8,.10);zo=np.clip(sm(.30,.62,rm_(40,o.seme+62)*.30+sm(120,320,r)*.75+n2*.05-.18+(rete-1)),0,1)*sm(90,150,r);tie=np.clip(np.maximum(np.maximum(sm(.10,.34,ve),sm(.46,.22,lb)),sm(.50,.15,bor)),0,1);cut=zo*(1-tie);nerv=zo*tie;H=H-7*cut+3*nerv;m=m*(1-cut*sm(1.25,1.4,rm_(30,o.seme+63)+.15*n2))
    H=H+ve*7.5+n2*1.5+n3*.45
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
        ma=np.clip(sm(1.0,.10,bor+.25*n2)*.95*sm(-1.1,.3,rm_(34,o.seme+9)+.2)+sm(.15,1.1,rm_(40,o.seme+10)+.35*n2)*.85*sm(70,190,r),0,1)*marcio;p=fondi(p,LIVI,(.20+.35*sm(.2,1.2,rm_(30,o.seme+11)))*marcio*sm(50,150,r));p=fondi(p,SEC,np.clip(.30+.40*sm(-.8,.9,rm_(52,o.seme+12))+.25*sm(120,330,r),0,1)*sm(46,130,r)*marcio);p=fondi(p,NEC,ma*.88*(1-.5*ve));p=fondi(p,('#6a4428','#341a18','#120810'),np.clip(sm(.42,.05,bor+.12*n2)*1.05,0,1)*marcio*.85)
    if rete:p=fondi(p,('#dcc08c','#967448','#2e1c1a'),nerv*.65);p=fondi(p,fondi(('#6e4038','#341a22','#10070f'),('#4a3a3e','#221620','#0a060c'),np.clip(.5+.6*n1,0,1)),cut*.94)
    p=fondi(p,('#5a3050','#2c1230','#12061a'),sq*.20);return dict(H=H,m=m,p=p,bor=bor,kr=kr,o=o,G=G,ri=ri,an=an,VE=ve,bu=bu)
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
# ═══ LE ZANNE
def zanna_e(P,W,seme,rotta=0,xc=0,colta=0,acerba=0):   # acerba: ancora scura e sporca di terra; xc: da li' in poi e' ancora dietro l'orlo del vaso; colta: staccata, con la radice tagliata
    A=Riga(P,W,.96,16);h,m,t,u=A.h();v=1 if P[-1][0]<P[0][0] else -1;m=netta(m,1.9)*(np.where((XX-xc)*v>0,np.clip(riga(1)-YY+.5,0,1),1) if not colta else np.clip((XX-P[0][0])*A.dir(.02)[0]+(YY-P[0][1])*A.dir(.02)[1]+.5,0,1));n1,n2,n3=rm_(26,seme),rm_(7,seme+1),rm_(2.5,seme+2);s_=t*A.L;v=1 if P[-1][0]<P[0][0] else -1
    if rotta:m=np.clip(sfoca(m*(t<.950+.012*np.sin(u*5+1)+.006*n2),.7)*1.6-.3,0,1)
    ve=np.zeros((N,N),np.float32);R=random.Random(seme)
    for i in range(13):   # crepe lunghe, secondo la fibra
        a=R.uniform(.08,.7);b=min(.97,a+R.uniform(.18,.4));c=R.uniform(-.75,.75);q=[A.p(a+(b-a)*k/6,c+.10*math.sin(k*1.9+i)) for k in range(7)];g,d,tt,_=lin(q,8);ve[g]=np.maximum(ve[g],np.exp(-(d/R.uniform(.9,1.9))**2)*punta(tt,.3,.5)*R.uniform(.5,1.))
    an=np.exp(-(np.abs(np.sin(s_/9+n1*.8))/.25)**2)*sm(.45,.05,t);H=h-3.*ve-1.0*an+n2*.7+n3*.25
    fb=camp(TF,u*np.interp(t,A.ti,A.Wi)/4.2+seme,s_/40.)*np.sqrt(np.clip(1-u*u,0,1));an2=np.exp(-(np.abs(np.sin(s_/26+n1*.5+u*u*.9))/.16)**2)*sm(.80,.30,t);H=H+fb*.75-1.5*an2
    p=fondi(AVO,AVV,np.clip(sm(.60,.0,t+.10*n1)*.95+.22*n1+.30*sm(.2,1,-u*v),0,1));p=fondi(p,('#b07a44','#5e3420','#20100e'),np.clip(sm(.7,1.9,-fb)*.42+an2*.30,0,1));p=fondi(p,('#fffbe6','#ecd29a','#7a5238'),sm(.62,1.,t)*.75);p=fondi(p,('#5a2c1e','#280e12','#10060a'),np.clip(ve*.95,0,1));p=fondi(p,('#6a4230','#301a1a','#120a0c'),np.clip(sm(.20,.02,t+.05*n2)*.9+an*.25,0,1));p=fondi(p,('#b08650','#62432a','#22121a'),acerba*np.clip(.62+.30*n1+.22*n2-.35*sm(.75,1.,t),0,1)) if acerba else p
    s=pezzo(H,m,p,seme+3,7,(7,13,8,.70),q=2,fino=1.4,base=.38,forza=.72,bagno=.10+.75*sm(.25,.65,t),luc=30,viola=.22,cavo=.045)
    for i in range(26):   # tratteggio sul lato in ombra
        t_=.16+.74*i/25+R.uniform(-.008,.008)
        if A.p(t_,-v*.97)[1]>846+27*math.sqrt(max(0,1-((A.p(t_,-v*.97)[0]-600)/212)**2))-1 and (A.p(t_)[0]-xc)*v>-14 and not colta:continue
        s+=brush([A.p(t_,-v*.97),A.p(t_+.02,-v*.62),A.p(t_+.05,-v*R.uniform(.05,.55))],R.uniform(2.4,3.8),.04,.85,'#2a1018',.72)
    if rotta:   # la punta spezzata: dentro si vede l'osso vivo
        x,y=A.p(.955);d=A.dir(.95);X,Y=loc(x,y,math.degrees(math.atan2(d[1],d[0])));w=A.w(.955)/2;q=np.hypot((X-1)/(w*.50),Y/(w*1.0))+.06*n2;k=np.clip((1-q)*7+.5,0,1);s+=pezzo(3*n2-6*sm(.6,.2,q),k,fondi(('#ffe8c8','#c07a60','#3c1420'),('#7a1c28','#3a0a18','#12040a'),sm(.62,.3,q)),seme+5,2.4,None,q=2,fino=1,base=.42,forza=.6,bagno=.4,luc=20)
    return s,m
# ═══ IL CAMPANELLO, IL VERME, LE ZOLLE
def anello(x,y,r,w,seme,apre=0.,rot=0,sch=1.):   # cerchio d'oro infilato: il pezzo dietro non si vede
    a0=-90+apre;P=[(x+math.cos(math.radians(a))*r*sch,y+math.sin(math.radians(a))*r) for a in np.linspace(a0,a0+360-apre*2,15)];P=[(x+(a-x)*math.cos(math.radians(rot))-(b-y)*math.sin(math.radians(rot)),y+(a-x)*math.sin(math.radians(rot))+(b-y)*math.cos(math.radians(rot))) for a,b in P]
    q=Riga(P,[w]*len(P),1.);h,m,t,u=q.h();return pezzo(h+rm_(4,seme)*.3,m,ORO,seme,2.,(5,8,5,.6),q=2,fino=1,base=.40,forza=.72,bagno=1.1,luc=30,viola=.1)
def foro(x,y,r):return f'<ellipse cx="{x:.1f}" cy="{y:.1f}" rx="{r*1.5:.1f}" ry="{r*1.7:.1f}" fill="#8a1c34" opacity=".55"/><ellipse cx="{x:.1f}" cy="{y:.1f}" rx="{r:.1f}" ry="{r*1.15:.1f}" fill="#1a0410"/>'
def sonaglio(x,y,r,seme):   # un campanello: suona da solo quando arriva qualcuno
    X,Y=XX-x,YY-y;q=np.hypot(X,Y)/r;m=np.clip((1-q)*r+.5,0,1);H=np.sqrt(np.clip(1-q*q,0,1))*r;f=np.exp(-((X-Y*.10)/1.9)**2)*sm(r*.10,r*.24,Y);bu=sm(1.15,.8,np.hypot(X-1,Y-r*.20)/(r*.19));H=H-5*f-8*bu+3.4*np.exp(-((Y+r*.10-X*X*.006)/2.6)**2);p=fondi(ORO,('#caa04a','#74481c','#2a140e'),np.clip(.2+.3*rm_(8,seme),0,1));p=fondi(p,('#1c0a0a',)*3,np.clip(np.maximum(f,bu)*1.2,0,1));return pezzo(H,m,p,seme+1,2.6,(6,10,6,.65),q=2,fino=1,base=.40,forza=.72,bagno=1.1,luc=34,viola=.1)
def sangue(P,W,seme,g=6):   # una riga scura che scende e finisce in goccia: bagnata, senza contorno, si scurisce dove si assottiglia
    A=Riga(P,W,.8);h,m,t,u=A.h();x,y=A.p(1.);q=np.hypot(XX-x,(YY-y)*.86)/g;k=np.clip((1-q)*g+.5,0,1);n=rm_(5,seme);h=np.where(np.maximum(m,k)>.3,somma(np.where(m>.3,h,-40),np.where(k>.3,np.sqrt(np.clip(1-q*q,0,1))*g*1.2,-1e3),4),-1e3);m=np.clip(sfoca(np.maximum(m,k),1.)*1.35-.12,0,1);bo=sm(.95,.45,sfoca(m,1.6))
    C=luci(riempi(h,m,2),fondi(('#c8283a','#6e0a1c','#24040e'),('#4a0814','#26040c','#100206'),np.clip(bo*.85+.18*n,0,1)),base=.36,forza=.6,bagno=1.5,luc=44,cavo=.02);return ombra(m,2,3,3,.45)+immagine(C,m*.95)
def verme(P,W,seme):
    A=Riga(P,W,1.);h,m,t,u=A.h();c=np.clip(1-u*u,0,1);s_=t*A.L;h=h+1.6*np.sin(s_/2.3)*np.sqrt(c);p=fondi(('#f0a89c','#a2485a','#360e26'),('#c8788a','#6a2a4a','#22091e'),np.clip(.4+.5*np.sin(s_/2.3),0,1));p=fondi(p,('#f6c8a8','#c07a68','#4a1a2a'),np.exp(-((t-.40)/.07)**2)*.8);bu=sm(.12,.03,t);p=fondi(p,('#0c0408',)*3,bu)
    return pezzo(h,m*sm(.01,.05,t),p,seme,2.6,(4,8,5,.65),1.*(t>.10),q=2,fino=1.1,base=.40,forza=.68,bagno=1.2,luc=32)
def zolle(L,seme):   # pezzi di terra che rotolano giu': a strati, cosi' ognuno copre quelli dietro
    R=random.Random(seme);S=[]
    bri=''
    for x,y,z in L:
        if z<8:
            for _ in range(3):X,Y,g=x+R.uniform(-1,1)*z*1.5*(_>0),y+R.uniform(-.5,.5)*z*(_>0),z*(.62 if _==0 else .34)*R.uniform(.8,1.1);bri+=f'<ellipse cx="{X+1:.1f}" cy="{Y+2:.1f}" rx="{g+1.6:.1f}" ry="{g*.8+1.5:.1f}" fill="#140a0c"/><ellipse cx="{X:.1f}" cy="{Y:.1f}" rx="{g:.1f}" ry="{g*.78:.1f}" fill="{R.choice(("#8a5c3e","#5e3a2a","#a07048"))}"/>'
            continue
        k=R.choice((4,5,5,6));f=R.uniform(0,6);sc=R.uniform(.55,.85);P=[(x+math.cos(a+f+R.uniform(-.42,.42))*z*R.uniform(.70,1.38),y+math.sin(a+f)*z*sc*R.uniform(.70,1.30)) for a in np.linspace(0,6.283,k+1)[:-1]];m=sfoca(masc(P),2.2 if z>8 else 1.)
        for c in S+[None]:
            if c is None:S.append([m.copy(),float(z)*(m>.02)])
            elif not ((c[0]>.02)&(sfoca(m,5)>.01)).any():c[0]+=m;c[1]+=z*(m>.02);break
            else:continue
            break
    s='';b,j=squame(8,seme,1.,.8,.05);n=rm_(5,seme+40)
    for i,(m,z) in enumerate(S):
        m=np.clip((m+.10*n*(m>.02)-.5)*4+.5,0,1)
        if m.max()<.5:continue
        H=gonfia(m,13,90,2)+4*sm(0,.8,b)+n*1.+rm_(14,seme+41)*3.5;s+=pezzo(H,m,fondi(('#a87450','#543426','#180c10'),('#6e4632','#2e1b1a','#0e060a'),j),seme+i,3,(4,8,5,.7),q=2,fino=1.2,base=.36,forza=.66,bagno=.08,luc=14)
    return s+bri
def taglia(s,a,b):_n[0]+=1;return f'<clipPath id="tg{_n[0]}"><rect x="0" y="{a}" width="1200" height="{b-a}"/></clipPath><g clip-path="url(#tg{_n[0]})">{s}</g>'
# ═══ IL TESCHIO, in coordinate sue; G lo inclina: sta uscendo di traverso
ANG=-8.
def G(x,y):a=math.radians(ANG);X=(x-600)*(.94 if x>600 else 1.);Y=y-840;return 630+X*math.cos(a)-Y*math.sin(a),797+X*math.sin(a)+Y*math.cos(a)
Gp=lambda P:[G(*q) for q in P]
def campi():a=math.radians(-ANG);X,Y=XX-630,YY-797;u=X*math.cos(a)-Y*math.sin(a);return np.where(u>0,u/.94,u)+600,X*math.sin(a)+Y*math.cos(a)+840
TS=[(600,251),(556,240),(502,240),(446,268),(414,322),(405,384),(417,436),(430,470),(410,502),(398,540),(405,580),(430,612),(464,634),(484,668),(486,716),(474,764),(466,806),(492,830),(540,828),(578,800),(600,784),(622,800),(660,828),(710,830),(734,806),(726,764),(714,716),(718,668),(738,634),(772,612),(796,580),(802,540),(790,502),(770,470),(784,436),(795,384),(786,322),(754,268),(698,238),(644,239)]
PEL=[[(370,318),(420,292),(446,330),(440,382),(470,420),(500,452),(524,492),(528,540),(514,580),(486,598),(470,622),(452,650),(420,650),(360,640),(360,420)],[(850,380),(792,392),(764,430),(752,470),(778,512),(790,560),(768,606),(776,650),(758,700),(800,690),(850,640)]]   # quello che resta della pelle: attorno alle orecchie e all'occhio
OCC=dict(su=[(434,560),(449,543),(468,537),(488,542),(501,556)],giu=[(501,556),(489,573),(467,579),(447,574),(434,560)],c=(467,557),ri=17);ORB=(738,548,45,42);NAS=(600,508,98,44)
SO=dict(O=(391,484),sx=-1,z=.78,rot=-13,seme=800);SD=dict(O=(765,436),sx=1,z=.77,rot=1,seme=850)
PRO=Riga([G(600,512),(590,548),(606,624),(630,700),(628,776),(598,846),(580,916),(604,986),(668,1022),(736,1006),(768,948),(746,898)],[88,96,102,104,100,93,85,75,63,53,46,44],.86,16)
def lato(k):
    random.seed(1919+k);_n[0]=230000+k*20000
    if k==0:return orecchio(Orecchio(**SO),strappi=([(420,120),(372,112),(338,120),(316,118),(344,132),(376,136),(420,150)],),morsi=([(460,30),(352,44),(306,84),(326,124),(262,146),(284,190),(226,214),(252,262),(204,292),(222,330),(180,356),(196,430),(460,440)],[(300,-250),(256,-226),(240,-250),(226,-320),(300,-330)]),fori=((262,-62,13,19),(206,196,11,18)),marcio=1.,rete=.93)
    return orecchio(Orecchio(**SD),strappi=([(430,-70),(372,-58),(340,-62),(322,-56),(346,-46),(376,-40),(430,-34)],[(270,360),(244,316),(236,284),(228,300),(232,330),(246,372)]),morsi=([(440,20),(364,40),(318,32),(292,66),(316,98),(280,128),(322,152),(440,170)],[(60,-330),(92,-262),(112,-240),(130,-262),(152,-250),(150,-330)]),fori=(),marcio=1.,rete=1.04)
def teschio(a,b):
    """teschio, orecchie e quel che resta della pelle: un rilievo solo, cosi' dove si toccano non c'e' nessuna giunta"""
    n1,n2,n3=rm_(44,900),rm_(11,901),rm_(3,902);LX,LY=campi();mh=masc(cr(Gp(TS),True))*np.clip(riga(-3)-YY+.5,0,1);H=gonfia(mh,104,1300,5)+16*mh
    bz=lambda x,y,rx,ry,h,rot=0,e=2.:bozza(H,*G(x,y),rx,ry,h,rot+ANG,e);sl=lambda P,w,h,*k:solco(H,Gp(P),w,h,*k)
    for q in((512,318,84,84,22),(690,318,84,84,20),(426,454,36,52,-26,12),(774,454,36,52,-26,-12),(600,430,70,40,-8),(470,548,58,54,-20),(ORB[0],ORB[1],62,58,-14),(600,650,26,80,-16)):bz(*q)
    for P,w,h in(([(602,256),(597,320),(602,384),(600,440)],24,9),([(414,512),(444,486),(490,484),(526,514)],13,-17),([(786,512),(756,486),(710,484),(674,514)],13,-17),([(404,584),(444,610),(500,604),(530,580)],15,-15),([(796,584),(756,610),(700,604),(670,580)],15,-15),([(600,612),(599,700),(601,790)],13,22),([(520,612),(506,680),(500,760)],8,8),([(556,640),(546,700),(540,780)],7,7),([(684,612),(696,680),(704,760)],8,8),([(644,640),(654,700),(660,780)],7,7)):sl(P,w,h)
    LB=np.zeros((N,N),np.float32);FD=LB.copy()
    for P,W in(([(552,612),(536,690),(520,786)],[74,92,108]),([(648,612),(664,690),(682,786)],[70,88,104])):   # le due colonne da cui escono le zanne
        g=Riga(Gp(P),W,.8);h,k,t,u=g.h();H=np.where((k>.3)&(mh>.02),somma(H,h+6+34*sm(.0,.6,t),24),H);LB=np.maximum(LB,k*np.exp(-((t-.93)/.045)**2));H=H+5*np.exp(-((t-.95+.012*n2)/.03)**2)*k
    x,y,rx,ry=NAS;q=np.hypot((LX-x)/rx,(LY-y+6-20*((LX-x)/rx)**2)/ry)+.022*n2+.03*n1;nb=sm(1.06,.84,q);H=H+13*np.exp(-((q-1.2)/.15)**2)-60*nb+22*nb*np.exp(-((LX-600-4*n2)/7)**2)*sm(530,495,LY)
    m=mh.copy();w=np.clip(sfoca(mh,11)*1.9-.42,0,1)
    # le orecchie
    pe=[(esa(z) if isinstance(z,str) else z)+0*XX[...,None] for z in MAL]
    for q_ in(a,b):k=(q_['m']>.4)&(m<.5);pe=[np.where((q_['m']>.02)[...,None],y_,x_) for x_,y_ in zip(pe,q_['p'])];H=np.where(q_['m']>.3,somma(np.where(m>.3,H,-60),q_['H']-10,20),H);m=np.maximum(m,q_['m'])
    # dov'e' ancora pelle
    S=np.zeros((N,N),np.float32)
    for P in PEL:S=np.maximum(S,masc(cr(Gp(P),True,4)))
    S=sfoca(S,6);S=np.clip(S+(.17*n2+.09*rm_(5,908)+.05*n1)*sm(.02,.25,S),0,1);S=sm(.46,.55,S)*(1-nb);B=mh*(1-S);bs=sfoca(S*mh,5);lem=np.clip(sfoca(B,5)*2,0,1)*S*mh;fr=B*sm(.03,.45,bs)
    # la pelle: grinze come sul corpo vivo, livida e verde
    yv=LY-.0016*(LX-560)**2+n1*9+n2*2.2;gf=np.zeros((N,N),np.float32)
    for f,q_,k in((25.,1.,0),(14.,.6,2)):v=np.abs(np.sin(yv/f*math.pi+k+.8*n1));gf=np.maximum(gf,np.exp(-(v/.18)**2)*q_*sm(-.7,.7,rm_(30,740+k)+.25*(k==0)))
    gf=gf*(1-qq(*G(467,557),50,42));b1,_=squame(17,903,1.25,.8,.06);r1=sm(.36,0,b1);H=H+w*S*(9-4.6*gf-2.2*r1+n1*1.6+n2*1.4+n3*.5)+6*sm(.05,.7,lem)
    ps=fondi(MAL,MAS,np.clip(.55+.32*n1,0,1));ps=fondi(ps,NEC,np.clip(sm(-.3,1.0,rm_(38,905)+.35*n2)*.9,0,1));ps=fondi(ps,LIVI,np.clip(sm(.7,1.6,rm_(30,906)+.3*n2)*.6+qq(*G(467,557),62,54)*.80,0,1));ps=fondi(ps,('#4c2e52','#200e2a','#0c0416'),np.clip(gf*.8+r1*.22,0,1));ps=fondi(ps,CRU,np.clip(sm(.25,.95,lem)*.9,0,1));ps=fondi(ps,('#3a1018','#1a060e','#0a0208'),np.clip(sm(.75,1.,lem)*.30,0,1))
    # l'osso: giallo, macchiato di terra, con pori, crepe e le cuciture del cranio
    ve=np.zeros((N,N),np.float32);R=random.Random(91)
    def crepa(P,q_,j=3.):
        nonlocal ve
        g,d,tt,_=lin([(x_+R.uniform(-j,j),y_+R.uniform(-j,j)) for x_,y_ in cr(Gp(P),False,4)],8,2);ve[g]=np.maximum(ve[g],np.exp(-(d/q_)**2)*punta(tt,.08,.5))
    for P,q_ in(([(672,342),(664,384),(676,420),(660,452),(668,486)],2.6),([(664,384),(640,402),(622,396)],1.8),([(660,452),(642,470),(640,488)],1.6),([(726,330),(748,352),(752,392),(772,412)],2.2),([(560,250),(566,300),(548,336),(556,372)],2.2),([(548,336),(524,346),(506,372)],1.6),([(690,640),(700,690),(692,740)],2.0),([(700,690),(716,706)],1.4),([(560,700),(566,744),(556,776)],1.8),([(536,430),(552,452),(546,476)],1.6)):crepa(P,q_)
    for P in([(600,262),(598,330),(601,400),(600,452)],[(600,408),(560,398),(520,404),(486,396)],[(600,408),(640,396),(676,402),(720,392)]):   # cuciture: una riga che va a zigzag
        Q=cr(Gp(P),False,9);Q=[(x_+(4.5 if i%2 else -4.5)*R.uniform(.5,1.2)*(1 if abs(P[0][0]-P[-1][0])<9 else 0),y_+(4. if i%2 else -4.)*R.uniform(.5,1.2)*(0 if abs(P[0][0]-P[-1][0])<9 else 1)) for i,(x_,y_) in enumerate(Q)];g,d,tt,_=lin(Q,7,1);ve[g]=np.maximum(ve[g],.72*np.exp(-(d/1.7)**2)*punta(tt,.05,.2)*sm(-.9,.1,n2[g]+.5*n1[g]+.4))
    po=sm(1.3,2.0,rm_(4,909)+.22*n1);cav=np.clip((sfoca(H,16)-H)/16,0,1);co_=sm(610,680,LY);fb=camp(TF,(LX+9*n1*.3)/2.7,LY/38.)*co_+camp(TF,(LX+LY*.5)/3.4+9,(LY-LX*.35)/26.)*(1-co_)*.8;sc=np.exp(-(np.abs(np.sin((LX-600+(LX-600)*(LY-640)*-.0004)/11+n1*.7+n2*.35))/.20)**2)*co_*sm(-.9,.4,rm_(34,918)+.3);cr_b,_=squame(26,919,1.,1.,.10);cr_=np.exp(-(cr_b/.10)**2)*sm(.5,1.4,rm_(38,921)+.35*n2)
    H=H-w*B*(6*ve+2.0*po+3.4*sc+2.4*cr_)+B*w*(1-.8*nb)*(n2*1.5+n3*.6+rm_(26,911)*2.0+fb*.95)
    pb=fondi(OSS,('#d2a866','#7a5432','#241219'),np.clip(.22+.34*n1+.18*n2+cav*.5,0,1));pb=fondi(pb,NEC,np.clip(sm(.5,1.7,rm_(30,910)+.3*n2)*.60,0,1));pb=fondi(pb,('#7a563e','#3a241e','#140b10'),np.clip(sm(.2,1.3,rm_(20,907)+.5*n2)*sm(330,250,LY)*.8+sm(700,815,LY+n2*18+n1*12)*.90+cav*.35,0,1));pb=fondi(pb,('#8e6640','#4c2c20','#180c10'),np.clip(sm(.6,1.9,-fb)*.42+sc*.55,0,1));pb=fondi(pb,('#5a2c1e','#28100f','#0e0508'),np.clip(ve*1.05+po*.45+cr_*.75,0,1));pb=fondi(pb,('#8a3a2c','#421218','#14040c'),np.clip(fr*.95,0,1));pb=fondi(pb,('#fff2cc','#c8a878','#4a2c2a'),np.clip(LB*.35*sm(1.,.3,cav),0,1))
    H=H-7*sfoca(B,1.2)*sm(.02,.3,bs)
    # il cranio sfondato: dentro l'osso di elefante e' un alveare
    x,y=G(694,300);c_=math.radians(ANG+20);X,Y=(XX-x)*math.cos(c_)+(YY-y)*math.sin(c_),(YY-y)*math.cos(c_)-(XX-x)*math.sin(c_);q=np.hypot(X/54,Y/38)+.20*rm_(15,912)+.08*n2;hv=np.clip((1-q)*14+.5,0,1)*mh;hb,hi=squame(19,913,1.05,.82,.05);pa=sm(.52,.20,hb);H=H+hv*(-30+17*pa-9*hi*(1-pa)-10*sm(1.,.4,q))+6*np.exp(-((q-1.10)/.09)**2)*mh
    pb=fondi(pb,('#d8a878','#7c4634','#26101a'),hv);pb=fondi(pb,('#4a1a1c','#1a080e','#080308'),np.clip(hv*(1-pa)*(.75+.5*hi),0,1));pb=fondi(pb,('#3a1614','#1a080c','#0a0306'),np.clip(np.exp(-((q-.97)/.06)**2)*mh*.8,0,1))
    p=fondi(ps,pb,np.clip(B,0,1));p=fondi(pe,p,w)
    # le orbite, il naso
    x,y,rx,ry=ORB;q=np.hypot((LX-x)/rx,(LY-y)/ry)+.05*n2;bu=sm(1.10,.76,q)*mh;H=H+10*np.exp(-((q-1.24)/.15)**2)*mh-66*bu;p=fondi(p,('#6a3424','#2a1012','#0c0308'),np.clip(sm(1.25,.98,q),0,1)*mh*.85);p=fondi(p,('#0a0408',)*3,np.clip(bu*1.3,0,1));p=fondi(p,('#5a3026','#241016','#080306'),np.clip(nb*1.25,0,1));p=fondi(p,('#160810','#0c0409','#060205'),np.clip(sm(1.0,.50,np.hypot((LX-600)/94,(LY-516-16*((LX-600)/98)**2)/40))*1.35,0,1)*nb*.96)
    for x,y in((490,652),(712,650)):q=np.hypot((LX-x)/9,(LY-y)/15)+.12*n2;k=sm(1.1,.7,q)*mh;H=H-20*k;p=fondi(p,('#140609',)*3,np.clip(k*1.2,0,1)*(1-S*.6))
    # l'occhio che si muove ancora: piccolo, da animale, in fondo alla sua orbita
    E=masc(cr(Gp(OCC['su']),False,10)+cr(Gp(OCC['giu']),False,10));ex,ey=G(*OCC['c']);ri=OCC['ri'];hc=qq(ex,ey,46,38);H=H-26*hc;base=float(sfoca(H,10)[int(ey),int(ex)]);sf_=np.sqrt(np.clip(1-((XX-ex)/42)**2-((YY-ey)/36)**2,0,1));H=np.where(E>.4,base-14+sf_*26,H);ix,iy=ex+4,ey+1;q=np.hypot(XX-ix,YY-iy)/ri
    pz=fondi(('#d8b878','#8a5638','#2a1018'),('#8c3830','#4a141e','#1c0810'),np.clip(sm(12,32,np.abs(XX-ex))+.3*n2,0,1));pi_=fondi(('#f6ffd0','#c2d88a','#4a5c34'),('#a8b45c','#54682c','#1a2414'),np.clip(sm(.35,1.,q)*.85+.35*np.abs(np.sin(np.arctan2(YY-iy,XX-ix)*11+n2))*sm(.35,.8,q),0,1));pz=fondi(pz,pi_,sm(1.06,.92,q));pz=fondi(pz,('#1c2010','#0c1008','#050604'),np.clip(np.exp(-((q-1.02)/.10)**2)*.9+sm(.42,.24,q)*.72,0,1));p=fondi(p,pz,E);p=fondi(p,('#3a1a3c','#1a0820','#0a0310'),np.clip(hc*1.15-.25,0,1)*(1-E)*.85)
    for o,w_,h_ in((0,6,-12),(13,5,8),(23,4,6)):k=np.zeros((N,N),np.float32);solco(k,[(x_,y_-3-o) for x_,y_ in Gp(OCC['su'])],w_,h_,0,.2,.2);H=H+k*(1-E)
    for o,w_,h_ in((0,5,-9),(12,4,7),(21,4,5)):k=np.zeros((N,N),np.float32);solco(k,[(x_,y_+3+o) for x_,y_ in Gp(OCC['giu'][::-1])],w_,h_,0,.2,.2);H=H+k*(1-E)
    H=np.where(m>.4,H,-1e3);return dict(H=H,m=np.clip(m,0,1),p=p,mh=mh,S=S*mh,B=B,E=E,hv=hv,nb=nb,bu=bu)
def china_t(q):   # la china sul teschio
    R=random.Random(66);s='';B=q['B']*(1-q['hv'])*(1-q['bu'])*(1-q['nb']);T=lambda P,*k:tratto(B,Gp(P),*k);su,giu=Gp(OCC['su']),Gp(OCC['giu'])
    for i in range(30):   # lato in ombra: tratti corti che entrano dal bordo
        y=300+i*18;x=float(np.interp(y,[236,322,384,436,470,502,540,580,612,634,668,716,764,806],[715,786,795,784,770,790,802,796,772,738,718,714,726,734]))-5
        if 495<y<600:continue
        l=R.uniform(16,46);s+=T([(x,y),(x-l*.5,y+7),(x-l,y+8+R.uniform(-3,5))],R.uniform(3,4.6),.04,.85,'#2a1016',.75)
    for x0,y0,x1,y1,n in((484,690,470,800,15),(716,690,730,800,15),(590,650,580,784,12),(612,650,622,784,12)):   # le colonne delle zanne
        for i in range(n):k=(i+R.uniform(.2,.8))/n;x,y=x0+(x1-x0)*k,y0+(y1-y0)*k;v=1 if x0 in(484,612) else -1;s+=T([(x,y),(x+v*R.uniform(7,13),y+4),(x+v*R.uniform(14,34),y+3)],R.uniform(2.4,3.8),.05,.85,'#2a1016',.72)
    for P in([(508,640),(500,700),(494,760)],[(548,650),(540,716),(534,790)],[(696,640),(702,700),(708,760)],[(656,650),(662,716),(668,790)],[(530,700),(526,746),(520,800)],[(676,690),(680,740),(686,800)]):s+=T([(x+R.uniform(-3,3),y+R.uniform(-9,9)) for x,y in P],R.uniform(3,4.4),.3,.6,'#2a1016',.72)
    for P in([(520,470),(548,462),(580,470)],[(622,470),(652,462),(682,474)],[(498,276),(470,300),(456,334)],[(628,560),(664,574),(684,596)],[(524,250),(504,262),(490,280)],[(560,610),(548,640),(544,672)],[(642,612),(652,640),(656,672)]):s+=T(P,R.uniform(3.4,4.6),.3,.5,'#2a1016',.7)
    for a in range(0,360,24):   # raggi attorno al naso e all'orbita vuota
        for x,y,rx,ry,k0,k1 in((*NAS,1.10,1.38),(*ORB,1.10,1.42)):
            if R.random()<.72:g=math.radians(a+R.uniform(-9,9));s+=T([(x+math.cos(g)*rx*k0,y+math.sin(g)*ry*k0),(x+math.cos(g+.05)*rx*(k0+k1)/2,y+math.sin(g+.05)*ry*(k0+k1)/2),(x+math.cos(g+.08)*rx*k1,y+math.sin(g+.08)*ry*k1)],3.4,.04,.9,'#2a0e14',.75)
    for P in([(420,330),(438,352),(436,380)],[(400,420),(430,440),(462,452)],[(396,452),(430,474),(470,478),(502,494)],[(404,612),(440,622),(468,616)],[(420,640),(446,648),(470,642)],[(430,668),(448,674),(462,668)],[(772,430),(790,440),(812,440)],[(776,470),(796,474),(816,468)],[(784,590),(800,596),(816,590)],[(776,624),(792,630),(812,622)]):s+=tratto(q['S'],Gp(P),R.uniform(3.2,4.6),.25,.6,'#1a0822',.78)
    ex,ey=G(*OCC['c'])
    for i in range(10):   # vene
        k=R.choice((-1,1));P=[(ex+k*R.uniform(28,33),ey+R.uniform(-5,7))]
        for j in range(3):P.append((P[-1][0]-k*R.uniform(3,5),P[-1][1]+R.uniform(-3,3)))
        s+=brush(P,R.uniform(1.4,2.2),.02,.9,'#5a0c1c',.8)
    s+=f'<path d="{path(cr(su)+[(x,y+9) for x,y in cr(su)[::-1]])}" fill="#0c0408" opacity=".62"/>'+brush([(x,y-1) for x,y in su],9,.15,.12)+brush(giu,5,.2,.2,'#1c0812')+f'<ellipse cx="{ex-3:.1f}" cy="{ey-4:.1f}" rx="4" ry="2.8" fill="#fffde8" opacity=".95"/>'
    for i,(o,a,b) in enumerate(((13,.05,.95),(23,.12,.88),(33,.22,.8))):   # grinze a cerchio
        c=cr(giu);d=cr(su);s+=brush([(ex+(x-ex)*(1+o/46),y+o*.72) for x,y in c[int(a*len(c)):int(b*len(c))][::6]],3.8-.5*i,.3,.4,'#14061a',.75)+brush([(ex+(x-ex)*(1+o/52),y-o*.78) for x,y in d[int(a*len(d)):int(b*len(d))][::6]],4.2-.5*i,.3,.4,'#14061a',.75)
    return s
# ═══ LA PROBOSCIDE: una fila di vertebre, con la pelle rimasta solo in punta
def proboscide():
    A=PRO;_h,_m,t,u=A.h();L=A.L;b=[0.]
    while b[-1]<L:b.append(b[-1]+A.w(min(1,b[-1]/L))*.40+7)
    b=np.array(b);n1,n2,n3=rm_(26,960),rm_(8,961),rm_(3,962);sl=t*L+n1*1.4+7*np.sin(t*L/53+1)*u-5*u*u;ix=np.clip(np.searchsorted(b,sl)-1,0,len(b)-2);f=np.clip((sl-b[ix])/(b[ix+1]-b[ix]),0,1);r_=np.random.default_rng(96);ra,rb,rc,rd=r_.uniform(0,1,len(b))[ix],r_.uniform(0,1,len(b))[ix],r_.uniform(-1,1,len(b))[ix],r_.uniform(.88,1.10,len(b))[ix]
    w=np.interp(t,np.linspace(0,1,80),[A.w(q) for q in np.linspace(0,1,80)]);au=np.abs(u);e=np.abs(2*f-1);gap=sm(.74,.92,e);sp=(.49+.15*sm(.2,.7,e)-.10*gap)*rd+.012*n2;fa=.50+.10*rc;al_=np.exp(-(np.abs(f-fa-.16*(au-.5))/np.maximum(.24-.10*au,.05))**2.6)*np.where(np.where(u>0,ra,rb)<.16,.62,1.-.24*np.where(u>0,ra,rb));pr=np.maximum(sp,al_)
    sk=sm(-.007,.007,t-.835+.007*n1+.007*n2+.010*np.sin(u*8+1));su=0*t;pr=np.maximum(pr,np.maximum(sk*1.,su*.93));m=np.clip((pr-au)*w/2+.5,0,1)*(_m>.02)
    co=np.sqrt(np.clip(1-(u/np.maximum(sp,.2))**2,0,1))*w*.34+4.5*np.exp(-((e-.62)/.13)**2)-13*gap;ali=w*.13*np.sqrt(np.clip(1-((f-fa-.16*(au-.5))/.26)**2,0,1))+5*sm(.62,.9,au);H=somma(np.where(au<sp,co,-40),np.where(al_>au-.05,ali,-40),6)+w*.15*np.exp(-((u/.15)**2+((f-.46)/.24)**2))
    tb=np.sqrt(np.clip(1-u*u,0,1))*w*.44;gr=np.exp(-(np.abs(np.sin(t*L/11*math.pi/2+u*u*1.3+n1*1.1))/.28)**2);H=H*(1-np.maximum(sk,su))+(tb+7-3.4*gr*np.sqrt(np.clip(1-u*u,0,1)))*sk*(1-su)+(tb*.8+4*np.sin(u*15+n1*2))*su
    fb=camp(TF,u*w/4.4,sl/26.);fo_=np.exp(-(((au-sp*.72)*w/2/4.2)**2+((f-.40)*9)**2))*(1-sk);H=H+(1-sk)*(fb*.9-9*fo_-2.2*np.exp(-((e-.42)/.05)**2)*sm(sp+.02,sp-.1,au))
    p=fondi(OSS,('#d2a866','#7a5432','#241219'),np.clip(.26+.30*n1+.2*n2+.25*sm(.5,1.,au),0,1));p=fondi(p,('#8a6240','#4a2a20','#180c10'),np.clip(sm(.5,1.7,-fb)*.5+fo_*1.1,0,1));p=fondi(p,NEC,np.clip(sm(.4,1.6,rm_(28,963))*.5,0,1));p=fondi(p,('#5a2c22','#260e12','#0c0408'),np.clip(gap*1.1+sm(1.3,2.,rm_(4,964))*.4,0,1));p=fondi(p,('#a8503c','#5a1a22','#1c0810'),np.clip(gap*sm(.42,.1,au)*sm(-.6,.6,n1)*.8,0,1))
    ps=fondi(MAL,MAS,np.clip(.4+.35*n1,0,1));ps=fondi(ps,NEC,np.clip(sm(-.2,1.1,rm_(20,965)+.3*n2)*.8,0,1));ps=fondi(ps,('#4c2e52','#200e2a','#0c0416'),gr*.75);ps=fondi(ps,CHI,sm(.93,1.,t)*.8);p=fondi(p,ps,sk);p=fondi(p,('#6a3430','#30121a','#0e0408'),np.clip(np.exp(-((t-.835+.007*n1+.007*n2+.010*np.sin(u*8+1)-.004)/.007)**2)*.95,0,1));mu=fondi(('#a8584a','#5e1e28','#1e0812'),('#6a2830','#30101a','#10060c'),np.clip(.5+.5*np.sin(u*15+n1*2),0,1));p=fondi(p,mu,su);p=fondi(p,('#5a3428','#22100f','#0a0406'),sm(.075,.0,t)*.80)
    s=pezzo(H+n2*.8+n3*.4,m*np.clip((t*L-3-3*np.cos(u*3.1))*.9,0,1),p,966,7,(12,16,11,.74),1.,q=2,fino=1.4,base=.37,forza=.76,bagno=.24,luc=20,viola=.16,cavo=.050);R=random.Random(97)
    for i in range(len(b)-1):   # l'orlo di ogni vertebra e due o tre tratti sul lato in ombra
        c=(b[i]+b[i+1])/2/L;q=(b[i+1]-b[i])/L
        if .03<c<.80:
            for g,k_ in((-.40,1),(.40,-1)):s+=brush([A.p(c+q*g+.0045*(1-(v_/.6)**2),v_) for v_ in(-.60,-.35,0,.35,.60)],3.4,.12,.12,'#1a0a10',.85)
            for v_ in(-1,1):s+=tratto(m,[A.p(c-q*.02,v_*.56),A.p(c+q*.02,v_*.74),A.p(c+q*.03,v_*.90)],2.4,.05,.8,'#2a1016',.7)
        if .10<c<.79:
            for d in(-.18,.05,.24):k=c+d*(b[i+1]-b[i])/L;s+=brush([A.p(k,-.50),A.p(k+.002,-.36),A.p(k,-R.uniform(.12,.25))],2.8,.05,.85,'#2a1016',.7)
    for i in range(12):k=.835+.14*i/11;v=R.choice((-1,1));s+=brush([A.p(k,v*.95),A.p(k+.006,v*.4),A.p(k+.004,v*R.uniform(-.3,.2))],3.2,.05,.75,'#170720',.75)
    return s+punta_p()
def punta_p():   # la punta vista di lato: il labbro umido, il buio dentro, e il dito di carne che si piega sopra
    x,y=PRO.p(1.);d=PRO.dir(.985);a=math.degrees(math.atan2(d[1],d[0]));X,Y=loc(x,y,a);n1=rm_(8,720);n2=rm_(4,721);f=lambda u,v:(x+d[0]*u-d[1]*v,y+d[1]*u+d[0]*v)
    q=np.hypot((X+2-Y*.10)/10.5,(Y-2)/21.5)+.05*n1;m=np.clip((1-q)*10+.5,0,1);bu=sm(.80,.58,q+.05*n2)*(1-.30*np.exp(-((Y-2)/2.6)**2));H=np.where(m>.3,5+4*np.exp(-((q-.86)/.12)**2)-12*sm(.8,.5,q),-60.)
    g=Riga([f(-16,17),f(-3,20),f(10,19.5),f(22,12),f(27,0),f(25,-8)],[18,21,20,16,11,5],.95);h,k,t,u=g.h();k=netta(k,1.9);h=h+2+1.6*np.sin(t*21+n1)*np.sqrt(np.clip(1-u*u,0,1));H=np.where(np.maximum(m,k)>.3,somma(H,np.where(k>.3,h-7*(1-sm(0,.3,t)),-1e3),6),-1e3);m=np.maximum(m,k)
    p=fondi(('#d8908c','#80364e','#240820'),CHI,np.clip(.3+.4*n1,0,1));p=fondi(p,('#1a0410','#0a0308','#040205'),np.clip(bu*1.2,0,1)*(1-k));p=fondi(p,fondi(MAL,MAS,np.clip(.45+.3*n1,0,1)),np.clip(k*sm(.95,.40,t+.14*n1)*sm(.05,.42,t),0,1));s=pezzo(H+n2*.5,m*sm(-15,-5,X+2*n1),p,723,3.4,None,sm(-6,1,X),q=2,fino=1.2,base=.35,forza=.72,bagno=.5,luc=24)
    for q_ in(.30,.42,.55,.68):s+=brush([g.p(q_,-.85),g.p(q_+.02,-.2),g.p(q_+.01,.4)],2.6,.05,.8,'#1e0a26',.7)
    return s
# ═══ LA ZAMPA: ossa del polso e dita, gia' oltre l'orlo
w_=lambda P,W:max(W)
def osso(P,W,seme,un=2.,omb=(5,9,6,.7),w=4.4):   # un osso con le teste grosse; oltre un, l'unghia
    A=Riga(P,W,.92);h,m,t,u=A.h();n1,n2=rm_(18,seme),rm_(5,seme+1);m=netta(m,1.8);k=sm(un-.03,un+.03,t+.03*u*u);fb=camp(TF,u*w_(P,W)/4.6+seme,t*A.L/30.);h=h+n2*.9+fb*.9+4*k-5*np.exp(-((t-un)/.035)**2);p=fondi(OSS,('#c89a5c','#6e4a30','#22121a'),np.clip(.35+.3*n1+.25*sm(.7,1,np.abs(2*t-1)),0,1));p=fondi(p,('#8a6240','#4a2a20','#180c10'),sm(.5,1.7,-fb)*.5);p=fondi(p,('#7a563e','#3a241e','#140b10'),np.clip(sm(.0,1.3,n1+.5*n2)*.7,0,1));p=fondi(p,('#8a7a62','#423432','#160e14'),k);p=fondi(p,('#1c0c10','#100608','#060204'),np.exp(-((t-un)/.03)**2)*.85)
    s=pezzo(h,m,p,seme+2,w,omb,q=2,fino=1.2,base=.38,forza=.74,bagno=.3,luc=22,viola=.18)
    for q in(np.linspace(.16,.84,3 if A.L<70 else 13)):s+=brush([A.p(q,-.9 if P[-1][0]<=P[0][0] else .9),A.p(q+.03,-.3 if P[-1][0]<=P[0][0] else .3),A.p(q+.04,.25*math.sin(q*40))],2.6,.05,.85,'#2a1016',.65)
    return s
def unghia_o(P,W,seme):   # corno scuro, a righe, scheggiato in punta
    A=Riga(P,W,.95);h,m,t,u=A.h();n1,n2=rm_(12,seme),rm_(4,seme+1);m=netta(m,1.8);fb=np.sin(u*13+n1*1.4);h=h+fb*.8+n2*.7-3*np.exp(-((t-.42-.05*u*u)/.05)**2);p=fondi(('#b8a47a','#5c4636','#1c1014'),('#6e5a48','#30201f','#0e080c'),np.clip(.35+.35*fb+.3*n1,0,1));p=fondi(p,('#e8d8a8','#94744c','#2c1a18'),sm(.62,1.,t)*.55);p=fondi(p,('#5a1c1e','#260a10','#0a0306'),sm(.16,.02,t)*.85);return pezzo(h,m,p,seme+2,4,(7,12,6,.75),q=2,fino=1.2,base=.38,forza=.76,bagno=.8,luc=30,viola=.18)
def zampa():
    s=osso([(556,560),(506,660),(468,752),(454,824)],[44,30,30,44],981)+osso([(540,540),(478,650),(440,752),(426,824)],[40,26,25,38],984)
    for i,(x,y) in enumerate(((408,834),(434,840),(462,840),(486,832))):s+=osso([(x-9,y),(x,y+1),(x+9,y)],[26,30,26],990+i*3,w=3.6)
    for i,(P,W,Q,V) in enumerate((([(402,842),(382,854),(364,872)],[22,17,25],[(362,878),(352,892),(350,910)],[23,20,6]),([(494,840),(510,850),(524,866)],[22,17,24],[(526,872),(533,886),(532,902)],[22,19,7]),([(420,848),(404,862),(398,884)],[23,18,26],[(396,890),(388,906),(391,926)],[24,21,5]),([(476,848),(484,866),(484,888)],[23,18,25],[(485,894),(489,908),(486,920)],[23,20,11]),([(446,850),(444,870),(438,896)],[24,19,27],[(437,902),(431,920),(436,942)],[25,22,5]))):s+=osso(P,W,1005+i*5,w=4)+unghia_o(Q,V,1035+i*5)
    return s
def resto(k):
    random.seed(1939+k);_n[0]=290000+k*20000
    if k==0:return proboscide()
    if k==1:return zampa()
    if k==2:return zanna_e([(540,716),(516,776),(452,812),(368,802),(296,750),(252,668),(256,586)],[72,76,74,65,52,34,5],951)+zanna_e([(690,694),(712,754),(774,792),(856,776),(922,716),(956,632),(944,552)],[70,74,72,63,50,33,5],961)
    if k==3:return terra_([(388,868),(391,846),(412,830),(444,818),(474,806),(506,790),(536,794),(572,788),(610,782),(650,786),(690,778),(724,768),(752,778),(778,792),(798,812),(812,836),(812,872),(740,900),(600,910),(460,900)])
    if k==4:return zolle([(690,788,40),(560,802,34),(748,796,44),(792,836,30),(520,842,21),(706,840,33),(574,850,27),(664,862,17),(758,862,25),(800,872,16),(544,878,13),(728,884,14),(778,892,11),(696,888,7),(566,892,9),(748,902,7),(552,912,6),(580,922,5),(770,914,5)],970)
    if k==5:return zolle([(474,206,15),(498,202,10),(450,222,9),(512,212,5),(466,224,4),(486,216,4),(612,202,12),(632,199,8),(596,210,4),(646,206,4)],976)
def _uno(j):return j[0](j[1])
def finale():
    with mp.get_context('fork').Pool(4) as P:a,b,pr,za,(tl,ml,td,md),so,zl,zt=P.map(_uno,[(lato,0),(lato,1)]+[(resto,k) for k in range(6)],1)
    random.seed(1977);_n[0]=450000;q=teschio(a,b);H,m,p=q['H'],q['m'],q['p'];Hs=sfoca(riempi(H,m,3),.55);C=orlo(luci(Hs,p,base=.355,forza=.83,cavo=.050,bagno=.20+.5*q['E'],luc=20,viola=.18,seme=991,scuro=.22*sm(700,800,YY)*q['mh']),m,1,1.4);al=np.clip(sfoca(m,1)*1.25-.12,0,1);oa,ob=a['o'],b['o']
    s=taglia(za,0,800)+tinta_(INK,contorno_k(m,10,62)*np.clip(riga(-6)-YY,0,1))+immagine(C,al*(YY<riga(2)))+china_o(a,811)+china_o(b,861)+china_t(q)+zt
    x,y=oa.T(34,206);s+=foro(x,y,4)+anello(x-1,y+22,21,5.4,845,rot=-4,sch=.74)+sonaglio(x,y+56,14,847)
    x,y=G(738,556);s+=verme([(x-4,y+6),(x+14,y+22),(x+34,y+30),(x+44,y+52),(x+30,y+72),(x+12,y+70)],[13,15,15,14,12,6],981)
    s+=so+zl+taglia(za,800,1200)
    for zs,zm,(x,y) in((tl,ml,G(520,790)),(td,md,G(682,790))):   # la zanna esce dal suo foro: l'orlo d'osso le torna davanti
        s+=sotto(zm,q['mh'],8,12,9,.7)+zs;n_=rm_(7,931);k=m*q['mh']*np.clip((y+3-24*((XX-x-(YY-y)*.10)/54)**2+2.6*n_-YY)*.8+.5,0,1)*(YY>y-130);s+=ombra(k,0,9,6,.85,np.clip(zm*(1-k),0,1))+tinta_(INK,contorno_k(k,5,67)*np.clip(sfoca(zm,2)*2,0,1)*(YY>y-40))+immagine(C,k*al)
    return s+pr
# ═══ IL RACCOLTO: una zanna, strappata dal suo foro
def radice(P,W,seme):   # dov'era attaccata: l'avorio e' cavo, e dentro c'e' ancora la polpa viva
    A=Riga(P,W,.96,16);x,y=P[0];d=A.dir(.02);X,Y=loc(x,y,math.degrees(math.atan2(d[1],d[0])));n1,n2,n3=rm_(26,seme),rm_(9,seme+1),rm_(4,seme+2);b=W[0]*.49;a=b*.50
    q=np.hypot(X/a,Y/b)+.030*n2+.018*n3;k=np.clip((1-q)*40+.5,0,1);f=np.hypot((X-5)/(a*.72),Y/(b*.74))+.05*n2;fb=np.sin(np.arctan2(Y/b,X/a)*26+n1);H=20*np.exp(-((q-.87)/.12)**2)-50*sm(1.05,.50,f)+n3*1.1+n2*1.5+fb*1.4*sm(.95,.8,f)
    p=fondi(AVO,AVV,np.clip(.30+.3*n1+.25*n2,0,1));p=fondi(p,('#e06a50','#7e1c2c','#260710'),sm(1.12,.96,f));p=fondi(p,('#f0a080','#a03a3a','#320a18'),np.clip(fb,0,1)*sm(1.,.85,f)*sm(.45,.7,f)*.7);p=fondi(p,('#5a1420','#22060f','#0a0206'),sm(.74,.34,f))
    return pezzo(H,k,p,seme+3,8,(6,12,9,.7),q=2,fino=1.4,base=.38,forza=.76,bagno=.9*sm(1.15,.9,f),luc=30,viola=.12)
def raccolto():   # le due zanne, incrociate come su uno stemma
    random.seed(1987);_n[0]=600000;A=[(742,966),(612,908),(436,800),(296,634),(236,436),(268,246)],[186,190,176,144,92,10];B=[(452,950),(580,902),(760,800),(906,640),(972,452),(950,214)],[190,194,178,146,92,10]
    sa,ma=zanna_e(*A,975,colta=1);sb,mb=zanna_e(*B,1075,colta=1);return sa+radice(*A,985)+sotto(mb,ma,14,20,14,.8)+sb+radice(*B,1085)+sangue([(420,1000),(414,1030),(417,1072)],[16,10,7],991,9)+sangue([(446,1034),(443,1054),(446,1078)],[14,9,6],993,7)+sangue([(764,1034),(768,1056),(765,1086)],[14,9,6],995,7.5)+zolle([(560,846,24),(538,858,12),(650,1000,22),(676,992,10),(620,846,7),(590,858,7)],997)
if __name__=='__main__':scrivi('fiore-orecchio',raccolto()) if sys.argv[1:]==['raccolto'] else scrivi('pianta-orecchio',finale())
