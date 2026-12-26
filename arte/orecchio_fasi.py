# Le eta' dell'Orecchio d'Elefante. Non e' un cucciolo che cresce: e' un morto gia' grande che esce un po' alla volta. Il teschio, le crepe e l'occhio sono sempre gli stessi.
# 1: la terra si spacca e spuntano le dita. 2: affiora il cranio, con l'occhio che guarda, e la zampa afferra l'orlo. 3: il teschio e' fuori, le orecchie sono ancora chiuse e la punta della proboscide sbuca da un'altra parte.
# 4: le orecchie si aprono e le zanne sono corte e scure. Poi l'adulta (orecchio.py): le zanne lunghe e bianche sono il raccolto
import orecchio as K
from orecchio import *
from capelvenere import _n
def prendi(A,X,Y):   # legge A nei punti X,Y, tra un pixel e l'altro
    X,Y=np.clip(X,0,N-1.01),np.clip(Y,0,N-1.01);i,j=Y.astype(int),X.astype(int);f,g=Y-i,X-j
    if A.ndim==3:f,g=f[...,None],g[...,None]
    return A[i,j]*(1-f)*(1-g)+A[i,j+1]*(1-f)*g+A[i+1,j]*f*(1-g)+A[i+1,j+1]*f*g
class Chiuso:
    """un orecchio chiuso a ventaglio: vicino al buco e' fermo, piu' fuori gli spicchi si stringono attorno alla direzione th0 e si piegano"""
    def __init__(s,q,th0,chiude,corto,curva=0.):
        s.q,s.o=q,q['o'];s.a,s.k,s.c,s.b=math.radians(th0),chiude,corto,math.radians(curva);s.R=np.linspace(0,900,1801);s.R1=s.R*(1+(corto-1)*sm(20,190,s.R))
    def ce(s,r):return s.a+s.b*sm(110,420,r)
    def ka(s,r):return 1+(s.k-1)*sm(8,130,r)
    def va(s,p):   # da aperto a chiuso, in coordinate del foglio
        o=s.o;X,Y=(p[0]-o.O[0])/o.z,(p[1]-o.O[1])/o.z;u,v=(X*o.c+Y*o.s)*o.sx,-X*o.s+Y*o.c;r=math.hypot(u,v);d=(math.atan2(v,u)-s.a+math.pi)%(2*math.pi)-math.pi;t=float(s.ce(r))+d*float(s.ka(r));r=float(np.interp(r,s.R,s.R1));return o.T(math.cos(t)*r,math.sin(t)*r)
    def piega(s):
        o=s.o;q=dict(s.q);S=0
        for dx,dy in((-.25,-.25),(.25,-.25),(-.25,.25),(.25,.25)):
            X,Y=(XX+dx-o.O[0])/o.z,(YY+dy-o.O[1])/o.z;u,v=(X*o.c+Y*o.s)*o.sx,-X*o.s+Y*o.c;r=np.interp(np.hypot(u,v),s.R1,s.R);d=(np.arctan2(v,u)-s.ce(r)+math.pi)%(2*math.pi)-math.pi;d=d/s.ka(r);ok=np.abs(d)<math.pi;t=s.a+d;x,y=np.cos(t)*r*o.sx*o.z,np.sin(t)*r*o.z;x,y=o.O[0]+x*o.c-y*o.s,o.O[1]+x*o.s+y*o.c
            L=[prendi(np.where(s.q['m']>.02,s.q['H'],0),x,y),prendi(s.q['m'],x,y)*ok]+[prendi(np.asarray(z,np.float32),x,y) for z in s.q['p']];S=[a+b/4 for a,b in zip(S,L)] if S else [b/4 for b in L]
        fa=np.interp(np.degrees(t-o.gira(r)),NER,range(len(NER)));pi=np.abs((fa+.5)%2-1);g=(1-s.k)*sm(80,240,r);H=S[0]*(1-.35*g)+g*(52*sm(0,1,pi)-22);m=np.clip(sfoca(S[1],.8)*1.7-.35,0,1);b=np.clip(g*sm(.36,.0,pi)*1.1,0,1)
        q['H'],q['m'],q['p']=H,m,fondi(S[2:],('#4a2238','#200c1e','#0c0410'),b*.75);return q
    def china(s,seme):   # la stessa china dell'orecchio aperto, portata sul ventaglio chiuso
        b0=K.brush;K.brush=lambda P,w,*k:b0([s.va(p) for p in P],w*.92,*k)
        try:return china_o(s.q,seme)
        finally:K.brush=b0
def testa(a,b,L):   # teschio e orecchie, nelle coordinate dell'adulta; sotto L c'e' la terra
    L=min(L,800)
    qa,qb=a.piega(),b.piega();_n[0]+=5000;q=teschio(qa,qb);H,m,p=q['H'],q['m'],q['p'];n=rm_(18,995);Hs=sfoca(riempi(H,m,3),.55);C=orlo(luci(Hs,p,base=.355,forza=.83,cavo=.050,bagno=.20+.5*q['E'],luc=20,viola=.18,seme=991,scuro=.22*sm(700,800,YY)*q['mh']),m,1,1.4);al=np.clip(sfoca(m,1)*1.25-.12,0,1)
    s=tinta_(INK,contorno_k(m,10,62))+immagine(C,al)+a.china(811)+b.china(861)+china_t(q);sp=np.clip(sm(L-86,L-6,YY+15*n+6*rm_(6,996))*q['mh'],0,1);q['C'],q['al']=C,al
    return s+tinta_('#3a2018',sp*.62)+tinta_('#120709',np.clip(sm(L-34,L+4,YY+7*n)*q['mh'],0,1)*.75),q
def labbro(q,zs,zm,x,y):   # la zanna esce dal suo foro: l'orlo d'osso le torna davanti (come nell'adulta)
    n_=rm_(7,931);k=q['m']*q['mh']*np.clip((y+3-24*((XX-x-(YY-y)*.10)/54)**2+2.6*n_-YY)*.8+.5,0,1)*(YY>y-130);return sotto(zm,q['mh'],8,12,9,.7)+zs+ombra(k,0,9,6,.85,np.clip(zm*(1-k),0,1))+tinta_(INK,contorno_k(k,5,67)*np.clip(sfoca(zm,2)*2,0,1)*(YY>y-40))+immagine(q['C'],k*q['al'])
def campanello(a):   # l'aveva gia' addosso
    x,y=a.va(a.o.T(34,206));y-=6;return foro(x,y,4)+anello(x-1,y+22,21,5.4,845,rot=-4,sch=.74)+sonaglio(x,y+56,14,847)
def spunta(s,L,X):   # la proboscide passa sotto terra e sbuca piu' in la': sotto L si vede solo a destra di X
    _n[0]+=1;return f'<clipPath id="sp{_n[0]}"><path d="M0 -200H1200V1200H{X}V{L}H0Z"/></clipPath><g clip-path="url(#sp{_n[0]})">{s}</g>'
def metti(s,k,x,L,y=850):return f'<g transform="translate({x-k*630:.2f} {y-k*L:.2f}) scale({k})">{s}</g>'   # l'adulta rimpicciolita e affondata: L finisce a filo della terra
def fino_a(s,L):return taglia(s,-200,L+14)
def prob(P,W):K.PRO=Riga(P,W,.86,16);return proboscide()
def orecchie():return lato(0),lato(1)
def zampa_c():   # la zampa quando il polso e' ancora sotto terra
    return taglia(zampa(),826,1200)
def dito(P,W,Q,V,seme):   # due falangi e l'unghia
    return osso(P[:3],W[:3],seme,w=4.4)+osso(P[2:],W[2:],seme+3,w=4.4)+unghia_o(Q,V,seme+6)
def crepe_t(L):   # la terra che si spacca: un solco nero, piu' largo verso il centro
    return ''.join(brush(P,w,.02,.98,'#0c0508',.95)+brush([(x-1,y-w*.42) for x,y in P],w*.34,.05,.95,'#c89868',.35) for P,w in L)
def fase1():
    s=terra_([(392,868),(396,846),(420,830),(450,812),(474,786),(506,778),(528,752),(566,758),(596,744),(632,752),(664,746),(690,770),(724,778),(748,806),(780,826),(806,850),(808,872),(740,900),(600,910),(460,900)])
    s+=f'<path d="{path(cr([(476,846),(492,812),(520,806),(540,784),(574,794),(604,776),(640,790),(672,780),(696,804),(728,812),(744,850),(600,880)],True,5))}" fill="#090406"/>'   # il buco da cui escono
    s+=''.join(dito(*q,1100+i*12) for i,q in enumerate((
      ([(544,860),(524,816),(512,780),(494,756),(470,744)],[30,21,31,21,27],[(464,740),(444,730),(424,742)],[27,24,5]),
      ([(690,860),(706,818),(718,786),(736,762),(758,750)],[29,20,30,20,26],[(764,747),(782,738),(800,750)],[26,22,5]),
      ([(572,860),(560,800),(554,752),(540,712),(516,688)],[32,22,33,22,28],[(510,682),(490,666),(468,674)],[28,24,5]),
      ([(652,860),(664,800),(672,756),(690,720),(712,696)],[31,22,32,22,28],[(718,690),(736,676),(756,684)],[28,24,5]),
      ([(612,860),(612,790),(616,736),(606,690),(586,658)],[34,23,34,23,29],[(581,650),(562,632),(540,640)],[29,25,5]))))
    s+=terra_([(400,872),(410,850),(446,840),(480,834),(504,816),(530,832),(556,824),(582,838),(612,820),(640,836),(668,822),(698,836),(726,818),(752,832),(778,840),(798,854),(804,872),(740,900),(600,910),(460,900)])
    s+=zolle([(520,834,24),(560,842,15),(638,842,22),(694,838,18),(600,844,12),(466,848,16),(742,846,20),(500,860,9),(664,858,9),(716,862,8),(430,860,7),(778,858,7),(438,806,13),(770,808,11),(452,794,6),(786,800,5)],1190)
    return s+verme([(772,864),(778,840),(794,826),(812,834),(818,854)],[13,14,14,12,5],1195)
def fase2():
    a,b=orecchie();L=622;t,q=testa(Chiuso(a,30,.46,.56,16),Chiuso(b,30,.46,.58,-10),L)
    s=metti(fino_a(t,L)+fino_a(prob([G(600,512),(590,548),(604,606),(616,680),(620,800)],[88,96,102,102,98]),L),.80,600,L)
    s+=terra_([(386,868),(390,846),(408,828),(432,812),(462,816),(492,824),(528,818),(560,826),(600,820),(640,824),(676,812),(712,802),(748,798),(778,812),(800,832),(812,852),(812,872),(740,900),(600,910),(460,900)])
    s+=zolle([(742,808,30),(780,832,22),(700,824,24),(640,834,20),(560,836,22),(604,842,13),(520,842,14),(676,850,12),(748,852,14),(590,862,8),(640,862,6),(716,862,7)],1290)
    s+=zampa_c()+zolle([(424,824,24),(462,820,26),(496,828,18),(394,836,12),(444,838,9),(486,842,7)],1300)
    return s+verme([(768,838),(776,812),(792,800),(806,812),(806,830)],[13,14,14,12,5],1305)
def fase3():
    a,b=orecchie();L=736;ca,cb=Chiuso(a,46,.50,.80,14),Chiuso(b,36,.52,.80,-14);t,q=testa(ca,cb,L);z=zampa();x,y=G(690,296)
    v=verme([(x-8,y+10),(x+2,y-14),(x+20,y-28),(x+40,y-22),(x+48,y),(x+40,y+16)],[14,16,16,15,13,6],981)
    s=taglia(z,0,800)+metti(fino_a(t,L)+campanello(ca)+v+fino_a(prob([G(600,512),(590,548),(604,624),(622,706),(626,790),(626,900)],[88,96,102,104,102,96]),L),.90,602,L)
    s+=terra_([(388,868),(391,846),(412,826),(438,808),(470,800),(512,802),(556,810),(600,804),(644,808),(684,800),(720,796),(752,802),(778,812),(798,828),(812,846),(812,872),(740,900),(600,910),(460,900)])
    s+=spunta(prob([(500,1130),(590,1020),(672,916),(704,828),(738,766),(790,752),(816,790)],[74,70,66,62,57,51,47]),846,764)
    s+=zolle([(690,834,28),(736,838,22),(660,824,20),(560,822,24),(610,830,15),(520,834,18),(706,858,11),(590,852,10),(650,858,8),(766,850,11),(556,862,6),(484,816,16)],1390)
    return s+taglia(z,800,1200)
def fase4():
    a,b=orecchie();L=842;ca,cb=Chiuso(a,12,.76,.92,10),Chiuso(b,6,.76,.92,-8);t,q=testa(ca,cb,L);z=zampa();x,y=G(738,556);M=lambda s:metti(s,.96,602,L)
    v=verme([(x-4,y+6),(x+12,y+20),(x+28,y+22),(x+36,y+8),(x+30,y-6)],[13,15,15,13,6],981)
    s=taglia(z,0,800)+M(fino_a(t,L)+campanello(ca)+v)
    s+=terra_([(388,868),(391,846),(412,830),(444,818),(474,806),(506,798),(536,802),(572,806),(610,800),(650,796),(690,788),(724,790),(752,798),(778,808),(798,822),(812,842),(812,872),(740,900),(600,910),(460,900)])
    s+=zolle([(540,824,20),(700,830,22),(516,844,14),(664,850,11),(740,842,14)],1470)+taglia(z,800,1200)
    zs,zd=zanna_e([(540,716),(514,758),(468,780),(414,768),(372,722)],[70,71,63,45,5],951,acerba=1),zanna_e([(690,694),(716,738),(766,758),(820,740),(856,690)],[68,69,62,44,5],961,acerba=1)
    s+=M(labbro(q,*zs,*G(520,790))+labbro(q,*zd,*G(682,790))+fino_a(prob([G(600,512),(590,548),(606,624),(628,702),(626,780),(612,850),(606,960)],[88,96,102,104,102,96,90]),822))
    s+=terra_([(556,868),(558,848),(568,836),(582,838),(602,828),(630,836),(656,824),(682,838),(704,868),(600,890)])+zolle([(580,842,13),(646,832,20),(604,840,13),(584,856,10),(626,858,9)],1480)
    s+=spunta(prob([(560,1150),(610,1010),(660,910),(706,842),(762,806),(816,816),(842,868),(824,926)],[86,82,78,71,64,57,50,46]),850,780)
    s+=zolle([(692,846,26),(728,852,18),(668,858,12),(754,860,10),(710,866,6)],1490)
    return s
if __name__=='__main__':n=int(sys.argv[1]);random.seed(2020+n);_n[0]=700000+n*60000;scrivi(f'pianta-orecchio-{n}',(fase1,fase2,fase3,fase4)[n-1]())
