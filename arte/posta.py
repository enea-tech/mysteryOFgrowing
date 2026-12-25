# La posta di Lumacosmo: busta, timbri, scia di stelle, buca delle lettere, specchio e calzino. Stessa scultura a rilievo del suo disegno
import sys
from lumacosmo import *
from lumacosmo import _n
nero=lambda c,k:immagine(np.zeros((N,N,3),np.float32)+esa(c),np.clip(k,0,1))
r=lambda s,q:rumore((N,N),s,q)
def bordo_vivo(m,s,q,k=3):   # sagoma mangiata dal tempo
    return np.clip((sfoca(m,s)-.5+.05*r(4,q)+.05*r(16,q+1))*k*s/2+.5,0,1)
def carta(m,pal,seme,pieghe=(),alto=5):
    H=np.minimum(sfoca(m,5)*2-1,1)*alto+r(60,seme)*2.6+r(18,seme+1)*.9+r(2,seme+2)*.28
    for q in pieghe:solco(H,*q)
    H=riempi(H,m);mac=np.clip(.5*r(46,seme+3)+.35*r(14,seme+4)-.55,0,1);orl=1-sm(.55,1,sfoca(m,16));p=fondi(fondi(pal,('#d8b47c','#94683c','#3a2030'),mac*.5),('#b8925e','#6a4636','#2a1626'),orl*.75)
    return luci(H,p,base=.60,forza=.30,cavo=.03,grana=.018,seme=seme)
CARTA=('#fbf0d2','#d3bb8e','#54384a')
def ink(P,w,c='#2c2348',o=.85):return brush(P,w,.1,.3,c,o)
def busta():   # indirizzo sciolto dal sole e dalla pioggia; il francobollo aspetta la figurina del gioco
    B=[(42,388),(300,382),(620,386),(900,380),(1128,386),(1160,410),(1158,600),(1162,790),(1140,814),(820,810),(500,816),(200,811),(52,815),(38,780),(42,590)];m=bordo_vivo(masc(B),4,31,4)
    C=carta(m,CARTA,41,[([(40,640),(300,628),(640,640),(1160,622)],4,5,3),([(700,382),(690,520),(706,660),(698,814)],4,4,-3),([(46,384),(200,470),(330,560)],3,2.4,1.5),([(1158,800),(1060,730),(990,660)],3,2.4,1.5)])
    # l'inchiostro lavato: righe che ci sono state
    la=np.zeros((N,N),np.float32);R=random.Random(5)
    for k,(x0,x1,y) in enumerate(((470,760,716),(520,790,752),(500,700,786))):
        s,d,t,z=lin([(x0+(x1-x0)*q/14,y+R.uniform(-7,7)) for q in range(15)],16);la[s]=np.maximum(la[s],np.exp(-(d/3.4)**2)*(.35+.65*(np.sin(t*60+k)>-.2)))
    la=np.maximum(sfoca(la,1.5)*.55,sfoca(la,7)*1.5)*np.clip(.55+.5*r(20,51),0,1);C=C*(1-la[...,None]*.62)+esa('#5a4a90')*la[...,None]*.62
    s=ombra(m,8,14,9,.7)+contorno(m,8,7)+immagine(C,m,1)
    # francobollo dentellato
    x0,y0,x1,y1=918,408,1120,616;q=masc([(x0,y0),(x1,y0),(x1,y1),(x0,y1)])
    for i in range(11):
        for x,y in((x0+(x1-x0)*i/10,y0),(x0+(x1-x0)*i/10,y1),(x0,y0+(y1-y0)*i/10),(x1,y0+(y1-y0)*i/10)):q*=1-np.clip(7.4-np.hypot(XX-x,YY-y)+.5,0,1)
    D=carta(q,('#fff8e4','#dccaa4','#6a4a5a'),61,alto=4);f=masc([(x0+20,y0+20),(x1-20,y0+20),(x1-20,y1-20),(x0+20,y1-20)]);V=rampa(('#6a4cc0','#33246e','#120a30'),np.clip(.62-.0030*np.hypot(XX-1019,YY-500)+.05*r(3,71)+.06*np.sin((XX+YY)*.55),0,1));V=V*(1-.4*np.clip(r(9,72)-.6,0,1)[...,None])
    s+=nero('#0c0514',np.pad(sfoca(q,5),((7,0),(4,0)),mode='edge')[:N,:N]*.55*(1-q)*m)+immagine(D,q)+immagine(V,f)
    # annullo postale: cerchi e onde, l'inchiostro ha preso dove ha preso
    pr=np.clip(.72+.42*r(3,81)+.42*r(18,82),0,1);d=np.hypot(XX-858,(YY-520)*1.02);T=np.maximum(np.exp(-((d-74)/3.6)**4),np.exp(-((d-52)/2.6)**4))*(XX<935)
    for k in range(5):T=np.maximum(T,np.exp(-((YY-452-k*32-7*np.sin(XX*.075+k))/2.8)**4)*sm(926,938,XX)*(1-sm(1010,1050,XX)))
    an=np.arctan2(YY-520,XX-858);T=np.maximum(T,(np.abs(d-63)<5)*(np.sin(an*19)>.35)*1.)
    s+=nero('#4a2450',T*pr*.72*m)
    for P_,w in(([(826,520),(850,512),(884,516)],5),([(824,532),(852,528),(890,534)],5),([(832,508),(856,498),(878,500)],4)):s+=ink(P_,w,'#4a2450',.7)
    return s+f'<path d="M820 524l5 -13l5 12l13 1l-10 8l4 13l-12 -7l-11 7l4 -13l-10 -8Z" fill="#4a2450" opacity=".72"/>'
def timbro(c,forma,seme):   # gomma e inchiostro: bordi sporchi, buchi, pressione disuguale
    pr=np.clip(.86+.30*r(3,seme)+.34*r(40,seme+1)-1.1*np.clip(r(6,seme+2)-1.15,0,1),0,1);k=np.clip((sfoca(forma,2.2)-.42+.06*r(2,seme+3))*7,0,1);return nero(c,k*pr*.94)
def seg(P,w,liscia=True):   # tratto pieno di larghezza costante
    M=np.zeros((N,N),np.float32);s,d,t,z=lin(P,w,14,liscia);M[s]=np.clip(w/2-d+.5,0,1);return M
def ok():
    a=math.radians(-9);X=(XX-600)*math.cos(a)+(YY-600)*math.sin(a);Y=-(XX-600)*math.sin(a)+(YY-600)*math.cos(a);d=np.hypot(X/1.0,Y/.80);an=np.arctan2(Y/.8,X);M=(np.abs(d-470)<17)*1.;M=np.maximum(M,(np.abs(d-405)<9)*1.);M=np.maximum(M,(np.abs(d-438)<9)*(np.sin(an*26)>.2))
    for P,w in(([(330,600),(470,730),(560,790)],72),([(560,790),(680,600),(900,400)],72),([(360,470),(480,440),(600,452)],24),([(380,520),(470,500),(560,508)],24)):M=np.maximum(M,seg(P,w))
    return timbro('#1f6a3c',M.astype(np.float32),201)
def no():
    B=[(120,330),(1070,270),(1090,850),(140,910)];o=masc(B);i=masc([(168,378),(1024,324),(1042,802),(186,862)]);j=masc([(198,408),(996,356),(1012,772),(214,830)]);M=(o-i)+(masc([(182,392),(1010,340),(1027,787),(200,846)])-j)*1.
    for P,w,l in(([(880,430),(930,600),(780,712),(560,716),(400,706)],70,True),([(520,560),(372,704),(536,820)],70,False)):M=np.maximum(M,seg(P,w,l))
    return timbro('#a3271f',np.clip(M,0,1).astype(np.float32),211)
def liquido(m,alto,morb,dx=0,dy=0,filo=9,stelle_=170,om=(6,14,9,.62)):   # il cielo colato: una pozza densa e bagnata, bordo tondo, con le stelle dentro
    H=np.maximum(alto*np.clip(sm(.46,1.02,sfoca(m,morb)),0,1)**.8+alto*.5*sm(.5,1,sfoca(m,morb*3)),0)+r(26,97+dx)*alto*.035;H=riempi(H,m);C=np.zeros((N,N,3),np.float32)+esa('#120832');n1,n2=np.clip(.5+.42*r(60,91+dx)+.22*r(20,92),0,1),np.clip(.5+.5*r(50,93+dy)+.2*r(16,94),0,1);C+=(.25+.75*n1[...,None])**2*esa('#5a30c8')+np.clip(n2-.45,0,1)[...,None]*esa('#c0449a')*.95+np.clip(.42-n2,0,1)[...,None]*esa('#1a7a9c')*.7
    l=normali(sfoca(H,2));k=np.clip(l[0]*HV[0]+l[1]*HV[1]+l[2]*HV[2],0,1);d=np.clip(.80+.75*(l[0]*LU[0]+l[1]*LU[1]+l[2]*LU[2]-LU[2]),.25,1.5)[...,None];C=C*d;pi=np.clip(HV[2],0,1)**60;C=C+(1-C)*(np.clip((k**60-pi)/(1-pi),0,1)*.95)[...,None];C=C+(1-C)*(np.clip(l[0]*.7+l[1]*.7-.35,0,1)*.6)[...,None]*esa('#d08aff');rn=np.random.default_rng(12+dx);ys,xs=np.where(sfoca(m,6)>.95)
    for _ in range(stelle_):
        i=int(rn.integers(len(xs)));a,b=int(xs[i]),int(ys[i]);q=np.s_[max(0,b-14):b+15,max(0,a-14):a+15];z=rn.random()**4;e=1.3+z*3.4;g=np.exp(-((XX[q]-a)**2+(YY[q]-b)**2)/(2*e*e))[...,None]*(.4+z*1.2);C[q]=np.clip(C[q]+g*esa(('#ffffff','#ffe8c0','#c8d0ff','#ffc8e8')[int(rn.integers(4))]),0,1)
    return ombra(m,*om)+contorno(m,filo,5)+immagine(C,m,1)
def strisce(L,s,q,sp=.10):   # tratti di larghezza variabile fusi insieme, col bordo che si allarga e si ritira a caso
    M=np.zeros((N,N),np.float32)
    for P,w in L:M=np.maximum(M,tubo_h(P,w,.2)[1])
    return np.clip((sfoca(M,s)-.5+sp*r(34,q)+sp*.5*r(13,q+1))*s*.9+.5,0,1)
goccia_=lambda x,y0,y1,w:([(x,y0),(x+6,(y0+y1)/2),(x-2,y1)],lambda t:w*1.5-w*.85*min(1,t/.55)**.6+w*.42*float(sm(.7,.95,t)))
def scia():   # da tenere in mano: un lembo di cielo che cola, lo stesso del guscio
    m=strisce([([(180,470),(380,360),(620,330),(840,390),(1030,350)],lambda t:210+150*math.sin(t*math.pi)-40*t),([(300,500),(600,520),(860,480)],lambda t:240),goccia_(300,520,860,92),goccia_(520,560,1060,120),goccia_(700,560,820,84),goccia_(880,500,960,100)],12,501)
    return liquido(m,58,15,filo=15,stelle_=150)+stella(420,420,58)+stella(800,450,40)+stella(610,610,34)+stella(520,930,22)
def lunga():   # la passata sul bancone, vista di taglio
    R=random.Random(3);P=[(30+k*81,600+R.uniform(-7,7)) for k in range(15)];w=lambda t:(84+22*math.sin(t*19)+14*math.sin(t*43+1))*min(1,t/.06+.2)*min(1,(1-t)/.16+.05);m=strisce([(P,w)]+[([(x,606),(x+R.uniform(-20,20),646+R.uniform(0,16))],lambda t:70-20*t) for x in(170,470,760,980)],7,511,.09)
    return liquido(m,22,9,3,2,7,190,(3,12,7,.62))+''.join(stella(x,y,z) for x,y,z in((190,592,22),(430,608,16),(640,590,24),(870,604,18),(1010,598,13)))
def traccia():   # sul pavimento: esce da sotto la porta e si allarga venendo verso il bancone
    m=strisce([([(1020,100),(1000,220),(860,320),(620,390),(470,500),(500,660),(640,800),(660,960),(560,1110)],lambda t:34+230*t**1.35),([(470,560),(360,640),(330,700)],lambda t:120-60*t),([(660,900),(840,960),(900,1010)],lambda t:150-80*t)],9,521,.10)
    return liquido(m,34,13,7,5,8,210,(4,14,10,.6))+''.join(stella(x,y,z) for x,y,z in((900,296,17),(600,410,22),(490,600,28),(650,820,34),(590,1000,42)))
BRU=('#f0d28a','#9a6a2c','#2c1420')   # ottone scurito
def graffi(H,m,n,seme):
    R=random.Random(seme);ys,xs=np.where(m>.95)
    for _ in range(n):i=R.randrange(len(xs));x,y=int(xs[i]),int(ys[i]);g=R.uniform(-.5,.5);l=R.uniform(20,90);solco(H,[(x,y),(x+l*.5*math.cos(g),y+l*.5*math.sin(g)),(x+l*math.cos(g+.1),y+l*math.sin(g+.1))],1.8,R.uniform(1,2.6),0,.3,.5)
def buca():   # fessura d'ottone nella porta, con una lettera rimasta a meta' strada
    B=[(120,360),(600,346),(1080,362),(1096,600),(1078,842),(600,858),(124,840),(106,600)];m=masc(cr(B,True));H=np.minimum(sfoca(m,12)*2-1,1)*26+r(70,301)*2.2+r(3,302)*.10-3*np.exp(-((sfoca(m,26)-.80)/.03)**2);f=masc(cr([(250,520),(600,508),(950,520),(968,600),(948,684),(600,694),(252,684),(234,600)],True));H-=sfoca(f,5)*34;H+=12*np.exp(-((sfoca(f,10)-.32)/.14)**2)
    p=fondi(BRU,('#8fb09a','#3f6052','#141c22'),np.clip(.30*r(26,303)+.22*r(7,304)-.30+.75*(1-sm(.5,1,sfoca(m,24)))+.5*sm(.05,.5,sfoca(f,16)),0,1)*.6)
    graffi(H,m,34,5)
    s=ombra(m,14,26,16,.7)+contorno(m,16,9)+immagine(luci(riempi(H,m),p,base=.42,forza=.6,cavo=.03,bagno=.4,luc=26),m,1)+immagine(np.zeros((N,N,3),np.float32)+esa('#0a0510'),f)
    g=masc([(330,470),(560,452),(812,476),(836,636),(600,668),(318,640)]);C=carta(g,CARTA,311,[([(330,470),(560,590),(812,476)],5,8,4)]);b=np.clip(1-(YY-420)/420,0,1);s+=nero('#0a0510',np.pad(sfoca(g,12),((16,0),(8,0)),mode='edge')[:N,:N]*.7*(1-g)*m)+contorno(g,12,3)+immagine(C*(.62+.38*b[...,None]),g,1)
    l=masc([(210,618),(980,618),(980,712),(210,712)])*m*sm(.02,.5,sfoca(masc(cr([(230,634),(600,626),(970,634),(976,704),(600,716),(226,704)],True)),3));s+=nero('#0a0510',sfoca(l,14)*.6*(1-l)*g)+immagine(luci(np.minimum(sfoca(l,9)*2-1,1)*20,p,base=.46,forza=.6,cavo=.03,bagno=.4,luc=26,seme=4),l,1)+brush([(232,636),(600,628),(968,636)],11,.1,.1)
    for x in(176,1026):
        v=np.clip(34-np.hypot(XX-x,YY-600)+.5,0,1);h=np.sqrt(np.clip(1.05-(np.hypot(XX-x,YY-600)/34)**2,0,2))*18;s+=nero('#0a0510',sfoca(v,7)*.8*(1-v)*m)+immagine(luci(np.where(v>0,h,0),BRU,base=.4,forza=.6,cavo=.05,bagno=.4,luc=24),v,1)+brush([(x-20,592),(x+20,610)],9,.1,.1)
    return s
def specchio():   # "tu": uno specchio appannato, dentro ci si vede chi guarda
    e=lambda a,b:np.hypot((XX-600)/a,(YY-520)/b);d=e(330,410);m=np.clip((1-d)*330+.5,0,1);v=np.clip((1-e(232,310))*232+.5,0,1);an=np.arctan2(YY-520,XX-600);k=np.clip(1-((d-.86)/.15)**2,0,1)**.5;H=k*56+np.where((d>.74)&(d<1),np.clip(k,0,1)*(9*np.abs(np.sin(an*14+(d-.86)*9))**.6),0)+r(50,401)*1.2+r(3,404)*.10-5*np.exp(-((d-.755)/.012)**2)
    mn,m2,t,_=tubo_h([(600,900),(598,1010),(604,1130)],lambda t:78+34*math.sin(t*math.pi)+20*float(sm(.8,1,t)),.8);H=somma(H,np.where(m2>0,mn+14,-1e3),14);M=np.maximum(m,m2);p=fondi(BRU,('#8fb09a','#3f6052','#141c22'),np.clip(.35*r(24,402)+.25*r(8,403)-.30+.4*(d>.96),0,1)*.6)
    s=ombra(M,14,24,14,.6)+contorno(M,15,9)+immagine(luci(riempi(np.maximum(H,0),M),p,base=.40,forza=.6,cavo=.03,bagno=.45,luc=24),M,1)
    g=np.clip(.60-.0011*(YY-520)-.0007*(XX-600)+.10*r(60,404),0,1);C=rampa(('#d8c8f4','#7a64b0','#241640'),g);sg=np.maximum(masc(cr([(600,350),(672,384),(690,470),(662,550),(600,584),(538,550),(510,470),(528,384)],True)),masc(cr([(600,560),(700,620),(790,700),(820,900),(380,900),(410,700),(500,620)],True)));sg=sfoca(sg,14);C=C*(1-sg[...,None]*.80)+esa('#160c28')*sg[...,None]*.80
    lu=np.clip(np.exp(-(((XX+YY*.55)-690)/34)**2)+.6*np.exp(-(((XX+YY*.55)-790)/14)**2),0,1);C=C+(1-C)*lu[...,None]*.55;s+=immagine(C,v)+nero('#0c0514',(sfoca(1-v,16)*1.5-.2)*v)+brush([(700,300),(660,370),(700,430),(668,500)],6,.1,.6,'#f4ecff',.8)+brush([(660,370),(610,390)],4,.1,.7,'#f4ecff',.7)
    return s
def calza():   # il calzino della galassia, a maglia come la sciarpa, appeso per l'orlo a un chiodo della mensola
    P=[(520,250),(516,420),(512,580),(560,740),(700,830),(850,850)];H,m,t,u=tubo_h(P,lambda t:250-24*math.sin(t*3)+(26 if t<.10 else 0)-30*float(sm(.86,1,t)),.55,22);L=float(np.hypot(*np.diff(np.array(cr(P,False,20)),axis=0).T).sum());c=(np.arcsin(np.clip(u,-1,1))/math.pi+.5)*11;f=c-np.floor(c)-.5;v=t*L/26+np.abs(f)*1.5+r(9,601)*.10;v=v-np.floor(v)
    co=t<.13;st=np.where(co,np.clip(np.cos((c-np.floor(c)-.5)*math.pi),0,1)**.6*1.2,np.sqrt(np.clip(1-(2*v-1)**2,0,1))*np.clip(1-(np.abs(np.abs(f)-.25)/.25)**2.4,0,1));H=np.where(m>0,H+st*9,0)+r(40,602)*4+r(2,603)*.6
    bk=236-26*np.sqrt(np.clip(1-((XX-520)/136)**2,0,1))*-1;m=m*np.clip(YY-bk+20,0,1);bozza(H,470,770,90,80,34,0,2.4);ta=masc(cr([(392,700),(440,640),(520,690),(560,800),(520,900),(420,860)],True));M=np.maximum(m,bordo_vivo(masc(cr([(400,690),(500,640),(600,760),(600,900),(480,890),(410,820)],True)),6,611));H=riempi(np.maximum(H,(ta>.5)*60),M)
    k=.5+.5*np.sin((t-.13)*math.pi*2*7.5+.12*np.abs(f)*6);ri=np.clip((k-.5)*9+.5,0,1);pal=fondi(('#e88a6a','#a8382c','#381020'),('#f8e2a8','#cc9a50','#4a2430'),ri*(t>.13));VE=('#6cc0ac','#256c66','#0c2430');pal=fondi(pal,VE,np.maximum(np.maximum(sm(.835,.85,t+.006*np.abs(f)),sfoca(ta,2)*(t<.80)),(co)*1.))
    R=random.Random(4);y,x=np.where((sfoca(M,2)>.4)&(sfoca(M,2)<.7));p=''
    for _ in range(150):i=R.randrange(len(x));g=R.uniform(0,6.28);p+=brush([(x[i],y[i]),(x[i]+math.cos(g)*12,y[i]+math.sin(g)*12),(x[i]+math.cos(g+.5)*R.uniform(16,30),y[i]+math.sin(g+.5)*R.uniform(16,30))],3.4,.1,.7,R.choice(('#e88a6a','#cc9a50','#381020')),.8)
    q=[(432,262),(416,206),(440,160),(482,164),(494,214),(474,268)];ap=masc(cr([(386,236),(430,216),(520,208),(610,216),(654,236),(612,256),(520,264),(430,256)],True));fo=contorno(ap,14,3)+immagine(rampa(('#2c6a60','#12302e','#0a0c14'),np.clip(.75-(YY-206)/70+.1*r(4,620),0,1)),ap,1)
    return fo+ombra(M,18,30,18,.6)+contorno(M,18,8)+immagine(luci(H,pal,base=.42,forza=.60,cavo=.030,grana=.03,seme=9),M,1)+p+brush(q,17,.05,.05)+brush(q,8,.05,.05,'#6cc0ac')
COSE=dict(busta=busta,ok=ok,no=no,scia=scia,lunga=lunga,traccia=traccia,buca=buca,specchio=specchio,calza=calza)
def fa(n):random.seed(700+len(n)*7);_n[0]=20000+list(COSE).index(n)*500;scrivi('po-'+n,COSE[n]())
if __name__=='__main__':
    from multiprocessing import Pool
    with Pool(4) as p:p.map(fa,sys.argv[1:] or list(COSE),1)
