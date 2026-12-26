# La valvola di Kaktus sul tubo della Tana. Valvola come quelle del cuore: un cuore di cactus, con le coste e le spine, stretto tra due flange d'ottone.
# L'aorta sale, gira e fa da rubinetto; il volantino rosso ha i lobi del fiore che Kaktus porta in testa. Due versioni: chiusa (una goccia che pende) e aperta (contratta, vene accese, acqua)
import sys
from resina import *
from resina import _n
from fumetto import nero
OTT=('#f6d488','#94621f','#241012');GHI=('#cfc6d8','#665c74','#1a1422');CAC=('#8ccfa4','#2a6856','#0a181e');CAC2=('#3c8474','#13383a','#080c18');ROS=('#f07a56','#9a241f','#2a0612');VEN=('#e08ab0','#7c2a54','#260a24');ACQ=('#e6fff4','#46d6c0','#0e5a68')
CXT=640   # asse del tubo
A_=(655,262);B_=(436,1030)   # i due poli delle coste: attacco e punta
def contorno_k(m,w,seme):k=sfoca(m,w*.8);k=k+.35*(np.pad(k,((2,0),(2,0)),mode='edge')[:N,:N]-k);return np.clip((k-np.clip(.13+.04*rumore((N,N),26,seme),.05,.25))*9,0,1)
vivo=lambda k:tinta_(INK,k)
def orlo(C,m,dove=1,fino=2):k=((1-sm(.62,.97,sfoca(m,fino)))*dove)[...,None];return C*(1-k)+esa(INK)*k
def pezzo(H,m,pal,seme,w=6,omb=None,dove=1,q=3,fino=2,**k):   # ombra, contorno, volume. fino: quanto l'inchiostro del bordo entra nel colore (i capelli ne vogliono poco)
    # si lavora solo sulla finestra del pezzo: stesso disegno, molto piu' veloce
    ys,xs=np.where(m>.003);g=70;a,b_,c,d=max(0,ys.min()-g),min(N,ys.max()+g),max(0,xs.min()-g),min(N,xs.max()+g);f=(slice(a,b_),slice(c,d));t=lambda v:v[f] if isinstance(v,np.ndarray) and v.shape[:2]==(N,N) else v
    m,H,dove,pal=t(m),t(H),t(dove),[t(v) for v in pal];b=dict(base=.37,forza=.64,cavo=.04,bagno=.6,luc=30);b.update({k_:t(v) for k_,v in k.items()});nera=np.zeros(m.shape+(3,),np.float32)+esa(INK);s=''
    if omb:dx,dy,sf_,op=omb;o=np.pad(sfoca(m,sf_),((dy,0),(dx,0)),mode='edge')[:m.shape[0],:m.shape[1]]*op;s+=immagine(nera*0+esa('#0c0514'),o)
    z=sfoca(m,w*.8);z=z+.35*(np.pad(z,((2,0),(2,0)),mode='edge')[:m.shape[0],:m.shape[1]]-z);z=np.clip((z-np.clip(.13+.04*rumore(m.shape,26,seme),.05,.25))*9,0,1)
    s+=immagine(nera,z*(dove if isinstance(dove,np.ndarray) else 1))+immagine(orlo(luci(riempi(H,m,q),pal,**b),m,dove,fino),np.clip(sfoca(m,1)*1.25-.12,0,1));return f'<g transform="translate({c} {a})">{s}</g>'
# ═══ IL TUBO: due flange e il corpo d'ottone che si vede dietro al cuore
def fascia(y0,y1,r,seme,curva=-16,dadi=(),pal=OTT):   # anello attorno al tubo: visto un filo dal basso
    x=(XX-CXT)/r;c=np.sqrt(np.clip(1-x*x,0,1));yb=curva*c;a=(YY-y0-yb)/(y1-y0);m=np.clip((r-np.abs(XX-CXT))+.5,0,1)*np.clip((YY-y0-yb)+.5,0,1)*np.clip((y1+yb-YY)+.5,0,1)
    H=c*r*.62+np.clip(1-np.abs(a*2-1)**6,0,1)*11-7*np.exp(-((a-.5)/.05)**2)+rm_(9,seme)*1.1+rm_(40,seme+1)*2;p=fondi(pal,('#8fb09a','#4a6a5c','#1a2024'),np.clip(rm_(16,seme+2)*.34+.42*sm(.62,1,a)-.16,0,.6))
    s=pezzo(H,m,p,seme+3,8,(10,18,10,.7),bagno=.6,scuro=.16*sm(.7,1,a)+.12*sm(.35,1,x))
    for q in dadi:
        X,Y=CXT+q*r,(y0+y1)/2+curva*math.sqrt(1-q*q);w=(y1-y0)*.25*math.sqrt(1-q*q*.8);an=np.arctan2(YY-Y,(XX-X)/math.sqrt(1-q*q*.8));d=np.hypot((XX-X)/math.sqrt(1-q*q*.8),YY-Y);R_=(y1-y0)*.27/np.cos((an+.3)%(math.pi/3)-math.pi/6)
        n_=np.clip(R_-d+.5,0,1);h=np.minimum(16,(R_-d)*1.1)+3*np.cos(d*.3);s+=pezzo(np.where(n_>0,h,0),n_,GHI,seme+9,5,(5,9,5,.7),q=2,bagno=.8)
    return s
def corpo():
    r=190;x=(XX-CXT)/r;m=np.clip(r-np.abs(XX-CXT)+.5,0,1)*(YY>130)*(YY<1120);H=np.sqrt(np.clip(1-x*x,0,1))*r*.7+rm_(12,3)*1.2+rm_(60,4)*3-6*np.exp(-((YY-960)/5)**2)
    p=fondi(('#d8b070','#7e5230','#24121a'),('#7fae98','#3c6658','#141c24'),np.clip(rm_(26,5)*.4-.04,0,.6));return pezzo(H,m,p,6,8,(14,18,14,.5),scuro=.10+.16*sm(260,420,YY)*(1-sm(880,1000,YY)))
# ═══ IL CUORE
CU=[(452,342),(540,330),(640,340),(742,318),(806,300),(868,308),(916,360),(932,440),(922,530),(884,632),(822,734),(738,828),(648,911),(566,986),(498,1040),(440,1046),(404,1000),(388,912),(364,800),(344,690),(338,570),(346,460),(364,388),(400,350)]
def liscio(D,r=13):   # chiude gli angoli rientranti: dove un ramo esce dal corpo il contorno si allarga
    a=(sfoca(D,r)>.15).astype(np.float32);b=(sfoca(a,r)>.85).astype(np.float32);return np.clip((sfoca(np.maximum(D,b),4)-.5)*3.2+.5,0,1)
def corrente(D,centro,tubi):   # le coste come fili d'acqua: partono dalla punta, si dividono e salgono nei rami. Equazione di Laplace, un valore fisso per ogni lato del contorno
    z=3;d=D[1::z,1::z]>.5;yy,xx=np.mgrid[0:d.shape[0],0:d.shape[1]];X,Y=xx*z+1,yy*z+1
    dx=np.interp(Y,[p[1] for p in centro],[p[0] for p in centro]);destra=X>dx;im=Image.new('L',(400,400),0);ImageDraw.Draw(im).polygon([(x/z,y/z) for x,y in tubi],fill=255);dentro=np.asarray(im)>127
    P=np.where(destra,1.,np.where(dentro,0.,C1)).astype(np.float64);fisso=~d;P[d]=.5;ro=((xx+yy)%2==0)&d;ne=((xx+yy)%2==1)&d;ro[[0,-1]]=ne[[0,-1]]=False;ro[:,[0,-1]]=ne[:,[0,-1]]=False;I=[np.nonzero(q) for q in(ro,ne)]
    for _ in range(900):
        for y,x in I:P[y,x]+=1.95*((P[y-1,x]+P[y+1,x]+P[y,x-1]+P[y,x+1])*.25-P[y,x])
    return np.asarray(Image.fromarray(P.astype(np.float32),'F').resize((N,N),Image.BICUBIC))
NC,NA=9,5;C1=(math.sin((NA/NC-.5)*math.pi)+1)/2   # nove coste: cinque vanno nell'aorta, quattro nella vena. il solco tra i due rami scende dalla sella
def filo_di(F,x,y,liv,passo=9,lim=130):   # segue una costa (o un solco) nei due versi
    gy,gx=np.gradient(sfoca(F,3));o=[]
    for v in(1,-1):
        q=[];a,b=x,y
        for _ in range(lim):
            i_,j_=int(round(b)),int(round(a))
            if not(4<i_<N-4 and 4<j_<N-4):break
            g=np.array([gx[i_,j_],gy[i_,j_]]);n_=np.hypot(*g)
            if n_<1e-6:break
            e=np.clip((liv-F[i_,j_])/n_,-5,5);a+=v*passo*-g[1]/n_+e*g[0]/n_;b+=v*passo*g[0]/n_+e*g[1]/n_;q.append((a,b))
        o.append(q)
    return o[1][::-1]+[(x,y)]+o[0]
def carne(ap):   # cuore, aorta e vena: un cactus solo. I due tubi sono rami, con le stesse coste del corpo
    k=(1-.045*ap);C_=(620,680);sp_=lambda x,y:(C_[0]+(x-C_[0])*k,C_[1]+(y-C_[1])*(k+.02*ap));P=[sp_(x,y) for x,y in CU];mc=masc(cr(P,True))
    ha,ta,Ta,Sa=tubo_h(ARC,lambda t:126-24*t+6*math.sin(t*15)+92*max(0,1-t*2.9)**2+(9 if ap else 0),.95,18);hv,tv,Tv,Sv=tubo_h([(706,60),(715,200),(724,280),(716,370),(676,520)],lambda t:106+22*t+7*math.sin(t*11)+104*max(0,t*2.6-1.45)**2,.95,18)
    bocca=ta*(Ta>.72);D=np.maximum(liscio(np.maximum(np.maximum(mc,ta*(Ta<.80)),tv)),bocca)*np.clip(YY-96,0,1);F=corrente(D,[(714,0),(716,370),(640,600),(B_[0],1046),(B_[0],1200)],ARC+[(258,1200),(B_[0],1200),(B_[0],1046),(600,640)])
    fine=np.clip((YB+11*np.sqrt(np.clip(1-((XX-258)/54)**2,0,1))-YY)+.5,0,1);D=np.where((XX<322)&(YY>330)&(YY<480),D*fine,D);m=D;ins=m>.5
    a=np.arcsin(np.clip(F*2-1,-1,1))/np.pi+.5;w=a*NC;f=(w-np.floor(w))*2-1;rb=np.sqrt(np.clip(1-(np.abs(f)**2.3)*.97,0,1))
    ba=1-(1-sm(0,42,ha))*(1-sm(.34,.56,Ta));bv=1-(1-sm(0,42,hv))*sm(.22,.44,Tv)   # vicino al cuore il bordo dei rami sfuma nella carne, senza spigolo
    ra=sm(.30,.62,Ta)*(ta>0)*ba;rv=(1-sm(.40,.72,Tv))*(tv>0)*bv   # quanto siamo dentro al ramo
    vicino=sm(24,150,np.hypot(XX-B_[0],(YY-1046)*1.0));gola=sfoca((1-rb)*vicino,1.8)
    # volume: una membrana sola gonfiata su tutta la sagoma, e i rami che si arrotondano man mano che escono
    H=gonfia(m,92,1500,4);ta_=np.where(ta>0,np.maximum(ha,0),0)*sm(.10,.46,Ta)*ba;tv_=np.where(tv>0,np.maximum(hv,0),0)*(1-sm(.42,.84,Tv))*bv;H=somma(H,sfoca(np.maximum(ta_,tv_),2),30);pf=26*(1-.60*np.maximum(ra,rv))
    H=H-gola*pf+rm_(30,12)*2.4+rm_(3,13)*.5
    q=[(790,322),(858,304),(916,350),(936,430),(906,484),(856,464),(812,424),(784,376)];b=sfoca(masc(cr(q,True)),11);H=H+20*b*(1+.10*np.sin(XX*.09+YY*.13+rm_(26,15)*3.2))
    # grinze di traverso sui rami: nascono piano, lontano dall'attacco
    H=H+(2.4*np.sin(Ta*96+rm_(22,41)*1.7+Sa*1.1)+rm_(16,43)*1.4)*sm(.36,.6,Ta)*sm(0,42,ha)+(2.8*np.sin(Tv*70+rm_(18,31)*2.0+Sv*1.3)+rm_(16,32)*1.2)*(1-sm(.30,.56,Tv))*sm(0,42,hv)+5*np.exp(-((YY-YB+4)/6)**2)*(XX<325)*(YY>300)
    # vene sottopelle: passano dal cuore ai rami senza fermarsi all'attacco
    ven=np.zeros((N,N),np.float32);blu=ven.copy()
    for P_,w_,c in(([(470,930),(496,860),(528,800),(560,720),(604,620),(612,560),(590,480),(560,410),(552,350),(530,290),(520,230),(476,184),(420,160)],15,0),([(628,560),(580,572),(548,604),(502,618),(476,662),(440,690),(424,742)],10,0),([(590,660),(640,690),(668,728),(716,742),(746,776)],9,0),([(548,744),(510,752),(484,796),(456,820),(448,872)],8,0),([(500,620),(462,606),(430,622),(396,614),(372,640)],7,0),([(566,424),(520,420),(486,452),(440,456),(410,486),(380,488)],8,0),([(548,340),(512,322),(500,280),(478,248)],7,0),
        ([(690,560),(694,480),(716,410),(728,350),(716,300),(730,250),(716,190)],13,1),([(706,440),(752,452),(772,490),(812,512),(824,560),(850,600),(842,650)],10,1),([(778,494),(824,480),(858,504),(892,500)],7,1),([(826,560),(790,600),(796,650),(770,690)],7,1),([(726,340),(764,360),(786,350),(820,372)],7,1)):
        h,t,T,S=tubo_h([sp_(x,y) if y>340 else (x,y) for x,y in P_],lambda t,w_=w_:w_*(1.15-.75*t)+1.4*math.sin(t*17+w_));g=sfoca(np.where(t>0,np.maximum(h,0),0)*sm(0,.05,T)*(1-sm(.88,1,T)),1.6);H=H+g*(1.4 if ap else 1.05);e=np.clip(g/(w_*.30)-.12,0,1);ven=np.maximum(ven,e);blu=np.where(e>.02,np.maximum(blu,c*e),blu)
    ven=ven*m;H=np.maximum(H,0)
    # colore: verde ovunque. Il rosso e il blu entrano dai solchi e salgono lungo le coste, senza una riga di confine
    p=fondi(CAC,CAC2,np.clip(gola*1.7-.10+rm_(50,16)*.20,0,1));p=fondi(p,('#b8c07a','#5c6e36','#161e18'),np.clip(rb*.5-.32+rm_(36,17)*.25,0,.38));p=fondi(p,('#a870bc','#48265e','#120a22'),np.clip(sm(680,1010,YY)*.46+sm(760,900,XX)*.34+rm_(44,18)*.18,0,.72))
    ma=sm(.16,.88,Ta+rm_(34,48)*.05)*(ta>0)*ba;mv=(1-sm(.05,.80,Tv+rm_(34,49)*.05))*(tv>0)*bv;ua,uv=np.clip(ma*1.9-rb*(1-ma)*1.05,0,1),np.clip(mv*1.8-rb*(1-mv)*1.05,0,1)
    p=fondi(p,('#e0787e','#8e2236','#280814'),sfoca(ua*m,2)*.92);p=fondi(p,('#8ea2d0','#33447e','#0c1032'),sfoca(uv*m,2)*.92)
    vp=[np.where(blu[...,None]>ven[...,None]*.5,esa(x)*1.,esa(y)*1.).astype(np.float32) for x,y in zip(('#8a9ae0','#28327c','#080c30'),('#d05c80','#701a40','#1e0618'))];p=fondi(p,('#f0fff8','#48d8c4','#0c4a58') if ap else vp,ven*(.96 if ap else .80))
    C=luci(riempi(H,m),p,base=.37,forza=.66,cavo=.036,bagno=.42,luc=30,viola=.30,scuro=.10*sm(760,910,XX)*(YY>300)+.12*sm(860,1040,YY)+.10*np.clip(gola*1.6-.6,0,1)-.10*ven*ap)
    if ap:C=C+(1-C)*(np.clip(sfoca(ven,13)*.9,0,.42)*m)[...,None]*esa('#3cf0d0')
    s=ombra(m,18,26,18,.74)+contorno(m,10,19)+immagine(orlo(C,m),m,1);R=random.Random(5)
    # partenze: una riga a meta' del cuore, da li' ogni solco si segue in su e in giu'
    riga=int(700);xs=np.arange(200,1000);va=lambda lv:(lambda c:(int(c),riga))(xs[np.abs(np.where(ins[riga,200:1000],a[riga,200:1000],9)-lv).argmin()]);Fa=a
    buono=lambda x,y:0<=int(x)<N and 0<=int(y)<N and m[int(y),int(x)]>.5
    def tratti(lv,w0,w1,op):
        Q=[q for q in filo_di(Fa,*va(lv),lv) if buono(*q) and not(q[0]<330 and q[1]>YB-8) and q[1]>70];n_=len(Q);i_=0;t=''
        while i_<n_-4:
            l=R.randint(16,30);G=Q[i_:i_+l]
            if len(G)>4:t+=brush(G[::2]+[G[-1]],R.uniform(w0,w1)*(.62 if G[len(G)//2][1]<330 else 1),.35,.4,INK,op)
            i_+=l+R.randint(1,5)
        return t
    for j_ in range(1,NC):s+=tratti(j_/NC,6.5,9,.9)
    s+=hatch([(900,500),(872,630),(730,820),(600,940)],[(800,500),(780,610),(660,780),(560,890)],44,4.4,.03,lo=.12,hi=.42)+hatch([(596,312),(582,262),(548,196),(488,140)],[(552,320),(538,276),(508,220),(460,172)],19,4,.03,lo=.2,hi=.6)
    # areole e spine: solo sulle creste, piu' fitte in basso, si diradano salendo nei rami
    sp='';messe=[]
    for j_ in range(NC):
        lv=(j_+.5)/NC;Q=[q for q in filo_di(Fa,*va(lv),lv) if buono(*q)];Q=[q for q in Q if q[1]>120 and not(q[0]<330 and q[1]>YB-70)];i_=3+(j_%2)*3
        while i_<len(Q)-2:
            x,y=Q[i_];su=y<350;z=(.92 if .2<lv<.8 else .74)*(.62 if su else 1)*(1-.25*max(0,(y-820)/200));i_+=R.randint(11,14) if not su else R.randint(15,20)
            if math.hypot(x-VX,y-VY)<VR+30 or any(math.dist((x,y),q)<62 for q in messe) or y>1010 or y<262 and x>600 or j_ in(0,8):continue
            messe.append((x,y));sp+=areola(x,y,z,(lv-.5)*1.7,R)
    E_=cr(P,True,8);sp2=''
    for i_ in range(6,len(E_),17):
        x,y=E_[i_];q=E_[(i_+2)%len(E_)];tx,ty=q[0]-x,q[1]-y;l=math.hypot(tx,ty) or 1;nx,ny=ty/l,-tx/l
        if (400<x<830 and y<390) or (x-VX)**2+(y-VY)**2<(VR+30)**2:continue
        if mc[int(np.clip(y+ny*8,0,1199)),int(np.clip(x+nx*8,0,1199))]>.5:nx,ny=-nx,-ny
        for g in(-.75,-.3,.12,.6):c,s__=math.cos(g+R.uniform(-.15,.15)),math.sin(g+R.uniform(-.15,.15));vx,vy=nx*c-ny*s__,nx*s__+ny*c;ln=R.uniform(22,38)*(1.7 if g==.12 else .9)*(.45 if x>850 else 1);sp2+=spina(x-nx*10,y-ny*10,x+vx*ln,y+vy*ln,5)
    return s+sp2+sp+fiore(352,98,52,51)
YB=374   # dove finisce la carne dell'aorta, sopra la bocca d'ottone
ARC=[(600,640),(566,500),(546,400),(530,310),(512,240),(460,178),(368,152),(292,196),(262,284),(258,400)]
def spina(x,y,X,Y,w=6):mx,my=(x+X)/2+(Y-y)*.08,(y+Y)/2-(X-x)*.08;P_=[(x,y),(mx,my),(X,Y)];return brush(P_,w+3.4,.02,.75)+brush(P_,w,.02,.9,'#efe0b8')+brush([(a-1,b-1) for a,b in P_[:2]],w*.4,.1,.6,'#fff8dc',.9)
def areola(x,y,z,dx,R):   # sottili, tante lunghezze, una lunga in mezzo
    s=sf(x+4*z,y+6*z,12*z,9*z,'#0a1216',.55,1);n=R.choice((6,7,7,8));r0=R.uniform(0,6.28);G=[(r0+i*6.283/n+R.uniform(-.28,.28),R.uniform(13,30)*z,3.6*z) for i in range(n)]+[(R.uniform(-2.4,-.7),R.uniform(40,54)*z,5*z)]
    for a,l,w in G:X,Y=x+math.cos(a)*l*(1-.3*abs(dx))+dx*8,y+math.sin(a)*l-2;s+=brush([(x+3,y+5),((x+X)/2+5,(y+Y)/2+8),(X+6,Y+11)],3.6*z,.05,.8,'#0a1216',.42)
    for a,l,w in G:s+=spina(x,y,x+math.cos(a)*l*(1-.3*abs(dx))+dx*8,y+math.sin(a)*l-2,w)
    return s+sf(x,y,6.6*z,5.4*z,INK,1,0)+sf(x-.6,y-.8,4.8*z,3.8*z,'#b9a076',1,0)+sf(x-1.6,y-2,2*z,1.5*z,'#fff2cc',.9,0)
def fascetta(x,y,rot,l,h,seme):   # stringitubo a vite
    c,s_=math.cos(rot),math.sin(rot);u=(XX-x)*c+(YY-y)*s_;v=-(XX-x)*s_+(YY-y)*c;v=v-10*np.sqrt(np.clip(1-(u/l)**2,0,1));m=np.clip(l-np.abs(u)+.5,0,1)*np.clip(h-np.abs(v)+.5,0,1);H=np.sqrt(np.clip(1-(u/l)**2,0,1))*l*.7+np.clip(h-np.abs(v),0,5)*1.6-2.4*np.exp(-((((u+400)%15)-7.5)/2.2)**2)*(np.abs(v)<h*.5)
    s=pezzo(H,m,GHI,seme,6,(6,12,7,.7),bagno=.9);ux,vy=-l*.42,6;X,Y=x+ux*c-vy*s_,y+ux*s_+vy*c;d=np.hypot(XX-X,YY-Y);t=np.clip(h*.95-d+.5,0,1);return s+pezzo(np.where(t>0,np.sqrt(np.clip(1-(d/(h*1.1))**2,0,1))*10,0),t,OTT,seme+1,5,(4,7,4,.7),q=2,bagno=.9)+brush([(X-h*.55,Y-h*.4),(X+h*.55,Y+h*.4)],5,.05,.05)
def fiore(cx,cy,r,seme):
    R=random.Random(seme);s='';G=[]
    for k,(n,l,o) in enumerate(((9,1.,0),(7,.74,.4))):
        for i in range(n):a=o+i*6.283/n+R.uniform(-.12,.12);G.append((k,-math.sin(a),a,r*l*R.uniform(.92,1.08)))
    for k,_,a,l in sorted(G):
        X,Y=cx+math.cos(a)*l,cy+math.sin(a)*l*.78;nx,ny=-math.sin(a),math.cos(a)*.78;w=l*.27;Q=[(cx,cy),(cx+math.cos(a)*l*.35+nx*w*.7,cy+math.sin(a)*l*.27+ny*w*.7),(cx+math.cos(a)*l*.72+nx*w,cy+math.sin(a)*l*.56+ny*w),(X,Y),(cx+math.cos(a)*l*.72-nx*w,cy+math.sin(a)*l*.56-ny*w),(cx+math.cos(a)*l*.35-nx*w*.7,cy+math.sin(a)*l*.27-ny*w*.7)];t=masc(cr(Q,True,6));d=np.hypot(XX-cx,(YY-cy)/.78)/l
        H=gonfia(t,9,60,2)+d*8*t;s+=pezzo(H,t,fondi(('#ff9a86','#c23a3e','#4a0c24'),('#ffc09a','#e0604a','#701a2c'),np.clip(1-d*1.3,0,1)),seme+k,4.5,(3,6,4,.55),q=2,bagno=.4)+brush([(cx+math.cos(a)*l*.3,cy+math.sin(a)*l*.23),(cx+math.cos(a)*l*.78,cy+math.sin(a)*l*.6)],2.6,.2,.6,'#5a0f26',.8)
    s+=sf(cx,cy,r*.26,r*.20,'#3a0a1a',.9,1)
    for i in range(15):a=i*2.4;q=r*.24*math.sqrt(i/15);x,y=cx+math.cos(a)*q*1.15,cy+math.sin(a)*q*.8-3;s+=brush([(cx+(x-cx)*.4,cy+(y-cy)*.4+3),(x,y)],2.4,.1,.1,'#e8b84a')+sf(x,y,3.4,3,'#fff0a0',1,0)
    return s
def becco(ap):   # la bocca d'ottone infilata nell'aorta
    P_=[(258,300),(257,380),(256,446)];h,t,T,S=tubo_h(P_,lambda t:104+(16 if t>.80 else 0)-12*math.exp(-((t-.55)/.18)**2),.95);h=np.where(t>0,h,0)-5*np.exp(-((T-.79)/.02)**2)*(t>0);p=fondi(OTT,('#8fb09a','#4a6a5c','#1a2024'),np.clip(rm_(14,61)*.4+.35*T-.2,0,.7))
    s=pezzo(h,t*np.clip((452+12*np.sqrt(np.clip(1-((XX-256)/62)**2,0,1))-YY)+.5,0,1),p,62,7,(10,16,9,.6),bagno=.85)
    x,y=256,455;s+=sf(x,y,44,10,'#0a0612',1,0)
    if ap:return s
    # la goccia che pende: verde acqua, dentro c'e' una lucina
    D=[(x,y+2),(x+9,y+20),(x+21,y+44),(x+17,y+66),(x,y+75),(x-17,y+66),(x-21,y+44),(x-9,y+20)];t=masc(cr(D,True,8));H=gonfia(t,24,300,3);C=luci(H,ACQ,base=.44,forza=.66,bagno=.9,luc=34);g=qq(x+6,y+56,13,13);C=C+(1-C)*(g*.75)[...,None]*esa('#d8ffe6');return s+tinta_('#5cf0d8',np.clip(sfoca(t,16)*.9,0,.45)*(1-t))+contorno(t,5,64)+immagine(orlo(C,t),t)+sf(x-8,y+36,4,7,'#ffffff',.95,0)
def getto():   # l'acqua: fili lunghi che si torcono, si stringono e si spezzano in gocce
    x0=256;w=36-9*sm(452,620,YY)-17*sm(760,1010,YY)+rm_(46,70)*3.4+3*np.sin(YY*.045);cx=x0+5*np.sin(YY*.013)+rm_(60,74)*2.5;u=(XX-cx)/np.maximum(w,1);fondo=1016;t=np.clip((1-np.abs(u))*w*.8,0,1)*(YY>456)*(YY<fondo);tw=u*2.6+YY*.021+rm_(34,72)*1.1
    H=np.sqrt(np.clip(1-u*u,0,1))*w*.62+4.2*np.sin(tw*2.3)+2.2*np.sin(tw*5.1+1)+rm_(9,73)*1.2;C=luci(riempi(H,np.clip((1-np.abs(u))*w,0,1)*(YY>440)*(YY<fondo+8),2),ACQ,base=.40,forza=.64,bagno=.95,luc=22,scuro=.12*np.abs(u)**2)
    D=[(256,1040,13),(262,1092,17),(251,1150,12)];R=random.Random(9)
    for i in range(7):y=R.uniform(600,1120);sd=R.choice((-1,1));D.append((max(166,x0+sd*R.uniform(50,62+(y-560)*.07)),y,R.uniform(9,14)))
    for x,y,r in D:
        q=masc(cr([(x,y-r*2.3),(x+r*.5,y-r*.8),(x+r,y+r*.4),(x+r*.55,y+r*1.15),(x-r*.55,y+r*1.15),(x-r,y+r*.4),(x-r*.5,y-r*.8)],True,6));h=gonfia(q,r*1.1,80,2);c_=luci(h,ACQ,base=.42,forza=.66,bagno=.95,luc=26);C=np.where(q[...,None]>0,c_,C);t=np.maximum(t,q)
    s=tinta_('#38e0c8',np.clip(sfoca(t,20)*1.0,0,.42)*(1-t))+vivo(contorno_k(t,5,75))+immagine(orlo(C,t),t)
    return s
# ═══ IL VOLANTINO: ferro smaltato, i lobi di un fiore
VX,VY,VR=648,592,158
def volantino(ap):
    rot=.62 if ap else .1;x,y=(XX-VX),(YY-VY)/.94;d=np.hypot(x,y);a=np.arctan2(y,x)-rot;n=7;lob=1+.085*np.cos(a*n);R1=VR*lob;R0=VR*.66*(1+.03*np.cos(a*n));rm=(R1+R0)/2;hw=(R1-R0)/2;u=(d-rm)/hw;H=np.where(np.abs(u)<1,np.sqrt(np.clip(1-u*u,0,1))*hw*.95,-60.)
    aa=(a+np.pi/n)%(2*np.pi/n)-np.pi/n;la=16+13*np.clip((d-46)/70,0,1)**1.6+12*np.exp(-((d-48)/16)**2);v=d*np.sin(aa)/la;rz=np.where((np.abs(v)<1)&(d<rm),np.sqrt(np.clip(1-v*v,0,1))*la*.72-4*np.exp(-(v/.22)**2),-60.);H=fuso(H,rz,14) if False else np.maximum(somma(H,rz,12),-30.)
    m=np.clip(np.where(np.abs(u)<1,(1-np.abs(u))*hw,0)+.0,0,1);m=np.maximum(m,np.clip((1-np.abs(v))*la,0,1)*(d<rm));H=np.where(m>0,H,0)+rm_(11,81)*1.1+rm_(3,82)*.4
    # smalto saltato: sotto si vede il ferro e un filo di ruggine
    sc=np.clip((rm_(15,83)+.55*rm_(5,84)-.86+.5*np.exp(-((u-.75)/.3)**2))*5,0,1)*m;H-=sc*2.6;p=fondi(ROS,('#c08a62','#5a2c22','#160a10'),sc)
    s=ombra(m,20,30,12,.78)+pezzo(H,m,p,85,8,(7,11,5,.6),bagno=.62,luc=38,viola=.2)
    # il mozzo: dado d'ottone con la K
    q=np.clip(50-d+.5,0,1);h=np.where(d<50,np.sqrt(np.clip(1-(d/56)**2,0,1))*34-5*np.exp(-((d-37)/3)**2),0);c,s_=math.cos(rot*.8-.1),math.sin(rot*.8-.1);k=np.zeros((N,N),np.float32)
    for P_ in([(-10,-19),(-10,19)],[(13,-19),(-8,1)],[(-3,-3),(14,19)]):
        Q=[(VX+X*c-Y*s_,VY+X*s_+Y*c) for X,Y in P_];g,dd,_,_=lin(Q,12,4);k[g]=np.maximum(k[g],np.exp(-(dd/3.6)**2))
    h=h-k*7;return s+pezzo(h,q,fondi(OTT,('#6a4420','#3a1e14','#140810'),k),86,6,(9,14,6,.75),q=2,bagno=.95)
def valvola(ap):return corpo()+fascia(58,140,226,101,-16,(-.08,.42,.80))+fascia(1058,1140,226,111,-16,(-.72,-.26,.26,.72))+(getto() if ap else '')+becco(ap)+carne(ap)+'<linearGradient id="vf" gradientUnits="userSpaceOnUse" x1="556" y1="0" x2="640" y2="0"><stop offset="0" stop-color="#000"/><stop offset="1" stop-color="#fff"/></linearGradient><mask id="vm" maskUnits="userSpaceOnUse" x="0" y="0" width="1200" height="1200"><rect width="1200" height="260" fill="url(#vf)"/></mask><g mask="url(#vm)">'+fascia(58,140,226,101,-16,(-.08,.42,.80))+'</g>'+fascetta(713,226,.05,72,17,34)+fascetta(259,336,.03,60,16,63)+volantino(ap)
PZV={'valvola':0,'valvola-aperta':1}
def una(n):random.seed(1313);_n[0]=140000;scrivi(n,valvola(PZV[n]))
if __name__=='__main__':
    from multiprocessing import Pool
    with Pool(2) as p:p.map(una,sys.argv[1:] or list(PZV),1)
