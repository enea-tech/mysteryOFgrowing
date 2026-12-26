# espressioni dei quattro della Palude. Due passi:
#   python3 espr_p.py nome          -> strati/nome.svg e strati/nome-{chiusi,contento,duro}.svg: le palpebre sono ridisegnate, il resto e' lo stesso
#   (strati.js e lotto.py)
#   python3 espr_p.py volto nome    -> fin/nome-{parla,contento,duro}.png: bocca, guance e fronte si muovono con la loro pelle, inchiostro compreso
import sys,os,math,pickle,importlib,shutil
import numpy as np
from PIL import Image
from PIL.PngImagePlugin import PngInfo
sys.path.insert(0,'.')
# quale pezzo rifare, come si chiama la palpebra; per ogni faccia: quanto cala quella di sopra, quanto sale quella di sotto, quanto si aggrotta
VISI={'remo':(5,'palp',dict(chiusi=(.95,0,0),contento=(.16,.42,0),duro=(.20,.12,.30))),
 'ottavio':(8,'palp',dict(chiusi=(.95,0,0),contento=(.10,.34,0),duro=(.16,.16,.26))),
 'zanzara':(14,'palz',dict(chiusi=(.95,0,0),contento=(.08,.30,0),duro=(.18,.14,.26))),
 'ilpalombaro':(4,'palz',dict(chiusi=(.95,0,0),contento=(.06,.36,0),duro=(.16,.14,.28)))}
def palpebra(base,c,g,ira):
    def f(o,*a,**k):
        su,gi=base(o,*a,**k);gr=gi[::-1];h=o[2];S,G=[su[0]],[gr[0]]
        for i in range(1,len(su)-1):
            (x,y),(x2,y2)=su[i],gr[i];y+=ira*h*(.62,.30,.04)[i-1];y=min(y,y2-3);d=y2-y;S.append((x+(x2-x)*c*.5,y+d*c));G.append((x2,y2-d*g))
        S.append(su[-1]);G.append(gr[-1]);return S,G[::-1]
    return f
def pezzo_(q):
    n,k,v=q;m=importlib.import_module(n)
    if v:i,f,V=VISI[n];setattr(m,f,palpebra(getattr(m,f),*V[v]))
    return m.fai(k)
def disegna(n):
    from multiprocessing import Pool
    m=importlib.import_module(n);i,_,V=VISI[n];c=f'{n}.pk';r=pickle.load(open(c,'rb')) if os.path.exists(c) else {}
    L=[(n,k,'') for k in getattr(m,'ORDINE',range(len(m.PEZZI))) if k not in r]+[(n,i,v) for v in V]
    with Pool(int(os.environ.get('MANI',4)),maxtasksperchild=1) as p:R=p.map(pezzo_,L,1)
    for (_,k,v),s in zip(L,R):
        if not v:r[k]=s
    for v in ('',*V):
        q=dict(r)
        if v:q[i]=next(s for (_,k,w),s in zip(L,R) if w==v)
        m.scrivi(n+('-'+v if v else ''),''.join(q[k] for k in sorted(q)))
# ── il volto si muove
gira=lambda P,a,cx,cy:[(cx+(x-cx)*math.cos(a)-(y-cy)*math.sin(a),cy+(x-cx)*math.sin(a)+(y-cy)*math.cos(a)) for x,y in P]
def campo(YX,B):   # ogni spinta: centro, raggi, di quanto. Torna lo spostamento punto per punto
    Y,X=YX;dx=np.zeros_like(X);dy=dx.copy()
    for x,y,rx,ry,a,b in B:w=np.exp(-(((X-x)/rx)**2+((Y-y)/ry)**2)**1.25);dx+=a*w;dy+=b*w
    return dx,dy
def preleva(A,X,Y):
    H,W=A.shape[:2];X=np.clip(X,0,W-1.001);Y=np.clip(Y,0,H-1.001);x=X.astype(int);y=Y.astype(int);u=(X-x)[...,None];v=(Y-y)[...,None];return (A[y,x]*(1-u)+A[y,x+1]*u)*(1-v)+(A[y+1,x]*(1-u)+A[y+1,x+1]*u)*v
def muovi(A,B):
    H,W=A.shape[:2];Y,X=np.mgrid[0:H,0:W].astype(np.float32);sx,sy=X,Y
    for _ in range(4):dx,dy=campo((sy,sx),B);sx=X-dx;sy=Y-dy
    return preleva(A,sx,sy)
S_=lambda a,b,x:(lambda t:t*t*(3-2*t))(np.clip((x-a)/(b-a),0,1))
def apri(A,BOC,D,L,su,dentro):   # la bocca si apre: di sotto scende la mandibola, di sopra il labbro sale appena; in mezzo si vede dentro
    from resina import cr
    H,W=A.shape[:2];Y,X=np.mgrid[0:H,0:W].astype(np.float32);Q=sorted(cr(BOC,False,20));xs=np.array([q[0] for q in Q]);ys=np.array([q[1] for q in Q]);b=np.interp(X,xs,ys);x0,x1=xs[0],xs[-1];t=np.clip((X-(x0+x1)/2)/((x1-x0)/2*.90),-1,1);w=(1-t*t)**.62;d=D*w;u=su*w
    k=lambda z:np.clip(1-z/L,0,1)**1.35;s=Y-d
    for _ in range(6):s=Y-d*k(np.maximum(s-b,0))
    r=Y+u
    for _ in range(6):r=Y+u*k(np.maximum(b-r,0)*1.7)
    sotto=Y>=b+d*.999;sopra=Y<=b-u*.999;R=preleva(A,X,np.where(sotto,s,np.where(sopra,r,Y)))
    m=np.clip(np.minimum(Y-(b-u),(b+d)-Y)+.5,0,1)*(w>.02);z=np.clip((Y-(b-u))/np.maximum(d+u,1),-.2,1.2);C=dentro(X,Y,b-u,b+d,z,t);R[...,:3]=R[...,:3]*(1-m[...,None])+C*255*m[...,None];R[...,3]=np.maximum(R[...,3],255*m);return R
esa=lambda c:np.array([int(c[i:i+2],16) for i in(1,3,5)],np.float32)/255
def gola_(X,Y,a,b,z,t,buio='#12040c',carne='#5c1622',lingua='#a83a46',lu=.62,px=0.):   # buio in alto, la lingua in fondo, un filo di bagnato
    h=np.maximum(b-a,1);C=np.ones(X.shape+(3,),np.float32)*esa(buio);C+=(esa(carne)-C)*(S_(.25,1.05,z)*.8)[...,None];l=S_(lu,lu+.22,z+.30*(1-(np.clip(t-px,-1,1)/.72)**2)-.30)*(np.abs(t-px)<.80);C+=(esa(lingua)-C)*(l*.85)[...,None];C*=(1-.45*np.exp(-((t-px)/.05)**2)*l)[...,None];g=np.exp(-((z-.80)/.07)**2-((t-px+.24)/.16)**2)*l;C=1-(1-C)*(1-g[...,None]*.55*np.array([1,.8,.74],np.float32));C*=(1-.6*np.exp(-np.maximum(0,Y-a)/(h*.30)))[...,None];return C
def denti(X,Y,C,L,giu,col=('#e6dcae','#8a7446')):   # aguzzi o storti, ognuno con la sua ombra. L: (centro, mezza larghezza, lunghezza, storto)
    for x,w,l,k in L:
        v=(Y-giu)*np.sign(l)/abs(l);u=(X-x-k*v)/np.maximum(w*(1-np.clip(v,0,1)**1.4),.4);m=np.clip((1-np.abs(u))*w*.8,0,1)*(v>-.4)*(v<1);o=np.clip((1.45-np.abs(u))*w*.6,0,1)*(v<1.16)*(v>-.4);C=C*(1-o[...,None]*.85)+esa('#0c040a')*(o*.85)[...,None];c=esa(col[0])*(1-np.clip(.30+.45*u+.35*(1-np.clip(v,0,1)),0,1))[...,None]+esa(col[1])*np.clip(.30+.45*u+.35*(1-np.clip(v,0,1)),0,1)[...,None];C=C*(1-m[...,None])+c*m[...,None]
    return C
def volto(n):
    m=importlib.import_module(n);os.makedirs('volti',exist_ok=True)
    for v in('contento','duro'):   # si parte sempre dal disegno fermo, tenuto da parte: rilanciare non deforma due volte
        f=f'fin/{n}-{v}.png'
        if Image.open(f).info.get('volto')!='mosso':shutil.copy(f,f'volti/{n}-{v}.png')
    A=lambda v:np.asarray(Image.open(f'volti/{n}{v}.png' if v else f'fin/{n}.png').convert('RGBA'),np.float32);segno=PngInfo();segno.add_text('volto','mosso')
    def pre(a):q=a.copy();q[...,:3]*=q[...,3:]/255;return q   # colori gia' moltiplicati per l'opacita': niente aloni ai bordi
    def scrive(a,v):al=np.maximum(a[...,3:],1e-3);q=a.copy();q[...,:3]=np.where(a[...,3:]>.5,a[...,:3]*255/al,0);Image.fromarray(np.clip(q,0,255).round().astype('uint8'),'RGBA').save(f'fin/{n}-{v}.png',pnginfo=segno)
    if n=='remo':
        def dentro(X,Y,a,b,z,t):
            C=gola_(X,Y,a,b,z,t,'#14050c','#6c1f1c','#b4504a',.50);x,y=560,float(np.interp(560,X[0],b[0]))-13;r=np.hypot((X-x)/21,(Y-y)/9);C=C*(1-.7*S_(1.5,.9,np.hypot((X-x-2)/22,(Y-y-4)/9.5))[...,None]);mo=S_(1.04,.96,r)[...,None];c=esa('#f0c860')*(.62+.45*np.clip(-(X-x)/30-(Y-y)/14+.3,0,1))[...,None]*(1-.35*np.exp(-((r-.72)/.07)**2))[...,None];return C*(1-mo)+c*mo   # la moneta, sulla lingua
        scrive(apri(pre(A('')),m.BOC,34,112,7,dentro),'parla')
        scrive(muovi(pre(A('-contento')),[(300,712,86,62,-6,-34),(896,712,86,62,6,-34),(420,672,120,46,0,-6),(776,672,120,46,0,-6),(598,660,140,40,0,9),(330,612,90,60,0,-13),(866,612,90,60,0,-13)]),'contento')
        scrive(muovi(pre(A('-duro')),[(306,712,80,56,4,13),(890,712,80,56,-4,13),(598,652,150,40,0,-5),(470,352,90,40,14,15),(726,350,90,40,-14,15),(598,360,60,60,0,6)]),'duro')
    if n=='ottavio':
        def dentro(X,Y,a,b,z,t):
            C=gola_(X,Y,a,b,z,t,'#10050c','#54161c','#96404a',.56);C=denti(X,Y,C,[(482,7,13,1),(499,8,15,-1),(517,8,14,0),(534,6.5,11,2)],a-1);return denti(X,Y,C,[(492,6,-9,1),(526,6,-8,-1)],b+1)
        scrive(apri(pre(A('')),m.BOC,30,100,5,dentro),'parla')
        scrive(muovi(pre(A('-contento')),[(426,690,46,40,-7,-20),(596,688,46,40,7,-20),(511,672,60,26,0,7),(386,590,50,50,-2,-10),(636,590,50,50,2,-10)]),'contento')
        scrive(muovi(pre(A('-duro')),[(428,690,44,34,4,10),(594,688,44,34,-4,10),(511,666,50,26,0,-4),(446,300,74,30,14,14),(580,298,74,30,-14,14)]),'duro')
    if n=='zanzara':   # non ha bocca, solo rossetto: quando parla vibra la proboscide e le sopracciglia vanno su
        a=pre(A(''));scrive(muovi(a,[(556,652,62,56,10,-7),(600,590,50,40,2,-5),(500,440,70,26,0,-5),(700,434,70,26,0,-8),(612,706,44,22,0,4)]),'parla')
        scrive(muovi(pre(A('-contento')),[(580,706,26,20,-6,-7),(648,706,26,20,6,-7),(612,712,24,18,0,3),(500,414,74,32,-3,-11),(712,404,74,32,3,-14),(486,566,44,44,0,-7),(724,566,44,44,0,-7)]),'contento')
        scrive(muovi(pre(A('-duro')),[(536,424,52,28,10,17),(676,418,52,28,-10,17),(470,404,46,28,0,-4),(742,396,46,28,0,-4),(582,707,24,18,3,4),(646,707,24,18,-3,4)]),'duro')
    if n=='ilpalombaro':
        g=math.radians(m.INC);G=lambda P:gira(P,g,600,480);J=lambda L:[(*G([(x,y)])[0],a,b,c,d) for x,y,a,b,c,d in L]
        def dentro(X,Y,a,b,z,t):
            C=gola_(X,Y,a,b,z,t,'#08080e','#3e1a2c','#7c4660',.62);C=denti(X,Y,C,[(566+k*11.5+(k%3),3.6,(15,11,17,10,14,18,9)[k],(1,-1,2,0,-2,1,-1)[k]) for k in range(7)],a-1,('#e2e6c4','#6c7a5c'));return denti(X,Y,C,[(572+k*12.5,3.4,-(10,13,8,14,9)[k],(1,-1,0,1,-1)[k]) for k in range(5)],b+1,('#d2d8b4','#5c6a50'))
        scrive(apri(pre(A('')),G(m.BOC),27,62,5,dentro),'parla')
        scrive(muovi(pre(A('-contento')),J([(536,629,32,28,-5,-16),(664,630,30,26,4,-16),(600,616,44,20,0,3),(500,566,44,36,0,-6),(700,562,36,30,0,-6)])),'contento')
        scrive(muovi(pre(A('-duro')),J([(534,630,34,28,3,7),(666,631,34,28,-3,7),(556,416,44,26,9,15),(646,416,44,26,-9,15),(600,430,24,34,0,6)])),'duro')
if __name__=='__main__':
    if sys.argv[1]=='volto':volto(sys.argv[2])
    else:disegna(sys.argv[1])
