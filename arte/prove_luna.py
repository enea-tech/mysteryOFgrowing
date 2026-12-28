# Le figure delle prove della casa lunare: le stelle di Cosimo (accesa e spenta), il Sole vecchio marito, la Luna che lo copre, la pelle di Luna per le toppe della Sarta.
# python3 prove_luna.py stella-viva|...|tutti|nomi|esporta cartella/
import sys
from semi_luna import *
from semi_luna import _n
def polare(a,r,x=600.,y=600.):return x+math.cos(a)*r,y+math.sin(a)*r
def crepe(k,seme,w=.09):n=rm_(k,seme)+.45*rm_(k*.45,seme+1);return np.exp(-(n/w)**2)   # ragnatela di crepe: dove il rumore passa per lo zero
A7=[(-1.62,1),(-.78,1),(.06,-1),(.94,1),(1.80,1),(2.68,-1),(-2.46,1)]   # sette braccia, mai alla stessa distanza; il segno dice da che parte si piegano
def tre(P,k):   # un colore che cambia lungo la forma, con la sua luce e la sua ombra
    c=rampa(P,k);return np.clip(1-(1-c)*.62,0,1),c*.96,c*np.array([.52,.30,.24],np.float32)
def braccio(a,q,viva,k):
    R=random.Random(k)
    if viva:l=R.uniform(-34,30);P=[polare(a,150),polare(a-.07*q,280),polare(a-.04*q,390+l*.6),polare(a+.10*q,478+l),polare(a+.30*q,520+l)]
    else:P=[polare(a,170),polare(a-.06*q,300),polare(a+.10*q,372+R.uniform(-14,14)),polare(a+.40*q,340),polare(a+.50*q,230),polare(a+.36*q,110+R.uniform(-20,20))]
    W=lambda t:((104-84*t**.8) if viva else (74-44*t))*(1+.13*math.exp(-((t-.40)/.05)**2)+.20*math.exp(-((t-.72)/.045)**2))*(1 if t<.93 else 1-.55*((t-.93)/.07)**2)
    Hb,mb,t,u=tubo_h(P,W);H=np.maximum(Hb,0)+rm_(9,4100+k)*2
    for c in(.40,.72):H=H-6*np.exp(-((t-c-.012)/.008)**2)-6*np.exp(-((t-c+.018)/.008)**2)   # le nocche
    if viva:p=tre(('#fff3b4','#ff9e2e','#a83410'),np.clip(.10+t*.62+.16*rm_(20,4110+k)+.30*np.abs(u)**2,0,1));return posa(rendi(H,mb,p,seme=4120+k,base=.62,forza=.42,bagno=.1,luc=22,cavo=.03,viola=.10,verde=0),mb,8,4120+k,None)
    p=tinge(('#a9a2b8','#544c66','#15101f'),('#7a6a5c','#382c30','#120c12'),sm(-.2,1.2,rm_(30,4130+k)));return pelle(H,mb,p,4140+k,8,(4,10,9,.7),bagno=.2)
def stella(viva):   # quella che Cosimo tiene tra le costole: un nocciolo che brucia e dita al posto dei raggi
    s=''.join(braccio(a,q,1,k) for k,(a,q) in enumerate(A7)) if viva else ''
    m,r,u,v=disco(600,600,226,218);m=np.clip((sfoca(m,4)+.10*rm_(22,4001)-.5)*7+.5,0,1);c=crepe(30,4002);H=np.sqrt(np.clip(1-np.minimum(r,1)**2,0,1))*190*(m>.02)+rm_(12,4004)*5-14*c
    if viva:
        p=tinge(tre(('#fff2ae','#ff9c2c','#8c280c'),np.clip(r*.75+.18*rm_(16,4005),0,1)),('#ffffff','#fff0a0','#ffb43c'),c*.9);s+=posa(rendi(H,m,p,seme=4006,base=.66,forza=.36,bagno=.1,luc=22,cavo=.03,viola=.06,verde=0),m,9,4006,None)
        return s+immagine(np.ones((N,N,3),np.float32)*esa('#fffbe6'),np.clip(np.exp(-(r/.62)**2)*1.15,0,1)*m)
    p=tinge(('#8f889c','#453e54','#120d1a'),('#0c0812',)*3,c*.85);s+=pelle(H,m,p,4007,9,bagno=.15,cavo=.05)
    s+=''.join(braccio(a,q,0,k) for k,(a,q) in enumerate(A7));return s+immagine(np.ones((N,N,3),np.float32)*esa('#ff7a2a'),np.exp(-((r-.0)/.16)**2)*.38*m)   # l'ultima brace, in fondo
FU=('#fff0a4','#ffab34','#b03c10')
def fiamma(a,l,w,q,k,r0=262,pal=FU):   # una lingua di fuoco: grossa alla radice, storta, con la punta che si arriccia
    P=[polare(a-.05*q,r0-46),polare(a,r0+l*.28),polare(a+.13*q,r0+l*.60),polare(a+.05*q,r0+l*.84),polare(a-.12*q,r0+l)];Hb,mb,t,u=tubo_h(P,lambda t:w*(1-t)**.72*(1+.28*math.sin(3.1*t))+2.4);H=np.maximum(Hb,0)+7*np.sin(u*7+t*5+k)*(1-t);p=tre(pal,np.clip(.02+t*.84+.16*rm_(20,4200+k)+.18*np.abs(u)**3,0,1));return posa(rendi(H,mb,p,seme=4210+k,base=.56,forza=.46,bagno=.1,luc=24,cavo=.03,viola=.08,verde=0),mb,8,4210+k,None)
def sole():   # il marito: vecchio, sveglio per forza, con la barba di fuoco e la pelle che si spacca
    R=random.Random(44);s=''
    for k in range(17):a=-1.57+k*6.283/17+R.uniform(-.10,.10);s+=fiamma(a,R.uniform(190,268)*(1.05 if math.sin(a)>.2 else .94),R.uniform(104,136),R.choice((-1,1)),k,pal=('#ffd870','#f07c20','#8c260c'))
    for k in range(15):a=-1.40+k*6.283/15+R.uniform(-.12,.12);s+=fiamma(a,R.uniform(100,160),R.uniform(92,118),R.choice((-1,1)),20+k)
    m,r,u,v=disco(600,606,292,300);m=np.clip((sfoca(m,4)+.05*rm_(30,4301)-.5)*7+.5,0,1);H=np.sqrt(np.clip(1-np.minimum(r,1)**2,0,1))*230*(m>.02)+rm_(26,4302)*6+rm_(8,4303)*2.4
    bozza(H,600,640,42,74,46);bozza(H,600,690,60,38,40);bozza(H,556,700,26,20,16);bozza(H,644,700,26,20,16)
    for x in(478,722):bozza(H,x,556,82,30,30);bozza(H,x,606,70,40,-34);bozza(H,x+(x-600)*.12,716,70,52,26)
    bozza(H,600,846,70,40,24)
    for P,w,d in(([(420,470),(500,452),(600,462),(700,450),(780,470)],10,13),([(440,424),(520,408),(604,416),(690,406),(760,426)],9,11),([(486,378),(600,366),(714,380)],8,9),([(574,486),(566,522),(572,554)],9,14),([(626,484),(634,520),(628,556)],9,14),([(540,706),(492,752),(480,816)],12,18),([(660,706),(708,752),(720,816)],12,18),([(396,600),(364,588),(340,600)],7,9),([(400,622),(372,626),(350,646)],7,9),([(804,600),(836,588),(860,600)],7,9),([(800,622),(828,626),(850,646)],7,9)):solco(H,P,w,d,8,.2,.3)
    c=crepe(52,4305,.055)*sm(.45,.95,r);H=H-12*c;p=tre(('#ffeeb0','#f6a43a','#8c3410'),np.clip(.16+r**2*.62+.24*rm_(40,4306),0,1));p=tinge(p,('#ffe0a0','#e0702c','#7c200c'),np.exp(-((XX-600)/60)**2-((YY-690)/50)**2)*.6);p=tinge(p,('#fffbe0','#ffe070','#ff9a24'),c*.9);C=rendi(H,m,p,seme=4307,base=.34,forza=.68,bagno=.15,luc=24,cavo=.060,viola=.16,verde=0);s+=posa(C,m,10,4308,None)
    for i,x in enumerate((480,720)):   # occhi stanchi: borse grosse e palpebre che non ce la fanno
        q=1-2*i;l=masc(cr([(x-58,606+q*8),(x-22,586),(x+24,586),(x+58,606-q*8),(x+22,634),(x-22,634)],True));s+=clip_m(l,iride(x+3,608,46,('#c84a1c','#6c1a0a','#200604'),4310+i,0,(.40,.40),0,6)+ombra(masc(cr([(x-64,570),(x+64,570),(x+60,598),(x-60,598)],True)),0,4,6,.7))
        s+=''.join(brush(P,w,.15,.2,INK,1) for P,w in(([(x-66,612+q*10),(x-24,582),(x+26,582),(x+66,612-q*10)],16),([(x-58,610),(x-22,638),(x+22,638),(x+58,610)],8),([(x-52,648),(x-6,668),(x+46,652)],7),([(x-40,674),(x,688),(x+36,678)],5)))
        for j,(dx,dy,l_) in enumerate(((-46,2,56),(-16,-8,66),(16,-8,62),(44,0,50))):x0,y0=x+dx,548+dy;P=[(x0,y0+12),(x0-q*10,y0-10),(x0-q*(26+j*2),y0-l_*.55),(x0-q*(20+j*5),y0-l_)];Hb,mb,t,u=tubo_h(P,lambda t:19*(1-t)**.7+2);s+=posa(rendi(np.maximum(Hb,0),mb,tre(FU,np.clip(.1+t*.8,0,1)),seme=4330+i*5+j,base=.6,forza=.4,bagno=.1,luc=12,cavo=.03,viola=.06,verde=0),mb,5,4330+i*5+j,(2,5,5,.5))
    s+=brush([(512,790),(556,768),(600,774),(648,766),(694,792)],15,.15,.15)+brush([(552,816),(600,808),(646,818)],7,.2,.3)+brush([(566,712),(580,724),(600,716),(620,725),(636,711)],9,.2,.2)
    for j,(x,y,a,l_,w,q) in enumerate(((590,748,2.62,150,26,-1),(610,748,.52,150,26,1),(584,756,2.98,104,18,-1),(616,756,.16,104,18,1))):   # baffi di fuoco
        P=[(x,y),polare(a,l_*.38,x,y),polare(a+.16*q,l_*.74,x,y),polare(a-.26*q,l_,x,y)];Hb,mb,t,u=tubo_h(P,lambda t,w=w:w*(1-t)**.7+2);s+=posa(rendi(np.maximum(Hb,0)+4*np.sin(u*6),mb,tre(FU,np.clip(.05+t*.8,0,1)),seme=4350+j,base=.6,forza=.4,bagno=.1,luc=14,cavo=.03,viola=.06,verde=0),mb,6,4350+j,(3,7,7,.5))
    return s
def luna():   # la Luna che lo copre ha il viso di chi dorme e non vuole vederlo: il Sole, da dietro, le accende l'orlo
    m,r,u,v=disco(600,600,372,372);m=np.clip((sfoca(m,3)+.02*rm_(24,4401)-.5)*7+.5,0,1);H=np.sqrt(np.clip(1-np.minimum(r,1)**2,0,1))*280*(m>.02)+rm_(44,4402)*8+rm_(12,4403)*4+rm_(4,4404)*1.6
    for x,y,a,b in((350,430,54,56),(420,330,38,34),(860,470,48,56),(820,800,60,50),(384,800,50,44),(700,300,36,30),(560,900,58,34),(900,640,30,38),(300,610,32,42)):H=crat(H,x,y,a,b)
    bozza(H,600,600,34,92,42);bozza(H,600,664,46,30,30)
    for x in(494,706):bozza(H,x,508,84,26,24);bozza(H,x,566,68,36,28);bozza(H,x+(x-600)*.2,690,78,60,20)
    bozza(H,600,758,58,18,20);bozza(H,600,792,50,20,22);bozza(H,600,858,60,34,18)
    for P,w,d in(([(540,690),(516,730),(512,770)],9,10),([(660,690),(684,730),(688,770)],9,10)):solco(H,P,w,d,6,.3,.4)
    p=tinge(tinge(('#8d82ac','#3c3360','#0c0818'),('#6c7490','#2c3050','#0a0a18'),sm(-.3,1.2,rm_(60,4405))),('#5c3a6c','#2c1838','#0c0612'),np.exp(-((XX-600)/60)**2-((YY-776)/30)**2)*.8);C=rendi(H,m,p,seme=4406,base=.26,forza=.60,bagno=.1,luc=20,cavo=.046,viola=.30,verde=0);o=np.clip(sm(.80,1.,r)**1.6*(.75+.25*rm_(30,4407)),0,1)[...,None];C=1-(1-C)*(1-o*.80*esa('#ff9a30'));s=posa(C,m,11,4408,None)
    for i,x in enumerate((494,706)):
        q=1-2*i;s+=brush([(x-66,572+q*4),(x-34,596),(x+4,602),(x+38,594),(x+66,572-q*4)],15,.2,.2)+brush([(x-50,540),(x,526),(x+50,540)],6,.3,.3)+''.join(brush([(x+dx,598-abs(dx)*.24),(x+dx*1.22,622-abs(dx)*.1),(x+dx*1.52,632-abs(dx)*.16)],7,.05,.9) for dx in(-52,-32,-12,10,30,50))
        s+=brush([(x-q*76,486+4),(x-q*20,462),(x+q*50,474)],9,.1,.6)
    return s+brush([(536,770),(572,764),(600,772),(628,764),(664,770)],11,.2,.2)+brush([(560,744),(586,736),(600,742),(614,736),(640,744)],6,.3,.3)+brush([(566,806),(600,814),(634,806)],6,.3,.3)+brush([(568,676),(584,688),(600,682),(616,688),(632,676)],8,.2,.2)
def pelleluna():   # la stoffa della Sarta: pelle di Luna, stesa. Riempie tutto il quadrato
    m=np.ones((N,N),np.float32);H=rm_(150,4501)*26+rm_(40,4502)*9+rm_(12,4503)*4+rm_(4,4504)*1.5
    for x,y,a,b in((250,300,96,84),(760,210,70,58),(980,560,104,92),(560,620,82,74),(200,830,76,66),(680,980,108,88),(420,1050,46,38),(420,140,44,36),(1040,900,50,44),(860,360,34,28),(90,560,48,54),(360,560,30,26),(840,760,38,34),(520,380,34,30),(1090,220,60,54),(110,1090,66,56),(1000,1120,54,44)):H=crat(H,x,y,a,b,1.1)
    for P,w in(([(330,380),(430,450),(470,540)],9),([(660,680),(740,760),(720,860)],9),([(640,300),(620,420),(660,520)],8),([(880,660),(800,640),(740,560)],8),([(290,900),(400,900),(500,960)],9),([(1000,340),(940,420),(960,470)],8)):solco(H,P,w,12,5,.3,.5)
    p=tinge(tinge(('#fbf3dc','#b9ab9a','#4c4258'),('#e4dcc0','#94907c','#34323c'),sm(-.3,1.3,rm_(90,4505))),('#d8c4e0','#7c6c98','#2a2040'),sm(.2,1.6,rm_(70,4506))*.8);return immagine(rendi(H,m,p,seme=4507,base=.40,forza=.60,bagno=.1,luc=24,cavo=.044,viola=.26,verde=.02),m)
def palpebra():   # la palpebra dell'occhio-finestra quando la casa fa l'occhiolino: carne rossa come gli occhiali, pieghe storte, ciglia vere
    R=random.Random(61);s='';B=[(-60,1040),(180,1066),(420,1086),(640,1080),(860,1044),(1060,1000),(1260,950)]   # il bordo basso
    for i in range(23):   # ciglia: sotto la palpebra, a ciuffi, ognuna con la sua curva
        x=70+i*48+R.uniform(-13,13);y=float(np.interp(x,[q[0] for q in B],[q[1] for q in B]))-14;l=R.uniform(74,124);d=(x-560)/900+R.uniform(-.16,.16);s+=brush([(x,y),(x+d*l*.4,y+l*.55),(x+d*l*1.25,y+l*.9)],R.uniform(19,28),.02,.95,'#120c14',1)
    m=masc(cr([(-120,-120),(1320,-120),(1320,930)]+B[::-1]+[(-120,1030)],True));H=(1-np.clip((YY-520)/760,-1,1)**2)*230*m+rm_(70,4601)*12+rm_(16,4602)*4+rm_(5,4603)*1.8
    for k,(y,c,w,d) in enumerate(((150,70,13,22),(262,96,10,16),(372,84,15,26),(470,120,9,14),(585,92,14,24),(676,120,9,13),(790,96,12,20),(890,104,8,12))):   # pieghe: mai parallele, qualcuna si ferma a meta'
        a,b=((-80,1280),(120,1010),(-80,1280),(300,1280),(-80,1180),(90,760),(-80,1280),(420,1130))[k];X=np.linspace(a,b,7);solco(H,[(x,y+c*(1-((x-560)/680)**2)+R.uniform(-17,17)) for x in X],w,d,9,.25,.35)
    for k in range(9):x=R.uniform(80,1120);y=R.uniform(120,900);solco(H,[(x,y),(x+R.uniform(20,60),y+R.uniform(20,44)),(x+R.uniform(70,130),y+R.uniform(14,60))],5,7,4,.1,.7)
    bozza(H,560,700,560,230,60)
    for x,y in((228,1000),(402,1024),(596,1026),(772,1004),(958,962)):bozza(H,x,y,70,30,14)
    p=tinge(tinge(('#e79a86','#9a3a3a','#2c0a16'),('#c87a86','#7a3048','#240a1c'),sm(-.3,1.3,rm_(120,4605))),('#f0b8a0','#b0524c','#3a1018'),np.exp(-((YY-1010)/60)**2)*.7);C=rendi(H,m,p,seme=4606,base=.34,forza=.64,bagno=.35,luc=26,cavo=.050,viola=.20,verde=0);s+=posa(C,m,15,4607,None)
    for k in range(7):x=R.uniform(120,1060);y=R.uniform(560,930);s+=brush([(x,y),(x+R.uniform(-30,30),y-46),(x+R.uniform(-60,60),y-96)],5,.1,.8,'#6a1626',.7)   # capillari
    return s
PV={'stella-viva':lambda:stella(1),'stella-spenta':lambda:stella(0),'sole-marito':sole,'luna-velata':luna,'pelle-luna':pelleluna,'palpebra':palpebra}
def esporta(S):   # tutte nella loro inquadratura: Sole e Luna devono restare in proporzione
    from PIL import Image
    for n,t,q in(('stella-viva',208,90),('stella-spenta',208,90),('sole-marito',520,88),('luna-velata',520,88),('pelle-luna',420,82),('palpebra',420,86)):a=Image.open(f'fin/{n}.png');a=a.convert('RGB' if n[:5]=='pelle' else 'RGBA');a.resize((t,t),Image.LANCZOS).save(S+n+'.webp',quality=q,method=6)
if __name__=='__main__':
    if sys.argv[1]=='nomi':print(*PV);sys.exit()
    if sys.argv[1]=='esporta':esporta(sys.argv[2]);sys.exit()
    for n in sys.argv[1:] if sys.argv[1]!='tutti' else PV:random.seed(4000);_n[0]=4000000+list(PV).index(n)*10000;salva(f'strati/{n}.svg',1200,1200,PV[n]())
