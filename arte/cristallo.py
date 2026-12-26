# I Cristalli della barra in alto: tre punte di quarzo viola cresciute dallo stesso sasso. Facce piatte, spigoli vivi, luce da sinistra che passa e si accende in fondo
import sys
from resina import *
from resina import _n
def punta_(x,y,g,L,w,seme,tip=.30,cima=.10):   # base, inclinazione, lunghezza, mezza larghezza. Torna maschera, colore, spigoli
    c,s=math.cos(math.radians(g)),math.sin(math.radians(g));Q=lambda u,v:(x+u*c+v*s,y+u*s-v*c)   # u = di traverso, v = verso la punta
    R=random.Random(seme);j=lambda a:a+R.uniform(-.03,.03);T=Q(cima*w,L);l=L*(1-tip)
    a,b,d,e=Q(-w*j(1),l*.93),Q(-w*j(.34),l*1.05),Q(w*j(.42),l*1.02),Q(w*j(1),l*.88);A,B,D_,E=Q(-w*.86,-20),Q(-w*.30,-34),Q(w*.36,-34),Q(w*.84,-16)
    F=[([A,a,b,B],.92),([B,b,d,D_],.56),([D_,d,e,E],.10),([a,T,b],1.08),([b,T,d],.74),([d,T,e],.24)]
    m=masc([A,a,T,e,E,D_,B]);C=np.zeros((N,N,3),np.float32);V=(XX-x)*s-(YY-y)*c;v=np.clip(V/L,0,1);n=rm_(46,seme)*.055+rm_(11,seme+1)*.03;W=np.zeros((N,N),np.float32)
    for i,(P,t) in enumerate(F):
        q=masc(P);u=((XX-P[0][0])*c+(YY-P[0][1])*s)/w;t_=np.clip(t+n+(-.10+.16*(1-v) if i<3 else .04)-.10*np.clip(u,0,1),0,1);k=rampa(('#f7e6ff','#a55cf0','#2c0c5c'),t_);W=np.maximum(W,q);C=C*(1-q[...,None])+k*q[...,None]
    fo=np.exp(-((v-.16)/.20)**2);C=C+(1-C)*(fo*.26)[...,None]*esa('#ff5ad0');C=C+(1-C)*(np.exp(-((v-.42)/.24)**2)*.12)[...,None]*esa('#7ad8ff')   # acceso alla radice
    ve=np.clip(rm_(18,seme+3)*1.6-1.15,0,1)*sm(.05,.3,v);C=C+(1-C)*(ve*.34)[...,None]*esa('#f4dcff')
    S=[[a,b,d,e],[b,T],[d,T],[B,b],[D_,d]];sp=''
    for P in S:sp+=brush(P if len(P)>2 else [P[0],((P[0][0]*.5+P[1][0]*.5)+2,(P[0][1]*.5+P[1][1]*.5)),P[1]],9 if len(P)>2 else 10,.10,.30,'#1d0838',.92)
    sp+=brush([Q(-w*.76,l*.84),Q(-w*.74,l*.62),Q(-w*.66,l*.36)],w*.085+3,.25,.6,'#fff6ff',.92)+brush([Q(-w*.70,l*.995),Q(-w*.36+cima*w*.4,l+(L-l)*.46),Q(cima*w-w*.10,L*.955)],w*.05+3,.2,.5,'#ffffff',.85)
    return m,C,sp
def sasso_():
    P=[(262,1000),(266,944),(320,884),(384,912),(452,862),(560,902),(652,856),(742,900),(828,866),(900,926),(948,980),(926,1030),(866,1040),(812,1076),(700,1062),(600,1092),(500,1060),(396,1080),(340,1036)];m=masc(cr(P,True,8));b,i=squame(74,801,1.,.8,.05,XX+rm_(12,802)*7,YY+rm_(12,803)*7)
    H=gonfia(m,72,700,3)+20*sm(0,.9,b)**.6+rm_(24,804)*4;H=riempi(H,m);p=fondi(('#b9a4c8','#5e4a74','#1c1028'),('#7c6a90','#3a2a50','#120a1e'),np.clip(i*.9,0,1));C=luci(H,p,base=.36,forza=.66,cavo=.04,bagno=.6,luc=16,viola=.4);C=C+(1-C)*(np.exp(-((YY-900)/46)**2)*.40)[...,None]*esa('#d85cff')
    return contorno(m,20,805)+immagine(C,m,1)
def cristallo():
    s='';
    for a in((384,950,-30,520,122,31,.34,-.1),(824,956,28,580,130,32,.32,.14),(600,950,-3,900,186,33,.29,.12),(452,990,-15,350,84,34,.38,-.1),(772,996,14,300,78,35,.38,.1)):
        m,C,sp=punta_(*a);s+=ombra(m,10,14,14,.55)+contorno(m,21,a[5])+immagine(C,m,1)+sp
    return s+sasso_()
if __name__=='__main__':random.seed(77);_n[0]=196000;scrivi('cristallo',cristallo())
