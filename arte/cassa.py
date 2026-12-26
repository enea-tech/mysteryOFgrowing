# La cassa che DJ Micelio lascia nella Tana: legno vecchio che si e' gonfiato attorno all'altoparlante fino a farne un occhio. Le lamelle di un fungo fanno da iride,
# in alto un orecchio nato dal legno ascolta le piante, il cavo e' della famiglia di Ugo. Due versioni: 'dorme' (palpebra a mezz'asta) e 'sveglia' (volume alto)
import sys
from resina import *
from resina import _n
WX,WY,WR=470,822,250   # l'occhio
EX,EY,EZ=452,428,1.12   # l'orecchio
def lato(a,b,seme,n=9,j=3.4):   # uno spigolo consumato: mai dritto
    R=random.Random(seme);return [(a[0]+(b[0]-a[0])*i/n+R.uniform(-j,j),a[1]+(b[1]-a[1])*i/n+R.uniform(-j,j)) for i in range(1,n)]
def giro(P,s0,c=14):   # poligono con gli angoli smussati
    o=[]
    for i,p in enumerate(P):
        q=P[i-1];r=P[(i+1)%len(P)];f=lambda t:(p[0]+(t[0]-p[0])*c/math.dist(p,t),p[1]+(t[1]-p[1])*c/math.dist(p,t));o+=[f(q),((p[0]*2+f(q)[0]+f(r)[0])/4,(p[1]*2+f(q)[1]+f(r)[1])/4),f(r)]+lato(f(r),r,s0+i)
    return o
FA=[(136,292),(792,262),(812,1120),(158,1146)];FI_=[(792,262),(1034,204),(1040,1034),(812,1120)];SO=[(136,292),(392,214),(1034,204),(792,262)]
TU=[(136,292),(392,214),(1034,204),(1040,1034),(812,1120),(158,1146)]
LE=('#dba869','#7f4e30','#1e1018');LS=('#a8744a','#4c2b28','#150b14');CA_=('#dfa88e','#8d5458','#2a1424');VI_=('#c0a8ec','#5f4498','#1c1036')
D_=np.hypot(XX-WX,(YY-WY)*1.0);TH=np.arctan2(YY-WY,XX-WX)
def palp(ap):   # orlo della palpebra di sopra e di quella di sotto. ap 0..1
    u=(XX-WX)/WR;su=WY+(-34-172*ap)+(74-18*ap)*u*u+(10*u)+6*np.sin(u*5+1);gi=WY+(150+52*ap)-(74+20*ap)*u*u-8*u+5*np.sin(u*6);return su,gi
def graffi(H,m,n,seme):
    R=random.Random(seme)
    for _ in range(n):x,y=R.uniform(170,760),R.uniform(300,1110);a=R.uniform(0,6.28);l=R.uniform(14,60);s,d,t,z=lin([(x,y),(x+math.cos(a)*l*.5+2,y+math.sin(a)*l*.5),(x+math.cos(a)*l,y+math.sin(a)*l)],6);H[s]-=2.6*np.exp(-(d/1.5)**2)*punta(t,.3,.3)*m[s]
# ═══ IL MOBILE
def mobile():
    m=masc(giro(TU,40,18));f=masc(FA);l=masc(FI_)*(1-f);t=np.clip(m-f-l,0,1)*(YY<300)
    xe=792+(YY-262)*20/858;y_s=292-(XX-136)*30/656;H=np.zeros((N,N),np.float32)-np.clip(XX-xe,0,400)*.62*(1-t)-np.clip(y_s-YY,0,200)*1.1*(f+l<.5);H=sfoca(H,7)
    k=1-sm(WR-10,WR+150,D_);fa=sfoca(f,3)
    # la vena del legno gira attorno all'occhio e all'orecchio, come attorno a un nodo
    e=np.hypot((XX-EX)/.72,YY-EY);ke=1-sm(110,220,e);w=XX*.052+rm_(90,1)*2.4+rm_(26,2)*.5;w=w*(1-k)+(D_*.075+rm_(60,3)*1.2)*k;w=w*(1-ke)+(e*.085+1)*ke
    wl=YY*.0+XX*.09+rm_(70,4)*2.2+.3*np.sin(YY*.01);v=np.where(f>.5,np.sin(w),np.sin(wl));fi=rm_(2,5)*.5+rm_(5,6)*.4
    H+=(2.5*v*np.clip(.75+.5*rm_(34,10),.1,1.4)+fi*.6+rm_(50,7)*2.6)*sfoca(m,3)
    # il legno gonfio: due onde attorno all'occhio, una culla attorno all'orecchio
    H+=fa*(40*np.exp(-((D_-WR-16)/40)**2)+12*np.exp(-((D_-WR-92-8*np.sin(TH*3))/20)**2)*sm(-1.,.4,-np.sin(TH)))
    # assi del fronte: due giunture verticali che si perdono nel gonfio
    for x0,s in((300,1),(640,2)):x=x0+(YY-262)*20/858+5*np.sin(YY*.012+s);H-=fa*7*np.exp(-((XX-x)/3.4)**2)*np.clip(sm(WR+50,WR+110,D_)*sm(120,170,e),0,1)
    # branchie sul fianco: cinque tagli
    br=np.zeros((N,N),np.float32)
    for i in range(5):
        y=420+i*112;P_=[(852,y+40),(900,y-6),(960,y-32),(1004,y-34)];s,d,tt,z=lin(P_,34,16);g=np.exp(-(d/(13*punta(tt,.25,.3)+1.5))**2);br[s]=np.maximum(br[s],g);H[s]+=-30*g+11*np.exp(-((d-22)/9)**2)*(z>0)*punta(tt,.2,.3)
    graffi(H,m*sm(WR+20,WR+60,D_),26,31)
    n_=np.clip(.5+.55*v*np.clip(.8+.5*rm_(34,10),.1,1.4)+.25*rm_(6,8),0,1);p=fondi(LE,LS,n_*.86+.06);p=fondi(p,('#8f9a5a','#4a5230','#171a18'),np.clip(rm_(44,9)*.5+.9*sm(980,1130,YY)-.35,0,.55));p=fondi(p,VI_,np.clip(rm_(60,10)*.3-.12,0,.3))
    sc=.17*l+.09*sm(900,1140,YY)-.06*t+.10*sfoca(np.clip(1-np.abs(XX-xe)/18,0,1),3)*l
    C=luci(riempi(H,m),p,base=.44,forza=.60,cavo=.036,bagno=.34,luc=26,scuro=sc,verde=0)
    C=C*(1-br[...,None]*.92)+esa('#0c0612')*br[...,None]*.92
    s=ombra(m,14,20,16,.6)+contorno(m,11,3)+immagine(C,m,1)
    # fibre a china: seguono la vena, girano attorno all'occhio
    R=random.Random(77)
    for i in range(30):
        q=R.uniform(-3.0,-.1) if i<21 else R.uniform(.5,2.7);r=WR+R.uniform(48,118);n=R.uniform(.10,.26);P_=[(WX+math.cos(q+j*n/4)*(r+3*math.sin(j*2+i)),WY+math.sin(q+j*n/4)*(r+3*math.sin(j*2+i))) for j in range(5)]
        if all(154<x<782 and 300<y<1108 and math.hypot((x-EX)/.72,y-EY)>150 for x,y in P_):s+=brush(P_,R.uniform(3,5),.4,.5,INK,.62)
    for i in range(26):
        x,y=R.choice((R.uniform(170,300),R.uniform(620,775))),R.uniform(310,540);l=R.uniform(40,120);P_=[(x+4*math.sin(y*.03+j),y+l*j/3) for j in range(4)]
        if all(math.hypot(a-WX,b-WY)>WR+40 and math.hypot((a-672),b-424)>88 for a,b in P_):s+=brush(P_,R.uniform(2.6,4.4),.4,.5,INK,.55)
    # spigoli: china viva, a pezzi
    s+=brush([(792,266),(800,520),(804,800),(812,1116)],10,.06,.05)+brush([(782,272),(789,500),(793,760)],4,.1,.5,'#f2cc92',.55)+brush([(142,293),(360,283),(600,273),(790,263)],8,.05,.05)+brush([(160,301),(380,292),(600,282)],4.5,.1,.4,'#ffe2ac',.6)
    s+=hatch([(818,300),(822,560),(826,820),(830,1090)],[(1010,250),(1014,500),(1018,760),(1020,1010)],58,4.4,.02,lo=.10,hi=.34)
    s+=hatch([(1030,240),(1032,520),(1034,1000)],[(900,262),(900,560),(900,1040)],44,4.2,-.02,lo=.10,hi=.36)
    s+=hatch([(180,1136),(420,1128),(800,1112)],[(180,1010),(420,1000),(800,980)],46,4.4,.03,lo=.16,hi=.5)
    s+=hatch([(150,360),(156,640),(164,1100)],[(300,360),(300,640),(300,1100)],36,4,.03,lo=.08,hi=.26)
    return s
# ═══ L'OCCHIO
def occhio(ap,look):
    m=np.clip(WR+6-D_,0,1);px,py=look;cx,cy=WX+px,WY+py;d=np.hypot(XX-cx,YY-cy);a=np.arctan2(YY-cy,XX-cx)
    # lamelle: passo irregolare, e verso l'orlo ne nascono altre tra una e l'altra
    a2=a+.035*np.sin(a*3+1)+.025*np.sin(a*7+2)+rm_(40,21)*.012;l1=np.abs(np.sin(a2*17))**.55;l2=np.abs(np.sin(a2*34+.4))**.6;k=sm(130,168,d+10*np.sin(a*9));g=l1*(1-k)+np.minimum(l1,l2)*k
    R1,R0=196,74;t=np.clip((d-R0)/(R1-R0),0,1);H=-58*(1-t)**.8*(d>R0-6)+(g-1)*9*sm(R0-4,R0+16,d)*(1-sm(R1-10,R1+4,d))+rm_(3,22)*.35
    an=np.clip(1-((d-222)/30)**2,0,1);H=np.where(d>192,np.sqrt(an)*25-4+1.6*np.sin(a*46),H);H=np.where(d<R0,np.sqrt(np.clip(1-(d/R0)**2,0,1))*52-46,H)
    p=fondi(('#fff2a0','#eda628','#7c2c12'),('#f0a45a','#a8401e','#380e1a'),sm(.20,.86,t+.16*g-.08));p=fondi(p,('#e2ff96','#8fb63a','#33401a'),np.clip(1-np.abs(t-.07)/.17,0,1)*.75)
    p=fondi(p,('#9c86c4','#3c2a5c','#120a1e'),sm(190,198,d));p=fondi(p,('#40306a','#120a20','#040207'),1-sm(R0-2,R0+3,d))
    C=luci(H,p,base=.46,forza=.58,cavo=.030,bagno=.5,luc=40,scuro=.10*(1-g)*(d>R0)*(d<R1));C=C*(1-(np.exp(-((d-R0-3)/6)**2)*.8+np.exp(-((d-R1+1)/5)**2)*.85)[...,None])
    if ap>.5:C=C+(1-C)*(np.exp(-((d-R0-26)/42)**2)*.30*(d>R0))[...,None]*esa('#ffd65a')
    s=immagine(C,m)
    for i in range(34):   # china tra una lamella e l'altra
        q=i*math.pi/17+random.uniform(-.03,.03);r0,r1=R0+random.uniform(6,18),R0+random.uniform(46,112);c_,s_=math.cos(q),math.sin(q);s+=brush([(cx+c_*r1,cy+s_*r1),(cx+c_*(r0+r1)/2+3*s_,cy+s_*(r0+r1)/2-3*c_),(cx+c_*r0,cy+s_*r0)],4.2,.7,.08,INK,.8)
    # luce nella pupilla: la lampada viola e una finestrella
    s+=sf(cx-22,cy-26,21,15,'#cdb8ff',.85,0)+sf(cx-25,cy-29,11,8,'#ffffff',.98,0)+sf(cx+26,cy+24,8,6,'#9a7ae0',.6,0)+brush([(cx-34,cy+42),(cx+4,cy+56),(cx+42,cy+36)],7,.4,.4,'#8a6cd0',.65)
    su,gi=palp(ap);lm=np.clip(WR+8-D_,0,1)
    s+=tinta_('#0a0410',lm*np.clip(np.exp(-np.clip(YY-su,0,400)/(30+10*ap))*.86*(YY>su-4),0,1))+tinta_('#0a0410',lm*np.exp(-np.clip(gi-YY,0,400)/16)*.6)+tinta_('#0a0410',lm*sm(WR-46,WR,D_)*.75)
    # venuzze sulla corona, se e' sveglia
    for (P_,w) in((((WX-236,WY+20),(WX-214,WY+4),(WX-196,WY+14)),5),(((WX+232,WY-30),(WX+212,WY-18),(WX+198,WY-26)),5)):s+=brush(P_,w,.1,.6,'#8c2c3c',.7)
    out=[]
    for sopra in(1,0):
        dl=(su-YY) if sopra else (YY-gi);r=np.sqrt(np.clip((WR+34)**2-D_**2,0,None));z=r*.30;q=sfoca(np.clip(dl+.5,0,1)*np.clip(WR+22-D_,0,1),1);pl=np.clip(dl+.5,0,1)*np.clip((WR+24-D_)/16,0,1)
        F=z+12*np.exp(-((dl-11)/9)**2)-9*np.exp(-((dl-30)/6)**2)*(1 if sopra else .7)
        if sopra:
            for h,w_,b in((66+36*(1-ap),6,.9),(118+30*(1-ap),7,1.),(168,7,.7)):x=dl-h*(1-.14*ap)-7*np.sin(XX*.022+h)-.0009*(XX-WX)**2;F-=(9*np.exp(-(x/w_)**2)-6*np.exp(-((x-13)/8)**2))*b
        F=F+rm_(24,33)*1.8+(np.sin(dl*.17+rm_(30,34)*1.4)*1.0+rm_(3,35)*.35);n_=np.clip(.45+.4*np.sin(dl*.17+rm_(30,34)*1.4),0,1);p=fondi(fondi(LE,LS,n_*.6),CA_,np.clip(.72-dl/170,0,.72));p=fondi(p,('#f0b8a0','#a85a58','#3a1626'),np.clip(1-np.abs(dl-6)/12,0,1)*.8)
        C=luci(F,p,base=.44 if sopra else .42,forza=.62,cavo=.04,bagno=.40,luc=28,scuro=(.0 if sopra else .10)+.10*sm(60,240,XX-WX))
        s+=immagine(C,pl)
        u=np.linspace(-.985,.985,26);yv=lambda a_:float((su if sopra else gi)[int(np.clip(WY,0,1199)),int(np.clip(WX+a_*WR,0,1199))]);L=[(WX+a_*WR,yv(a_)) for a_ in np.linspace(-1.04,1.04,40)];L=[(x,y) for x,y in L if math.hypot(x-WX,y-WY)<WR+13];s+=brush(L,17 if sopra else 11,.12,.12)+(brush([(x,y-9) for x,y in L[3:-7]],4.5,.3,.4,'#ffdcc0',.75) if sopra else brush([(x,y+7) for x,y in L[5:-5]],4,.3,.4,'#f4c4a8',.6))
        if sopra:
            for h in(66+36*(1-ap),118+30*(1-ap)):
                P_=[(WX+a_*WR,yv(a_)-h*(1-.14*ap)-7*math.sin((WX+a_*WR)*.022+h)-.0009*(a_*WR)**2) for a_ in np.linspace(-.72,.70,16)];P_=[(x,y) for x,y in P_ if math.hypot(x-WX,y-WY)<WR+16]
                if len(P_)>3:s+=brush(P_,7.5,.3,.35,INK,.92)
    # dove la palpebra entra nel legno: solo qualche ruga, nessun bordo
    for q in(-2.75,-2.35,-1.95,-1.5,-1.1,-.72,-.35):
        r=WR+34+8*math.sin(q*5);P_=[(WX+math.cos(q+j*.09)*(r+j*7),WY+math.sin(q+j*.09)*(r+j*7)) for j in range(-1,3)];s+=brush(P_,6,.35,.5,INK,.8)
    for q in(.35,.8,1.3,1.8,2.3,2.75):
        r=WR+26+6*math.sin(q*4);P_=[(WX+math.cos(q+j*.10)*(r+j*5),WY+math.sin(q+j*.10)*(r+j*5)) for j in range(-1,3)];s+=brush(P_,6,.35,.5,INK,.75)
    return s
# ═══ L'ORECCHIO: nasce dal legno, stessa vena e stessa luce
def contorno_k(m,w,seme):k=sfoca(m,w*.8);k=k+.35*(np.pad(k,((2,0),(2,0)),mode='edge')[:N,:N]-k);return np.clip((k-np.clip(.13+.04*rumore((N,N),26,seme),.05,.25))*9,0,1)
vivo=lambda k:tinta_(INK,k)
def orlo(C,m,dove):k=((1-sm(.62,.97,sfoca(m,2)))*dove)[...,None];return C*(1-k)+esa(INK)*k   # tra colore e contorno non resta luce, tranne dove il pezzo nasce dal legno
def orecchio():
    c,s_=math.cos(math.radians(-9)),math.sin(math.radians(-9));T=lambda P_:[(EX+(x*c-y*s_)*EZ,EY+(x*s_+y*c)*EZ) for x,y in P_]
    o=T([(-34,52),(-46,26),(-54,-14),(-50,-62),(-22,-100),(20,-110),(58,-92),(78,-50),(76,0),(60,44),(42,78),(18,112),(-14,114),(-32,88)]);m=masc(cr(o,True));H=gonfia(m,20,260,3)
    def su(P_,w,h,k=1.):
        nonlocal H
        s,d,t,z=lin(T(P_),w*EZ*3,16);H[s]+=h*np.exp(-(d/(w*EZ*(.5+.5*punta(t,.16,.2))))**2)*punta(t,.10,.12)
    su([(4,16),(-22,18),(-38,-4),(-42,-50),(-16,-86),(20,-94),(50,-78),(64,-44),(62,0),(48,42),(30,74)],12,31)
    su([(16,64),(32,36),(36,-2),(28,-34),(10,-56)],11,19);su([(34,-14),(14,-28),(-12,-30)],9,13);su([(-34,30),(-30,50)],13,20);su([(2,62),(20,60)],10,14)
    for (x,y),rx,ry,h in(((2,28),24,26,-40),((-6,-58),20,14,-15),((48,-20),7,46,-13)):x,y=T([(x,y)])[0];H+=h*qq(x,y,rx*EZ,ry*EZ)
    x,y=T([(0,92)])[0];H+=16*qq(x,y,26*EZ,20*EZ);H=H+rm_(16,43)*1.1+rm_(3,44)*.35
    v=np.sin(np.hypot((XX-EX)/.72,YY-EY)*.10+rm_(40,45));k=sfoca(m,9);p=fondi(fondi(LE,LS,np.clip(.5+.5*v,0,1)*.5),CA_,np.clip(k*1.6-.35,0,.88));q=T([(2,30)])[0];C=luci(riempi(H,m,3),p,base=.44,forza=.64,cavo=.045,bagno=.46,luc=26,scuro=.10*sm(20,90,XX-EX));b=np.clip(qq(q[0],q[1],20*EZ,22*EZ,1.4)*1.1,0,1)[...,None];C=C*(1-b*.93)+esa('#10060f')*b*.93
    kk=sfoca(m,11);u_=(XX-EX)*c+(YY-EY)*s_;v_=-(XX-EX)*s_+(YY-EY)*c;fr=(1-sm(-44*EZ,-14*EZ,u_))*sm(-62*EZ,-20*EZ,v_)*(1-sm(84*EZ,104*EZ,v_));s=tinta_('#160a14',np.clip(np.pad(kk,((9,0),(8,0)),mode='edge')[:N,:N]*1.1,0,1)*(1-m)*.75)+vivo(contorno_k(m,6,46)*(1-fr*.94))+immagine(orlo(C,m,1-fr),np.clip(sfoca(m,1.2)*1.3-.15,0,1)*(1-fr)+fr*np.clip(sfoca(m,15)*2.3-1.05,0,1))
    for P_,w,a in(([(18,18),(26,-6),(20,-28),(4,-40)],6,.85),([(46,-60),(52,-24),(46,16),(34,46)],6,.85),([(-26,-10),(-28,-46),(-8,-70),(18,-74)],5.5,.8),([(-20,40),(-14,58),(4,74)],6,.8),([(-24,72),(-8,80),(12,78)],4.6,.6)):s+=brush(T(P_),w,.3,.4,INK,a)
    # l'anello: ottone, infilato nel lobo
    x,y=T([(2,112)])[0];r=17;d=np.abs(np.hypot(XX-x,YY-(y+6))-r);t=np.clip(5.2-d,0,1)*np.clip(YY-(y-7),0,1);h=np.sqrt(np.clip(1-(d/5.4)**2,0,1))*6;s+=ombra(t,5,8,4,.6)+contorno(t,5,47)+immagine(luci(riempi(h,t,2),OTT,base=.44,forza=.64,bagno=.8,luc=30),t)+sf(x+1,y-8,6,4,'#1a0a14',.9,0)
    return s
OTT=('#ffe6a0','#b07c30','#2e1618')
# ═══ LA MANOPOLA, IL CAVO, I FUNGHI
def manopola(x,y,r):
    a=np.arctan2(YY-y,XX-x);d=np.hypot(XX-x,YY-y);R_=r*(1+.045*np.cos(a*14));m=np.clip(R_-d+.5,0,1);H=np.where(d<r*.70,20+np.sqrt(np.clip(1.1-(d/(r*.8))**2,0,2))*5,22*np.clip((R_-d)/(r*.32),0,1)**.6*(1+.10*np.cos(a*14)));H=H+rm_(8,51)*.7-5*np.exp(-((d-r*.70)/3)**2);p=fondi(OTT,('#8fb09a','#4a6a5c','#1a2024'),np.clip(rm_(9,52)*.3-.05,0,.6))
    s=''.join(brush([(x+math.cos(q)*(r+15),y+math.sin(q)*(r+15)),(x+math.cos(q)*(r+27+(8 if i==8 else 0)),y+math.sin(q)*(r+27+(8 if i==8 else 0)))],9 if i<8 else 13,.1,.2,'#ffe9bd' if i<8 else '#f0452e',1) for i,q in enumerate(np.linspace(math.radians(140),math.radians(400),9)))
    s+=ombra(m,9,14,8,.75)+contorno(m,7,53)+immagine(luci(riempi(H,m),p,base=.42,forza=.62,cavo=.04,bagno=.75,luc=30),m,1);q=math.radians(-62);return s+brush([(x+math.cos(q)*6,y+math.sin(q)*6),(x+math.cos(q)*(r*.92),y+math.sin(q)*(r*.92))],10,.2,.1)+brush([(x+math.cos(q)*10-2,y+math.sin(q)*10),(x+math.cos(q)*(r*.80)-2,y+math.sin(q)*(r*.80))],3.6,.2,.2,'#fff0c0')
def cavo():   # anelli da lombrico, spinotto d'ottone piantato nel fianco
    P_=[(884,262),(890,170),(938,104),(1010,96),(1066,150),(1082,250),(1056,330),(1000,352),(950,350)];h,t,T,u=tubo_h(P_,lambda t:37+4*math.sin(t*9),.95,16);h=np.where(t>0,h,0)+np.where(t>0,2.6*np.abs(np.sin(T*92))**.6*(1-np.abs(u)**4),0)
    p=fondi(('#f2b4ae','#a4606c','#321426'),('#c884a0','#6c3a5c','#22102a'),np.clip(.5+.5*np.sin(T*92+1.2),0,1)*.7);s=ombra(t,16,22,10,.62,masc(TU))+contorno(t,7,61)+immagine(luci(riempi(h,t,3),p,base=.42,forza=.64,cavo=.04,bagno=.6,luc=30,scuro=.08*sm(1040,1090,XX)),t,1)
    # il punto dove entra nel piano di sopra: il legno gli fa collo
    s+=sf(884,264,34,10,'#0c0514',.85,1)+brush([(858,262),(884,273),(912,262)],8,.3,.3)
    Q=[(968,350),(934,352),(904,356)];h,t,T,u=tubo_h(Q,lambda t:48-6*t,.9);h=np.where(t>0,h,0)-np.where(t>0,4*np.exp(-((np.abs(T-.36))/.03)**2)+4*np.exp(-((np.abs(T-.62))/.03)**2),0);s+='<!--ghiera-->'+ombra(t,8,14,7,.7)+contorno(t,6,62)+immagine(luci(riempi(h,t,3),OTT,base=.42,forza=.64,cavo=.04,bagno=.8,luc=30,scuro=.08),t,1)
    d=np.hypot((XX-893)/.62,YY-357);t=np.clip(33-d,0,1)*np.clip(d-12,0,1);h=np.sqrt(np.clip(1-((d-22)/11)**2,0,1))*9
    g=ombra(np.clip(33-d,0,1),6,8,5,.6)+contorno(np.clip(33-d,0,1),6,63)+immagine(luci(riempi(h,np.clip(33-d,0,1),2),('#e8e2ee','#7a7288','#201826'),base=.42,forza=.64,cavo=.04,bagno=.8,luc=28),np.clip(33-d,0,1))+sf(893,357,8,14,'#0a0410',1,0);return s.replace('<!--ghiera-->',g)
def fungo_(x,y,h,w,pende,seme,dx=0):   # gambo che nasce dal piano, cappello a disco come quello del padrone
    R=random.Random(seme);cx,cy=x+pende,y-h;s='';P_=[(x,y+4),(x+pende*.15,y-h*.35),(x+pende*.7,y-h*.72),(cx,cy+6)];hh,t,T,u=tubo_h(P_,lambda t:w*(.36-.14*min(1,t*1.6)),.9);hh=np.where(t>0,hh,0)+np.where(t>0,np.sin(u*9)*.9,0)
    b=np.clip(1-((XX-x)/(w*.235))**2-((YY-y)/(w*.10))**2,0,1);t=np.maximum(t,np.clip(b*5,0,1));hh=somma(hh,np.where(b>0,b**.6*w*.13,0),w*.06)*(t>.02);giu=sm(y-w*.13,y+w*.07,YY);s+=ombra(np.clip(b*4,0,1),16,8,9,.8)+vivo(contorno_k(t,6,seme)*(1-giu*.75))+immagine(orlo(luci(riempi(hh,t,3),fondi(('#f0dcc4','#a8809a','#38204a'),LE,giu*.95),base=.42,forza=.62,cavo=.04,bagno=.3,luc=24,scuro=.24*sm(.55,1,T)),t,1-giu),np.clip(t-giu*(1-sfoca(t,5))*1.2,0,1))
    rx,ry=w*.5,w*.27;o=[(cx+math.cos(a)*rx*(1+.05*math.sin(a*3+seme)),cy+(math.sin(a)*ry*(.62 if math.sin(a)>0 else 1.42))+(5*math.sin(a*5+seme) if math.sin(a)>0 else 0)) for a in np.linspace(0,6.283,40)[:-1]];m=masc(cr(o,True,4));H=gonfia(m,w*.30,300,3)
    tx,ty=cx-w*.04,cy-ry*.62;d=np.hypot((XX-tx)/1.0,(YY-ty)*2.0);H=H+1.5*np.sin(d*.34+rm_(20,seme)*.6)*sm(8,24,d)*sm(.4,1,sfoca(m,5));e=np.clip(1-d/(w*.115),0,1);p=fondi(VI_,('#8f74cc','#432c78','#160b2c'),np.clip(.5+.5*np.sin(d*.34),0,1)*.6);p=fondi(p,('#ffd0a0','#e08a4a','#6a2c22'),np.clip(e*8,0,1)*.95)
    s+=tinta_('#0c0514',np.pad(sfoca(m,6),((9,0),(4,0)),mode='edge')[:N,:N]*t*.8*(1-m))+contorno(m,7,seme+1)+immagine(luci(riempi(H,m),p,base=.43,forza=.62,cavo=.035,bagno=.55,luc=30,scuro=.08*sm(0,rx,XX-cx)),m,1)
    s+=sf(tx,ty,2.6,1.8,INK,1,0)
    for q in range(3):   # il vinile che cola dall'orlo
        a=math.radians(R.uniform(35,145));gx,gy=cx+math.cos(a)*rx*.93,cy+math.sin(a)*ry*.60;l=R.uniform(9,22)*w/150;s+=brush([(gx,gy-4),(gx+1,gy+l*.6),(gx,gy+l)],9*w/150,.05,.1,'#1a0f2c')+f'<circle cx="{gx:.1f}" cy="{gy+l:.1f}" r="{4.4*w/150:.1f}" fill="#1a0f2c"/><circle cx="{gx-1.2:.1f}" cy="{gy+l-1.4:.1f}" r="{1.4*w/150:.1f}" fill="#c9b2ff"/>'
    return s
def muschio():   # nell'angolo basso il legno ha fatto il verde
    s=''
    for x,y,rx,ry,k in((182,1124,58,20,71),(262,1136,44,13,72),(150,1060,16,44,73)):
        D=np.hypot((XX-x)/rx,(YY-y)/ry)-1+rm_(7,k)*.22;m=np.clip(-D*9+.5,0,1)*masc(giro(TU,40,18));s+=immagine(luci(riempi(np.clip(-D,0,1)**.6*14+rm_(3,k+5)*1.6,m,3),('#c4d86a','#647a34','#1f2a1c'),base=.42,forza=.6,cavo=.05,seme=k),sfoca(m,1))
    return s
def chiodi():
    s=''
    for x,y in((176,340),(752,312),(774,1078),(200,1096)):v=np.clip(11-np.hypot(XX-x,YY-y)+.5,0,1);h=np.sqrt(np.clip(1.05-(np.hypot(XX-x,YY-y)/11)**2,0,2))*8;s+=ombra(v,3,5,3,.7)+contorno(v,4,81)+immagine(luci(np.where(v>0,h,0),('#d8d2e0','#6c6478','#1c1420'),base=.42,forza=.6,bagno=.7,luc=24),v)
    return s
def cassa(ap,look):return mobile()+fungo_(560,238,112,132,18,94)+fungo_(424,246,150,176,-20,91)+fungo_(322,262,82,104,-16,97)+muschio()+chiodi()+occhio(ap,look)+orecchio()+manopola(672,424,43)+cavo()
PZC={'cassa':(0,(6,34)),'cassa-sveglia':(1,(-6,-4))}
def una(n):random.seed(1212);_n[0]=120000;scrivi(n,cassa(*PZC[n]))
if __name__=='__main__':
    from multiprocessing import Pool
    with Pool(2) as p:p.map(una,sys.argv[1:] or list(PZC),1)
