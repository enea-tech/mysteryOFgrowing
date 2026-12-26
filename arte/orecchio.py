# Orecchio d'Elefante, pianta della Tana. Tema: nomi veri di piante presi alla lettera. La pianta vera ha foglie grandi a cuore: qui sono due orecchie di carne, con le vene al posto delle nervature.
# In mezzo sale la proboscide, ai lati escono le zanne: l'elefante c'e' tutto, solo che la testa sta sotto terra. Tiene un cornetto acustico d'ottone e se lo e' infilato in un orecchio, fino in fondo, per sentire chi sta per bussare
import sys,multiprocessing as mp
from capelvenere import *
from capelvenere import _n
MAL=('#d6b6c0','#7c5676','#1f0e28');MAS=('#a08098','#4a3056','#140820');AVO=('#f8e4b4','#b48c54','#34181e');AVV=('#d8a860','#7a4a2a','#24101a');COR=('#ff9c84','#b03a4c','#340a28');LUM=('#ffcf98','#f07a50','#741a38');CHI=('#f0c4b4','#b87478','#421830');VEE=('#8a2a4c','#480e34','#1a0518')
STE=('#b4bf6c','#566a34','#141c18');OTN=('#ffe490','#a8701c','#2c120e');VRD=('#8cc8a8','#40786a','#142628');ORO=('#fff0a8','#dc9e2c','#5a2a0c')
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
def orecchio(o,gambo,strappi=(),fori=(),buco=1.):
    """torna altezza, sagoma, colori e il gambo: l'orecchio e il suo picciolo sono una pelle sola"""
    R=random.Random(o.seme);U,V,r,th=o.U,o.V,o.r,o.th;z=o.z;P=cr(o.L(SAG),True,10);P=[(x+R.uniform(-1.6,1.6),y+R.uniform(-1.6,1.6)) for x,y in P];m=masc(P)
    for S in strappi:m=m*(1-masc(cr(o.L(S),True,6)))
    for x,y,a,b in fori:q=np.hypot((U-x)/a,(V-y)/b)+.10*rm_(9,o.seme+31);m=m*np.clip((q-1)*a*z+.5,0,1)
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
    G=Riga(gambo[0],gambo[1],.86);h,kg,tg,ug=G.h();h=h+3.0*np.sin(tg*G.L/19+n1*1.2+ug*ug*1.6)*sm(1,.5,np.abs(ug))*.7+n2*1.2;H=np.where(np.maximum(m,kg)>.3,somma(np.where(m>.3,H,-60),np.where(kg>.3,h-10*sm(.6,1,tg),-1e3),26),H);m=np.maximum(m,netta(kg,1.8))*np.clip(riga(-3)-YY+.5,0,1);liv=np.clip(sm(.92,.52,tg+.05*n1+.03*n2)*(1-sm(.35,1.,np.abs(ug))*sm(.50,.70,tg)),0,1)*(kg>.3)
    q=np.hypot((U-9)/23,(V-2)/33);bu=np.clip(sm(1.18,.70,q),0,1)*buco;H=H-60*bu
    # colori
    p=fondi(COR,MAL,np.clip(sm(.85,.40,bor+.10*n2+.12*n1)*.8+.26*n1+.12*n2-.12,0,1));tra_=np.clip(lon*sm(.10,.8,bor)*(.25+.75*go)*(.75+.35*n1)*sm(300,60,V),0,1);p=fondi(p,LUM,tra_*.95)
    lob=o.g(34,176,62,70,4);p=fondi(p,CHI,lob*.55)
    b,i=squame(6.5,o.seme+3,1.3,.7,.05);sq=sm(.30,0,b);H=H-.8*sq;KR=kr*sm(.03,.2,tr)*sm(1.,.76,tr);us=ur*o.sx
    p=fondi(p,MAL,np.clip(KR*sm(1.05,.05,us+.30*n2+.25*n1)*1.1,0,1));p=fondi(p,MAS,np.clip(KR*(sm(-.45,-1.,us)*.5+.55*sm(.1,1.3,n1+.5*n2)),0,1));p=fondi(p,('#5a3660','#28102f','#0e0418'),np.clip(KR*g1*.55,0,1))
    dep=np.clip(sm(.85,.30,bor)*sm(.0,.9,n1+.35*n2+.35),0,1)*(r>120)*(1-lob);p=fondi(p,CHI,dep*.7);p=fondi(p,VEE,np.clip(ve*1.25,0,.96)*(1-.45*dep)*(1-kr));p=fondi(p,('#6c3c76','#38184a','#14081e'),efelidi(o,m,900,R)*np.clip(dep*1.4+.12,0,1)*.9)
    p=fondi(p,('#f0605c','#80142e','#22061a'),np.clip(o.g(34,2,80,100,3)*.92,0,1)*(1-kr*sm(.06,.2,tr)));p=fondi(p,('#4a0c20','#1c0410','#080208'),np.clip(bu*1.25,0,1))
    p=fondi(p,MAS,liv*.45*(1-sm(-1,1.,ug*o.sx+n1*.5))+0*liv);zeb=sm(.0,.45,np.sin(tg*G.L/7.5+n1*2.6+ug*1.3+n2*.9))*liv;p=fondi(p,STE,liv*np.clip(.92-.2*n1,0,1));p=fondi(p,('#5a3850','#2a1430','#100614'),zeb*.88)
    p=fondi(p,('#6a4a3a','#33201e','#120a10'),np.clip(sm(800,858,YY+n2*8)*.8,0,1));p=fondi(p,('#5a3050','#2c1230','#12061a'),sq*.20);return dict(H=H,m=m,p=p,bor=bor,kr=kr,o=o,G=G,ri=ri,an=an,VE=ve,bu=bu)
def pelle_o(q,seme,w=9,**k):b=dict(base=.36,forza=.72,bagno=.26,luc=20,viola=.18,cavo=.050);b.update(k);return pezzo(sfoca(riempi(q['H'],q['m'],3),.9),q['m'],q['p'],seme,w,None,q=3,fino=1.4,**b)
def china_o(q,seme):   # la china: pieghe che partono dalla conca, ombra sotto l'orlo, grinze sul gambo
    o=q['o'];R=random.Random(seme);s=''
    for i,a in enumerate(NER[2:-1]):   # la piega lungo la nervatura, dall'orlo verso il centro
        e=[rr for rr in range(120,470,6) if q['m'][min(N-1,max(0,int(o.pol(a,rr)[1]))),min(N-1,max(0,int(o.pol(a,rr)[0])))]>.6 and q['kr'][min(N-1,max(0,int(o.pol(a,rr)[1]))),min(N-1,max(0,int(o.pol(a,rr)[0])))]<.15]
        if not e:continue
        r1=e[-1];r0=max(e[0],r1-R.uniform(90,150));P=[o.pol(a+3.2,r1+(r0-r1)*k/5) for k in range(6)];s+=brush(P,R.uniform(4.4,6),.22,.75,'#3a0c26',.82)
        for dd,l in((-6.5,.55),(9,.42)):   # due tratti corti accanto, come fa la china
            P=[o.pol(a+dd*(1-.35*k/3),r1-8+(r0-r1)*l*k/3) for k in range(4)]
            if q['m'][min(N-1,int(P[0][1])),min(N-1,int(P[0][0]))]>.7:s+=brush(P,3.,.3,.7,'#4a1230',.62)
    ri=q['ri']
    for i in range(34):   # tratteggio sotto l'orlo arrotolato
        t=.20+.72*i/33+R.uniform(-.008,.008);v=-1 if o.sx<0 else 1;a=ri.p(t,v*1.0);b=ri.p(min(1,t+.012),v*(1.75+R.uniform(-.2,.55)));s+=brush([a,((a[0]+b[0])/2+1,(a[1]+b[1])/2),b],3.0,.02,.85,'#24081e',.70)
    for i in range(44):   # grinze sull'orlo: girano attorno al rotolo, partono da fuori
        t=.13+.82*i/43+R.uniform(-.008,.008);v=1 if o.sx<0 else -1;a=v*.97;b=v*R.uniform(-.35,.55);s+=brush([ri.p(t,a),ri.p(t+.006,(a+b)/2),ri.p(t+.003,b)],R.uniform(2.2,3.4),.04,.85,'#1e0a26',.72)
    G=q['G']
    for i in range(24):
        t=.06+.76*i/23+R.uniform(-.01,.01);v=R.choice((-1,1));a=v*.96;b=v*R.uniform(-.1,.5);s+=brush([G.p(t,a),G.p(t+.010,(a+b)/2),G.p(t+.006,b)],3.,.05,.8,'#1a0a1c',.75)
    return s
def peli(o,n,seme,cen=(9,2),r=30):   # setole che escono dal buco
    R=random.Random(seme);s=''
    for _ in range(n):
        a=R.uniform(-2.6,1.7);x,y=cen[0]+math.cos(a)*r*.62,cen[1]+math.sin(a)*r*.95;l=R.uniform(22,58);g=a*.45+R.uniform(-.5,.5);P=[o.T(x,y),o.T(x+math.cos(g)*l*.5,y+math.sin(g)*l*.5-3),o.T(x+math.cos(g+.35)*l,y+math.sin(g+.35)*l)];s+=brush(P,3.0,.1,.85,'#16060f',.9)+brush(P,1.3,.1,.85,R.choice(('#c89a94','#80506c','#4a2040')),.9)
    return s
# ═══ LA PROBOSCIDE
PRO=Riga([(600,900),(616,804),(612,706),(584,614),(560,532),(568,456),(606,402),(652,372),(692,338),(692,298),(658,274),(612,276),(574,300),(546,338)],[206,172,144,120,100,85,73,63,55,50,47,45,43,44],.86,16)
TG=.655   # dove passa da dietro a davanti
def proboscide():
    n1,n2,n3=rm_(40,710),rm_(10,711),rm_(3,712);H,m,t,u=PRO.h();s=t*PRO.L;m=netta(m,1.8)*np.clip(riga(-3)-YY+.5,0,1);c=np.clip(1-u*u,0,1);g_=1-.62*t
    gr=np.zeros((N,N),np.float32)
    sw=-26*(1-np.sqrt(c))*(1-t)+n1*6+n2*2.2;st=np.cumsum(1/(1-.60*np.linspace(0,1,400)))/400*PRO.L;st=np.interp(t,np.linspace(0,1,400),st)+sw   # anelli piu' fitti verso la punta
    for f,a,k in((25.,1.,0),(14.,.62,3)):v=np.abs(np.sin(st/f*math.pi+k+.9*n1));gr=np.maximum(gr,np.exp(-(v/(.20 if k==0 else .26))**2)*a*sm(-.9,.6,rm_(24,713+k)+.35+.5*(k==0)))
    ro=np.abs(np.sin(st/25*math.pi+.9*n1))**.6;H=np.where(m>.3,H+(ro*8.5-gr*4.4)*np.sqrt(c)*g_+n1*2+n2*1.3+n3*.6,-1e3);b,i=squame(7,714,1.5,.7,.05);sq=sm(.3,0,b);H=H-.9*sq*(m>.3)
    p=fondi(MAL,MAS,np.clip(.42+.30*n1+.35*sm(-.1,1,-u),0,1));p=fondi(p,('#54345c','#261032','#0e0418'),np.clip(gr*.84+sq*.18,0,1));p=fondi(p,CHI,np.clip(sm(.65,1.6,n1+.4*n2)*.55+sm(.90,1.,t)*.8,0,1));p=fondi(p,STE,np.clip(sm(.20,.03,t+n1*.03)*.70,0,1));p=fondi(p,('#5a3850','#2a1430','#100614'),sm(.20,.05,t)*sm(.0,.5,np.sin(s/7.5+n1*2.6+u))*.75);p=fondi(p,('#6a4a3a','#33201e','#120a10'),np.clip(sm(806,858,YY+n2*8)*.8,0,1))
    return H,m,p,t,u
def china_p(a0,a1,seme,n):   # le grinze della proboscide a china, mai intere: partono da un lato e muoiono a meta'
    R=random.Random(seme);s=''
    for i in range(n):
        t=a0+(a1-a0)*(i+R.uniform(-.3,.3))/n;v=R.choice((-1,1,1));a=v*.97;b=v*R.uniform(-.75,.35);k=.010*(1-t*.5);P=[PRO.p(t,a),PRO.p(t-k,a*.6+b*.4),PRO.p(t-k*1.2,a*.25+b*.75),PRO.p(t-k,b)];s+=brush(P,R.uniform(2.6,4.6),.03,.7,'#170720',.78)
        if i%4==0:   # una setola
            c=R.uniform(-.9,.9);x,y=PRO.p(t,c);dx,dy=PRO.dir(t);g=R.uniform(14,30);w=1 if c>0 else -1;s+=brush([(x,y),(x+w*-dy*g*.5+dx*4,y+w*dx*g*.5+dy*4),(x+w*-dy*g+dx*12,y+w*dx*g+dy*12)],2.2,.05,.9,'#140610',.9)
    return s
def punta_p():   # la punta vista di lato: il labbro umido, il buio dentro, e il dito di carne che si piega sopra
    x,y=PRO.p(1.);d=PRO.dir(.985);a=math.degrees(math.atan2(d[1],d[0]));X,Y=loc(x,y,a);n1=rm_(8,720);n2=rm_(4,721);f=lambda u,v:(x+d[0]*u-d[1]*v,y+d[1]*u+d[0]*v)
    q=np.hypot((X+2-Y*.10)/10.5,(Y-2)/21.5)+.05*n1;m=np.clip((1-q)*10+.5,0,1);bu=sm(.80,.58,q+.05*n2)*(1-.30*np.exp(-((Y-2)/2.6)**2));H=np.where(m>.3,5+4*np.exp(-((q-.86)/.12)**2)-12*sm(.8,.5,q),-60.)
    g=Riga([f(-16,17),f(-3,20),f(10,19.5),f(22,12),f(27,0),f(25,-8)],[18,21,20,16,11,5],.95);h,k,t,u=g.h();k=netta(k,1.9);h=h+2+1.6*np.sin(t*21+n1)*np.sqrt(np.clip(1-u*u,0,1));H=np.where(np.maximum(m,k)>.3,somma(H,np.where(k>.3,h-7*(1-sm(0,.3,t)),-1e3),6),-1e3);m=np.maximum(m,k)
    p=fondi(('#d8908c','#80364e','#240820'),CHI,np.clip(.3+.4*n1,0,1));p=fondi(p,('#1a0410','#0a0308','#040205'),np.clip(bu*1.2,0,1)*(1-k));p=fondi(p,fondi(MAL,MAS,np.clip(.45+.3*n1,0,1)),np.clip(k*sm(.95,.40,t+.14*n1)*sm(.05,.42,t),0,1));s=pezzo(H+n2*.5,m*sm(-15,-5,X+2*n1),p,723,3.4,None,sm(-6,1,X),q=2,fino=1.2,base=.35,forza=.72,bagno=.5,luc=24)
    for q_ in(.30,.42,.55,.68):s+=brush([g.p(q_,-.85),g.p(q_+.02,-.2),g.p(q_+.01,.4)],2.6,.05,.8,'#1e0a26',.7)
    return s
# ═══ IL CORNETTO ACUSTICO: ottone vecchio, la campana a petali
CAN=Riga([(784,500),(748,462),(706,408),(672,346),(644,284),(612,226),(576,176)],[30,33,40,47,62,122,244],.9,16);BO=(566,158,154,98,-15);PET=10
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
def mucchio(P,seme,v):   # la terra spinta su dalla zanna: le copre la base
    n_=rm_(6,seme+5);m=np.clip((sfoca(masc(cr(P,True,8)),3)+.10*n_*(1-0)-.5)*5+.5,0,1)*np.clip(riga(1)-YY+.5,0,1);X=(XX-603)*v;m=m*sm(22,58,X+5*n_);lin_=sm(66,96,X)   # verso il centro si perde nella terra che c'e' gia'
    b,i=squame(11,seme,1.,.74,.05,XX+rm_(9,seme+1)*3,YY+rm_(9,seme+2)*3);H=gonfia(m,13,300,3)+7*sm(0,.9,b)**.6+rm_(5,seme+3)*1.2+rm_(16,seme+6)*3
    p=fondi(('#a06c46','#4e3024','#160b0f'),('#6e4632','#2e1b1a','#0e060a'),np.clip(i*1.3-.1,0,1));p=fondi(p,('#e0c08a','#94683e','#321c18'),(i>.90)*sm(.1,.5,b)*.8);R=random.Random(seme);br=''
    for _ in range(5):x,y,z=603+v*R.uniform(116,152),R.uniform(842,864),R.uniform(1.4,3.6);br+=f'<ellipse cx="{x+1:.1f}" cy="{y+2:.1f}" rx="{z+.7:.1f}" ry="{z*.8+.6:.1f}" fill="#2a1614" opacity=".8"/><ellipse cx="{x:.1f}" cy="{y:.1f}" rx="{z:.1f}" ry="{z*.8:.1f}" fill="{R.choice(("#8a5c3e","#5e3a2a","#b08858"))}"/>'   # briciole sull'avorio
    return ombra(m,0,4,5,.7,1.*(YY<riga(1))*lin_)+br+pezzo(H,m,p,seme+4,3,None,1.*(YY<riga(-7))*lin_,q=2,fino=1.2,base=.36,forza=.62,bagno=.10,luc=16)
def zanne():
    a,ma=zanna_e([(548,880),(512,858),(474,846),(424,852),(378,834),(346,788),(332,726)],[46,47,46,43,36,25,5],901,0,486);b,mb_=zanna_e([(660,880),(696,858),(734,846),(784,850),(826,826),(852,782)],[46,47,46,42,36,28],911,1,722)
    return a+b+mucchio([(478,884),(481,862),(490,842),(503,828),(521,821),(541,824),(560,834),(574,848),(582,866),(584,890)],921,-1)+mucchio([(622,890),(626,866),(636,850),(650,838),(668,829),(690,823),(708,829),(720,842),(728,862),(731,884)],931,1),np.maximum(ma,mb_)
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
OS=dict(O=(418,470),sx=-1,z=.86,rot=-7,seme=800);OD=dict(O=(772,484),sx=1,z=.82,rot=-9,seme=850)
GS=([(520,900),(492,800),(452,712),(432,630),(440,560),(446,508)],[66,54,44,42,54,74]);GD=([(690,900),(716,806),(760,716),(782,636),(766,566),(750,520)],[66,54,44,42,52,70])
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
OS=dict(O=(414,462),sx=-1,z=.83,rot=-6,seme=800);OD=dict(O=(774,486),sx=1,z=.80,rot=-10,seme=850)
GS=([(520,900),(494,800),(456,712),(434,640),(436,570),(444,500)],[66,54,46,42,52,70]);GD=([(690,900),(716,806),(756,716),(778,640),(766,574),(750,522)],[66,54,46,42,50,66])
def lato(k):   # un orecchio con tutto quello che porta addosso
    random.seed(1919+k);_n[0]=230000+k*20000
    if k==0:
        o=Orecchio(**OS);a=orecchio(o,GS,strappi=([(420,120),(372,112),(338,120),(316,118),(344,132),(376,136),(420,150)],));s=pelle_o(a,801)+china_o(a,811)+peli(o,13,821)+punti(o,[(250,344),(226,296),(214,246),(190,206),(178,168)],8,831)+forbicina(o,[(6,8),(26,24),(46,44),(62,68),(70,92)],841)
        x,y=o.T(30,212);s+=foro(x,y,4)+anello(x-1,y+25,26,6.5,845,rot=-4,sch=.74)+sonaglio(x,y+68,18,847)+gioielli(o,((.50,15),(.565,14),(.63,13)),880,a['m']);return s,np.maximum(a['m'],np.clip((1.2-np.hypot(XX-x,YY-y-68)/18)*18,0,1)),None,None
    o=Orecchio(**OD);b=orecchio(o,GD,strappi=([(430,-70),(372,-58),(340,-62),(322,-56),(346,-46),(376,-40),(430,-34)],[(270,360),(244,316),(236,284),(228,300),(232,330),(246,372)]))
    s=pelle_o(b,851)+china_o(b,861)+peli(o,8,871)+tunnel(o,34,190,16,875)+gioielli(o,((.52,15),(.60,14)),890,b['m'])
    # il trago torna davanti alla canna: e' infilata davvero, e qualcosa si e' rotto
    q=b['m']*sm(1.05,.9,np.hypot((o.U+30)/32,(o.V-14)/44));return s,b['m'],q,ombra(q,0,3,4,.7,np.clip(CAN.h()[1]*(1-q),0,1))+immagine(luci(sfoca(riempi(b['H'],b['m'],3),.9),b['p'],base=.36,forza=.72,cavo=.05,bagno=.26,luc=20,viola=.18),q)
def centro(k):
    random.seed(1939+k);_n[0]=290000+k*20000
    if k==2:return campana()+bocca_c()
    if k==3:return (zolla_o(),)+zanne()
    H,m,p,t,u=proboscide();kp=dict(base=.36,forza=.74,bagno=.26,luc=18,viola=.20,cavo=.055,q=3,fino=1.4)
    if k==0:m=m*(t<TG+.02);return pezzo(np.where(m>.3,H,-1e3),m,p,751,9,None,1.*(t<TG+.012),**kp)+china_p(.075,TG-.01,752,40),m
    m=m*(t>=TG);return pezzo(np.where(m>.3,H,-1e3),m,p,753,8,None,1.*(t>TG+.012),**kp)+china_p(TG+.02,.97,754,20)+punta_p(),m
def _uno(j):return j[0](j[1])
def intera():
    with mp.get_context('fork').Pool(4) as P:(sa,ma,_,_),(sb,mb_,q,tr),(sp,mp_),(sd,md),sc,(zo,sz,mz)=P.map(_uno,[(lato,0),(lato,1),(centro,0),(centro,1),(centro,2),(centro,3)],1)
    M=ma;s=sa+sotto(mb_,M)+sb;M=np.maximum(M,mb_);s+=sotto(mp_,M,10,14,10,.72)+sp;M=np.maximum(M,mp_);X,Y=loc(*BO[:2],BO[4]);s+=sc;M=np.maximum(M,CAN.h()[1]*(Y>-6));M=np.maximum(M,np.clip((1.0-np.hypot(X/BO[2],Y/BO[3]))*60,0,1))
    s+=tr+sangue([(778,506),(781,524),(775,548),(777,574),(770,604),(772,640)],[13,9,6,5,4.5,4],895,5.4)+sangue([(790,504),(799,522),(801,545)],[8,4.5,3],897,3.6);s+=sotto(md,M,8,12,8,.75)+sd;return np.maximum(M,md),s,zo,sz,mz
def zolla_o():return terra_([(392,868),(398,850),(420,842),(452,838),(484,828),(520,826),(548,834),(566,826),(600,818),(640,822),(664,832),(692,826),(724,830),(752,840),(782,842),(800,850),(806,868),(740,900),(600,910),(460,900)])
def pianta():
    M,s,zo,sz,mz=intera();terra=np.clip(YY-riga(-8),0,1)*np.clip(riga(60)-YY,0,1)*sm(196,180,np.abs(XX-600));return tinta_(INK,contorno_k(M,12,61)*(1-terra))+s+zo+tinta_(INK,contorno_k(mz,11,63)*(1-sm(100,125,np.abs(XX-603))*0-sm(128,112,np.abs(XX-603))*1.))+sz
if __name__=='__main__':random.seed(1919);_n[0]=230000;scrivi('pianta-orecchio',pianta())
