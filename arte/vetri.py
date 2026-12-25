# La colata del Professor Resina: tre vetri graduati in voti, quello che ci resta dentro, il mestolo, il getto, e quello che lascia nella Tana (fiore in ambra, registro, laurea)
import sys
from resina import *
from resina import _n
Ye=.15   # quanto si vede da sopra: schiacciamento di ogni cerchio
CX_,YB,YR=600,1040,262   # asse, fondo interno, orlo
VET={'becher':[(262,300),(276,284),(300,280),(700,276),(960,273),(1199,270)],
 'beuta':[(262,166),(276,150),(300,146),(430,146),(470,152),(520,172),(960,312),(1016,324),(1199,324)],
 'pallone':[(262,152),(276,136),(300,132),(420,132),(456,140),(492,168),(540,222),(600,270),(680,306),(760,318),(840,308),(910,280),(960,248),(1006,212),(1040,192),(1064,184),(1199,184)]}   # (altezza, mezza larghezza di fuori)
SP=17   # spessore del vetro
def Rf(v,y):P=np.array(VET[v],np.float32);return sfoca1(np.interp(np.arange(0,1200),P[:,0],P[:,1]),7)[np.clip(np.round(y),0,1199).astype(int)] if v not in _c else _c[v][np.clip(np.round(y),0,1199).astype(int)]
_c={}
def sfoca1(a,s):k=np.exp(-.5*(np.arange(-3*s,3*s+1)/s)**2);return np.convolve(np.pad(a,3*s,mode='edge'),k/k.sum(),'valid')
for v in VET:
    a=np.interp(np.arange(0,1200),*zip(*VET[v]));b=sfoca1(a,16 if v=='pallone' else 8);y=np.arange(1200);rc={'becher':74,'beuta':52,'pallone':0}[v];q=np.clip((y-(1066-rc))/max(rc,1),0,1);b=b-(rc*(1-np.sqrt(1-q*q))*.92 if rc else 0);_c[v]=np.where(y<290,a,b)
def yl(h):return YB-h*(YB-YR)   # livello 0..1 -> altezza sul foglio
def Ri(v,y):return float(Rf(v,np.array(y)))-SP*(1 if y>300 else 1.0)
def sagoma(v,dentro=0,alto=None,sotto=None):   # profilo chiuso: spalle dal vetro, fondo e bocca con la curva del cerchio
    y0=YR if alto is None else alto;y1=(YB if dentro else 1062) if sotto is None else sotto;Y=np.linspace(y0,y1,90);r=np.array([float(Rf(v,np.array(y)))-(SP if dentro else 0) for y in Y])
    if dentro:q=np.clip((Y-(YB-54))/54,0,1);r=r-30*(1-np.sqrt(np.clip(1-(q*.96)**2,0,1)))
    L=[(CX_-a,y) for a,y in zip(r,Y)];D=[(CX_+a,y) for a,y in zip(r[::-1],Y[::-1])];g=np.linspace(math.pi,0,30)[1:-1];F=[(CX_+r[-1]*math.cos(t),y1+r[-1]*Ye*math.sin(t)) for t in g];S=[(CX_+r[0]*math.cos(t),y0-r[0]*Ye*math.sin(t)) for t in np.linspace(0,math.pi,40)[1:-1]];return L+F+D+S
def ell(y,r,e=Ye):return ((XX-CX_)/r)**2+((YY-y)/(r*e))**2
def tinta2(c,k):return immagine(np.zeros((N,N,3),np.float32)+esa(c),np.clip(k,0,1))
RY=lambda v:Rf(v,YY)
# ═══ QUELLO CHE C'E' DENTRO
def chiave():   # ferro vecchio e ottone: anello, collo tornito, canna, mappa con tre denti. Un corpo solo
    H=np.full((N,N),-1e3,np.float32);M=np.zeros((N,N),np.float32)
    def z(P_,w,su=0,k=6,sch=.8):
        nonlocal H,M
        h,t_,T,u=tubo_h(P_,w if callable(w) else (lambda t:w),sch);H=np.where(t_>0,somma(np.where(H<-9,-20,H),h+su,k),H);M=np.maximum(M,t_)
    z([(600,700),(600,860),(600,1030)],34);z([(600,1026),(600,1040)],30)
    o=[(600+84*math.cos(a),574+72*math.sin(a)) for a in np.linspace(0,6.283,34)];z(o,lambda t:32+5*math.sin(t*12.566)**2,2);z([(600,498),(600,506)],40,3)
    for y,w,h in((668,62,22),(694,78,16),(716,58,18)):z([(600-w/2+9,y),(600+w/2-9,y)],h,8,4,1.0)
    z([(600,650),(600,670)],40,2)
    d=masc([(612,930),(700,926),(702,952),(676,953),(676,966),(704,966),(705,990),(680,991),(680,1003),(702,1003),(700,1026),(612,1024)]);g=np.minimum(sfoca(d,4)*2,1)*15;H=np.where(d>.02,somma(np.where(H<-9,-20,H),g-2,6),H);M=np.maximum(M,d)
    H=riempi(np.where(M>.02,np.maximum(H,0),0)+rm_(9,31)*.8+rm_(3,32)*.35,M);ru=np.clip(.55*rm_(16,33)+.5*rm_(5,34)-.35,0,1);p=fondi(('#ffe6a0','#a87630','#2c1518'),('#b8683a','#5a2a20','#1c0c14'),ru)
    return tinta_('#0c0514',(sfoca(M,3)-.12)*5)+immagine(luci(leviga(H,.6),p,base=.38,forza=.66,cavo=.05,bagno=.8,luc=36,seme=35),M,1)
def cosa(v,scuro=0):
    if v=='becher':
        Q=[(560,1046),(590,900),(604,740),(640,580),(690,462)];s='';c=('#5a2c0c','#8a4a14','#ffd070') if scuro else ('#2f3a1a','#71803a','#dbe08a')
        s+=f'<g transform="translate(7 9)" opacity=".5" filter="url(#b1)">'+felce(Q,15,150,random.Random(5),'#0c0514',.9)+'</g>'+f'<g transform="translate(2 3)">'+felce(Q,15,150,random.Random(5),c[0],1)+'</g>'+felce(Q,15,150,random.Random(5),c[1],1)+f'<g transform="translate(-2.5 -3)" opacity=".55">'+felce(Q,15,146,random.Random(5),c[2],.7)+'</g>';return s
    if v=='beuta':return f'<g transform="rotate(9 600 1030) translate(-22 22)">{chiave()}</g>'
    return f'<g transform="translate(584 946) rotate(0) scale(1.52) translate(-598 -1050)">{punteruolo()}</g>'
# ═══ I VETRI
def retro(v):
    m=masc(sagoma(v));u=np.abs(XX-CX_)/np.maximum(RY(v),1);uy=(XX-CX_)/np.maximum(RY(v),1);mi=masc(sagoma(v,1));s=ombra(np.clip(1-np.sqrt(ell(1066,float(Rf(v,np.array(1040)))*1.16,.15)),0,1)**.5*1.,14,4,12,.75)+contorno(m,8,int(CX_)+len(v))
    a=(.30+.34*sm(.55,1,u)+.10*np.clip(rm_(60,21),0,1))*m;C=np.stack([esa('#28383f')[i]*(1-sm(-.9,.2,uy)*.5)+esa('#7fa79c')[i]*sm(-.9,.2,uy)*.5 for i in range(3)],-1);s+=immagine(C,a)
    # parete di dietro: un riflesso lungo e il fondo spesso
    s+=tinta2('#cfeadd',.26*np.exp(-((uy-.50)/.10)**2)*mi*sm(300,420,YY)*(1-sm(900,1000,YY)))+tinta2('#cfeadd',.12*np.exp(-((uy+.30)/.05)**2)*mi*sm(320,420,YY)*(1-sm(700,860,YY)))
    d=np.sqrt(ell(YB-6,Ri(v,YB-20)*.90));s+=tinta2('#0f1a20',.42*np.clip((1-d)*3,0,1)*m)+tinta2('#d8f2e4',.42*np.exp(-((d-1)/.035)**2)*mi*(YY<YB-2))
    r=float(Rf(v,np.array(YR)));d1=np.sqrt(ell(YR,r));d2=np.sqrt(ell(YR,r-SP*1.35));an=np.clip((1-d1)*r*Ye*.9,0,1)*np.clip((d2-1)*r*Ye*.9,0,1);s+=tinta2('#0f1a20',.55*np.clip((1-d2)*8,0,1)*(1-.0))+immagine(np.zeros((N,N,3),np.float32)+esa('#a9cbbf'),an*(YY<YR+3)*.9)+tinta2('#f4fff6',.7*np.exp(-((d1-.965)/.012)**2)*(YY<YR)*np.clip(.5-.8*(XX-CX_)/r,0,1))
    return s+ombra_dentro(v)+cosa(v)
def ombra_dentro(v):return tinta2('#080410',.55*np.clip(1-np.sqrt(ell(YB-14,Ri(v,YB-20)*.62,.13)),0,1))
def pieno(v):   # la massa: lampada d'ambra, scura agli orli, accesa dal lato opposto alla luce. Quello che c'e' dentro si vede ancora
    m=masc(sagoma(v,1,YR-34));R_=np.maximum(RY(v)-SP,1);u=(XX-CX_)/R_;H=np.sqrt(np.clip(1-u*u,0,1))*62*np.clip(1-((YY-(YB-60))/110).clip(0,1)**2*.75,0,1);H=H+rm_(70,51)*3.2+rm_(26,52)*.5
    H=riempi(H,m);nu=np.clip(.5+.5*np.sin(YY*.012+u*1.4+rm_(80,54)*1.5),0,1);t=np.clip(.12+.34*nu+.55*np.abs(u)**3+.35*sm(620,1040,YY),0,1);p=fondi(('#ffe694','#ea9420','#6a2616'),('#f08c24','#96400f','#2c0c16'),t);C,sp=ambra(H,p,luce=.45,brace=.95,seme=55,viola=.22);gl=qq(CX_+Ri(v,860)*.38,870,Ri(v,860)*.55,150);C=C+(1-C)*(gl*.42)[...,None]*esa('#ffc248')
    o=np.clip((np.abs(u)-.90)/.10,0,1)[...,None]*.6;C=C*(1-o)+esa('#3a100e')*o;s=immagine(C,m)
    s+=clip(sagoma(v,1,YR-34),f'<g opacity=".88">{cosa(v,1)}</g>')+tinta2('#e08a1c',.30*m*(1-.5*gl))+tinta2('#ffd070',.25*gl*m)
    R=random.Random(len(v)*7);B=[]
    for _ in range(26):y=R.uniform(330,1000);r=Ri(v,y);B.append((CX_+R.uniform(-.8,.8)*r,y,R.choice((5,6,7,8,10,13,16))))
    return s+''.join(bolla(round(x),round(y),r,.85) for x,y,r in B)
CIF={'6':[[(18,2),(6,12),(1,28),(4,42),(15,47),(26,40),(25,29),(14,25),(4,32)]],'8':[[(14,24),(4,14),(8,3),(18,2),(24,11),(14,24),(3,34),(6,45),(17,47),(26,38),(14,24)]],'1':[[(2,10),(12,2),(12,46)]],'0':[[(14,2),(4,10),(1,26),(6,42),(16,47),(25,38),(27,22),(22,7),(14,2)]]}
def cifra(t,x,y,z=1.6):   # numeri a mano, vernice color crema con l'ombra dell'inchiostro
    s=''
    for c in t:
        for P_ in CIF[c]:
            q=[(x+a*z,y+b*z) for a,b in P_];s+=brush([(a+1.5,b+2.5) for a,b in q],15,.02,.05,'#1a0c14',.85,j=.02,mn=.8)
        for P_ in CIF[c]:s+=brush([(x+a*z,y+b*z) for a,b in P_],7.5,.02,.08,'#fff1c4',1,j=.05,mn=.7)
        x+=(20 if c=='1' else 34)*z
    return s
TAC=((.66,'6'),(.86,'8'),(.985,'10'))
def fronte(v):   # davanti a tutto: spessore dei fianchi, riflessi, orlo, tacche coi voti
    m=masc(sagoma(v));uy=(XX-CX_)/np.maximum(RY(v),1);u=np.abs(uy);r_=RY(v);w=np.clip((np.abs(XX-CX_)-(r_-SP))/3,0,1)*m*sm(YR+18,YR+40,YY);k=np.clip((np.abs(XX-CX_)-(r_-SP))/SP,0,1);C=np.stack([esa('#e2f6ea')[i]*(1-k)+esa('#3c5a60')[i]*k for i in range(3)],-1);C=C*(1-.35*(uy>0))[...,None]
    s=immagine(C,w*.80)
    fo=m*sm(YB-8,YB+6,YY-Ri(v,YB-20)*Ye*np.sqrt(np.clip(1-u*u,0,1))*.8);s+=immagine(np.zeros((N,N,3),np.float32)+esa('#8fb8ac'),fo*.62)+tinta2('#f4fff6',fo*np.exp(-((uy+.35)/.22)**2)*.6)
    # finestra riflessa: due vetri e la traversa
    g=lambda a,b,y0,y1,op:sm(a-.012,a+.012,uy)*(1-sm(b-.012,b+.012,uy))*sm(y0-6,y0+6,YY+uy*30)*(1-sm(y1-6,y1+6,YY+uy*30))*op
    y0=560 if v!='becher' else 350;fi=(g(-.80,-.60,y0,y0+150,.50)+g(-.80,-.60,y0+168,y0+330,.38)+g(-.55,-.49,y0+10,y0+290,.20))*np.clip(.85+.2*rm_(20,61),.5,1);s+=tinta2('#fbfff4',fi*m)+tinta2('#ffffff',np.exp(-((uy-.83)/.022)**2)*sm(330,460,YY)*(1-sm(880,1000,YY))*.38*m)
    if v!='becher':s+=tinta2('#fbfff4',np.exp(-((uy+.62)/.10)**2)*sm(300,320,YY)*(1-sm(410,470,YY))*.55*m)
    # orlo: un anello tondo, la meta' davanti
    r=float(Rf(v,np.array(YR)));g_=np.linspace(math.pi*1.0,0,40);O=[(CX_+(r-9)*math.cos(t),YR+(r-9)*Ye*math.sin(t)) for t in g_];H,mo,T,q=tubo_h(O,lambda t:19-3*abs(t-.5),.9,4);s+=tinta2('#0c0814',(sfoca(mo,3)-.14)*4*(YY>YR-2))+immagine(luci(riempi(np.where(mo>0,H,0),mo,3),('#f2fff6','#7ea398','#1e3038'),base=.46,forza=.6,bagno=1.,luc=22,seme=62),mo*.96)
    for h,t in TAC:
        y=yl(h);R_=Ri(v,y);P_=[(CX_+R_*a,y+R_*Ye*math.sqrt(1-a*a)) for a in np.linspace(-.44 if v=='becher' or h<.7 else -.74,.10,9)];lar=8
        if h<.9:
            s+=brush([(a+1,b+3) for a,b in P_],lar+8,.05,.1,'#1a0c14',.8,j=.03,mn=.7)+brush(P_,lar,.05,.1,'#fff1c4',1,j=.05,mn=.7)
            zc=1.25;s+=cifra(t,max(P_[-1][0]+10,CX_+28),P_[-1][1]-24*zc,zc)
        else:   # il dieci sta sull'orlo: piccolo, con una freccia che sale, a sinistra del filo che cade
            zc=1.0;x=CX_-78;yy=y+R_*Ye+14;s+=cifra(t,x-30,yy,zc)
            for q in([(x+33,yy+44),(x+33,yy+4)],[(x+22,yy+16),(x+33,yy+2),(x+44,yy+16)]):s+=brush([(a+1,b+3) for a,b in q],13,.05,.1,'#1a0c14',.8,j=.03,mn=.7)+brush(q,6.5,.05,.1,'#fff1c4',1,j=.05,mn=.7)
    return s
def colato(v):   # troppo: scavalca l'orlo, scende seguendo il vetro e fa la pozza
    r=float(Rf(v,np.array(YR)));b=float(Rf(v,np.array(1020)));g_=np.linspace(math.pi*.985,math.pi*.015,26);O=[(CX_+(r-3)*math.cos(t),YR+(r-3)*Ye*math.sin(t)+3) for t in g_];s_,d,t_,z=lin(O,2000,6);D=d-15-4*np.sin(t_*17+len(v))
    giu=lambda a,y1:[(CX_+a*(float(Rf(v,np.array(min(y,1050.))))+3),y) for y in np.linspace(YR+r*Ye*math.sqrt(1-a*a)+4,y1,12)]
    C={'becher':((-.90,812,26,11,9),(-.52,520,30,12,8),(-.12,1088,42,20,6),(.36,640,34,14,11),(.58,430,22,9,6),(.88,1066,30,15,4)),'beuta':((-.92,900,18,11,8),(-.45,560,16,10,8),(-.02,1088,26,18,8),(.62,700,18,11,10),(.93,1062,18,13,5)),'pallone':((-.93,760,18,11,8),(-.40,470,16,9,7),(.05,1088,26,17,8),(.52,640,18,11,9),(.95,900,18,12,8))}[v]
    for a,y1,r0,r1,g in C:D=fuso(D,colata(giu(a,y1),r0,r1,g,3),16)
    an=np.arctan2(YY-1092,(XX-CX_)*.18);w=1+.10*np.sin(an*3+1)+.06*np.sin(an*5+len(v));po=(np.sqrt(((XX-CX_-10)/(b*1.26))**2+((YY-1092)/54)**2)/w-1)*50;D=fuso(D,po,30);H,m=velo(D,20,110,171);return vernice(H,m,171,D,.90,bolle=((CX_-150,1100,6),(CX_+90,1106,7),(CX_+180,1092,4),(CX_-40,1112,4)))
# ═══ LA RESINA CHE SCENDE
def pelo():   # la superficie: uno specchio denso, con l'orlo che si arrampica sul vetro
    d=np.sqrt(((XX-600)/560)**2+((YY-600)/(560*Ye))**2);m=np.clip((1-d)*560*Ye*.7,0,1);H=np.where(d<1,d**8*16,0)+np.cos(d*26)*1.2*(1-d).clip(0,1)+rm_(40,71)*1.6;C=luci(H,fondi(('#fff0b0','#f0a434','#8a3c14'),('#ffd468','#d07c1c','#5a2214'),np.clip(.4+.4*rm_(60,72)+.5*(YY-600)/84,0,1)),base=.55,forza=.42,cavo=.02,seme=73)
    o=sm(.93,1,d)[...,None]*.75;C=C*(1-o)+esa('#5a1e10')*o;k=np.exp(-((d-.90)/.035)**2)*np.clip(.5+.8*(YY-600)/84,0,1)*.65+qq(390,575,170,16)*.75+qq(770,632,110,7)*.35;C=C+(1-C)*np.clip(k,0,1)[...,None]*esa('#fffbe6');return immagine(C,m)
def riccio():   # dove il getto tocca: la resina si piega su se stessa prima di sciogliersi
    H=np.full((N,N),-1e3,np.float32);M=np.zeros((N,N),np.float32);b=np.clip((1-np.sqrt(((XX-600)/215)**2+((YY-676)/58)**2))*60,0,1);H=np.where(b>.02,gonfia(b,24,300),H);M=np.maximum(M,b)
    for x,y,w,g in((604,684,300,34),(592,662,236,33),(606,641,172,32),(596,621,112,31)):h,t_,T,u=tubo_h([(x+w/2*math.cos(a),y+w*.11*math.sin(a)) for a in np.linspace(math.pi*1.06,-.06*math.pi,12)],lambda t:g*(.55+.45*math.sin(math.pi*t)),1.);H=np.where(t_>0,np.maximum(H,h+(700-y)*.30+6),H);M=np.maximum(M,t_)
    H=riempi(np.where(M>.02,np.maximum(H,0),0),M,3);C,sp=ambra(H,('#ffe48e','#dc861c','#6a2412'),luce=.46,brace=.8,seme=75);return tinta_('#7a2e10',(sfoca(M,6)-.2)*1.4)+immagine(C,M)+lucido(sp,M)
def getto():   # un filo grosso, vivo: mai due volte la stessa larghezza
    P_=[(600,-20),(600,300),(601,700),(600,1220)];h,t_,T,u=tubo_h(P_,lambda t:104+7*math.sin(t*9)+4*math.sin(t*23+1),.85);H=riempi(np.where(t_>0,h,0)+rm_(18,81)*1.2,t_);C,sp=ambra(H,('#ffe08a','#dc8620','#6a2614'),luce=.46,brace=.95,seme=82,viola=.25);return contorno(t_,9,83)+immagine(C,t_,1)+tinta_('#fff4cc',np.exp(-((u+.42)/.13)**2)*t_*.55)+lucido(sp,t_)
# ═══ IL MESTOLO: rame battuto, becco a destra, manico che esce di scena
def mestolo():
    RA=('#ffb486','#a8502e','#2c1020');OX,OY,RX=806,372,214
    man=[(-40,300),(180,318),(400,340),(600,358)];hm,mm,T,u=tubo_h(man,lambda t:60-10*t+8*math.sin(t*7),.9);v=np.clip(.5+.5*np.sin(u*9+rm_(30,91)*1.6+XX*.01),0,1);leg=luci(riempi(np.where(mm>0,hm,0)+rm_(4,92)*.6,mm),fondi(('#c98a5a','#6a3a28','#1e0e18'),('#a8683e','#4a2620','#160a14'),v),base=.42,forza=.62,cavo=.04,bagno=.35,luc=30,seme=93)
    s=ombra(mm,8,16,10,.6)+contorno(mm,9,94)+immagine(leg,mm,1)
    # corpo: ciotola con becco, una sagoma sola
    B=[(OX-RX-6,OY),(OX-RX+4,OY+60),(OX-RX+44,OY+150),(OX-RX+118,OY+214),(OX,OY+236),(OX+100,OY+212),(OX+166,OY+146),(OX+200,OY+70),(OX+236,OY+22),(OX+292,OY-8),(OX+286,OY-26),(OX+210,OY-26),(OX+120,OY-34),(OX,OY-38),(OX-120,OY-34),(OX-RX,OY-18)]
    m=masc(cr(B,True));H=gonfia(m,92,900);q,_i=squame(46,95,1,1,.5);H=H-sfoca(np.clip(q,0,1),5)*4.2+rm_(30,96)*1.2+rm_(5,96)*.18
    pat=np.clip(.6*rm_(34,97)+.4*rm_(10,98)-.42,0,1);H=riempi(H,m);s+=ombra(m,10,18,12,.62)+contorno(m,9,99)+immagine(luci(H,fondi(RA,('#a6d0b0','#46705e','#16262c'),pat*.8),base=.40,forza=.64,cavo=.03,bagno=.85,luc=24,verde=.25,seme=100),m,1)
    # attacco: collare di ferro ribattuto sul manico
    for P_,w in(([(560,322),(556,356),(562,392)],30),([(592,322),(588,358),(594,396)],54)):h,t_,T,u=tubo_h(P_,lambda t:w,.7);s+=ombra(t_,5,8,4,.55)+contorno(t_,7,101)+immagine(luci(riempi(np.where(t_>0,h,0)+rm_(5,102)*.7,t_),('#b9b2c4','#4c4658','#120c18'),base=.42,forza=.62,bagno=.5,luc=30,seme=103),t_,1)
    for x,y in((590,342),(592,376)):e=np.clip(1-np.hypot(XX-x,YY-y)/9,0,1);s+=tinta_('#0c0814',.8*np.clip(1-np.hypot(XX-x-2,YY-y-3)/13,0,1)*2)+immagine(luci(e**.5*9,('#e8e2f0','#8a8296','#2a2030'),base=.5,forza=.6,bagno=.8,luc=20,seme=104),np.clip(e*8,0,1))
    # bocca: labbro tondo, dentro buio e resina che arriva al becco
    I=[(OX-RX+16,OY-8),(OX-110,OY-26),(OX,OY-30),(OX+110,OY-26),(OX+206,OY-18),(OX+276,OY-18),(OX+222,OY+6),(OX+130,OY+20),(OX,OY+27),(OX-120,OY+20)];mi=masc(cr(I,True));s+=tinta2('#1c0a10',mi);L=[(OX-RX+30,OY-2),(OX-100,OY-16),(OX,OY-19),(OX+110,OY-16),(OX+206,OY-14),(OX+270,OY-17),(OX+214,OY+3),(OX+126,OY+15),(OX,OY+21),(OX-110,OY+15)];ml=masc(cr(L,True));C,sp=ambra(riempi(gonfia(ml,10,300)+rm_(20,104)*1.2,ml),('#fff0b0','#f0a434','#8a3c14'),luce=.52,seme=105,viola=.1);s+=immagine(C,ml)+tinta2('#fffbe6',.7*qq(OX-60,OY-6,70,5)*ml)
    O=cr(I,True);h,t_,T,u=tubo_h(O+O[:1],lambda t:18,.9,2);s+=immagine(luci(riempi(np.where(t_>0,h,0)+rm_(9,109)*.5,t_,3),('#ffc08e','#b05a30','#38161e'),base=.42,forza=.74,bagno=1.,luc=20,seme=106),t_)+tinta_('#1c0a10',(sfoca(t_,2.5)-.3)*.9*(1-t_)*mi)
    # colature vecchie sul fianco e sotto il becco
    D=dist_(cr([(OX+250,OY-16),(OX+296,OY-20),(OX+294,OY+2),(OX+240,OY+26),(OX+206,OY+48),(OX+188,OY+40),(OX+214,OY+12)],True,5))
    for P_,a,b,g in(([(OX+216,OY+30),(OX+196,OY+90),(OX+176,OY+150)],18,9,6),([(OX+262,OY+4),(OX+258,OY+34),(OX+257,OY+52)],14,7,5)):D=fuso(D,colata(P_,a,b,g),14)
    H,m=velo(D,14,70,107);s+=vernice(H,m,107,D,.92)
    D=dist_(cr([(OX-150,OY+16),(OX-90,OY+22),(OX-30,OY+26),(OX-36,OY+44),(OX-80,OY+48),(OX-140,OY+40)],True,5))
    for P_,a,b,g in(([(OX-120,OY+34),(OX-116,OY+90),(OX-104,OY+136)],20,9,7),([(OX-64,OY+38),(OX-62,OY+70),(OX-60,OY+92)],16,7,5)):D=fuso(D,colata(P_,a,b,g),14)
    H,m=velo(D,14,70,108);return s+vernice(H,m,108,D,.92,bolle=((OX-100,OY+136,5),))
# ═══ QUELLO CHE LASCIA
SAS=[(236,640),(230,470),(300,330),(430,236),(600,214),(770,232),(902,322),(972,470),(976,640),(930,800),(820,916),(660,968),(500,960),(352,900),(268,790)]
def sasso(su=0):   # goccia levigata: sotto la massa, sopra lucido e bolle. In mezzo va il fiore
    m=masc(cr(SAS,True));H=gonfia(m,190)
    for x,y,rx,ry,h,r in((330,800,120,60,-12,30),(880,360,90,60,-10,-30),(620,930,160,40,-8,0)):bozza(H,x,y,rx,ry,h,r,3)
    H=riempi(H+rm_(60,111)*3,m);p=fondi(('#ffeb9c','#e8a02a','#7a3010'),('#ffbd4c','#b05e18','#401612'),np.clip(.35*rm_(60,112)+.3+.6*(1-sm(0,120,sfoca(m,40)*200-90)),0,1));C,sp=ambra(H,p,luce=.46,brace=.9,seme=113,viola=.3)
    if not su:gl=qq(720,730,200,170);C=C+(1-C)*(gl*.45)[...,None]*esa('#ffd05a');return ombra(m,12,22,14,.7)+contorno(m,16,114)+immagine(C,m,1)
    ri=np.clip(1-np.abs((XX-600)*.80+(YY-600)*.6+268)/26,0,1)*qq(420,420,210,190,3)*.55+np.clip(1-np.abs((XX-600)*.80+(YY-600)*.6+212)/9,0,1)*qq(440,440,190,170,3)*.35
    return tinta_('#f0981e',(.20+.10*np.clip(rm_(50,115),0,1)+.30*sm(.55,1,1-sfoca(m,60)))*m)+''.join(bolla(*b) for b in((360,560,20),(392,612,11),(338,632,8),(830,420,17),(856,470,9),(800,840,18),(752,872,10),(480,860,12),(860,640,12),(540,300,12)))+lucido(np.clip(sp+ri,0,1),m)
def registro():   # il registro di classe, steso di piatto: tela granata, taglio delle pagine, segnalibro, una colata che lo tiene fermo
    s='';C1=('#b05a62','#5e2436','#1a0a18')
    so=masc([(120,640),(1080,628),(1092,700),(1086,716),(116,726),(110,712)]);s+=ombra(so,12,20,14,.75)+contorno(so,10,121)+immagine(luci(riempi(gonfia(so,20,300)+rm_(3,122)*.5,so),C1,base=.38,forza=.6,seme=123),so,1)
    pg=masc([(150,520),(1056,512),(1060,642),(150,652)]);H=np.minimum(sfoca(pg,4)*2-1,1)*6+np.sin(YY*.62+rm_(40,124)*1.2)*1.6+rm_(5,125)*.5;s+=contorno(pg,7,126)+immagine(luci(riempi(H,pg),fondi(('#f8e8c0','#c49a68','#4a2c34'),('#d8b080','#8a5c40','#2e1a28'),np.clip(rm_(26,127)*.5,0,1)),base=.50,forza=.5,cavo=.05,seme=128),pg,1)
    co=masc([(104,440),(1072,424),(1092,440),(1090,512),(1070,526),(122,538),(100,520)]);H=gonfia(co,30,300)+rm_(3,129)*.7+rm_(16,130)*1.2;s+=ombra(co,6,14,8,.65)+contorno(co,10,131)+immagine(luci(riempi(H,co),fondi(C1,('#d89a80','#8a4a40','#2a1220'),np.clip(rm_(12,132)*.7-.5+.8*sm(1040,1092,XX),0,1)),base=.42,forza=.62,cavo=.04,bagno=.3,luc=20,seme=133),co,1)
    do=masc([(100,440),(150,434),(158,640),(152,724),(110,716),(92,640),(90,520)]);s+=contorno(do,9,134)+immagine(luci(riempi(gonfia(do,34,300)+rm_(3,135)*.6,do),C1,base=.42,forza=.62,bagno=.35,luc=20,seme=136),do,1)
    et=masc([(520,446),(760,442),(764,506),(522,512)]);s+=contorno(et,5,137)+immagine(luci(riempi(np.minimum(sfoca(et,3)*2-1,1)*4+rm_(6,138)*.5,et),('#fbf0d2','#d3bb8e','#54384a'),base=.56,forza=.4,seme=139),et,1)+brush([(556,470),(600,464),(650,472),(720,464)],7,.2,.3,'#3a2450')+brush([(560,492),(620,488),(690,492)],5,.2,.3,'#a8322a')
    D=dist_(cr([(800,428),(860,412),(940,414),(1000,424),(1010,446),(960,466),(880,470),(816,458)],True,5))
    for P_,a,b,g in(([(850,450),(846,540),(850,610)],28,14,10),([(912,456),(914,560),(910,690)],34,16,12),([(972,450),(976,500),(974,552)],24,11,8)):D=fuso(D,colata(P_,a,b,g),20)
    H,m=velo(D,22,120,140);return s+vernice(H,m,140,D,.90,bolle=((912,680,7),(900,440,6),(940,452,4)))
def laurea():   # cornice tornita, pergamena, sigillo d'ambra; l'ha appesa col suo metodo
    est=[(150,250),(1050,236),(1062,930),(142,946)];it=[(236,334),(966,324),(976,844),(230,856)];me=masc(est);mi=masc(it);s=ombra(me,16,26,16,.8)
    for P_ in([(600,96),(420,170),(260,262)],[(604,96),(800,168),(950,252)]):s+=filo_(P_,13,CU,150)
    c=me*(1-mi);dx=np.minimum(sfoca(me,2),1);D=dist_(est);d2=-dist_(it);E=np.clip(-D,0,95);H=np.where(c>.02,20*np.sin(np.clip(E/88,0,1)*math.pi)+8*np.sin(np.clip(E/88,0,1)*math.pi*3),0)+rm_(30,152)*1.2+rm_(2,152)*.12;ve=np.clip(.5+.5*np.sin((YY*(np.abs(XX-600)<300)+XX*(np.abs(XX-600)>=300))*.03+rm_(24,153)*1.2+((YY-600)*(np.abs(XX-600)<300)*.09)+((XX-600)*(np.abs(XX-600)>=300)*.09)),0,1)
    s+=contorno(me,12,154)+immagine(luci(riempi(H,me),fondi(('#e0a060','#7c4224','#221016'),('#b87440','#562a20','#180a14'),ve*.8),base=.44,forza=.64,cavo=.04,bagno=.6,luc=24,seme=155),me,1)
    H=rm_(40,156)*2+rm_(3,157)*.3;s+=immagine(luci(H,fondi(('#fff4d4','#dcc494','#5e4248'),('#e6c890','#a87c54','#3a2432'),np.clip(.3*rm_(40,158)+.7*(1-sm(0,1,sfoca(mi,40)*2-1)),0,1)),base=.60,forza=.34,seme=159),mi)+tinta_('#1c0a14',np.clip(np.roll(sfoca(1-mi,12),(10,7),(0,1))*1.3,0,1)*mi*.8)
    s+=brush([(330,440),(420,410),(520,436),(610,404),(700,436),(800,408),(880,432)],20,.2,.25,'#3a2450')+brush([(400,482),(600,472),(810,480)],8,.3,.3,'#3a2450',.8)+''.join(brush([(300,y),(460,y-4),(640,y+3),(x,y-2)],8,.1,.3,'#54406a',.8) for y,x in((548,900),(596,870),(644,900),(692,700)))+brush([(300,780),(340,750),(360,790),(400,752),(420,784),(500,764)],7,.2,.4,'#7a2430')
    for q in([(780,740),(752,800),(748,838)],[(840,740),(866,796),(876,836)]):h,t_,T,u=tubo_h(q,lambda t:44,.35);s+=ombra(t_,5,8,4,.5)+contorno(t_,6,160)+immagine(luci(riempi(np.where(t_>0,h,0),t_),('#c49ad8','#6a3a86','#241030'),base=.44,forza=.6,seme=161),t_,1)
    D=(np.hypot(XX-810,YY-716)-66-5*np.sin(np.arctan2(YY-716,XX-810)*7+1));H,m=velo(D,24,120,162);H=H-7*np.exp(-((np.hypot(XX-810,YY-716)-40)/5)**2);s+=vernice(H,m,162,D,.96)
    D=dist_(cr([(430,216),(520,196),(640,192),(760,206),(800,240),(748,276),(640,282),(520,284),(444,262)],True,5))
    for P_,a,b,g in(([(480,262),(478,340),(482,404)],28,13,9),([(560,270),(562,316),(560,344)],22,10,6),([(640,270),(636,390),(642,500)],34,15,12),([(724,262),(728,330),(724,372)],26,12,8)):D=fuso(D,colata(P_,a,b,g),20)
    H,m=velo(D,24,130,163);return s+vernice(H,m,163,D,.90,bolle=((640,490,7),(560,240,8),(690,236,6),(606,226,4)))
PZ={f'{v}-{n}':(f,v) for v in VET for n,f in(('retro',retro),('pieno',pieno),('fronte',fronte),('colato',colato))}
PZ.update({'pelo':(pelo,),'riccio':(riccio,),'getto':(getto,),'mestolo':(mestolo,),'sasso-sotto':(sasso,0),'sasso-sopra':(sasso,1),'registro':(registro,),'laurea':(laurea,)})
def uno(n):k=list(PZ).index(n);random.seed(808+k);_n[0]=k*1000+90000;f,*a=PZ[n];scrivi('re-'+n,f(*a))
def larghezze():   # per il gioco: mezza bocca interna a ventuno livelli, in frazioni dell'altezza utile
    return {v:[round(Ri(v,yl(i/20))/(YB-YR),3) for i in range(21)] for v in VET}
if __name__=='__main__':
    from multiprocessing import Pool
    if sys.argv[1:]==['larghezze']:print(larghezze());sys.exit()
    with Pool(4) as p:p.map(uno,sys.argv[1:] or list(PZ),1)
