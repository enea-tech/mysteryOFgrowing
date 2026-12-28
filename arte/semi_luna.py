# I semi delle sei piante della Luna, quello che serve per curarle (il ghiaccio di cratere, l'acaro della polvere) e il loro posto sul bancone della casa lunare:
# una lastra di pietra e, quando e' vuota, un cratere che e' una bocca aperta e aspetta il seme sulla lingua. python3 semi_luna.py seme-crateria|...|tutti
import sys
from semi_palude import *
from semi_palude import _n
PIE,OLI,VIO=('#d8d2dc','#8a8496','#2a2438'),('#c2c0a0','#6c7058','#1e2220'),('#b0a4c8','#5c5078','#1a1430')
CARN,GOLA=('#e0949a','#8c3a48','#2c0c1c'),('#5a1826','#260a14','#0a0408')
def crat(H,x,y,rx,ry,h=1.):   # un cratere: orlo alzato, fondo liscio
    r=np.hypot((XX-x)/rx,(YY-y)/ry);return H+h*(rx*.16*np.exp(-((r-1.06)/.20)**2)-rx*.34*sm(1.02,.55,r))
def sasso(H,seme):return H+rm_(26,seme)*5+rm_(9,seme+1)*2.4+rm_(4,seme+2)*1.1
def pietra(seme,k=1.):return tinge(tinge(PIE,OLI,sm(-.5,1.3,rm_(60,seme))*k),VIO,sm(.2,1.5,rm_(44,seme+1))*.8)
def crepa(H,P,w,d,seme):return solco(H,P,w,d,seme,.25,.3)
def dente(x,y,w,l,g,seme,pal=('#f4ead0','#b8a27a','#4a3828')):   # radice in (x,y), punta verso g
    a=math.radians(g);G=lambda u,v:(x+u*math.cos(a)-v*math.sin(a),y+u*math.sin(a)+v*math.cos(a));T=[G(-w*.5,0),G(-w*.54,-l*.5),G(-w*.36,-l*.92),G(0,-l),G(w*.38,-l*.90),G(w*.54,-l*.5),G(w*.5,0)];mt=masc(cr(T,True,5));return pelle(gonfia(mt,14,180,3),mt,pal,seme,3.8,(3,6,5,.6),bagno=1.,luc=14)
# ═══ i sei semi
def crateria():   # un meteorite appena caduto: dalle crepe esce la brace, e da una crepa guarda gia' dove andra' a sbattere
    Q=[(560,196),(690,180),(800,250),(900,350),(960,500),(930,640),(950,770),(850,900),(720,960),(580,1000),(440,950),(320,880),(270,740),(230,600),(280,450),(340,330),(450,260)];m=masc(cr(Q,True));m=np.clip((sfoca(m,4)+.10*rm_(26,3001)-.5)*7+.5,0,1);H=sasso(gonfia(m,190,1900),3002)
    for x,y,a,b in((410,460,74,58),(770,880,64,44),(850,470,46,42),(360,770,50,44),(610,280,60,36)):H=crat(H,x,y,a,b)
    CR=(([(690,300),(660,380),(700,452),(664,520)],20),([(700,452),(790,430),(860,380)],13),([(560,760),(520,840),(556,900),(520,970)],20),([(690,772),(780,790),(860,740),(930,752)],16),([(470,640),(380,650),(320,610),(250,640)],16));br=np.zeros((N,N),np.float32)
    for P,w in CR:_h,mb,t,u=tubo_h(P,lambda t,w=w:w*(1-.7*abs(2*t-1)**1.6));br=np.maximum(br,mb)
    O=[(430,640),(500,560),(600,524),(700,546),(782,630),(720,716),(610,764),(500,736)];lid=masc(cr(O,True));bo=sfoca(lid,14);H=H-30*sfoca(br,5)+26*np.exp(-((bo-.28)/.17)**2)-46*sm(.5,.9,bo);p=tinge(('#a89a98','#564a54','#17101c'),('#8a7a70','#40343a','#120c14'),rm_(30,3006)*.6+.4);ca=np.clip(sfoca(np.maximum(br,lid*.6),26)*1.5,0,1)
    C=rendi(H,m,p,seme=3004,base=.33,forza=.66,bagno=.2,luc=22,cavo=.044,viola=.3,verde=.03);C=1-(1-C)*(1-ca[...,None]*.60*esa('#ff7a24'));s=posa(C,m,11,3005);s+=immagine(rampa(('#fff0a8','#ff9a2c','#a82c0c'),np.clip(1.05-sfoca(br,4)*1.1+.2*rm_(8,3007),0,1)),br*sm(.2,.6,sfoca(br,3)))
    s+=clip_m(lid,iride(612,642,128,('#ffd860','#d07420','#481408'),3010,0,(.30,.62),6,-16))
    for P,w in(([(424,640),(500,566),(600,528),(700,550),(790,632)],27),([(786,632),(720,712),(610,758),(502,732),(426,644)],20)):Hb,mb,t,u=tubo_h(P,lambda t,w=w:w*(.4+.6*math.sin(math.pi*min(1,max(0,t)))));s+=pelle(np.maximum(Hb,0)+rm_(6,3012)*2,mb,('#b8a298','#5e4a50','#1a1018'),3013,5,(4,10,8,.7))
    return s
def muschio():   # un batuffolo di muschio: dentro ha gia' l'inquilino. Si vedono la coda e due incisivi
    s=''
    C_=[(860,760),(960,820),(1050,800),(1080,700),(1010,640),(950,690),(985,745)];Hb,mb,t,u=tubo_h(C_,lambda t:30-23*t);s+=pelle(np.maximum(Hb,0)+3*np.sin(t*150)+rm_(5,3101),mb,('#e8a8a0','#96505c','#30121e'),3102,6,(8,14,9,.6))
    R=random.Random(31);G=[]
    for k in range(34):a=k*2.399;r=26+288*math.sqrt((k+.5)/34);G.append((590+math.cos(a)*r,620+math.sin(a)*r*.96,R.uniform(74,104)*(1.08-.25*r/320)))
    G.sort(key=lambda q:-math.hypot(q[0]-590,q[1]-620));H=np.zeros((N,N),np.float32)-9e3
    for x,y,a in G:r=np.hypot(XX-x,YY-y)/a;H=np.maximum(H,np.where(r<1,np.sqrt(np.clip(1-r*r,0,1))*a*.8+90*np.sqrt(np.clip(1-((x-590)/390)**2-((y-620)/380)**2,0,1)),-9e3))
    m=np.clip((sfoca((H>-1)*1.,3)-.5)*5+.5,0,1);H=np.maximum(H,0)+rm_(10,3104)*7+rm_(4,3105)*3.2;n=rm_(26,3106);p=tinge(('#c8d088','#64803c','#16240f'),('#90b478','#3c6440','#0c1c18'),n+.4);p=tinge(p,('#e0d890','#8a8a3c','#22260f'),sm(.5,1.6,rm_(12,3107)))
    bo_=masc(cr([(440,650),(520,604),(610,592),(700,612),(764,664),(720,752),(612,790),(500,756)],True));bo=sfoca(bo_,13);H=H-60*sm(.35,.9,bo);s+=pelle(H,m,p,3108,10,bagno=.1,cavo=.05)
    s+=contorno(bo_,5,3110)+immagine(rampa(GOLA,np.clip(.35+.5*sm(620,780,YY),0,1)),bo_)
    for x,y in((512,672),(706,676)):s+=iride(x,y,30,('#ff9a5a','#b03a1c','#3a0a08'),3111+x,0,(.5,.5),4,3)   # gli occhietti, nel buio
    s+=dente(584,706,46,-106,4,3114)+dente(634,708,46,-98,-3,3115)
    for x,g in((452,-24),(470,10),(766,18),(752,-14)):s+=brush([(x,690),(x+(x-600)*.35,684+g),(x+(x-600)*.85,690+g*2.6)],5,.05,.9,'#efe6dc',.95)
    # tre spore sugli steli
    for P,r in(([(470,330),(440,220),(500,150)],34),([(640,300),(660,190),(730,150)],30),([(780,390),(860,300),(930,310)],26)):Hb,mb,t,u=tubo_h(P,lambda t:9.);s=pelle(np.maximum(Hb,0),mb,('#d0905c','#7c4424','#24100c'),3120+r,4)+s;mb,rb,ub,vb=disco(P[-1][0],P[-1][1],r*1.25,r);s+=pelle(np.sqrt(np.clip(1-rb*rb,0,1))*r+3*np.sin(ub*9),mb,('#f0a868','#a8582c','#34140c'),3130+r,5,bagno=.6)
    return s
def girasasso():   # un seme di girasole di pietra: si e' aperto a furia di girarsi, e dentro il Sole e' gia' coperto
    Q=[(600,150),(700,250),(800,400),(866,570),(884,740),(830,900),(720,1000),(600,1036),(480,1000),(370,900),(316,740),(334,570),(400,400),(500,250)];m=masc(cr(Q,True));H=gonfia(m,170,1900);tw=(YY-600)*.10;X=(XX-600+20*np.sin(YY/150))/(70+230*np.sqrt(np.clip((YY-140)/760,0,1)))
    st=np.sin(X*7.2+.4+rm_(60,3201)*.30);H+=st*7+rm_(30,3202)*4+rm_(6,3203)*1.8;p=tinge(('#e8dfd0','#9a8c86','#30263a'),('#5c5468','#302a40','#0e0a18'),sm(.12,-.12,st+.10*rm_(9,3204)));p=tinge(p,('#e0b450','#94641c','#2e180c'),sm(.6,1.5,rm_(40,3205))*sm(.0,.3,st)*.8)
    f=masc(cr([(596,300),(660,420),(716,560),(700,700),(640,800),(590,860),(540,780),(498,660),(500,520),(552,400)],True));bo=sfoca(f,14);H=H+24*np.exp(-((bo-.24)/.15)**2)-64*sm(.45,.9,bo);p=tinge(p,('#b8a094','#604a50','#1c1020'),np.exp(-((bo-.28)/.2)**2)*.7);C=rendi(H,m,p,seme=3206,base=.35,forza=.64,bagno=.35,luc=26,cavo=.042,viola=.32,verde=.04);lu=np.clip(sfoca(f,40)*1.2,0,1)[...,None];C=1-(1-C)*(1-lu*.40*esa('#ffb03c'));s=posa(C,m,11,3207)
    s+=contorno(f,6,3208)+immagine(rampa(('#5a2c48','#241026','#0a0410'),np.clip(.2+.7*sm(300,860,YY),0,1)),f);r=np.hypot(XX-604,YY-600);co=np.arctan2(YY-600,XX-604);ra=.5+.5*np.sin(co*17+rm_(20,3209)*2);fi=np.clip(np.exp(-np.maximum(0,r-86)/(22+26*ra))*1.05,0,1)*sm(82,88,r);s+=clip_m(f,immagine(rampa(('#fff8d0','#ffb030','#a83408'),np.clip(1.1-fi*1.2,0,1)),fi)+immagine(np.zeros((N,N,3),np.float32)+esa('#0a0610'),sm(90,85,r))+lente(570,566,20,12,-30,.55))
    for P in([(600,1036),(604,1080),(590,1120)],):Hb,mb,t,u=tubo_h(P,lambda t:20-12*t);s=pelle(np.maximum(Hb,0),mb,OLI,3214,5)+s
    s+=''.join(brush(P,w,.05,.8,'#120812',.9) for P,w in(([(700,560),(760,520),(800,540)],6),([(506,700),(452,730),(420,712)],6),([(640,800),(680,860),(660,900)],6)));return s
def polverella():   # un grumo di polvere calpestato: nell'impronta e' rimasto un occhio
    m,r,u,v=disco(600,620,372,356);m=np.clip((sfoca(m,5)+.14*rm_(30,3301)+.05*rm_(7,3302)-.5)*6+.5,0,1);H=np.sqrt(np.clip(1-r*r,0,1))*250;H=np.where(m>.02,np.maximum(H,0),0)+rm_(40,3303)*7+rm_(12,3304)*4+rm_(4,3305)*1.8;p=tinge(('#d2dcf0','#8492b0','#28304e'),PIE,sm(-.4,1.2,rm_(50,3306)))
    for x,y,a,b in((340,520,44,40),(890,760,46,42),(420,880,50,36)):H=crat(H,x,y,a,b)
    g=math.radians(17);c_,s_=math.cos(g),math.sin(g);X,Y=(XX-630)*c_+(YY-600)*s_,-(XX-630)*s_+(YY-600)*c_;w=132+22*np.sin((Y+40)/120.)-40*sm(60,150,Y)*sm(230,150,Y);or_=np.clip((w-np.abs(X))/6,0,1)*np.clip((262-np.abs(Y))/6,0,1);orl=np.clip((np.sqrt(np.clip(1-(np.clip(np.abs(Y)-150,0,112)/112)**2,0,1))*w-np.abs(X))/6,0,1)*(np.abs(Y)<262);im=sfoca(orl,4);H=H+20*np.exp(-((sfoca(orl,12)-.24)/.15)**2)-46*im+22*im*sm(-.15,.35,np.sin(Y/13.5+.25*np.sin(X/40)))*sm(1.,.86,np.abs(X)/np.maximum(w,1))
    p=tinge(p,('#8a94b4','#4a5474','#141a30'),im*.72);s=pelle(H,m,p,3307,11,bagno=.05,forza=.68)
    lid=masc(cr([(520,560),(572,512),(640,500),(706,528),(738,590),(690,640),(620,652),(556,622)],True));s+=ombra(lid,0,0,10,.7)+clip_m(lid,iride(634,578,86,('#f0dc50','#b08a1c','#38240a'),3310,0,(.28,.66),4,4))
    for P,w in(([(514,562),(572,512),(640,498),(708,526),(744,592)],19),([(742,592),(690,642),(620,654),(554,624),(516,564)],15)):Hb,mb,t,u=tubo_h(P,lambda t,w=w:w*(.4+.6*math.sin(math.pi*min(1,max(0,t)))));s+=pelle(np.maximum(Hb,0)+rm_(5,3312)*1.6,mb,('#b8c0d8','#66708c','#1c2038'),3313,4.5,(3,7,6,.65))
    R=random.Random(3)
    for k in range(13):a=R.uniform(-2.6,.2);l=R.uniform(392,450);q=R.uniform(7,19);mb,rb,ub,vb=disco(600+math.cos(a)*l,620+math.sin(a)*l*.95,q,q*.8);s+=pelle(np.sqrt(np.clip(1-rb*rb,0,1))*q,mb,PIE,3320+k,3.6)
    return s
def gesso():   # un uovo di gesso: dove si e' rotto si vede che dentro c'e' il vuoto, e che il vuoto ti guarda
    Q=[(600,160),(710,200),(800,300),(866,450),(896,620),(880,790),(810,930),(700,1010),(600,1030),(500,1010),(390,930),(320,790),(304,620),(334,450),(400,300),(490,200)];m=masc(cr(Q,True));H=sasso(gonfia(m,200,2200),3401);k=np.clip(.3+.5*rm_(50,3402)+.5*sm(620,1000,YY),0,1);p=tinge(('#fbf6ea','#b8aeae','#4a4058'),('#c8bfae','#786e6c','#28202e'),k);p=tinge(p,('#c88a5c','#7c4428','#2a120e'),np.exp(-((XX-430)/20)**2)*sm(560,640,YY)*sm(960,820,YY)*.8)
    B=[(474,430),(530,340),(640,296),(742,326),(760,404),(834,440),(852,560),(800,604),(834,700),(764,778),(650,796),(606,738),(536,752),(462,690),(492,606),(436,530)];f=masc(B);f=sfoca(f,2.);bo=sfoca(f,9);H=H+12*np.exp(-((bo-.25)/.15)**2)-50*sm(.5,.95,bo)
    for P,w in(([(530,340),(496,290),(516,240),(478,210)],9),([(834,700),(856,750),(830,820),(846,860)],9),([(650,796),(630,860),(660,920)],10),([(462,690),(410,670),(368,712)],8)):solco(H,P,w,14,6,.2,.6)
    s=pelle(H,m,p,3404,11,bagno=.12,base=.38);R=random.Random(8);ne=np.clip(.5+.5*rm_(60,3405),0,1);st=''.join(f'<circle cx="{R.uniform(440,840):.0f}" cy="{R.uniform(300,780):.0f}" r="{R.choice([2.4,3,3.6,5.5]):.1f}" fill="{R.choice(["#ffffff","#cfd8ff","#ffe9b0"])}"/>' for _ in range(56))
    s+=clip_m(f,immagine(rampa(('#5a48b0','#241a60','#0a0624'),np.clip(1-ne*.9,0,1)),np.ones((N,N),np.float32))+st);o=''
    for i,x in enumerate((578,712)):q=1-2*i;l=masc(cr([(x-52,548+q*8),(x-20,522),(x+24,522),(x+52,548-q*8),(x+18,576),(x-20,576)],True));o+=ombra(l,0,0,12,.8)+contorno(l,6,3412+i)+clip_m(l,iride(x,550,48,('#ffe45a','#e09a18','#5a2c08'),3410+i,0,(.22,.8),0,0))
    s+=clip_m(f,o+immagine(np.zeros((N,N,3),np.float32)+esa('#06031a'),np.clip(1-sfoca(np.roll(np.roll(f,16,0),8,1),12),0,1)*.85));an=np.clip(sfoca(f,3)-sfoca(f,9),0,1)
    for i in range(len(B)):   # lo spessore del guscio, chiaro e granuloso
        a,b=B[i],B[(i+1)%len(B)];s+=brush([a,((a[0]+b[0])/2,(a[1]+b[1])/2),b],13,.05,.05,INK,1)+brush([(a[0]+2,a[1]+3),((a[0]+b[0])/2+2,(a[1]+b[1])/2+3),(b[0]+2,b[1]+3)],6.4,.05,.05,'#efe8d8',.95)
    for P in([(384,470),(330,440),(296,392)],[(862,860),(920,880),(950,930)]):Hb,mb,t,u=tubo_h(P,lambda t:11-3*t);s+=pelle(np.maximum(Hb,0)+2*np.sin(t*50),mb,('#d08a58','#7c4024','#240e0c'),3420+P[0][0],4,(3,7,5,.6))   # i ferri dell'armatura
    return s
def marea():   # un pianetino gia' scocciato, con i suoi sassi attorno
    R=random.Random(12);D_,A_=[],[]
    for k in range(17):
        a=k/17*6.283+R.uniform(-.09,.09);x,y=600+math.cos(a)*505,650+math.sin(a)*176;g=math.radians(-15);x,y=600+(x-600)*math.cos(g)-(y-600)*math.sin(g),600+(x-600)*math.sin(g)+(y-600)*math.cos(g);q=R.uniform(24,38)*(1+.20*math.sin(a));P=[(x+math.cos(b)*q*R.uniform(.8,1.15),y+math.sin(b)*q*R.uniform(.7,1.)) for b in np.linspace(0,6.283,8)[:-1]];mb=masc(cr(P,True,4));(A_ if math.sin(a)>0 else D_).append(pelle(gonfia(mb,q*.8,300,3)+rm_(5,3500+k)*1.6,mb,tinge(PIE,OLI,np.float32(R.random())*np.ones((N,N),np.float32)),3510+k,5,(5,10,7,.6)))
    m,r,u,v=disco(600,600,318);H=np.sqrt(np.clip(1-r*r,0,1))*250;H=sasso(H,3530)
    for x,y,a,b in((420,470,44,38),(740,410,52,40),(800,690,40,42),(450,760,46,36)):H=crat(H,x,y,a,b)
    for P,w,d in(([(470,470),(540,506),(590,520)],12,16),([(730,466),(660,500),(618,520)],12,16),([(480,430),(560,420),(700,424)],9,9),([(500,690),(470,740),(478,800)],10,14),([(706,690),(742,740),(730,800)],10,14)):solco(H,P,w,d,8,.2,.3)
    bozza(H,604,628,46,62,34)
    p=pietra(3540);s=pelle(H,m,p,3541,10,bagno=.15)
    for i,x in enumerate((506,702)):   # palpebre a mezz'asta
        q=1-2*i;l=masc(cr([(x-54,572-q*4),(x-20,562),(x+22,562),(x+54,572+q*4),(x+20,602),(x-20,602)],True));s+=clip_m(l,iride(x,580,46,('#e8c050','#9a6418','#34180a'),3550+i,0,(.36,.42),6,2));s+=''.join(brush(P,w,.15,.2,c,1) for P,w,c in(([(x-60,574-q*6),(x-20,556),(x+22,556),(x+60,574+q*6)],13,INK),([(x-54,574),(x-20,604),(x+20,604),(x+54,574)],7,INK),([(x-40,628),(x,642),(x+40,628)],5,INK)))
    s+=brush([(566,690),(580,706),(604,700),(630,706),(644,688)],8,.2,.2)+brush([(500,790),(560,762),(610,758),(660,764),(712,796)],13,.15,.15)+brush([(560,820),(610,808),(656,822)],6,.2,.3)
    return ''.join(D_)+s+''.join(A_)
# ═══ per curarle
def ghiaccio():   # ghiaccio vecchio di cratere: dentro c'e' qualcuno che aspettava il disgelo
    Q=[(520,130),(680,170),(760,300),(900,420),(870,620),(920,800),(790,960),(610,1050),(430,980),(300,840),(330,640),(270,470),(400,330)];m=masc(Q);m=np.clip((sfoca(m,3)-.5)*4+.5,0,1);H=gonfia(m,110,1300);F_=[((520,130),(560,420)),((760,300),(560,420)),((560,420),(420,620)),((330,640),(420,620)),((420,620),(500,820)),((500,820),(430,980)),((500,820),(740,760)),((740,760),(920,800)),((740,760),(760,520)),((760,520),(900,420)),((760,520),(560,420))]
    fa=np.zeros((N,N),np.float32)
    for (x0,y0),(x1,y1) in F_:L=math.hypot(x1-x0,y1-y0);t=np.clip(((XX-x0)*(x1-x0)+(YY-y0)*(y1-y0))/L**2,0,1);fa=np.maximum(fa,np.exp(-((np.hypot(XX-x0-t*(x1-x0),YY-y0-t*(y1-y0)))/7)**2))
    for (a,b,c),h in(((-.4,-.9,0),40),((.8,-.3,0),26),((-.8,.4,0),30)):H+=h*np.clip(((XX-600)*a+(YY-600)*b)/420,0,1)
    n=rm_(50,3601);p=tinge(('#e8fbff','#7cc4e0','#1c4a70'),('#c0c8ff','#5a68b8','#161c50'),sm(-.4,1.3,n+(YY-600)/500));C=rendi(H+rm_(8,3602)*.8,m,p,seme=3603,base=.46,forza=.5,bagno=1.6,luc=40,viola=.2,verde=0);C=1-(1-C)*(1-(fa*m)[...,None]*.55);s=posa(C,m,12,3604)
    l=masc(cr([(500,650),(556,590),(640,580),(712,612),(752,672),(690,730),(610,744),(540,716)],True));s+=immagine(np.zeros((N,N,3),np.float32)+esa('#123a60'),np.clip(sfoca(l,22),0,1)*.75)+clip_m(l,iride(628,662,88,('#a8f0ff','#3a88b8','#0c2844'),3610,.30,(.42,.42),-4,-6))
    s+=brush([(494,652),(556,588),(640,576),(716,610),(760,674)],12,.15,.15,'#0c2440',.9)+brush([(756,676),(690,734),(610,748),(538,720),(498,656)],7,.2,.2,'#0c2440',.85)+immagine(np.ones((N,N,3),np.float32)*esa('#d8f6ff'),l*.20)
    return s+lente(450,470,30,96,24,.9)+lente(830,560,18,70,-10,.7)+''.join(f'<circle cx="{x}" cy="{y}" r="{q}" fill="none" stroke="#eafcff" stroke-width="4" opacity=".75"/>' for x,y,q in((470,860,15),(520,900,9),(800,860,12),(400,720,8)))
def acaro():   # l'acaro della polvere lunare: otto zampe, pancia piena e una bocca da persona
    s='';Z=[]
    for q in(-1,1):
        for i,(a,b,c) in enumerate((((190,-190),(300,-330),(370,-250)),((250,-90),(400,-170),(480,-50)),((250,50),(410,50),(470,190)),((200,170),(320,260),(330,400)))):Z.append(([(600+q*120,620+i*30-60),(600+q*a[0],620+a[1]),(600+q*b[0],620+b[1]),(600+q*c[0],620+c[1])],i,q))
    for P,i,q in Z:Hb,mb,t,u=tubo_h(P,lambda t:(30-15*t)*(1+.34*math.exp(-((t-.36)/.05)**2)+.34*math.exp(-((t-.70)/.05)**2)));s+=pelle(np.maximum(Hb,0)+rm_(5,3701+i)*1.4,mb,('#d8b8c0','#805a72','#241430'),3702+i+4*(q>0),7,(6,14,10,.6),bagno=.6);x,y=P[-1];s+=brush([(x,y),(x+q*10,y+22),(x-q*2,y+44)],9,.05,.9,INK)
    m,r,u,v=disco(600,620,282,272);H=np.sqrt(np.clip(1-r**2.4,0,1))*190;H+=5*np.sin(r*34+rm_(40,3710))*sm(.35,.7,r)+rm_(30,3711)*6+rm_(5,3712)*1.8;p=tinge(('#e4cfd8','#94748c','#2c1c38'),('#c8c0a0','#706a58','#201c22'),sm(-.2,1.4,rm_(46,3713)+v*.6));p=tinge(p,('#e8909a','#963c50','#300e1e'),np.exp(-((u/.55)**2+((v-.30)/.42)**2))*.7)
    g=masc(cr([(474,700),(530,654),(600,664),(672,654),(728,700),(690,780),(602,806),(514,782)],True));bo=sfoca(g,12);H=H+16*np.exp(-((bo-.24)/.15)**2)-40*sm(.5,.9,bo);s+=pelle(H,m,p,3714,11,(12,22,16,.62),bagno=.7,luc=30)+contorno(g,6,3740)+immagine(rampa(GOLA,np.clip(.3+sm(660,800,YY)*.4,0,1)),g)
    s+=clip_m(g,''.join(dente(x,662+abs(x-601)*.08,w,-h,0,3720+i) for i,(x,w,h) in enumerate(((520,34,34),(556,38,44),(597,42,50),(638,40,46),(676,34,36))))+''.join(dente(x,806,w,h,0,3730+i) for i,(x,w,h) in enumerate(((562,36,34),(600,38,38),(638,36,34)))))
    for x,y,a in((520,556,46),(680,550,46),(598,500,30),(446,600,20),(752,594,20)):s+=ombra(disco(x,y,a)[0],3,6,6,.6)+contorno(disco(x,y,a)[0],5,3741)+iride(x,y,a,('#f0605a','#981c2c','#2c0610'),3742+x,0,(.44,.44),(600-x)*.05,5)
    R=random.Random(5)
    for k in range(40):
        a=k/40*6.283+R.uniform(-.06,.06)
        if .9<a<2.2:continue
        x,y=600+math.cos(a)*276,620+math.sin(a)*266;l=R.uniform(28,70);s+=brush([(x,y),(x+math.cos(a+.1)*l*.5,y+math.sin(a+.1)*l*.5),(x+math.cos(a+.35)*l,y+math.sin(a+.35)*l)],5,.05,.9,'#241430',.92)
    return s
# ═══ il posto sul bancone
def lastra():   # una fetta di Luna: sopra i crateri, di fianco gli strati
    cx,cy,rx,ry,h=600.,960.,520.,118.,96.;n=rm_(40,3801);a_=np.arctan2((YY-cy)/ry,(XX-cx)/rx);k=1+.030*np.sin(a_*5+1)+.018*np.sin(a_*11+2)+.012*rm_(24,3802);r=np.hypot((XX-cx)/rx,(YY-cy)/ry)/k;m0=np.clip((1-r)*ry+.5,0,1);X=np.clip((XX-cx)/rx,-1,1)
    fr=np.max(np.where(m0>.5,YY,0),0);fr=np.where(fr>0,fr,cy);giu_=h*(1-.18*np.abs(X[0])**3)+2.4*np.sin(XX[0]/31.)+2.6*rm_(30,3803)[600];mb=np.clip(YY-cy+.5,0,1)*np.clip(fr[None]+giu_[None]-YY+.5,0,1)*(np.max(m0,0)[None]>.5);mb=np.maximum(np.clip((sfoca(mb.astype(np.float32),2)-.5)*4+.5,0,1),m0);d=(YY-fr[None])/h
    Hb=np.sqrt(np.clip(1-X*X,0,1))*rx*.5+rm_(26,3804)*8+rm_(7,3805)*3.4-9*np.exp(-((d-.34-.05*n)/.045)**2)-9*np.exp(-((d-.68-.05*n)/.045)**2)+12*np.abs(rm_(18,3806));s=pelle(Hb,mb,tinge(tinge(('#b8b0be','#665e74','#1c162a'),OLI,sm(-.2,1.6,rm_(60,3807))),('#8a7c94','#443a58','#120c20'),sm(.55,1.,d)),3808,11,(10,26,18,.7),bagno=.1)
    H=15*np.sqrt(np.clip(1-r**10,0,1))+rm_(34,3810)*5+rm_(9,3811)*2+rm_(4,3812)*1.
    for x,y,a,b in((250,930,70,17),(900,1000,84,22),(420,1030,52,13),(800,890,60,13),(980,930,36,9),(330,1000,28,8)):q=np.hypot((XX-x)/a,(YY-y)/b);H=H+9*np.exp(-((q-1.08)/.2)**2)-13*sm(1.,.5,q)
    s+=pelle(H,m0,tinge(('#dcd6e0','#928c9c','#2e283c'),OLI,sm(-.2,1.6,rm_(70,3813))*.8),3814,8,None,bagno=.06)
    return s+''.join(brush(P,w,.05,.85,INK,.85) for P,w in(([(190,1050),(206,1092),(198,1120)],6),([(520,1082),(532,1130),(522,1160)],6),([(840,1066),(830,1110),(846,1140)],6),([(1010,1010),(1024,1046)],5)))
def bocca():   # il posto vuoto: nella polvere un cratere, il cratere e' una bocca aperta, la lingua aspetta il seme
    Q=[(190,1010),(250,930),(330,880),(420,836),(520,812),(600,806),(690,812),(780,838),(870,884),(950,934),(1010,1010),(900,1056),(760,1080),(600,1088),(440,1080),(300,1056)];m=masc(cr(Q,True));m=np.clip((sfoca(m,4)+.05*rm_(18,3901)-.5)*7+.5,0,1);H=gonfia(m,130,1700)+rm_(34,3902)*8+rm_(12,3903)*4+rm_(4,3904)*1.6
    for x,y,a,b in((300,980,38,18),(906,976,44,20),(420,1050,30,12),(790,1052,26,11)):H=crat(H,x,y,a,b,.7)
    B=[(402,884),(470,838),(560,822),(650,822),(740,840),(804,886),(770,944),(690,980),(600,990),(510,980),(436,946)];g=masc(cr(B,True));bo=sfoca(g,16);H=H+34*np.exp(-((bo-.22)/.16)**2)-50*sm(.5,.9,bo);p=tinge(pietra(3905),('#d0a0a0','#7c4858','#261020'),np.exp(-((bo-.34)/.16)**2)*.75);s=pelle(H,m,p,3906,10,(8,18,14,.6),bagno=.06,forza=.66)
    s+=contorno(g,6,3907)+immagine(rampa(GOLA,np.clip(.25+.8*sm(990,830,YY),0,1)),g)
    Q=random.Random(6);s+=''.join(dente(x,y-6,w,-h,k,3910+i) for i,(x,y,w,h,k) in enumerate(((456,852,40,40,12),(500,838,42,52,6),(548,829,46,60,3),(601,826,48,58,0),(654,829,46,62,-3),(702,838,42,48,-6),(748,854,38,40,-12))))   # quelli di sopra
    L=[(520,950),(528,900),(566,872),(604,866),(642,872),(680,900),(690,950),(700,1010),(690,1062),(650,1100),(604,1110),(558,1100),(518,1062),(508,1010)];ml=masc(cr(L,True));Hl=gonfia(ml,60,800)+rm_(6,3920)*2.4+rm_(3,3921)*1.2;solco(Hl,[(604,880),(600,960),(606,1040),(602,1084)],14,16,8,.1,.4);s+=pelle(Hl,ml,tinge(CARN,('#b06a80','#64283e','#200a18'),sm(1000,880,YY)),3922,8,(4,16,14,.7),bagno=1.1,luc=26)
    s+=''.join(dente(x,y+4,w,h,k,3930+i) for i,(x,y,w,h,k) in enumerate(((452,950,38,40,-14),(492,972,40,46,-6),(716,972,40,44,6),(756,950,38,40,14))))+lente(560,930,12,34,8,.7)+lente(648,1060,9,24,-20,.6)
    BA=[(690,1040),(702,1090),(696,1130)];Hb,mb,t,u=tubo_h(BA,lambda t:6+4*t+8*math.exp(-((t-.96)/.07)**2));return s+pelle(np.maximum(Hb,0),mb,('#f0f6ff','#a8b8d0','#4a5878'),3940,3,(3,6,5,.4),bagno=1.6,luc=12)
PZ={'seme-crateria':crateria,'seme-muschio':muschio,'seme-girasasso':girasasso,'seme-polverella':polverella,'seme-gesso':gesso,'seme-marea':marea,'ghiaccio-luna':ghiaccio,'acaro':acaro,'posto-lastra':lastra,'posto-bocca':bocca}
def esporta(S):   # come quelli della Palude: i semi riempiono il quadrato, lastra e bocca restano nella stessa inquadratura delle piante
    from PIL import Image
    for n in PZ:
        a=Image.open(f'fin/{n}.png').convert('RGBA');t=208 if n[:5]=='seme-' else 192
        if n[:5]=='posto':a.resize((480,480),Image.LANCZOS).save(S+n+'.webp',quality=88,method=6);continue
        b=a.getchannel('A').point(lambda v:255*(v>70)).getbbox();l=max(b[2]-b[0],b[3]-b[1])*1.03;x,y=(b[0]+b[2])/2,(b[1]+b[3])/2;a.crop(tuple(round(v) for v in(x-l/2,y-l/2,x+l/2,y+l/2))).resize((t,t),Image.LANCZOS).save(S+n+'.webp',quality=90,method=6)
if __name__=='__main__':
    if sys.argv[1]=='nomi':print(*PZ);sys.exit()
    if sys.argv[1]=='esporta':esporta(sys.argv[2]);sys.exit()
    for n in sys.argv[1:] if sys.argv[1]!='tutti' else PZ:random.seed(3000);_n[0]=3000000+list(PZ).index(n)*10000;salva(f'strati/{n}.svg',1200,1200,PZ[n]())
