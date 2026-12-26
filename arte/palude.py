# Palude Fluo. Una mano di nuvola strizza la luna come un limone: il succo cola nell'acqua e la fa brillare.
# La palafitta sta in testa a un bestione che dorme con un occhio aperto. 1 = disegno, 2 = luci
import sys
from fumetto import *
W,H=1080,1240;ORI=432;random.seed(31);o=[]
NUV=('#d6d2e6','#8474a8','#3f2f62');LUNA=('#fbffb4','#c8da4c','#5c7a2a');FLUO=('#f4ffa0','#b4dc3c','#4c7a2c')
def cielo():
    s=f'<defs><linearGradient id="ci" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#43306c"/><stop offset=".45" stop-color="#5f4a8c"/><stop offset=".8" stop-color="#8a8aa0"/><stop offset="1" stop-color="#b0c088"/></linearGradient></defs><rect width="{W}" height="{ORI+20}" fill="url(#ci)"/>'
    # aloni attorno alla luna, a pennello: cerchi spezzati
    for i,r in enumerate((122,138,156,178,204,236,272)):
        n=11+i*2;f=random.uniform(0,30)
        for k in range(n):
            if random.random()<.22:continue
            a=f+k*360/n+random.uniform(-5,5);b=a+360/n*random.uniform(.35,.72);s+=brush(cerchio(352,172,r,r*.95,5,a,b),random.uniform(3.6,6)*(1-i*.05),.45,.45,'#2e1f4a',.72-i*.06)+brush(cerchio(351,169,r-4.5,(r-4.5)*.95,5,a+2,b-2),2.2,.45,.45,'#d9e0a0',.62-i*.07)
    for _ in range(46):
        x,y=random.uniform(140,1070),random.uniform(10,330);z=random.uniform(1.4,3.4)
        if math.hypot(x-352,y-172)>150:s+=f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{z:.1f}" fill="#eef4c8" opacity=".85"/>'
    return s
def striscia(x,y,w,h,seme,pal=NUV):   # nuvola sfilacciata
    R=random.Random(seme);n=7;su=[(x+w*i/n,y-h*math.sin(3.14*i/n)**.8*R.uniform(.5,1.1)) for i in range(n+1)];gi=[(x+w*i/n+R.uniform(-9,9),y+h*.35*math.sin(3.14*i/n)*R.uniform(.4,1)) for i in range(n-1,0,-1)];Q=cr(su+gi,True,8)
    s=nero(Q,9,'#241838')+f'<path d="{path(Q)}" fill="{pal[1]}"/>'+clip(Q,''.join(sf(a,b+3,w/n*.7,h*.32,pal[0],.8,0) for a,b in su[1:-1])+hatch([(x+w*.12,y+h*.42),(x+w*.5,y+h*.45),(x+w*.9,y+h*.4)],[(x+w*.14,y-h*.2),(x+w*.5,y-h*.25),(x+w*.88,y-h*.2)],int(w/11),4,.1,'#2c1e48',lo=.3,hi=1))
    for k in range(3):a=su[1+k*2];s+=brush([(a[0]-16,a[1]+h*.5),(a[0]-4,a[1]+h*.2),(a[0]+14,a[1]+h*.24),(a[0]+16,a[1]+h*.5),(a[0]+4,a[1]+h*.52)],5,.2,.7,'#2c1e48')
    return s
MX,MY,MR=352,172,102
def luna():
    # buccia: schiacciata dove le dita premono, gonfia in mezzo
    P=[(MX+math.cos(g/20*6.283)*MR*(1+.018*math.sin(g*2.3)),MY+math.sin(g/20*6.283)*MR*(1+.02*math.cos(g*1.7))) for g in range(20)];Q=cr(P,True,8)
    # colature: escono dalla buccia, non sono appiccicate
    C=[(268,236),(276,262),(284,300),(290,318),(298,306),(300,276),(308,272),(313,312),(318,372),(322,452),(330,452),(336,372),(336,318),(340,284),(348,280),(352,316),(357,348),(365,352),(371,330),(371,288),(378,276),(385,286),(390,302),(397,300),(402,276),(420,248),(400,214),(300,206)];CQ=cr(C,True,8)
    def buio(x,y):return -.10*math.exp(-(((x-318)/30)**2+((y-196)/22)**2))-.05*math.exp(-(((x-392)/30)**2+((y-220)/22)**2))
    s=nero(Q,20)+nero(CQ,17)
    c=f'<path d="{path(CQ)}" fill="{LUNA[1]}"/>'+hatch([(297,276),(299,306),(291,318)],[(286,276),(288,306),(284,314)],7,3.4,0)+hatch([(338,300),(335,360),(330,440)],[(326,300),(327,360),(326,440)],24,3.2,0)+hatch([(371,286),(371,330),(364,350)],[(360,288),(362,330),(360,346)],11,3.4,0)
    for q in([(277,254),(286,292),(290,308)],[(314,280),(321,350),(324,420)],[(354,290),(360,328),(362,342)],[(385,280),(391,294)]):c+=brush(q,5.5,.2,.4,'#fbffc4',.95)
    s+=clip(CQ,c)
    v=volume(Q,LUNA,(MX,MY),(MR*1.04,MR*1.04),64,12,.50,.52,buio)+f'<path d="{path(cr([(270,232),(300,262),(352,276),(404,262),(428,232),(402,300),(290,300)],True,6))}" fill="{LUNA[1]}" opacity=".9"/>'
    # crateri: due orbite, un naso mancato, buchi di tarlo
    def crat(x,y,a,b,g=0,sc='#2e3a1c'):
        q=[(x+math.cos(k/9*6.283)*a*random.uniform(.86,1.12),y+math.sin(k/9*6.283)*b*random.uniform(.86,1.12)) for k in range(9)];z=shape([(x+(u-x)*1.28-2,y+(w-y)*1.28-3) for u,w in q],'#eefaa0','opacity=".8"')+shape(q,'#6f8a2e',f'stroke="{INK}" stroke-width="6"')
        return z+clip(cr(q,True),sf(x-a*.2,y-b*.3,a*.9,b*.8,sc,.95,0)+hatch([(x-a,y-b*.2),(x,y-b),(x+a,y-b*.2)],[(x-a*.6,y+b*.7),(x,y+b*.5),(x+a*.6,y+b*.7)],max(5,int(a/2.6)),3.6,.1,lo=.4,hi=.95)+brush([(x-a*.6,y+b*.72),(x,y+b*.84),(x+a*.66,y+b*.5)],4,.3,.4,'#e6f58a',.9))
    v+=crat(306,158,25,20)+crat(296,218,12,8)+crat(338,216,9,12)+crat(276,186,7,6)+crat(334,100,11,8)+crat(286,122,7,5)+crat(370,238,13,8)+crat(322,246,7,5)+crat(366,176,15,13)
    for q in([(262,206),(284,204),(300,214)],[(308,182),(318,204),(312,232)],[(344,186),(350,214),(342,246)],[(300,96),(312,116),(302,132)],[(256,150),(272,152),(280,164)],[(382,206),(396,230),(392,250)]):v+=brush(q,5,.05,.8)+brush([(x-3,y-2) for x,y in q],2.4,.1,.8,'#f6ffb0',.8)
    v+=hatch(cerchio(MX,MY,MR,None,18,20,100),cerchio(MX,MY,MR*.72,None,18,24,96),30,6,.08,lo=.35,hi=1)+hatch(cerchio(MX,MY,MR,None,8,150,215),cerchio(MX,MY,MR*.84,None,8,150,215),15,4.5,-.06,lo=.3,hi=1)
    s+=clip(Q,v)
    # gocce in caduta
    for x,y,r in((291,352,6),(363,390,7),(394,334,5)):q=cr([(x,y-r*2.6),(x+r*.8,y-r*.4),(x+r*.7,y+r*.7),(x,y+r),(x-r*.7,y+r*.7),(x-r*.8,y-r*.4)],True,6);s+=nero(q,9)+f'<path d="{path(q)}" fill="{LUNA[1]}"/><circle cx="{x-r*.25:.1f}" cy="{y}" r="{r*.3:.1f}" fill="#fdffd8"/>'
    return s
def mano_nuvola():   # fumo che si e' fatto carne: nocche, tendini, unghie. Il polso si perde nella nuvola
    U=lambda t:tra(NUV,('#eef4b4','#a3a56c','#474a4c'),(t-.35)*1.5)   # vicino alla luna prende il suo colore
    P0=[(520,122),(590,100),(680,74),(780,58),(920,42),(1120,10)];W0=(96,82,70,84,122,196);T=Tubo(P0,W0,nodi=.04,seme=3);R=random.Random(5);sb=[];s=''
    for k in(0,1):
        for i in range(11):
            t=.36+.64*i/10+R.uniform(-.02,.02);x,y=T.p(t,k);r=(9+34*(t-.2))*R.uniform(.75,1.2);sb.append((x+R.uniform(-8,8),y+(r*.3 if k==0 else -r*.4),r))
    s+=''.join(nero(cerchio(x,y,r,r*.84),14) for x,y,r in sb)
    s+=''.join(clip(cerchio(x,y,r,r*.84),volume(cerchio(x,y,r,r*.84),NUV,(x,y),(r,r*.84),20,4,.44)+hatch(cerchio(x,y,r,r*.84,8,10,110),cerchio(x,y,r*.6,r*.5,8,10,110),int(r/2.6),4,.1)) for x,y,r in sb)
    D=[([(536,162),(516,204),(482,246),(438,268),(398,270)],(44,34,38,27,30,20,13)),([(520,166),(484,184),(442,196),(402,206)],(36,28,33,24,27,18,11)),([(512,142),(466,148),(416,154),(366,162)],(38,30,35,25,29,19,11)),([(510,114),(460,108),(408,112),(360,128)],(38,30,35,25,29,19,11)),([(520,90),(476,70),(428,66),(384,84)],(34,27,31,22,26,17,10))]
    DO=cr([(604,66),(556,62),(514,72),(494,96),(490,128),(500,160),(526,180),(562,172),(596,146),(612,124)],True,9)
    s+=nero(T.giro(),15)+mano(D,DO,U,15,24,('#3c2f4e','#e2d8ee'),vol=(80,70))
    # il braccio riparte dal dorso senza stacco: stesso colore, i tendini continuano
    c=T.pelle(NUV,80,9)+T.tratti(64,6,.2,.75,k=.45)
    for k,a,b in((.24,.02,.36),(.42,.0,.44),(.60,.03,.40),(.34,.40,.80),(.56,.46,.96),(.75,.36,.72),(.20,.55,.92),(.82,.62,.98)):c+=riga(T.r(k,a,b,12,.04),7,.3,.6,'#f4f0fa')
    i=nuovo();s+=f'<linearGradient id="g{i}" gradientUnits="userSpaceOnUse" x1="556" y1="110" x2="606" y2="96"><stop offset="0" stop-color="#000"/><stop offset="1" stop-color="#fff"/></linearGradient><mask id="m{i}"><rect x="0" y="-60" width="1140" height="400" fill="url(#g{i})"/></mask><g mask="url(#m{i})">{clip(T.giro(),c)}</g>'
    for x,y,r in((790,54,15),(905,64,21),(1012,28,25),(866,26,13)):s+=brush([(x+math.cos(a*.5)*r*(1-a/15),y+math.sin(a*.5)*r*.8*(1-a/15)) for a in range(14)],6.5,.1,.5)+brush([(x-3+math.cos(a*.5)*r*(1-a/15),y-3+math.sin(a*.5)*r*.8*(1-a/15)) for a in range(12)],2.6,.2,.6,'#f4f0fa',.8)
    # sbuffi che si staccano dal polso
    for x,y,r in((628,132,11),(652,116,7),(640,58,9)):s+=nero(cerchio(x,y,r,r*.8),11)+clip(cerchio(x,y,r,r*.8),volume(cerchio(x,y,r,r*.8),NUV,(x,y),(r,r*.8),16,3,.46))
    return s
def mano_albero(x,base,h,sc,seme,f,rami=5):   # alberi morti, piantati come mani di sepolti. f = nebbia
    R=random.Random(seme);n=tuple(mix(c,'#a9b793',f) for c in('#8c86ac','#544a78','#2c2246'));c=mix('#170f22','#8c9a86',f*.8);w=11*sc*(1-f*.4);inc=R.uniform(-22,22)*sc;px,py=x+inc,base-h*.52;s=''
    D=[]
    for i in range(rami):
        a=math.radians(158-136*i/(rami-1)+R.uniform(-7,7));L=h*.56*(.80+.32*math.sin(math.pi*(i+.6)/rami))*R.uniform(.9,1.1);q=[(px+(i-(rami-1)/2)*7*sc,py+8*sc)];b=a
        for k in range(3):b+=(math.radians(90)-b)*.22+R.uniform(-.24,.24);q.append((q[-1][0]+math.cos(b)*L/3,q[-1][1]-math.sin(b)*L/3))
        D.append((q,(17*sc,11*sc,12*sc,7*sc,7*sc,1)))
        z=q[2];b2=b+R.choice((-1,1))*.8;D.append(([z,(z[0]+math.cos(b2)*L*.14,z[1]-math.sin(b2)*L*.14),(z[0]+math.cos(b2+.3)*L*.26,z[1]-math.sin(b2+.3)*L*.26)],(7*sc,5*sc,1)))
    TT=[(Tubo(q,W_,8,.10,seme),q,W_) for q,W_ in D];T=Tubo([(x-inc*.2,base+6),(x,base-h*.18),(px,py),(px+2*sc,py-20*sc)],(46*sc,22*sc,42*sc,8*sc),12,.05,seme)
    s+=nero(T.giro(),w,c)+''.join(nero(t.giro(),w*.62,c) for t,_,_ in TT)+clip(T.giro(),T.pelle(n,24,6)+''.join(brush(T.r(k,.02,.86,9,.05),4*sc,.1,.6,c) for k in(.3,.5,.7))+T.tratti(22,4.4*sc,c=c,t1=.85))
    for t,q,W_ in TT:
        s+=clip(t.giro(),t.pelle(n,16,4)+t.tratti(9,3*sc,c=c))
        if len(W_)>3:
            for k in(1,2):X,Y=q[k];s+=brush([(X-6*sc,Y+1),(X,Y-3*sc),(X+6*sc,Y+1)],3.4*sc,.2,.2,c)
    for k in(-1,1,-.4):s+=brush([(x+k*10*sc,base-14*sc),(x+k*26*sc,base-2*sc),(x+k*46*sc,base+5*sc)],13*sc,.1,.8,c)
    return s
def acqua():
    s=f'<defs><linearGradient id="aq" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#8f9c86"/><stop offset=".05" stop-color="#7d6c9c"/><stop offset=".25" stop-color="#6a479c"/><stop offset="1" stop-color="#4f3282"/></linearGradient></defs><rect y="{ORI}" width="{W}" height="{H-ORI}" fill="url(#aq)"/>'
    y=ORI+5
    while y<H+10:
        k=(y-ORI)/(H-ORI);n=int(9-4*k)
        for _ in range(n):
            x=random.uniform(-60,W);l=(40+190*k)*random.uniform(.5,1.4);b=random.uniform(-3,3)*(1+2*k);q=[(x,y),(x+l*.3,y+b),(x+l*.7,y-b),(x+l,y+random.uniform(-2,2))];s+=brush(q,2.6+6.5*k*random.uniform(.6,1.1),.4,.5,op=.85)
            if random.random()<.6:s+=brush([(a+l*.06,c+4+4*k) for a,c in q[:3]],1.8+3.4*k,.4,.6,'#a688d0',.75)
        y+=8+24*k
    for _ in range(26):
        x,y=random.uniform(-40,W),random.uniform(ORI+40,H);k=(y-ORI)/(H-ORI);l=(90+230*k)*random.uniform(.6,1.2);h=(5+17*k)*random.uniform(.6,1.1);c=random.choice(('#3b2468','#3b2468','#7c5ab0'));s+=f'<path d="{path(cr([(x,y),(x+l*.3,y-h*.6),(x+l*.7,y-h*.3),(x+l,y+h*.1),(x+l*.66,y+h*.5),(x+l*.28,y+h*.4)],True,6))}" fill="{c}" opacity=".55" filter="url(#b0)"/>'
    return s
# il succo della luna: scende dal punto in cui tocca l'acqua e serpeggia fino a noi
VENA=[(326,452,15,3),(336,470,30,6),(312,494,32,8),(340,522,42,10),(388,552,38,11),(384,590,34,13),(330,632,40,15),(290,686,46,18),(300,742,52,20),(372,796,62,24),(460,842,66,27),(520,890,50,30),(500,944,42,34),(452,1000,46,38),(470,1066,56,42),(540,1140,60,46),(560,1260,64,50)]
def pozza(x,y,rx,ry,seme):   # chiazza d'olio: braccia e vuoti
    R=random.Random(seme);n=15;Q=cr([(x+math.cos(g/n*6.283)*rx*R.uniform(.62,1.18),y+math.sin(g/n*6.283)*ry*R.uniform(.66,1.15)) for g in range(n)],True,7);s=nero(Q,12)+f'<path d="{path(Q)}" fill="{FLUO[1]}"/>'
    c=sf(x-rx*.2,y-ry*.2,rx*.5,ry*.4,FLUO[0],.75,1)
    for _ in range(int(rx/7)):a,b=x+R.uniform(-.8,.6)*rx,y+R.uniform(-.7,.7)*ry;l=rx*R.uniform(.2,.5);c+=brush([(a,b),(a+l*.5,b+R.uniform(-3,3)),(a+l,b)],3+ry*.10,.35,.45,R.choice(('#f8ffb0','#6f9c30','#6f9c30',INK)),.85)
    c+=hatch([q for q in Q[4:52]],[(x+(q[0]-x)*.84,y+(q[1]-y)*.55) for q in Q[4:52]],int(rx/4),4.4,0,lo=.4,hi=1);s+=clip(Q,c)
    for _ in range(1 if rx>60 else 0):   # buchi: si rivede l'acqua
        a,b=x+R.uniform(-.45,.45)*rx,y+R.uniform(-.3,.3)*ry;r=rx*R.uniform(.12,.2);h=cr([(a+math.cos(g/8*6.283)*r*R.uniform(.7,1.3),b+math.sin(g/8*6.283)*r*.34*R.uniform(.7,1.3)) for g in range(8)],True,6);s+=nero(h,9)+f'<path d="{path(h)}" fill="#553690"/>'+clip(h,brush([(a-r,b),(a,b+2),(a+r,b-1)],3,.3,.3,'#a688d0',.8))
    return s
def vena():
    A,B=[],[];R=random.Random(9)
    for i,(x,y,w,h) in enumerate(VENA):A.append((x-w*R.uniform(.8,1.1),y+R.uniform(-2,2)));B.append((x+w*R.uniform(.8,1.1),y+h*.3))
    A,B=cr(A,False,10),cr(B,False,10)
    def lingue(L,sg):
        E=[(R.uniform(0,1),R.uniform(.03,.06),R.choice((1,1,-.7))*R.uniform(12,46)) for _ in range(20)]
        return [(x+sg*sum(a*math.exp(-((i/len(L)-c)/z)**2) for c,z,a in E)*(.35+1.1*i/len(L)),y+3*math.sin(i*.9)*(i/len(L))) for i,(x,y) in enumerate(L)]
    A=lingue(A,-1);B=lingue(B,1);Q=A+B[::-1];s=nero(Q,12)+f'<path d="{path(Q)}" fill="{FLUO[1]}"/>'
    c='';N=len(A)
    for i in range(0,N-4,2):   # scie dentro il succo
        k=i/N;m,n=A[i],B[min(N-1,i+3)]
        for _ in range(2):u=random.uniform(.06,.6);v=min(.95,u+random.uniform(.2,.4));a=(m[0]+(n[0]-m[0])*u,m[1]+(n[1]-m[1])*u+random.uniform(-4,4)*(1+k));b=(m[0]+(n[0]-m[0])*v,m[1]+(n[1]-m[1])*v+random.uniform(-3,3));z=((a[0]+b[0])/2,(a[1]+b[1])/2+random.uniform(-5,5)*(1+k));c+=brush([a,z,b],2.6+6*k,.3,.4,random.choice(('#f8ffb0','#f8ffb0','#6f9c30',INK)),.85)
    c+=hatch(B[::-1],[(x-18-34*(1-i/N),y+2) for i,(x,y) in enumerate(B[::-1])],110,5,.0,lo=.3,hi=1)
    s+=clip(Q,c)
    for x,y,r in((330,492,4),(362,540,6),(334,634,7),(288,706,10),(308,714,6),(440,836,11),(464,846,7),(512,908,10),(262,1118,12),(290,1126,7)):s+=f'<ellipse cx="{x}" cy="{y}" rx="{r+3.5}" ry="{r+2.5}" fill="{INK}"/>'+clip(cerchio(x,y,r,r*.94),f'<circle cx="{x}" cy="{y}" r="{r+1}" fill="#a4cc3a"/>'+sf(x+r*.3,y+r*.4,r*.7,r*.5,'#4c7a2c',.9,0)+f'<circle cx="{x-r*.35:.1f}" cy="{y-r*.35:.1f}" r="{r*.32:.1f}" fill="#fdffe0"/>')
    s=pozza(286,1122,150,34,13)+pozza(760,1172,110,26,18)+pozza(624,990,50,11,5)+pozza(206,836,52,12,6)+pozza(424,652,30,6,7)+s
    for r,w in((22,4),(38,4),(58,4.4),(82,4.4)):   # dove la goccia arriva
        for a,b in((8,84),(100,172),(200,250),(290,345)):s+=brush(cerchio(326,455,r,r*.20,10,a,b),w,.3,.4,INK,.9)+brush(cerchio(326,457,r-3,(r-3)*.20,8,a+6,b-6),2.2,.3,.4,'#f4ffa0',.95)
    return s
BE=('#d4e47e','#6c9440','#243a2c')
PEL=500   # il pelo dell'acqua attorno al bestione
arco=lambda x:9*math.sqrt(max(0,1-((x-714)/262)**2))
def riflessi():   # la sua ombra nell'acqua, e quello che ci brilla dentro
    R=random.Random(6);s='';A=[(452,506),(470,540),(520,566),(560,590),(610,596),(650,582),(690,640),(700,690),(780,690),(792,640),(806,584),(850,592),(890,570),(930,544),(972,506)];s+=f'<path d="{path(cr(A,True,6))}" fill="#231a44" opacity=".85" filter="url(#b0)"/>'
    for _ in range(46):
        y=R.uniform(512,690);w=250-(y-506)*1.15 if y<590 else 62;x=714+R.uniform(-1,1)*w;l=R.uniform(30,90);s+=brush([(x-l/2,y),(x,y+R.uniform(-2,2)),(x+l/2,y)],R.uniform(3,6.5),.4,.4,R.choice(('#6a479c','#553690',INK,INK)),.9)
    for _ in range(26):y=R.uniform(604,700);x=R.choice((716,752,780))+R.uniform(-10,10);l=R.uniform(12,30);s+=brush([(x-l/2,y),(x,y+1.5),(x+l/2,y)],R.uniform(3,5.5),.35,.35,R.choice(('#ffac3c','#ffd77a','#d8762c')),.95)
    for _ in range(12):y=R.uniform(536,572);x=588+R.uniform(-16,16);l=R.uniform(14,34);s+=brush([(x-l/2,y),(x,y+1.5),(x+l/2,y)],R.uniform(2.6,4.6),.35,.35,R.choice(('#ffac3c','#d8762c')),.9)
    return s
def dente(x,y,l,w,st):
    P=[(x-w/2,y),(x-w*.44+st*.3,y+l*.5),(x+st,y+l),(x+w*.40+st*.4,y+l*.5),(x+w/2,y)];return nero(P,8)+f'<path d="{path(P)}" fill="#dccf9c"/>'+f'<path d="{path([(x+w*.05,y),(x+st*.6+w*.1,y+l*.55),(x+st,y+l),(x+w*.40+st*.4,y+l*.5),(x+w/2,y)])}" fill="#8d7650" opacity=".85"/>'+brush([(x-w*.22,y+l*.1),(x-w*.14+st*.4,y+l*.5),(x+st*.8,y+l*.82)],w*.2,.1,.6,'#fffae0')+brush([(x-w*.55,y-1),(x,y+w*.36),(x+w*.55,y-1)],5.5,.2,.2,'#4a1c30')
def bestia():
    P=[(458,540),(462,494),(472,456),(490,424),(514,396),(526,366),(544,336),(574,318),(608,318),(636,334),(654,354),(690,348),(742,348),(780,354),(800,334),(828,320),(862,322),(888,340),(904,370),(916,398),(940,424),(960,456),(970,494),(974,540)];Q=cr(P,False,8)
    def col(x,y):return tra(BE,('#a59c94','#64506e','#261c34'),(y-420)/90)
    s=nero(Q,19)+clip(Q,volume(Q,col,(714,480),(270,176),84,14,.38,.62)+sf(592,350,46,22,'#d9e29c',.6,1)+sf(846,352,40,20,'#b8c680',.5,1)+sf(570,420,50,20,'#cfd894',.45,1)+sf(640,470,30,60,'#2a2440',.45,1)+sf(800,470,30,60,'#2a2440',.5,1))
    c=''
    # fronte aggrottata, pieghe del muso
    for q,w in(([(646,372),(676,392),(700,416),(706,436)],10),([(790,372),(758,392),(734,416),(728,436)],10),([(676,374),(700,392),(716,410),(732,392),(756,374)],7),([(690,362),(716,382),(744,362)],6),([(640,400),(660,422),(668,444)],7),([(796,400),(776,422),(768,444)],7),([(484,446),(520,428),(566,430),(620,444)],9),([(948,446),(910,428),(864,430),(812,444)],9),([(526,404),(560,414),(606,412)],7),([(902,404),(868,414),(826,412)],7)):c+=riga(q,w,.3,.45,'#dfe8a8',-3,5)
    # verruche spaccate e buchi, a gruppi
    R=random.Random(15)
    for gx,gy,n in((506,420,7),(560,438,6),(926,424,7),(872,440,6),(640,430,3),(796,432,3),(716,360,4)):
        for _ in range(n):
            x,y=gx+R.gauss(0,17),gy+R.gauss(0,8);r=R.uniform(3,7.5);q=cr([(x+math.cos(g/6*6.283)*r*R.uniform(.7,1.3),y+math.sin(g/6*6.283)*r*.8*R.uniform(.7,1.2)) for g in range(6)],True,5);c+=nero(q,5)+f'<path d="{path(q)}" fill="#8a9c5e"/>'+sf(x-r*.3,y-r*.3,r*.5,r*.35,'#e9f0b4',.95,0)+f'<ellipse cx="{x+r*.15:.1f}" cy="{y+r*.1:.1f}" rx="{r*.28:.1f}" ry="{r*.2:.1f}" fill="{INK}"/>'
    # cicatrice cucita
    c+=riga([(840,392),(872,412),(902,446)],7,.2,.3,'#e8b6a8',-3,4)+''.join(brush([(x-7,y+7),(x+8,y-6)],4.6,.1,.1) for x,y in((850,398),(864,407),(878,419),(890,432)))
    # narici
    for x,f in((688,1),(746,-1)):c+=shape([(x-17*f,452),(x-10*f,436),(x+8*f,434),(x+13*f,446),(x+2*f,456)],'#0c0a10')+brush([(x-26*f,460),(x-15*f,430),(x+10*f,426),(x+20*f,442)],8,.3,.4)+brush([(x-22*f,446),(x-11*f,427),(x+7*f,422)],3.4,.3,.4,'#dfe8a8',.8)
    # la bocca: larga quanto la testa, i denti pescano nell'acqua
    LB=[(474,474),(516,458),(576,464),(636,450),(686,466),(716,458),(746,466),(798,450),(856,464),(914,456),(960,474)];LQ=cr(LB,False,9);c+=f'<path d="{path(LQ+[(990,560),(440,560)])}" fill="#120810"/>'+brush([(x,y+9) for x,y in LB],17,.05,.05,'#5e1f38')+brush([(x,y+4) for x,y in LB],5,.05,.05,'#c06a78',.8)
    x=490;i=0
    while x<950:w=R.uniform(12,27);t=(x-474)/486;y=at(LQ,t)[1]+8;l=R.choice((16,22,34,60,60));c+=dente(x,y,l,w if l>20 else w*.8,R.uniform(-9,9));x+=w*R.uniform(.9,1.2)+(R.uniform(10,20) if R.random()<.28 else 0)
    c+=brush(LB,15,.05,.05)+brush([(x,y-10) for x,y in LB[1:-1]],5,.2,.2,'#dfe8a8',.75)
    for x,l in((560,34),(676,40),(818,30),(900,38)):y=at(LQ,(x-474)/486)[1];l=l*.62;c+=brush([(x,y),(x+2,y+l*.5),(x,y+l)],11,.02,.5,mn=.5)+f'<circle cx="{x}" cy="{y+l}" r="6.5" fill="{INK}"/>'+brush([(x-.5,y),(x+1.5,y+l*.5),(x-.5,y+l)],5,.02,.5,'#b4dc3c',mn=.5)+f'<circle cx="{x}" cy="{y+l}" r="4" fill="#cdea5a"/>'   # bava fluo
    for x,h,st in((548,74,-10),(886,70,12),(640,44,6),(792,40,-6)):   # zanne di sotto: escono dall'acqua e scavalcano il labbro
        P_=[(x-13,520),(x-11+st*.3,520-h*.5),(x+st,520-h),(x+9+st*.5,520-h*.45),(x+13,520)];Z=cr(P_,False,6);c+=nero(Z,10)+clip(Z,f'<path d="{path(Z)}" fill="#d6c792"/>'+hatch([(x+13,520),(x+st+2,520-h)],[(x,520),(x+st-4,524-h)],12,4,.05,'#6a5238',lo=.4,hi=1)+brush([(x-7,518),(x-6+st*.3,520-h*.5),(x+st-1,526-h)],5,.1,.5,'#fffae0'))
    c+=hatch([(976,430),(966,470),(976,500)],[(896,430),(886,470),(886,500)],20,8,.06,lo=.3,hi=.9,t1=.5)+hatch([(912,388),(944,426),(964,462)],[(872,404),(896,436),(908,462)],18,7,.06,lo=.3,hi=1)+hatch([(530,452),(620,462),(716,462),(810,462),(900,452)],[(536,440),(620,448),(716,450),(810,448),(894,440)],50,4.6,.03,lo=.3,hi=1)
    s+=clip(Q,c)
    # occhi: uno spalancato a meta', l'altro finge di dormire
    def orbita(cx,cy,a,b,ap,f):
        E=cerchio(cx,cy,a,b);z=nero(cerchio(cx,cy+2,a+9,b+9),8)+clip(cerchio(cx,cy+2,a+9,b+9),volume(cerchio(cx,cy+2,a+10,b+10),('#cdd890','#6f864c','#2a382c'),(cx,cy),(a+12,b+12),34,6,.44))
        if ap>.3:
            i='';
            for k in range(7,0,-1):t=k/7;i+=f'<ellipse cx="{cx-a*.2*(1-t):.1f}" cy="{cy-b*.2*(1-t):.1f}" rx="{a*t:.1f}" ry="{b*t:.1f}" fill="{mix("#fff6c0","#b86a2c",t**1.6)}"/>'
            for k in range(34):g=k/34*6.283;i+=brush([(cx+math.cos(g)*a*.98,cy+math.sin(g)*b*.98),(cx+math.cos(g)*a*random.uniform(.45,.62),cy+math.sin(g)*b*random.uniform(.45,.62))],4.2,.05,.9,('#8a2a1c',INK,'#ffd25a')[k%3],.85)
            i+=nero(cr([(cx-a*.62,cy+2),(cx-a*.2,cy-b*.20),(cx+a*.25,cy-b*.18),(cx+a*.62,cy+3),(cx+a*.22,cy+b*.24),(cx-a*.2,cy+b*.24)],True,6),3)+f'<ellipse cx="{cx-a*.42:.1f}" cy="{cy-b*.10:.1f}" rx="6.5" ry="5" fill="#fffde8"/><circle cx="{cx+a*.38:.1f}" cy="{cy+b*.34:.1f}" r="2.8" fill="#fffde8"/>'
            z+=nero(E,8)+clip(E,i)
            L=[(cx-a*1.12,cy-b*.02),(cx-a*.5,cy-b*.40),(cx+a*.1,cy-b*.46),(cx+a*.62,cy-b*.34),(cx+a*1.12,cy+b*.06)]
        else:L=[(cx-a*1.12,cy+b*.10),(cx-a*.5,cy+b*.40),(cx,cy+b*.48),(cx+a*.5,cy+b*.40),(cx+a*1.12,cy+b*.10)];z+=nero(E,8)+clip(E,f'<rect x="{cx-a-5}" y="{cy-b}" width="{2*a+10}" height="{2*b}" fill="#ffcf4a"/>'+brush([(cx-a,cy+b*.5),(cx,cy+b*.8),(cx+a,cy+b*.5)],7,.2,.2))
        V=cr(L)+[(cx+a*1.3,cy-b*1.35),(cx-a*1.3,cy-b*1.35)];G=cerchio(cx,cy,a+7,b+7);y=f'<path d="{path(V)}" fill="#6f864c"/>'+sf(cx-a*.3,cy-b*.75,a*.6,b*.24,'#e3ecaa',.9,0)
        for k in(1,2,3):y+=riga([(x_*(1-k*.05)+cx*k*.05,y_-b*.17*k-k) for x_,y_ in L],8-k*1.4,.2,.3,'#e3ecaa',-1,-4)
        y+=hatch(L,[(x_,y_-b*.36) for x_,y_ in L],24,4.4,.05,lo=.3,hi=1)
        z+=clip(G,y)+brush(L,12,.1,.1)
        for k in(1,2,3):z+=riga([(cx-a*(1-.05*k),cy+b*(.72+.20*k)),(cx-a*.1,cy+b*(1.06+.20*k)),(cx+a*(.9-.05*k),cy+b*(.66+.20*k))],8-k*1.5,.3,.4,'#dfe8a8',0,5)
        return z
    s+=orbita(588,364,40,30,1,1)+orbita(846,366,38,28,0,-1)
    # zolla di muschio in testa: ci affondano i pali
    R=random.Random(4);M=cr([(636,360),(648,346),(676,340),(716,337),(758,340),(792,346),(808,360),(796,368),(772,364),(752,374),(728,366),(704,376),(684,366),(660,372)],True,7);s+=nero(M,12)+clip(M,volume(M,('#a9c24e','#58752f','#26361f'),(720,356),(88,20),44,6,.42))
    for f in range(3):
        for x in range(646-f*3,804+f*3,9):x+=R.uniform(-3,3);y=346+f*8+4*((x-722)/80)**2+R.uniform(-3,3);h=R.uniform(7,14);s+=brush([(x,y+h*.5),(x+R.uniform(-2,2),y),(x+R.uniform(-6,6),y-h)],6.5,.1,.8)+brush([(x-1,y+h*.4),(x-1,y),(x-1+R.uniform(-5,5),y-h*.75)],3.4,.1,.8,('#5c7a34','#7f9c3a','#b9d058')[f])
    s=immerso(s,PEL,3,arco=arco)
    # l'acqua gli gira attorno
    for r in range(4):
        for a,b in((4,40),(48,84),(92,128),(138,176)):q=[(714+math.cos(math.radians(t))*(262+r*26),PEL-2+math.sin(math.radians(t))*(11+r*7)+r*2) for t in range(a-r*2,b+r*2,4)];s+=brush(q,9-r*1.7,.35,.45)+brush([(x,y+5) for x,y in q[1:-1]],3.6,.35,.45,'#d0c8ee',.9)
    return s
def casa():
    s='';LE=('#b08a78','#6c4c4c','#2a1a2a')
    # pali piantati in testa, storti, con le assi incrociate
    for x0,x1,y1 in((650,642,352),(684,688,352),(724,722,350),(764,770,352),(800,806,354)):s+=tubo([(x0,274),((x0+x1)/2+2,314),(x1,y1)],(11,9.5,11),LE,9,int(x0),9,3)
    for a,b in(((654,284),(684,344)),((768,284),(728,342)),((770,340),(798,286))):s+=tubo([a,((a[0]+b[0])/2,(a[1]+b[1])/2-1),b],(6,5,6),LE,8,3,8,2.6)
    # impalcato
    P=[(622,270),(700,266),(780,268),(842,264),(844,277),(780,281),(700,279),(622,283)];Q=cr(P[:4])+cr(P[4:]);s+=nero(Q,11)+clip(Q,f'<path d="{path(Q)}" fill="#7c5a54"/>'+brush([(622,271),(700,268),(842,267)],5,.1,.1,'#c9a48a')+hatch([(622,283),(842,278)],[(622,272),(842,267)],34,3.6,0,lo=.4,hi=1))
    # corpo: assi verticali sbilenche
    B=[(662,176),(796,170),(806,268),(670,270)];s+=nero(B,13)+clip(B,f'<path d="{path(B)}" fill="#6c4c4c"/>'+''.join((lambda k:f'<path d="{path([(662+134*k,166),(662+134*(k+.105),166),(671+135*(k+.105),272),(671+135*k,272)])}" fill="{random.choice(("#7d5a54","#6a4a4a","#8a665c","#5c4044"))}"/>'+brush([(662+134*k,168),(666+134*k,220),(671+135*k,272)],4.4,.05,.05)+brush([(668+134*k,random.uniform(180,200)),(671+134*k,random.uniform(224,262))],2.4,.2,.6))(i/9.4) for i in range(10))+hatch([(800,172),(808,268)],[(756,176),(764,268)],26,5,.03,lo=.3,hi=1)+'<rect x="655" y="166" width="150" height="18" fill="#140a18" opacity=".6"/>')
    # finestre: occhi storti. Dentro qualcuno guarda fuori
    def fin(P,om):
        z=nero(P,12)+clip(P,f'<path d="{path(P)}" fill="#ff9c34"/>'+sf(sum(p[0] for p in P)/4,sum(p[1] for p in P)/4+6,16,13,'#ffe28a',.95,0)+(shape([(P[3][0]+8,P[3][1]+4),(P[3][0]+9,P[0][1]+18),(P[3][0]+13,P[0][1]+10),(P[3][0]+19,P[0][1]+10),(P[3][0]+22,P[0][1]+18),(P[3][0]+25,P[3][1]+4)],INK)+shape([(P[3][0]+3,P[0][1]+13),(P[3][0]+16,P[0][1]+4),(P[3][0]+29,P[0][1]+13),(P[3][0]+16,P[0][1]+15)],INK) if om else ''));m=lambda a,b:((a[0]+b[0])/2,(a[1]+b[1])/2)
        return z+(brush([m(P[0],P[1]),m(P[3],P[2])],4.6,.02,.02)+brush([m(P[0],P[3]),m(P[1],P[2])],4.6,.02,.02) if not om else '')
    s+=fin([(676,202),(706,196),(708,230),(680,232)],1)+fin([(764,196),(792,200),(794,230),(768,228)],0)
    D=[(722,204),(750,203),(754,269),(725,270)];s+=nero(D,12)+clip(D,f'<path d="{path(D)}" fill="#ffb648"/><path d="{path([(722,204),(743,206),(745,270),(724,270)])}" fill="#4c3440"/>'+brush([(743,204),(746,270)],4.6,.02,.02)+hatch([(724,206),(726,268)],[(742,206),(744,268)],10,3.4,0,lo=.4,hi=1))
    # tetto di lamiere arrugginite
    T=[(640,184),(650,170),(676,150),(704,124),(730,116),(764,122),(796,146),(822,172),(826,186),(790,178),(730,176),(680,180)];TQ=cr(T,True,7);s+=nero(TQ,14)+clip(TQ,f'<path d="{path(TQ)}" fill="#8f6a62"/>'+sf(690,150,34,18,'#d9b49a',.7,0)+sf(784,160,34,18,'#b4552c',.8,0)+sf(700,168,20,8,'#b4552c',.7,0)+''.join(brush([(728+k*3.4,114),(730+k*8.4,146),(732+k*12.4,188)],5,.05,.05)+brush([(724+k*3.4,116),(725.5+k*8.4,146),(727+k*12.4,184)],2.4,.1,.1,'#e8c4a4',.7 if k<1 else .35) for k in range(-7,8))+brush([(652,166),(730,150),(814,166)],5,.05,.05)+hatch([(826,184),(764,122)],[(790,182),(748,130)],16,5,.04,lo=.3,hi=1))
    # comignolo e fumo
    s+=tubo([(782,150),(784,126),(779,104)],(15,14,15),('#b8b0b8','#6a6070','#2a2232'),10,2,9,3)+nero([(766,104),(794,101),(792,95),(768,98)],7)+brush([(770,101),(790,98)],4,.1,.1,'#a89cb0')
    # portico, lampada, filo dei panni
    s+=tubo([(632,268),(630,230),(634,206)],(8,7,8),LE,8,5,8,2.6)+brush([(634,208),(646,214),(664,204)],4,.02,.02)
    for x,l,c in((642,18,'#c9b8a0'),(653,15,'#a83a4a')):s+=shape([(x-4,212),(x+4,212),(x+4,212+l*.6),(x+9,212+l*.86),(x+6,212+l),(x-3,212+l*.8)],c,f'stroke="{INK}" stroke-width="5" stroke-linejoin="round"')
    s+=tubo([(834,264),(838,232),(832,206)],(8,7,8),LE,8,6,8,2.6)+brush([(834,210),(824,203),(818,210)],6,.05,.1)+shape([(812,214),(824,214),(826,230),(810,230)],'#ffc04a',f'stroke="{INK}" stroke-width="6" stroke-linejoin="round"')
    return s
def scala_barca():
    s=''
    B=cr([(462,520),(470,534),(500,545),(556,547),(604,541),(626,522),(600,530),(550,534),(500,530)],True,7);s+=nero(B,12)+clip(B,f'<path d="{path(B)}" fill="#7c5a54"/>'+brush([(466,526),(510,538),(560,540),(620,528)],5,.1,.1,'#c9a48a')+hatch([(480,544),(556,550),(610,540)],[(480,530),(556,536),(610,528)],22,4,0))
    s+=brush([(612,524),(622,510),(640,500),(652,486)],7,.02,.02)+brush([(612,524),(622,510),(640,500),(652,486)],3.2,.02,.02,'#d9c08a')
    s+=brush([(474,522),(520,526),(566,528),(616,522)],9,.2,.2)+brush([(456,556),(520,562),(590,560),(640,548)],6,.4,.4)+brush([(470,566),(540,572),(606,568)],4,.4,.4,'#c9c2e6',.8)
    return s
def occhi_acqua(x,y,s,c='#f2ffa0'):   # qualcosa guarda, appena sotto
    r=''
    for f in(-1,1):X=x+f*15*s;Q=cr([(X-13*s,y+5*s),(X-8*s,y-6*s),(X,y-10*s),(X+8*s,y-6*s),(X+13*s,y+5*s)],True,6);r+=nero(Q,8*s)+f'<path d="{path(Q)}" fill="#3f5a3c"/><ellipse cx="{X}" cy="{y-1*s}" rx="{7*s}" ry="{5*s}" fill="{INK}"/><ellipse cx="{X}" cy="{y-1*s}" rx="{5.2*s}" ry="{3.6*s}" fill="{c}"/><ellipse cx="{X}" cy="{y-1*s}" rx="{1.5*s}" ry="{3.6*s}" fill="{INK}"/>'+brush([(X-9*s,y-5*s),(X,y-7.5*s),(X+9*s,y-4*s)],4*s,.2,.2)
    for k in(1,1.7,2.4):r+=brush([(x-30*s*k,y+4*s),(x-14*s*k,y+(4+5*k)*s),(x+14*s*k,y+(4+5*k)*s),(x+30*s*k,y+4*s)],(5-k)*s*1.2,.35,.35)+brush([(x-20*s*k,y+(5+4*k)*s),(x,y+(8+5*k)*s),(x+20*s*k,y+(5+4*k)*s)],2*s,.35,.35,'#c9c2e6',.8)
    return r
def lenticchie(x,y,rx,ry,n,seme):
    R=random.Random(seme);L=[]
    for _ in range(n):a=R.uniform(0,6.283);d=math.sqrt(R.random());L.append((y+math.sin(a)*d*ry,x+math.cos(a)*d*rx,R.uniform(.7,1.25)))
    L.sort();z=ry/9;s=''.join(f'<ellipse cx="{X:.1f}" cy="{Y+1.6:.1f}" rx="{(6.4*q+2.6)*z**.5:.1f}" ry="{(3.0*q+2.4)*z**.5:.1f}" fill="{INK}"/>' for Y,X,q in L)
    return s+''.join(f'<ellipse cx="{X:.1f}" cy="{Y:.1f}" rx="{6.4*q*z**.5:.1f}" ry="{3.0*q*z**.5:.1f}" fill="{R.choice(("#7ca03c","#a4cc4a","#c4e05c","#5f8034"))}"/>' for Y,X,q in L)
CO=('#cbbccc','#806c8a','#362644')
def albero():
    s=''
    # sponda
    G=cr([(-30,560),(40,556),(110,574),(150,604),(186,650),(160,680),(60,688),(-30,684)],True,8);s+=nero(G,16)+clip(G,volume(G,('#8ca04a','#4c6234','#1f2c26'),(50,620),(130,60),40,8,.40))
    # rami: dita anche loro
    def ramo(P,W_,seme,tr=30,w=14):
        T=Tubo(P,W_,12,.07,seme);r=nero(T.giro(),w)+clip(T.giro(),T.pelle(CO,60,7)+''.join(riga(T.r(k,a,b,12,.09),5.5,.1,.5,'#cfc4d6',-2,-3) for k,a,b in((.25,0,.5),(.5,.1,.8),(.72,.0,.62),(.36,.5,.95)))+T.tratti(tr,5,.2,.8));return r
    s+=ramo([(74,300),(130,318),(176,296),(214,312),(246,350)],(48,30,24,17,5),2,26)+ramo([(170,300),(206,280),(232,284),(256,272)],(16,12,9,3),3,12,11)+ramo([(196,304),(228,322),(244,318),(268,334)],(13,10,8,3),4,12,11)
    s+=ramo([(60,60),(150,34),(260,44),(380,20),(500,30),(600,8)],(84,52,40,30,20,7),5,60)+ramo([(250,42),(280,70),(268,104)],(20,13,3),6,12,11)+ramo([(420,24),(452,48),(446,72)],(14,9,3),7,9,10)+ramo([(130,38),(170,70),(214,72),(238,96)],(30,19,13,4),8,20,12)
    # tronco
    T=Tubo([(30,640),(40,560),(38,420),(52,280),(40,140),(56,40),(40,-60)],(214,168,146,154,142,170,240),12,.03,1);s+=nero(T.giro(),20)
    c=T.pelle(CO,90,12,.42)
    for k in range(13):
        k=(k+.5)/13
        for a in(0,.24,.5,.74):
            a+=random.uniform(-.04,.08);b=a+random.uniform(.10,.36);q=T.r(k,max(0,a),b,12,random.uniform(.008,.034));c+=riga(q,random.uniform(6,10),.2,.5,'#cfc4d6',-4,-2,.36,.7)
    c+=T.tratti(120,8,.2,.7,k=.62)
    s+=clip(T.giro(),c)
    R=random.Random(12)
    for f in range(4):
        for x in range(-10,166,9):y=612+f*15+(x/150)**2*16+R.uniform(-4,4);s+=brush([(x,y+10),(x+R.uniform(-3,3),y),(x+R.uniform(-9,9),y-R.uniform(10,20))],7,.1,.8)+brush([(x-1,y+9),(x-1+R.uniform(-2,2),y),(x+R.uniform(-7,7),y-R.uniform(8,15))],3.8,.1,.8,('#5c7a34','#7f9c3a','#94b24a','#a9c24e')[f])
    # la faccia: due nodi chiusi e una bocca di corteccia. In bocca abita qualcuno
    for x,y,a in((26,226,-8),(92,220,10)):
        for k,w in((0,11),(1,7),(2,5)):s+=riga([(x-25-k*2,y-4-k*9),(x-8,y+9-k*13),(x+10,y+8-k*13),(x+25+k*2,y-6-k*8)],w,.25,.25,'#cfc4d6',0,-4)
        s+=riga([(x-20,y+12),(x,y+22),(x+21,y+10)],7,.3,.3,'#cfc4d6',0,5)+brush([(x+4,y+10),(x+6,y+34),(x+3,y+58)],8,.1,.1)+f'<ellipse cx="{x+3}" cy="{y+62}" rx="6" ry="9" fill="{INK}"/>'+brush([(x+3,y+14),(x+5,y+34),(x+2,y+56)],3.4,.1,.1,'#d08a2c')+f'<ellipse cx="{x+2}" cy="{y+61}" rx="3.2" ry="5.6" fill="#e8a83a"/>'
    s+=riga([(56,234),(50,268),(58,292),(70,290)],9,.3,.3,'#cfc4d6',-5,0)
    BO=cr([(38,322),(62,308),(86,322),(98,360),(94,408),(76,440),(52,436),(34,404),(28,360)],True,8)
    for k,w in((1.34,8),(1.18,9)):s+=brush([(63+(x-63)*k,374+(y-374)*k*.98) for x,y in BO[::6]],w,closed=True,c=INK)+brush([(63+(x-63)*k-4,372+(y-374)*k*.98) for x,y in BO[30:66:6]],3.4,.3,.3,'#cfc4d6',.7)
    m=f'<path d="{path(BO)}" fill="#0b0710"/>'+sf(64,384,20,34,'#3a1626',.9,0)
    for x,y,f in((42,318,1),(56,308,1),(72,310,1),(86,322,1),(44,424,-1),(58,440,-1),(74,440,-1),(88,420,-1)):l=random.uniform(24,36);d=[(x-7,y-4*f),(x+random.uniform(-3,3),y+l*f),(x+7,y-4*f)];m+=nero(d,7)+f'<path d="{path(d)}" fill="#8d7a86"/>'+brush([(x-3,y),(x-1,y+l*.7*f)],3,.1,.7,'#d9cfdc')
    for x in(54,75):m+=f'<ellipse cx="{x}" cy="374" rx="7" ry="6" fill="#d8f25a"/><ellipse cx="{x}" cy="374" rx="2" ry="5" fill="{INK}"/>'+brush([(x-9,370),(x,366),(x+9,371)],5,.2,.2)
    s+=clip(BO,m)+brush(BO[::5],12,closed=True)
    for a in((146,58,96,56,1),(204,58,150,46,2),(246,48,70,40,3),(338,34,52,54,4),(520,28,66,44,6),(112,72,70,40,8),(150,312,84,40,9),(222,318,60,30,10)):s+=ciocca(*a)
    return s
def campanella():   # acchiappasogni d'ossa in alto a destra
    s='';x0=1006
    T=Tubo([(1110,150),(1040,140),(980,162),(930,150)],(40,24,16,5),12,.08,3);s+=nero(T.giro(),13)+clip(T.giro(),T.pelle(CO,40,6)+riga(T.r(.4,0,.9,10,.08),5,.1,.5,'#cfc4d6')+T.tratti(24,5))
    for x,y0,y1 in((984,164,196),(1010,154,186),(1040,146,190),(958,160,182)):s+=brush([(x,y0),(x+1,(y0+y1)/2),(x,y1)],4.4,.02,.02)
    s+=osso((984,200),(980,252),15,14)+osso((1040,194),(1045,238),14,13)+osso((958,186),(955,220),11,10)
    # teschietto: vecchio, con la mascella legata
    Q=cr([(1010,184),(1028,190),(1034,208),(1028,222),(1024,236),(1010,242),(997,236),(993,222),(987,208),(993,190)],True,7);s+=nero(Q,11)+clip(Q,volume(Q,OSSO,(1010,212),(27,31),26,6,.46)+shape([(995,206),(1003,202),(1007,212),(1001,218),(994,215)],INK)+shape([(1014,212),(1019,202),(1027,206),(1027,215),(1020,218)],INK)+shape([(1008,220),(1011,215),(1014,220),(1011,224)],INK)+brush([(996,230),(1010,233),(1025,230)],3.6,.1,.1)+''.join(brush([(k,226),(k,237)],2.8,.1,.1) for k in(1000,1005,1010,1015,1020))+hatch([(1034,200),(1030,226)],[(1020,200),(1022,226)],9,3,.05))
    s+=brush([(1010,244),(1011,262),(1008,280)],4,.02,.02)+osso((1008,284),(1011,314),11,10)
    return s
def funghi():   # dita di morto: esistono davvero, spuntano dal legno marcio
    s='';G=cr([(930,574),(960,548),(1010,536),(1110,530),(1110,640),(1030,636),(970,622),(936,602)],True,8);s+=nero(G,16)+clip(G,volume(G,('#8ca04a','#4c6234','#1f2c26'),(1040,590),(120,58),40,8,.40))
    CA=('#a8f0dc','#3f9c94','#23405c');GA=('#f0ecd8','#a8a49a','#4c4658')
    def cap(x,y,h,r,inc,seme):   # il cappello si scioglie e gocciola
        Rr=random.Random(seme);t=tubo([(x,y),(x+inc*.4,y-h*.5),(x+inc,y-h*.9)],(r*.44,r*.28,r*.34),GA,12,int(x),18,4);X,Y=x+inc,y-h;n=9;bo=[];
        for i in range(n):
            k=i/(n-1)*2-1;bo+=[(X-k*r*1.0,Y+r*(.30+.14*(1-k*k))+Rr.uniform(6,24)*(1.2-abs(k)*.4)),(X-(k+1/(n-1))*r*1.0,Y+r*(.16+.16*(1-k*k)))]
        Q=cr([(X-r*1.02,Y+r*.10),(X-r*.80,Y-r*.62),(X-r*.42,Y-r*1.18),(X+r*.06,Y-r*1.42),(X+r*.50,Y-r*1.10),(X+r*.84,Y-r*.56),(X+r*1.02,Y+r*.12)]+bo[1:-1],True,7)
        c=volume(Q,lambda a,b:tra(CA,('#7a6ab0','#2e2050','#120a20'),(b-Y-r*.0)/(r*.42)),(X,Y-r*.3),(r*1.05,r*1.2),44,9,.46)
        for k in(-.72,-.42,-.12,.18,.48,.76):c+=riga([(X+k*r*.35,Y-r*1.25),(X+k*r*.82,Y-r*.5),(X+k*r*1.0,Y+r*.42)],5.5,.4,.2,'#d4fff0',-2,-2)
        for _ in range(9):a,b=X+Rr.uniform(-.6,.6)*r,Y-Rr.uniform(.1,1.0)*r;c+=brush([(a-r*.12,b),(a,b-r*.10),(a+r*.11,b+r*.02)],4.4,.2,.3)+brush([(a-r*.10,b-3),(a,b-r*.10-4),(a+r*.09,b-2)],2.8,.2,.3,'#e4fff4',.9)
        c+=hatch([(X+r*1.0,Y+r*.2),(X+r*.8,Y-r*.6),(X+r*.4,Y-r*1.2)],[(X+r*.55,Y+r*.15),(X+r*.42,Y-r*.5),(X+r*.12,Y-r*.95)],22,4.6,.08,lo=.3,hi=1)
        g='';
        for k in(-.5,.35):a,b=X+k*r,Y+r*.42+Rr.uniform(26,46);g+=nero(cr([(a,b-9),(a+4,b),(a,b+5),(a-4,b)],True,5),5)
        return t+nero(Q,13)+clip(Q,c)+g
    s+=cap(1056,560,176,42,-8,1)+cap(1008,570,100,30,-16,2)
    R=random.Random(2)
    for x,y,h,w,i in((952,584,40,15,-9),(972,578,64,18,-6),(994,584,80,20,-2),(1016,590,62,19,6),(1036,596,46,17,11),(984,598,34,15,-8),(1062,600,58,18,8)):
        def un(T):
            q=''.join(brush([T.p(t,.1),T.p(t+.02,.5),T.p(t,.9)],4,.2,.3) for t in(.34,.40,.66,.71));a=[T.p(.99,.2),T.p(.84,.16),T.p(.80,.5),T.p(.84,.84),T.p(.99,.8)];return q+shape(a,'#3a2c40',f'stroke="{INK}" stroke-width="3.6"')+brush([T.p(.96,.34),T.p(.86,.34)],3,.2,.4,'#b9aac4')
        s+=tubo([(x,y),(x+i*.3,y-h*.5),(x+i,y-h)],(w*1.1,w*.86,w*.70),('#e4e6cc','#93a08e','#3c4456'),11,int(x),12,3.6,extra=un)
    for f in range(3):
        for x in range(940+f*6,1090,11):y=586+f*18+R.uniform(-4,4);s+=brush([(x,y+10),(x+R.uniform(-3,3),y),(x+R.uniform(-8,8),y-R.uniform(8,16))],7,.1,.8)+brush([(x-1,y+9),(x-1,y),(x+R.uniform(-6,6),y-R.uniform(6,12))],3.6,.1,.8,('#5c7a34','#7f9c3a','#a9c24e')[f])
    return s
def canne(x0,y0,n,sp,seme,f):
    R=random.Random(seme);s=''
    for i in range(n):
        x=x0+sp*i+R.uniform(-5,5);h=R.uniform(90,150);d=R.uniform(4,40)*f;y=y0+R.uniform(-10,12);s+=brush([(x,y),(x+d*.3,y-h*.5),(x+d,y-h)],15,.05,.9)+brush([(x-1,y),(x-1+d*.3,y-h*.5),(x-1+d,y-h*.97)],8,.05,.9,R.choice(('#5c7a34','#7f9c3a','#486430')))+brush([(x-3,y-8),(x-3+d*.28,y-h*.45)],2.6,.1,.7,'#c9dc7a',.8)
    for i in range(2):
        x=x0+sp*(n*.3+i*n*.36);h=158+i*26;X,Y=x+12*f,y0-h;s+=brush([(x,y0),(x+4*f,y0-h*.5),(X,Y)],9,.02,.2)+brush([(x-1,y0),(x-1+4*f,y0-h*.5),(X-1,Y)],4,.02,.2,'#94a45a')+tubo([(X-1*f,Y+58),(X,Y+30),(X+2*f,Y+4)],(17,19,15),('#c98a5a','#7a442c','#2e1620'),11,i,14,3.6)
    for k in(1,1.6):s+=brush([(x0-20*k,y0+4),(x0+sp*n*.5,y0+4+9*k),(x0+sp*n+20*k,y0+4)],6,.35,.35)
    return s
def annegato(x,y,s0):   # una mano sola, che ci ripensa
    PE=('#e4eebc','#8aa886','#2c4244');q=lambda a,b:(x+a*s0,y+b*s0)
    D=[([(-13,-74),(-34,-106),(-40,-136),(-30,-158)],(16,12,15,10,12,8,5)),([(-5,-82),(-14,-126),(-12,-162),(2,-184)],(16,12,15,10,12,8,5)),([(6,-84),(12,-130),(20,-162),(38,-176)],(16,12,15,10,12,8,5)),([(15,-78),(32,-112),(46,-134),(62,-138)],(15,11,14,9,11,7,5)),([(12,-50),(38,-58),(58,-78),(62,-100)],(20,14,17,12,8,5))]
    DO=cr([q(-20,-62),q(-18,-84),q(-2,-92),q(16,-87),q(21,-66),q(17,-40),q(-14,-38)],True,7);s=mano([([q(*p) for p in P],tuple(w*s0 for w in W_)) for P,W_ in D],DO,PE,13,13*s0,polso=Tubo([q(8,18),q(3,-20),q(1,-60)],(38*s0,30*s0,36*s0)),tr=10)
    s=immerso(s,y+3,2.5)
    for k in(1,1.7,2.5):s+=brush([q(-34*k,-1),q(-14*k,4+5*k),q(18*k,4+5*k),q(38*k,-1)],(8-k*1.5),.35,.35)+brush([q(-26*k,2+k),q(0,8+6*k),q(28*k,2+k)],3,.35,.35,'#d0c8ee',.9)
    return s
if __name__=='__main__':
    if sys.argv[1]=='1':
        o.append(cielo()+striscia(150,330,260,26,1)+striscia(520,196,130,20,6)+striscia(850,250,210,24,2)+striscia(890,340,170,18,3)+striscia(430,300,110,16,4))
        for a in((150,440,150,.62,1,.62),(250,438,120,.5,2,.70),(420,438,136,.56,3,.68),(496,438,96,.42,4,.74),(928,438,150,.62,5,.62),(1008,438,190,.74,6,.5)):o.append(mano_albero(*a))
        o.append(f'<rect y="372" width="{W}" height="70" fill="#b4c48e" opacity=".35" filter="url(#b2)"/>')
        for a in((196,444,196,.86,11,.30),(450,444,170,.76,12,.36),(990,444,236,.95,13,.26)):o.append(mano_albero(*a))
        o.append(acqua()+vena()+luna()+mano_nuvola()+riflessi()+bestia()+casa()+'<g transform="translate(-14 26)">'+scala_barca()+'</g>')
        o.append(lenticchie(196,548,64,9,70,1)+lenticchie(830,560,90,10,90,2)+lenticchie(150,760,90,15,90,3)+lenticchie(800,800,130,17,130,4)+lenticchie(880,1040,150,20,130,5)+lenticchie(150,980,130,20,120,6)+lenticchie(660,664,70,11,60,7))
        o.append(occhi_acqua(236,590,.8)+occhi_acqua(700,934,1.1)+occhi_acqua(128,866,1.35,'#ffb04a')+annegato(868,1022,.90))
        o.append(funghi()+albero()+campanella()+canne(-10,1078,6,12,3,1)+canne(1016,1078,6,13,4,-1))
        salva('palude_base.svg',W,H,''.join(o))
    else:   # le luci: il buio lascia stare quello che brilla, e il chiarore non schiarisce mai la china
        import numpy as np;from PIL import Image;from finitura import rumore,sfoca,lum
        im=np.asarray(Image.open('fin/palude_base.png').convert('RGB'),np.float32)/255;h,w=im.shape[:2];Z=w/W;Y,X=np.mgrid[0:h,0:w].astype(np.float32)/Z;esa=lambda c:np.array([int(c[i:i+2],16) for i in(1,3,5)],np.float32)/255
        G=lambda x,y,a,b:np.exp(-(((X-x)/a)**2+((Y-y)/b)**2));SM=lambda a,b,x:(lambda k:k*k*(3-2*k))(np.clip((x-a)/(b-a),0,1));L=lum(im)
        yy=np.array([0,250,430,520,800,1240]);T=np.stack([np.interp(Y,yy,[esa(c)[k] for c in('#7a68ac','#8c80b4','#a8a4bc','#9486b8','#8a74bc','#6a549c')]) for k in range(3)],-1)
        verde=np.clip((im[...,1]-im[...,2])*2.6,0,1)*SM(.36,.62,L)   # il succo e la luna si tengono la loro luce
        salva_=np.clip(np.maximum(verde*np.clip(G(340,200,150,150)*2+G(328,380,60,150)*2+sum(G(x,y,b*2.2,max(18,c*2)) for x,y,b,c in VENA)+G(286,1122,190,46)+G(760,1172,160,40),0,1),np.clip(G(588,372,42,28)*1.3+G(735,218,76,26)*1.3+G(735,640,46,60)*.9+G(1056,390,50,66)*.8+G(1008,470,36,50)*.7+G(64,374,24,12)*1.4+(G(700,933,30,10)+G(128,865,36,12)+G(236,589,22,8))*1.2,0,1)+.42*np.clip((im[...,1]-np.maximum(im[...,2],im[...,0]*.92))*4,0,1)),0,1)[...,None]
        o_=im*(T*(1-salva_)+salva_*1.02);n=rumore((h,w),60*Z/1.5,3);o_*=(1-.10*np.clip(n,-1,2)*(1-salva_[...,0]))[...,None]
        su=(.10+.90*SM(.09,.34,L))[...,None]   # sulla china quasi niente
        def luce(o_,c,m):return o_+(1-o_)*esa(c)*np.clip(m,0,1)[...,None]*su
        neb=rumore((h//4+1,w//4+1),26,8);neb=np.asarray(Image.fromarray(neb).resize((w,h),Image.BICUBIC));fascia=np.exp(-((Y-436)/46)**2);o_=o_+(1-o_)*esa('#b9cf8c')*np.clip(fascia*(.30+.16*neb),0,.7)[...,None]*(.45+.55*su)
        o_=luce(o_,'#b4d83a',.40*G(345,185,210,190)+.20*G(345,190,130,120));o_=luce(o_,'#9be03a',.38*G(330,470,150,46)+sum(.16*G(x,y,b*2+44,c+34) for x,y,b,c in VENA[3:])+.24*G(286,1122,220,70)+.22*G(760,1172,190,60))
        o_=luce(o_,'#a8dc3a',.26*G(545,420,90,80)+.12*G(640,430,120,60));o_=luce(o_,'#ff8a2a',.46*G(735,226,110,56)+.16*G(735,640,60,80)+.12*G(720,350,120,40));o_=luce(o_,'#ffa030',.34*G(588,372,66,40));o_=luce(o_,'#3ad0b4',.34*G(1048,400,90,100)+.16*G(1000,230,70,80));o_=luce(o_,'#c8f040',.20*G(64,376,42,30));o_=luce(o_,'#cfe88a',.34*G(118,250,34,210)+.12*G(60,260,70,220))
        o_=np.clip(o_,0,1);l=lum(o_)[...,None];o_=l+(o_-l)*1.22;v=np.hypot((X-W*.44)/(W*.92),(Y-H*.40)/(H*.90));o_*=(1-.62*SM(.42,1.0,v))[...,None];o_+=.012*np.random.default_rng(4).standard_normal((h,w)).astype(np.float32)[...,None]
        Image.fromarray((np.clip(o_,0,1)*255).round().astype('uint8')).save('fin/palude.png')
