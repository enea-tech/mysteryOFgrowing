# Espressioni dei quattro della Luna. Due passi, come per la Palude:
#   python3 espr_l.py nome          -> strati/nome-{chiusi,contento,duro}.svg: si rifanno solo gli occhi, il resto viene da nome.pk
#   (strati.js, poi le png in fin/)
#   python3 espr_l.py volto nome    -> fin/nome-{parla,contento,duro}.png: bocca, guance e fronte si muovono con la loro pelle
import sys,os,math,pickle,importlib
from multiprocessing import Pool
sys.path.insert(0,'.')
VISI={'cosimo':(('occhi',),dict(chiusi=(.95,0,0),contento=(.03,.22,0),duro=(.09,.08,.17))),
 'eclissi':(('occhio',),dict(chiusi=(.95,0,0),contento=(.03,.22,0),duro=(.12,.06,.19))),
 'plenilunio':(('occhi',),dict(chiusi=(.95,0,0),contento=(.02,.20,0),duro=(.08,.07,.20))),
 'sarta':(('occhio_s','occhio_d'),dict(chiusi=(.95,0,0),contento=(.03,.20,0),duro=(.12,.06,.20)))}
def pezzo(q):
    n,k,v=q;import palpebre;palpebre.APRE[:]=VISI[n][1][v];return importlib.import_module(n).fai(k)
def disegna(n):
    m=importlib.import_module(n);C=pickle.load(open(n+'.pk','rb'));K,V=VISI[n];L=[(n,k,v) for v in V for k in K]
    with Pool(int(os.environ.get('MANI',4)),maxtasksperchild=1) as p:R=dict(zip(L,p.map(pezzo,L,1)))
    for v in V:m.salva(f'strati/{n}-{v}.svg',1200,1200,''.join(R.get((n,k,v),C[k]) for k in m.PEZZI))
def fila(X,Y,C,x0,x1,n,su,L,col):   # denti da persona: squadrati, in ombra sotto il labbro, piu' corti verso i lati
    import numpy as np;from espr_p import esa
    u=(X-x0)/(x1-x0);k=np.clip(u*n,0,n-.001);f=k-np.floor(k)-.5;c=(np.floor(k)+.5)/n*2-1;h=L*(1-.42*c*c)*(1+.10*np.sin(np.floor(k)*2.3));v=(Y-su)/h;w=(x1-x0)/n
    m=np.clip((.46-np.abs(f)-.12*np.clip(v-.7,0,1)**2*4)*w,0,1)*np.clip((1-v)*h*.9,0,1)*(v>-1)*(u>0)*(u<1);o=np.clip((1.25-v)*h*.4,0,1)*(u>0)*(u<1)*.6;C=C*(1-o[...,None]);q=np.clip(.62-.55*v+.5*np.abs(f)+.35*np.abs(c),0,1)[...,None];return C*(1-m[...,None])+(esa(col[0])*(1-q)+esa(col[1])*q)*m[...,None]
def volto(n):   # le spinte sono date sulla testa dritta: centro, raggi, di quanto
    import numpy as np;from PIL import Image;import espr_p as e
    m=importlib.import_module(n);px,py=getattr(m,'PV',(600,660));g=math.radians(m.INC);G=lambda P:e.gira(P,g,px,py);J=lambda L:[(*G([(x,y)])[0],a,b,c,d) for x,y,a,b,c,d in L]
    def leggi(v):q=np.asarray(Image.open(f'strati/{n}{v}.png').convert('RGBA'),np.float32).copy();q[...,:3]*=q[...,3:]/255;return q
    def scrive(a,v):al=np.maximum(a[...,3:],1e-3);q=a.copy();q[...,:3]=np.where(a[...,3:]>.5,a[...,:3]*255/al,0);Image.fromarray(np.clip(q,0,255).round().astype('uint8'),'RGBA').save(f'fin/{n}-{v}.png')
    A=leggi('')
    if n=='cosimo':   # dentro la bocca non c'e' lingua: solo buio e qualche stalattite
        def dentro(X,Y,a,b,z,t):
            C=e.gola_(X,Y,a,b,z,t,'#0a0610','#3a1c22','#6a4040',.80);C=e.denti(X,Y,C,[(556,8,15,1),(574,7,11,-1),(612,8,17,1),(632,6.5,10,0),(650,6,12,-1)],a-1,('#cfc8b4','#6a5e52'));return e.denti(X,Y,C,[(584,7,-12,1),(602,6,-9,0),(640,6,-10,-1)],b+1,('#b8b09c','#5a5048'))
        P=e.apri(A,G(m.BOC),30,120,5,dentro);co=[(526,556,40,36,-5,-17),(678,560,40,36,5,-17),(602,540,56,22,0,4),(470,470,54,46,0,-7),(734,470,54,46,0,-7)];du=[(528,556,38,30,3,7),(676,560,38,30,-3,7),(546,300,60,30,11,12),(652,300,60,30,-11,12),(600,322,36,40,0,5)]
    if n=='eclissi':
        def dentro(X,Y,a,b,z,t):C=e.gola_(X,Y,a,b,z,t,'#0a0412','#4a1226','#8a2c44',.66);return fila(X,Y,C,574,640,7,a-2,8.5,('#dcd6cc','#7c7486'))
        P=e.apri(A,G(m.BOC),19,58,4,dentro);co=[(552,566,28,26,-4,-13),(662,566,28,26,4,-13),(607,560,44,18,0,3),(520,500,40,34,0,-5)];du=[(556,566,26,24,3,5),(658,566,26,24,-3,5),(560,330,46,26,9,12),(607,556,40,16,0,-2)]
    if n=='plenilunio':   # la luna non la lascia mai: parla con lei tra i denti, la mandibola scende appena e le sopracciglia vanno su
        P=e.muovi(A,J([(600,806,150,58,0,13),(452,716,44,40,-5,3),(750,716,44,40,5,3),(484,330,60,26,0,-9),(716,330,60,26,0,-9),(600,560,70,40,0,-5)]));co=[(448,664,46,44,-7,-15),(752,664,46,44,7,-15),(478,334,60,26,-2,-9),(722,334,60,26,2,-9),(600,560,70,40,0,-4)];du=[(450,650,46,40,5,8),(750,650,46,40,-5,8),(528,330,52,28,13,17),(672,330,52,28,-13,17),(600,350,32,34,0,6)]
    if n=='sarta':   # gli spilli restano sul labbro di sotto, e scendono con lui
        def dentro(X,Y,a,b,z,t):C=e.gola_(X,Y,a,b,z,t,'#0a0410','#3c1424','#7c3444',.70);return fila(X,Y,C,560,624,7,a-2,7.5,('#d8d2c2','#7a7266'))
        P=e.apri(A,G(m.BOC),18,56,4,dentro);co=[(526,620,19,24,-3,-11),(655,623,28,28,4,-13),(593,612,46,18,0,3),(486,540,42,34,0,-6),(692,540,42,34,0,-6)];du=[(536,624,26,24,3,6),(651,623,26,24,-3,6),(556,362,46,24,9,13),(632,362,46,24,-9,13)]
    scrive(P,'parla');scrive(e.muovi(leggi('-contento'),J(co)),'contento');scrive(e.muovi(leggi('-duro'),J(du)),'duro')
    Image.open(f'strati/{n}-chiusi.png').save(f'fin/{n}-chiusi.png')
if __name__=='__main__':
    if sys.argv[1]=='volto':volto(sys.argv[2])
    else:disegna(sys.argv[1])
