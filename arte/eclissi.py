# Donna Eclissi (Luna Storta): la vedova del Sole. Il velo del lutto non e' stoffa: e' ombra viva, e le ha gia' mangiato un occhio. Al suo posto ce n'e' uno dell'ombra.
# Al collo porta la fede di lui: un'eclisse ancora accesa, l'unica luce calda. L'abito da sposa e' plissettato a raggiera attorno alla fede, e man mano che si allontana si spegne in cenere. python3 eclissi.py [pezzi] -> strati/eclissi.svg
import sys
from crateria import *
import ottavio,ilpalombaro as pb,cosimo as co,capelvenere as K
from cosimo import scur,ga_
from palpebre import palp,ciglio
random.seed(41);Q.seed(17)
def ombra(m,dx,dy,s,k=.62):   # come quella del rilievo, ma puo' andare anche a sinistra: la fede sta a destra
    o=np.pad(sfoca(m,s),((max(dy,0),max(-dy,0)),(max(dx,0),max(-dx,0))),mode='edge')[max(-dy,0):,max(-dx,0):][:N,:N]*k;return immagine(np.zeros((N,N,3),np.float32)+esa('#0c0514'),o)
def posa(C,m,w=9,seme=1,omb=(8,14,10,.6)):return (ombra(m,*omb) if omb else '')+contorno(m,w,seme)+immagine(C,m,1)
INC=5.;PV=(607,650);_c,_s=math.cos(math.radians(INC)),math.sin(math.radians(INC))
gir=lambda P:[(PV[0]+(x-PV[0])*_c-(y-PV[1])*_s,PV[1]+(x-PV[0])*_s+(y-PV[1])*_c) for x,y in P]   # dalla testa dritta al foglio
rig=lambda P:[(PV[0]+(x-PV[0])*_c+(y-PV[1])*_s,PV[1]-(x-PV[0])*_s+(y-PV[1])*_c) for x,y in P]
gira=lambda s:f'<g transform="rotate({INC} {PV[0]} {PV[1]})">{s}</g>'
NOTTE=('#6a6592','#1b1730','#050309');PEL=('#dedad6','#918a9a','#2a2238');SOLE=('#e2b872','#7a4c34','#1c0f18');CENERE=('#75667a','#33283e','#0c0814');ARG=('#e8e8f4','#a4a4c4','#3a3858')
# ═══ LA LUCE: la fede. Punto piu' chiaro del disegno, cala con la distanza
FE=(604,850);FT=rig([FE])[0]
def cala(D,r0=40.,l=260.,e=1.25):return np.exp(-(np.maximum(0,D-r0)/l)**e)
def scalda(C,e,v):
    e=np.clip(e,0,1.7)[...,None];v=v[...,None];col=esa('#ff7e2a')*(1-v)+esa('#ffcf70')*v;col=col*(1-np.clip(e-.75,0,.6))+esa('#fff4cc')*np.clip(e-.75,0,.6);return 1-(1-C)*(1-np.clip(col*np.clip(e,0,1),0,1))
def rendi(H,m,p,base=.29,forza=.64,lampo=1.3,zl=95.,r0=40.,l=260.,bagno=.08,luc=20,cavo=.040,viola=.26,seme=1,copre=None,alb=.80,scuro=None,L=FE):   # luna fredda dall'alto a sinistra, la fede calda dal petto, in su
    H=riempi(H,m);C=luci(H,p,base=base,forza=forza,cavo=cavo,seme=seme,viola=viola,bagno=bagno,luc=luc,scuro=scuro);nx,ny,nz=normali(sfoca(H,1.6));lx,ly=L[0]-XX,L[1]-YY;D=np.hypot(lx,ly);K=np.clip((nx*lx+ny*ly+nz*zl)/np.sqrt(D*D+zl*zl)+.02,0,1)*cala(D,r0,l)*lampo;K=K*(1-np.clip((sfoca(H,6)-H)*.05,0,.6))
    if copre is not None:K=K*(1-copre)
    A=rampa(p,np.zeros((N,N),np.float32)+alb);lm=A.max(-1,keepdims=True);A=(.30+.70*A/np.maximum(lm,.2))*(.22+.78*np.clip((lm-.18)/.50,0,1));C2=scalda(C,K*1.2,cala(D,20,170));return np.clip(C+(C2-C)*A,0,1)
# ═══ I CAPELLI: argento, lunghi, con la riga in mezzo. Escono dal velo e in fondo galleggiano: sulla Luna non pesano niente
class Argento(K.Chioma):
    def orli(s,w=1.1):   # come quelli della Capelvenere, ma il disturbo resta sui bordi: sull'argento le macchie si vedono
        e=np.zeros((N,N),np.float32)
        for d,ax in((1,0),(1,1),(-1,0),(-1,1)):e=np.maximum(e,(np.roll(s.I,d,ax)!=s.I)*(np.roll(s.I,d,ax)>=0)*(s.H>-900)*(.45+.55*sm(.5,2.4,np.abs(np.roll(s.H0,d,ax)-s.H0))))
        return np.clip((sfoca(e.astype(np.float32),w)*2.3-.10)*(1+.30*rm_(14,517)),0,1)*(s.M>.4)
    def dipingi(s,seme,w=5.4,buio=0.,omb=(4,9,9,.55)):
        H,M=np.where(s.M>.4,s.H,0),np.clip(sfoca(s.M,.6)*1.5-.20,0,1);H=np.where(H<-900,0,H);H=np.where(s.M>.4,sfoca(K.riempi(H,s.M,3),.8),0);s.F,s.G,s.K,s.Lu,s.Bu,s.To=(sfoca(q,.8) for q in(s.F,s.G,s.K,s.Lu,s.Bu,s.To));Hr=K.riempi(H,s.M,3);cav=np.clip((sfoca(Hr,10)-H)/24,0,1)
        p=fondi(('#dcd8e6','#8e88a4','#221c34'),('#8b84a2','#443d5e','#100b1c'),np.clip(.26-.12*s.G-.08*s.F+.22*s.To+.26*cav+s.Bu,0,1));p=fondi(p,('#fdfcff','#d2cede','#544e6a'),np.clip((.20+.48*s.Lu)*(.80+.30*s.F+.12*s.G)*(1-.45*cav),0,1));ch=np.clip(sm(.55,1.40,-s.F)*.40+sm(.95,1.75,-s.G)*.30,0,1)
        p=fondi(p,('#4a4462','#211b34','#080512'),ch);p=fondi(p,('#ffffff','#ceC9dc','#464060'),np.clip(s.Ch*.80*(1-.6*cav),0,1));p=fondi(p,('#302944','#161024','#080512'),np.clip(s.Sc*.82,0,1));p=fondi(p,('#0c0818',)*3,s.orli())
        C=rendi(H,M,p,base=.40,forza=.54,bagno=.18,luc=22,cavo=.012,zl=70,lampo=1.15,l=250,seme=seme,scuro=.07*cav+buio);return (ombra(M,*omb) if omb else '')+contorno(np.clip(sfoca(s.MP,.6)*1.5-.20,0,1),w,seme)+immagine(C,M)+s.fini
def onda(C,P,W,n,seme,z0,punta_=1.):   # una ciocca: fili larghi che s'intrecciano piano e in fondo si ritrovano in una punta sola
    R=random.Random(seme);A=K.Riga(P,W);S=np.linspace(0,1,2*len(P)+1)
    for j in sorted(range(n),key=lambda j:-abs(j-(n-1)/2)+R.uniform(-1.2,1.2)):
        o=(j-(n-1)/2)/max(1,(n-1)/2);f=R.uniform(0,6.28);g=R.uniform(5,7.5);te=R.uniform(.90,1.);of=lambda q:o*.62+.15*math.sin(q*g+f);Q=[A.p(q*te,of(q)) for q in S];wz=[max(1.2,A.w(q*te)*(1.35/n+.16)*(1-.95*float(sm(.76,1,q))**1.4)) for q in S];zz=z0+7*math.cos(f+2)-5*abs(o)
        C.metti(K.Riga(Q,wz,.62),lambda t,zz=zz,f=f,g=g:zz+3*math.sin(t*g+f+1.6),seme*7+j,luce=((.24+.03*o,.10,.55),(.50+.05*o,.11,.7),(.76-.04*o,.09,.5)),cupo=R.uniform(-.04,.16),fg=(1.6,5.),punte=True)
    for i in range(7):   # i capelli scappati: lunghi, sottili, una curva sola
        t0=R.uniform(.30,.72);sg=R.choice((-1,1));Q=[A.p(t0+(1-t0)*.86*k/6,sg*(.50+.60*(k/6)**2)) for k in range(7)];a=math.atan2(Q[-1][1]-Q[-2][1],Q[-1][0]-Q[-2][0]);l=R.uniform(26,70);c=sg*R.uniform(.2,.9)
        for k in range(1,5):Q.append((Q[-1][0]+math.cos(a+c*(k-.5)/4)*l/4,Q[-1][1]+math.sin(a+c*(k-.5)/4)*l/4))
        C.fini+=brush(Q,2.7,.4,.7,'#0c0818',.6)+brush(Q,1.35,.4,.7,R.choice(('#e8e6f2','#b4b0c8','#f8f7ff')),.95)
def chioma_(lato):
    C=Argento();S=lambda P,Q:gir(P)+Q
    for i,(P,W,n,z) in enumerate((   # dietro, poi davanti; a sinistra e a destra non sono uguali
        (S([(596,194),(534,222),(470,290),(430,380),(424,470),(430,560)],[(424,690),(396,780),(350,860),(322,950),(330,1040),(300,1116),(248,1140),(214,1108)]),[10,50,70,72,70,72,78,86,86,76,60,42,24,4],6,-18),
        (S([(616,194),(680,222),(744,290),(786,380),(792,470),(782,560)],[(778,690),(812,780),(858,870),(876,960),(862,1040),(888,1120),(940,1150),(984,1124)]),[10,50,70,72,70,72,78,86,86,76,60,42,24,4],6,-18),
        ([(424,540),(420,690),(384,800),(368,890),(388,980),(372,1064),(326,1092),(300,1072)],[2,34,42,42,36,26,14,3],3,10),
        ([(792,560),(798,700),(832,800),(846,900),(818,990),(822,1070),(866,1104),(896,1086)],[2,34,42,42,36,26,14,3],3,10),
        (S([(604,202),(552,234),(494,296),(456,372),(446,460),(456,556)],[(454,660),(444,760),(408,850),(404,940),(438,1024),(438,1104),(396,1160),(350,1150)]),[8,44,58,56,54,58,62,70,74,68,54,38,20,3],5,8),
        (S([(608,202),(660,234),(716,296),(758,372),(770,460),(758,556)],[(748,660),(764,760),(800,850),(798,950),(762,1036),(772,1116),(820,1166),(866,1150)]),[8,44,58,56,54,58,62,70,74,68,54,38,20,3],5,8),
        ([(462,540),(472,700),(456,810),(450,890),(474,960),(476,1024),(448,1056)],[2,22,28,26,20,12,3],2,16),
        ([(742,600),(732,720),(748,810),(756,890),(730,960),(726,1030),(752,1066)],[2,22,28,26,20,12,3],2,16))):onda(C,P,W,n,40+i,z) if i%2==lato else None
    return C
def capelli(l):ap=velo_f()[2];return f'<g id="chioma{l}">'+chioma_(l).dipingi(602+l,buio=.42*sm(.94,.60,sfoca(ap,13))*(YY<700))+'</g>'
SOTTO=[(-20,712),(1220,712),(1220,1220),(-20,1220)]
def punte():return clip(SOTTO,'<use href="#chioma0"/><use href="#chioma1"/>')   # da qui in giu' stanno davanti al velo
# ═══ IL VOLTO: pietra lunare, di un colore solo. Zigomi alti, naso sottile, labbra da lutto, il trucco colato una volta e mai rifatto
VOL=cr([(607,176),(672,184),(724,214),(752,262),(762,326),(762,384),(757,432),(744,486),(724,536),(702,580),(674,620),(640,645),(607,652),(574,645),(540,620),(512,580),(490,536),(470,486),(455,432),(450,384),(450,326),(460,262),(488,214),(540,184)],True,6)
OC=(529,398);OM=(688,392)
BI=[(826,196),(786,236),(738,262),(690,290),(654,332),(638,386),(650,436),(688,470),(736,490),(778,522),(806,590)]   # il labbro dell'ombra: si e' presa un occhio
_B=cr(BI,False,20)
def sul(t):x,y=at(_B,t);x1,y1=at(_B,min(1,t+.01));x0,y0=at(_B,max(0,t-.01));return x,y,math.atan2(y1-y0,x1-x0)+math.pi/2   # punto sull'orlo e verso della pietra
MOR=[(*sul(t)[:2],q) for t,q in((.20,12),(.29,15),(.38,14),(.47,18),(.56,15),(.65,17),(.74,14),(.83,12))]
PIEG=([(552,434),(532,446),(506,447),(484,438)],4.4,8,-5),([(552,450),(540,457),(528,459)],3.2,4,-4),([(474,398),(464,392),(458,384)],3.4,5,-3),([(475,408),(464,408),(456,404)],3.2,5,-3),([(477,418),(466,422),(458,422)],3.,4,-3),\
     ([(572,500),(558,518),(550,538)],6.,8,7),([(642,500),(656,518),(664,538)],6.,8,-7),([(588,601),(607,596),(626,601)],4.6,7,-4),([(594,326),(591,342)],4.,6,-4),([(538,274),(576,268),(612,270)],3.8,4,3)
CRA=()
BOC=[(558,566),(578,562),(597,559),(607,562),(617,559),(636,562),(656,566)]
_f=None
def morso_t():   # il morso, nella testa dritta
    m=masc(_B+[(900,600),(900,190)])
    for x,y,r in MOR:m=np.maximum(m,np.clip(r-np.hypot(XX-x,YY-y)+.5,0,1))
    return m
def forma():
    global _f
    if _f is not None:return _f
    mt=masc(VOL);H=np.where(mt>.02,gonfia(mt,132,2200),0).astype(np.float32);V=np.zeros((N,N),np.float32)
    for v,(x,y) in zip((1,-1),(OC,(685,398))):
        X=lambda a:a if v>0 else 1214-a
        bozza(V,X(516),344,64,14,18,-7*v,2.4);bozza(V,x,y-6,58,38,-46,0,2.4);bozza(V,x,y,46,29,32,0,2.6);bozza(V,X(486),462,44,22,34,-24*v,2.2);bozza(V,X(508),530,26,50,-30,18*v,2.1);bozza(V,X(464),334,16,44,-16);bozza(V,X(560),240,52,36,8)
    Hq,mq,tq,uq=tubo_h([(607,334),(609,376),(606,424),(606,460),(607,494)],lambda t:float(np.interp(t,[0,.3,.5,.75,1],[52,28,29,35,34])),1.)
    V+=sfoca(np.where(mq>.01,np.clip(1-uq*uq,0,1)**1.25*np.interp(tq,[0,.12,.26,.42,.62,.85,1],[0,6,24,37,43,52,32]),0).astype(np.float32),2.2);bozza(V,607,488,16,16,42,0,2.4);bozza(V,587,488,10,10,18,0,2.4);bozza(V,627,488,10,10,18,0,2.4)
    bozza(V,607,626,34,20,24,0,2.3);bozza(V,607,594,30,8,-9);bozza(V,607,526,8,16,-6);bozza(V,548,566,14,14,-7);bozza(V,666,566,14,14,-7)
    for q,w,h in(([(560,565),(580,556),(597,550),(607,554),(617,550),(634,556),(654,565)],18,12),([(568,569),(588,574),(607,576),(626,574),(646,569)],24,21)):s,d,t,z=lin(q,30);V[s]+=h*np.exp(-(d/(w*.52))**2)*punta(t,.3,.3)
    for q,w,h,l in PIEG:solco(V,q,w,h,l,.30,.45)
    solco(V,BOC,4.,18,0,.25,.25)
    H=H+V*sm(.3,1,sfoca(mt,5))
    for x,y,a,k in CRA:q=np.maximum(0,np.hypot((XX-x)/a,(YY-y)/(a*k)));H+=-a*.62*np.clip(1-q**2.4,0,1)+a*.32*np.exp(-((q-1.14)/.20)**2)
    mo=morso_t();q=sfoca(mo,7)+rm_(5,7010)*.03;H=H+7*np.exp(-((q-.12)/.07)**2)-26*sm(.16,.5,q)
    H=riempi(H,mt)+(rm_(26,7011)*.45+rm_(9,7012)*.45+rm_(3.2,7013)*.5)*mt;_f=(H,mt,mo,q);return _f
def volto():
    H,m,mo,q=forma();p=fondi(PEL,OLIVA,np.clip(.20+.12*rm_(80,7020)+.16*sm(480,640,YY),0,1));p=fondi(p,('#6a5678','#2c2040','#0c0716'),np.clip(.82*ga_(OC[0]-2,OC[1]-17,52,23,1.3)+.36*ga_(OC[0],OC[1]+17,44,13,1.2),0,.84))
    lb=np.zeros((N,N),np.float32)
    for P,w in(([(558,564),(580,557),(597,552),(607,556),(617,552),(634,557),(656,564)],19),([(562,568),(586,573),(607,575),(628,573),(652,568)],24)):s,d,t,z=lin(P,20);lb[s]=np.maximum(lb[s],np.clip(w*.5*punta(t,.35,.35)**.7-d+.6,0,1))
    p=fondi(p,('#8a4a66','#451a34','#160813'),sfoca(lb,.8)*np.clip(.95+.08*rm_(3,7024),0,1))
    ro=sm(.05,.13,q)*(1-sm(.5,.8,q));p=fondi(p,('#f4ead4','#b09a8c','#44303c'),np.clip(ro*(.9+.25*rm_(3,7026)),0,.95));H=H+ro*rm_(2.2,7027)*1.8
    bu=.46*ga_(OC[0],OC[1]-24,58,20,1.3)+.40*ga_(510,532,24,50)+.30*ga_(706,536,24,46)+.30*ga_(607,522,36,8)+.5*sm(262,204,YY)+.42*sm(486,448,XX)*sm(300,360,YY)+.42*sm(728,766,XX)
    C=rendi(H,m,p,base=.35,forza=.66,seme=7029,lampo=1.45,l=205,zl=120,L=FT,copre=np.clip(.5*ga_(OC[0],OC[1]-24,54,17,1.4),0,.8));C=C+(1-C)*(.24*ga_(604,424,7,44)+.10*ga_(566,300,60,24)+.16*ga_(484,456,30,12))[...,None]*esa('#e6e2ee');C=scur(C,bu,.82);return posa(C,m,7,7030,(6,12,14,.6))
def segni():
    R=random.Random(7);s=''
    for (q,w,h,l),k in zip(PIEG,(.9,.75,.8,.8,.75,.52,.52,.7,.75,0)):s+=brush(q,w*k,.35,.55,INK,.88) if k else ''
    s+=shape([(616,500),(624,496),(630,499),(626,504),(618,505)],'#0c050c')+shape([(598,500),(590,496),(584,499),(588,504),(596,505)],'#0c050c')+brush([(590,500),(598,509),(607,513),(616,509),(624,500)],3.8,.3,.3)+brush([(634,480),(639,489),(635,498),(628,503)],4.,.2,.35)+brush([(580,480),(575,489),(579,498),(586,503)],4.,.2,.35)+brush([(604,524),(603,535)],2.,.1,.7,INK,.7)+brush([(610,524),(611,535)],2.,.1,.7,INK,.7)+brush([(619,372),(620,398),(618,426),(624,452)],3.4,.6,.25,INK,.8)
    s+=brush(BOC,5.2,.12,.12,INK,.97)+brush([(559,565),(554,568),(551,573)],3.,.05,.7)+brush([(655,565),(660,568),(663,573)],3.,.05,.7)+brush([(588,591),(607,593),(626,591)],3.,.3,.3,INK,.7)
    for x in(576,588,600,614,626,638):y=float(np.interp(x,*zip(*BOC)));e=(x-607)*.07;s+=brush([(x,y-1),(x+e*.4,y-4),(x+e*.6,y-8)],1.6,.05,.85,INK,.7)+brush([(x,y+3),(x+e*.4,y+8),(x+e*.8,y+R.uniform(11,15))],1.6,.05,.85,INK,.65)
    for j in range(11):t=j/10;x,y=494+26*t,506+58*t;l=20*(.55+.7*math.sin(math.pi*t))*R.uniform(.8,1.15);s+=brush([(x,y),(x+l*.5,y+l*.30),(x+l,y+l*.44)],2.7,.05,.85,INK,.78)   # sotto gli zigomi
    for j in range(11):t=j/10;x,y=720-26*t,506+58*t;l=18*(.55+.7*math.sin(math.pi*t))*R.uniform(.8,1.15);s+=brush([(x,y),(x-l*.5,y+l*.30),(x-l,y+l*.44)],2.7,.05,.85,INK,.78)
    x,y=OC   # palpebra: la piega
    s+=brush([(x-44,y-35),(x-10,y-48),(x+24,y-43),(x+48,y-20)],3.2,.3,.5,INK,.8)
    for x,y,a,k in CRA:s+=brush([(x+a*math.cos(g),y+a*k*math.sin(g)) for g in np.linspace(-3.4,.2,10)],2.2,.3,.3,INK,.85)
    for q in([(640,342),(628,334),(622,320)],[(636,400),(626,408),(628,420)],[(668,456),(660,474),(668,488),(662,504)],[(660,474),(650,482)],[(722,476),(726,496),(718,510)],[(690,288),(682,270),(688,254)]):s+=brush([(a+1.8,b+1.6) for a,b in q],1.8,.2,.6,'#f2eef6',.5)+brush(q,3.8,.05,.75,INK,.92)   # le crepe che partono dal morso
    for E_,n in(([(585,328),(560,325),(528,330),(494,344),(466,368)],46),([(629,328),(648,325),(674,327)],14)):   # sopracciglia tirate col filo: quella di destra finisce in bocca all'ombra
        B=cr(E_,False);s+=brush(E_,6.,.14,.80 if n>20 else .1,'#140c1c',.94)
        for j in range(n):t=(j+.3)/n;a=at(B,min(.97,t));a1=at(B,min(1,t+.03));l=R.uniform(9,14)*(1-.4*t);g=math.atan2(a1[1]-a[1],a1[0]-a[0])+(.42*(1-t)+R.uniform(-.08,.08))*(1 if n>20 else -1);o=(a[0],a[1]+R.uniform(-1.6,1.8)*(1-t));s+=brush([o,(o[0]+l*.5*math.cos(g),o[1]+l*.5*math.sin(g)),(o[0]+l*math.cos(g-.1),o[1]+l*math.sin(g-.1))],R.uniform(1.3,1.9),.15,.85,INK,.85)
    return s
def occhio():   # l'iride e' un'eclisse: tutta pupilla, e un filo di fuoco attorno
    x,y=OC;A=[(x+a,y+b) for a,b in((-47,3),(-34,-7),(-8,-13),(22,-9),(46,10),(29,18),(1,21),(-28,15))];A=palp(A);D=cr(A,True,8);m=masc(D);ix,iy=x+3,y+2;d=np.hypot((XX-ix)*1.02,YY-iy);r=np.hypot((XX-x)/56,(YY-y-1)/46);ri=20.;an=np.arctan2(YY-iy,XX-ix);H=np.sqrt(np.clip(1-r*r,0,1))*46+rm_(6,7100)*.7
    p=fondi(('#efe8dc','#b4a8a8','#443050'),('#d0685c','#8c302e','#2a0a18'),np.clip(sm(30,62,d)*.80+.2*rm_(9,7102),0,1));p=fondi(p,('#1c1428','#0c0814','#040208'),sm(ri+1,ri-1,d));C=luci(H,p,base=.47,forza=.46,cavo=0,seme=7106,bagno=.15,luc=30);C=C*(1-np.clip(sfoca(np.roll(1-m,12,0),7)*1.05,0,.80))[...,None]
    fi=np.exp(-((d-15.2-.5*np.sin(an*9))/1.9)**2)*(.62+.38*np.cos(an-.75))+.55*np.exp(-((d-15.2)/4.4)**2)*(.35+.35*np.cos(an-.75))*(.6+.4*np.sin(an*31));C=1-(1-C)*(1-np.clip(fi,0,1)[...,None]*(esa('#ffb040')*.95));s=immagine(C,m);R=random.Random(9);w=''
    for k in range(13):h=(k+R.uniform(0,1.))*.483;z=R.uniform(-.24,.24);n_=R.uniform(3,12);w+=brush([(x+math.cos(h)*54,y+math.sin(h)*27),(ix+math.cos(h+z)*(ri+n_+13),iy+math.sin(h+z)*(ri+n_+5)),(ix+math.cos(h-z)*(ri+n_+4),iy+math.sin(h-z)*(ri+n_+1)),(ix+math.cos(h+z*.5)*(ri+n_),iy+math.sin(h+z*.5)*(ri+n_*.6))],R.uniform(1.6,2.6),.02,.8,'#a02a24',.85)
    s+=clip(D,w+f'<ellipse cx="{ix+11}" cy="{iy+11.5}" rx="4.200" ry="3.200" fill="#fff0c0"/><ellipse cx="{ix-7}" cy="{iy-7}" rx="2.600" ry="2.100" fill="#eceeff" opacity=".85"/>')
    P=A[:5];s+=brush(P,11.5,.10,.12)+brush([(x-40,y-3),(x-52,y-6),(x-64,y-16)],7,.1,.75)+brush(A[4:]+[A[0]],5.8,.15,.15)+brush([(a+1,b+5) for a,b in A[4:]+[A[0]]],3.6,.25,.25,'#e0a080',.92);L=cr(P,False)
    for j in range(15):t=(j+.3)/15.2;a=at(L,t);k=(t-.42);g=ciglio(-math.pi/2+k*1.7);l=9+17*(1-t)**1.2+R.uniform(-2,2);s+=brush([(a[0],a[1]),(a[0]+l*.55*math.cos(g),a[1]+l*.55*math.sin(g)),(a[0]+l*math.cos(g+.5*(1 if k>0 else -1)),a[1]+l*math.sin(g+.5*(1 if k>0 else -1)))],3.4,.02,.85,INK,.95)
    L=cr(A[4:]+[A[0]],False)
    for j in range(9):t=(j+.8)/9.6;a=at(L,t);g=math.pi/2+(t-.5)*1.3;l=R.uniform(6,11);s+=brush([a,(a[0]+l*.5*math.cos(g),a[1]+l*.5*math.sin(g)),(a[0]+l*math.cos(g+.3),a[1]+l*math.sin(g+.3))],2.2,.02,.85,INK,.85)
    for q,w in(([(x-11,y+21),(x-16,y+50),(x-12,y+84),(x-18,y+124)],6.6),([(x+13,y+21),(x+18,y+46),(x+14,y+74)],4.8),([(x-28,y+15),(x-32,y+30),(x-30,y+42)],3.4)):s+=brush(q,w,.03,.72,'#150e1e',.93)+brush([(a-1.2,b) for a,b in q[1:]],1.1,.3,.5,'#8d86a2',.6)   # il trucco colato
    # una lacrima, ferma a meta' strada
    gx,gy=511,534;tp_=np.clip((gy-YY)/19,0,1);dl=np.hypot((XX-gx-1.4*tp_)/(6.4*(1-tp_**1.3)+.35),(YY-gy)/np.where(YY<gy,19,7.6));mg=np.clip((1-dl)*7+.5,0,1);Hg=np.sqrt(np.clip(1-dl*dl,0,1))*9;Cg=rendi(Hg,mg,('#e8ecf8','#8a90b4','#2a2844'),base=.40,forza=.5,bagno=.7,luc=26,seme=7110,L=FT,lampo=1.5,l=300);s+=contorno(mg,2.,7111)+immagine(Cg,mg,1)+f'<ellipse cx="{gx-2.4}" cy="{gy-3}" rx="1.300" ry="2.200" fill="#ffffff"/><ellipse cx="{gx+2}" cy="{gy+3.4}" rx="1.900" ry="1.400" fill="#ffd890"/>'
    return s
# ═══ IL VELO: una pelle sola, dalla testa alle spalle
FUO=[(600,100),(700,114),(788,160),(846,230),(874,312),(880,400),(872,486),(862,560),(866,622),(898,680),(962,726),(1036,774),(1092,840),(1120,934),(1132,1060),(1140,1180),(1146,1330),(900,1420),(300,1420),(54,1330),(60,1180),(70,1060),(84,934),(118,840),(176,774),(248,726),(312,680),(342,622),(344,560),(332,486),(322,400),(326,312),(354,230),(412,160),(500,114)]
APV=[(626,192),(606,190),(546,198),(488,228),(442,284),(416,356),(406,440),(408,520),(412,590)]   # attorno al viso e ai capelli (testa dritta)
APB=[(384,650),(356,720),(330,800),(310,900),(302,1010),(298,1120),(302,1280),(906,1280),(912,1120),(912,1010),(900,900),(878,800),(852,720),(828,650)]
APD=[(810,590),(814,520),(812,440)]
PV_=[([(440,146),(380,236),(362,340),(368,470),(366,560)],13,20,1,5.4),([(640,116),(560,136),(496,182)],10,12,1,4.2),([(704,126),(784,190),(826,280),(838,380),(832,480)],13,18,-1,5.),([(368,610),(346,690),(262,770),(172,860),(132,1000),(124,1240)],16,24,1,6.6),([(376,690),(330,800),(272,890),(240,1000),(226,1120),(230,1260)],16,22,1,6.),([(214,800),(182,910),(180,1020)],11,14,1,4.6),([(842,620),(866,700),(950,780),(1030,870),(1068,1000),(1076,1240)],16,24,-1,6.6),([(838,690),(882,800),(936,890),(968,1000),(982,1120),(976,1260)],16,22,-1,6.),([(1000,800),(1026,900),(1024,1020)],11,14,-1,4.6)]
VIT=[(gir(P),w) for P,w in(([(510,150),(510,196),(507,240),(514,282),(522,306)],27),([(555,140),(551,190),(546,240),(553,288),(561,314)],30),([(601,140),(596,192),(590,238),(596,280),(604,304)],28))]   # le dita dell'ombra, aggrappate alla fronte
w_om=lambda w:lambda t:w*(.84+.24*math.exp(-((t-.50)/.075)**2)+.13*math.exp(-((t-.78)/.05)**2))*(1 if t<.84 else 1-.93*((t-.84)/.16)**1.1)+.8
_v=None
def velo_f():
    global _v
    if _v is not None:return _v
    fu=masc(cr(FUO,True));ap=masc(cr(gir(APV[1:]),False)+cr(APB[:7],False)+cr(APB[7:],False)+gir(APD)+gir([(804,360),(780,284),(730,226),(668,198)]));mo=morso_t();mo=np.asarray(Image.fromarray(mo.astype(np.float32),'F').rotate(-INC,Image.BICUBIC,center=PV));m=np.clip(fu*(1-ap*(1-np.clip(mo,0,1)*(YY<640))),0,1)
    H=gonfia(m,62,1300)
    for P,w,h,l,_ in PV_:pb.piega(H,P,w,h,l)
    c=gir([(736,378)])[0];bozza(H,c[0],c[1],74,86,16,0,3);o=gir([OM])[0];bozza(H,o[0],o[1]-26,54,12,16,-12);bozza(H,o[0],o[1],44,20,-22,-6,2.4);bozza(H,o[0]+4,o[1]+30,46,10,10,10)   # la testa dell'ombra: un'arcata, un'orbita
    for P,w in VIT:h,mm,t,u=tubo_h(P,w_om(w),1.,18);H=np.where(mm>0,H+np.maximum(h,0)*(sm(-.02,.40,t)*(1+.45*np.exp(-((t-.50)/.10)**2))-.18*np.exp(-((t-.86)/.012)**2)),H);m=np.maximum(m,mm)
    _v=(sfoca(np.where(m>0,H,0),1.2),m,ap,mo);return _v
def velo():
    H,m,ap,mo=velo_f();wx,wy=rm_(46,7200)*20,rm_(46,7201)*20;fu=np.sin((XX*.6+wx+YY*.25)/19+rm_(30,7202)*1.4)+.6*np.sin((YY*.5+wy)/13+rm_(22,7203)*1.6);v=sfoca(H,2)-sfoca(H,14);p=fondi(NOTTE,('#a49cc8','#4a4070','#120e20'),np.clip(sm(1.,7.,v)*.62+.10*fu,0,.75));p=fondi(p,('#1c1630','#0c0918','#040308'),np.clip(sm(-.5,-5.,v)*.7+.12*fu,0,.8))
    C=rendi(H+fu*.05+rm_(3,7204)*.10,m,p,base=.13,forza=.60,zl=80,l=170,lampo=1.0,seme=7205,bagno=.10,luc=14,viola=.30,alb=.62);C=scur(C,.35*sm(1080,1230,YY),.7);s=posa(C,m,8,7206,(8,14,14,.62));cl=np.clip(m,0,1)
    s+=''.join(pb.segna(P,w_,l,7210+j) for j,(P,w,h,l,w_) in enumerate(PV_));R=random.Random(70)
    def tratti(P,n,l0,g0,g1,c,w,op,cu=.25,t0=0.,t1=1.):   # tratti che partono da una curva e seguono la forma
        C_=cr(P,False,16);z=''
        for j in range(n):t=t0+(t1-t0)*(j+R.uniform(-.25,.25)+.5)/n;x,y=at(C_,min(.999,max(0,t)));g=math.radians(g0+(g1-g0)*t+R.uniform(-5,5));l=l0*R.uniform(.55,1.25);z+=brush([(x,y),(x+l*.5*math.cos(g),y+l*.5*math.sin(g)),(x+l*math.cos(g+cu),y+l*math.sin(g+cu))],w*R.uniform(.8,1.2),.04,.88,c,op)
        return z
    CH_='#8c86ba';s+=clip(FUO,tratti([(846,230),(874,312),(880,400),(872,486),(862,560),(866,622)],36,30,176,158,INK,4.,.92)+tratti([(962,726),(1036,774),(1092,840),(1120,934),(1132,1060),(1140,1190)],52,40,150,172,INK,4.4,.92)+tratti([(412,160),(354,230),(326,312),(322,400),(332,486),(344,560)],32,20,40,-8,CH_,2.4,.62,-.2)+tratti([(312,680),(248,726),(176,774),(118,840),(84,934),(70,1060),(61,1190)],54,24,70,10,CH_,2.6,.60,-.2)
        +tratti([(368,610),(346,690),(262,770),(172,860),(132,1000),(124,1190)],46,22,30,4,INK,3.4,.85)+tratti([(376,690),(330,800),(272,890),(240,1000),(226,1120),(228,1190)],44,24,24,4,INK,3.4,.85)+tratti([(842,620),(866,700),(950,780),(1030,870),(1068,1000),(1076,1190)],40,24,150,176,INK,3.4,.85)+tratti([(838,690),(882,800),(936,890),(968,1000),(982,1120),(978,1190)],34,24,150,176,INK,3.4,.85)
        +tratti([(704,126),(784,190),(826,280),(838,380),(832,480)],22,22,150,190,INK,3.2,.85)+tratti([(440,146),(380,236),(362,340),(368,470)],24,18,36,-6,INK,3.2,.8))
    for P,w in VIT:   # nocche e unghie
        Q_=cr(P,False,20)
        for t in(.45,.50,.55,.77,.80):x,y=at(Q_,t);x1,y1=at(Q_,t+.02);a=math.atan2(y1-y,x1-x)+1.57;l=w*R.uniform(.20,.30);s+=brush([(x-l*math.cos(a),y-l*math.sin(a)),(x+2.5*math.cos(a-1.57),y+2.5*math.sin(a-1.57)),(x+l*math.cos(a),y+l*math.sin(a))],2.4,.3,.4,INK if t!=.50 else '#8a84b4',.85)
        q=[at(Q_,t) for t in(.86,.92,.985)];s+=brush([(x-2.4,y) for x,y in q],3.2,.2,.5,'#b8b2dc',.85)
    return s
# ═══ I DENTI: l'orlo del velo
def dentino(H,M,T,a,b,w,cu,z=0.):   # da a (gengiva) a b (punta)
    n=(-(b[1]-a[1]),b[0]-a[0]);md=((a[0]+b[0])/2+n[0]*cu,(a[1]+b[1])/2+n[1]*cu);s,d,t,_=lin([a,md,b],w+3,8);W=w*.5*np.clip(1-t**1.7,0,1)**.8*(1+.12*np.exp(-((t-.2)/.15)**2))+.4;u=d/np.maximum(W,.1);h=np.sqrt(np.clip(1-u*u,0,1))*W*1.1+z;k=np.clip(W-d+.5,0,1);v=k>.02;H[s]=np.where(v,np.maximum(H[s],h),H[s]);M[s]=np.maximum(M[s],k);T[s]=np.where(v,t,T[s])
def smalto(H,M,T,seme,w=3.2,omb=(2,5,4,.65),**k):
    H=np.where(M>0,H,0);p=fondi(('#f4ecd4','#b8a68c','#4a3a40'),('#8a7058','#54382e','#1c0e14'),np.clip(sm(.42,.0,T)*.8+.18*rm_(5,seme),0,.9));p=fondi(p,ARG,np.clip(.25+.3*rm_(20,seme+1),0,.6));return posa(rendi(H+rm_(2,seme+2)*.25,M,p,base=.34,forza=.60,bagno=.35,luc=18,cavo=.05,zl=70,seme=seme+3,**k),M,w,seme+4,omb)
def fila(P,n,L_,w,seme,lato=1,cu=.12,smerlo=5):   # un pizzo: smerli di denti, lungo quello in mezzo. n = quanti smerli
    R=random.Random(seme);C_=cr(P,False,16);D=[0];G=[];S=[(np.full((N,N),-1e3,np.float32),np.zeros((N,N),np.float32),np.zeros((N,N),np.float32)) for _ in range(2)]
    for a,b in zip(C_,C_[1:]):D.append(D[-1]+math.dist(a,b))
    for q in range(n):
        for j in range(smerlo):
            f=(j+.5)/smerlo;x=(q+f)*D[-1]/n;i=max(1,int(np.searchsorted(D,x)));a,b=C_[i-1],C_[min(i,len(C_)-1)];g=math.atan2(b[1]-a[1],b[0]-a[0])+lato*math.pi/2;k=math.sin(math.pi*f);g1=g+(.5-f)*-lato*.45+R.uniform(-.10,.10);l=L_*(.52+.60*k)*R.uniform(.84,1.16);dentino(*S[(q*smerlo+j)%2],(a[0]-7*math.cos(g),a[1]-7*math.sin(g)),(a[0]+l*math.cos(g1),a[1]+l*math.sin(g1)),w*(.70+.42*k)*R.uniform(.9,1.1),R.uniform(-cu,cu));G.append((a[0]-L_*.30*(1-k)*math.cos(g),a[1]-L_*.30*(1-k)*math.sin(g),g,k))
    return S,G
PZ=[(gir([(486,230),(442,284),(416,356),(406,440),(408,520),(412,590)])+[(384,650),(356,720),(330,800),(310,900),(302,1010),(298,1120),(301,1250)],26,13,8,7300,-1),([(828,650),(852,720),(878,800),(900,900),(912,1010),(912,1120),(908,1250)],14,13,8,7330,1)]
def denti():   # denti veri, piantati nella pietra
    S=[(np.full((N,N),-1e3,np.float32),np.zeros((N,N),np.float32),np.zeros((N,N),np.float32)) for _ in range(2)];R=random.Random(12);n=13
    for j in range(n):
        t=.16+.68*(j+R.uniform(-.10,.10))/(n-1);x,y,g=sul(t);r_=max([q-abs(math.dist((x,y),(a,b))) for a,b,q in MOR]+[0]);l=(R.uniform(20,27) if j%2 else R.uniform(30,41))*(.8+.35*math.sin(math.pi*t));g1=g+R.uniform(-.16,.16)-.10;e=(x+(l+r_*.5)*math.cos(g1),y+(l+r_*.5)*math.sin(g1)+2);o=(x-9*math.cos(g),y-9*math.sin(g));o,e=gir([o,e]);dentino(*S[j%2],o,e,R.uniform(19,23),R.uniform(-.15,.15))
    return smalto(*S[1],7310,3.2,(-3,4,4,.62))+smalto(*S[0],7315,3.4,(-3,4,4,.62))
def trina():   # sull'orlo, il ricamo: un cordoncino a smerli e gli occhielli
    s=''
    for k,(P,n,L_,w,sd,v) in enumerate(PZ):
        G=fila(P,n,L_,w,sd,v)[1];L_=13.;e=L_*.40;C_=[(x-e*math.cos(g),y-e*math.sin(g)) for x,y,g,_ in G];s+=brush(C_,L_*.12+1.,.02,.02,'#080512',.95,j=.02)+brush([(x-.6,y-.8) for x,y in C_],L_*.055+.9,.02,.02,'#8a82b6',.92,j=.02)
        for q in range(n):
            for j in(1,3):x,y,g,_=G[q*5+j];ra=L_*.13+.5;x,y=x-L_*.86*math.cos(g),y-L_*.86*math.sin(g);s+=f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{ra+1.3:.1f}" fill="#7c74a8" opacity=".9"/><circle cx="{x+.4:.1f}" cy="{y+.5:.1f}" r="{ra:.1f}" fill="#070410"/>'
    return s
def spicchio():   # l'occhio dell'ombra: uno spicchio di sole quasi finito, freddo
    x,y=gir([OM])[0];A=[(x-38,y+3),(x-20,y-11),(x+6,y-15),(x+30,y-6),(x+41,y+8),(x+22,y+14),(x-4,y+15),(x-26,y+11)];D=cr(A,True,8);m=masc(D);d=np.hypot(XX-x-2,YY-y+1);d2=np.hypot(XX-x-7,YY-y+6);C=np.zeros((N,N,3),np.float32)+esa('#0a0612');lu=np.clip(15.5-d+.5,0,1)*np.clip(d2-14.2+.5,0,1);C=C*(1-lu[...,None])+esa('#e6e2ff')*lu[...,None];al=np.exp(-((d-15)/7.)**2)*sm(-6,8,d2-14)*.40;C=1-(1-C)*(1-al[...,None]*esa('#8a80e0'));s=contorno(m,5,7400)+immagine(C,m)
    s+=brush(A[:5],7,.1,.1)+brush([(a,b-9) for a,b in A[:5]],3.4,.3,.4,'#6a6294',.9)+brush(A[4:]+[A[0]],4.6,.15,.15)+brush([(a,b+6) for a,b in A[4:]+[A[0]]],2.6,.3,.4,'#5a5284',.85)
    return s
# ═══ COLLO E PETTO: una pelle sola con il viso, illuminata da sotto
PET=[(556,600),(561,690),(548,726),(492,752),(400,776),(360,800),(360,900),(850,900),(850,800),(812,776),(720,752),(666,722),(656,690),(664,596)]
def collo():
    m=masc(cr(PET,True));H=gonfia(m,46,700)
    for P,w,h,l in(([(566,620),(574,680),(594,752)],8,-13,0),([(656,616),(642,680),(616,752)],8,-13,0),([(592,772),(540,764),(480,770),(400,792)],10,-15,3),([(620,772),(672,764),(732,770),(812,792)],10,-15,3)):solco(H,P,w,h,l,.25,.35)
    bozza(H,606,768,16,13,-16);bozza(H,530,740,40,12,-10,10);bozza(H,682,740,40,12,-10,-10);bozza(H,606,690,16,30,8)
    for y in(674,700):solco(H,[(568,y-6),(592,y+4),(626,y+4),(654,y-8)],3.6,5,3,.3,.4)
    H+=(rm_(26,7505)*.9+rm_(9,7502)*.8+rm_(3,7503)*.6)*m;p=fondi(PEL,OLIVA,np.clip(.24+.12*rm_(80,7500),0,1));C=rendi(H,m,p,base=.30,forza=.62,seme=7501,lampo=1.5,l=200,zl=70);C=scur(C,.50*sm(690,640,YY)+.55*sm(150,250,np.abs(XX-606)),.84);s=posa(C,m,6,7504,None)
    for P,w in(([(570,636),(577,684),(592,738)],3.6),([(654,634),(642,684),(622,738)],3.6),([(570,668),(592,678),(626,678),(652,667)],3.),([(572,694),(592,703),(626,703),(650,693)],3.),([(588,780),(540,774),(484,780),(430,794)],4.),([(624,780),(672,774),(728,780),(782,794)],4.),([(597,760),(606,772),(616,760)],3.4)):s+=brush(P,w,.35,.5,INK,.85)
    return s
NEC=[(350,786),(430,800),(500,822),(556,846),(604,856),(652,846),(708,822),(778,800),(862,786)]
def vestito():   # plisse' soleil: le pieghe sono i raggi, il centro e' la fede
    m=masc(cr(NEC,False)+[(960,1280),(250,1280)]);R_=np.hypot(XX-FE[0],YY-FE[1]);th=np.arctan2(YY-FE[1],XX-FE[0])+.10*np.sin(R_/150+.6)+rm_(70,7521)*.016;n=40;k=th/np.pi*n+.5*np.sin(th*7+1)+.3*np.sin(th*17);f=k-np.floor(k);i=np.floor(k);pw=np.maximum(R_*np.pi/n,1);tr=np.clip(1.6/pw,.05,.19);pr=np.where(f<.80,f/.80,1-(f-.80)/.20)
    H=gonfia(m,40,700)+sfoca(np.minimum(pw,30)*.46*pr,.9);H+=9*np.sin(XX/88+.6)*sm(150,380,R_)+rm_(2.4,7522)*.18+rm_(14,7523)*.5
    p=fondi(SOLE,CENERE,np.clip(sm(60,330,R_+rm_(40,7524)*26+12*np.sin(i*2.4)),0,1));p=fondi(p,('#fff0c0','#c8944c','#40241c'),np.clip(sm(.45,.78,f)*sm(.80+tr,.80,f)*sm(260,60,R_)*.6,0,.6));p=fondi(p,('#a294ac','#564862','#160f20'),np.clip(sm(.50,.78,f)*sm(.80+tr,.80,f)*sm(120,300,R_)*.55,0,.6))
    C=rendi(H,m,p,base=.29,forza=.62,seme=7525,lampo=1.35,l=190,r0=44,zl=70,alb=.86);w=np.clip(1.1+1.5*sm(60,320,R_)+rm_(30,7526)*.7,.5,3.2);li=np.exp(-((np.mod(f-.93+.5,1)-.5)*pw/w)**2)*sm(46,96,R_)*np.clip(.9+.4*rm_(24,7527),0,1);C=C*(1-li[...,None])+esa('#0a0610')*li[...,None];C=scur(C,.45*sm(1070,1230,YY)+.45*sm(200,310,np.abs(XX-606)),.8);s=posa(C,m,6.6,7528,(2,-5,8,.5))
    s+=brush([(x,y+7) for x,y in NEC],7.4,.02,.02,INK,.95,j=.02)+brush([(x,y+6) for x,y in NEC],4.2,.02,.02,'#8a6a58',1,j=.02)+brush([(x,y+5) for x,y in NEC],1.5,.1,.1,'#e8cfa0',.85,j=.02)
    return s
# ═══ LA FEDE DI LUI: un anello d'oro, e dentro l'eclisse
def catena():
    s=''
    for P in([(549,727),(558,756),(577,787),(599,804)],[(664,723),(655,755),(633,787),(609,804)]):
        C_=cr(P,False,20);D=[0]
        for a,b in zip(C_,C_[1:]):D.append(D[-1]+math.dist(a,b))
        n=int(D[-1]/6.);s+=brush([(x+3,y-4) for x,y in P],5,.1,.1,'#0c0514',.4)
        for j in range(n+1):
            i=min(len(C_)-2,int(np.searchsorted(D,D[-1]*j/n)));x,y=C_[i];g=math.degrees(math.atan2(C_[i+1][1]-y,C_[i+1][0]-x));v=(4.7,2.7) if j%2 else (4.3,1.2);t=f'transform="translate({x:.1f} {y:.1f}) rotate({g:.1f})"';k=('#c89850','#f0cc80')[j/n>.55];s+=f'<g {t}><ellipse rx="{v[0]}" ry="{v[1]}" fill="none" stroke="{INK}" stroke-width="3.8"/><ellipse rx="{v[0]}" ry="{v[1]}" fill="none" stroke="{k}" stroke-width="1.5"/></g>'
    return s+f'<circle cx="604" cy="808" r="6" fill="none" stroke="{INK}" stroke-width="6"/><circle cx="604" cy="808" r="6" fill="none" stroke="#f0c878" stroke-width="2.8"/>'
RF=38.
def fede():
    x,y=FE;d=np.hypot(XX-x,YY-y);an=np.arctan2(YY-y,XX-x);u=(d-RF+3.)/4.6;m=np.clip(RF+1.8-d+.5,0,1);H=np.sqrt(np.clip(1-u*u,0,1))*9*(d>18);p=('#ffdf94','#b06e26','#3c180e');C=rendi(H,m,p,base=.40,forza=.66,bagno=.4,luc=12,seme=7900,zl=30,lampo=.25,r0=30,l=60)
    d2=np.hypot(XX-x-2.2,YY-y-2.);b=sm(RF-7.2,RF-8.2,d)[...,None];C=C*(1-b)+esa('#050208')*b;e=d2-(RF-10.6);fu=np.where(e>0,1,.9*np.exp(np.minimum(e,0)/3.4))*sm(RF-6.4,RF-7.6,d);C=1-(1-C)*(1-np.clip(fu,0,1)[...,None]*esa('#ffb648'));return posa(C,m,3.6,7901,(0,8,8,.6))
def raggi():   # il bagliore: tutto attorno alla fede, niente altrove
    x,y=FE;D=np.hypot(XX-x,YY-y);an=np.arctan2(YY-y,XX-x);e=np.maximum(0,D-RF);co_=.5+.5*np.sin(an*3+.6+1.1*np.sin(an*2+1)+.25*np.sin(an*11));a=(.62*np.exp(-(e/(10+30*co_))**1.1)+.20*np.exp(-(e/80)**1.2))*sm(RF+.5,RF+3.5,D);a=np.where(a<.006,0,a-.006);s=immagine(np.zeros((N,N,3),np.float32)+esa('#ffb454')*(1-sm(0,.5,a))[...,None]+esa('#ffeab8')*sm(0,.5,a)[...,None],a);R=random.Random(6)
    g=math.radians(-138);dx,dy=x+(RF-6)*math.cos(g),y+(RF-6)*math.sin(g);D=np.hypot(XX-dx,YY-dy)
    for g,l in((-138,62),(-98,30),(-178,32),(-48,24),(132,24),(42,30)):g=math.radians(g);s+=brush([(dx,dy),(dx+l*.5*math.cos(g),dy+l*.5*math.sin(g)),(dx+l*math.cos(g),dy+l*math.sin(g))],3.8 if l>40 else 2.4,.0,.95,'#fff6d8',.95,j=.0,mn=.03)
    s+=immagine(np.zeros((N,N,3),np.float32)+esa('#fffdf4'),np.clip(1.2*np.exp(-(D/8)**2)+.34*np.exp(-(D/19)**1.4)-.01,0,1))
    for _ in range(12):h=R.uniform(-2.6,-.5);r=R.uniform(60,210);q=R.uniform(.9,2.);s+=f'<circle cx="{x+r*math.cos(h):.1f}" cy="{y+r*math.sin(h):.1f}" r="{q:.1f}" fill="#ffeab8" opacity="{.85-r/330:.2f}"/>'
    return s
def fondo():   # dentro il cappuccio: il buio
    m=np.clip(masc(cr(gir(APV[1:]),False)+cr(APB[:7],False)+cr(APB[7:],False)+gir(APD)+gir([(804,360),(780,284),(730,226),(668,198)])),0,1);m=np.clip(sfoca(m,6)*3,0,1);return immagine(np.zeros((N,N,3),np.float32)+esa('#0b0716')+esa('#1c1230')*(.5+.25*rm_(40,7990))[...,None]*sm(760,640,YY)[...,None]*.5,m)
PEZZI=dict(fondo=fondo,collo=collo,vestito=vestito,volto=lambda:gira(volto()),segni=lambda:gira(segni()),occhio=lambda:gira(occhio()),capelli_s=lambda:capelli(0),capelli_d=lambda:capelli(1),denti=denti,velo=velo,trina=trina,spicchio=spicchio,punte=punte,catena=catena,fede=fede,raggi=raggi)
def fai(k):
    import pezzi;j=list(PEZZI).index(k);pezzi.nid[0]=6200000+j*3000;random.seed(1600+j);Q.seed(1650+j);return PEZZI[k]()
if __name__=='__main__':   # senza nomi li rifa' tutti; coi nomi rifa' quelli e tiene gli altri da eclissi.pk
    from multiprocessing import Pool
    import pickle,os
    F=sorted(sys.argv[1:] or list(PEZZI),key=lambda k:k[:7]!='capelli');C=pickle.load(open('eclissi.pk','rb')) if sys.argv[1:] and os.path.exists('eclissi.pk') else {};F+=[k for k in PEZZI if k not in C and k not in F]
    with Pool(4) as p:C.update(zip(F,p.map(fai,F,chunksize=1)))
    pickle.dump(C,open('eclissi.pk','wb'));salva('strati/eclissi.svg',1200,1200,''.join(C[k] for k in PEZZI))
