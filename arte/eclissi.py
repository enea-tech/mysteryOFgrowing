# Donna Eclissi (Luna Storta): la vedova del Sole. Il velo del lutto non e' stoffa: e' ombra viva, e le mangia la faccia a morsi. Il pizzo dell'orlo sono denti.
# Le resta la fede: un'eclisse piccola, ancora accesa. Tutta la luce calda viene da li'; finche' ci tiene la mano, l'ombra non scende. I capelli, senza peso, sono la corona. python3 eclissi.py [pezzi] -> strati/eclissi.svg
import sys
from crateria import *
import ottavio,luna_pezzi,ilpalombaro as pb,cosimo as co
from cosimo import scur,ga_,stoffa,LETT,CEN,LOGO,POLV
random.seed(41);Q.seed(17)
def ombra(m,dx,dy,s,k=.62):   # come quella del rilievo, ma puo' andare anche a sinistra: la fede sta a destra
    o=np.pad(sfoca(m,s),((dy,0),(max(dx,0),max(-dx,0))),mode='edge')[:N,max(-dx,0):][:,:N]*k;return immagine(np.zeros((N,N,3),np.float32)+esa('#0c0514'),o)
def posa(C,m,w=9,seme=1,omb=(8,14,10,.6)):return (ombra(m,*omb) if omb else '')+contorno(m,w,seme)+immagine(C,m,1)
INC=5.;PV=(607,650);_c,_s=math.cos(math.radians(INC)),math.sin(math.radians(INC))
gir=lambda P:[(PV[0]+(x-PV[0])*_c-(y-PV[1])*_s,PV[1]+(x-PV[0])*_s+(y-PV[1])*_c) for x,y in P]   # dalla testa dritta al foglio
rig=lambda P:[(PV[0]+(x-PV[0])*_c+(y-PV[1])*_s,PV[1]-(x-PV[0])*_s+(y-PV[1])*_c) for x,y in P]
gira=lambda s:f'<g transform="rotate({INC} {PV[0]} {PV[1]})">{s}</g>'
NOTTE=('#6a6592','#1b1730','#050309');LUTTO=('#a08aa0','#54405a','#170e20');ARG=('#e8e8f4','#a4a4c4','#3a3858')
# ═══ LA LUCE: la fede. Punto piu' chiaro del disegno, cala con la distanza
FE=(753,608);FT=rig([FE])[0]
def cala(D,r0=40.,l=260.,e=1.25):return np.exp(-(np.maximum(0,D-r0)/l)**e)
def scalda(C,e,v):
    e=np.clip(e,0,1.7)[...,None];v=v[...,None];col=esa('#ff7e2a')*(1-v)+esa('#ffcf70')*v;col=col*(1-np.clip(e-.75,0,.6))+esa('#fff4cc')*np.clip(e-.75,0,.6);return 1-(1-C)*(1-np.clip(col*np.clip(e,0,1),0,1))
def rendi(H,m,p,base=.29,forza=.64,lampo=1.3,zl=95.,r0=40.,l=260.,bagno=.08,luc=20,cavo=.040,viola=.26,seme=1,copre=None,alb=.80,scuro=None,L=FE):   # luna fredda dall'alto a sinistra, la fede calda dal basso a destra
    H=riempi(H,m);C=luci(H,p,base=base,forza=forza,cavo=cavo,seme=seme,viola=viola,bagno=bagno,luc=luc,scuro=scuro);nx,ny,nz=normali(sfoca(H,1.6));lx,ly=L[0]-XX,L[1]-YY;D=np.hypot(lx,ly);K=np.clip((nx*lx+ny*ly+nz*zl)/np.sqrt(D*D+zl*zl)+.02,0,1)*cala(D,r0,l)*lampo;K=K*(1-np.clip((sfoca(H,6)-H)*.05,0,.6))
    if copre is not None:K=K*(1-copre)
    A=rampa(p,np.zeros((N,N),np.float32)+alb);lm=A.max(-1,keepdims=True);A=(.30+.70*A/np.maximum(lm,.2))*(.22+.78*np.clip((lm-.18)/.50,0,1));C2=scalda(C,K*1.2,cala(D,20,170));return np.clip(C+(C2-C)*A,0,1)
# ═══ I CAPELLI: argento, fini, dritti in fuori come la corona attorno al Sole coperto. Sulla Luna non pesano niente
TO0=('#1a1730','#2c2846','#454068','#5f5a84','#7c78a2');TO1=('#252240','#4a4670','#7a78a0','#a8a8c8','#d4d4e8','#f6f6fc')
CH=(600,392)
LOB=(-43,-31,-20,-7,3,17,27,41,52,67,78,92,103,117,128,142,152,166,177,190,200,213,224)   # i pennacchi della corona: lunghi ai fianchi, corti ai poli
def lung(a):c=abs(math.cos(a));return 72+196*c**1.7+18*math.sin(a*7+1)+12*math.sin(a*13)
def ciocca(R,a,L_,hw,n,toni,buio=0.,lw=1.45,scap=3):   # partono larghi da sotto il velo e si stringono in punta, come le correnti della corona
    cu=R.uniform(-.13,.13);lu=.5+.5*math.cos(a-2.2);r0=212.;fz=R.uniform(0,6.3)
    def filo(u,l,dv=0.,on=0.):
        e=a+cu+u*hw*.34+dv;P=[]
        for i in range(9):t=i/8*l;g=(a+u*hw)*(1-t**.95)+e*t**.95+(.030+.030*t)*math.sin(t*5.2+fz)+on*math.sin(t*6+fz)*t;ra=r0+(54+L_)*t;P.append((CH[0]+ra*math.cos(g),CH[1]-ra*math.sin(g)*.985))
        return P
    s=''.join(brush(filo(R.uniform(-1.15,1.15),R.uniform(.30,.62)),R.uniform(4.5,7.5),.02,.85,toni[0],.9,j=.03,mn=.03) for _ in range(26))   # il fondo
    for j in range(n):
        u=R.gauss(0,.52);l=max(.30,1-.42*abs(u)**1.2)*R.uniform(.55,1.03);v=.36+.44*lu-.26*min(1.6,u*u)+R.uniform(-.30,.26)-buio+(.12*(u if math.cos(a)<0 else -u));k=min(len(toni)-1,max(1,int(round(v*(len(toni)-1)))));s+=brush(filo(u,l,R.uniform(-.030,.030)*l,R.uniform(-.030,.030)),lw*R.uniform(.65,1.35),.03,.85,INK if R.random()<.13 else toni[k],R.uniform(.8,1.),j=.02,mn=.06)
    for _ in range(scap):s+=brush(filo(R.uniform(-1.2,1.2),R.uniform(.88,1.04),R.uniform(-.16,.16),R.uniform(-.06,.06)),1.05,.05,.8,R.choice(toni[2:]),.8,j=.02,mn=.08)
    return s
def capelli():
    R=random.Random(61);s=''
    for i in sorted(range(len(LOB)-1),key=lambda i:R.random()):a=math.radians((LOB[i]+LOB[i+1])/2);s+=ciocca(R,a,lung(a)*R.uniform(.66,.86),.17,60,TO0,.05,scap=1)
    for i in sorted(range(len(LOB)),key=lambda i:R.random()):a=math.radians(LOB[i]);s+=ciocca(R,a,lung(a)*R.uniform(.86,1.14),.150,105,TO1)
    D=np.hypot(XX-CH[0],YY-CH[1]);om=sm(326,262,D)*(YY<760);return s+immagine(np.zeros((N,N,3),np.float32)+esa('#0a0714'),om*.80*sm(210,225,D))
# ═══ IL VOLTO: pietra lunare anche lei, ma tenuta bene. Zigomi, naso lungo, labbra da lutto
VOL=cr([(607,176),(672,184),(722,212),(754,262),(765,326),(762,388),(766,440),(754,498),(730,556),(696,606),(656,640),(608,653),(562,642),(522,608),(490,558),(464,498),(450,440),(454,388),(451,326),(462,262),(494,212),(542,184)],True,6)
OC=(521,396);OM=(700,384)
BI=[(606,190),(626,226),(638,276),(635,330),(641,384),(660,428),(696,458),(740,468)]   # il labbro dell'ombra
_B=cr(BI,False,20)
def sul(t):x,y=at(_B,t);x1,y1=at(_B,min(1,t+.01));x0,y0=at(_B,max(0,t-.01));return x,y,math.atan2(y1-y0,x1-x0)+math.pi/2   # punto sull'orlo e verso della pietra
MOR=[(*sul(t)[:2],q) for t,q in((.10,12),(.21,15),(.33,18),(.44,15),(.55,18),(.65,15),(.75,17),(.85,15),(.94,13))]
PIEG=([(486,262),(530,252),(570,256),(604,264),(640,258)],5.6,13,6),([(496,290),(534,280),(574,282),(604,290)],4.6,10,5),([(597,318),(590,340),(594,364)],5.6,14,-5),([(617,320),(623,342),(620,364)],5,12,5),\
     ([(568,424),(546,440),(512,444),(478,430)],6.2,15,-8),([(556,448),(528,462),(494,456)],4.6,10,-6),([(462,392),(452,384),(446,372)],4.4,9,-4),([(464,404),(452,404),(444,398)],4.2,9,-4),([(466,416),(454,422),(448,424)],4.,8,-4),\
     ([(574,488),(548,510),(532,544),(528,578)],6.6,19,10),([(640,488),(664,510),(680,544),(684,578)],6.6,19,-10),([(544,574),(536,596),(540,616)],5,12,5),([(472,470),(486,512),(506,556)],6.,16,8),([(572,596),(607,588),(640,596)],5,10,-5)
CRA=((588,226,12,.8),(500,234,8,.8),(552,598,5.4,.95),(484,478,6,.8),(640,284,7,.85),(470,346,6,.8))
BOC=[(553,566),(572,560),(592,556),(607,560),(622,556),(642,560),(661,566)]
_f=None
def morso_t():   # il morso, nella testa dritta
    m=masc(_B+[(800,474),(860,400),(860,170),(606,150)])
    for x,y,r in MOR:m=np.maximum(m,np.clip(r-np.hypot(XX-x,YY-y)+.5,0,1))
    return m
def forma():
    global _f
    if _f is not None:return _f
    mt=masc(VOL);H=np.where(mt>.02,gonfia(mt,132,2200),0).astype(np.float32);V=np.zeros((N,N),np.float32)
    for v,(x,y) in zip((1,-1),(OC,(693,396))):
        X=lambda a:a if v>0 else 1214-a
        bozza(V,X(512),342,70,17,30,-9*v,2.4);bozza(V,X(462),366,26,18,16,34*v);bozza(V,x,y-6,62,40,-58,0,2.5);bozza(V,x,y,50,31,32,0,2.6);bozza(V,X(488),470,46,24,46,-26*v,2.3);bozza(V,X(504),540,30,52,-42,20*v,2.2);bozza(V,X(462),330,18,46,-24);bozza(V,X(556),236,50,38,10)
    Hq,mq,tq,uq=tubo_h([(606,330),(610,372),(603,420),(602,456),(607,498)],lambda t:float(np.interp(t,[0,.3,.5,.75,1],[30,32,40,46,44])),1.)
    V+=np.where(mq>.01,np.clip(1-uq*uq,0,1)**1.3*np.interp(tq,[0,.2,.42,.62,.85,1],[8,30,48,52,62,40]),0);bozza(V,606,496,21,20,50,0,2.4);bozza(V,580,486,13,13,24,0,2.4);bozza(V,633,486,13,13,24,0,2.4)
    bozza(V,607,622,44,22,30,0,2.3);bozza(V,607,592,34,9,-12);bozza(V,607,528,10,16,-7)
    for q,w,h in(([(553,564),(578,552),(596,547),(607,551),(618,547),(636,552),(661,564)],19,13),([(564,570),(588,576),(607,578),(626,576),(650,570)],24,20)):s,d,t,z=lin(q,30);V[s]+=h*np.exp(-(d/(w*.52))**2)*punta(t,.3,.3)
    for q,w,h,l in PIEG:solco(V,q,w,h,l,.15,.30)
    solco(V,BOC,4.8,22,0,.22,.22);solco(V,[(554,564),(544,574),(541,588)],4.4,11,0,.4,.5);solco(V,[(660,564),(670,574),(673,588)],4.4,11,0,.4,.5)
    solco(V,[(520,428),(516,462),(510,504),(512,560)],4.6,7,0,.2,.4)   # il solco delle lacrime
    H=H+V*sm(.3,1,sfoca(mt,5))
    for x,y,a,k in CRA:q=np.maximum(0,np.hypot((XX-x)/a,(YY-y)/(a*k))+rm_(7,int(x))*.05);H+=-a*.62*np.clip(1-q**2.4,0,1)+a*.32*np.exp(-((q-1.14)/.20)**2)
    mo=morso_t();q=sfoca(mo,7)+rm_(5,7010)*.03;H=H+7*np.exp(-((q-.12)/.07)**2)-26*sm(.16,.5,q)
    H=riempi(H,mt)+(rm_(26,7011)*2.6+rm_(9,7012)*1.6+rm_(3.2,7013)*.9)*mt;_f=(H,mt,mo,q);return _f
def volto():
    H,m,mo,q=forma();p=fondi(SASSO,OLIVA,np.clip(.26+.40*rm_(56,7020)+.25*sm(420,620,YY),0,1));p=fondi(p,('#8f90ac','#4a4868','#14122a'),sm(.5,1.1,rm_(40,7021)+.3*rm_(11,7022))*.42);p=fondi(p,CARNE,np.clip(.42*ga_(OC[0],OC[1]+8,62,38)+.40*ga_(606,488,34,24)+.36*ga_(486,470,40,28)+.2*ga_(728,470,40,28),0,.6))
    p=fondi(p,('#6a5478','#2e2040','#0e0818'),np.clip(.80*ga_(OC[0]-2,OC[1]-20,58,26,1.3)+.34*ga_(OC[0],OC[1]+22,50,16,1.2),0,.82))   # ombretto da lutto, sbavato
    lb=np.zeros((N,N),np.float32)
    for P,w in(([(556,562),(578,553),(596,549),(607,553),(618,549),(636,553),(658,562)],15),([(564,568),(588,574),(607,576),(626,574),(650,568)],22)):s,d,t,z=lin(P,20);lb[s]=np.maximum(lb[s],np.clip(w*.5*punta(t,.35,.35)**.7-d+.6,0,1))
    p=fondi(p,('#6e4058','#321428','#10060e'),sfoca(lb,.8)*np.clip(.92+.12*rm_(3,7024),0,1))
    s_,d,t,z=lin([(520,428),(516,462),(510,504),(512,560),(518,600)],16);la=np.zeros((N,N),np.float32);la[s_]=np.exp(-(d/(6.5-3*t))**2)*punta(t,.1,.5);p=fondi(p,('#f2ecdc','#b4a8a4','#4a4050'),np.clip(la*(.8+.3*rm_(4,7025)),0,.8))   # il calcare che lasciano le lacrime
    ro=sm(.05,.13,q)*(1-sm(.5,.8,q));p=fondi(p,('#f4ead4','#b09a8c','#44303c'),np.clip(ro*(.9+.25*rm_(3,7026)),0,.95));H=H+ro*rm_(2.2,7027)*1.8
    bu=.60*ga_(OC[0],OC[1]-26,66,22,1.3)+.38*ga_(504,536,28,54)+.36*ga_(606,522,42,9)+.34*ga_(456,336,18,46)+.45*sm(236,196,YY+rm_(20,7028)*4)+.30*sm(474,452,XX)*sm(300,360,YY)
    C=rendi(H,m,p,base=.31,forza=.68,seme=7029,lampo=1.55,l=300,zl=120,L=FT,copre=np.clip(.62*ga_(OC[0],OC[1]-24,56,18,1.4),0,.8));C=C+(1-C)*(.22*ga_(601,420,9,44)+.14*ga_(560,230,80,24)+.12*ga_(488,462,30,14))[...,None]*esa('#dcd8ec');C=scur(C,bu,.84);return posa(C,m,7,7030,(6,12,14,.6))
def segni():
    R=random.Random(7);s=''
    for q,w,h,l in PIEG[2:]:s+=brush(q,w*1.05,.2,.45,INK,.93)
    s+=shape([(618,503),(628,498),(636,501),(632,507),(622,509)],'#0c050c')+shape([(594,503),(584,498),(576,501),(580,507),(590,509)],'#0c050c')+brush([(586,500),(594,512),(607,518),(620,512),(628,499)],5.2,.25,.25)+brush([(642,474),(650,486),(645,499),(635,505)],5.4,.2,.3)+brush([(570,474),(563,487),(568,500),(577,505)],5.4,.2,.35)+brush([(603,526),(602,538)],2.8,.1,.7)+brush([(613,526),(614,538)],2.8,.1,.7)+brush([(620,360),(622,392),(626,424),(634,456)],4.4,.6,.2,INK,.9)+brush([(592,398),(588,414),(585,436)],3,.6,.4,INK,.75)
    for j in range(11):y=368+j*7.6+R.uniform(-2,2);x=float(np.interp(y,[360,392,424,456],[620,622,626,634]))-1;l=R.uniform(5,17);s+=brush([(x,y),(x-l*.5,y+2.2),(x-l,y+2.6)],2.7,.03,.9,INK,.8)
    s+=brush(BOC,6.8,.10,.10,INK,.97)+brush([(556,563),(546,573),(541,588)],5.6,.03,.6)+brush([(658,563),(668,573),(673,588)],5.6,.03,.6)+brush([(582,589),(607,592),(632,589)],3.8,.3,.3,INK,.8)
    for x in(563,574,590,598,617,629,643,654):y=float(np.interp(x,*zip(*BOC)));e=R.uniform(-3,3)+(x-607)*.07;s+=(brush([(x+e*.8,y-14),(x+e*1.4,y-19),(x+e*2.2,y-R.uniform(21,30))],2.1,.3,.8,INK,.7) if R.random()<.66 else '')+brush([(x,y-1),(x+e*.4,y-5),(x+e*.6,y-10)],1.9,.05,.85,INK,.8)+(brush([(x,y+3),(x+e*.4,y+9),(x+e*.8,y+R.uniform(12,17))],1.9,.05,.85,INK,.75) if R.random()<.8 else '')
    for j in range(17):t=j/16;x,y=470+30*t,486+84*t;l=28*R.uniform(.7,1.3);s+=brush([(x,y),(x+l*.5,y+l*.2),(x+l,y+l*.36)],3.6,.05,.85,INK,.86)   # la guancia
    sx=sorted((y,x) for x,y in VOL if x<560 and 230<y<640);ys,xs=zip(*sx)
    for j in range(34):
        y=250+j*11.4;x=float(np.interp(y,ys,xs))+12;l=R.uniform(10,22)
        if 372<y<430:continue
        s+=brush([(x,y),(x+l*.5,y+3),(x+l,y+6)],3.2,.03,.9,INK,.82)
    x,y=OC   # palpebra: la piega e l'ombra
    s+=brush([(x-46,y-34),(x-8,y-44),(x+30,y-38),(x+52,y-18)],4,.3,.5,INK,.85)
    for j in range(12):t=j/11;a=x+50-t*40;b=y-14-20*t;l=R.uniform(9,16);s+=brush([(a,b),(a+l*.5,b-l*.55),(a+l,b-l*.8)],2.6,.05,.85,INK,.75)
    for x,y,a,k in CRA:s+=brush([(x+a*math.cos(g),y+a*k*math.sin(g)) for g in np.linspace(-3.4,.2,10)],min(5,2.+a*.13),.3,.3,INK,.93)+brush([(x+a*1.14*math.cos(g),y+a*k*1.14*math.sin(g)) for g in np.linspace(.5,2.6,8)],min(3.,1.1+a*.08),.3,.4,INK,.75)+''.join(brush([(x+a*.94*math.cos(g),y+a*k*.94*math.sin(g)),(x+a*.55*math.cos(g+.1),y+a*k*.55*math.sin(g+.1))],2.4,.04,.9,INK,.85) for g in np.linspace(-2.9,-.4,max(3,int(a/2.6))) if a>9)
    # le crepe che partono dal morso
    for q in([(650,250),(632,238),(622,220),(604,212)],[(638,300),(614,300),(600,308),(576,302)],[(614,300),(606,284)],[(634,352),(618,346),(610,352)],[(652,420),(642,436),(646,452)],[(690,458),(684,480),(694,498),(686,520)],[(684,480),(672,486)],[(730,466),(734,492),(726,510)]):s+=brush([(a+2.,b+1.8) for a,b in q],2.,.2,.6,'#eceaf6',.5)+brush(q,4.6,.05,.75,INK,.94)
    # ciglia finte di pietra no: il sopracciglio, sottile, tirato col filo
    B=cr([(580,356),(552,338),(516,326),(482,334),(456,356)],False)
    s+=brush([(576,354),(552,339),(516,327),(482,335),(458,355)],5.4,.12,.75,INK,.9)
    for k in range(3):
        for j in range(60 if k<2 else 24):
            t=(j+.33*k)/(60 if k<2 else 24.6);a=at(B,min(.98,t));a1=at(B,min(1,t+.02));l=R.uniform(12,20)*(1-.40*t);g=math.atan2(a1[1]-a[1],a1[0]-a[0])+.60*(1-t)**2+R.uniform(-.10,.16);o=(a[0]+R.uniform(-2,2),a[1]+R.uniform(-1,1)*(5.*(1-t)+1.));s+=brush([o,(o[0]+l*.5*math.cos(g),o[1]+l*.5*math.sin(g)),(o[0]+l*math.cos(g-.16),o[1]+l*math.sin(g-.16))],R.uniform(1.8,2.8) if k<2 else R.uniform(1.,1.5),.15,.85,INK if k<2 else R.choice(('#8c8aa4','#c8c4d2','#74728c')),.92)
    return s
def occhio():   # l'iride e' un'eclisse: tutta pupilla, e un filo di fuoco attorno
    x,y=OC;A=[(x+a,y+b) for a,b in((-52,7),(-38,-6),(-8,-13),(24,-10),(49,8),(32,19),(2,24),(-30,18))];D=cr(A,True,8);m=masc(D);ix,iy=x+5,y+3;d=np.hypot((XX-ix)*1.02,YY-iy);r=np.hypot((XX-x)/56,(YY-y-1)/46);ri=21.5;an=np.arctan2(YY-iy,XX-ix);H=np.sqrt(np.clip(1-r*r,0,1))*46+rm_(6,7100)*.7
    p=fondi(('#efe8dc','#b4a8a8','#443050'),('#d0685c','#8c302e','#2a0a18'),np.clip(sm(30,62,d)*.80+.2*rm_(9,7102),0,1));p=fondi(p,('#1c1428','#0c0814','#040208'),sm(ri+1,ri-1,d));C=luci(H,p,base=.47,forza=.46,cavo=0,seme=7106,bagno=.15,luc=30);C=C*(1-np.clip(sfoca(np.roll(1-m,12,0),7)*1.05,0,.80))[...,None]
    fi=np.exp(-((d-16.4-.6*np.sin(an*9))/2.)**2)*(.62+.38*np.cos(an-.75))+.55*np.exp(-((d-16.4)/4.6)**2)*(.35+.35*np.cos(an-.75))*(.6+.4*np.sin(an*31));C=1-(1-C)*(1-np.clip(fi,0,1)[...,None]*(esa('#ffb040')*.95));s=immagine(C,m);R=random.Random(9);w=''
    for k in range(13):h=(k+R.uniform(0,1.))*.483;z=R.uniform(-.24,.24);n_=R.uniform(3,12);w+=brush([(x+math.cos(h)*54,y+math.sin(h)*27),(ix+math.cos(h+z)*(ri+n_+13),iy+math.sin(h+z)*(ri+n_+5)),(ix+math.cos(h-z)*(ri+n_+4),iy+math.sin(h-z)*(ri+n_+1)),(ix+math.cos(h+z*.5)*(ri+n_),iy+math.sin(h+z*.5)*(ri+n_*.6))],R.uniform(1.6,2.6),.02,.8,'#a02a24',.85)
    s+=clip(D,w+f'<ellipse cx="{ix+11}" cy="{iy+11.5}" rx="4.200" ry="3.200" fill="#fff0c0"/><ellipse cx="{ix-7}" cy="{iy-7}" rx="2.600" ry="2.100" fill="#eceeff" opacity=".85"/>')
    P=A[:5];s+=brush(P,13,.10,.10)+brush(A[4:]+[A[0]],5.8,.15,.15)+brush([(a+1,b+5) for a,b in A[4:]+[A[0]]],3.6,.25,.25,'#e0a080',.92)+brush([(x-56,y-7),(x-36,y-23),(x-4,y-30),(x+26,y-25),(x+55,y-3)],5.4,.2,.25);L=cr(P,False)
    for j in range(15):t=(j+.3)/15.2;a=at(L,t);k=(t-.42);g=-math.pi/2+k*1.7;l=13+15*(1-t)**1.2+R.uniform(-3,3);s+=brush([(a[0],a[1]),(a[0]+l*.55*math.cos(g),a[1]+l*.55*math.sin(g)),(a[0]+l*math.cos(g+.5*(1 if k>0 else -1)),a[1]+l*math.sin(g+.5*(1 if k>0 else -1)))],3.4,.02,.85,INK,.95)
    L=cr(A[4:]+[A[0]],False)
    for j in range(9):t=(j+.8)/9.6;a=at(L,t);g=math.pi/2+(t-.5)*1.3;l=R.uniform(6,11);s+=brush([a,(a[0]+l*.5*math.cos(g),a[1]+l*.5*math.sin(g)),(a[0]+l*math.cos(g+.3),a[1]+l*math.sin(g+.3))],2.2,.02,.85,INK,.85)
    # una lacrima, ferma a meta' strada
    gx,gy=512,508;tp_=np.clip((gy-YY)/19,0,1);dl=np.hypot((XX-gx-1.4*tp_)/(6.4*(1-tp_**1.3)+.35),(YY-gy)/np.where(YY<gy,19,7.6));mg=np.clip((1-dl)*7+.5,0,1);Hg=np.sqrt(np.clip(1-dl*dl,0,1))*9;Cg=rendi(Hg,mg,('#e8ecf8','#8a90b4','#2a2844'),base=.40,forza=.5,bagno=.7,luc=26,seme=7110,L=FT,lampo=1.5,l=300);s+=contorno(mg,2.,7111)+immagine(Cg,mg,1)+f'<ellipse cx="{gx-2.4}" cy="{gy-3}" rx="1.300" ry="2.200" fill="#ffffff"/><ellipse cx="{gx+2}" cy="{gy+3.4}" rx="1.900" ry="1.400" fill="#ffd890"/>'
    return s
# ═══ IL VELO: una pelle sola, dalla testa alle spalle
FUO=[(600,104),(700,118),(786,162),(842,230),(868,312),(870,400),(858,486),(842,560),(844,622),(876,676),(944,722),(1024,770),(1084,836),(1116,930),(1130,1060),(1140,1180),(1146,1330),(900,1420),(300,1420),(54,1330),(60,1180),(72,1060),(88,930),(124,836),(186,770),(262,722),(326,676),(358,622),(358,560),(342,486),(330,400),(332,312),(358,230),(414,162),(500,118)]
APV=[(626,206),(616,203),(600,202),(558,204),(514,217),(480,250),(460,300),(452,360),(453,420),(464,500),(490,562),(524,612)]   # attorno al viso (testa dritta), dal morso alla mascella
APB=[(520,690),(500,742),(452,800),(414,890),(400,1000),(404,1110),(412,1280),(806,1280),(800,1110),(792,1000),(780,890),(752,800),(716,742),(716,690)]
APD=[(716,620),(748,560),(764,500),(768,440)]
PV_=[([(446,150),(392,236),(376,340),(392,470),(384,560)],13,20,1,5.4),([(520,128),(448,196),(420,290),(420,390)],11,15,1,4.6),([(640,120),(560,140),(500,186)],10,12,1,4.2),([(700,128),(776,190),(812,280),(820,380),(806,470)],13,18,-1,5.),([(384,600),(360,690),(270,770),(180,860),(140,1000),(132,1240)],16,24,1,6.6),([(420,620),(410,720),(350,820),(296,930),(274,1070),(280,1260)],16,24,1,6.6),([(452,690),(430,790),(380,880),(352,1000),(350,1120)],12,16,1,5.),([(230,790),(196,900),(196,1010)],11,14,1,4.6),([(820,620),(850,700),(940,780),(1020,870),(1060,1000),(1068,1240)],16,24,-1,6.6),([(780,640),(800,740),(870,840),(920,950),(936,1080),(930,1260)],16,22,-1,6.),([(980,780),(1004,890),(1000,1010)],11,14,-1,4.6)]
VIT=[(gir(P),w) for P,w in(([(500,178),(500,222),(497,262),(504,300),(512,322)],25),([(545,170),(541,218),(536,262),(543,304),(551,328)],27),([(590,168),(585,218),(579,258),(585,296),(593,318)],26))]   # le dita dell'ombra, aggrappate alla fronte
w_om=lambda w:lambda t:w*(.84+.24*math.exp(-((t-.50)/.075)**2)+.13*math.exp(-((t-.78)/.05)**2))*(1 if t<.84 else 1-.93*((t-.84)/.16)**1.1)+.8
TIP=((721,446),(775,424),(833,448),(689,498))
_v=None
def velo_f():
    global _v
    if _v is not None:return _v
    fu=masc(cr(FUO,True));ap=masc(cr(gir(APV[1:]),False)+cr(APB[:7],False)+cr(APB[7:],False)+gir(APD)+gir([(640,214)]));mo=morso_t();mo=np.asarray(Image.fromarray(mo.astype(np.float32),'F').rotate(-INC,Image.BICUBIC,center=PV));m=np.clip(fu*(1-ap*(1-np.clip(mo,0,1)*(YY<520))),0,1)
    H=gonfia(m,62,1300)
    for P,w,h,l,_ in PV_:pb.piega(H,P,w,h,l)
    c=gir([(744,340)])[0];bozza(H,c[0],c[1],88,110,24,0,3);o=gir([OM])[0];bozza(H,o[0],o[1]-26,54,12,16,-12);bozza(H,o[0],o[1],44,20,-22,-6,2.4);bozza(H,o[0]+4,o[1]+30,46,10,10,10)   # la testa dell'ombra: un'arcata, un'orbita
    for x,y in TIP:d=np.hypot(XX-x,YY-y);H+=-9*np.exp(-(d/22)**2)+4*np.exp(-((d-34)/11)**2)
    for P,w in VIT:h,mm,t,u=tubo_h(P,w_om(w),1.,18);H=np.where(mm>0,H+np.maximum(h,0)*(sm(-.02,.40,t)*(1+.45*np.exp(-((t-.50)/.10)**2))-.18*np.exp(-((t-.86)/.012)**2)),H);m=np.maximum(m,mm)
    _v=(sfoca(np.where(m>0,H,0),1.2),m,ap,mo);return _v
def velo():
    H,m,ap,mo=velo_f();wx,wy=rm_(46,7200)*20,rm_(46,7201)*20;fu=np.sin((XX*.6+wx+YY*.25)/19+rm_(30,7202)*1.4)+.6*np.sin((YY*.5+wy)/13+rm_(22,7203)*1.6);v=sfoca(H,2)-sfoca(H,14);p=fondi(NOTTE,('#a49cc8','#4a4070','#120e20'),np.clip(sm(1.,7.,v)*.62+.10*fu,0,.75));p=fondi(p,('#1c1630','#0c0918','#040308'),np.clip(sm(-.5,-5.,v)*.7+.12*fu,0,.8))
    C=rendi(H+fu*.05+rm_(3,7204)*.10,m,p,base=.13,forza=.60,zl=80,l=170,lampo=1.0,seme=7205,bagno=.10,luc=14,viola=.30,alb=.62);C=scur(C,.35*sm(1080,1230,YY)+.30*sm(640,700,YY)*sm(790,720,YY),.7);s=posa(C,m,8,7206,(8,14,14,.62));cl=np.clip(m,0,1)
    s+=''.join(pb.segna(P,w_,l,7210+j) for j,(P,w,h,l,w_) in enumerate(PV_));R=random.Random(70)
    def tratti(P,n,l0,g0,g1,c,w,op,cu=.25,t0=0.,t1=1.):   # tratti che partono da una curva e seguono la forma
        C_=cr(P,False,16);z=''
        for j in range(n):t=t0+(t1-t0)*(j+R.uniform(-.25,.25)+.5)/n;x,y=at(C_,min(.999,max(0,t)));g=math.radians(g0+(g1-g0)*t+R.uniform(-5,5));l=l0*R.uniform(.55,1.25);z+=brush([(x,y),(x+l*.5*math.cos(g),y+l*.5*math.sin(g)),(x+l*math.cos(g+cu),y+l*math.sin(g+cu))],w*R.uniform(.8,1.2),.04,.88,c,op)
        return z
    CH_='#8c86ba';s+=clip(FUO,tratti([(842,230),(868,312),(870,400),(858,486),(842,560),(846,624)],44,30,176,158,INK,4.,.92)+tratti([(944,722),(1024,770),(1084,836),(1116,930),(1130,1060),(1140,1190)],52,40,150,172,INK,4.4,.92)+tratti([(414,162),(358,230),(332,312),(330,400),(342,486),(358,560)],40,20,40,-8,CH_,2.4,.62,-.2)+tratti([(326,676),(262,722),(186,770),(124,836),(88,930),(72,1060),(62,1190)],54,24,70,10,CH_,2.6,.60,-.2)
        +tratti([(384,600),(360,690),(270,770),(180,860),(140,1000),(132,1190)],46,22,30,4,INK,3.4,.85)+tratti([(420,620),(410,720),(350,820),(296,930),(274,1070),(278,1190)],44,24,24,4,INK,3.4,.85)+tratti([(820,620),(850,700),(940,780),(1020,870),(1060,1000),(1068,1190)],40,24,150,176,INK,3.4,.85)+tratti([(780,640),(800,740),(870,840),(920,950),(936,1080),(932,1190)],34,24,150,176,INK,3.4,.85)
        +tratti([(700,128),(776,190),(812,280),(820,380),(806,470)],34,22,150,190,INK,3.2,.85)+tratti([(446,150),(392,236),(376,340),(392,470)],30,18,36,-6,INK,3.2,.8))
    for P,w in VIT:   # nocche e unghie
        Q_=cr(P,False,20)
        for t in(.45,.50,.55,.77,.80):x,y=at(Q_,t);x1,y1=at(Q_,t+.02);a=math.atan2(y1-y,x1-x)+1.57;l=w*R.uniform(.20,.30);s+=brush([(x-l*math.cos(a),y-l*math.sin(a)),(x+2.5*math.cos(a-1.57),y+2.5*math.sin(a-1.57)),(x+l*math.cos(a),y+l*math.sin(a))],2.4,.3,.4,INK if t!=.50 else '#8a84b4',.85)
        q=[at(Q_,t) for t in(.86,.92,.985)];s+=brush([(x-2.4,y) for x,y in q],3.2,.2,.5,'#b8b2dc',.85)
    return s
# ═══ I DENTI: l'orlo del velo
def dentino(H,M,T,a,b,w,cu,z=0.):   # da a (gengiva) a b (punta)
    n=(-(b[1]-a[1]),b[0]-a[0]);md=((a[0]+b[0])/2+n[0]*cu,(a[1]+b[1])/2+n[1]*cu);s,d,t,_=lin([a,md,b],w+3,8);W=w*.5*np.clip(1-t**1.7,0,1)**.8*(1+.12*np.exp(-((t-.2)/.15)**2))+.4;u=d/np.maximum(W,.1);h=np.sqrt(np.clip(1-u*u,0,1))*W*1.1+z;k=np.clip(W-d+.5,0,1);v=k>.02;H[s]=np.where(v,np.maximum(H[s],h),H[s]);M[s]=np.maximum(M[s],k);T[s]=np.where(v,t,T[s])
def smalto(H,M,T,seme,w=3.2,omb=(2,5,4,.65),**k):
    H=np.where(M>0,H,0);p=fondi(('#f4ecd4','#b8a68c','#4a3a40'),('#8a7058','#54382e','#1c0e14'),np.clip(sm(.42,.0,T)*.8+.18*rm_(5,seme),0,.9));p=fondi(p,ARG,np.clip(.25+.3*rm_(20,seme+1),0,.6));return posa(rendi(H+rm_(2,seme+2)*.25,M,p,base=.34,forza=.60,bagno=.35,luc=18,cavo=.05,zl=70,seme=seme+3,**k),M,w,seme+4,omb)
def fila(P,n,L_,w,seme,lato=1,cu=.12,smerlo=5):   # un pizzo: smerli di denti, lungo quello in mezzo. n = quanti smerli
    R=random.Random(seme);C_=cr(P,False,16);D=[0];G=[];S=[(np.full((N,N),-1e3,np.float32),np.zeros((N,N),np.float32),np.zeros((N,N),np.float32)) for _ in range(2)]
    for a,b in zip(C_,C_[1:]):D.append(D[-1]+math.dist(a,b))
    for q in range(n):
        for j in range(smerlo):
            f=(j+.5)/smerlo;x=(q+f)*D[-1]/n;i=max(1,int(np.searchsorted(D,x)));a,b=C_[i-1],C_[min(i,len(C_)-1)];g=math.atan2(b[1]-a[1],b[0]-a[0])+lato*math.pi/2;k=math.sin(math.pi*f);g1=g+(.5-f)*-lato*.45+R.uniform(-.10,.10);l=L_*(.52+.60*k)*R.uniform(.84,1.16);dentino(*S[(q*smerlo+j)%2],(a[0]-7*math.cos(g),a[1]-7*math.sin(g)),(a[0]+l*math.cos(g1),a[1]+l*math.sin(g1)),w*(.70+.42*k)*R.uniform(.9,1.1),R.uniform(-cu,cu));G.append((a[0]-L_*.30*(1-k)*math.cos(g),a[1]-L_*.30*(1-k)*math.sin(g),g,k))
    return S,G
PZ=[(gir([(486,240),(462,292),(452,360),(453,420),(464,500),(490,562),(520,606)]),12,18.,8.4,7300,-1),([(520,690),(500,742),(452,800),(414,890),(400,1000),(404,1110),(410,1236)],12,27,12.5,7320,-1),([(716,742),(752,800),(782,896)],4,27,12.5,7330,1)]
def denti():
    s=''
    for P,n,L_,w,sd,v in PZ[1:]:   # attorno al viso solo il ricamo
        for S in fila(P,n,L_,w,sd,v)[0]:s+=smalto(*S,sd+1,2.8,(4*-v,7,5,.62))
    S=[(np.full((N,N),-1e3,np.float32),np.zeros((N,N),np.float32),np.zeros((N,N),np.float32)) for _ in range(2)];R=random.Random(12);n=15   # il morso: denti veri, piantati nella pietra
    for j in range(n):
        t=.06+.90*(j+R.uniform(-.12,.12))/(n-1);x,y,g=sul(t);r_=max([q-abs(math.dist((x,y),(a,b))) for a,b,q in MOR]+[0]);l=(R.uniform(17,30) if j%2 else R.uniform(24,38))*(.8+.35*math.sin(math.pi*t));g1=g+R.uniform(-.16,.16)-.10;e=(x+(l+r_*.5)*math.cos(g1),y+(l+r_*.5)*math.sin(g1)+2);o=(x-9*math.cos(g),y-9*math.sin(g));o,e=gir([o,e]);dentino(*S[j%2],o,e,R.uniform(16,20),R.uniform(-.15,.15))
    return s+smalto(*S[1],7310,3.2,(-3,4,4,.62))+smalto(*S[0],7315,3.4,(-3,4,4,.62))
def trina():   # sull'orlo, il ricamo: un cordoncino a smerli e gli occhielli
    s=''
    for k,(P,n,L_,w,sd,v) in enumerate(PZ):
        G=fila(P,n,L_,w,sd,v)[1];L_=(10.,18.,18.)[k];e=L_*.40;C_=[(x-e*math.cos(g),y-e*math.sin(g)) for x,y,g,_ in G];s+=brush(C_,L_*.12+1.,.02,.02,'#080512',.95,j=.02)+brush([(x-.6,y-.8) for x,y in C_],L_*.055+.9,.02,.02,'#8a82b6',.92,j=.02)
        for q in range(n):
            for j in(1,3):x,y,g,_=G[q*5+j];ra=L_*.13+.5;x,y=x-L_*.86*math.cos(g),y-L_*.86*math.sin(g);s+=f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{ra+1.3:.1f}" fill="#7c74a8" opacity=".9"/><circle cx="{x+.4:.1f}" cy="{y+.5:.1f}" r="{ra:.1f}" fill="#070410"/>'
    return s
def spicchio():   # l'occhio dell'ombra: uno spicchio di sole quasi finito, freddo
    x,y=gir([OM])[0];A=[(x-38,y+3),(x-20,y-11),(x+6,y-15),(x+30,y-6),(x+41,y+8),(x+22,y+14),(x-4,y+15),(x-26,y+11)];D=cr(A,True,8);m=masc(D);d=np.hypot(XX-x-2,YY-y+1);d2=np.hypot(XX-x-7,YY-y+6);C=np.zeros((N,N,3),np.float32)+esa('#0a0612');lu=np.clip(15.5-d+.5,0,1)*np.clip(d2-14.2+.5,0,1);C=C*(1-lu[...,None])+esa('#e6e2ff')*lu[...,None];al=np.exp(-((d-15)/7.)**2)*sm(-6,8,d2-14)*.40;C=1-(1-C)*(1-al[...,None]*esa('#8a80e0'));s=contorno(m,5,7400)+immagine(C,m)
    s+=brush(A[:5],7,.1,.1)+brush([(a,b-9) for a,b in A[:5]],3.4,.3,.4,'#6a6294',.9)+brush(A[4:]+[A[0]],4.6,.15,.15)+brush([(a,b+6) for a,b in A[4:]+[A[0]]],2.6,.3,.4,'#5a5284',.85)
    return s
# ═══ COLLO E VESTITO
def collo():
    h,m,t,u=tubo_h([(622,600),(614,680),(606,780)],lambda t:float(np.interp(t,[0,.5,1],[128,112,132])),.72);H=np.where(m>0,h,0)
    for P,w,h_,l in(([(572,640),(584,690),(598,752)],7,13,6),([(664,640),(648,690),(626,752)],7,13,-6),([(604,664),(606,700),(608,740)],6,8,0)):solco(H,P,w,h_,l,.2,.3)
    for y in(676,698):solco(H,[(558,y-8),(590,y+4),(630,y+4),(668,y-10)],4.2,8,4,.2,.3)
    H+=(rm_(9,7502)*1.6+rm_(3,7503))*m;p=fondi(SASSO,OLIVA,np.clip(.36+.4*rm_(40,7500),0,1));C=rendi(H,m,p,base=.27,forza=.64,seme=7501,lampo=1.2,l=190);C=scur(C,.72*sm(706,655,YY)+.2,.84);s=posa(C,m,6,7504,None)
    for P in([(572,650),(584,692),(596,730)],[(664,650),(648,692),(630,730)],[(558,668),(590,680),(630,680),(666,666)],[(560,692),(592,702),(632,702),(664,690)]):s+=brush(P,4.4,.3,.5,INK,.9)
    return s
VES=[(516,770),(604,784),(700,770),(800,806),(880,870),(900,1270),(330,1270),(340,870),(430,806)]
COL=[(526,706),(560,722),(606,729),(652,722),(690,704),(700,752),(712,800),(660,816),(604,822),(548,816),(500,800),(516,752)]
PIV=[([(552,816),(520,900),(500,1020),(494,1240)],13,18,1,5.4),([(572,820),(556,930),(548,1060),(546,1240)],10,13,1,4.4),([(652,816),(676,900),(690,1020),(694,1240)],13,18,-1,5.4),([(634,820),(648,930),(654,1060),(654,1240)],10,13,-1,4.4),([(524,808),(470,900),(446,1040),(440,1240)],13,16,1,5.),([(690,808),(738,900),(752,1040),(756,1240)],13,16,-1,5.)]
def velluto(H,m,seme):   # scuro di fronte, chiaro di taglio
    nx,ny,nz=normali(sfoca(H,2));k=np.clip(1-nz,0,1);p=fondi(LUTTO,('#4c3450','#26152c','#0c0612'),np.clip(.62-1.1*k+.16*rm_(26,seme),0,.8));p=fondi(p,('#c8b0be','#7c6478','#281a32'),np.clip(sm(.16,.55,k)*.55,0,.6));return H+rm_(2.2,seme+1)*.22+rm_(12,seme+2)*.4,p
def vestito():
    m=masc(cr(VES,True));H=gonfia(m,40,700)
    for P,w,h,l,_ in PIV:pb.piega(H,P,w,h,l)
    H+=8*np.exp(-((XX-604-1.5)/17)**4);H,p=velluto(H,m,7520);C=rendi(H,m,p,base=.24,forza=.60,seme=7525,lampo=1.1,l=230,zl=80);C=scur(C,.45*sm(870,800,YY)+.35*sm(1090,1230,YY)+.35*sm(470,400,XX),.8);s=posa(C,m,7,7526,None)+''.join(pb.segna(P,w_,l,7530+j) for j,(P,w,h,l,w_) in enumerate(PIV))+brush([(586,824),(584,960),(584,1240)],4.4,.1,.1,INK,.9)+ottavio.cuci([(622,826),(623,960),(623,1240)],13,6,7540,'#8c7a90',1.9)
    R=random.Random(72)
    for x0,x1,v in((512,498,-1),(698,692,1),(464,444,-1)):
        for j in range(30):y=880+j*11.5;x=x0+(x1-x0)*j/29;l=R.uniform(10,22);s+=brush([(x,y),(x+v*l*.5,y+4),(x+v*l,y+10)],3.,.04,.88,INK,.8)
    # i bottoni: le fasi, da piena a niente
    for k in range(7):
        y=858+k*56;x=603+.8*math.sin(k*2);r=14.;d=np.hypot(XX-x,YY-y);b=np.clip(r-d+.5,0,1);Hb=np.sqrt(np.clip(1-(d/r)**2,0,1))*11-2.6*np.exp(-((d-r*.72)/1.6)**2)+rm_(3,7550+k)*.5;om=np.clip(r*.99-np.hypot(XX-x-r*2.05*(1-k/5.4) if k<6 else XX-x,YY-y)+.5,0,1) if k>0 else 0*d;p=fondi(ARG,OSSO_,np.clip(.3+.3*rm_(9,7560+k),0,1));p=fondi(p,('#3a3450','#16121f','#050308'),om*.96);s+=posa(rendi(Hb,b,p,base=.36,forza=.60,bagno=.35,luc=20,seme=7570+k,lampo=1.1,l=260),b,4.2,7580+k,(3,6,5,.65))
        for g in(.9,2.4,4.2):s+=brush([(x+r*.6*math.cos(g),y+r*.6*math.sin(g)),(x+r*.4*math.cos(g+.4),y+r*.4*math.sin(g+.4))],1.6,.1,.6,INK,.7)
    # il colletto alto
    c=masc(cr(COL,True));H=gonfia(c,26,500);H+=5*np.exp(-((YY-np.interp(XX,[526,606,690],[718,741,716]))/5)**2)
    for P,l in(([(540,730),(534,770),(522,806)],1),([(576,742),(572,780),(566,816)],1),([(636,742),(642,780),(648,816)],-1),([(674,730),(682,770),(694,804)],-1)):pb.piega(H,P,8,9,l)
    H,p=velluto(H,c,7590);s+=posa(scur(rendi(H,c,p,base=.27,forza=.62,seme=7595,lampo=1.2,l=230),.30*sm(760,720,YY),.7),c,6,7596,(3,8,7,.6));s+=''.join(pb.segna(P,4.2,l,7600+j) for j,(P,l) in enumerate((([(540,730),(534,770),(522,806)],1),([(576,742),(572,780),(566,816)],1),([(636,742),(642,780),(648,816)],-1),([(674,730),(682,770),(694,804)],-1))));s+=brush([(530,722),(562,737),(606,744),(650,737),(688,720)],3.2,.1,.1,INK,.8);return s
def biglietto():   # l'ultima cosa che lui le ha scritto. I bordi li ha bruciati con le dita
    P=cr([(436,956),(500,948),(560,944),(566,976),(562,1014),(552,1022),(500,1028),(446,1034),(438,1020),(432,988)],True,5);R=random.Random(5);P=[(x+R.uniform(-1.4,1.4),y+R.uniform(-1.4,1.4)) for x,y in P];m=masc(P);H=gonfia(m,6,200,3)+rm_(12,7650)*1.4;bozza(H,556,1016,26,20,14);br=np.exp(-((sfoca(m,7)-.5)/.16)**2)*sm(-.6,.8,rm_(16,7651)+(XX-500)/70);p=fondi(('#f0e6cc','#bca890','#4c3c40'),LOGO,np.clip(.15+.3*rm_(14,7652),0,.6));p=fondi(p,('#5a3420','#26120e','#0a0406'),np.clip(br*1.3,0,.95));s=posa(rendi(H,m,p,base=.36,forza=.52,seme=7653,lampo=1.,l=280),m,4,7654,(5,10,8,.65));random.seed(77)
    for t,x0,y0,a in(('TORNO',452,960,16.6),('SUBITO',448,993,15.6)):s+=''.join(brush([(x0+(i+x*.66)*a+random.uniform(-.5,.5),y0+y*21-(i*a+x*10)*.085+random.uniform(-.5,.5)) for x,y in q],3.8,.08,.14,'#1c1018') for i,c in enumerate(t) for q in LETT[c])
    s+=brush([(492,938),(504,950),(522,964)],3.4,.05,.3,INK)+brush([(491,937),(503,949),(520,962)],1.4,.05,.3,'#d8d4e4')+f'<circle cx="490" cy="936" r="7.200" fill="{INK}"/><circle cx="489.500" cy="935.500" r="5" fill="#4a4460"/><circle cx="487.800" cy="933.600" r="1.700" fill="#e8e6f4"/>';return s
# ═══ LA MANO: si tiene la guancia, e intanto spinge via l'ombra
DIT=[([(728,694),(711,630),(700,582),(694,538),(690,502)],40),([(768,672),(751,600),(739,546),(730,496),(721,450)],44),([(812,664),(808,586),(799,526),(788,472),(775,428)],45),([(856,678),(864,604),(861,548),(849,496),(833,452)],43)]
POL=[(850,850),(892,800),(922,744),(932,692),(922,646)]
DOR=[(708,672),(730,650),(770,636),(816,634),(860,646),(884,690),(894,740),(892,800),(876,860),(882,930),(786,930),(792,866),(780,812),(742,760),(716,714)]
def snodi(w,a=.46,b=.80):return lambda t:w*(1-.20*t)*(.82+.16*math.exp(-(t/.14)**2)+.24*math.exp(-((t-a)/.075)**2)+.15*math.exp(-((t-b)/.05)**2))*(1 if t<.955 else 1-.35*((t-.955)/.045)**2)
def mano():
    dor=masc(cr(DOR,True));ds=sfoca(dor,6);H=gonfia(dor,50,900)*(.16+.84*sm(640,745,YY))-30*(1-ds);M=dor.copy();po=(832,872)
    for (P_,w),x0 in zip(DIT,(-22,-8,8,22)):x,y=P_[0];q=(x*.72+(po[0]+x0)*.28,y*.72+po[1]*.28);solco(H,[(po[0]+x0,po[1]),((po[0]+x0)*.55+x*.45+3,po[1]*.55+y*.45),(x*.86+(po[0]+x0)*.14,y*.86+po[1]*.14)],6,-13,0,.4,.14)
    for P in([(806,900),(800,840),(776,790),(772,740)],[(800,840),(822,790),(828,730)],[(868,890),(866,830),(872,770)]):solco(H,P,4,-7,0,.2,.35)
    bozza(H,868,862,18,20,15);bozza(H,800,872,14,18,10)
    lp=lambda t:float(np.interp(t,[0,.18,.34,.46,.58,.70,.80,.90,1.],[78,66,55,52,42,41,46,41,31]));hp,mp,tp,up=tubo_h(POL,lp,.85);H=np.where(mp>0,somma(H,hp-6*sm(.35,0,tp),26*(1-sm(.30,.62,tp))+4),H);M=np.maximum(M,mp)
    for i,(P_,w) in enumerate(DIT):
        h,m,t,u=tubo_h(P_,snodi(w),.92,20);h=np.where(m>0,h+15*np.exp(-((t-.46)/.18)**2)+(4+2*(i in(1,2)))*sm(0,.2,t)-14*sm(.82,1.02,t),-1e3);h=h-10*sm(.16,0,t);kk=2.5+30*(1-sm(.12,.36,t));H=np.where(m>0,somma(H,np.maximum(h,-26)-kk*.25,kk),H);M=np.maximum(M,m)
    R=random.Random(31);RU=[]
    for i,(P_,w) in enumerate(DIT+[(POL,40)]):
        Q_=cr(P_,False,20)
        for c0,L_ in(((.46,((-.050,.30,-6),(-.012,.36,-3),(.030,.28,4),(.062,.17,5))),(.80,((-.018,.27,-3),(.016,.22,4)))) if i<4 else ((.80,((-.03,.26,-4),(0,.32,-2),(.03,.24,4))),(.46,((-.02,.26,-4),(.02,.22,3))))):
            for o,l,cu in L_:t0=c0+o+R.uniform(-.006,.006);x,y=at(Q_,t0);x1,y1=at(Q_,t0+.02);a=math.atan2(y1-y,x1-x);g=a+math.pi/2+R.uniform(-.16,.16);l=w*l*R.uniform(.85,1.15);k1,k2=l*R.uniform(.6,1.1),l*R.uniform(.8,1.1);cu*=R.uniform(.7,1.2);P=[(x-math.cos(g)*k1+math.cos(a)*cu,y-math.sin(g)*k1+math.sin(a)*cu),(x,y),(x+math.cos(g)*k2+math.cos(a)*cu,y+math.sin(g)*k2+math.sin(a)*cu)];RU.append((P,R.uniform(2.,2.9)));solco(H,P,3,5,0,.4,.4)
    H=np.where(M>.02,np.maximum(H,-26),0)
    for (P_,w),q in zip(DIT,(16,18,19,17)):x,y=at(cr(P_,False,20),.13);H=H+(M>.02)*q*np.exp(-((np.hypot((XX-x)/19,(YY-y)/21))**2)**1.1)
    H0=sfoca(riempi(H.copy(),M),1.1);H=H0+(rm_(9,7700)*.9+rm_(3.2,7701)*.7+rm_(24,7702)*1.2)*M;noc=sum(np.exp(-(((XX-at(cr(P_,False,20),q)[0])/16)**2+((YY-at(cr(P_,False,20),q)[1])/16)**2)) for P_,_ in DIT for q in(.13,.46,.80));p=fondi(SASSO,OLIVA,np.clip(.32+.42*rm_(40,7703),0,1));p=fondi(p,CARNE,np.clip(noc*.42,0,.5));p=fondi(p,CEN,np.clip((H-sfoca(H,7)-1.6)/5,0,1)*.4);cav=np.clip(sfoca(H0,6)-H0,0,30)
    C=rendi(H,M,p,base=.235,forza=.62,zl=40,lampo=1.75,r0=22,l=104,seme=7704,scuro=cav*.012+.10*sm(850,920,YY)+.07*sm(700,800,YY));n=(np.clip((sfoca(H0,3.6)-H0-3.0)/2.2,0,1)*M)[...,None];C=C*(1-n*.88)+esa('#0e0712')*n*.88;s=posa(C,M,6.6,7705,(-6,11,11,.66))
    for P,w in RU:s+=brush(P,w,.4,.5,INK,.85,mn=.02)
    for a,b in((0,1),(1,2),(2,3)):x=(DIT[a][0][0][0]+DIT[b][0][0][0])/2;y=(DIT[a][0][0][1]+DIT[b][0][0][1])/2;s+=brush([(x-8,y-56),(x-4,y-36),(x+1,y-14)],5.6,.35,.85,INK,.95)
    for (P_,w),(u0,l_) in zip(DIT+[(POL,40)],((.925,17),(.925,19),(.925,19),(.925,19),(.92,20))):   # unghie lunghe, smalto nero scheggiato
        Q0=cr(P_,False,20);x,y=at(Q0,u0);x1,y1=at(Q0,min(.999,u0+.03));a=math.atan2(y1-y,x1-x);L_=lambda q:[(x+c*l_*math.cos(a)-d*w*.35*math.sin(a),y+c*l_*math.sin(a)+d*w*.35*math.cos(a)) for c,d in q];Qn=cr(L_([(-.70,-.46),(-.84,0),(-.70,.48),(0,.66),(.66,.60),(1.12,.40),(1.36,.04),(1.14,-.36),(.66,-.60),(0,-.66)]),True,6);m=masc(Qn);h=gonfia(m,9,200,3);v=((XX-x)*math.cos(a)+(YY-y)*math.sin(a))/l_;sc=sm(.5,.9,rm_(4,7720+int(x))*.5+.55*sm(.9,1.5,v)+.35*sm(-.4,-.8,v));p=fondi(('#6a6080','#221a30','#08050e'),('#e8dcb8','#a08a70','#3a2a2c'),np.clip(sc,0,1));s+=immagine(np.zeros((N,N,3),np.float32)+esa('#1c0a14'),np.clip((sfoca(m,3)-.10)*2.0,0,.7)*(1-m))+contorno(m,2.8,7710)+immagine(rendi(h,m,p,base=.34,forza=.56,bagno=.75,luc=20,zl=60,seme=7713,l=200),m,1)
    for j in range(9):t=j/8;y=846+t*76;x=float(np.interp(y,[808,860,930],[888,876,882]))-2;l=R.uniform(12,26);s+=brush([(x,y),(x-l*.5,y+3),(x-l,y+7)],3.4,.05,.9,INK,.85)
    return s
MAN=[(764,934),(796,912),(840,904),(884,912),(912,936),(946,1010),(976,1110),(996,1270),(690,1270),(704,1120),(734,1010)]
def polsino():m=masc(cr([(766,936),(798,914),(840,906),(884,914),(910,938),(880,960),(838,966),(796,958)],True));return contorno(m,7,7800)+immagine(np.zeros((N,N,3),np.float32)+esa('#0a0610'),m)
def manica():
    P=cr([(764,936),(796,956),(838,964),(882,957),(912,936),(946,1010),(976,1110),(996,1270),(690,1270),(704,1120),(734,1010)],True,8);m=masc(P);H=gonfia(m,54,900);Z=[([(790,966),(776,1040),(784,1130),(768,1240)],13,18,1),([(842,972),(850,1050),(836,1140),(846,1240)],12,15,-1),([(890,966),(912,1050),(918,1140),(934,1240)],13,18,-1),([(740,1040),(800,1066),(850,1056)],10,12,1)]
    for q,w,h,l in Z:pb.piega(H,q,w,h,l)
    or_=np.interp(XX,[764,796,838,882,912],[936,956,964,957,936]);H+=6*np.exp(-((YY-or_-11)/7)**2)-5*np.exp(-((YY-or_-24)/3)**2);H,p=velluto(H,m,7810);C=rendi(H,m,p,base=.21,forza=.60,seme=7815,lampo=1.1,l=260,zl=70);s=posa(scur(C,.35*sm(1130,1240,YY),.6),m,7.6,7816,(-7,12,12,.62))+''.join(pb.segna(q,5.2,l,7820+j) for j,(q,w,h,l) in enumerate(Z))+ottavio.cuci([(762,962),(796,980),(838,988),(884,981),(918,960)],13,6,7830,'#a08ca0',1.9);R=random.Random(73);E_=cr([(912,936),(946,1010),(976,1110),(996,1270)],False)
    for j in range(32):x,y=at(E_,(j+.4)/34);l=R.uniform(16,36);s+=brush([(x-2,y),(x-l*.5,y+4),(x-l,y+10)],4.,.04,.9,INK,.88)
    return s
# ═══ LA FEDE: un cerchio d'oro stanco, e al posto della pietra l'eclisse
def fede():
    x,y=FE;P_=DIT[1][0];Q_=cr(P_,False,20);k=min(range(len(Q_)),key=lambda i:math.dist(Q_[i],FE));a=math.atan2(Q_[k+1][1]-Q_[k][1],Q_[k+1][0]-Q_[k][0]);u=((XX-x)*math.cos(a)+(YY-y)*math.sin(a));v=(-(XX-x)*math.sin(a)+(YY-y)*math.cos(a));h_=21.5;arc=u+5*(1-(v/h_)**2)-2;m=np.clip(6.4-np.abs(arc)+.5,0,1)*np.clip(h_-np.abs(v)+.5,0,1);H=np.sqrt(np.clip(1-(arc/6.6)**2,0,1))*6+np.sqrt(np.clip(1-(v/22)**2,0,1))*14
    s=posa(rendi(H,m,('#ffe6a0','#c08030','#4a2010'),base=.42,forza=.5,bagno=.6,luc=16,seme=7900,zl=40,lampo=1.4,r0=20,l=90),m,3.2,7901,(1,3,3,.6));cx,cy=x+3*math.cos(a),y+3*math.sin(a);d=np.hypot(XX-cx,YY-cy);an=np.arctan2(YY-cy,XX-cx);b=np.clip(15.6-d+.5,0,1);s+=contorno(b,3.4,7902)
    I=1.2*np.exp(-((d-11.8)/2.4)**2)*(.72+.28*np.cos(an-2.5))+.35*np.exp(-((d-13)/4)**2);C=co.acceso(np.clip(I,0,1))*np.clip(sm(7,10,d),0,1)[...,None]+esa('#0a0408')*(1-sm(7,10,d))[...,None];return s+immagine(C,b)
def raggi():   # il bagliore: tutto attorno alla fede, niente altrove
    x,y=FE;a0=math.radians(-143);dx,dy=x-2+11.6*math.cos(a0),y-3+11.6*math.sin(a0);D=np.hypot(XX-dx,YY-dy);an=np.arctan2(YY-dy,XX-dx);a=.62*np.exp(-(D/26)**1.3)+.24*np.exp(-(D/95)**1.25)*(.75+.25*np.sin(an*11+rm_(120,7950)));a=np.where(a<.006,0,a-.006);s=immagine(np.zeros((N,N,3),np.float32)+esa('#ffc468')*(1-sm(0,.5,a))[...,None]+esa('#fff2c8')*sm(0,.5,a)[...,None],a);R=random.Random(6)
    for g,l in((-140,56),(-101,34),(-58,26),(-12,30),(40,22),(86,28),(131,25),(177,36),(-121,24),(-163,27),(-78,20),(110,18)):g=math.radians(g);s+=brush([(dx+5*math.cos(g),dy+5*math.sin(g)),(dx+l*.5*math.cos(g),dy+l*.5*math.sin(g)),(dx+l*math.cos(g),dy+l*math.sin(g))],4.4 if l>50 else 2.8,.0,.95,'#fff6d8',.95,j=.0,mn=.03)
    s+=immagine(np.zeros((N,N,3),np.float32)+esa('#fffdf4'),np.clip(1.25*np.exp(-(D/7.5)**2),0,1))
    for _ in range(16):h=R.uniform(-3.1,.3);r=R.uniform(50,210);q=R.uniform(.9,2.2);s+=f'<circle cx="{dx+r*math.cos(h):.1f}" cy="{dy+r*math.sin(h):.1f}" r="{q:.1f}" fill="#ffeab8" opacity="{.85-r/330:.2f}"/>'
    return s
PEZZI=dict(capelli=capelli,collo=collo,vestito=vestito,biglietto=biglietto,volto=lambda:gira(volto()),segni=lambda:gira(segni()),occhio=lambda:gira(occhio()),denti=denti,velo=velo,trina=trina,spicchio=spicchio,polsino=polsino,mano=mano,manica=manica,fede=fede,raggi=raggi)
def fai(k):
    import pezzi;j=list(PEZZI).index(k);pezzi.nid[0]=6200000+j*3000;random.seed(1600+j);Q.seed(1650+j);return PEZZI[k]()
if __name__=='__main__':   # senza nomi li rifa' tutti; coi nomi rifa' quelli e tiene gli altri da eclissi.pk
    from multiprocessing import Pool
    import pickle,os
    F=sys.argv[1:] or list(PEZZI);C=pickle.load(open('eclissi.pk','rb')) if sys.argv[1:] and os.path.exists('eclissi.pk') else {};F+=[k for k in PEZZI if k not in C and k not in F]
    with Pool(4) as p:C.update(zip(F,p.map(fai,F,chunksize=1)))
    pickle.dump(C,open('eclissi.pk','wb'));salva('strati/eclissi.svg',1200,1200,''.join(C[k] for k in PEZZI))
