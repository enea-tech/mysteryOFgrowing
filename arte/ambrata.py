# L'ambra del Professor Resina colata su una pianta pronta della Tana. Un manto solo, che segue i fiori e finisce in gocce: dentro si vede ancora la pianta.
# Parte dal disegno gia' finito (le piante stanno in assets), cosi' il manto ha la stessa sagoma e lo stesso posto nel vaso
import sys,os
from resina import *
from resina import _n
CASA=os.environ.get('PIANTE',os.path.join(os.path.dirname(os.path.abspath(__file__)),'../assets/orto/scena/'))
# yL = fin dove arriva il manto; gocce = (x, da dove, quanto scende, raggio); via = pezzi staccati da lasciare fuori
P_={'comune':dict(yL=640,g=[(196,560,150,17),(300,640,170,22),(392,660,96,15),(470,640,236,25),(590,660,150,19),(676,650,250,24),(772,640,120,17),(880,600,196,21),(980,560,110,15)],b=[(420,470,9),(640,300,7),(700,520,11),(560,610,8),(300,560,7),(840,520,8),(610,180,6)]),
 'dente':dict(yL=520,g=[(398,440,120,17),(478,500,176,21),(566,530,250,23),(640,540,196,18),(716,490,140,20),(806,410,120,16)],b=[(520,230,8),(700,420,10),(440,380,8),(620,560,6),(760,260,7)],via=lambda:sm(880,850,XX)),
 'capel':dict(yL=690,g=[(230,470,150,17),(420,380,70,14),(500,690,120,20),(586,720,96,17),(664,700,130,20),(860,480,176,18),(900,330,90,14)],b=[(560,480,8),(620,620,9),(420,140,7),(560,130,8),(820,170,7)],via=lambda:1-sm(300,260,XX)*sm(260,220,YY)),
 'orecchio':dict(yL=640,g=[(170,520,150,18),(270,600,110,17),(430,640,150,21),(538,660,110,16),(690,640,190,22),(820,560,120,18),(960,560,170,19)],b=[(480,300,10),(620,260,7),(860,330,9),(260,360,8),(560,520,8),(740,470,7)])}
def trasparente(H,m,D,seme,bolle,vela,yL):   # come la vernice del Professore, ma il mezzo resta chiaro: china solo sull'orlo, colore pieno dove l'ambra e' spessa o gira via
    nz=normali(sfoca(H,2))[2];o=np.clip((.88-nz)/.5,0,1);fi=sm(2,30,-D);v=np.clip(.35+.36*rm_(34,seme)+.14*rm_(10,seme+1),0,1)
    p=fondi(('#ffe07c','#eb961c','#7a2c14'),AR,np.clip(o*.55+(1-fi)*.30+v*.22,0,1));C,sp=ambra(H,p,luce=.50,brace=.95,seme=seme,viola=.24)
    c=(fi*(1-o))[...,None];C=C*(1-c*.72)+esa('#dd7a0c')*c*.72;vela=vela+.45*sm(yL-50,yL+30,YY)   # il mezzo scalda i colori della pianta senza sbiancarli; nelle gocce l'ambra e' piena
    f=(1-sm(.60,.95,sfoca(m,1.6)))[...,None]*.85;C=C*(1-f)+esa('#2a0b12')*f
    a=m*np.clip(vela*(.80+.45*v)+o*.62+(1-fi)*.62,0,.97)
    k=sfoca(m,5.6);k=k+.35*(np.pad(k,((2,0),(2,0)),mode='edge')[:N,:N]-k);w=np.clip(.16+.05*rm_(26,seme),.05,.3);fu=np.clip(1-sm(3,9,-D),0,1)
    om=np.clip(sfoca(np.roll(m,(13,7),(0,1)),8)*.62,0,1)*np.clip(1-m*fi*1.2,0,1)
    return tinta_('#0c0514',om)+tinta_('#240a12',np.clip((k-w)*8,0,1)*fu)+immagine(C,a)+''.join(bolla(*b) for b in bolle)+lucido(sp*1.05,m)
def ambrata(n):
    q=P_[n];im=Image.open(CASA+'pianta-'+n+'.webp').convert('RGBA').resize((N,N),Image.LANCZOS);a=np.asarray(im,np.float32)/255;A=np.clip((a[...,3]-.5)*3+.5,0,1);L=(a[...,:3]*[.3,.6,.1]).sum(-1)*A
    s=dict(comune=1,dente=2,capel=3,orecchio=4)[n]*31+900
    if 'via' in q:A=A*q['via']()
    M=A*sm(26,-26,YY-q['yL']-rm_(70,s)*26);b=sfoca(M,16);D=(.36-b)*16*2.5+rm_(40,s+1)*2.5
    for x,y,l,r in q['g']:D=fuso(D,colata([(x,y),(x+4,y+l*.5),(x-2,y+l)],r*1.25,r*.52,r*.62),24)
    H,m=velo(D,54,900,s+2,sfoca(L,5)*26+sfoca(L,14)*20)
    return trasparente(H,m,D,s+3,q['b'],.34,q['yL'])
def una(n):random.seed(4040);_n[0]=190000;scrivi('ambra-'+n,ambrata(n))
def salva():   # stesso ritaglio delle piante: nel gioco ci si appoggia sopra
    for n in P_:Image.open(f'strati/ambra-{n}.png').convert('RGBA').resize((600,600),Image.LANCZOS).save(os.path.join(os.environ.get('USCITA','scena/img/'),f'ambra-{n}.webp'),quality=86,method=6)
if __name__=='__main__':
    from multiprocessing import Pool
    if sys.argv[1:]==['salva']:salva()
    else:
        with Pool(4) as p:p.map(una,sys.argv[1:] or list(P_),1)
