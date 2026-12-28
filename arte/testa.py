# L'interno della casa lunare. Da fuori ha una faccia arrabbiata: dentro si e' nella sua testa. Questa e' la stanza vuota: pareti imbottite come una cella, costole di ferro, lamiera dietro la faccia, pavimento con la polvere entrata.
# python3 testa.py -> strati/testa_base.svg (1080x1920, da disegnare una volta e mezza piu' grande). Tutto pende verso destra: da fuori pende a sinistra
import re,numpy as np,rilievo as RI,multiprocessing
from concurrent.futures import ProcessPoolExecutor
RI.N=1920;RI.YY,RI.XX=np.mgrid[0:1920,0:1920].astype(np.float32)
from luna_pezzi import *
G_=math.radians(3.6)
def T(x,y):x-=540;y-=900;return (540+x*math.cos(G_)-y*math.sin(G_),900+x*math.sin(G_)+y*math.cos(G_))
TT=lambda P:[T(*p) for p in P]
# otto spigoli della parete in fondo (la faccia vista da dietro) e gli stessi otto vicino a noi
FO=[(292,196),(806,196),(934,392),(962,1000),(890,1296),(210,1296),(138,1000),(166,392)]
VI=[(110,-190),(980,-190),(1240,150),(1290,1270),(1150,1700),(-60,1700),(-210,1270),(-160,150)]
FO,VI=TT(FO),TT(VI)
RUGG=('#b48a78','#6a4a4a','#241628')   # ruggine spenta: l'arancio vivo resta al fuoco
IMB=('#efe4d2','#a4929a','#3a2b45');IMB2=('#d8d0a8','#8a7a6a','#2e2434');PAR=('#c2c2d2','#74728e','#221f38');PAV=('#a9a4b4','#5c5670','#1c182e')
def omo(q,w,h):   # quadrilatero -> coordinate del pannello steso
    A=[];b=[]
    for (x,y),(u,v) in zip(q,((0,0),(w,0),(w,h),(0,h))):A+=[[x,y,1,0,0,0,-u*x,-u*y],[0,0,0,x,y,1,-v*x,-v*y]];b+=[u,v]
    k=np.linalg.solve(np.array(A,float),np.array(b,float));d=k[6]*XX+k[7]*YY+1;d=np.where(np.abs(d)<1e-3,1e-3,d);M=np.linalg.inv(np.array([[k[0],k[1],k[2]],[k[3],k[4],k[5]],[k[6],k[7],1]]))
    def giu(u,v):q=M@np.array([u,v,1.]);return (q[0]/q[2],q[1]/q[2])
    return ((k[0]*XX+k[1]*YY+k[2])/d).astype(np.float32),((k[3]*XX+k[4]*YY+k[5])/d).astype(np.float32),giu
Q=random.Random(7);s=''
def cella(a_):   # imbottitura a rombi, coi bottoni: tirata, macchiata, vecchia
    quad,w,h,passo,seme,buio=a_;pal=IMB;s='';Q=random.Random(seme);random.seed(seme)
    u,v,giu=omo(quad,w,h);m=masc(quad);u2=u+rm_(60,seme)*.05*passo;v2=v+rm_(60,seme+1)*.05*passo;a,b=(u2+v2)/passo,(u2-v2)/passo;gy,gx=np.gradient(a);L=np.clip(1/np.maximum(np.hypot(gx,gy),1e-4),4,400);sa,sb=np.abs(np.sin(np.pi*a)),np.abs(np.sin(np.pi*b))
    H=np.clip(sa*sb,0,1)**.40*L*.30+rm_(20,seme+2)*1.6+rm_(5,seme+3)*.8;fr=np.abs(np.mod(a,1)-.5)*2;fb=np.abs(np.mod(b,1)-.5)*2;H+=np.cos((np.arctan2(fb-1,fr-1))*22+rm_(9,seme+4)*.8)*np.exp(-(np.hypot(1-fr,1-fb)/.42)**2)*L*.020   # pieghe che partono dai bottoni
    k=np.clip(rm_(70,seme+5)*.42+rm_(22,seme+6)*.20+.14,0,1)+.5*np.exp(-(np.minimum(sa,sb)/.12)**2);p=fondi(pal,IMB2,k);p=fondi(p,('#b89aa0','#5a3a4c','#1e1020'),np.clip(rm_(90,seme+7)*.5-.30,0,1))
    C=luci(H,p,base=.33-buio,forza=.62,cavo=.026,seme=seme+8,grana=.012);s+=immagine(C,m);z=''
    n0,n1=int(-h/passo)-1,int((w+h)/passo)+2;f=lambda A,B:giu((A+B)*passo/2,(A-B)*passo/2);sc=lambda p:max(.34,min(1.5,math.sqrt(math.dist(giu(*p),giu(p[0]+.1,p[1]))*math.dist(giu(*p),giu(p[0],p[1]+.1)))*10/100))
    for i in range(n0,n1+int(h/passo)+1):
        for j in range(n0,n1+int(h/passo)+1):
            U,V=(i+j)*passo/2,(i-j)*passo/2
            if not(-passo<U<w+passo and -passo<V<h+passo):continue
            x,y=f(i,j)
            if not(-60<x<1140 and -60<y<1960):continue
            t=sc((min(max(U,0),w),min(max(V,0),h)))
            for d in((1,0),(0,1)):   # cucitura fino al bottone vicino, a china spezzata: entra e esce dalla piega
                e=f(i+d[0],j+d[1]);c=((x+e[0])/2,(y+e[1])/2+3*t);z+=brush([(x,y),((x+c[0])/2,(y+c[1])/2+1.5*t),c],5.6*t,.05,.75,INK,.92)+brush([e,((e[0]+c[0])/2,(e[1]+c[1])/2+1.5*t),c],5.6*t,.05,Q.uniform(.6,.9),INK,.92)
            for q in range(7):   # tensione attorno al bottone
                g=Q.uniform(0,6.283);r0,r1=8*t,Q.uniform(17,34)*t;z+=brush([(x+math.cos(g)*r0,y+math.sin(g)*r0*.9),(x+math.cos(g+.05)*(r0+r1)/2,y+math.sin(g+.05)*(r0+r1)/2),(x+math.cos(g+.12)*r1,y+math.sin(g+.12)*r1)],2.7*t,.05,.9,INK,.85)
            if Q.random()<.88:r=7.2*t;z+=f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r+3*t:.1f}" fill="{INK}"/><circle cx="{x-.8*t:.1f}" cy="{y-1.2*t:.1f}" r="{r*.72:.1f}" fill="#8f7a86"/><circle cx="{x-2.2*t:.1f}" cy="{y-2.8*t:.1f}" r="{r*.26:.1f}" fill="#f4ead8"/>'
            else:z+=f'<ellipse cx="{x:.1f}" cy="{y:.1f}" rx="{6*t:.1f}" ry="{5*t:.1f}" fill="{INK}"/>'+brush([(x,y),(x+5*t,y+14*t),(x+1*t,y+28*t),(x+7*t,y+36*t)],2.4*t,.05,.5,INK)   # bottone perso: resta il filo
            for q in range(5):   # ombra a tratti nel basso a destra del rombo
                A,B=f(i+.10+.13*q,j-.06),f(i+.16+.12*q,j-.06-.20*Q.uniform(.6,1.3));z+=brush([A,((A[0]+B[0])/2,(A[1]+B[1])/2+1),B],2.6*t,.04,.9,INK,.8)
    return re.sub(r'(id="|url\(#)(c\d+)',lambda m:f'{m[1]}k{seme}{m[2]}',s+clip(quad,z))   # ogni processo numera per conto suo: i ritagli non si devono confondere
def piana(quad,pal,seme,base=.36,rug=.2,H0=0,forza=.6,**k):
    global s
    m=masc(quad);H=rm_(44,seme)*7+rm_(18,seme+1)*2.0+rm_(6,seme+2)*.55+H0;p=fondi(pal,RUGG,np.clip(rm_(50,seme+3)*.45+rm_(12,seme+4)*.12+rug,0,1));s+=immagine(luci(H,p,base=base,forza=forza,cavo=.02,seme=seme+5,grana=.012,**k),m)
def stanza():
    global s
    s=f'<rect width="1080" height="1920" fill="#0c0714"/>'
    # la faccia, da dietro: lamiera a lastre
    x0=(XX-540)*math.cos(G_)+(YY-900)*math.sin(G_)+540;y0=-(XX-540)*math.sin(G_)+(YY-900)*math.cos(G_)+900
    col=[(0,0,'')];H0=np.zeros((N,N),np.float32);R=random.Random(3);LA=[(100,300,0),(300,560,1),(560,820,2),(820,1000,3)];righe=((180,372,0),(372,700,1),(700,1010,2),(1010,1310,3))
    for a,b,i in LA:
        for c,d,j in righe:g=(x0>a)&(x0<=b)&(y0>c)&(y0<=d);H0+=g*(R.uniform(-3,3)+(x0-a)*R.uniform(-.03,.03)+(y0-c)*R.uniform(-.03,.03)+7*np.sqrt(np.clip(np.sin(np.clip((x0-a)/(b-a),0,1)*np.pi)*np.sin(np.clip((y0-c)/(d-c),0,1)*np.pi),0,1)))
    piana(FO,PAR,20,.34,.16,H0,bagno=.18,luc=14)
    z=''
    for x,a,b in((300,196,1296),(560,196,420),(560,640,1296),(820,196,1296)):P=[T(x+3*math.sin(t*5+x),a+(b-a)*t) for t in np.linspace(0,1,9)];z+=brush(P,8,.03,.03,INK,.95)+brush([(p+5,q+1) for p,q in P],2.6,.1,.3,'#d8d6e6',.55)
    for y,a,b in((372,140,940),(700,140,330),(700,790,960),(1010,130,520),(1010,820,970)):P=[T(a+(b-a)*t,y+3*math.sin(t*6+y)) for t in np.linspace(0,1,9)];z+=brush(P,8,.03,.03,INK,.95)+brush([(p+1,q+5) for p,q in P],2.6,.1,.3,'#d8d6e6',.55)
    for x in(286,314,574,806,834):
        for y in range(214,1290,62):
            if 420<y<640 and 560<x<800:continue
            X,Y=T(x,y+R.uniform(-3,3));z+=f'<circle cx="{X:.1f}" cy="{Y:.1f}" r="7.2" fill="{INK}"/><circle cx="{X-1:.1f}" cy="{Y-1.4:.1f}" r="3.9" fill="#b9b5c8"/>'+(brush([(X,Y+4),(X+1.5,Y+16),(X,Y+R.uniform(26,58))],5.4,.05,.9,'#7a3a24',.75) if R.random()<.45 else '')
    for _ in range(90):   # graffi e ammaccature
        x,y=R.uniform(170,930),R.uniform(220,1270);g=R.uniform(-.9,.9);l=R.uniform(10,46);z+=brush([T(x,y),T(x+math.cos(g)*l*.5,y+math.sin(g)*l*.5+2),T(x+math.cos(g)*l,y+math.sin(g)*l)],R.uniform(1.8,3.4),.1,.8,INK,.7)
    s+=clip(FO,z)
    # soffitto, spigoli, pareti, sottoscocca
    q=lambda i:[FO[i],FO[(i+1)%8],VI[(i+1)%8],VI[i]]
    qs=lambda i:[VI[i],VI[(i+1)%8],FO[(i+1)%8],FO[i]]
    with ProcessPoolExecutor(4,mp_context=multiprocessing.get_context('fork')) as ex:s+=''.join(ex.map(cella,[(qs(0),7,3.2,1.16,100,.10),(qs(1),4.,3.6,1.16,120,.06),(qs(7),4.,3.6,1.16,140,.02),([VI[7],FO[7],FO[6],VI[6]],3.6,7.,1.16,160,0),([FO[2],VI[2],VI[3],FO[3]],3.6,7.,1.16,180,.05)]))
    for a,b,k in((6,5,0),(4,3,1)):   # sottoscocca di ferro
        piana([FO[a],FO[b],VI[b],VI[a]] if k==0 else [FO[b],FO[a],VI[a],VI[b]],PAV,200+k*9,.30,.30)
    # pavimento: lastre di ferro in fuga, coperte di polvere
    Fl=[FO[5],FO[4],VI[4],VI[5]];u,v,giu=omo(Fl,8,3.6);a=np.abs(np.mod(u,1)-.5)*2;b=np.abs(np.mod(v+(np.floor(u)%2)*.55,1.8)-.9)/.9;H=-sm(.93,.99,a)*9-sm(.955,.99,b)*7
    dune=np.clip(rm_(46,230)*.6+.25+1.5*np.exp(-((u-6.0)/1.5)**2-((v-.1)/.9)**2),0,1.5);H=H*(1-np.clip(dune,0,1)*.7)+sfoca(dune,5)*15+np.sin((v*9+u*1.4)+rm_(40,231))*np.clip(dune-.2,0,1)*3.4+rm_(7,232)*1.0+rm_(2.4,232)*.25
    m=masc(Fl);p=fondi(PAV,RUGG,np.clip(rm_(40,233)*.4+.18,0,1));p=fondi(p,('#dcd9ee','#8f8cae','#35304e'),np.clip(dune*.95,0,.95));s+=immagine(luci(H,p,base=.34,forza=.62,cavo=.022,seme=234,grana=.014),m);z=''
    for i in range(9):
        P=[giu(i,t*3.6) for t in np.linspace(0,1,12)];n=0
        while n<11:l=Q.choice((2,3,4));z+=brush(P[n:n+l+1],(4+n*.55),.12,.35,INK,.92);n+=l
    for i in range(8):
        for r in(1.8-(i%2)*.55,3.6-(i%2)*.55):
            if .1<r<3.6:P=[giu(i+t,r) for t in(0,.33,.66,1)];z+=brush(P,4+r*1.4,.1,.3,INK,.9)
            for d in(.12,-.12):
                for e in(.12,.88):
                    if 0<r+d<3.6:x,y=giu(i+e,r+d);w=2.8+r*.8;z+=f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{w+2:.1f}" fill="{INK}"/><circle cx="{x-.8:.1f}" cy="{y-1:.1f}" r="{w*.55:.1f}" fill="#a8a2b8"/>'
    for _ in range(420):
        a_,b_=Q.uniform(0,8),Q.uniform(0,3.6);x,y=giu(a_,b_);z+=f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{Q.uniform(.8,2.)*(.6+b_*.3):.1f}" fill="{INK}" opacity=".8"/>'
    s+=clip(Fl,z)
    # le costole di ferro: prima quelle lungo gli spigoli, poi gli anelli, dal fondo verso di noi
    BR=('#b6aebc','#5a4f66','#17111f')
    for i in range(8):
        A,B=FO[i],VI[i];P=[(A[0]+(B[0]-A[0])*t,A[1]+(B[1]-A[1])*t) for t in(0,.34,.7,1)];s+=tubi(P,lambda t:24+42*t,fondi(BR,RUGG,np.clip(rm_(30,240+i)*.5+.25,0,1)),250+i*3,11,(7,12,10,.6),segna=lambda t,u,m:rm_(9,241)*1.6)
    def anello_(t,w,seme,ink):
        global s
        A=[(FO[i][0]+(VI[i][0]-FO[i][0])*t,FO[i][1]+(VI[i][1]-FO[i][1])*t) for i in range(8)];o='';MM=np.zeros((N,N),np.float32);HH=np.full((N,N),-1e3,np.float32)
        for i in range(8):
            if i==4:continue   # sul pavimento niente
            a,b=A[i],A[(i+1)%8];h,m,_,_=tubo_h([a,((a[0]+b[0])/2,(a[1]+b[1])/2),b],lambda t:w);HH=np.maximum(HH,h);MM=np.maximum(MM,m)
        s+=fa(np.maximum(HH,0)+rm_(10,seme)*1.4+rm_(3,seme+1)*.6,MM,fondi(BR,RUGG,np.clip(rm_(34,seme+2)*.5+.22,0,1)),seme+3,ink,(10,18,13,.7),bagno=.3,luc=18)
        for i in range(8):
            if i==4:continue
            a,b=A[i],A[(i+1)%8];L=math.dist(a,b);n=int(L/(w*2.3))
            for j in range(n):
                f=(j+.5)/n;x,y=a[0]+(b[0]-a[0])*f,a[1]+(b[1]-a[1])*f
                if -40<x<1120 and -40<y<1960:o+=f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{w*.17+2.6:.1f}" fill="{INK}"/><circle cx="{x-1.4:.1f}" cy="{y-1.8:.1f}" r="{w*.11:.1f}" fill="#d2cbd8"/>'
            nx,ny=(b[1]-a[1])/L,-(b[0]-a[0])/L
            if nx*.5+ny*.62<0:nx,ny=-nx,-ny
            o+=hatch([(a[0]+nx*w*.46+(b[0]-a[0])*f,a[1]+ny*w*.46+(b[1]-a[1])*f) for f in(0,.5,1)],[(a[0]+nx*w*.08+(b[0]-a[0])*f,a[1]+ny*w*.08+(b[1]-a[1])*f) for f in(0,.5,1)],int(L/11),3.2,.05,lo=.3,hi=1)
        s+=o
    anello_(0,30,300,13);anello_(.46,50,310,15);anello_(.94,86,320,18)
    # la paglia: dove l'imbottitura si e' aperta esce quello che c'e' dentro: capelli
    for x,y,l,g0,sd in((70,860,92,1.1,1),(1016,470,80,2.0,2)):
        R=random.Random(sd);a=[(x-46,y-20),(x-16,y+5),(x+20,y-6),(x+50,y+14)];b=[(x+48,y+20),(x+14,y+34),(x-20,y+24)];s+=f'<path d="{path(cr(a+b,True,6))}" fill="#120a18" stroke="{INK}" stroke-width="9" stroke-linejoin="round"/>'
        for i in range(54):
            t=R.random();px,py=x-40+84*t,y+4+16*t+R.uniform(-6,8);g=g0+R.uniform(-.7,.7);L=l*R.uniform(.5,1.35);c=(INK,'#d8cfc4','#8a7c88','#5a4c60')[R.choice((0,0,1,2,2,3))];s+=brush([(px,py),(px+math.cos(g)*L*.35+R.uniform(-8,8),py+math.sin(g)*L*.35),(px+math.cos(g+.5)*L*.7,py+math.sin(g+.2)*L*.75),(px+math.cos(g+.3)*L*.9+R.uniform(-14,14),py+math.sin(g)*L)],R.uniform(2.,3.6),.02,.7,c,.95)
        s+=brush(a,8,.2,.2,INK)+brush([(p-1,q-5) for p,q in a],2.6,.2,.3,'#f6ecd8',.8)
        for t in(.2,.5,.8):p=at(cr(a,False),t);s+=brush([(p[0]-3,p[1]-15),(p[0]+1,p[1]-2),(p[0]+3,p[1]+13)],4,.1,.5,INK)
    salva('strati/testa_base.svg',1080,1920,s)
if __name__=='__main__':random.seed(31);stanza()
