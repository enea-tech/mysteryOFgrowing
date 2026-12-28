# Gli organi della casa lunare, su un foglio 1200x1200 ciascuno. python3 testa_pezzi.py nome...
# cervello = la lampada, appeso al soffitto: gli fuma, e il fumo esce dal camino. I file che finiscono in -luce tengono solo quello che splende
from luna_pezzi import *
from fumetto import nero
RUG2=('#b48a78','#6a4a4a','#241628');GHI=('#a59cae','#4a4256','#120c1a')
def sal(n,s):salva(f'strati/te-{n}.svg',1200,1200,s)
def campiona(T,u,v):
    n=T.shape[0];u=np.mod(u,n);v=np.mod(v,n);i,j=u.astype(int)%n,v.astype(int)%n;a,b=u-np.floor(u),v-np.floor(v);i1,j1=(i+1)%n,(j+1)%n;return T[j,i]*(1-a)*(1-b)+T[j,i1]*a*(1-b)+T[j1,i]*(1-a)*b+T[j1,i1]*a*b
def labirinto(seme,lam,n=512,giri=16,banda=.16):   # pieghe che girano e non si incrociano mai, come quelle vere
    a=np.random.default_rng(seme).standard_normal((n,n));f=np.hypot(np.fft.fftfreq(n)[:,None],np.fft.fftfreq(n)[None])*lam;K=np.exp(-((f-1)/banda)**2)
    for _ in range(giri):a=np.fft.ifft2(np.fft.fft2(a)*K).real;a=np.tanh(a/a.std()*1.5)
    return a.astype(np.float32)
def fumo(P,w,seme,op=.5):   # un filo di fumo a china: due orli che si rincorrono
    q=random.Random(seme);s='';n=len(P)
    for k,o in((0,-1),(1,1)):s+=brush([(x+o*w*(.25+.75*i/(n-1))*math.sin(i*1.25+k*.5+seme),y) for i,(x,y) in enumerate(P)],8,.35,.8,INK,.8)+brush([(x+o*w*(.25+.75*i/(n-1))*math.sin(i*1.25+k*.5+seme)-3,y-2) for i,(x,y) in enumerate(P)],4,.35,.8,'#cfc2d4',op)
    return s
# ═══ IL CERVELLO E' LA LAMPADA. Sta in alto, come in ogni testa: appeso per una morsa che gli stringe le tempie. La rabbia lo fa ardere da dentro
def catena(P,r,seme,p=GHI):   # maglie una di faccia e una di taglio
    C=cr(P,False,20);L=[0]
    for a,b in zip(C,C[1:]):L.append(L[-1]+math.dist(a,b))
    s='';n=int(L[-1]/(r*1.55));o=''
    for i in range(n+1):
        d=min(L[-1]-1,i*r*1.55+r*.5);k=max(0,next(j for j,l in enumerate(L) if l>=d)-1);x,y=C[k];e,f=C[min(len(C)-1,k+2)];g=math.degrees(math.atan2(f-y,e-x));tr=f'transform="translate({x:.1f} {y:.1f}) rotate({g:.1f})"'
        if i%2:o+=f'<g {tr}><rect x="{-r}" y="{-r*.24:.1f}" width="{r*2}" height="{r*.48:.1f}" rx="{r*.24:.1f}" fill="{p[1]}" stroke="{INK}" stroke-width="{r*.24:.1f}"/><path d="M{-r*.7:.1f} {-r*.07:.1f}H{r*.6:.1f}" stroke="{p[0]}" stroke-width="{r*.13:.1f}" stroke-linecap="round"/></g>'
        else:s+=f'<g {tr}><ellipse rx="{r:.1f}" ry="{r*.62:.1f}" fill="none" stroke="{INK}" stroke-width="{r*.62:.1f}"/><ellipse rx="{r:.1f}" ry="{r*.62:.1f}" fill="none" stroke="{p[1]}" stroke-width="{r*.32:.1f}"/><path d="M{-r:.1f} 0A{r:.1f} {r*.62:.1f} 0 0 1 {r*.5:.1f} {-r*.54:.1f}" fill="none" stroke="{p[0]}" stroke-width="{r*.13:.1f}" stroke-linecap="round"/></g>'
    return s+o
def cervello():
    s='';Q=random.Random(5);LAB=labirinto(11,60,giri=5,banda=.34);F_=np.zeros((N,N),np.float32)
    # i volumi: due emisferi, il cervelletto, il midollo
    LO=[(440,602,290,276,0),(738,606,306,268,190)];Hc=np.full((N,N),-1e3,np.float32);Mc=np.zeros((N,N),np.float32);lab=np.zeros((N,N),np.float32)
    for i,(cx,cy,rx,ry,o) in enumerate(LO):
        x,y=(XX-cx)/rx,(YY-cy)/ry;an=np.arctan2(y,x);bo=1+.045*np.sin(an*2+i*2+.6)+.03*np.sin(an*3+1.3+i);x,y=x/bo,y/bo;r=np.hypot(x,y);rr=np.clip(r,0,.999);z=np.sqrt(1-rr*rr);g=np.arcsin(rr)/np.maximum(rr,1e-3);u=x*g*rx/1.55+o;v=y*g*ry/1.55+o*.7;f=campiona(LAB,u+rm_(50,60+i)*5,v+rm_(50,62+i)*5);b=np.abs(f)**.55
        h=z*rx*.72+b*44*(.35+.65*z);mm=np.clip((1-r+.05*(b-.62))*rx+.5,0,1);v_=h>Hc;v_&=mm>.5;Hc=np.where(v_,h,Hc);lab=np.where(v_,f,lab);Mc=np.maximum(Mc,mm)
    XF=590+(YY-300)*.03+rm_(26,59)*7+9*np.sin(YY/31);fes=np.exp(-((XX-XF)/(13+5*rm_(22,58)))**2)*sm(900,700,YY)   # la fessura tra i due emisferi
    Hc=np.where(Mc>.5,Hc-fes*70,Hc)
    band=lambda X_:668-((X_-590)/430)**2*128   # la morsa: dove passa la carne si gonfia sopra e sotto
    d=YY-band(XX);Hc=np.where(Mc>.5,Hc-46*np.exp(-(d/44)**4)+22*np.exp(-((np.abs(d)-74)/34)**2),Hc)
    cx,cy,rx,ry=720,836,196,92;x,y=(XX-cx)/rx,(YY-cy)/ry;r=np.hypot(x,y);z=np.sqrt(np.clip(1-r*r,0,1));fo=np.sin((YY-cy+((XX-cx)/rx)**2*34+rm_(20,64)*4)/6.2);mm=np.clip((1-r+.03*fo)*ry+.5,0,1);h=z*ry*.8+np.abs(fo)*9-60
    st=tubo_h([(596,820),(590,880),(602,940),(600,1010)],lambda t:128-56*t);h2=np.maximum(st[0],0)*.8-40+np.cos(st[2]*46+st[3]*1.4)*6
    Hb=np.where(mm>.5,h,-1e3);Hb=np.where((st[1]>.5)&(h2>Hb),h2,Hb);Mb=np.maximum(mm,st[1]);carne=('#f6c8b2','#ac5a60','#38101f');gri=('#e2d0c4','#8c6a72','#2c1828')
    s+=fa(Hb,Mb,fondi(carne,gri,np.clip(rm_(40,65)*.4+.45,0,1)),66,16,(12,20,14,.7),bagno=.45,luc=22)
    caldo=np.clip(1.42-np.hypot((XX-590)/400,(YY-440)/330)+rm_(52,67)*.24,0,1);arso=np.clip(sm(.55,1.05,caldo+rm_(18,68)*.12)*1.0,0,1);k=np.clip(rm_(46,69)*.4+.35,0,1);p=fondi(carne,gri,k);p=fondi(p,('#7a5058','#33161f','#0e060c'),arso*np.abs(lab)**.7*.72)
    C=luci(riempi(Hc,Mc),p,base=.33,forza=.62,cavo=.034,bagno=.55,luc=20,seme=70,grana=.010,viola=.12);sol=np.exp(-(lab/.24)**2);C=C*(1-.80*(sol*(1-arso*.3))[...,None])
    s+=posa(C,Mc,20,71,(14,24,18,.7));z=''
    for i in range(150):   # tratteggio corto che entra nelle pieghe, dalla parte dell'ombra
        x,y=Q.uniform(160,1030),Q.uniform(280,850);xi,yi=int(x),int(y)
        if Mc[yi,xi]<.9 or abs(lab[yi,xi])>.35 or abs(d[yi,xi])<50:continue
        gx,gy=lab[yi,min(1199,xi+4)]-lab[yi,xi-4],lab[min(1199,yi+4),xi]-lab[yi-4,xi];l=math.hypot(gx,gy) or 1;gx,gy=gx/l,gy/l
        if gx*.5+gy*.62>0:gx,gy=-gx,-gy
        for q in range(-1,3):a,b=x-gy*q*7,y+gx*q*7;L=Q.uniform(14,26);z+=brush([(a,b),(a+gx*L*.5-1,b+gy*L*.5+2),(a+gx*L,b+gy*L+1)],4.4,.04,.9,INK,.9)
    # vene: corrono sopra le pieghe, si dividono
    for P,w in(([(250,420),(300,470),(290,540),(340,590)],11),([(300,470),(370,476),(420,440)],8),([(980,470),(920,500),(890,470),(830,500),(800,570)],12),([(890,470),(860,410),(870,350)],8),([(820,790),(770,760),(700,770),(640,740)],11),([(360,800),(400,750),(470,760),(520,720)],10)):z+=brush([(x+4,y+6) for x,y in P],w*1.3,.1,.8,'#1c0614',.55)+brush(P,w+5,.1,.85)+brush(P,w-1,.1,.85,'#8a2c4a')+brush([(x-2,y-2) for x,y in P],w*.3,.15,.7,'#f0a0a8',.8)
    s+=clip_(Mc,z)
    # la morsa: una fascia di ferro, due viti a farfalla che stringono
    X_=np.linspace(146,1034,24);m=tubo_h([(x,band(x)) for x in X_],lambda t:64)[1];H=-((XX-590)/480)**2*70+rm_(14,80)*2+rm_(5,81)*.8+5*np.exp(-((np.abs(d)-24)/5)**2)
    s+=fa(H,m,fondi(GHI,RUG2,np.clip(rm_(26,82)*.5+.28,0,1)),83,16,(8,18,10,.75),bagno=.4,luc=16)
    for x in range(196,1010,68):y=band(x);s+=f'<circle cx="{x}" cy="{y:.0f}" r="11" fill="{INK}"/><circle cx="{x-2}" cy="{y-3:.0f}" r="6" fill="#d8ced8"/>'
    s+=hatch([(x,band(x)+30) for x in(620,760,900,1060)],[(x,band(x)+2) for x in(620,760,900,1060)],44,5,.05,lo=.3,hi=1)
    for k,(x,y) in((-1,(146,band(146))),(1,(1034,band(1034)))):
        s+=tubi([(x+k*-8,y),(x+k*58,y-3)],lambda t:34,GHI,86+k,11,segna=lambda t,u,m:np.cos(t*46+u*1.2)*3.4)
        w=cr([(x+k*50,y-20),(x+k*66,y-60),(x+k*96,y-72),(x+k*104,y-44),(x+k*84,y-6),(x+k*104,y+34),(x+k*98,y+66),(x+k*68,y+56),(x+k*50,y+18)],True,6);m=masc(w);s+=fa(gonfia(m,20,300)+rm_(7,88)*1.4,m,('#d8b070','#7a5030','#22120f'),89+k,13,(8,12,8,.6),bagno=.4,luc=16)
    s+=fumo([(440,360),(420,300),(462,230),(436,150),(470,60)],26,3)+fumo([(510,372),(484,330),(520,290),(498,246),(526,206)],26,2)+fumo([(690,372),(722,326),(684,286),(708,244),(686,206)],26,4)+fumo([(598,380),(584,330),(614,284),(596,240),(616,210)],20,6)
    sal('cervello',s)
    # la brace: solo dentro le pieghe, piu' viva in alto; niente dove passa la fascia
    fa_=sm(26,44,np.abs(d));e=np.clip(sol**.85*sm(.10,.80,caldo)*fa_*Mc*(.75+.5*np.clip(rm_(20,72),-1,1))+fes*sm(.3,.8,caldo)*Mc*.85*fa_*(.8+.4*np.clip(rm_(16,73),-1,1)),0,1);C=rampa(('#fff6c0','#ff8c1e','#c02a08'),np.clip(e*.62+caldo*.42,0,1));L=immagine(C,np.clip(e*1.25,0,1));sal('cervello-luce',L)
MUS=('#f08a78','#a02a38','#34081a');TEN=('#f4e8d4','#b89a94','#4a2c40')
def fascio(P,W,seme,capi=(.12,.12),ink=15,om=(8,14,11,.65),piatto=.55,n=9,**q):   # muscolo: fibre che corrono, e ai capi il bianco del tendine
    H,m,t,u=tubo_h(P,W,piatto);w=W(.5);G=np.random.default_rng(seme);e=np.cumsum(G.uniform(.35,1.6,n*2+3));e=(e-e[0])/(e[-1]-e[0])*2.7-1.35;to=G.uniform(0,1,n*2+4);f=np.clip(u+rm_(70,seme)*.075+np.sin(t*7+seme)*.07+rm_(24,seme+5)*.03,-1.34,1.34);i=np.clip(np.searchsorted(e,f)-1,0,n*2+1);lar=e[i+1]-e[i];q_=np.clip((f-e[i])/lar*2-1,-1,1);co_=np.sqrt(np.clip(1-q_*q_,0,1))
    H=np.maximum(H,0)+co_*lar*w*.21+np.cos(f*np.pi*26+rm_(30,seme+6))*w*.006+rm_(6,seme+1)*.6;k=np.maximum(sm(capi[0],0,t) if capi[0] else 0*t,sm(1-capi[1],1,t) if capi[1] else 0*t);k=np.clip(k*1.5+(to[i]-.5)*.7*(k>.02),0,1);p=fondi(MUS,('#b84a50','#5a1024','#1c040e'),to[i]*.7+(1-co_)**2*.5);p=fondi(p,TEN,k)
    s=fa(H,m,p,seme+2,ink,om,base=.35,forza=.60,bagno=.5,luc=20,viola=.10,**q);C=cr(P,False,16);R=random.Random(seme);z=''
    def pt(a,b):i=min(len(C)-2,max(0,int(a*(len(C)-1))));dx,dy=C[i+1][0]-C[i][0],C[i+1][1]-C[i][1];l=math.hypot(dx,dy) or 1;return (C[i][0]-dy/l*b*W(a)/2,C[i][1]+dx/l*b*W(a)/2)
    L=lun(P)
    for _ in range(int(L*w/900)):   # fibre a china
        a=R.uniform(0,.92);b=R.uniform(-.86,.86);l=R.uniform(30,90)/L;c=R.random()<.68;z+=brush([pt(a+l*j/4,b+.05*math.sin(j+b*9)) for j in range(5)],R.uniform(2.6,5.),.25,.75,INK if c else '#ffb8a4',.85 if c else .55)
    return s+clip_(m,z)
def anello_m(P,w,seme,g=.13,**q):   # muscolo che gira attorno a un buco e si richiude su se' stesso: largo dove tira, stretto dove riposa
    return fascio(P+P[:1],lambda t:w*(1+g*math.sin(t*18.85+seme)+g*.6*math.sin(t*31.4+seme*2)),seme,(0,0),**q)
def bullone(x,y,r,p=GHI):return f'<circle cx="{x+3}" cy="{y+5}" r="{r+5}" fill="#0a0410" opacity=".55" filter="url(#b1)"/>'+nero([(x+math.cos(g*1.0472+.3)*r,y+math.sin(g*1.0472+.3)*r) for g in range(6)],9)+f'<path d="{path([(x+math.cos(g*1.0472+.3)*r,y+math.sin(g*1.0472+.3)*r) for g in range(6)])}" fill="{p[1]}"/><circle cx="{x-r*.14:.1f}" cy="{y-r*.18:.1f}" r="{r*.56:.1f}" fill="{p[0]}"/>'+brush([(x-r*.36,y+r*.24),(x,y-r*.06),(x+r*.32,y-r*.34)],r*.2,.1,.1)
def bordo(ES,IN,p,seme,ink=15,om=(6,12,9,.6),alto=16,**q):   # cornice: tutto quello che sta fra due contorni
    me,mi=masc(ES),masc(IN);m=np.clip(me-mi,0,1);H=np.minimum(sfoca(me,8),1-sfoca(mi,8))*alto*2+rm_(16,seme)*1.8+rm_(5,seme+1)*.8;return fa(H,m,p,seme+2,ink,om,**q)
def stringi(P,k,c=None):c=c or (sum(x for x,_ in P)/len(P),sum(y for _,y in P)/len(P));return [(c[0]+(x-c[0])*k,c[1]+(y-c[1])*k) for x,y in P]
def allarga(P,d):   # spinge fuori ogni punto di d
    n=len(P);o=[]
    for i,(x,y) in enumerate(P):a,b=P[i-1],P[(i+1)%n];dx,dy=b[0]-a[0],b[1]-a[1];l=math.hypot(dx,dy) or 1;o.append((x+dy/l*d,y-dx/l*d))
    return o
# ═══ LA FRONTE: le finestre sono gli occhi della casa, visti da dietro. I muscoli che la tengono arrabbiata sono tirati da un tenditore
def fronte():
    s='';Q=random.Random(9);SX=[(146,196),(320,250),(506,338),(448,524),(330,536),(214,534)];DX_=[(728,330),(910,240),(1086,184),(1024,528),(900,538),(784,522)];cS,cD=cr(SX,True,1),cr(DX_,True,1);tond=lambda P:cr([p for a,b in zip(P,P[1:]+P[:1]) for p in((a[0]*.93+b[0]*.07,a[1]*.93+b[1]*.07),(a[0]*.07+b[0]*.93,a[1]*.07+b[1]*.93))],True,4)
    OS,OD=tond(SX),tond(DX_)
    # anelli di muscolo attorno agli occhi
    for P,k in((SX,0),(DX_,1)):s+=anello_m(cr(allarga(P,66),True,3)[::2],116,200+k*20,n=8,om=(12,20,16,.7))
    # quello che si vede fuori. A sinistra la notte; a destra la Terra e' venuta a guardare da vicino
    r1,r2=masc(OS),masc(OD);o=446-.0*XX;H=rm_(40,230)*6+rm_(8,231)*1.6;ci=luci(H,fondi(('#5a66b4','#1e2458','#070818'),('#7a6ab4','#3a2a68','#120a26'),sm(200,470,YY)),base=.36,forza=.5,seme=232)
    yo=506+.10*(XX-320)+6*np.sin(XX/23)+4*np.sin(XX/9);su=luci(rm_(14,233)*4+rm_(4,234)*1.4,('#c4c8e4','#70749c','#24264a'),base=.42,forza=.55,seme=235);ci=np.where((YY>yo)[...,None],su,ci);s+=immagine(ci,r1)+clip(OS,brush([(x,506+.10*(x-320)+6*math.sin(x/23)+4*math.sin(x/9)) for x in range(130,520,8)],6,.02,.02)+''.join(f'<circle cx="{Q.uniform(170,480):.0f}" cy="{Q.uniform(230,420):.0f}" r="{Q.uniform(1.4,3.2):.1f}" fill="#fdf6da"/>' for _ in range(26)))
    s+=clip(OD,f'<rect x="700" y="150" width="420" height="420" fill="#0a0818"/><g transform="translate({906-520*.92:.0f} {388-660*.92:.0f}) scale(.92)">'+occhio(4)+'</g>')
    # il riflesso di chi aspetta: la testa sotto la campana guarda fuori, la faccia si vede solo nel vetro
    fx,fy=432,462;e=np.hypot((XX-fx)/46,(YY-fy)/66);vi=np.clip(1.1-e,0,1)*sm(1.0,.70,e);cavi=np.exp(-((np.abs(XX-fx)-17)/11)**2-((YY-fy+10)/12)**2)+1.0*np.exp(-((XX-fx)/12)**2-((YY-fy-34)/10)**2)+.4*np.exp(-((XX-fx)/6)**2-((YY-fy-14)/8)**2);s+=immagine(rampa(('#eef4ff','#98a4d4','#141634'),np.clip(.95-cavi*1.15+.08*np.clip(rm_(8,240),-1,1),0,1)),np.clip(vi*1.4,0,.92)*r1)+''.join(f'<circle cx="{fx+k*17}" cy="{fy-10}" r="4.600" fill="#fff6c8"/>' for k in(-1,1))+clip(OS,brush([(fx-32,fy-34),(fx-18,fy-34),(fx-6,fy-22)],5.5,.2,.4,INK,.85)+brush([(fx+32,fy-34),(fx+18,fy-34),(fx+6,fy-22)],5.5,.2,.4,INK,.85)+brush([(fx-43,fy+6),(fx-30,fy-52),(fx,fy-68),(fx+31,fy-50),(fx+43,fy+8)],7,.2,.2,INK,.75))
    for P in(OS,OD):   # ombra della cornice sul vetro, sbarre in croce, riflessi
        m=masc(P);s+=immagine(np.zeros((N,N,3),np.float32)+esa('#06030c'),np.clip((1-sfoca(m,16))*2.2,0,.8)*m)
    for A,B in(((318,250),(332,538)),((178,360),(482,410)),((908,240),(900,540)),((742,404),(1054,356))):s+=tubi([A,((A[0]+B[0])/2,(A[1]+B[1])/2+1),B],lambda t:15,GHI,int(A[0]),9,(5,9,6,.6))
    for L in([(196,300),(236,262)],[(206,330),(276,272)],[(980,470),(1016,420)],[(964,488),(1024,404)]):s+=brush([L[0],((L[0][0]+L[1][0])/2,(L[0][1]+L[1][1])/2),L[1]],5,.2,.4,'#eaf4ff',.5)
    s+=brush([(760,500),(790,470),(776,452),(806,430)],3.4,.05,.7,'#eaf4ff',.75)+brush([(790,470),(820,476)],3,.05,.8,'#eaf4ff',.7)
    for P,sd in((OS,250),(OD,260)):
        E=allarga(P[::4],34);s+=bordo(cr(E,True,4),P,fondi(GHI,RUG2,np.clip(rm_(28,sd+5)*.5+.3,0,1)),sd,14,bagno=.35,luc=16);C=cr(allarga(P[::4],18),True,4)
        for i in range(16):x,y=at(C,i/16);s+=f'<circle cx="{x:.1f}" cy="{y:.1f}" r="8.500" fill="{INK}"/><circle cx="{x-1.4:.1f}" cy="{y-2:.1f}" r="4.600" fill="#d2c9d6"/>'
    # i muscoli del cipiglio: dalla tempia al naso, tirati forte
    s+=fascio([(60,120),(200,128),(350,196),(470,280),(560,366)],lambda t:104-46*t+26*math.sin(t*3.14),300,(.10,.20),17,(12,22,16,.75),n=10)
    s+=fascio([(1150,96),(1010,108),(866,184),(752,274),(664,360)],lambda t:104-46*t+26*math.sin(t*3.14),320,(.10,.20),17,(12,22,16,.75),n=10)
    for x,y in((66,120),(1144,98)):s+=bullone(x,y,24)
    # la mensola e la campana di vetro con chi aspetta
    s+=piastra_([(150,556),(480,560),(488,592),(144,588)],('#c89a78','#74503f','#2a1820'),360,14)
    cx=286;PEL=('#d8c8bc','#8a7488','#2c2038');CAP=('#e6e0ea','#90869c','#2a2036')
    s+=tubi([(cx-4,470),(cx-2,500),(cx+1,528)],lambda t:62+18*t*t,PEL,366,11,(5,9,8,.6),segna=lambda t,u,m:np.exp(-(u/.14)**2)*-3-np.exp(-((np.abs(u)-.5)/.16)**2)*3)   # la nuca, coi due tendini
    for k in(-1,1):   # le orecchie: e' una testa, e ci da' le spalle
        q=cr([(cx+k*62,424),(cx+k*80,408),(cx+k*92,424),(cx+k*88,452),(cx+k*74,474),(cx+k*62,468)],True,6);m=masc(q);s+=fa(gonfia(m,9,200)-6*np.exp(-((XX-cx-k*78)/6)**2-((YY-438)/18)**2)+rm_(5,369),m,PEL,370+k,9,(4,7,6,.6))
    r_=np.hypot((XX-cx)/72,(YY-418)/80);m=np.clip((1-r_)*70+.5,0,1);co=masc(cr([(cx-52,456),(cx+52,456),(cx+40,498),(cx+18,512),(cx,506),(cx-18,512),(cx-40,498)],True,5));m=np.maximum(m,co);bx,by=cx+4,352   # i capelli salgono tutti verso la crocchia
    an=np.arctan2(YY-by,XX-bx);H=np.sqrt(np.clip(1-np.clip(r_,0,1)**2,0,1))*60+np.cos(an*27+rm_(20,372)*1.5)*2.8+np.cos(an*61+rm_(14,373))*1.1;s+=fa(H,m,fondi(CAP,('#a8a0b4','#544a64','#1a1226'),np.clip(.4+.6*np.cos(an*13+rm_(22,374)*1.4),0,1)*.6),375,11,(6,10,8,.6))
    r_=np.hypot((XX-bx)/40,(YY-(by-10))/33);m=np.clip((1-r_)*32+.5,0,1);s+=fa(np.sqrt(np.clip(1-r_*r_,0,1))*34+np.cos(np.arctan2(YY-by+10,XX-bx)*2+r_*13)*4,m,CAP,376,10,(5,9,7,.7))+tubi([(bx-54,by-26),(bx,by-10),(bx+56,by+10)],lambda t:8,('#f0c868','#9a6a2c','#38202a'),378,7,(3,5,4,.6))+f'<circle cx="{bx-56}" cy="{by-27}" r="10" fill="{INK}"/><circle cx="{bx-57}" cy="{by-29}" r="6" fill="#d8404c"/>'
    for i in range(22):g=.35+i*.115;r0=Q.uniform(46,60);s+=brush([(bx+math.cos(g)*r0,by+math.sin(g)*r0),(bx+math.cos(g)*(r0+34),by+math.sin(g)*(r0+38)),(cx+math.cos(g)*Q.uniform(50,62),420+math.sin(g)*Q.uniform(62,84))],2.8,.1,.6,INK,.75)
    for d in(-30,-12,8,26):s+=brush([(cx+d,500),(cx+d*1.1+3,514),(cx+d*.9,Q.uniform(524,538))],2.6,.05,.8,INK,.85)   # capelli scappati
    J=cr([(172,556),(166,440),(178,346),(216,290),(286,268),(356,290),(394,348),(404,440),(398,560)],False,8);mj=masc(J);s+=immagine(np.zeros((N,N,3),np.float32)+esa('#bfe0ff'),mj*(.05+.34*np.clip(1-sfoca(mj,12)*1.25,0,1)))+brush(J,9,.02,.02)+brush([(x+4,y+4) for x,y in J],2.4,.1,.3,'#e8f6ff',.75)+brush([(190,500),(186,420),(200,350),(230,312)],10,.3,.6,'#f4fbff',.5)+brush([(384,516),(388,440),(380,384)],5,.4,.5,'#f4fbff',.45)
    x,y=286,258;s+=f'<circle cx="{x}" cy="{y}" r="15" fill="{INK}"/><circle cx="{x-2}" cy="{y-3}" r="9.500" fill="#b8d4e4"/>'+piastra_([(156,548),(414,551),(422,571),(148,568)],('#8a6a50','#4a3228','#1a0f12'),380,11)
    sal('fronte',s)
def tenditore():
    s=''
    # il tenditore: i due muscoli finiscono in due occhielli, e gli occhielli nel nervo che scende dal cervello
    for a,b,k in(((560,366),(596,352),1),((664,360),(632,350),-1)):s+=tubi([a,((a[0]+b[0])/2,(a[1]+b[1])/2),b],lambda t:22,GHI,340+k,10,(5,9,6,.6))
    s+=fa(*(lambda q:(q[0]*.7+np.cos(q[2]*30+q[3]*1.4)*3,q[1]))(tubo_h([(612,350),(616,400),(618,450),(612,520)],lambda t:58-30*t)),('#f6d8c4','#b0707a','#3a1424'),345,13,(8,14,10,.7),bagno=.5,luc=20)
    for x,y in((556,360),(668,354)):s+=f'<circle cx="{x}" cy="{y}" r="19" fill="none" stroke="{INK}" stroke-width="21"/><circle cx="{x}" cy="{y}" r="19" fill="none" stroke="#a59cae" stroke-width="10"/><path d="M{x-15} {y-10}A19 19 0 0 1 {x+8} {y-17}" fill="none" stroke="#f0eaf2" stroke-width="3.500"/>'
    s+=piastra_([(570,336),(658,332),(652,384),(576,388)],fondi(GHI,RUG2,np.clip(rm_(18,350)*.5+.3,0,1)),351,13)+bullone(592,360,13)+bullone(636,357,13)
    for i,(P,w) in enumerate((([(612,500),(604,560),(570,610),(520,640)],15),([(613,505),(626,570),(668,620),(716,644)],15),([(612,510),(616,580),(610,660),(618,740)],17))):s+=tubi(P,lambda t,w=w:w*(1-.55*t),('#f6d8c4','#b0707a','#3a1424'),356+i*3,9,(5,9,7,.6))   # e poi si divide: due rami agli occhi, uno alla bocca
    sal('tenditore',s)
def piastra_(P,p,seme,ink=13,om=(6,10,8,.55),**q):
    m=masc(P);H=rm_(24,seme)*3+rm_(5,seme+1)*.8+np.clip(sfoca(m,6)*2-1,0,1)*12;return fa(H,m,p,seme+2,ink,om,**q)
# ═══ IL PORTELLO: la bocca vista da dentro, col retro dei denti. E' rimasto socchiuso
def dente(x,y,w,h,su,seme,oro=0):   # dente visto da dietro; su = pende dall'alto
    k=1 if su else -1;R=random.Random(seme);j=lambda a:a+R.uniform(-.06,.06);P=[(x-w*.5*j(1),y-k*h*.12),(x-w*.52*j(1),y+k*h*.40),(x-w*.44*j(1),y+k*h*.84),(x-w*.16,y+k*h*j(1)),(x+w*.12,y+k*h*j(.96)),(x+w*.42*j(1),y+k*h*.86),(x+w*.52*j(1),y+k*h*.40),(x+w*.5*j(1),y-k*h*.12)];m=masc(cr(P,True,6));H=gonfia(m,w*.26,300);c=np.exp(-((XX-x)/(w*.24))**2-((YY-(y+k*h*.62))/(h*.26))**2);H=H-c*w*.16+rm_(8,seme)*1.2
    p=('#ffe6a0','#c08430','#40200e') if oro else fondi(('#f6eccc','#b89c74','#4a3040'),('#c8a070','#6a4430','#24121a'),np.clip(sm(.55,0.,(YY-y)*k/h)*.9+rm_(16,seme+1)*.3,0,1));s=fa(H,m,p,seme+2,13,(7,13,9,.7),bagno=.5 if oro else .3,luc=18)
    if not oro:s+=brush([(x+w*R.uniform(-.1,.2),y+k*h*.95),(x+w*R.uniform(-.1,.1),y+k*h*.6),(x+w*R.uniform(-.2,.2),y+k*h*.34)],4,.05,.8,INK,.85)
    return s
def portello():
    s='';Q=random.Random(4);W_=lambda a,b,c,d,r:cr([(a+r,b),(c-r,b),(c,b+r),(c,d-r),(c-r,d),(a+r,d),(a,d-r),(a,b+r)],True,8)
    A=W_(300,268,900,1040,70);ma=masc(A);yo=640+.09*(XX-820)+8*np.sin(XX/17);ci=luci(rm_(40,420)*6+rm_(8,421)*1.6,('#5a66b4','#1e2458','#070818'),base=.38,forza=.5,seme=422);su=luci(rm_(20,423)*6+rm_(5,424)*1.6+np.sin(YY/9+rm_(30,425))*2,('#cfd3ee','#777ba6','#262850'),base=.42,forza=.56,seme=426);s+=immagine(np.where((YY>yo)[...,None],su,ci),ma)
    s+=clip(A,brush([(x,640+.09*(x-820)+8*math.sin(x/17)) for x in range(770,912,7)],7,.02,.02)+''.join(f'<circle cx="{Q.uniform(800,892):.0f}" cy="{Q.uniform(300,600):.0f}" r="{Q.uniform(1.6,3.6):.1f}" fill="#fdf6da"/>' for _ in range(22))+''.join(f'<ellipse cx="{x}" cy="{y}" rx="{r}" ry="{r*.42:.0f}" fill="#1a1838" stroke="{INK}" stroke-width="4"/>' for x,y,r in((846,690,8),(866,712,9),(838,748,12),(872,790,14),(834,850,18))))
    # chi ha bussato si e' lasciato dietro le dita? no: solo la scaletta, e la polvere che entra
    for x in(812,884):s+=clip(A,tubi([(x,900),(x+2,980),(x+3,1060)],lambda t:14,LAM,430+x,9))
    # il battente: lamiera con l'imbottitura, il volante, il catenaccio
    F_=W_(300,240,770,1060,40);m=masc(F_);a=((XX-540)+(YY-650))/92.;b=((XX-540)-(YY-650))/92.;cu=masc(W_(352,300,716,974,44));q=np.clip(np.abs(np.sin(np.pi*a)*np.sin(np.pi*b)),0,1)**.42;H=rm_(26,440)*3+rm_(6,441)*.8+np.clip(sfoca(m,8)*2-1,0,1)*16+cu*(q*24+rm_(12,442)*1.6-6);p=fondi(LAM,RUG2,np.clip(rm_(38,443)*.5+.2,0,1));p=fondi(p,('#efe4d2','#a4929a','#3a2b45'),cu);s+=fa(H,m,p,444,17,(20,14,18,.75),bagno=.15);z=''
    for i in range(-9,10):
        for j in range(-9,10):
            x,y=540+(i+j)*46,650+(i-j)*46
            if not(354<x<716 and 304<y<970):continue
            for d in((1,0),(0,1)):e=(540+(i+d[0]+j+d[1])*46,650+(i+d[0]-j-d[1])*46);c=((x+e[0])/2,(y+e[1])/2+3);z+=brush([(x,y),((x+c[0])/2,(y+c[1])/2+1.5),c],6.5,.05,.75)+brush([e,((e[0]+c[0])/2,(e[1]+c[1])/2+1.5),c],6.5,.05,.7)
            z+=f'<circle cx="{x}" cy="{y}" r="10.500" fill="{INK}"/><circle cx="{x-1}" cy="{y-2}" r="6" fill="#8f7a86"/><circle cx="{x-3}" cy="{y-4}" r="2" fill="#f4ead8"/>'
    s+=clip(W_(354,302,714,972,44),z)+brush(W_(352,300,716,974,44),8,.02,.02,closed=False)
    for x,y in((744,430),(744,700),(744,930),(470,1000),(630,1000)):s+=f'<circle cx="{x}" cy="{y}" r="12" fill="{INK}"/><circle cx="{x-2}" cy="{y-3}" r="7" fill="#cfcad8"/>'
    ORO_=('#e8c080','#8a5c30','#2a160e');cx,cy=560,640;C_=[(cx+math.cos(g/20*6.2832)*122,cy+math.sin(g/20*6.2832)*122) for g in range(21)]
    for g in(.35,2.45,4.55):s+=tubi([(cx,cy),(cx+math.cos(g)*62,cy+math.sin(g)*62),(cx+math.cos(g)*122,cy+math.sin(g)*122)],lambda t:27-5*t,ORO_,450+int(g*3),11,(12,22,13,.7))
    s+=tubi(C_,lambda t:34,fondi(ORO_,RUG2,np.clip(rm_(24,460)*.5+.2,0,1)),461,13,(14,26,15,.7),bagno=.5,luc=18)+bullone(cx,cy,34,ORO_)
    # lo straccio annodato al volante: qualcuno lo ha legato per non farlo girare piu'
    for i in range(3):s+=corda([(cx+112,cy-70+i*17),(cx+134,cy-52+i*17),(cx+100,cy-44+i*17)],17,470+i*3,(5,8,6,.6),9)
    s+=corda([(cx+126,cy-30),(cx+180,cy+60),(cx+206,cy+190)],17,480,(8,14,10,.7),9)
    # i denti piantati nella gengiva, e la gengiva che fa un arco attorno a ognuno
    for su,y in((1,258),(0,1052)):
        k=1 if su else -1;T_=((372,86,140,0),(466,92,120,0),(566,98,158,0),(674,98,104,1),(774,90,140,0),(858,70,90,0)) if su else ((366,84,104,0),(448,80,70,0),(762,86,78,0),(848,78,112,0))
        for i,(x,w,h,o) in enumerate(T_):s+=dente(x,y+k*14,w,h,su,500+i*5+(0 if su else 40),o)
        P=[(292,y-k*34),(284,y+k*30)]
        for x,w,h,o in T_:P+=[(x-w*.52,y+k*52),(x-w*.30,y+k*24),(x,y+k*14),(x+w*.30,y+k*24),(x+w*.52,y+k*52)]
        P+=[(916,y+k*30),(908,y-k*34)]
        if not su:P=[p for p in P if not(480<p[0]<730)];i=next(i for i,p in enumerate(P) if p[0]>700);P[i:i]=[(500,y+k*30),(560,y+k*8),(660,y+k*8),(712,y+k*30)]   # il buco dove passa la lingua
        m=masc(cr(P,True,6));H=gonfia(m,26,300)+rm_(14,540+su)*2.
        for x,w,h,o in T_:H+=9*np.exp(-((XX-x)/(w*.34))**2)*sm(y-k*60,y+k*20,YY)
        s+=fa(H,m,fondi(('#e88a94','#8a2c44','#2c0a1e'),('#b05a78','#5a1c3c','#1e0818'),np.clip(rm_(30,543+su)*.5+.3,0,1)),542+su*3,13,(8,14,11,.7),bagno=.7,luc=20)
        for x,w,h,o in T_:
            for d in(-.2,.06,.28):s+=brush([(x+d*w,y-k*26),(x+d*w*1.05+2,y-k*8),(x+d*w,y+k*Q.uniform(2,9))],4,.1,.8,INK,.8)
    # i muscoli della bocca: quelli che la tirano giu' agli angoli, inchiodati alla lamiera, e l'anello che la stringe
    for i,(P,w) in enumerate((([(300,330),(196,232),(84,150)],96),([(260,560),(150,560),(34,520)],84),([(290,930),(180,1020),(70,1130)],118),([(900,330),(1010,240),(1120,168)],96),([(940,560),(1050,570),(1166,540)],84),([(910,930),(1020,1030),(1130,1140)],118))):s+=fascio(P,lambda t,w=w:w*(1.12-.42*t+.16*math.sin(t*3.14)),560+i*8,(0,.26),16,(12,20,15,.7),n=6)+bullone(P[2][0]*.95+P[1][0]*.05,P[2][1]*.95+P[1][1]*.05,20)
    B=[(262,320),(326,222),(456,184),(600,196),(744,180),(872,222),(938,320),(952,480),(944,650),(958,820),(936,980),(872,1082),(740,1126),(600,1110),(460,1128),(328,1084),(264,980),(242,820),(256,650),(246,480)];s+=anello_m(B,118,400,.12,n=8,om=(12,22,17,.75))
    sal('portello',s)
# ═══ LA LINGUA E' IL TAPPETO. Inchiodata al pavimento: la casa non parla piu', per questo e' arrabbiata
def lingua():
    s='';Q=random.Random(6);sx=[(40,1190),(64,1000),(112,800),(176,600),(248,430),(330,300),(420,190),(470,110),(484,60)];dx=[(1172,1190),(1140,1000),(1088,800),(1022,600),(948,430),(868,300),(782,190),(734,110),(718,60)];P=[(-60,1240)]+cr(sx,False,10)+cr(dx,False,10)[::-1]+[(1260,1240)];m=masc(P);a=np.interp(YY,[y for _,y in sx[::-1]],[x for x,_ in sx[::-1]]);b=np.interp(YY,[y for _,y in dx[::-1]],[x for x,_ in dx[::-1]]);u=np.clip((XX-(a+b)/2)/((b-a)/2),-1.05,1.05);pr=(b-a)/1100;gr=.5*np.sin(YY/150)*.10
    H=np.sqrt(np.clip(1-u**4,0,1))*150*pr-np.exp(-((u-gr)/(.060+.02*np.sin(YY/60)))**2)*52*pr-46*pr*np.exp(-((u-gr)/.30)**2);v=np.cumsum(1/np.maximum(pr[:,600:601],.2),0)/1.;H+=np.cos(v/20+u*u*7+rm_(60,602)*1.2)*5.5*pr*(1-u*u)*.8
    g,_=squame(22,604,1.,1.35,.5);H+=(sfoca(g,1.8))*7*pr*np.clip(1.1-np.abs(u),0,1)+rm_(6,606)*1.0;pz=sm(330,90,YY);H+=pz*(np.cos((YY-60)/(13+.05*(YY-60))+u*u*2.4+rm_(30,612)*.6)*7)-sm(130,56,YY)*46+34*np.exp(-((YY-190)/70)**2)*(1-u*u)
    piega_=sm(980,1130,YY);p=fondi(('#f49a96','#a83c4e','#360a22'),('#d8b8b0','#8a5a6a','#2c1428'),np.clip(np.exp(-((u-gr)/.34)**2)*.62+rm_(50,607)*.25,0,1));p=fondi(p,('#c85a68','#6a1a34','#200616'),sm(.62,1.,np.abs(u))*.8);p=fondi(p,('#a878b0','#4a2458','#14061e'),np.clip(pz*1.1+rm_(26,613)*.12*pz,0,.92))   # dove la porta la schiaccia e' viola e gonfia
    # impronte: chi entra ci cammina sopra con la polvere sotto gli scarponi
    IM=np.zeros((N,N),np.float32);RI_=np.zeros((N,N),np.float32)
    ORME=[]
    for x,y,k,z in((420,980,-1,1.),(780,800,1,.86),(480,620,-1,.72),(712,470,1,.58)):
        l,h=74*z,186*z;yy=(YY-y)/h;q=np.hypot((XX-x-k*10*z*yy)/(l*np.maximum(.4,1-.26*np.exp(-((yy-.28)/.20)**2)-.10*yy)),yy);w=np.clip((1-q)*7+.35*rm_(9,614),0,1)*(1-np.exp(-((yy-.30)/.085)**2)*.95);IM=np.maximum(IM,w);ORME.append((x,y,k,z,l,h))
    IM=np.clip(IM*(1+.35*rm_(9,608)),0,1);H=H-IM*9+sfoca(RI_,1.6);p=fondi(p,('#d8cfdc','#8c7a94','#30223e'),np.clip(IM*(.60+.22*rm_(16,615))+0*RI_,0,.9)+.30*np.clip(rm_(30,609)-.8,0,1))
    s+=posa(luci(riempi(H,m),p,base=.33,forza=.62,cavo=.030,bagno=.75*(1-IM*.9),luc=24,seme=610,viola=.14,grana=.010),m,20,611,(20,26,20,.75));z=''
    for i in range(230):   # papille e pieghe a china
        y=Q.uniform(80,1190);yi=int(min(1199,y));t=Q.uniform(-.94,.94);A,B=a[yi,0],b[yi,0];x=(A+B)/2+t*(B-A)/2;k=(B-A)/1100
        if IM[yi,int(min(1199,max(0,x)))]>.3:continue
        l=Q.uniform(10,26)*k;z+=brush([(x-l,y),(x,y+l*.35),(x+l,y-l*.05)],4.6*k+.8,.2,.5,INK,.85)
    C=[((a[y,0]+b[y,0])/2+gr[y,0]*(b[y,0]-a[y,0])/2,y) for y in range(200,1190,30)];n=0
    while n<len(C)-2:l=Q.choice((3,4,6));k=C[n][1]/1190;z+=brush(C[n:n+l+1],4+9*k,.35,.45,INK,.9);n+=l
    for i in range(44):   # tratteggio sul fianco in ombra
        y=150+i*24;k=(b[min(1199,y),0]-a[min(1199,y),0])/1100;x=b[min(1199,y),0];z+=brush([(x-6,y),(x-40*k,y+6*k),(x-Q.uniform(60,100)*k,y+16*k)],6.5*k+1,.04,.9)
    for x,y,k,z_,l,h in ORME:   # la suola: orlo spezzato, sei tasselli davanti e tre dietro, consumati
        f=lambda a,b,x=x,y=y,k=k,z_=z_,l=l,h=h:(x+k*10*z_*b+a*l*(1-.26*math.exp(-((b-.28)/.20)**2)-.10*b),y+b*h)
        for lato in(-1,1):
            C=[f(lato*math.sqrt(max(0,1-b*b)),b) for b in np.linspace(-.97,.97,22)]
            for n0,n1 in((0,6),(7,12),(12,17),(17,22)):z+=brush(C[n0:n1],7*z_,.2,.4,INK,.9)
        for b in(-.80,-.60,-.40,-.20,.0,.16,.46,.62,.78):
            w_=math.sqrt(max(.05,1-b*b))*.80;e_=Q.uniform(-.1,.1)
            for lato in(-1,1):z+=brush([f(lato*w_*(.96+e_),b+.05),f(lato*w_*.5,b-.005),f(lato*.07,b-.045)],17*z_,.10,.18,'#4a1c34',.92)+brush([f(lato*w_*(.90+e_),b+.028),f(lato*w_*.5,b-.028),f(lato*.12,b-.062)],4.5*z_,.15,.3,'#f2e8f0',.65)
    s+=clip_(m,z)
    for x,y,k in((186,960,1.),(1030,940,1.),(336,560,.78),(872,556,.78)):   # i chiodi: la carne si raggrinza attorno
        for g in range(13):q=g/13*6.283+Q.uniform(-.2,.2);r0,r1=26*k,Q.uniform(48,80)*k;s+=brush([(x+math.cos(q)*r0,y+math.sin(q)*r0*.62),(x+math.cos(q+.08)*(r0+r1)/2,y+math.sin(q+.08)*(r0+r1)*.31),(x+math.cos(q)*r1,y+math.sin(q)*r1*.62)],5.4*k,.05,.9,'#2a0616',.95)
        s+=f'<ellipse cx="{x+4*k}" cy="{y+8*k}" rx="{34*k}" ry="{21*k}" fill="#4a0818"/>'+brush([(x+20*k,y+14*k),(x+30*k,y+50*k),(x+26*k,y+86*k)],12*k,.1,.7,'#8a1028')+brush([(x+18*k,y+16*k),(x+27*k,y+48*k)],3.4*k,.2,.6,'#ff9a98',.7)
        r=np.hypot((XX-x)/(30*k),(YY-(y-10*k))/(19*k));mm=np.clip((1-r)*19*k+.5,0,1);s+=tubi([(x,y+6*k),(x,y-6*k)],lambda t:20*k,GHI,620+x%50,9)+fa(np.sqrt(np.clip(1-r*r*.8,0,1))*13*k+rm_(6,622)*1.8,mm,fondi(GHI,RUG2,np.clip(rm_(9,623)*.4+.4,0,1)),624+y%40,10,(6,10,6,.7),bagno=.4,luc=14)
    sal('lingua',s)
# ═══ L'ORECCHIO E' LA RADIO: da fuori c'e' la parabola, da dentro la chiocciola. Ascolta sempre la stessa voce
def orecchio():
    s='';Q=random.Random(8);OS_=('#f4e6cc','#b0907c','#3c2434');OT=('#f0c878','#946430','#30180f')
    # i tre canali: anelli d'osso, ognuno su un piano diverso
    for i,(P,w) in enumerate((([(480,520),(500,340),(610,250),(690,330),(640,450),(560,520)],52),([(420,560),(300,430),(200,470),(190,600),(300,680),(400,660)],52),([(450,540),(330,380),(380,250),(500,270),(520,400),(500,520)],48))):
        s+=tubi(P,lambda t,w=w:w*(1+.30*math.exp(-((t-.06)/.07)**2)+.34*math.exp(-((t-.94)/.07)**2)),fondi(OS_,('#c09a80','#6e4e50','#241426'),np.clip(rm_(22,710+i)*.7+.4,0,1)),712+i*4,14,(12,20,14,.7),bagno=.35,luc=18)
    # la chiocciola: si allarga girando e finisce in una tromba
    cx,cy=610,740;A=lambda t:(.35+t*2.42)*6.2832;R_=lambda t:24+236*t**1.25;P=[(cx+math.cos(A(t))*R_(t),cy+math.sin(A(t))*R_(t)*.96) for t in np.linspace(0,1,40)];P+=[(P[-1][0]+d,P[-1][1]-d*d*.0006) for d in(44,88,132,176,220,262)];W=lambda t:30+122*(t/.87)**1.35 if t<.87 else 152+150*((t-.87)/.13)**1.8
    H=np.full((N,N),-1e3,np.float32);M=np.zeros((N,N),np.float32);TT_=np.zeros((N,N),np.float32);U_=np.zeros((N,N),np.float32)
    for k in range(5):   # a pezzi, dal piu' largo al piu' stretto: ogni giro sta sopra quello fuori
        a,b=1-(k+1)/5,1-k/5;q=P[int(a*45):int(b*45)+1];h,m,t,u=tubo_h(q,lambda t,a=a,b=b:W(a+(b-a)*t),.8);h=np.where(m>.5,h+(1-(a+(b-a)*t))*95,-1e3);v=h>H;H=np.where(v,h,H);TT_=np.where(v,a+(b-a)*t,TT_);U_=np.where(v,u,U_);M=np.maximum(M,m)
    ex,ey=P[-1];M=M*np.clip(12-((XX-ex)*math.cos(math.radians(-14))+(YY-ey)*math.sin(math.radians(-14))),0,1)   # la tromba finisce dove comincia la sua bocca
    H=H+np.sin(TT_**.8*150+U_*U_*1.2)*(1.2+3.0*TT_)*(M>.5)+rm_(16,732)*2.6+rm_(5,733)*.9;p=fondi(OS_,('#d8a884','#8a5a50','#2c1624'),np.clip(rm_(34,730)*.6+.34+.4*np.sin(TT_**.8*150)*.4+rm_(9,734)*.12,0,1));s+=fa(riempi(H,M),M,p,731,18,(16,28,20,.75),bagno=.4,luc=18,cavo=.034)
    z=''
    for i in range(96):   # righe di crescita, a china
        t=(i+Q.uniform(.1,.9))/96;lu_=Q.uniform(-.55,.30);j=t*45;k=min(44,int(j));x,y=P[k];dx,dy=P[k+1][0]-x,P[k+1][1]-y;l=math.hypot(dx,dy) or 1;w=W(t)/2;x+=dx*(j-k);y+=dy*(j-k);n=(-dy/l,dx/l);z+=brush([(x+n[0]*w*b-dx/l*w*.12*b*b,y+n[1]*w*b-dy/l*w*.12*b*b) for b in(-.97,(lu_-.97)/2,lu_)],2.4+4*t,.05,.9,INK,.85)
    s+=clip_(M,z)
    # crepe nell'osso
    for x,y,g in((300,760,1.2),(470,980,-.6),(820,820,2.4),(560,600,.4)):
        C=[(x,y)]
        for _ in range(5):g+=Q.uniform(-.7,.7);C.append((C[-1][0]+math.cos(g)*22,C[-1][1]+math.sin(g)*22))
        s+=brush(C,6,.02,.8)+brush([C[2],(C[2][0]+14,C[2][1]-18),(C[2][0]+34,C[2][1]-24)],3.6,.05,.9)+brush([(p+4,q+3) for p,q in C],2,.1,.8,'#fff4dc',.6)
    # la bocca della tromba: un orlo di carne, dentro il buio e una membrana che vibra
    x,y=P[-1];ang=-14;c,q=math.cos(math.radians(ang)),math.sin(math.radians(ang));e=lambda a,b,o=0:[(x+c*(math.cos(g)*b+o)-q*math.sin(g)*a,y+q*(math.cos(g)*b+o)+c*math.sin(g)*a) for g in np.linspace(0,6.2832,40)[:-1]]
    E1,E2=e(172,84,0),e(142,62,4);s+=fascio(e(156,72,0)+e(156,72,0)[:1],lambda t:34,744,(0,0),13,(8,16,12,.7),n=3)+f'<path d="{path(E2)}" fill="#12060e"/>'
    m=masc(e(132,54,6));u,v=((XX-x-c*6)*c+(YY-y-q*6)*q)/54,(-(XX-x-c*6)*q+(YY-y-q*6)*c)/132;r=np.hypot(u,v);s+=immagine(luci(np.cos(r*20)*3+rm_(9,750)*1.4-r*r*20,('#e08a80','#7a2434','#1e0612'),base=.24+.10*(1-r),forza=.5,seme=751,bagno=.4),m)+clip(e(132,54,6),''.join(brush([(x+c*6+math.cos(g)*8,y+math.sin(g)*10),(x+c*6+math.cos(g)*30,y+math.sin(g)*60),(x+c*6+math.cos(g+.1)*58,y+math.sin(g+.1)*124)],4,.1,.8,INK,.8) for g in np.linspace(0,6.28,13)[:-1]))
    # al centro la manopola, coi due bulloni che la tengono alla costola
    r=np.hypot((XX-cx)/46,(YY-cy)/44);m=np.clip((1-r)*44+.5,0,1);s+=fa(np.sqrt(np.clip(1-r*r,0,1))*30+np.cos(np.arctan2(YY-cy,XX-cx)*14)*3*sm(.6,.9,r),m,OT,755,12,(7,12,9,.7),bagno=.6,luc=18)+brush([(cx-4,cy+6),(cx+12,cy-14),(cx+26,cy-30)],8,.1,.1)
    sal('orecchio',s)
# ═══ IL BANCO: il posto di comando da cui si guidava la casa. Imbottito sull'orlo come le pareti; il piano e' di lamiera, coi cerchi lasciati dai vasi
def banco():
    s='';Q=random.Random(12);P=[(-40,60),(1240,60),(1240,184),(-40,184)];m=masc(P);H=rm_(50,800)*4+rm_(14,801)*1.6+rm_(4,802)*.6;v=(YY-60)/150.
    for x in(300,660,960):H-=9*np.exp(-((XX-x-(YY-130)*(x-600)*.0012)/4)**2)
    im=np.zeros((N,N),np.float32)
    for x,y in((176,124),(520,128),(980,124),(1010,130)):r=np.hypot((XX-x)/112,(YY-y)/28);an=np.arctan2(YY-y,XX-x);im=np.maximum(im,np.exp(-((r-1)/.05)**2)*np.clip(.6+.7*np.sin(an*2+x),0,1))
    p=fondi(('#cfc6d6','#7a7088','#241c34'),RUG2,np.clip(rm_(44,803)*.45+.22,0,1));p=fondi(p,('#5a3a3c','#2c1622','#0e0610'),im*.75);pol=np.clip(rm_(30,804)*.5+.1+sm(110,64,YY)*.5,0,.8);p=fondi(p,('#e4e0f0','#a29cbc','#3c3656'),pol);s+=posa(luci(H,p,base=.42,forza=.55,cavo=.02,seme=805,grana=.012),m,16,806,None);z=''
    for x in(300,660,960):z+=brush([(x+(y-130)*(x-600)*.0012,y) for y in(62,100,140,182)],6,.05,.05)
    for x in(40,270,330,630,690,930,990,1160):
        for y in(80,162):z+=f'<ellipse cx="{x+(y-130)*(x-600)*.0012:.0f}" cy="{y}" rx="{8+y*.012:.1f}" ry="5.500" fill="{INK}"/><ellipse cx="{x-1.5+(y-130)*(x-600)*.0012:.0f}" cy="{y-1.6}" rx="4.600" ry="2.800" fill="#d8d0e0"/>'
    for _ in range(46):x,y,l=Q.uniform(10,1180),Q.uniform(74,172),Q.uniform(14,60);z+=brush([(x,y),(x+l*.5,y+Q.uniform(-3,3)),(x+l,y+Q.uniform(-5,5))],Q.uniform(1.8,3.2),.1,.8,INK,.7)
    s+=clip(P,z)
    # il fianco: lamiera d'oro spiegazzata, quella di fuori, con le spie spente e una sola accesa
    P=[(-40,236),(1240,236),(1240,560),(-40,560)];m=masc(P);g,i_=squame(74,810,1.2,.9,.7);H=sfoca(g,5)*26+i_*22+rm_(20,811)*4+rm_(6,812)*1.2;p=fondi(ORO,('#b88868','#6a4038','#201018'),np.clip(rm_(60,813)*.4+.35,0,1));s+=posa(luci(sfoca(H,2),p,base=.24,forza=.62,cavo=.03,seme=814,bagno=.35,luc=16),m,12,815,None)
    for x,r in((170,46),(330,34),(600,60),(860,34),(1010,46)):
        y=374;s+=f'<circle cx="{x+5}" cy="{y+9}" r="{r+12}" fill="#0a0410" opacity=".6" filter="url(#b1)"/>';e=np.hypot(XX-x,YY-y)/r;s+=fa(-np.abs(e-1.08)*60*(e<1.3)+rm_(8,816)*1.2,np.clip((1.24-e)*r+.5,0,1),fondi(GHI,RUG2,np.clip(rm_(18,817)*.5+.3,0,1)),818,12,None)+f'<circle cx="{x}" cy="{y}" r="{r}" fill="#171022" stroke="{INK}" stroke-width="6"/>'
        a=Q.uniform(-2.6,-.6);s+=''.join(brush([(x+math.cos(g)*r*.86,y+math.sin(g)*r*.86),(x+math.cos(g)*r*.66,y+math.sin(g)*r*.66)],4,.1,.1,'#e8dcc8') for g in np.linspace(-3.5,.36,9))+brush([(x,y),(x+math.cos(a)*r*.74,y+math.sin(a)*r*.74)],7,.05,.6,'#ff5a4a')+f'<circle cx="{x}" cy="{y}" r="7" fill="#d8ccd8"/><path d="M{x-r*.7:.0f} {y-r*.3:.0f}A{r*.76:.0f} {r*.76:.0f} 0 0 1 {x+r*.1:.0f} {y-r*.74:.0f}" fill="none" stroke="#eaf4ff" stroke-width="5" opacity=".5" stroke-linecap="round"/>'
    # l'orlo imbottito: un rotolo di stoffa con le pieghe attorno ai bottoni, rattoppato
    h,m,t,u=tubo_h([(-60,210),(300,214),(620,208),(930,215),(1260,210)],lambda t:74);B=[(x+Q.uniform(-13,13),211+Q.uniform(-7,7)) for x in range(26,1200,92)];H=np.maximum(h,0)*.9+rm_(9,820)*1.1+rm_(3.5,821)*.5
    for x,y in B:H-=20*np.exp(-np.hypot((XX-x)/11,(YY-y)/11)**2)+9*np.exp(-((XX-x)/7)**2);d=np.hypot(XX-x,YY-y);H+=np.cos(np.arctan2(YY-y,XX-x)*9+x)*np.exp(-(d/34)**2)*3
    s+=fa(H,m,fondi(('#efe4d2','#a4929a','#3a2b45'),('#d8d0a8','#8a7a6a','#2e2434'),np.clip(rm_(50,822)*.42+.3,0,1)),823,15,(4,22,14,.75),base=.38)
    for x,y in B:
        for g in range(12):q=g*.5236+Q.uniform(-.1,.1);r1_=Q.uniform(20,36);s+=brush([(x+math.cos(q)*9,y+math.sin(q)*9),(x+math.cos(q+.05)*r1_*.6,y+math.sin(q+.05)*r1_*.6),(x+math.cos(q)*r1_,y+math.sin(q)*r1_*.92)],3.,.05,.9,INK,.85)
        s+=f'<circle cx="{x}" cy="{y}" r="10.500" fill="{INK}"/><circle cx="{x-1}" cy="{y-2}" r="6.200" fill="#8f7a86"/><circle cx="{x-3}" cy="{y-4}" r="2.200" fill="#f4ead8"/>'
    for i,(x,w,g) in enumerate(((352,84,-.10),(792,66,.13))):   # nastro d'oro, messo storto
        q=[(x+(u*math.cos(g)-v*math.sin(g))+Q.uniform(-3,3),210+(u*math.sin(g)+v*math.cos(g))) for u,v in((-w/2,-44),(-w*.1,-46),(w/2,-43),(w/2+4,0),(w/2-2,43),(0,45),(-w/2,42),(-w/2-4,4))];mq=np.minimum(masc(q),sm(-6,3,masc([(-40,168),(1240,168),(1240,254),(-40,254)])*9-6+0*XX));h2=h*.9+rm_(12,860+i)*4+rm_(4,862+i)*1.4+np.cos((XX+YY*.3)/7+rm_(16,864)*2)*1.6;s+=fa(h2,mq,fondi(ORO,('#a87850','#5a3428','#1c0e14'),np.clip(rm_(20,866+i)*.5+.4,0,1)),868+i,10,(5,8,7,.6),bagno=.3,luc=14)
    x,y=588,214;a=[(x-52,y-16),(x-18,y+4),(x+16,y-10),(x+54,y+6)];b=[(x+48,y+14),(x+10,y+24),(x-24,y+16)];s+=f'<path d="{path(cr(a+b,True,6))}" fill="#120a18" stroke="{INK}" stroke-width="8" stroke-linejoin="round"/>'
    for i in range(46):
        u=Q.random();px,py=x-44+90*u,y+2+Q.uniform(-6,8);g=1.5+Q.uniform(-.8,.8);L=Q.uniform(24,74);s+=brush([(px,py),(px+math.cos(g)*L*.35+Q.uniform(-6,6),py+math.sin(g)*L*.35),(px+math.cos(g+.4)*L*.7,py+L*.7),(px+math.cos(g)*L+Q.uniform(-14,14),py+math.sin(g)*L)],Q.uniform(2.,3.4),.02,.7,(INK,'#d8cfc4','#8a7c88','#5a4c60')[Q.choice((0,0,1,2,2,3))],.95)
    s+=brush(a,7,.2,.2,INK)+brush([(p-1,q-5) for p,q in a],2.4,.2,.3,'#f6ecd8',.8)
    s+=hatch([(x,244) for x in range(-20,1240,60)],[(x,227) for x in range(-20,1240,60)],150,4.4,.05,lo=.3,hi=1)
    sal('banco',s)
def clip_(M,z):
    i=nuovo();return f'<mask id="m{i}" maskUnits="userSpaceOnUse" x="0" y="0" width="1200" height="1200">'+immagine(np.ones((N,N,3),np.float32),M)+f'</mask><g mask="url(#m{i})">{z}</g>'
def catene():   # i due capi della morsa, appesi dritti: la casa pende, il cervello no
    s=''
    for P,sd in(([(336,266),(334,150),(338,34)],1),([(822,266),(824,160),(820,52)],2)):s+=''.join(catena([(x+7,y+10) for x,y in P],19,sd,('#0a0410',)*3).join(('<g opacity=".5" filter="url(#b1)">','</g>')))+catena(P,19,sd)+bullone(P[-1][0],P[-1][1]-4,15)
    salva('strati/te-catene.svg',1080,1920,s)
def nervi():   # dall'orecchio salgono dietro l'occhio, fino alla parabola
    s=''
    for i,(P,w) in enumerate((([(112,900),(126,820),(168,760),(196,680),(236,600)],13),([(134,900),(152,840),(196,776),(222,700),(262,620)],10),([(150,910),(190,860),(230,790),(246,720),(290,640)],9))):s+=tubi(P,lambda t,w=w:w,('#f0a898','#a04458','#34101e'),900+i*3,7,(9,14,9,.6),segna=lambda t,u,m:np.cos(t*40)*1.)
    salva('strati/te-nervi.svg',1080,1920,s)
def moncone():   # di qui l'altro orecchio e' stato strappato: resta l'orlo rotto dell'osso, i bulloni e i nervi tagliati
    s='';Q=random.Random(15);OS_=('#f4e6cc','#b0907c','#3c2434');cx,cy=600,520
    P=[(cx+math.cos(g)*(236+Q.uniform(-22,22)),cy+math.sin(g)*(270+Q.uniform(-22,22))) for g in np.linspace(0,6.2832,15)[:-1]];m=masc(cr(P,True,5));s+=fa(gonfia(m,16,300)+rm_(24,920)*5+rm_(6,921)*1.4,m,fondi(('#c89a98','#6a3444','#200c18'),('#8a5a70','#3e1a30','#14060f'),np.clip(rm_(34,922)*.5+.4,0,1)),923,14,(8,14,16,.7),bagno=.5,luc=18)
    for i,(P,w) in enumerate((([(540,480),(500,600),(520,740),(478,860)],44),([(620,500),(640,660),(606,800),(640,960)],38),([(690,480),(730,580),(716,700),(756,790)],34))):   # nervi tagliati, col midollo bianco
        s+=tubi(P,lambda t,w=w:w*(1-.10*t),('#f0a898','#a04458','#34101e'),930+i*4,13,(12,20,14,.65),bagno=.5,luc=18,segna=lambda t,u,m:np.cos(t*30)*1.8);x,y=P[-1];r=w*.44;s+=f'<ellipse cx="{x}" cy="{y+4}" rx="{r+7:.1f}" ry="{r*.62+7:.1f}" fill="{INK}"/><ellipse cx="{x}" cy="{y+3}" rx="{r:.1f}" ry="{r*.62:.1f}" fill="#8a2038"/><ellipse cx="{x-1}" cy="{y+1}" rx="{r*.55:.1f}" ry="{r*.32:.1f}" fill="#f4dcc8"/>'+brush([(x+4,y+12),(x+5,y+40),(x+3,y+70+20*i)],9,.1,.3,'#9a1a30')
    # la corona d'osso rotta
    for i,(a0,a1) in enumerate(((2.5,4.9),(5.2,7.3))):
        g=np.sort([a0,a1]+[Q.uniform(a0,a1) for _ in range(13)]);E=[(cx+math.cos(q)*(250+Q.uniform(-8,8)),cy+math.sin(q)*(286+Q.uniform(-8,8))) for q in g];I=[(cx+math.cos(q)*(190+(w_:=Q.choice((-44,-26,-8,6,20,32)))),cy+math.sin(q)*(222+w_)) for q in g];m=masc(E+I[::-1]);s+=fa(gonfia(m,34,300)+rm_(18,950+i)*3+rm_(5,952+i)*1,m,fondi(OS_,('#c09a80','#6e4e50','#241426'),np.clip(rm_(24,954+i)*.6+.35,0,1)),956+i*3,14,(8,14,11,.7),bagno=.3,luc=16)
        for q in np.linspace(a0+.3,a1-.3,3):s+=bullone(cx+math.cos(q)*226,cy+math.sin(q)*258,17)
    sal('moncone',s)
if __name__=='__main__':
    for n in sys.argv[1:]:random.seed(sum(map(ord,n)));globals()[n]()
