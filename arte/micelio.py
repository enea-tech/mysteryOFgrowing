# DJ Micelio: un fungo dell'inchiostro di una certa eta'. Il cappello e' un disco in vinile che gocciola, la barba e' micelio, il cavo delle cuffie e' un lombrico
from foglia import *
from china import occhio
random.seed(33);o=[]
VE=np.array((0,0,1.));HV=LU+VE;HV=HV/np.linalg.norm(HV)
def rot(ax,ay,az):
    a,b,c=(math.radians(k) for k in(ax,ay,az));X=np.array([[1,0,0],[0,math.cos(a),-math.sin(a)],[0,math.sin(a),math.cos(a)]]);Y=np.array([[math.cos(b),0,math.sin(b)],[0,1,0],[-math.sin(b),0,math.cos(b)]]);Z=np.array([[math.cos(c),-math.sin(c),0],[math.sin(c),math.cos(c),0],[0,0,1]]);return Z@Y@X
class Giro:   # superficie di rotazione (o quasi): r,h = matrici [t,angolo]; asse verso l'alto, poi si inclina
    def __init__(s,r,h,M,c,su=1):
        s.nt,s.na=r.shape[0]-1,r.shape[1]-1;a=np.linspace(0,2*math.pi,s.na+1)[None,:]
        P=np.stack([r*np.cos(a),-h,r*np.sin(a)],-1)@M.T;s.P=P+np.array([c[0],c[1],0.])
        dt=np.gradient(P,axis=0);da=np.gradient(P,axis=1);da[:,0]=da[:,-1]=(P[:,1]-P[:,-2])/2;N=np.cross(dt,da);N/=np.linalg.norm(N,axis=2,keepdims=True)+1e-9;s.N=N*su
        s.T=da/(np.linalg.norm(da,axis=2,keepdims=True)+1e-9)
    def g(s,i,j,k=None):
        i=max(0,min(s.nt,i));j=j%s.na if j>s.na or j<0 else j;a,b=min(s.nt-1,int(i)),min(s.na-1,int(j));f,q=i-a,j-b;p=(s.P[a,b]*(1-f)+s.P[a+1,b]*f)*(1-q)+(s.P[a,b+1]*(1-f)+s.P[a+1,b+1]*f)*q
        return (float(p[0]),float(p[1]))
    def p(s,t,a):return s.g(t*s.nt,(a/(2*math.pi)%1)*s.na)
    def vede(s,t,a):i=min(s.nt,int(t*s.nt));j=int((a/(2*math.pi)%1)*s.na);return s.N[i,j,2]
    def disegna(s,col,rov=None,brillo=None):
        L=[]
        for i in range(s.nt):
            for j in range(s.na):
                n=s.N[i:i+2,j:j+2].mean((0,1));n=n/(np.linalg.norm(n)+1e-9);d=n[2]>0
                if not d and rov is None:continue
                t,a=(i+.5)/s.nt,(j+.5)/s.na*2*math.pi;m=n if d else -n;l=.44+.58*float(m@LU)+random.gauss(0,.012)
                P,dl=(col if d else rov)(t,a);c=tinta(P,max(0,min(1,l+dl)))
                if d and brillo:
                    T=s.T[i,j];k=float((1-(T@HV)**2)**.5);c=brillo(c,t,a,k,m)
                z=float(s.P[i:i+2,j:j+2,2].mean());L.append((z,f'<path d="{path([s.g(i,j),s.g(min(s.nt,i+1.35),j),s.g(min(s.nt,i+1.35),min(s.na,j+1.35)),s.g(i,min(s.na,j+1.35))])}" fill="{c}"/>'))
        return ''.join(q for z,q in sorted(L,key=lambda k:k[0]))
    def sagoma(s):   # contorno esterno: inviluppo dei punti per direzione dal centro
        Q=s.P[...,:2].reshape(-1,2);c=(Q.max(0)+Q.min(0))/2;an=np.arctan2(Q[:,1]-c[1],Q[:,0]-c[0]);d=np.hypot(*(Q-c).T);n=150;k=((an+math.pi)/(2*math.pi)*n).astype(int)%n;r=[d[k==i].max() if (k==i).any() else 0 for i in range(n)]
        return [(float(c[0]+math.cos((i+.5)/n*6.2832-math.pi)*r[i]),float(c[1]+math.sin((i+.5)/n*6.2832-math.pi)*r[i])) for i in range(n) if r[i]]
# ciocca di micelio: tanti fili che seguono la stessa onda, chiari dove prendono luce
FI=('#e2f0ee','#86aebf','#24395a')
CIU=[]
def ciocca(P,w0,w1,n=26,pal=FI,dl=0,linea=8,punta=.12,onda=5):
    Q=cr(P,False,16);N=len(Q);nor=[]
    for i in range(N):
        a,b=Q[max(0,i-1)],Q[min(N-1,i+1)];dx,dy=b[0]-a[0],b[1]-a[1];h=math.hypot(dx,dy) or 1;nor.append((-dy/h,dx/h))
    W=lambda t:(w0+(w1-w0)*t)*min(1,(1-t)/.3+punta)*(1+.07*math.sin(t*11+w0))
    def filo(s,f,t0=0,t1=1):
        r=[]
        for i in range(int(t0*(N-1)),int(t1*(N-1))+1,2):t=i/(N-1);k=W(t)/2*s+onda*math.sin(t*9+f)*(1-abs(s))*.7;r.append((Q[i][0]+nor[i][0]*k,Q[i][1]+nor[i][1]*k))
        return r
    B=filo(1,0)+filo(-1,0)[::-1];CIU.append(B);d=f'<path d="{path([(x+7,y+10) for x,y in B])}" fill="#120a1c" opacity=".5" filter="url(#b0)"/><path d="{path(B)}" fill="{INK}" stroke="{INK}" stroke-width="{linea*1.7:.0f}" stroke-linejoin="round"/><path d="{path(B)}" fill="{pal[1]}"/>'
    c='';M=len(nor)//2;nx,ny=nor[M]
    for k in range(n*3):
        s=random.uniform(-1,1);l=.42+.46*(s*nx*LU[0]+s*ny*LU[1])/.8+.2*math.sqrt(1-s*s)+dl+random.gauss(0,.13);t0=random.choice((0,0,random.uniform(0,.6)));c+=brush(filo(s,k*.2,t0,min(1,t0+random.uniform(.4,1))),random.uniform(4,9)*(w0/70)**.5,.15,.6,tinta(pal,max(0,min(1,l))),.95,j=.02)
    for k in range(n//3):s=random.uniform(-.85,.85);t0=random.uniform(0,.5);c+=brush(filo(s,k*.6,t0,min(1,t0+random.uniform(.3,.5))),random.uniform(2.6,4.6),.3,.6,INK,.85)
    return d+clip(B,c)
# ═══ camicia di raso ruggine col collo a punta, anni di pista
RA=('#f0a05c','#ab4a22','#3c1420')
SPA=[(330,1010),(226,1030),(112,1078),(46,1156),(10,1300),(0,1420),(0,1520),(1200,1520),(1200,1420),(1190,1300),(1160,1160),(1094,1080),(980,1030),(872,1008)]
SQ=cr(SPA,True)
def raso():
    c=f'<path d="{path(SQ)}" fill="{RA[1]}"/>'+sf(180,1120,150,70,'#d9793c',.9,2)+sf(330,1260,120,60,'#6b2a1e',.9,2)+sf(1050,1130,150,90,'#6b2420',.9,2)+sf(1120,1260,120,80,'#431622',.95,2)+sf(860,1260,90,60,'#7d3320',.9,2)
    # pieghe del raso: partono dal collo e dall'ascella, ognuna diversa
    for P,w in(([(92,1130),(150,1108),(250,1090),(330,1100)],34),([(40,1250),(110,1196),(190,1180)],22),([(180,1300),(214,1240),(286,1206),(340,1200)],40),([(1120,1140),(1060,1112),(980,1098)],24),([(1170,1240),(1100,1180),(1010,1160),(930,1170)],38),([(1010,1300),(960,1246),(900,1222)],26)):
        k=P[0][0]<600;c+='<g filter="url(#b4)">'+brush([(x+4,y+w*.8) for x,y in P],w*1.05,.5,.7,RA[2],.72)+brush(P,w*.75,.5,.8,'#de8444' if k else '#b8562c',.9)+'</g><g filter="url(#b5)">'+brush([(x,y-w*.1) for x,y in P[:3]],w*.26,.5,.9,'#ffcf96' if k else '#e2945a',.75)+'</g>'
    for P,w in(([(236,1062),(204,1130),(196,1190)],7),([(100,1300),(112,1236),(150,1190)],8),([(1010,1066),(1046,1120),(1052,1180)],8),([(1110,1300),(1096,1244),(1060,1200)],8),([(300,1190),(260,1240),(250,1300)],6),([(924,1200),(950,1250),(948,1300)],6)):c+=brush(P,w,.35,.65)
    # stampa: spirali e spore, stampate sul tessuto
    for x,y,r in((120,1180,17),(204,1120,14),(66,1230,14),(168,1246,16),(262,1160,13),(232,1290,15),(290,1236,13),(1080,1150,16),(1000,1130,13),(1130,1218,15),(1040,1236,17),(962,1200,13),(1150,1284,14),(980,1284,15),(330,1160,11)):
        q=random.uniform(0,6);c+=brush([(x+math.cos(q+a)*r*(1-a/11),y+math.sin(q+a)*r*.82*(1-a/11)) for a in[k*.75 for k in range(13)]],4.6,.2,.4,'#ffd08a' if x<600 else '#e09a58',.85)
    c+=hatch([(40,1190),(90,1120),(170,1072)],[(80,1220),(130,1160),(210,1110)],11,4.6,.05,lo=.2,hi=.9)+hatch([(1166,1190),(1120,1110),(1010,1056)],[(1110,1230),(1060,1160),(960,1110)],20,5,.05,lo=.2,hi=.9)
    return f'<path d="{path(SQ)}" fill="{INK}" stroke="{INK}" stroke-width="22" stroke-linejoin="round"/>'+clip(SQ,c)+brush([(x-8,y+11) for x,y in SQ if x>905 and 1000<y<1290 and x>880][::6],7,.3,.3,'#b6f04a',.8)
# ═══ archetto dietro la nuca
def archetto():
    P=[(340,1070),(322,1000),(366,946),(470,918),(600,908),(730,918),(834,946),(878,1000),(860,1070)];return brush(P,64,.01,.01,mn=1,j=.01)+brush(P,46,.01,.01,'#2d2632',mn=1,j=.01)+brush([(x-4,y-8) for x,y in P],14,.1,.4,'#6d6078',.9,j=.02)+hatch([(x,y-20) for x,y in P],[(x,y+20) for x,y in P],46,4,0,op=.7)
# ═══ pelle: carne di fungo, avorio caldo con ombre viola
PE=('#fdf6e0','#d3bea6','#5a4058')
VISO=[(600,410),(704,424),(778,480),(800,566),(794,646),(770,724),(738,794),(692,862),(634,906),(566,906),(510,864),(464,796),(432,726),(408,648),(402,566),(424,480),(496,424)];VQ=cr(VISO,True)
def pelle():
    r='';na,nr=96,18
    for i in range(na):
        for j in range(nr):
            a,b=j/nr,min(1,(j+1.35)/nr);p=lambda t,k:(601+(at(VQ,t%1)[0]-601)*k,650+(at(VQ,t%1)[1]-650)*k);t0,t1=i/na,(i+1.35)/na;c=p((i+.5)/na,(a+b)/2);x=(c[0]-601)/200;y=(c[1]-640)/262;m=math.hypot(x,y);k=min(.985,m)*.94/(m or 1);x*=k;y*=k
            l=.47+.55*(x*LU[0]+y*LU[1]+math.sqrt(max(0,1-x*x-y*y))*LU[2])-.02+random.gauss(0,.01);r+=f'<path d="{path([p(t0,a),p(t1,a),p(t1,b),p(t0,b)])}" fill="{tinta(PE,max(0,min(1,l)))}"/>'
    return r
F=[pelle()]
F.append(sf(486,690,44,34,'#fff6df',.9,1)+sf(716,684,34,30,'#dcc6b0',.7,1)+sf(480,776,34,62,'#6a4c68',.8,1)+sf(728,768,40,74,'#3f2a4a',.85,1)+sf(600,866,54,24,'#f1e4cb',.7,1)+sf(592,826,80,16,'#6a4a62',.6,1)+sf(500,706,40,20,'#c98a80',.35,1)+sf(706,702,34,18,'#a86a72',.35,1)+sf(516,600,82,50,'#8a6a88',.55,1)+sf(690,596,82,50,'#6a4c74',.65,1))
# striature del gambo e macchie d'eta'
for P,w in(([(418,560),(436,640),(462,730)],6),([(434,540),(448,620),(470,690)],4),([(786,560),(774,640),(752,724)],7),([(772,560),(762,630),(744,690)],4.5),([(452,790),(486,836),(520,868)],5),([(748,784),(716,832),(684,862)],6)):F.append(brush(P,w,.3,.6,'#4b3550',.75))
F.append(hatch([(796,540),(796,650),(748,780),(680,876)],[(738,560),(736,660),(694,764),(640,850)],46,6,.06)+hatch([(406,560),(410,650),(452,770)],[(436,566),(444,650),(484,756)],20,4.6,-.05,lo=.3,hi=.9))
F.append(dots(470,650,40,60,16,1.6,4,'#8a5f58',.45)+dots(560,470,120,30,20,1.6,4,'#8a5f58',.4)+dots(700,740,40,50,14,1.6,4,INK,.4))
# rughe della fronte
for P,w in(([(470,520),(540,506),(606,512)],6),([(620,512),(690,504),(748,518)],6),([(500,492),(560,482),(620,488)],5),([(582,540),(590,562),(582,584)],8),([(622,540),(614,562),(622,586)],8)):F.append(brush([(x,y+4) for x,y in P],w*.8,.3,.6,'#fff3da',.6)+brush(P,w,.35,.5))
# ── occhi pesanti, da fine serata
pl=('#8d6f94','#c9b2c4');pd=('#6b4f78','#a78ba8')
F.append(occhio(508,606,62,44,5,22,'#f0c766','#9a5a22',(8,10),-1,1,1,pl)+occhio(694,602,62,44,-5,22,'#f0c766','#9a5a22',(2,10),1,1,2,pd))
F.append(brush([(452,650),(500,668),(556,652)],7,.35,.45)+brush([(462,668),(504,684),(550,670)],5,.4,.5)+brush([(648,648),(700,664),(750,644)],7,.35,.45)+brush([(656,666),(702,680),(744,662)],5,.4,.5))
# ── naso lungo e carnoso
F.append(shape([(576,560),(570,640),(548,700),(538,740),(560,764),(600,772),(642,764),(664,738),(650,698),(630,640),(624,560)],'#c2ab98','opacity=".6"')+sf(586,650,13,76,'#fff7e2',.95,1)+sf(630,680,18,66,'#6a4c68',.9,1)+sf(594,728,34,24,'#d99a86',.75,1)+sf(582,716,12,10,'#fffaf0',.95,0)+sf(600,784,46,11,'#553a58',.75,1)
 +hatch([(630,570),(638,650),(662,722)],[(610,584),(612,660),(630,724)],20,5.4,.05)+brush([(566,650),(556,682),(538,714),(530,744),(546,768),(566,764)],10,.6,.2)+brush([(562,758),(580,776),(602,784),(626,774),(642,756)],9,.2,.2)+brush([(640,762),(664,764),(674,742),(660,712)],11,.2,.6)+shape([(552,757),(568,746),(585,760),(570,771)],INK)+shape([(618,760),(636,747),(654,756),(640,771)],INK)+brush([(576,600),(588,606),(602,600)],5,.4,.5)+brush([(574,620),(588,626),(604,620)],4.5,.4,.5)
 +dots(596,726,30,22,14,1.2,2.6,'#8a4f4a',.6))
# ── pieghe, bocca larga e storta
for P,w in(([(534,768),(500,790),(478,832),(482,862)],13),([(668,762),(700,784),(722,824),(714,858)],13),([(438,720),(470,744),(486,786),(478,812)],10),([(770,712),(742,736),(724,776),(728,800)],11)):F.append(brush([(x-6,y-2) for x,y in P],w*.7,.4,.6,'#fff0d6',.5)+brush(P,w,.4,.5))
LS=[(516,824),(552,810),(584,804),(602,810),(622,804),(656,806),(700,812),(662,824),(604,828),(548,828)];LI=[(526,828),(560,830),(604,832),(652,828),(692,816),(668,846),(612,860),(558,850)]
F.append(shape(LI,'#a8635e')+sf(590,842,40,8,'#e8b0a0',.9,0)+shape(LS,'#7a4048')+sf(570,816,24,5,'#b97a74',.8,0)+hatch([(530,828),(604,832),(690,818)],[(546,846),(610,858),(672,838)],17,3.4,.03,lo=.4,hi=.9)+hatch([(534,822),(604,824),(690,814)],[(552,812),(604,812),(660,808)],14,3,.03,lo=.4,hi=.9)+brush([(504,820),(548,829),(604,830),(656,826),(712,804)],12,.25,.25)+brush([(712,804),(722,792),(720,776)],8,.2,.6)+brush([(504,820),(494,826),(490,838)],8,.2,.6)+brush([(556,858),(608,870),(662,852)],7,.4,.4))
viso=f'<path d="{path(VQ)}" fill="{INK}" stroke="{INK}" stroke-width="22" stroke-linejoin="round"/>'+clip(VQ,''.join(F))
# ═══ collo e petto
CO=cr([(486,820),(478,930),(440,1020),(470,1110),(560,1230),(612,1290),(668,1220),(740,1110),(772,1020),(730,930),(724,820)],True)
collo=f'<path d="{path(CO)}" fill="{INK}" stroke="{INK}" stroke-width="16" stroke-linejoin="round"/>'+clip(CO,f'<path d="{path(CO)}" fill="#a98d88"/>'+sf(520,1010,40,120,'#e9d9c0',.85,2)+sf(700,1000,60,170,'#4b3550',.9,2)+sf(604,920,140,60,'#33203c',.95,2)+sf(560,1130,60,60,'#ecdcc4',.7,2)
 +''.join(brush(P,w,.25,.6) for P,w in(([(530,930),(548,1000),(584,1066)],10),([(686,910),(668,990),(634,1060)],13),([(664,930),(654,990),(632,1034)],6),([(484,1064),(530,1078),(578,1070)],9),([(742,1050),(700,1078),(640,1076)],10),([(606,1130),(612,1170),(607,1216)],7)))+sf(536,1062,40,9,'#f7ead2',.7,0)+hatch([(728,900),(734,1000),(728,1110),(660,1220)],[(690,920),(690,1010),(676,1100),(630,1190)],36,5,.05,lo=.2,hi=.9)+hatch([(488,940),(474,1020)],[(512,950),(500,1020)],7,4.5,0)
+'')
# colletti a punta
def colletto(P,L,chiaro):
    Q=cr(P,True,6);c=f'<path d="{path(Q)}" fill="{"#c9642f" if chiaro else "#8a381f"}"/>'+(sf(P[1][0]+30,P[1][1]+60,60,34,'#f3a866',.85,1) if chiaro else sf(P[1][0]-10,P[1][1]+70,50,60,'#4a1822',.8,1))
    for q in L:c+=q
    return f'<path d="{path([(x+8,y+16) for x,y in Q])}" fill="#12060c" opacity=".6" filter="url(#b0)"/><path d="{path(Q)}" fill="{INK}" stroke="{INK}" stroke-width="17" stroke-linejoin="round"/>'+clip(Q,c)
CS=[(468,972),(420,996),(330,1072),(268,1190),(392,1206),(520,1222),(604,1290),(560,1200),(498,1110),(464,1040)];CD=[(744,968),(800,994),(884,1070),(944,1186),(826,1206),(704,1226),(610,1296),(664,1200),(720,1110),(752,1036)]
cuci=lambda P:''.join(brush([p,((p[0]+q[0])/2,(p[1]+q[1])/2+1),q],4,.1,.2,'#ffcf96',.8) for p,q in zip(P[::2],P[1::2]))
colli=colletto(CD,[hatch([(744,980),(752,1040),(700,1140),(620,1280)],[(800,1010),(806,1070),(760,1150),(690,1214)],34,5.5,.05),brush([(780,1010),(850,1100),(880,1190)],7,.4,.6),cuci(cr([(806,1010),(874,1080),(926,1172),(826,1190),(706,1210)],False,10))],0)+colletto(CS,[hatch([(462,980),(470,1040),(520,1140),(596,1270)],[(430,1010),(440,1070),(480,1150),(540,1220)],24,5,.05),brush([(430,1016),(380,1100),(360,1180)],7,.4,.6),brush([(400,1030),(340,1100),(300,1176)],12,.4,.6,'#ffd2a0',.8),cuci(cr([(414,1010),(342,1084),(288,1176),(392,1190),(516,1204)],False,10))],1)
# ═══ capelli: ciocche lunghe che nascono sotto il cappello
def ramo(P,w,dl,seme):   # una ciocca che in punta si divide in due o tre rami sottili
    random.seed(seme);Q=cr(P,False,12);n=len(Q);t='';e=Q[int(n*.62)];f=Q[int(n*.56)];dx,dy=e[0]-f[0],e[1]-f[1];h=math.hypot(dx,dy);dx,dy=dx/h,dy/h
    for k in range(random.choice((2,3))):
        l=random.uniform(110,190);v=random.choice((-1,1))*random.uniform(.25,.6);t+=ciocca([f,(f[0]+(dx+v*.3)*l*.45,f[1]+(dy)*l*.45),(f[0]+(dx+v)*l*.8,f[1]+dy*l*.8),(f[0]+(dx+v*.6)*l*1.1,f[1]+dy*l*1.12)],w*.42,w*.2,9,FI,dl-.06,6,.05,3)
    return t+ciocca(P,w,w*.52,16,FI,dl,7,.05,7)
dietro=''.join(ramo(P,w,-.26,k) for k,(P,w) in enumerate((([(452,390),(372,600),(368,720),(330,840),(338,960)],62),([(462,400),(404,640),(414,760),(388,870),(404,970)],54),([(748,390),(832,600),(834,720),(876,840),(866,960)],62),([(738,400),(796,640),(786,760),(816,870),(800,970)],54))))
davanti=''.join(ramo(P,w,d,k) for P,w,d,k in(([(420,390),(312,570),(318,680),(268,780),(262,900)],44,-.02,21),([(430,390),(340,590),(356,700),(306,810),(312,930)],50,.05,22),([(440,390),(372,580),(384,680),(352,780),(360,880)],38,.1,23),([(780,380),(888,570),(880,680),(934,780),(944,900)],44,-.16,24),([(770,380),(858,590),(842,700),(894,810),(890,930)],50,-.12,25),([(760,380),(826,580),(814,680),(848,780),(842,880)],38,-.12,26)))
random.seed(70)
# baffi e pizzo di micelio: i fili nascono dalla pelle del mento e finiscono in un anello d'ottone
def barba():
    s=''
    for N,w,C in((60,6.5,(FI[2],'#3d5b7a')),(80,5,('#5d87a0','#86aebf')),(70,3.8,('#b9d6da','#86aebf')),(46,2.8,('#eef6f2','#d3e6e6'))):
        for _ in range(N):
            u=max(-1,min(1,random.gauss(0,.44)));a=abs(u);v=random.random()**.8;x=606+u*74;y=866+v*36-a*a*30;k=(1-a**2.2)*random.uniform(.55,1);fx,fy=606+u*8,880+128*k+16
            s+=brush([(x,y),(x+(fx-x)*.12,y+(fy-y)*.3),(x+(fx-x)*.55,y+(fy-y)*.66),(fx+random.uniform(-4,4),fy)],w*random.uniform(.7,1.15)*(1-.35*a),.25,.55,random.choice(C),.96,mn=.12)
    for _ in range(11):u=random.uniform(-.7,.7);x=606+u*60;s+=brush([(x,902-u*u*22),(606+u*44,946),(606+u*12,1000)],3,.4,.6,INK,.8)
    for sg in(-1,1):   # baffi radi, spuntano dalle pieghe
        for k in range(24):t=random.random();x=606+sg*(16+t*92);y=792+t*t*34;s+=brush([(x,y),(x+sg*(8+t*8),y+12+t*16),(x+sg*(10+t*14),y+22+t*40)],random.uniform(2.6,5),.12,.75,random.choice((FI[1],'#b9d6da','#5d87a0',FI[2])),.95)
    # treccina sotto l'anello
    s+=''.join(brush([(607+a,1016),(607+a*1.7+3,1050),(608+a*.7+5,1084+random.uniform(-10,8))],w,.1,.7,c) for a,w,c in((-7,9,INK),(8,9,INK),(-6,6,'#5d87a0'),(6,6,'#86aebf'),(0,7,'#b9d6da'),(-2,3,'#eef6f2')))
    return s+shape([(586,998),(606,994),(628,997),(630,1020),(608,1026),(585,1021)],'#a8742a',f'stroke="{INK}" stroke-width="9" stroke-linejoin="round"')+brush([(590,1005),(604,1002),(622,1004)],4,.1,.4,'#f7e3a0')+brush([(588,1016),(608,1020),(626,1015)],4,.2,.3,'#5a3a1a')
# ═══ occhiali anni settanta: lenti scure in alto e ambrate in basso, si intravedono gli occhi
LE=[[(414,556),(470,544),(540,548),(580,562),(582,612),(562,660),(510,680),(450,670),(416,630)],[(622,560),(664,546),(732,540),(790,550),(788,622),(756,666),(698,678),(642,658),(620,610)]]
def occhiali():
    s=''
    for i,P in enumerate(LE):
        Q=cr(P,True);s+=f'<path d="{path([(x+8,y+15) for x,y in Q])}" fill="none" stroke="#1a0c20" stroke-width="24" opacity=".5" filter="url(#b0)"/>'+f'<path d="{path(Q)}" fill="url(#lente)" style="mix-blend-mode:multiply"/>'+clip(Q,''+brush([(P[0][0]+22,P[0][1]+76),(P[0][0]+58,P[0][1]+38),(P[0][0]+104,P[0][1]+14)],17,.25,.35,'#f3d9ff',.42)+brush([(P[0][0]+48,P[0][1]+92),(P[0][0]+84,P[0][1]+54),(P[0][0]+124,P[0][1]+30)],7,.25,.35,'#f3d9ff',.36))
        s+=brush(P,27,closed=True,j=.04)+brush([(x-1,y-2) for x,y in P],14,closed=True,c='#4a2a22',j=.05)+brush([(x-3,y-5) for x,y in P[-1:]+P[:4]],5,.2,.4,'#d9a06a',.95)
    return s+brush([(576,574),(600,562),(626,572)],25,.02,.02,mn=.9)+brush([(576,572),(600,560),(626,570)],12,.02,.02,'#4a2a22',mn=.9)+brush([(582,566),(600,556),(616,562)],4,.2,.4,'#d9a06a')+brush([(416,566),(396,560),(380,552)],25,.02,.1,mn=.8)+brush([(416,565),(398,559),(384,552)],12,.02,.1,'#4a2a22',mn=.8)+brush([(788,560),(806,556),(822,548)],25,.02,.1,mn=.8)+brush([(788,559),(804,555),(818,548)],12,.02,.1,'#33201e',mn=.8)+''.join(f'<circle cx="{x}" cy="{y}" r="5" fill="{INK}"/><circle cx="{x-1}" cy="{y-1}" r="3" fill="#d9b45a"/>' for x,y in((409,566),(797,559)))
# ═══ cappello
nt,na=84,190;T,A=np.meshgrid(np.linspace(0,1,nt+1),np.linspace(0,2*math.pi,na+1),indexing='ij');mod=lambda a,b:np.abs((a-b+math.pi)%(2*math.pi)-math.pi)
gr=lambda a,g,w:np.exp(-(mod(a,math.radians(g))/w)**2)
bordo_=sm(.55,1,T);orlo=1+(.03*np.sin(5*A+.6)+.02*np.sin(9*A+2)+.014*np.sin(17*A))*bordo_-sm(.8,1,T)*(.10*gr(A,97,.03)+.07*gr(A,60,.025)+.06*gr(A,150,.025))
am=1.66*T;arr=sm(.62,.98,T)*(1.12*gr(A,2,.45)+1.35*gr(A,176,.42)+.5*gr(A,54,.36)+.35*gr(A,110,.2))
an=am-arr;da=np.diff(am,axis=0,prepend=0);RR=np.cumsum(388*np.cos(an)*da,axis=0)*orlo;HH=np.cumsum(-196*np.sin(an)*da,axis=0)
HH=HH+22*np.exp(-(T/.15)**2)+(11*np.sin(3*A+1)+7*np.sin(7*A))*T**4;RR=RR*(1+.02*np.sin(2*A+1)+.012*np.sin(3*A))
CAP=Giro(RR,HH,rot(-24,0,-6),(594,118))
if CAP.N[nt//2,int(na*.25),2]<0:CAP.N=-CAP.N
VIN=('#5e4d74','#2a1d36','#0b060f');ETI=('#ffb27a','#cf4a3a','#5a1830');LAM=('#f2dcc0','#a9786e','#3a1c30')
def col(t,a):
    if t<.185:return ETI,.06
    if t<.2:return (INK,INK,INK),0
    s=math.sin(t*176)*.05 if .25<t<.88 else 0
    if any(abs(t-q)<.008 for q in(.40,.58,.74)):s=.10
    return (VIN if t<.86 else tra(VIN,('#4a3860','#1d1228','#0a060e'),min(1,(t-.86)/.08))),s-.02
def rov(t,a):return LAM,.02+.22*math.sin(a*74)*(.5+.5*t)-max(0,.80-t)*1.6
def brillo(c,t,a,k,m):   # riflesso del vinile: due spicchi di luce viola che girano con i solchi
    if t<.2:return c
    s=(k**38)*max(0,float(m@LU)+.3)*(1 if t<.86 else .55)+.35*max(0,float(m@HV))**26;return mix(c,'#dcc2f6',min(.8,s*.62*(1+.4*math.sin(t*176))))
cap=CAP.disegna(col,rov,brillo);CS_=CAP.sagoma()
def solchi():
    s=''
    for t in[.235+.0325*k for k in range(21)]:
        a=random.uniform(0,1)
        while a<6.28:
            l=random.uniform(.5,1.5);S_=[a+l*q/10 for q in range(11)]
            if all(CAP.vede(t,q)>.05 for q in S_):s+=brush([CAP.p(t,q) for q in S_],random.uniform(2.2,4),.3,.3,INK,.8)+(brush([CAP.p(t+.009,q) for q in S_[2:8]],1.8,.3,.4,'#a58fc0',.6) if random.random()<.5 else '')
            a+=l+random.uniform(.05,.35)
    for t,w in((.187,8),(.052,0)):s+=''.join(brush([CAP.p(t,q/24*6.283),CAP.p(t,(q+.5)/24*6.283),CAP.p(t,(q+1.05)/24*6.283)],w,.01,.01) for q in range(24) if w)
    # etichetta scritta a mano: 33 giri
    E_=lambda P,w,c='#4a1626':brush([CAP.p(min(.18,math.hypot(x,y)*.0036),math.atan2(y,x)) for x,y in P],w,.15,.25,c)
    for d in(-39,-23):s+=E_([(d,-9),(d+6,-14),(d+11,-8),(d+4,-1),(d+11,5),(d+7,13),(d-1,12)],5.5)
    for y_,a_,b_ in((-14,14,36),(-5,16,40),(6,14,37),(15,10,30)):s+=E_([(a_+(b_-a_)*q/7,y_+(1.4 if q%2 else -1.4)) for q in range(8)],3)
    for y_,a_,b_ in((26,-24,22),(-28,-20,18)):s+=E_([(a_+(b_-a_)*q/9,y_+(1.2 if q%2 else -1.2)) for q in range(10)],3)
    s+=''.join(brush([CAP.p(.163,q/20*6.283),CAP.p(.163,(q+.5)/20*6.283),CAP.p(.163,(q+1.05)/20*6.283)],3,.1,.1,'#ffe0b0',.8) for q in range(20))+f'<ellipse cx="{CAP.p(0,0)[0]:.0f}" cy="{CAP.p(0,0)[1]:.0f}" rx="11" ry="7" fill="{INK}"/><ellipse cx="{CAP.p(0,0)[0]+2:.0f}" cy="{CAP.p(0,0)[1]+4:.0f}" rx="8" ry="2.6" fill="#ffd9a8" opacity=".6"/>'
    # graffi e crepe verso l'orlo
    for g,t0,t1 in((97,.80,.99),(60,.85,.99),(150,.88,.99)):s+=brush([CAP.p(t0+(t1-t0)*q/5,math.radians(g)+random.uniform(-.012,.012)) for q in range(6)],10,.9,.02)
    for g,t0,t1 in((70,.34,.52),(112,.6,.76),(150,.4,.5)):s+=brush([CAP.p(t0+(t1-t0)*q/4,math.radians(g)+q*.05) for q in range(5)],3.4,.3,.5,'#cdb6e6',.7)
    return s
def contorno():   # orlo disegnato a pezzi, con spessore vivo, sopra le facce che si vedono
    s='';n=na
    for j in range(0,n,3):
        P=[CAP.g(nt,(j+q)%n) for q in range(5)];z=CAP.P[nt,j%n,2]
        if z>-60:s+=brush(P,7.5+2*math.sin(j*.4),.01,.01,mn=.8)
    for j in range(int(na*.02),int(na*.50),5):   # spessore bagnato
        if random.random()<.72:s+=brush([(CAP.g(nt-2.2,j+q)[0],CAP.g(nt-2.2,j+q)[1]) for q in range(7)],3.4,.3,.4,'#8f77ad' if j>na*.2 else '#5d4a78',.8)
    return s
# gocce d'inchiostro: l'orlo bagnato si allunga, si strozza e si gonfia in fondo; stessa materia del bordo
FR=[(CAP.g(nt,q/4),CAP.P[nt,int(q/4)%na,2],CAP.N[nt,int(q/4)%na,2]) for q in range(na*4)]
def orloy(x):L=[p for p,z,n in FR if z>-20 and abs(p[0]-x)<2.6];return max((p[1] for p in L),default=None)
OMG=[]
def goccia(g,l,w):
    x0,_=CAP.p(1,math.radians(g));pr=lambda d:w*(.30+1.5*math.exp(-d/(l*.13))+(.30*math.exp(-((d-l*.86)/(l*.16))**2)))*(1 if d<l*.9 else math.sqrt(max(0,1-((d-l*.9)/(l*.1))**2)))
    sx=[];dx=[];n=26;y0=orloy(x0)
    if y0 is None:return ''
    for i in range(n+1):
        d=l*(i/n)**1.25;h=pr(d);k=math.exp(-d/(l*.12));f=1.6*math.sin(d*.05+g)
        for L,sg in((sx,-1),(dx,1)):x=x0+sg*h+f*(1-k);y=(orloy(x) or y0)-5;L.append((x,(y*k+(y0-5)*(1-k))+d))
    B=sx+dx[::-1];OMG.append(f'<path d="{path([(a+8,b+10) for a,b in B[4:-4]])}" fill="#120a1c" opacity=".6" filter="url(#b0)"/>');o_=f'<path d="{path(B)}" fill="#0d0711" stroke="{INK}" stroke-width="3"/>'
    y=y0-5;return o_+brush([(x0-w*.34,y+l*.16),(x0-w*.12,y+l*.45),(x0-w*.2,y+l*.74),(x0-w*.26,y+l*.84)],w*.17,.3,.35,'#8f77ad',.95)+f'<ellipse cx="{x0-w*.17:.1f}" cy="{y+l*.85:.1f}" rx="{w*.11:.1f}" ry="{w*.17:.1f}" fill="#f6ecff"/><path d="M{x0+w*.38:.1f} {y+l*.74:.1f}Q{x0+w*.42:.1f} {y+l*.92:.1f} {x0+w*.08:.1f} {y+l*.96:.1f}" stroke="#6a5486" stroke-width="{w*.09:.1f}" fill="none" stroke-linecap="round"/>'
gocce=''.join(goccia(*g) for g in((20,60,17),(30,30,12),(112,70,19),(120,34,12),(143,74,19),(135,34,12),(166,40,13),(84,30,12)))
omb=f'<g clip-path="url(#ov)"><path d="{path([(x+18,y+58) for x,y in CS_])}" fill="#1a0c24" opacity=".62" filter="url(#b1)"/>{"".join(OMG)}</g>'
_Q=CAP.P[...,:2].reshape(-1,2);cx_=float((_Q[:,0].max()+_Q[:,0].min())/2);xm_=float(_Q[:,0].max())
LV=[(x-3,float(_Q[np.abs(_Q[:,0]-x)<9][:,1].min())+11) for x in np.linspace(cx_+150,xm_-26,16)]
LUV=brush(LV,7,.35,.25,'#b6f04a',.75)
cappello=f'<path d="{path(CS_)}" fill="{INK}" stroke="{INK}" stroke-width="11" stroke-linejoin="round"/>'+cap+solchi()+contorno()+gocce+LUV
# ═══ cuffie: padiglioni veri (guscio, anello d'ottone, cuscino di pelle consumata)
def padiglione(c,M,k,seme):
    random.seed(seme);z=lambda L:np.repeat(np.array(L,float)[:,None],73,1);s=''
    # cuscino: ciambella di pelle con le grinze
    q=np.linspace(-.4,3.5,26);a=np.linspace(0,6.283,73);cu=Giro((z(78+0*q)+z(27*np.cos(q))*(1+.05*np.sin(11*a)+.04*np.sin(23*a+1)))*k,(z(-34+0*q)+z(24*np.sin(q))*(1+.08*np.sin(13*a)))*k,M,c)
    if cu.N[12,18] @ (cu.P[12,18]-np.array([c[0],c[1],0]))<0:cu.N=-cu.N
    gu=Giro(z([0,14,30,46,58,66,72,84,88,90,90])*k,z([40,39.5,38,34,28,20,14,12,6,-6,-24])*k,M,c)
    if gu.N[2,18,2]<0:gu.N=-gu.N
    OT2=('#ffe08a','#a8702a','#43241a');PEL=('#8a7a86','#2f2632','#0e080f');GUS=('#f6e8c4','#bfa678','#4e3640');OT=('#ffeaa6','#b07c2c','#4a2a18')
    sg=cu.sagoma();s+=f'<path d="{path([(x+12,y+18) for x,y in sg])}" fill="#12060c" opacity=".6" filter="url(#b1)"/><path d="{path(sg)}" fill="{INK}" stroke="{INK}" stroke-width="18" stroke-linejoin="round"/>'+cu.disegna(lambda t,a:(PEL,.03*math.sin(a*13)),lambda t,a:(PEL,-.2))
    s+=''.join(brush([cu.p(.2+.1*q,b+.02*q) for q in range(7)],4,.3,.4,INK,.85) for b in[k_*.37+random.uniform(-.1,.1) for k_ in range(17)] if cu.vede(.5,b)>.1)
    sg=gu.sagoma();s+=f'<path d="{path(sg)}" fill="{INK}" stroke="{INK}" stroke-width="13" stroke-linejoin="round"/>'+gu.disegna(lambda t,a:(OT if .52<t<.72 else OT2 if t<.06 else GUS,0))
    for t,w in((.5,6),(.73,6)):s+=''.join(brush([gu.p(t,b),gu.p(t,b+.14),gu.p(t,b+.29)],w,.01,.01) for b in[k_*.27 for k_ in range(24)] if gu.vede(t,b)>.02)
    S_=[gu.p(.075+.385*(q/64)**.86,1+q/64*15.2) for q in range(65)]
    s+=brush([(x+1.5,y+2.2) for x,y in S_],10,.3,.12,'#43151a',mn=.35)+brush(S_,8.6,.3,.12,'#963a26',mn=.35)
    # smalto scheggiato: sotto esce il metallo, con l'orlo della scheggia che fa ombra
    for r_,b,z_ in((.44,.7,.05),(.40,2.3,.035),(.46,3.9,.045),(.38,5.2,.04),(.47,1.6,.03)):
        P=[gu.p(r_+z_*math.cos(q)*random.uniform(.5,1.2),b+z_*5*math.sin(q)*random.uniform(.6,1.3)) for q in[k_*.7 for k_ in range(9)]];s+=shape([(x-1,y-2) for x,y in P],INK)+shape([(x+1.5,y+2) for x,y in P],'#7a6a78')
    s+=''.join(brush([gu.p(r_,b),gu.p(r_+.05,b+.2),gu.p(r_+.02,b+.4)],2.6,.3,.5,random.choice(('#7a5a4a','#fff6d8')),.8) for r_,b in((.38,1.2),(.42,3.6),(.35,5.1),(.44,.2)))
    a_=gu.p(.0,0);return s+''.join(brush([gu.p(.075,q),gu.p(.075,q+.4),gu.p(.075,q+.85)],5,.01,.01) for q in[k_*.7854 for k_ in range(8)])+brush([gu.p(.05,.6),gu.p(.0,0),gu.p(.05,3.74)],4,.1,.1)
# forcella di metallo dal padiglione all'archetto
def forcella(P):return brush(P,31,.02,.02,mn=1,j=.01)+brush(P,17,.02,.02,'#8f8494',mn=1,j=.01)+brush([(x-3,y-2) for x,y in P],5,.1,.3,'#e9dff0',.95)
cuffie=forcella([(372,930),(318,948),(288,990),(284,1050)])+forcella([(836,930),(890,948),(920,990),(924,1050)])+padiglione((334,1086),rot(-50,0,-46),1.12,5)+padiglione((874,1088),rot(-50,0,44),1.12,6)
# ═══ il cavo: parte dalla cuffia come filo e diventa lombrico
def lombrico():
    P=[(400,1150),(430,1200),(496,1222),(556,1196),(598,1156),(648,1150),(694,1168),(728,1150),(730,1106),(700,1076)];Q=cr(P,False,22);N=len(Q);s='';W=lambda t:(17+20*min(1,t*2.2))*(1 if t<.72 else 1-.42*((t-.72)/.28))*(1 if t<.95 else math.sqrt(max(.02,1-((t-.95)/.05)**2)))
    nor=lambda i:(lambda dx,dy,h:(-dy/h,dx/h))(*(lambda a,b:(b[0]-a[0],b[1]-a[1],math.hypot(b[0]-a[0],b[1]-a[1]) or 1))(Q[max(0,i-1)],Q[min(N-1,i+1)]))
    B=[(Q[i][0]+nor(i)[0]*W(i/(N-1))/2,Q[i][1]+nor(i)[1]*W(i/(N-1))/2) for i in range(N)];C=[(Q[i][0]-nor(i)[0]*W(i/(N-1))/2,Q[i][1]-nor(i)[1]*W(i/(N-1))/2) for i in range(N)]
    e=Q[-1];d=(e[0]-Q[-4][0],e[1]-Q[-4][1]);h=math.hypot(*d);D=B+C[::-1];s+=f'<path d="{path([(x+7,y+13) for x,y in D])}" fill="#12060c" opacity=".6" filter="url(#b0)"/><path d="{path(D)}" fill="{INK}" stroke="{INK}" stroke-width="13" stroke-linejoin="round"/>'
    PL=('#f3b0a0','#a8564e','#451a2a');CL=('#ffd2a8','#c97a52','#5a2a26');FL=('#7a6c80','#2f2632','#0e080f')
    for i in range(N-1):
        t=i/(N-1);p=FL if t<.10 else tra(FL,PL,(t-.10)/.14) if t<.24 else CL if .60<t<.72 else PL
        for k in range(7):
            a,b=-1+k*2/7,-1+(k+1.4)*2/7;m=(a+b)/2;n=nor(i);l=.42+.55*(m*n[0]*LU[0]+m*n[1]*LU[1]+math.sqrt(max(0,1-m*m))*LU[2])+(.07*math.sin(i*1.35) if t>.2 else .05*math.sin(i*2.4));j=min(N-1,i+1);n2=nor(j);w,w2=W(t)/2,W(j/(N-1))/2;e=1.25
            q=[(Q[i][0]+n[0]*w*a,Q[i][1]+n[1]*w*a),(Q[j][0]+(Q[j][0]-Q[i][0])*.25+n2[0]*w2*a,Q[j][1]+(Q[j][1]-Q[i][1])*.25+n2[1]*w2*a),(Q[j][0]+(Q[j][0]-Q[i][0])*.25+n2[0]*w2*min(1,b),Q[j][1]+(Q[j][1]-Q[i][1])*.25+n2[1]*w2*min(1,b)),(Q[i][0]+n[0]*w*min(1,b),Q[i][1]+n[1]*w*min(1,b))];s+=f'<path d="{path(q)}" fill="{tinta(p,max(0,min(1,l)))}"/>'
    for i in range(int(N*.2),N-3,4):
        if .60<i/(N-1)<.72:continue
        n=nor(i);w=W(i/(N-1))/2;s+=brush([(Q[i][0]+n[0]*w*.96,Q[i][1]+n[1]*w*.96),(Q[i][0]+(Q[i+1][0]-Q[i][0])*1.2,Q[i][1]+(Q[i+1][1]-Q[i][1])*1.2),(Q[i][0]-n[0]*w*.96,Q[i][1]-n[1]*w*.96)],3,.2,.3,INK,.75)
    return s
DEF='<filter id="b0" x="-60%" y="-60%" width="220%" height="220%"><feGaussianBlur stdDeviation="5"/></filter><filter id="b1" x="-60%" y="-60%" width="220%" height="220%"><feGaussianBlur stdDeviation="11"/></filter><filter id="b2" x="-60%" y="-60%" width="220%" height="220%"><feGaussianBlur stdDeviation="22"/></filter><filter id="b3" x="-60%" y="-60%" width="220%" height="220%"><feGaussianBlur stdDeviation="9"/></filter><filter id="b4" x="-60%" y="-60%" width="220%" height="220%"><feGaussianBlur stdDeviation="8"/></filter><filter id="b5" x="-60%" y="-60%" width="220%" height="220%"><feGaussianBlur stdDeviation="3"/></filter><linearGradient id="lente" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#3a2248"/><stop offset=".4" stop-color="#8a4f6c"/><stop offset="1" stop-color="#e8a865"/></linearGradient>'
DEF+=f'<clipPath id="ov"><path d="{path(VQ)}" transform="translate(601 700) scale(1.13 1.09) translate(-601 -706)"/>{"".join(f'<path d="{path(b)}"/>' for b in CIU)}</clipPath>'
VT='<g transform="translate(601 700) scale(1.13 1.09) translate(-601 -706)">'
corpo=archetto()+dietro+raso()+collo+colli+davanti+VT+viso+barba()+occhiali()+'</g>'+omb+cappello+cuffie+lombrico()
open('strati/micelio.svg','w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 1200" width="1200" height="1200"><defs>{DEF}</defs><g transform="translate(42 42) scale(.93)">{corpo}</g></svg>')
