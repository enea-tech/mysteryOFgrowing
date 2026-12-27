# I regali dei quattro della Palude: il pizzo di Madama (cornice), le cugine di Ottavio (tocco), la barca di Remo e il fondo del Palombaro (sfondi). python3 premi.py pizzo|lucciola|barca|fondale
import sys
from zanzara import *
from zanzara import _n
from fumetto import salva
S3=400.   # la cornice e' un quadrato 3x3: angoli e lati da 400, i lati si ripetono
# ═══ LA CORNICE DI PIZZO
BP,RP=190.,46.6   # dove nasce il pizzo; con questa curva l'angolo e' lungo quanto un lato: gli smerli cadono sempre pari
def giro(b,r,n=22):   # il quadrato con gli angoli tondi, a distanza b dal bordo
    Q=[]
    for cx_,cy,a0 in((b+r,b+r,180),(1200-b-r,b+r,270),(1200-b-r,1200-b-r,0),(b+r,1200-b-r,90)):Q+=[(cx_+r*math.cos(math.radians(a0+90*i/n)),cy+r*math.sin(math.radians(a0+90*i/n))) for i in range(n+1)]
    return Q
def striscia_(b,r):   # distanza dal giro (positiva verso fuori) e strada fatta lungo il giro, misurata dal centro del lato alto
    x,y=np.abs(XX-600),np.abs(YY-600);h=600-b;q=np.maximum(0,x-(h-r)),np.maximum(0,y-(h-r));D=np.hypot(*q)+np.minimum(np.maximum(x,y)-(h-r),0)-r
    an=np.arctan2(q[0],np.maximum(q[1],1e-6));alto=y>=x;s=np.where((x<=h-r)&(y>=x),x,np.where((y<=h-r)&(x>y),2*(h-r)+r*np.pi/2-y,(h-r)+r*an));return D,s
def pizzo():
    D,s=striscia_(BP,RP);p_=200.;h=168.;a=s/p_;f=np.mod(a+.5,1)-.5   # uno smerlo al centro di ogni lato
    orl=h*(.72+.28*np.sqrt(np.clip(1-(2*f)**2,0,1)));m=np.clip((orl-D)/1.+.5,0,1)*np.clip(D+14,0,1)
    x=s;re=S3/12;X,Y=np.abs(XX-600),np.abs(YY-600);ang=sm(-.02,.02,np.minimum(X,Y)/410-.80);l=np.minimum(np.abs(np.sin(np.pi*(X+Y)/re)),np.abs(np.sin(np.pi*(X-Y)/re)));bu=sm(.30,.52,l)*sm(h*.10,h*.17,D)*sm(15,23,orl-D)
    cy=h*.55;ax,ay=X-472,Y-472;r_=np.where(ang>.5,np.hypot(ax,ay),np.hypot(f*p_,D-cy));an=np.where(ang>.5,np.arctan2(ay,ax)+.26,np.arctan2(D-cy,f*p_));k=np.where(ang>.5,40,47);bu=np.where(r_<k+9,0,bu);pet=.5+.5*np.cos(an*6);bu=np.maximum(bu,sm(.30,.62,pet)*sm(k,k-7,r_)*sm(k*.34,k*.34+7,r_))   # la rosetta a sei petali
    g=np.abs(np.mod(a,1)-.5);z=np.where(ang>.5,99,np.hypot(g*p_,D-h*.34));bu=np.where(z<21,0,bu);bu=np.maximum(bu,sm(13,8,z))   # un occhiello tra uno smerlo e l'altro
    or_=orl-D;oc=np.hypot((np.mod(np.arcsin(np.clip(2*f,-1,1))/np.pi*9+.5,1)-.5)*22,(or_-8));   # l'orlo a cordoncino
    fil=np.cos(2*np.pi*(X*.7+Y)/7.)*.9+np.cos(2*np.pi*(X*.7-Y)/7.)*.5
    H=(1-bu)*7+5*np.cos(2*np.pi*a)*sm(0,h*.8,D)+4.5*np.exp(-((or_-9)/6)**2)*(.8+.2*np.cos(2*np.pi*np.arcsin(np.clip(2*f,-1,1))*3.2))+5*np.exp(-((r_-k*.98)/5)**2)+6*np.exp(-(r_/13)**2)+4*np.exp(-((z-17)/4.5)**2)*(z<30)+fil*(1-bu)
    H=sfoca(H,1.2);p=fondi(('#f4ead0','#b5a690','#3a2a3c'),('#c8b088','#7c664c','#241624'),np.clip(.22+.30*rm_(60,31)+.45*sm(h*.35,0,D),0,1));C=rendi(H,m,p,base=.40,forza=.58,bagno=.10,luc=18,cavo=.030,viola=.30,seme=32,bo=.30,verde=.04)
    op=m*(1-bu*.95);n=np.clip(sfoca(op,3.4)*3.2,0,1)*sm(-6,2,D+6);s_=ombra(np.clip(op,0,1),7,12,8,.55)+immagine(np.zeros((N,N,3),np.float32)+esa(INK),np.clip(n*1.0,0,1)*np.clip(1-bu*.35,0,1)*m**.2*sm(.02,.25,sfoca(op,3.4)))+immagine(C,op)
    # il nastro di velluto, con due fili d'oro vecchio e le perline
    B=BP+58;d2,_=striscia_(B,RP*.7);w=62.;v=np.clip(w-np.abs(d2)+.5,0,1);u=np.clip(np.abs(d2)/w,0,1);Hn=np.sqrt(1-u*u*.92)*26+rm_(5,41)*.8+rm_(2,42)*.5+3.*np.cos(2*np.pi*s/100)*sm(.2,.9,u);Cn=velluto(Hn,v,('#7c5270','#34183a','#0c0512'),43,bo=.30);s_+=ombra(v,3,9,8,.6)+contorno(v,7,44)+immagine(Cn,v,1)
    for q in(-1,1):   # il filo ritorto
        e=d2-q*(w-15);mo=np.clip(8.5-np.abs(e)+.5,0,1);uu=np.clip(e/8.5,-1,1);Ho=np.sqrt(1-uu*uu)*9+2.6*np.cos(2*np.pi*(s+e*1.1)/12.5);s_+=ombra(mo,2,4,3,.6)+contorno(mo,2.6,45)+immagine(rendi(Ho,mo,('#f0cf86','#8a6232','#2a1620'),base=.36,forza=.62,bagno=.5,luc=22,seme=46,verde=0,bo=.2),mo,1)
    f5=np.mod(s/50.,1)-.5;rp=np.hypot(f5*50,d2);mp=np.clip(13.5-rp+.5,0,1);Hp=np.sqrt(np.clip(1-(rp/13.5)**2,0,1))*13.5;s_+=ombra(mp,3,6,4,.7)+contorno(mp,3.2,47)+immagine(rendi(Hp,mp,('#fffaf0','#c4b6bc','#4a3a58'),base=.42,forza=.56,bagno=.9,luc=30,seme=48,verde=0,bo=.1),mp,1)
    # agli angoli un granato nel suo castone
    x,y=600-np.abs(XX-600),600-np.abs(YY-600);cx_=cy_=246.;lx,ly=np.where(XX<600,XX-cx_,XX-(1200-cx_)),np.where(YY<600,YY-cy_,YY-(1200-cy_));r=np.hypot(lx,ly);t=np.arctan2(ly,lx);b1=112*(1+.045*np.cos(t*12));mc=np.clip(b1-r+.5,0,1);Hc=np.where(r>76,18*np.sqrt(np.clip(1-((r-94)/21)**2,0,1))+5*np.cos(t*12)*sm(84,104,r),0)+4*np.cos(t*36)*np.exp(-((r-80)/5)**2);s_+=ombra(mc,8,14,10,.7)+contorno(mc,8,49)+immagine(rendi(Hc,mc,('#f2cf88','#8c6236','#281420'),base=.34,forza=.64,bagno=.7,luc=24,seme=50,verde=0),mc,1)
    mg=np.clip(76-r+.5,0,1);fa=np.floor((t+np.pi)/(np.pi/4)+.5)*np.pi/4-np.pi;pl=np.cos(t-fa)*r;Hg=np.where(pl<34,40.,40-(pl-34)*.95)+6*np.sqrt(np.clip(1-(r/76)**2,0,1));Cg=rendi(sfoca(Hg,1.3),mg,('#ff6a64','#98162e','#1c0410'),base=.30,forza=.72,bagno=1.,luc=20,seme=51,verde=0,viola=.5);k=np.exp(-((lx-22)/30)**2-((ly-26)/24)**2);Cg=1-(1-Cg)*(1-k[...,None]*.75*esa('#ff7a5a'));k=np.exp(-((lx+24)/15)**4-((ly+27)/8)**4);Cg=1-(1-Cg)*(1-k[...,None]*.92*esa('#fff2ea'));s_+=ombra(mg,0,0,8,.8)+contorno(mg,5,52)+immagine(Cg,mg,1)
    return s_
# ═══ LA LUCCIOLA, vista da sopra: vola verso l'alto. giu = ali abbassate
def lucciola(giu=0):
    s='';sp=lambda P:[(1200-x,y) for x,y in P]
    for lato in(-1,1):   # le ali vere, trasparenti
        for a,L,W,se in((-24 if not giu else 14,430,190,71),(8 if not giu else 40,360,150,73)):s+=ala(600+lato*46,520,(-a if lato>0 else -180+a) if 0 else (-(a) if lato>0 else 180+a),L,W,se+lato,0,.05)
    if 1:
        P=[(600,560),(674,580),(700,660),(694,760),(664,860),(600,930),(536,860),(506,760),(500,660),(526,580)];m=masc(cr(P,True));H=gonfia(m,74,1200)
        for y in(640,712,784,850):solco(H,[(500,y-16),(550,y+6),(600,y+13),(650,y+6),(700,y-16)],7,13,0,.1,.1)
        k=sm(690,760,YY+10*np.cos((XX-600)/60));p=fondi(('#6a4a5c','#2a1626','#0c060e'),('#fbffb0','#dfe83a','#8a7a12'),k);C=rendi(H,m,p,base=.36,forza=.56,bagno=.5,luc=22,seme=75,verde=0);lu=(k*sm(.3,1.,sfoca(m,16)))[...,None];C=1-(1-C)*(1-lu*.80*esa('#fdff9a'));s+=posa(C,m,9,76)
    for lato in(-1,1):   # le elitre, aperte a V
        X=lambda P:[(600+lato*(x-600),y) for x,y in P];g=0 if not giu else 18;P=X([(606,430),(664,400),(730,420),(800+g,490),(850+g,590),(866+g,690),(836+g,716),(770,664),(700,590),(640,520)]);m=masc(cr(P,True));H=gonfia(m,46,900);solco(H,X([(640,450),(720,510),(790,590),(842,690)]),6,8,6,.2,.3);solco(H,X([(622,474),(690,548),(760,628),(820,696)]),4,5,0,.2,.3);p=fondi(('#8a6a7c','#3a2036','#10070f'),('#e0a24a','#7a3c1c','#241018'),sm(30,8,gonfia(m,46,900))*.7*sm(700,600,YY));s+=posa(rendi(H+rm_(6,77)*.8,m,p,base=.34,forza=.58,bagno=.8,luc=24,seme=78+lato,verde=0),m,9,79)
    P=[(600,300),(664,308),(716,350),(724,412),(690,452),(600,466),(510,452),(476,412),(484,350),(536,308)];m=masc(cr(P,True));H=gonfia(m,52,900);solco(H,[(600,312),(603,380),(600,458)],6,9,0,.2,.2);k=np.exp(-((np.abs(XX-600)-46)/26)**2-((YY-384)/34)**2);p=fondi(('#f0b85a','#a4521c','#32131a'),('#4a2434','#1c0c18','#080409'),k*1.2);s+=posa(rendi(H,m,p,base=.36,forza=.58,bagno=.7,luc=24,seme=81,verde=0),m,9,82)   # lo scudo, con le due macchie
    P=[(560,316),(556,274),(576,246),(600,240),(624,246),(644,274),(640,316)];m=masc(cr(P,True));H=gonfia(m,26,500);h2=posa(rendi(H,m,('#6a4c60','#2a1628','#0c060e'),base=.34,forza=.58,bagno=.6,seme=83,verde=0),m,7,84)
    for lato in(-1,1):   # occhi e antenne
        a=[(600+lato*22,254),(600+lato*58,200),(600+lato*110,166),(600+lato*168,160),(600+lato*206,186)];Ha,ma,ta,_=tubo_h(a,lambda t:15-8*t+3*abs(math.cos(t*math.pi*7)));s+=posa(rendi(np.maximum(Ha,0),ma,('#8a6a7c','#38203a','#10070f'),base=.36,forza=.56,bagno=.4,seme=85,verde=0),ma,6,86,None)
        mo=np.clip(24-np.hypot(XX-600-lato*44,YY-276)+.5,0,1);Ho=np.sqrt(np.clip(1-(np.hypot(XX-600-lato*44,YY-276)/24)**2,0,1))*24;h2+=posa(rendi(Ho,mo,('#e8f07a','#6a7a1c','#1a1c10'),base=.32,forza=.6,bagno=1.,luc=20,seme=87,verde=0),mo,5,88,None)
    return s+h2
# ═══ LA BARCA DI REMO, vista da lontano: controluce. Lui in piedi a poppa con la gola accesa, davanti i passeggeri: solo andata
GX,GY=846.,452.   # la gola
def lon(H,m,p,seme,k=1.,w=4,om=None,base=.17,giro_=1.,**q):   # pezzo lontano: quasi una sagoma, con l'orlo freddo della luna e quello caldo della lanterna
    H=riempi(H,m);C=luci(H,p,base=base,forza=.40,cavo=.030,bagno=.05,luc=14,viola=.16,seme=seme,grana=.008,**q);nx,ny,nz=normali(sfoca(H,2.2));dx,dy=GX-XX,GY+26-YY;r=np.hypot(dx,dy)+1;c=np.clip((nx*dx+ny*dy)/r*1.05+nz*.10,0,1)**1.2*np.exp(-(r/330)**1.3)*1.35*k;C=1-(1-C)*(1-np.clip(c,0,1)[...,None]*esa('#ffa63e'))
    b=np.clip((-nx*.5-ny*.85-.42)/.4,0,1)*.42*giro_;C=1-(1-C)*(1-b[...,None]*esa('#a8d0d8'));return posa(C,m,w,seme,om)
VE=('#5e7078','#24313a','#0a0f16');LE=('#6a6058','#2c2628','#0c0a10');RO=('#5a5e4a','#2c332c','#0c1013');CU=('#5e4458','#2c1c2e','#100a14')
def testa_r():   # Remo: testa larga da rospo, berretto di lana, la sacca della gola accesa
    s='';sac=[(806,424),(890,424),(908,452),(906,486),(884,512),(848,520),(812,512),(792,486),(788,452)];m=masc(cr(sac,True));H=gonfia(m,34,600)
    te=[(772,402),(764,372),(774,340),(792,318),(848,308),(904,318),(922,340),(932,372),(924,402),(908,424),(848,434),(788,424)];mt=masc(cr(te,True));Ht=gonfia(mt,34,600);solco(Ht,[(786,404),(816,395),(848,392),(880,395),(910,404)],5,14,0,.1,.1);bozza(Ht,806,352,20,13,10);bozza(Ht,890,352,20,13,10);solco(Ht,[(790,360),(806,366),(822,360)],4,8,0,.3,.3);solco(Ht,[(874,360),(890,366),(906,360)],4,8,0,.3,.3)
    p=('#fff6c8','#ffb23e','#8a3a10');k=np.exp(-np.hypot((XX-846)/54,(YY-474)/46)**2);C=rampa(p,np.clip(.30+.75*k-.06*rm_(9,140),0,1))
    s+=posa(C,m,4,141,None)
    s+=f'<g fill="#3a1206" opacity=".86"><path d="M812 500Q809 482 813 468L835 468Q839 482 836 500Q840 503 838 507L810 507Q808 503 812 500ZM816 497H832Q834 484 832 473H816Q814 484 816 497Z" fill-rule="evenodd"/><path d="M812 469L820 459H828L836 469ZM820 460Q818 450 824 448Q830 450 828 460H825Q826 453 824 452Q822 453 823 460ZM822.800 470H825.200V500H822.800Z"/></g><path d="M824 477Q829 486 824 494Q819 486 824 477Z" fill="#fffbe0"/>'
    for P,w in(([(884,512),(878,500),(873,484),(869,464)],7),([(884,506),(884,484),(882,460)],7),([(886,504),(892,486),(894,464)],6.6),([(880,506),(868,496),(860,484)],6.4)):s+=brush(P,w,.05,.45,'#4a1808',.55)   # la mano di chi e' rimasto dentro
    s+=lon(Ht+rm_(5,142)*.6,mt,RO,143,1.7,4,(2,5,5,.5),base=.20)
    s+=''.join(f'<ellipse cx="{x}" cy="357" rx="9" ry="4.600" fill="#ffc94a"/><ellipse cx="{x+1}" cy="357" rx="3.200" ry="4" fill="#160a0c"/>' for x in(806,890))
    be=[(770,338),(764,318),(776,300),(780,272),(806,246),(848,236),(890,246),(918,272),(922,300),(932,318),(926,338),(888,326),(848,322),(808,326)];m=masc(cr(be,True));H=gonfia(m,30,600);solco(H,[(776,304),(810,293),(848,290),(888,293),(922,304)],4,9,5,.1,.1);H+=np.cos(XX/3.4)*1.2;return s+lon(H,m,CU,144,1.1,4,(2,4,4,.5))
def ospite_(x,y,h,seme,gi=0):   # un passeggero: seduto, coperto, senza faccia
    X=lambda P:[(x+a*h*(1 if not gi else -1),y+b*h) for a,b in P];P=X([(-.30,0),(-.34,-.22),(-.29,-.46),(-.16,-.62),(-.13,-.76),(-.05,-.92),(.09,-.99),(.22,-.93),(.27,-.80),(.23,-.66),(.31,-.52),(.38,-.26),(.36,0)]);m=masc(cr(P,True));H=gonfia(m,h*.17,900)
    for Q,w,hh in((X([(-.10,-.56),(-.17,-.30),(-.18,0)]),5,9),(X([(.08,-.58),(.06,-.30),(.04,0)]),5,9),(X([(.22,-.54),(.24,-.28),(.22,0)]),5,8)):solco(H,Q,w,hh,5,.25,.05)
    q=np.hypot((XX-x-(.13 if not gi else -.13)*h)/(.085*h),(YY-y+.80*h)/(.115*h));H-=np.clip(1.15-q,0,1)*16;return lon(H+rm_(6,seme)*.5,m,VE,seme+1,1.,4,(4,8,8,.55),scuro=.45*sm(1.15,.7,q))
def barca():
    s=immagine(np.zeros((N,N,3),np.float32)+esa('#ff9a34'),np.clip(qq(GX,GY+20,250,220,.75)*.42,0,1))
    P=[(70,634),(58,604),(66,578),(88,574),(102,598),(124,630),(190,662),(330,686),(560,696),(800,692),(960,678),(1060,652),(1112,622),(1140,626),(1138,656),(1108,708),(1050,752),(960,782),(700,800),(420,798),(230,780),(136,734),(92,684)];m=masc(cr(P,True));H=gonfia(m,34,700)
    for q in range(3):solco(H,[(96+q*26+(1000-q*40)*t,650+q*38+math.sin(t*math.pi)*(56-q*8)) for t in np.linspace(0,1,9)],3.4,8,5,.05,.05)
    H+=np.cos((YY+rm_(60,151)*9)/3.4)*.7
    inn=[(118,640),(190,668),(330,692),(560,703),(800,699),(960,685),(1060,660),(1104,634),(1060,642),(960,664),(800,676),(560,680),(330,670),(190,648)]
    s+=lon(gonfia(masc(cr(inn,True)),8,200),masc(cr(inn,True)),('#2a2628','#100c12','#050407'),152,1.8,3)
    for i,(x,h,g) in enumerate(((286,176,0),(424,196,0),(566,186,1))):s+=ospite_(x,712,h,160+i*3,g)
    # Remo: il cappotto col bavero alto
    M=[(800,500),(772,470),(752,474),(744,520),(720,560),(706,620),(698,716),(800,726),(960,716),(988,708),(984,620),(970,560),(950,520),(944,474),(924,470),(896,500),(848,532)];mm=masc(cr(M,True));Hm=gonfia(mm,48,1100)
    for Q,w,h,l in(([(848,534),(850,620),(852,722)],6,14,0),([(774,476),(786,530),(836,560)],6,12,-6),([(922,476),(910,530),(862,560)],6,12,6),([(760,560),(748,640),(746,716)],8,14,8),([(944,560),(952,640),(950,712)],8,14,-8),([(800,600),(796,660),(800,722)],6,9,5),([(900,600),(906,660),(902,718)],6,9,-5)):solco(Hm,Q,w,h,l,.2,.08)
    s+=lon(Hm+rm_(6,170)*.6,mm,VE,171,1.,4,(6,8,9,.6))+testa_r()
    # il bastone con l'uncino, e la mano che lo stringe
    ba=[(1012,250),(1016,360),(1024,520),(1034,680),(1044,800)];Hr,mr,tr,_=tubo_h(ba,lambda t:12-2*t);s+=lon(np.maximum(Hr,0),mr,LE,172,1.2,4,(3,6,5,.5))
    un=[(1012,256),(1008,216),(1026,186),(1056,186),(1068,212),(1060,232)];Hr,mr,tr,_=tubo_h(un,lambda t:12-7*t);s+=lon(np.maximum(Hr,0),mr,('#a07a5a','#4a3430','#140c12'),173,1.2,4,None)
    br=[(936,536),(966,560),(996,556),(1018,528)];Hr,mr,tr,_=tubo_h(br,lambda t:42-19*t);s+=lon(np.maximum(Hr,0)+rm_(6,174)*.5,mr,VE,175,1.2,4,(4,7,6,.5))
    ma=np.zeros((N,N),np.float32);Hd=np.zeros((N,N),np.float32)
    for i,(y,l) in enumerate(((504,17),(515,19),(526,19),(537,16))):
        h,md,_a,_b=tubo_h([(1024+l,y+7),(1028,y),(1012,y+1),(1006,y+8)],lambda t:12-2.5*t);Hd=np.where(h>Hd,h,Hd);ma=np.maximum(ma,md);s+=lon(np.maximum(h,0),md,RO,180+i,1.8,3,(1,3,3,.5),base=.24)
    s+=lon(H,m,LE,153,.8,4,(0,-6,8,.4) if 0 else None)
    # la catena alla prua
    for i in range(6):s+=f'<ellipse cx="{74+i*3.4:.1f}" cy="{612+i*17}" rx="{(7,4)[i%2]}" ry="10" fill="none" stroke="{INK}" stroke-width="6.500"/><ellipse cx="{74+i*3.4:.1f}" cy="{612+i*17}" rx="{(7,4)[i%2]}" ry="10" fill="none" stroke="#6a5a56" stroke-width="2.800"/>'
    return s
# ═══ IL FONDO DEL PALOMBARO: alghe, e tra le alghe i colleghi che salutano. Luce poca, dall'alto
def lp(H,m,p,seme,w=4,om=None,base=.20,luce=1.,**q):
    H=riempi(H,m);C=luci(H,p,base=base,forza=.44,cavo=.034,bagno=.22,luc=18,viola=.10,seme=seme,grana=.008,**q);nx,ny,nz=normali(sfoca(H,1.8));b=np.clip((-ny-.30)/.5,0,1)*.50*luce;C=1-(1-C)*(1-b[...,None]*esa('#7fe0d8'));f=(sm(.35,1.,(YY-420)/780)*.55)[...,None];return posa(C*(1-f)+esa('#06161c')*f,m,w,seme,om)
KE=('#7a9a5a','#2c4a38','#081418');KD=('#3f6a62','#173238','#06121a');PM=('#a8bfa4','#4a6a66','#101c26')
def nastro_a(x,l,w,on,fa,seme,pal,h=9.,dx=0.):   # un nastro d'alga: orlo arricciato, una costola in mezzo
    P=[(x+dx*t+math.sin(t*math.pi*on+fa)*l*.055*(.3+t),1215-l*t) for t in np.linspace(0,1,14)];s_,d,t,z=lin(P,w+14,10);L=l;g=w*np.interp(t,[0,.12,.5,.85,1.],[.55,.85,1.,.62,0.]);g=g*(1+.16*np.sin(t*L/19+z*1.3+seme)+.06*np.sin(t*L/8.3+seme*2));mm=np.clip(g-d+.5,0,1);u=d/np.maximum(g,1);Hh=h*np.sqrt(np.clip(1-u*u,0,1))+3.5*np.exp(-(d/3.4)**2)+2.8*np.sin(t*L/9.5+z*1.3+seme)*sm(.35,1.,u)
    H=np.zeros((N,N),np.float32);m=H.copy();H[s_]=Hh;m[s_]=mm;return '' if m.max()<.5 else lp(H+rm_(7,seme)*.4,m,pal,seme+1,4,(5,6,8,.45))
def mano_f(x,y,k,ang,seme,flip=1,D=None,apri=1.,polso=None):   # una mano che sale dal fango: polso sottile, dita lunghe, un po' di pelle tra l'una e l'altra
    c,s_=math.cos(math.radians(ang)),math.sin(math.radians(ang));T=lambda a,b:(x+(a*flip*c-b*s_)*k,y+(a*flip*s_+b*c)*k)
    D=D or [([(-34,-86),(-52,-150),(-66,-206),(-70,-252)],25),([(-10,-98),(-16,-176),(-20,-240),(-16,-290)],27),([(16,-96),(24,-172),(32,-232),(44,-278)],26),([(38,-82),(58,-142),(76,-188),(96,-222)],22),([(-40,-26),(-78,-62),(-106,-104),(-116,-146)],28)]
    pr=[polso or ([(6,330),(4,200),(0,90),(0,0)],lambda t:62-10*t+16*sm(.7,1.,t))];Hp,mp,_a,_b=tubo_h([T(*q) for q in pr[0][0]],lambda t:pr[0][1](t)*k);H=np.maximum(Hp,0);m=mp
    pa=masc(cr([T(*q) for q in((-34,34),(-46,-20),(-46,-74),(-34,-104),(0,-112),(34,-102),(50,-74),(46,-16),(32,34))],True));Hq=gonfia(pa,24*k,500);H=np.where((pa>.01)|(mp>.01),somma(Hq,H,26*k),0);m=np.maximum(m,pa)
    for q in((-24,-10),(-3,-14),(18,-12)):solco(H,[T(q[0],q[1]-78),T(q[0]*.6,q[1]-20),T(q[0]*.4,q[1]+30)],4*k,3.6*k,3,.3,.4)
    ug=''
    for i,(P,w) in enumerate(D):
        P=[T(*q) for q in P];f=lambda t:w*k*(1-.30*t)*(.84+.22*math.exp(-((t-.42)/.09)**2)+.16*math.exp(-((t-.74)/.07)**2))
        h,md,tt,u=tubo_h(P,f);h=np.maximum(h,0);H=np.where(md>.01,np.where(m>.01,somma(h,H,9*k),h),H);m=np.maximum(m,md)
        for a in(.42,.74):
            e=at(cr(P,False),a);e2=at(cr(P,False),min(1,a+.04));nx_,ny_=-(e2[1]-e[1]),e2[0]-e[0];l=math.hypot(nx_,ny_) or 1;nx_/=l;ny_/=l
            for o in(-5,2,8):solco(H,[(e[0]+(e2[0]-e[0])/l*o*k*0+nx_*w*k*.30-ny_*o*k*-1*0+(e2[0]-e[0])/max(l,1)*o*k,e[1]+ny_*w*k*.30+(e2[1]-e[1])/max(l,1)*o*k),(e[0]-nx_*w*k*.30+(e2[0]-e[0])/max(l,1)*o*k,e[1]-ny_*w*k*.30+(e2[1]-e[1])/max(l,1)*o*k)],1.9*k,2.6*k,0,.3,.3)
        a,b=at(cr(P,False),.93),at(cr(P,False),1.);dx,dy=b[0]-a[0],b[1]-a[1];l=math.hypot(dx,dy) or 1;dx/=l;dy/=l;g=w*k*.30;U=[(a[0]-dy*g,a[1]+dx*g),(b[0]-dy*g*.9+dx*6*k,b[1]+dx*g*.9+dy*6*k),(b[0]+dx*26*k,b[1]+dy*26*k),(b[0]+dy*g*.9+dx*6*k,b[1]-dx*g*.9+dy*6*k),(a[0]+dy*g,a[1]-dx*g)];mu=masc(cr(U,True));ug+=lp(gonfia(mu,7*k,120,3),mu,('#8a8478','#3a3038','#100c14'),seme+20+i,3)
    H=sfoca(H,1.1);return lp(H+rm_(5,seme)*.6*k,m,PM,seme+2,4,(6,8,8,.5),base=.24)+ug
DIE=((70,520,20,2.1,.4,30),(250,690,22,2.4,2.,-20),(470,470,18,2.,1.1,26),(680,610,22,2.5,3.2,-30),(900,500,19,2.2,.2,24),(1130,660,22,2.3,1.6,-26));DAV=((20,360,26,2.2,1.,-10),(160,450,28,2.3,2.8,34),(300,250,24,1.8,.3,-22),(540,400,28,2.4,1.9,-30),(640,230,22,1.8,3.4,20),(820,430,28,2.3,.7,32),(1000,300,26,2.,2.4,-24))
def file_(L,se,pal,h):   # la fila si ripete: chi esce da un lato rientra dall'altro
    s=''
    for i,(x,l,w,on,fa,dx) in enumerate(L):
        for k in(-1200,0,1200):
            if -90<x+k<1290:s+=nastro_a(x+k,l,w,on,fa,se+i*3,pal,h,dx)
    return s
def fondo_d():return file_(DIE,200,KD,7)
def fondo_a():   # davanti, col fango che si mangia i piedi di tutto
    y=1130+18*np.sin(XX/1200*2*np.pi*2+1)+9*np.sin(XX/1200*2*np.pi*5);u=(XX/1200*2*np.pi);r=sum(np.sin(u*a_+YY/b_+c_) for a_,b_,c_ in((9,31.,1.),(14,-23.,2.),(23,17.,4.),(31,-13.,.5),(44,11.,3.)))/2.2;k=np.clip((YY-y)/26+.18*r,0,1)
    return file_(DAV,300,KE,9)+immagine(np.zeros((N,N,3),np.float32)+rampa(('#2a4a48','#10262c','#050d12'),np.clip(.55-(YY-y)/120+.07*r,0,1)),k)
CHI_=[([(-34,-86),(-56,-140),(-60,-186),(-42,-214)],25),([(-10,-98),(-18,-170),(-14,-222),(8,-246)],27),([(16,-96),(24,-166),(36,-212),(60,-226)],26),([(38,-82),(60,-134),(80,-168),(104,-178)],22),([(-40,-26),(-80,-56),(-112,-78),(-138,-82)],28)]
def mani():return mano_f(230,760,1.,-2,240)+mano_f(640,760,1.,4,250,-1,CHI_)+mano_f(1000,760,1.,3,260,-1,[([(-34,-86),(-50,-146),(-58,-200),(-54,-244)],25),([(-10,-98),(-12,-176),(-10,-242),(0,-292)],27),([(16,-96),(30,-160),(52,-196),(78,-190)],26),([(38,-82),(62,-128),(86,-146),(104,-126)],22),([(-40,-26),(-76,-66),(-98,-112),(-100,-156)],28)])
def pesce_g():   # qualcosa di grosso che passa lontano, e non ha fretta
    P=[(74,574),(96,540),(150,512),(230,490),(330,474),(440,464),(560,466),(690,482),(830,514),(960,552),(1060,586),(1110,600),(1060,618),(950,626),(820,634),(690,654),(560,676),(440,688),(330,684),(230,668),(150,644),(96,614)];m=masc(cr(P,True));H=gonfia(m,58,1100);s=''
    co=[(1050,598),(1096,560),(1150,512),(1176,498),(1160,560),(1146,604),(1166,660),(1180,712),(1140,690),(1090,640)];mc=masc(cr(co,True));Hc=gonfia(mc,14,300)
    for i in range(9):solco(Hc,[(1070,600+(i-4)*4),(1110,600+(i-4)*13),(1170,602+(i-4)*25)],2.4,4,0,.2,.2)
    s+=lp(Hc,mc,KD,400,4)
    for Q,q in(([(400,486),(440,410),(520,372),(600,376),(590,420),(640,486)],1),([(420,640),(450,700),(520,748),(560,742),(540,690),(570,646)],-1),([(760,622),(790,672),(850,700),(866,688),(850,628)],-1)):
        mf=masc(cr(Q,True));Hf=gonfia(mf,14,300);cx_=sum(a for a,_ in Q[:1]+Q[-1:])/2;cy=Q[0][1]
        for i in range(8):t=i/7;solco(Hf,[(Q[0][0]+(Q[-1][0]-Q[0][0])*t,cy),(Q[2][0]+(Q[4][0]-Q[2][0])*t,Q[2][1])],2.4,4,0,.1,.2)
        s+=lp(Hf,mf,KD,410+int(cy)%9,4)
    solco(H,[(76,582),(110,574),(160,582),(214,606),(262,642)],7,26,9,.02,.25);solco(H,[(262,612),(284,640),(286,668)],5,9,5,.3,.3);solco(H,[(120,536),(150,548),(186,546)],5,8,0,.3,.3);solco(H,[(330,500),(352,560),(334,630)],7,14,8,.2,.2);solco(H,[(356,512),(374,562),(360,620)],4,8,4,.2,.2)
    for i in range(5):solco(H,[(420+i*4,604-i*22),(700,596-i*20),(960,600-i*8)],2.2,2.6,0,.2,.4)
    H+=sm(.5,1.,rm_(16,420))*2;p=fondi(('#6f9a92','#234650','#081820'),('#9ab09a','#54706c','#16262c'),sm(570,640,YY));s+=lp(H+rm_(5,421)*.7,m,p,422,5)
    d=np.hypot((XX-196)/1.15,YY-530);mo=np.clip(9.5-d+.5,0,1);s+=posa(rampa(('#f4f8e0','#b8ccb0','#4a6a60'),np.clip(1-d/13,0,1)),mo,4,423,None)
    s+=''.join(brush([(x,y),(x+dx,y+l)],4.6,.05,.8,'#cfd8c0',.8) for x,y,dx,l in((92,580,2,12),(108,577,1,15),(126,578,2,11),(146,582,0,16),(168,589,1,12),(190,599,-1,15),(212,609,0,11)))   # denti piccoli, tanti
    for Q,w in(([(110,540),(70,500),(52,440),(18,408)],13),([(150,632),(120,700),(128,770),(98,820)],12),([(196,652),(190,710),(214,768),(204,816)],9)):Hb,mb,_a,_b=tubo_h(Q,lambda t:w*(1-.85*t)+1.5);s+=lp(np.maximum(Hb,0),mb,KD,430+w,3)   # i barbigli
    return s
PEZ={'fondo-d':fondo_d,'fondo-a':fondo_a,'mani':mani,'pesce':pesce_g,'barca':barca,'pizzo':pizzo,'lucciola':lucciola,'lucciola2':lambda:lucciola(1)}
# dai disegni ai file del gioco: python3 premi.py esporta cartella/
def esporta(S):
    from PIL import Image
    A=lambda n:Image.open(f'strati/pr-{n}.png').convert('RGBA');L=Image.LANCZOS
    a=np.asarray(A('pizzo'),np.float32).copy()   # i lati si ripetono: la fine di ogni lato sfuma nell'inizio
    k=np.linspace(0,1,60)[None,:,None];pm=a.copy();pm[...,:3]*=pm[...,3:]/255
    for q in(0,800):r=np.s_[q:q+400,740:800];t=np.s_[q:q+400,340:400];pm[r]=pm[r]*(1-k)+pm[t]*k
    pm=pm.transpose(1,0,2)
    for q in(0,800):r=np.s_[q:q+400,740:800];t=np.s_[q:q+400,340:400];pm[r]=pm[r]*(1-k)+pm[t]*k
    pm=pm.transpose(1,0,2);pm[...,:3]=np.where(pm[...,3:]>0,pm[...,:3]*255/np.maximum(pm[...,3:],1e-3),0);Image.fromarray(np.clip(pm,0,255).astype('uint8'),'RGBA').resize((288,288),L).save(S+'pr-pizzo.webp',quality=90,method=6)
    o=Image.new('RGBA',(288,144))
    for i,n in enumerate(('lucciola','lucciola2')):o.paste(A(n).crop((130,130,1070,1070)).resize((144,144),L),(i*144,0))
    o.save(S+'pr-lucciola.webp',quality=90,method=6)
    b=np.asarray(A('barca').crop((20,150,1200,830)).resize((708,408),L),np.float32).copy()   # l'alone si spegne prima del bordo, la barca resta piena
    y,x=np.mgrid[:408,:708];d=np.clip(np.minimum(np.minimum(x,707-x)/110,np.minimum(y,407-y)/70),0,1);d=d*d*(3-2*d);q=np.clip((b[...,3]/255-.45)/.4,0,1);b[...,3]*=d+(1-d)*q
    Image.fromarray(b.astype('uint8'),'RGBA').save(S+'pr-barca.webp',quality=86,method=6)
    A('fondo-d').crop((0,500,1200,1200)).resize((960,560),L).save(S+'pr-fondo-d.webp',quality=82,method=6)
    A('fondo-a').crop((0,700,1200,1200)).resize((960,400),L).save(S+'pr-fondo-a.webp',quality=84,method=6)
    o=Image.new('RGBA',(840,480));m=A('mani')
    for i,x in enumerate((230,640,1000)):o.paste(m.crop((x-175,430,x+175,1030)).resize((280,480),L),(i*280,0))
    o.save(S+'pr-mani.webp',quality=86,method=6);A('pesce').crop((0,350,1200,840)).resize((720,294),L).save(S+'pr-pesce.webp',quality=82,method=6)
if __name__=='__main__':
    if sys.argv[1]=='esporta':esporta(sys.argv[2])
    else:
        for n in sys.argv[1:] if sys.argv[1]!='tutti' else PEZ:random.seed(1500);salva(f'strati/pr-{n}.svg',1200,1200,PEZ[n]())
