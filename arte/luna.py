# Luna Storta. La Luna pende da un chiodo piantato nel cielo, come un quadro appeso male. Il cielo e' pelle, e il chiodo gli fa male. Quello che c'era sopra e' scivolato a sinistra.
# 1 = cielo e suolo (strati/luna_base.svg); 2 = tutto insieme, ombre e luci (fin/luna.png). Foglio 1080x1240 disegnato una volta e mezza piu' grande
import sys
import numpy as np,rilievo as RI
F=1.5;RI.N=1860;RI.YY,RI.XX=np.mgrid[0:1860,0:1860].astype(np.float32)
from rilievo import *
from foglia import *
from lumacosmo import riempi as _r0
from fumetto import salva,nuovo
W,H_=1080,1240;K=lambda P:[(x*F,y*F) for x,y in P]
NX,NY=612.,146.   # il chiodo
def oriz(x):return 446-.092*x+7*np.sin(x/83.+1)+4*np.sin(x/31.)+2.4*np.sin(x/13.+2)   # l'orizzonte pende
rm_=lambda s,q:rumore((N,N),s*F,q)
X,Y=XX/F,YY/F
def campiona(T,u,v):   # stoffa di rumore che si ripete, letta in prospettiva
    n=T.shape[0];u=np.mod(u,n);v=np.mod(v,n);i,j=u.astype(int)%n,v.astype(int)%n;a,b=u-np.floor(u),v-np.floor(v);i1,j1=(i+1)%n,(j+1)%n;return T[j,i]*(1-a)*(1-b)+T[j,i1]*a*(1-b)+T[j1,i]*(1-a)*b+T[j1,i1]*a*b
def tela(n,s,seme):
    a=np.random.default_rng(seme).standard_normal((n,n)).astype(np.float32);a=np.fft.ifft2(np.fft.fft2(a)*np.exp(-2*(np.pi*s)**2*(np.fft.fftfreq(n)[:,None]**2+np.fft.fftfreq(n)[None]**2))).real.astype(np.float32);return a/a.std()
# ═══ IL CIELO: pelle tirata attorno al chiodo
R=random.Random(5)
PIEGHE=[]   # sopra la pelle e' tirata dal peso, sotto si ammucchia in mezze lune
for x1,y1,cu,w,h in((230,-30,26,8,13),(370,-40,18,6,9),(490,-30,8,8,14),(596,-40,3,5.5,8),(692,-30,-8,8,13),(810,-40,-20,6,10),(980,-10,-30,8,13)):
    dx,dy=x1-NX,y1-NY;l=math.hypot(dx,dy);nx,ny=-dy/l,dx/l;z=24/l;PIEGHE.append(([(NX+dx*(z+(1-z)*t)+nx*cu*math.sin(t*math.pi),NY+dy*(z+(1-z)*t)+ny*cu*math.sin(t*math.pi)+5*math.sin(t*9+x1)) for t in np.linspace(0,1,7)],w,h))
for r_,a0,a1,w,h in((58,18,158,6,10),(88,6,120,6.5,11),(96,128,176,5,8),(128,22,150,6,9),(176,40,96,5,7)):
    PIEGHE.append(([(NX+math.cos(math.radians(a0+(a1-a0)*t))*r_*1.18,NY+8+math.sin(math.radians(a0+(a1-a0)*t))*r_*(.86+.05*math.sin(t*7+r_))) for t in np.linspace(0,1,8)],w,h))
for P,w,h in(([(NX-30,NY-8),(NX-120,NY-26),(NX-220,NY-22),(NX-330,NY-46)],6.5,10),([(NX+30,NY-6),(NX+110,NY-20),(NX+210,NY-6),(NX+330,NY-26)],6.5,10)):PIEGHE.append((P,w,h))
CIC=[(414,196),(856,96),(330,96)]   # vecchi buchi, ricuciti: non e' la prima volta
VENE=[([(-10,250),(120,236),(210,262),(330,226),(430,250),(520,214)],6.5),([(210,262),(250,300),(330,322),(392,356)],4),([(430,250),(470,290),(540,306)],3.4),([(1090,150),(1010,176),(950,140),(860,158),(800,132)],6),([(950,140),(930,96),(880,60),(868,-10)],4.4),([(330,-10),(352,60),(420,92),(500,80),(560,104)],5.5),([(420,92),(440,140),(500,160)],3.4),([(1010,176),(1030,236),(1004,290),(1030,330)],4)]
def cielo():
    r=np.hypot(X-NX,(Y-NY)/.86);H=rm_(46,1)*5+rm_(18,2)*2.2;th=np.arctan2(Y-NY,X-NX)
    H+=np.exp(-(r/64)**2)*26-np.exp(-(r/24)**2)*40   # la pelle si alza attorno al ferro, poi sprofonda
    H+=np.cos(th*19+rm_(26,3)*1.5)*np.exp(-((r-50)/22)**2)*5.5
    for P,w,h in PIEGHE:solco(H,K(P),w*F*1.25,h*F,7*F,.22,.72,1.8)
    for k,(x,y) in enumerate(CIC):   # cicatrici
        P=[(x-46,y+14),(x-14,y-5),(x+20,y+6),(x+52,y-12)];solco(H,K(P),4*F,12*F,5*F,.2,.2)
    sq,_=squame(7*F,11,1.6,1.,.9);H=H+(sfoca(sq,1.3)-1)*1.7*(.55+.45*np.clip(rm_(60,12)*.6+.5,0,1))+rm_(3,4)*.6
    for P,w in VENE:
        s,d,t,z=lin(K(P),w*4*F);H[s]+=7*np.exp(-(d/(w*F*.8))**2)*punta(t,.05,.4)
    q=np.clip(Y/430,0,1);p=fondi(('#6a74b8','#262c60','#080a1e'),('#a49cd6','#5a5296','#221c48'),q**1.5);k=np.exp(-(r/92)**2);p=fondi(p,('#b8607a','#5c1c38','#1c0612'),np.clip(k*1.25+.18*np.exp(-(r/210)**2),0,1))
    for P,w in VENE:
        s,d,t,z=lin(K(P),w*4*F);q=np.zeros((N,N),np.float32);q[s]=np.exp(-(d/(w*F*1.0))**2)*punta(t,.05,.4)*.62;p=fondi(p,('#6a86c8','#2a4a8a','#0c1838'),q)
    for x,y in CIC:q=np.exp(-((X-x)/62)**2-((Y-y)/24)**2)*.6;p=fondi(p,('#c08aa8','#6a3658','#220c1e'),q)
    return luci(H,p,base=.37,forza=.60,cavo=.022,bagno=.16,luc=20,viola=.10,seme=6,grana=.010)
def stelle():
    s='';Q=random.Random(9)
    for i in range(74):
        x,y=Q.uniform(6,1074),Q.uniform(4,372);z=Q.uniform(1.,2.5)*(1.7 if i%11==0 else 1)
        if math.hypot(x-NX,y-NY)<84 or any(abs(x-c)<74 and abs(y-d)<34 for c,d in CIC) or y>oriz(x)-46:continue
        x*=F;y*=F;z*=F;c=('#fdf6da','#dfe8ff','#ffe2c4')[i%3]
        if z>3.1:s+=sf(x,y,z*3.4,z*3.4,c,.30,1)+f'<path d="M{x} {y-z*3.1}Q{x+z*.3} {y-z*.3} {x+z*3.1} {y}Q{x+z*.3} {y+z*.3} {x} {y+z*3.1}Q{x-z*.3} {y+z*.3} {x-z*3.1} {y}Q{x-z*.3} {y-z*.3} {x} {y-z*3.1}Z" fill="{c}"/>'
        s+=f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{z:.1f}" fill="{c}" opacity=".92"/>'
    return s
def segni_cielo():   # la china: pieghe, punti di sutura
    s=''
    for P,w,h in PIEGHE:C=cr(P,False,8);j=R.uniform(.50,.72);s+=brush(K([(a+1,b+2) for a,b in C[:int(len(C)*j)]]),w*F*.80,.22,.80,INK,.9)+brush(K([(a+1,b+2) for a,b in C[int(len(C)*(j+.07)):int(len(C)*(j+.22))]]),w*F*.34,.3,.8,INK,.7)
    for i,(P,w,h) in enumerate(PIEGHE):   # tratteggio corto a lato delle pieghe
        C=cr(P,False,10)
        for t in np.linspace(.14,.52,int(h*.9)):
            a=at(C,t);b=at(C,min(1,t+.03));dx,dy=b[0]-a[0],b[1]-a[1];l=math.hypot(dx,dy) or 1;nx,ny=-dy/l,dx/l
            if nx*.5+ny*.62<0:nx,ny=-nx,-ny
            g=R.uniform(7,15)*(1-t*.5);s+=brush(K([(a[0]+nx*1.5,a[1]+ny*1.5),(a[0]+nx*g*.6+dx/l*2,a[1]+ny*g*.6+dy/l*2),(a[0]+nx*g+dx/l*6,a[1]+ny*g+dy/l*6)]),3.6,.05,.9,INK,.8)
    for x,y in CIC:
        P=[(x-46,y+14),(x-14,y-5),(x+20,y+6),(x+52,y-12)];s+=brush(K(P),6.4*F*.8,.2,.2,INK,.95);C=cr(P,False,10)
        for t in(.12,.30,.48,.66,.84):
            a=at(C,t);b=at(C,t+.02);dx,dy=b[0]-a[0],b[1]-a[1];l=math.hypot(dx,dy) or 1;nx,ny=-dy/l,dx/l;g=R.uniform(9,13);j=R.uniform(-3,3);u=[(a[0]+nx*g+j,a[1]+ny*g),(a[0]+j*.3,a[1]-1),(a[0]-nx*g-j,a[1]-ny*g)]
            s+=brush(K([(p+1.2,q+2) for p,q in u]),4.6*F,.05,.05,INK,.9)+brush(K(u),2.5*F,.05,.05,'#d8c8a0')
    return s
# ═══ IL SUOLO
CRA=[(462,842,196,54,1.),(906,700,96,24,.9),(120,664,92,20,.8),(790,846,96,28,.8),(120,966,120,36,.9),(958,900,128,40,1.),(620,985,104,34,.8),(330,1100,150,54,1.),(842,1128,150,54,1.),(70,1010,96,34,.8),(560,520,66,11,.7),(300,470,52,8,.7),(1010,540,60,11,.7),(700,612,54,12,.7),(400,600,60,13,.7)]
UNG=lambda j:[(x,y+2.2*math.sin(x/19+j)) for x,y in((900+j*9,704+j*12),(834+j*6,713+j*12),(770+j*3,724+j*12),(716,736+j*12),(678-j*2,745+j*12.5))]
def suolo():
    yh=oriz(X);d=Y-yh;s=np.clip((d+16)/760,.02,1.2);T1,T2,T3=tela(512,22,21),tela(512,7,22),tela(512,2.4,23);u=(X-430)/s*.42;v=70/s;pi=sm(.05,.45,s)
    H=pi*(campiona(T1,u,v*2.6)*12*s*F+campiona(T2,u,v*3)*3.4*s*F+campiona(T3,u*1.4,v*4)*.9*np.minimum(s,.7)*F)+rm_(9,27)*1.1+rm_(1.3,24)*.42
    Q=random.Random(12);C=[(x,y,a,b,k) for x,y,a,b,k in CRA]
    for i in range(170):
        y=float(400+790*Q.random()**1.25);x=Q.uniform(-20,1100);z=(y-float(oriz(np.float64(x)))+16)/760
        if z<.03:continue
        a=Q.uniform(12,40)*(.25+z*1.15)*(1.6 if Q.random()<.15 else 1);C.append((x,y,a,a*(.20+.18*z),.7))
    dep=np.zeros((N,N),np.float32)
    for i,(x,y,a,b,k) in enumerate(C):
        x0,x1,y0,y1=[int(q*F) for q in(x-a*1.9,x+a*1.9,y-b*2.2,y+b*2.4)];w=np.s_[max(0,y0):max(1,y1),max(0,x0):max(1,x1)]
        if w[0].start>=N or w[1].start>=N:continue
        xx,yy=X[w]-x,Y[w]-y;an=np.arctan2(yy/b,xx/a);bo=1+.05*np.sin(an*3+i)+.035*np.sin(an*7+i*2)+.02*np.sin(an*13+i);r=np.hypot(xx/a,yy/b)/bo;h=b*1.05*k*F
        H[w]+=-h*np.clip(1-r**2.4,0,1)*1.05+h*.42*np.exp(-((r-1.06)/.15)**2)+h*.12*np.exp(-((r-1.35)/.3)**2);dep[w]=np.maximum(dep[w],np.clip(1-r**2.4,0,1)*(1 if i<len(CRA) else .5))
    for j in range(4):   # le unghiate: qualcuno ha provato a non scivolare
        solco(H,K(UNG(j)),4*F,13*F,5*F,.35,.04)
    k=np.clip(.5+.32*campiona(T1,u*.6+90,v*1.3+40)+.2*rm_(70,25),0,1);p=fondi(('#e2e6f8','#8790b4','#2a2a50'),('#dccbc4','#867690','#2e2342'),k)
    lo=sm(0,90,d);p=fondi(('#cdd2f2','#7b80b4','#33335f'),p,lo)
    l=luci(H,p,base=.37,forza=.60,cavo=.018,bagno=.0,seme=26,grana=.014);return l*(1-.42*(dep*sm(.30,1.,dep))[...,None]),np.clip(d*F+.5,0,1)
def creste():   # le montagne in fondo: bordi di crateri enormi, un versante in luce e uno nel buio
    o=[]
    for k,(alt,seme,pal) in enumerate(((74,51,('#8a90ca','#4a4e92','#15163a')),(40,52,('#b4badf','#666ca6','#1e1f4a')))):
        q=random.Random(seme);V=[];x=-60.
        while x<1150:   # valle, cima, valle...
            V.append((x,float(oriz(np.float64(x)))-alt*q.uniform(.02,.22)));x+=q.uniform(26,58)*(1.3-k*.3);V.append((x,float(oriz(np.float64(x)))-alt*q.choice((.45,.6,.8,1.,1.2))));x+=q.uniform(30,70)*(1.3-k*.3)
        P=[]
        for (a,b),(c,d) in zip(V,V[1:]):   # il profilo e' rotto, a gradini
            n=4;P+=[(a+(c-a)*i/n,b+(d-b)*(i/n)**(1.25 if d<b else .8)+q.uniform(-3,3)*(i>0)) for i in range(n)]
        fondo=[(1150,570),(-60,570)];m=masc(K(P+fondo));h=rm_(15,33+k)*5+rm_(4,35+k)*2.2;C=luci(h,pal,base=.52,forza=.50,cavo=.02,seme=37+k,grana=.01);s='';z=''
        for i in range(1,len(V)-1,2):   # dalla cima scende una cresta storta: a destra e' ombra
            (x,y),(vx,vy)=V[i],V[i+1];f=float(oriz(np.float64(x)))+16;L=[(x,y)]
            while L[-1][1]<f:L.append((L[-1][0]+q.uniform(-7,10),L[-1][1]+q.uniform(8,15)))
            de=[p for p in P if x<=p[0]<=vx+2]+[(vx,vy),(vx+6,f+10)];Q=de+L[::-1];s+=f'<path d="{path(K(Q))}" fill="{pal[2]}" opacity=".80"/>'+brush(K(L),3.4*F,.05,.6,INK,.9)
            for j in range(int((vx-x)/4.4)):   # tratteggio che entra nella luce
                t=q.random();a=at(L,t);l=q.uniform(5,16);z+=brush(K([a,(a[0]-l*.4,a[1]+l*.7),(a[0]-l*.6,a[1]+l*1.5)]),2.3*F,.03,.9,INK,.85)
            for j in range(2):t=q.uniform(.1,.7);a=at(L,t);l=q.uniform(14,30);z+=brush(K([(a[0]+6,a[1]+2),(a[0]+6+l*.4,a[1]+l*.5),(a[0]+8+l*.6,a[1]+l)]),1.6*F,.2,.8,pal[1],.9)
        o.append((C,m,P,s+z))
    return o
def segni_suolo():
    s='';Q=random.Random(41);OR=[(x,float(oriz(np.float64(x)))) for x in range(-20,1110,10)];s+=brush(K(OR),7.5*F,.02,.02,INK)
    for i,(x,y,a,b,k) in enumerate(CRA):   # crateri: orlo intero, grosso dove c'e' ombra; tratteggio dentro
        el=lambda g,z=1.:(x+a*z*(1+.05*math.sin(g*3+i)+.035*math.sin(g*7+i*2))*math.cos(g),y+b*z*(1+.05*math.sin(g*3+i)+.035*math.sin(g*7+i*2))*math.sin(g));w=min(7.5,2.8+b*.10)*F
        s+=brush(K([el(-math.pi*1.13+math.pi*1.26*t/22) for t in range(23)]),w*1.15,.35,.35,INK)+brush(K([el(-.10+(math.pi+.20)*t/22,1.015) for t in range(23)]),w*.62,.30,.30,INK,.95)
        n=int(a/4.6)
        for j in range(n):
            g=-math.pi*1.06+(math.pi*.96)*(j+.5)/n+Q.uniform(-.03,.03);l=Q.uniform(.20,.62)*(.45+.55*max(0,math.sin(-g)));A=el(g,.985);B=(A[0]+(x-A[0])*l*.40,A[1]+b*l*1.45);s+=brush(K([A,((A[0]+B[0])/2+1.5,(A[1]+B[1])/2-b*.05),B]),(2.+b*.045)*F,.03,.92,INK,.9)
        for g0,g1 in((.5,1.5),(1.9,2.5)):s+=brush(K([el(g0+(g1-g0)*t/6,.90) for t in range(7)]),2.*F,.3,.3,'#f4f6ff',.7)
        for j in range(int(a/9)):   # polvere buttata fuori: raggi corti
            g=Q.uniform(.2,2.9);z=Q.uniform(1.14,1.5);A=el(g,z);B=el(g,z+Q.uniform(.08,.22));s+=brush(K([A,((A[0]+B[0])/2,(A[1]+B[1])/2+1),B]),2.3*F,.1,.7,INK,.6)
    for _ in range(150):   # la polvere che scivola: trattini che seguono la pendenza
        y=460+760*Q.random()**.9;x=Q.uniform(0,1080);z=(y-oriz(x))/760
        if z<.05 or any(((x-a)/c)**2+((y-b)/e)**2<1.5 for a,b,c,e,_ in CRA):continue
        l=Q.uniform(14,46)*(.4+z);s+=brush(K([(x,y),(x-l*.5,y+l*.06+Q.uniform(-1,2)),(x-l,y+l*.10)]),Q.uniform(1.8,3.4)*(.6+.7*z)*F,.3,.6,INK,Q.uniform(.5,.85))
    for x,y,n in((640,890,5),(96,770,4),(1000,760,4),(480,1190,5),(720,1040,4)):   # crepe
        P=[(x,y)];g=Q.uniform(-.3,.3)
        for _ in range(n):g+=Q.uniform(-.8,.8);P.append((P[-1][0]+math.cos(g)*Q.uniform(20,34),P[-1][1]+math.sin(g)*Q.uniform(6,14)))
        s+=brush(K(P),4.4*F,.05,.75,INK)+brush(K([(a-1,b+3) for a,b in P]),1.5*F,.05,.7,'#eef2ff',.6);a,b=P[2];s+=brush(K([(a,b),(a+14,b+9),(a+20,b+20)]),3*F,.05,.85,INK)
    for j in range(4):   # le unghiate, a china
        P=UNG(j);s+=brush(K([(x,y+1.6) for x,y in P]),(4.4-.3*j)*F,.30,.10,INK,.95)+brush(K([(x-2,y+5.4) for x,y in P[:-1]]),1.8*F,.3,.5,'#f2f4ff',.75)
    for _ in range(620):   # puntinato: piu' fitto attorno ai crateri
        c=Q.choice(CRA);g=Q.uniform(0,6.283);z=1.1+abs(Q.gauss(0,.45));x=c[0]+c[2]*z*math.cos(g);y=c[1]+c[3]*z*1.15*math.sin(g);d=y-oriz(x)
        if d>14:q=Q.uniform(.7,1.7)*(.5+d/760);s+=f'<circle cx="{x*F:.1f}" cy="{y*F:.1f}" r="{q*F:.1f}" fill="{INK}" opacity=".8"/>'
    def roccia(x,y,w,h):   # masso a facce: una in luce, una tratteggiata
        A=[(x-w*.5,y),(x-w*.44,y-h*.55),(x-w*.18,y-h*.96),(x+w*.12,y-h),(x+w*.38,y-h*.62),(x+w*.52,y-h*.06),(x+w*.30,y+h*.10),(x-w*.2,y+h*.12)];A=[(a+Q.uniform(-.05,.05)*w,b+Q.uniform(-.05,.05)*h) for a,b in A];C=(x-w*.02+Q.uniform(-.06,.06)*w,y-h*.42);t=sf((x+w*.42)*F,(y+h*.06)*F,w*.8*F,h*.24*F,'#0c0818',.75,1)
        for i,c in((0,'#7c82aa'),(1,'#a6acd0'),(2,'#c6ccea'),(3,'#5a5c86'),(4,'#33335a'),(5,'#26264a'),(6,'#40426c'),(7,'#5e628a')):t+=f'<path d="{path(K([C,A[i],A[(i+1)%8]]))}" fill="{c}" stroke="{c}" stroke-width="1"/>'
        t+=brush(K(A+A[:2]),4.6*F,.05,.05,INK)+brush(K([A[3],((A[3][0]+C[0])/2+2,(A[3][1]+C[1])/2),C,((A[6][0]+C[0])/2-2,(A[6][1]+C[1])/2),A[6]]),2.8*F,.1,.4,INK)+brush(K([C,((C[0]+A[0][0])/2,(C[1]+A[0][1])/2-2),A[0]]),2.*F,.1,.8,INK,.8)
        for j in range(int(h/3.4)):a=j*3.4/h;p=(x+w*(.50-.22*a),y-h*(.02+.80*a));l=w*Q.uniform(.16,.34);t+=brush(K([p,(p[0]-l*.5,p[1]+1.5),(p[0]-l,p[1]+4)]),2.2*F,.03,.9,INK)
        return t
    for _ in range(34):   # onde lunghe del terreno, a china spezzata
        y=470+700*Q.random();x=Q.uniform(-60,1000);z=(y-oriz(x))/760
        if z<.05:continue
        l=Q.uniform(90,220)*(.5+z);n=9;P=[(x+l*i/n,y-l*i/n*.07+math.sin(i*.9+x)*3.4*z*2) for i in range(n+1)]
        if any(((a-c[0])/c[2])**2+((b-c[1])/c[3])**2<1.35 for a,b in P for c in CRA):continue
        s+=brush(K(P),(2.4+3.2*z)*F,.35,.35,INK,.9)
        for a,b in P[1:-1]:
            for k in range(3):o=Q.uniform(-l/n*.5,l/n*.5);g=Q.uniform(5,15)*(.4+z);s+=brush(K([(a+o,b+1),(a+o-2,b+g*.5),(a+o-6,b+g)]),2.1*F,.03,.9,INK,.85)
    for x,y,w,h in sorted(((560,455,44,26),(470,440,30,16),(96,560,60,34),(28,600,70,46),(1040,476,64,40),(1066,640,70,44),(700,672,40,18),(1010,760,76,44),(930,790,44,24),(716,908,60,30),(26,790,60,40),(66,1040,90,52),(1030,1030,100,58),(500,930,56,26),(560,1060,70,34),(330,980,60,30),(840,1010,64,30)),key=lambda q:q[1]):s+=roccia(x,y,w,h)
    for _ in range(90):   # sassi
        y=480+740*Q.random();x=Q.uniform(0,1080);z=(y-oriz(x))/760;q=Q.uniform(2,6.5)*(.4+z)
        if any(((x-a)/c)**2+((y-b)/e)**2<1.2 for a,b,c,e,_ in CRA):continue
        P=[(x-q,y),(x-q*.7,y-q*.8),(x+q*.1,y-q*1.1),(x+q*.9,y-q*.5),(x+q*1.05,y+q*.1),(x+q*.1,y+q*.35)];s+=sf((x+q*.8)*F,(y+q*.3)*F,q*1.7*F,q*.5*F,'#12101f',.6,0)+shape(K(P),'#9aa2c4',f'stroke="{INK}" stroke-width="{2.6*F:.1f}"')+brush(K([(x-q*.5,y-q*.4),(x,y-q*.8),(x+q*.4,y-q*.6)]),q*.5*F,.2,.4,'#eef2ff',.9)
    return s
def clip_m(M,z):   # z si vede solo dentro la sagoma
    i=nuovo();return f'<mask id="m{i}" maskUnits="userSpaceOnUse" x="0" y="0" width="1860" height="1860">'+immagine(np.ones((N,N,3),np.float32),M)+f'</mask><g mask="url(#m{i})">{z}</g>'
OCC,CASA_,CHI,CAD,MUC=(236,214,.245),(812,300,.325),(612,146,.36),(604,742,.34),(176,800,.27)
def luna1():
    random.seed(77);C=cielo();o=creste();G,mg=suolo();s=immagine(C,np.ones((N,N),np.float32))+stelle()+segni_cielo()
    for c,m,P,z in o:s+=immagine(c,m)+clip_m(m,z)+brush(K(P),5.4*F,.02,.02,INK)
    s+=immagine(G,mg)+segni_suolo();salva('strati/luna_base.svg',1620,1860,s)
def corde():   # le corde del quadro, la stufa che fuma, i ganci: trasparente, sopra il cielo e dietro la casa
    import luna_pezzi as LP,fumetto
    kx,ky=CHI[0]+(-.70*312-.714*-66-0)*CHI[2],CHI[1]+(.714*312-.70*66)*CHI[2];s='';kx,ky=CHI[0]+(800-.70*312+66*.714*-1-800)*CHI[2],CHI[1]+(.714*312+66*.70)*CHI[2]
    A=(46,446);B=(1046,352)
    for (x,y),k in((A,-1),(B,1)):   # anelli piantati nel suolo
        s+=LP.tubi(K([(x-k*2,y-12),(x+k*4,y+10),(x+k*9,y+34)]),lambda t:15*F*(1-.3*t),LP.FERRO,800+k,9)
    s+=LP.corda(K([(kx,ky),((kx+B[0])/2,(ky+B[1])/2+3),B]),11.5*F,810,(5,10,8,.5),9)+LP.corda(K([(kx,ky),((kx*2+A[0])/3,(ky*2+A[1])/3+8),((kx+A[0]*2)/3,(ky+A[1]*2)/3+9),A]),11.5*F,820,(5,10,8,.5),9)
    for (x,y),k in((A,-1),(B,1)):
        s+=''.join(LP.corda(K([(x-11,y-9+i*7),(x,y-4+i*7),(x+11,y-8+i*7)]),8*F,830+i+k*5,(3,6,5,.5),8) for i in range(3))
    # la corda di destra si sta sfilacciando
    t=.80;x,y=kx+(B[0]-kx)*t,ky+(B[1]-ky)*t
    for i in range(9):g=-1.9+i*.42;l=9+5*math.sin(i*2.3);s+=brush(K([(x+i*1.6-7,y),(x+i*1.6-7+math.cos(g)*l*.6,y+math.sin(g)*l*.7),(x+i*1.6-7+math.cos(g)*l*1.3,y+math.sin(g)*l+3)]),3.6*F,.05,.7,INK)+brush(K([(x+i*1.6-7,y),(x+i*1.6-7+math.cos(g)*l*.6,y+math.sin(g)*l*.7),(x+i*1.6-7+math.cos(g)*l*1.25,y+math.sin(g)*l+3)]),1.7*F,.05,.7,'#d8b47a')
    salva('strati/luna_corde.svg',1620,1860,s)
def orlo():   # il bordo davanti della buca, sopra chi c'e' dentro
    x,y,a,b,_=CRA[0];i=0;Q=random.Random(3);el=lambda g,z=1.:(x+a*z*(1+.05*math.sin(g*3+i)+.035*math.sin(g*7+i*2))*math.cos(g),y+b*z*(1+.05*math.sin(g*3+i)+.035*math.sin(g*7+i*2))*math.sin(g));s=brush(K([el(.02+(math.pi-.04)*t/22,.99) for t in range(23)]),6.4*F,.25,.25,INK)+brush(K([el(.35+(math.pi-.7)*t/22,1.075) for t in range(23)]),2.6*F,.3,.3,'#dfe4ff',.8)
    for j in range(20):g=.12+(math.pi-.24)*Q.random();z=1.08+.16*Q.random();A,B=el(g,1.03),el(g,z);s+=brush(K([A,((A[0]+B[0])/2+1,(A[1]+B[1])/2),B]),2.6*F,.05,.9,INK,.9)
    salva('strati/luna_orlo.svg',1620,1860,s)
if __name__=='__main__':
    {'1':luna1,'corde':corde,'orlo':orlo}.get(sys.argv[1],lambda:0)()
