# Professor Resina: scienziato d'ambra. La luce gli entra dentro e si accende dal lato opposto; cola da sempre, molto piano, e quello che tocca resta incollato
from lumacosmo import *
from lumacosmo import _n
import io,base64
from PIL import Image
import lumacosmo
lumacosmo.DEF+='<filter id="q1" x="-20%" y="-20%" width="140%" height="140%"><feGaussianBlur stdDeviation="1.2"/></filter>'   # appena fuori fuoco: sta dentro, non sopra
random.seed(707)
AM=('#ffd672','#c06c12','#3e1418');AR=('#f29a34','#7e300c','#220a16');AB=('#fff4d2','#cfa866','#4a2a34');AS=('#ffa45a','#a0461c','#30101c')   # ambra chiara, ambra vecchia, ambra bianca (opaca, come quella vera), carne arrossata
rm_=lambda s,q:rumore((N,N),s,q)
qq=lambda x,y,rx,ry,e=1:np.exp(-(((XX-x)/rx)**2+((YY-y)/ry)**2)**e)
def leviga(H,fine=.8):   # dove il rilievo cade a picco si arrotonda: niente scalini lungo i bordi
    a,b=np.gradient(sfoca(H,.8));g=sm(1.6,4.2,sfoca(np.hypot(a,b),1.4));H=H*(1-g)+sfoca(H,2.2)*g;return sfoca(H,fine) if fine else H
def ambra(H,pal,luce=.41,brace=.62,opaco=0.,seme=1,scuro=None,viola=.35,verde=.0):   # torna colore e riflessi separati: in mezzo ci sta quello che e' rimasto dentro
    H=leviga(H);nx,ny,nz=normali(sfoca(H,1.2));C=luci(H,pal,base=luce,forza=.60,cavo=.034,grana=.008,seme=seme,scuro=scuro,verde=verde);vx,vy,_=normali(sfoca(H,2.8));k=(np.clip((vx*.9-vy*.1-.40)/.5,0,1)*viola*(1-.8*opaco))[...,None];C=C+(1-C)*k*esa('#8a5cf0')
    g=np.clip(-(nx*LU[0]+ny*LU[1])*1.25-.20,0,1)*np.clip(nz*1.6-.1,0,1)*brace*(1-opaco)*np.clip(.8+.25*rm_(18,seme+40),.4,1.2)
    C=C*(1-g[...,None]*.55)+esa('#ff9426')*g[...,None]*.80
    k=np.clip(nx*HV[0]+ny*HV[1]+nz*HV[2],0,1);sp=k**90*.95+k**16*.13;return np.clip(C,0,1),sp*np.clip(.75+.25*rm_(9,seme+5),.3,1)
def lucido(sp,m,c='#fff8e6'):return immagine(np.zeros((N,N,3),np.float32)+esa(c),np.clip(sp,0,1)*sm(.72,.98,sfoca(m,2)))   # i riflessi non toccano mai l'orlo
tinta_=lambda c,k:immagine(np.zeros((N,N,3),np.float32)+esa(c),np.clip(k,0,1))
goc=lambda a,b,g,f=.55:lambda t:a-(a-b)*min(1,t/f)**.66+g*float(sm(.70,.95,t))   # larga dove nasce, si assottiglia, finisce in goccia
# ═══ LA TESTA: cranio alto, guance scavate, naso d'aquila. Tre quarti verso sinistra
TESTA=[(566,96),(646,92),(728,114),(792,162),(832,232),(846,312),(840,392),(824,456),(818,524),(812,596),(792,676),(752,748),(700,800),(640,830),(576,838),(520,822),(478,784),(454,732),(440,680),(422,630),(402,584),(392,532),(398,476),(392,420),(380,342),(390,258),(426,182),(488,124)]
OR_=[(806,450),(832,424),(868,424),(892,456),(894,512),(880,568),(864,618),(846,656),(824,660),(810,624),(804,540)]
CAP_=[([(780,232),(850,200),(934,206),(1000,250),(1030,306)],(58,13,5)),([(786,262),(866,226),(950,250),(1002,316),(1006,372)],(70,24,10)),([(796,290),(880,262),(956,304),(986,376),(976,424)],(60,16,6)),([(804,316),(886,300),(948,356),(972,450),(958,560)],(76,27,13)),([(810,342),(884,336),(930,402),(946,496),(944,604)],(58,15,8)),([(814,366),(876,368),(914,436),(926,540),(908,676)],(72,26,13)),([(820,392),(868,400),(896,466),(902,560),(884,640)],(50,16,8)),([(826,412),(862,424),(884,480),(888,580),(872,730)],(50,19,12)),
 ([(436,234),(372,214),(312,236),(276,290)],(54,13,6)),([(420,262),(354,252),(300,292),(284,366)],(66,22,9)),([(414,294),(350,298),(310,348),(302,412)],(54,15,6)),([(412,324),(354,336),(320,396),(322,494)],(66,24,12)),([(410,356),(364,374),(336,430),(342,556)],(52,17,10)),([(408,388),(376,412),(358,466),(362,530)],(42,13,6))]
MASSE=[[(800,196),(880,206),(950,256),(976,330),(966,430),(934,520),(900,590),(872,560),(850,440),(800,400)],[(430,216),(370,222),(318,262),(300,330),(318,410),(342,470),(376,460),(410,420)]]
def ciuffo(A,B,C_,n,w,g,seme):   # fascio di ciocche: partono strette, si aprono, colano
    R_=random.Random(seme);o=[]
    for i in range(n):
        k=i/(n-1);j=lambda q:R_.uniform(-q,q);a=(A[0]+(k-.5)*A[2]+j(2),A[1]+(k-.5)*A[3]+j(2));b=(B[0]+(k-.5)*B[2]+j(4),B[1]+(k-.5)*B[3]+j(3));c=(C_[0]+(k-.5)*C_[2]+j(6),C_[1]+(k-.5)*C_[3]+j(8));o.append(([a,((a[0]*.55+b[0]*.45),(a[1]*.45+b[1]*.55)),b,c],(w*R_.uniform(.85,1.2),w*R_.uniform(.45,.6),g*R_.uniform(.8,1.2))))
    return o
SOP=ciuffo((538,468,8,-22),(452,436,-36,20),(398,464,-26,44),9,17,4,3)+ciuffo((586,472,-10,-26),(690,430,40,22),(768,438,34,56),10,19,5,8)
SGO=[([(414,434),(404,470),(400,512)],(30,13,7)),([(452,430),(450,466),(454,494)],(26,11,6)),([(738,412),(748,460),(752,520),(750,556)],(34,13,9)),([(694,418),(696,456),(692,478)],(26,11,6)),([(570,372),(562,430),(556,500),(552,552)],(58,32,5))]   # quello che dalle sopracciglia e' colato sugli occhiali
BAR=[([(514,788),(506,838),(512,898)],(30,14,7)),([(532,782),(526,850),(538,930)],(40,18,8)),([(556,780),(550,856),(558,952)],(44,20,10)),([(580,782),(580,860),(572,944)],(42,18,7)),([(602,780),(606,850),(594,916)],(42,17,9)),([(614,780),(622,832),(612,890)],(34,15,8)),([(544,800),(540,880),(550,952)],(26,12,5)),([(592,800),(594,870),(584,930)],(26,12,6))]
PIZ=[(506,800),(532,786),(568,782),(602,784),(628,788),(634,816),(626,850),(608,890),(584,922),(560,936),(540,916),(520,884),(508,844)]
LAC=[([(786,590),(782,676),(772,756),(778,842)],(40,16,12)),([(430,630),(440,706),(456,772),(454,850)],(34,14,10)),([(806,640),(838,664),(846,716),(844,770)],(34,13,10))]   # la faccia che scende: guancia, tempia, lobo
OC2=[(470,528,50,11,-1),(654,526,58,-9,1)]
def oq(o,L):return occhio_q(o,L)
def apri(o,k=1.,g=0,ira=0):   # palpebra dritta e bassa, da chi corregge compiti
    return oq(o,[(-1.04,.14),(-.62,-.06*k+.05),(-.05,-.20*k+.06),(.55,-.15*k+.12),(1.06,.24)]),oq(o,[(1.06,.24),(.6,.46-.10*g),(0,.50-.18*g),(-.62,.38-.12*g),(-1.04,.14)])
RUG=[([(420,388),(478,400),(548,388),(630,400),(716,382),(790,392)],7,15,8),([(430,346),(500,362),(566,350),(650,364),(730,344),(792,356)],6,11,7),([(512,470),(536,500),(526,536)],8,15,5),([(596,472),(576,500),(584,532)],8,14,-5),
 ([(480,716),(464,744),(456,784)],8,18,12),([(596,700),(632,730),(644,776)],9,22,-14),([(702,640),(720,690),(706,752)],10,16,-12),([(438,634),(458,676),(464,720)],8,13,8),([(744,610),(760,668),(748,730)],7,10,-6)]
LB=[(482,780),(508,768),(536,770),(560,767),(592,769),(628,788)]
SU_=[(496,772),(514,768),(536,770),(560,767),(588,769),(612,777)];GB_=[(612,777),(600,796),(578,808),(552,811),(526,807),(506,795),(496,772)]   # bocca aperta: labbro di sopra, labbro di sotto
def mb(P,riso=0,giu=0):return [(x,y-riso*16*(1.35 if x>554 else .65)*min(1.2,abs(x-554)/74)**1.7+riso*3+giu*max(0,1-((x-554)/64)**2)) for x,y in P] if riso or giu else P   # sorride da un lato solo, e poco
def mv(P,cip,k=1.):   # le sopracciglia si muovono: cip = quanto scendono (interno ed esterno di sinistra, interno ed esterno di destra)
    if not cip:return P
    d=lambda x:cip[1]+(cip[0]-cip[1])*min(1,max(0,(x-398)/140)) if x<560 else cip[2]+(cip[3]-cip[2])*min(1,max(0,(x-586)/182))
    return [(x,y+k*d(x)*float(sm(548,462,y))) for x,y in P]
def affiora(H,M,P_,w,sch,off,k=8,q=14,f0=.30):
    h,t_,T,u=tubo_h(P_,w,sch);f=sm(0,f0,T);x0,y0=[int(v) for v in P_[0]];b0=float(sfoca(H,q)[y0,x0]);c=np.where(t_>0,np.maximum(sfoca(H,q),b0*(.92-.3*T)*sm(.10,.62,T))+(np.maximum(h,0)+off)*f-(1-f)*7,-1e3);return np.where(t_>0,somma(H,c,k),H),np.maximum(M,t_*sm(.02,.12,T)),t_,T,u
def chiuso(o):return oq(o,[(-1.06,.16),(-.62,.38),(0,.47),(.6,.42),(1.08,.24)])
def capo(bocca=0,riso=0,cip=None,chiusi=0):
    gi=int(20*bocca);m=masc(cr([(x,y+gi*.9*float(sm(690,800,y))) for x,y in TESTA] if gi else TESTA,True));H=gonfia(m,150);b=lambda *a,**k:bozza(H,*a,**k)
    b(636,232,150,100,16);b(400,424,30,60,-18);b(806,430,34,60,-20)
    c4=cip or(0,)*4;b(462,440+(c4[0]+c4[1])/2,72,24,26,14);b(676,432+(c4[2]+c4[3])/2,92,24,28,-14)
    for x,y,a,r,e in OC2:b(x,y+4,a*1.34,48,-42,r);b(x,y,a*1.0,34,44,r,e=2.8)
    b(430,620,40,26,32,24);b(716,616,60,28,38,-24);b(458,706,30,56,-30,8);b(716,712,44,60,-34,-14)
    b(556,500,20,60,20);b(548,570,23,42,26);b(538,634,25,74,56);b(522,694,34,32,62,e=2.4);b(490,694,19,20,22);b(574,700,25,23,32)
    b(552,764,84,34,20);b(554,756,52,9,9);b(556,782+bocca*34,44,9,8+bocca*8);b(556,826+gi,54,34,34);b(554,802+bocca*30,46,10,-12);b(552,744,10,12,-6)
    b(752,740,40,50,10)
    if riso>0:b(712,676,52,30,16*riso,-30);b(446,684,34,24,9*riso,30)
    for i,q in enumerate(RUG):solco(H,mv(q[0],cip,.6) if i<2 else q[0],*q[1:],a=.25,b=.35)
    solco(H,mb(LB,riso),5,16,4,.2,.2)
    if bocca:H-=sfoca(masc(cr(SU_)+cr(GB_)),2)*24
    for x in(504,522,540,566,586,606):solco(H,[(x,748),(x+(x-554)*.05,764)],3,4,0)
    for o in OC2:
        l=o[4]
        if chiusi:b(o[0],o[1]+4,o[2]*.95,26,10,o[3],e=2.6);solco(H,chiuso(o),5,15,-6*l,.15,.15)
        solco(H,oq(o,[(-1.22,-.02),(-.8,-.46),(-.05,-.62),(.7,-.52),(1.34,.02)]),7,17,7*l)
        solco(H,oq(o,[(-1.14,.34),(-.6,.80),(.1,.98),(.8,.80),(1.26,.34)]),7,13,-9*l);solco(H,oq(o,[(-.9,.94),(-.2,1.30),(.6,1.22),(1.2,.78)]),6,11,-8*l)
    solco(H,[(488,690),(480,706),(490,718)],5,14,-5);solco(H,[(586,686),(602,704),(592,722)],5,15,6)
    # orecchio: stesso corpo, con la conca scavata
    mo=masc(cr(OR_,True));E=gonfia(mo,44,900);bozza(E,852,520,22,52,-26,6);bozza(E,846,586,16,18,-12);solco(E,[(826,452),(856,440),(876,464),(878,524),(864,586)],6,10,-6,.1,.2);bozza(E,836,636,18,18,12)
    H=np.where(mo>.02,somma(H,np.where(mo>.02,E+22,-1e3),14),H);M=np.maximum(m,mo)
    # la pelle scende: pieghe lunghe di cera, crepe sottili dell'ambra vecchia
    st=sfoca(np.random.default_rng(71).standard_normal((N,N)).astype(np.float32),5);st=sum(np.roll(st,d,0) for d in range(-60,61,6));st=st/st.std();fz=np.clip((YY-560)/120,0,1)*(1-.8*qq(550,730,110,110,2))*(1-.9*qq(556,530,240,90,2));H=H+st*3.8*fz*m
    # rivoli: escono dalla pelle, scavalcano la mascella e restano appesi
    for P_,w in LAC:H,M,t_,T,u=affiora(H,M,P_,goc(*w),.62,2)
    # ambra bianca: capelli, sopracciglia, barba. Nascono dalla pelle e cambiano colore strada facendo
    W=np.zeros((N,N),np.float32);S_=[]
    for Q in MASSE:t_=masc(cr(Q,True));H=np.where(t_>.02,somma(H,gonfia(t_,20,400),10),H);M=np.maximum(M,t_);W=np.maximum(W,t_*.55)
    for i,(P_,w) in enumerate(CAP_):
        h,t_,T,u=tubo_h(P_,goc(*w),.70);f=sm(0,.22,T);h=np.where(t_>0,h-2.6*(1-np.abs(np.sin(u*(4+i%3)+T*(4+i%4)+i*1.7)))**2*(1-sm(.78,.97,T)),-1e3);H=np.where(t_>0,somma(H,h*f+30*(1-T)*f+(i%3)*5+4-(1-f)*20,14),H);M=np.maximum(M,t_);W=np.maximum(W,t_*sm(.0,.30,T))
    Hb=sfoca(H,12);tt=np.zeros((N,N),np.float32);HS=np.full((N,N),-1e3,np.float32)
    for i,(P_,w) in enumerate(SOP):h,t_,T,u=tubo_h(mv(P_,cip),goc(*w),.62);HS=somma(HS,np.where(t_>0,h-3.0*(1-np.abs(np.sin(u*3+T*5+i)))**2*(1-sm(.75,.95,T))+(i*5%4)*3.6,-1e3),4);tt=np.maximum(tt,t_)
    H=np.where(tt>0,somma(H,Hb+HS+5,5),H);W=np.maximum(W,tt);S_.append(tt)
    G=np.zeros((N,N),np.float32)
    for i,(P_,w) in enumerate(SGO):H,_m,t_,T,u=affiora(H,M,mv(P_,cip),goc(*w),.66,3,5,8,.22 if i<4 else .45);G=np.maximum(G,t_*sm(.05,.22,T));W=np.maximum(W,t_*(1-sm(.1,.75,T))*(i<4))
    ab=lambda P:[(x,y+gi) for x,y in P] if gi else P;t_=masc(cr(ab(PIZ),True));Hb=sfoca(H,9);col=sfoca(np.repeat(Hb[796+gi:797+gi,:],N,0),6);sb=np.where(YY>796+gi,np.maximum(Hb,col*(1-.55*sm(796+gi,950+gi,YY))),Hb)   # la barba prosegue la superficie del mento e scende dritta
    fi=np.random.default_rng(78).standard_normal((N,N)).astype(np.float32);fi=sfoca(fi,2.2);fi=sum(np.roll(fi,d,0) for d in range(-32,33,4));fi=sfoca(fi,1.2);fi=fi/fi.std();q=sm(-22,24,YY-823-gi+fi*9);t2=t_*sm(792+gi,800+gi,YY)
    H=np.where(t2>.02,np.maximum(H,sb-2+fi*2.4*q),H);M=np.maximum(M,t2);W=np.maximum(W,t2*q)
    for i,(P_,w) in enumerate(BAR):
        h,t_,T,u=tubo_h(ab(P_),goc(*w),.8);f=sm(.16,.55,T);h=np.where(t_>0,h-2.6*(1-np.abs(np.sin(u*(3.5+i%2)+T*4+i)))**2*(1-sm(.6,.85,T)),-1e3);H=np.where((t_>0)&(YY>796+gi),somma(H,np.maximum(sb,16)+(h+4+(i%3)*4)*f-12*(1-f),8),H);M=np.maximum(M,t_*(YY>796+gi)*sm(.0,.12,T));W=np.maximum(W,t_*q*(YY>796+gi))
    e=np.minimum(*[(((np.abs(XX-cx)/rx)**2.35+(np.abs(YY-cy)/ry)**2.35)**(1/2.35)-1)*(rx+ry)/2 for cx,cy,rx,ry in((468,526,82,80),(656,524,98,84))])
    H=H+m*(1-W)*np.exp(-((e-19)/9)**2)*np.clip(9+5*rm_(24,66),2,20)
    B=1.25*qq(424,596,34,24)+1.2*qq(530,586,22,20)+1.15*qq(590,592,24,18)+1.3*qq(716,600,46,24)+.8*qq(640,612,24,12);B0=B;B=B+.30*rm_(11,91)+.14*rm_(5,92);PR=sm(.52,.70,B)*sm(.10,.25,B0)*sm(-9,-3,e+4*rm_(10,93))*(1-sm(26,40,e))*sm(540,566,YY)*m
    H=H+PR*np.sqrt(np.clip(1-(e/17)**2,0,1))*9+sm(.40,.95,B)*np.exp(-((e-8)/13)**2)*7*m*sm(540,566,YY)
    H=np.where(M>.02,np.maximum(H,-4),0);H=H+rm_(26,5)*2.2+rm_(8,6)*.7+rm_(3,7)*.22
    return riempi(H,M),M,sfoca(W,3),np.maximum(sfoca(G,.8),S_[0]),mo,np.maximum(PR,m*sm(3,-3,YY-np.interp(XX,[380,396,446,500,540,560,584,640,692,740,770,800],[y for _,y in mv([(380,470),(396,452),(446,424),(500,440),(540,466),(560,476),(584,470),(640,440),(692,416),(740,424),(770,440),(800,470)],cip)]))*sm(384,400,XX)*(1-sm(772,784,XX))*(1-sm(20,30,e))),S_[0]
def felce(P_,n,l0,R,col='#4b2a10',op=.85):   # una fronda di quaranta milioni di anni fa, rimasta nel cranio
    s='';Q=cr(P_,False,20)
    for i in range(n):
        t=.06+.92*i/n;x,y=at(Q,t);a=at(Q,min(1,t+.02));an=math.atan2(a[1]-y,a[0]-x);l=l0*(math.sin(math.pi*min(1,.18+t*.86))**.8)*(1-.15*t)
        for sg in(-1,1):
            g=an+sg*(1.12-.35*t);E=(x+math.cos(g)*l,y+math.sin(g)*l+l*.06);m=((x+E[0])/2+math.cos(an)*l*.10,(y+E[1])/2+math.sin(an)*l*.10);s+=brush([(x,y),m,E],3.4,.05,.6,col,op)
            for k in range(1,7):
                u=k/7;px,py=x+(E[0]-x)*u+math.cos(an)*l*.10*math.sin(u*3.14),y+(E[1]-y)*u+math.sin(an)*l*.10*math.sin(u*3.14);d=l*.20*(1.1-u)+2
                for s2 in(-1,1):h=g+s2*.95;s+=brush([(px,py),(px+math.cos(h)*d*.6,py+math.sin(h)*d*.6),(px+math.cos(h)*d+R.uniform(-1,1),py+math.sin(h)*d)],4.2,.2,.6,col,op*.92)
    return s+brush(Q[::12]+[Q[-1]],5,.02,.8,col,op)
def bolla(x,y,r,op=.8):return f'<circle cx="{x}" cy="{y}" r="{r}" fill="#ffe9a8" opacity="{op*.28}"/><circle cx="{x}" cy="{y}" r="{r}" fill="none" stroke="#6a2c10" stroke-width="{max(1.2,r*.22):.1f}" opacity="{op*.75}"/>'+f'<path d="M{x+r*.7:.1f} {y+r*.1:.1f}A{r*.7:.1f} {r*.7:.1f} 0 0 1 {x+r*.05:.1f} {y+r*.7:.1f}" fill="none" stroke="#ffe08a" stroke-width="{max(1.2,r*.24):.1f}" stroke-linecap="round" opacity="{op}"/><circle cx="{x-r*.36:.1f}" cy="{y-r*.36:.1f}" r="{max(1,r*.24):.1f}" fill="#fffdf0" opacity="{op}"/>'
def moscerino(x,y,r,z):return f'<g transform="translate({x} {y}) rotate({r}) scale({z})" opacity=".85">'+sf(0,0,9,4,'#3a1c0c',1,5)+sf(-10,-1,4,3.6,'#3a1c0c',1,5)+brush([(0,-2),(8,-12),(18,-13)],6,.2,.4,'#8a5a24',.6)+brush([(-2,-2),(-2,-13),(6,-19)],6,.2,.4,'#8a5a24',.6)+''.join(brush([(a,2),(a+b,9),(a+b*1.8,15)],1.8,.1,.5,'#3a1c0c') for a,b in((-6,-4),(-1,-1),(4,4)))+brush([(-13,-2),(-18,-7),(-24,-7)],1.4,.1,.5,'#3a1c0c')+'</g>'
def scaglia(x,y,rx,ry,r,op=.5):   # frattura a disco, dove l'ambra ha preso un colpo
    R=random.Random(int(x*7+y));o=f'<g transform="translate({x} {y}) rotate({r})" opacity="{op}"><ellipse rx="{rx}" ry="{ry}" fill="#ffd060" opacity=".35"/><path d="M{-rx} 0A{rx} {ry} 0 0 1 {rx*.6:.1f} {-ry*.8:.1f}" fill="none" stroke="#fff6c8" stroke-width="2.6"/><path d="M{rx} 0A{rx} {ry} 0 0 1 {-rx*.5:.1f} {ry*.86:.1f}" fill="none" stroke="#7a3208" stroke-width="2" opacity=".7"/>'
    for k in range(22):g=k/22*6.283+R.uniform(-.1,.1);a,b=R.uniform(.35,.6),R.uniform(.8,1);o+=f'<path d="M{math.cos(g)*rx*a:.1f} {math.sin(g)*ry*a:.1f}L{math.cos(g)*rx*b:.1f} {math.sin(g)*ry*b:.1f}" stroke="{"#fff2b8" if k%2 else "#9a4a10"}" stroke-width="1.6" opacity=".7"/>'
    return o+'</g>'
def dentro_testa():   # quello che pensa: tutto fermo da un pezzo
    Q=[(486,318),(560,262),(652,226),(748,214)];s=sf(650,236,170,84,'#fff0a8',.55,3)+f'<g transform="translate(9 15)" opacity=".42" filter="url(#b1)">'+felce(Q,13,74,random.Random(5),'#4a1604',.8)+'</g>'
    s+='<g filter="url(#q1)">'+f'<g transform="translate(-1.8 -2.2)" opacity=".75">'+felce(Q,13,74,random.Random(5),'#ffe48a',.8)+'</g>'+felce(Q,13,74,random.Random(5),'#6e3a10',.86)+'</g>'
    s+=scaglia(706,292,46,17,-16,.62)+scaglia(520,216,30,12,24,.5)+scaglia(786,232,24,10,60,.5)+sf(610,300,90,20,'#ffb648',.42,2)+sf(560,232,46,26,'#ffcf6a',.38,2)+sf(720,196,60,20,'#ffd878',.30,2)
    for x,y,r in((454,232,11),(470,206,5),(446,258,4),(792,276,13),(810,302,6),(778,254,4),(566,146,7),(582,132,3),(676,316,8),(692,330,4),(604,326,5),(806,214,5),(640,150,4),(700,140,6)):s+=bolla(x,y,r)
    return s+moscerino(500,160,-24,1.25)
def occhiali():
    F=np.zeros((N,N),np.float32);H=F.copy();s='';L=[]
    for cx,cy,rx,ry,w in((468,526,82,80,25),(656,524,98,84,27)):
        d=((np.abs(XX-cx)/rx)**2.35+(np.abs(YY-cy)/ry)**2.35)**(1/2.35);e=(d-1)*(rx+ry)/2;u=e/(w/2);h=np.where(np.abs(u)<1,np.sqrt(np.clip(1-u*u,0,1))*w*.44,0);H=np.maximum(H,h);F=np.maximum(F,np.clip(w/2-np.abs(e)+.5,0,1));L.append((d,cx,cy,rx,ry))
    for P_,w in(([(545,506),(556,492),(566,506)],26),([(750,494),(790,488),(838,474)],22)):h,t_,T,u=tubo_h(P_,lambda t,w=w:w,.42);H=np.where(t_>0,np.maximum(H,h),H);F=np.maximum(F,t_)
    ch=np.clip(.5*rm_(9,81)+.4*rm_(4,82)-.35,0,1);p=fondi(('#7a5668','#241320','#08040c'),('#d8913c','#743614','#200a12'),ch*.75);H=riempi(H,F,4)
    return H,F,p,L
def lente(d,cx,cy,rx,ry):   # fondo di bottiglia: cerchi verso l'orlo, riflesso di finestra
    m=np.clip((.93-d)*60,0,1);a=np.zeros((N,N),np.float32);
    for r,k in((.86,.36),(.77,.24),(.69,.14)):a+=1.5*k*np.exp(-((d-r)/.02)**2)*np.clip(.6-.7*((XX-cx)/rx*.6+(YY-cy)/ry*.8),.1,1)
    b=sum(k*np.exp(-((d-r)/.018)**2) for r,k in((.895,.45),(.81,.26),(.725,.15)))*np.clip(.5+.6*((XX-cx)/rx*.6+(YY-cy)/ry*.8),.1,1)
    t=np.clip((d-.40)/.5,0,1)**1.6*.40;X,Y=(XX-cx)/rx,(YY-cy)/ry;ri=np.clip(1-np.abs((X*.8+Y*.6)+.62)/.075,0,1)**.6*np.clip((.80-d)*9,0,1)*.42+np.clip(1-np.abs((X*.8+Y*.6)+.44)/.028,0,1)**.6*np.clip((.76-d)*9,0,1)*.30
    w=lambda c,k:immagine(np.zeros((N,N,3),np.float32)+esa(c),np.clip(k,0,1)*m)
    return w('#7fb0a0',t+.05)+w('#1a0c18',b)+w('#fff9e4',a),w('#fffdf2',ri)
def iri(o,k,look,i,g=0):
    x,y,a,r,e=o;su,gi=apri(o,k,g);E=cr(su)+cr(gi);cx,cy=x+look[0],y+look[1];ir=20.;R=random.Random(i+50);s=f'<path d="{path(E)}" fill="#dcc48a"/>'+sf(x+e*a*.8,y+8,20,22,'#8a4a3a',.7,0)+sf(x-e*a*.85,y+6,14,16,'#b05c44',.7,0)
    for _ in range(8):q=R.choice((-1,1));v=R.uniform(-.02,.36)*a;s+=brush([(x+q*a*1.02,y+v*.7+4),(x+q*a*.82,y+v),(x+q*a*.62,y+v+R.uniform(-5,5))],2.4,.1,.8,'#a83a22',.7)
    s+=f'<circle cx="{cx}" cy="{cy}" r="{ir+4.5}" fill="{INK}"/><circle cx="{cx}" cy="{cy}" r="{ir}" fill="#3a5c58"/>'+sf(cx,cy+9,18,12,'#86b49a',.95,0)+sf(cx-2,cy+15,10,5,'#dcecc4',.8,5)
    for q in range(30):g_=q/30*6.283+R.uniform(-.08,.08);s+=brush([(cx+math.cos(g_)*ir,cy+math.sin(g_)*ir),(cx+math.cos(g_)*ir*R.uniform(.42,.66),cy+math.sin(g_)*ir*R.uniform(.42,.66))],2.8,.02,.9,'#0b2a30' if q%3 else '#c4dcc0',.8)
    s+=f'<circle cx="{cx}" cy="{cy}" r="6.6" fill="#07040e"/>';T=cr(su);s+=f'<path d="{path(T+[(p[0],p[1]+14) for p in T[::-1]])}" fill="#200c14" opacity=".62" filter="url(#b5)"/><ellipse cx="{cx-9}" cy="{cy-3}" rx="4.4" ry="3.6" fill="#fffdf0"/><circle cx="{cx+9}" cy="{cy+9}" r="1.8" fill="#fff"/>'
    return clip(E,s)+brush([(p[0],p[1]+1.5) for p in gi],5,.2,.2,'#f0a070',.8)+brush(gi,4.6,.25,.25)+brush([(p[0],p[1]-1) for p in su],10,.2,.2)
def pelle(H,W,seme=1):
    nz=normali(sfoca(H,4))[2];orl=np.clip((.80-nz)/.55,0,1)
    v=np.clip(.40+.36*rm_(40,3)+.20*np.sin(YY*.045+rm_(30,8)*2.2)+.12*rm_(12,9),0,1);p=fondi(AM,AR,np.clip(v*.72+orl*.55,0,1));p=fondi(p,('#ffeaa0','#e2921e','#6e2a12'),np.clip(1.0*qq(630,226,190,104),0,.9)*(1-orl*.7))   # il cranio e' il punto piu' limpido
    p=fondi(p,AS,np.clip(.45*qq(534,690,50,40)+.3*qq(430,630,44,30)+.35*qq(716,626,62,36)+.35*qq(554,776,70,12)+.6*qq(470,566,60,22)+.6*qq(654,566,70,22)+.6*qq(856,600,26,60),0,.8));return fondi(p,AB,np.clip(W,0,1)*.94)
def testa(ap=.62,look=((5,3),(3,3)),chiusi=0,bocca=0,riso=0,cip=None,g=0):
    H,M,W,G,mo,PR,Sb=capo(bocca,riso,cip,chiusi);p=pelle(H,W);C,sp=ambra(H,p,opaco=W*.7,scuro=.14*sm(640,790,XX)*sm(430,760,YY)+.07*sm(800,860,YY)*(1-W),seme=4)
    cg,_i=squame(46,33,1,1,.5);cp=np.clip(1-cg/.09,0,1)*np.clip(rm_(40,61)*1.1-.35,0,1)*(1-W)*(1-.9*qq(556,560,190,190,2));C=C*(1-cp[...,None]*.5)+esa('#ffd98a')*np.roll(cp,(2,2),(0,1))[...,None]*.16
    H0=sfoca(leviga(H),1);k=np.clip((sfoca(H0,4)-H0-2.8)/2.2,0,1)[...,None]*M[...,None];C=C*(1-k*.85)+esa('#1c0a14')*k*.85
    s=ombra(M,10,18,12,.66)+contorno(M,8,3)+immagine(C,M,1);cr_=masc(cr([(400,330),(396,250),(440,176),(500,132),(570,108),(650,104),(724,126),(784,172),(822,240),(830,310),(800,344),(730,332),(650,350),(566,336),(500,348),(430,332)],True))
    s+=clip(cr([(396,336),(392,250),(436,174),(500,126),(570,104),(650,100),(726,120),(790,170),(830,240),(836,316),(796,350),(730,338),(650,356),(566,342),(500,354),(426,338)],True),dentro_testa())+lucido(sp,M)
    for i,(o,l) in enumerate(zip(OC2,look)):s+=iri(o,ap,l,i,g) if not chiusi else brush(chiuso(o),10,.2,.2)+brush(oq(o,[(-.7,.62),(0,.74),(.7,.62)]),3.4,.4,.5,op=.8)+brush(oq(o,[(-.8,.08),(-.1,.16),(.7,.06)]),3,.4,.5,op=.6)
    if bocca:   # dentro: buio, denti d'ambra consumati, e all'angolo un filo che non si stacca mai del tutto
        Q=cr(SU_)+cr(GB_);C2=lambda c,k:immagine(np.zeros((N,N,3),np.float32)+esa(c),np.clip(k,0,1));mq=masc(Q);s+=C2('#170508',mq)+C2('#8a3a14',.75*qq(556,806,40,9)*mq)
        for x,w_,h_ in((526,17,11),(544,19,13),(565,19,13),(584,16,11)):t_=np.clip(1-((np.abs(XX-x)/(w_/2))**4+(np.abs(YY-768)/h_)**4),0,1)**.5*mq*(YY>764);s+=immagine(luci(sfoca(t_,1.5)*9,('#ffe6a4','#c88a3a','#4a1c14'),base=.40,forza=.5,seme=int(x)),sm(.1,.5,t_)*mq)
        for x0,x1 in((608,604),):h_,t_,T_,u_=tubo_h([(x0-4,768),(x0-2,780),(x1-2,794)],lambda t:7-4*math.sin(math.pi*t)**.8,.9);s+=immagine(luci(np.where(t_>0,h_,0),('#ffd672','#c06c12','#4a1a14'),base=.5,forza=.5,bagno=.8,luc=30,seme=3),t_*sfoca(mq,1))
        s+=brush(GB_,6,.25,.25)
    # china a mano
    for i,((P_,*_x),w) in enumerate(zip(RUG,(6.5,5,7,7,7,7.5,5,4,3))):s+=brush(mv(P_,cip,.6) if i<2 else P_,w,.35,.45,j=.12)
    for o in OC2:s+=''.join(brush(oq(o,L_),w,.4,.45) for L_,w in(([(-.96,.62),(-.3,1.02),(.5,.96),(1.06,.52)],3.6),([(-.86,-.26),(-.1,-.38),(.7,-.28),(1.24,.10)],4.4)))+brush(oq(o,[(-1.22,-.02),(-.8,-.46),(-.05,-.62),(.7,-.52),(1.34,.02)]),7,.3,.35)+brush(oq(o,[(-1.14,.34),(-.6,.80),(.1,.98),(.8,.80),(1.26,.34)]),5.5,.35,.4)+brush(oq(o,[(-.9,.94),(-.2,1.30),(.6,1.22),(1.2,.78)]),4.4,.4,.4)
    s+=brush(mb(LB,riso),8.5,.22,.22)+brush([(518,800+bocca*32),(554,806+bocca*32),(590,800+bocca*32)],5,.45,.5)+''.join(brush([(x,y),(x+(x-554)*.08,y+l)],2.2,.3,.7,op=.7) for x,y,l in((503,752,14),(521,745,17),(535,748,10),(571,745,15),(590,749,17),(611,757,12)))+brush([(486,690),(476,706),(484,721),(498,722)],8,.4,.3)+brush([(586,684),(603,703),(595,723),(578,725)],8,.4,.3)+shape([(492,716),(503,709),(510,716),(504,724)],INK)+shape([(552,717),(566,708),(578,714),(566,724)],INK)+brush([(502,718),(512,731),(526,736),(541,731),(552,718)],8,.3,.3)+brush([(566,596),(572,640),(570,676),(560,700)],5,.5,.5)
    s+=hatch([(824,456),(818,520),(812,590)],[(792,470),(788,530),(784,590)],14,4.2,.06,lo=.4,hi=.95)+hatch([(796,680),(752,746),(700,798)],[(762,670),(722,724),(676,772)],16,4.4,.06,lo=.4,hi=.95)+hatch([(566,590),(574,640),(580,672)],[(540,592),(544,636),(548,664)],9,3.4,.10,lo=.35,hi=1)
    # occhiali: appoggiati sulla pelle, e la pelle ci e' colata sopra
    Hf,F,pf,L=occhiali();v1=[lente(*q) for q in L];s+=''.join(a for a,b in v1)
    F_=F*(1-0*G);s+=ombra(F_,7,13,6,.62)+immagine(np.zeros((N,N,3),np.float32)+esa(INK),np.clip(sfoca(F_,5)*7-.9,0,1))+immagine(luci(Hf,pf,base=.36,forza=.66,cavo=.05,bagno=.95,luc=60,seme=9),F_,1)+''.join(b for a,b in v1)
    dietro=sm(.3,.7,mo)*sm(812,822,XX+rm_(12,8)*3)*M;s+=immagine(C,dietro)+lucido(sp,dietro)+brush([(812,462),(818,480),(812,502)],7,.35,.4)
    s+=brush([(826,452),(856,440),(876,464),(878,524),(864,586)],5.5,.3,.4)+brush([(838,500),(852,486),(860,510),(850,560),(838,580)],6,.3,.4)
    G=np.maximum(G,PR);dv=sfoca(F_,9)*2.2;dv=np.clip(dv,0,1);s+=immagine(np.zeros((N,N,3),np.float32)+esa('#14060c'),np.clip(np.pad(sfoca(G,6),((9,0),(5,0)))[:N,:N]*.7*dv,0,1))+immagine(np.zeros((N,N,3),np.float32)+esa(INK),np.clip(sfoca(G,5)*7-.9,0,1)*np.clip(sfoca(F_,3)*3,0,1))+immagine(C,G)+lucido(sp,G)
    s+=tinta_('#4a1c12',np.clip(np.roll(sfoca(Sb,3),(5,3),(0,1))-Sb*1.2,0,1)*.85*M*(1-sm(.1,.5,F_)))
    for i,(P_,w) in enumerate(SOP):   # la china segue le ciocche delle sopracciglia
        q=cr(mv(P_,cip),False,6);n=len(q);c=w[0]*.42;s+=brush([(x,y+c*(1-.45*k/n)) for k,(x,y) in enumerate(q[1:-1])][::3],2.3,.2,.25,'#7c4a2c',.62)
    return s
# ═══ IL CAMICE: rigido, mai lavato, pieno di gocce indurite
SPA=[(404,896),(322,922),(236,960),(162,1016),(118,1094),(98,1184),(92,1290),(1118,1290),(1110,1190),(1086,1096),(1034,1016),(954,960),(872,922),(796,896),(600,876)]
CA=('#f8f0da','#b3a49a','#33264a');GI=('#9a83b8','#48335f','#150d26')
def MS():return masc(cr(SPA,True))
def stoffa(m,alto,pieghe=(),seme=1,pal=CA,trama=.8,macchia=None,**k):
    H=gonfia(m,alto)
    for q in pieghe:solco(H,*q)
    H+=rm_(26,seme)*2.2+trama*(.5*np.sin((XX-YY*.9)*1.05+rumore((N,N),4,seme+1)*.5)+rumore((N,N),2,seme+2)*.4);H=riempi(H,m);u=np.clip(.55*rm_(24,seme+3)+.35*rm_(8,seme+4)-.45,0,1);p=fondi(pal,('#e6cf9c','#96785a','#33203a'),u*.6)
    if macchia is not None:p=fondi(p,('#f0b04a','#a05c1c','#3a1620'),np.clip(macchia,0,1))
    return ombra(m,9,15,10,.6)+contorno(m,8,seme)+immagine(luci(H,p,base=.42,forza=.60,cavo=.034,grana=.022,seme=seme,**k),m,1)
def camice():
    m=MS();pg=[([(252,956),(226,1030),(212,1110),(204,1210)],14,17,10),([(956,972),(984,1056),(996,1140),(1000,1210)],14,17,-10),([(170,1010),(226,1044),(300,1052)],12,13,8),([(1050,1040),(980,1066),(900,1070)],12,12,-8),([(318,1010),(344,1090),(350,1210)],12,10,7),([(130,1100),(170,1124),(214,1120)],10,10,7),([(1090,1120),(1050,1146),(1000,1140)],10,10,-7)]
    s=stoffa(m,98,pg,111,macchia=.8*qq(330,980,70,60)*np.clip(rm_(12,7)+.6,0,1)+.8*qq(930,990,80,50)*np.clip(rm_(12,8)+.6,0,1),verde=.6,scuro=.10*sm(980,1200,YY)+.09*sm(760,1090,XX))
    s+=''.join(brush(P_,w,.3,.5) for P_,w in(([(254,958),(228,1030),(214,1110),(206,1210)],8),([(956,972),(984,1056),(996,1140),(1000,1210)],9),([(170,1010),(226,1044),(294,1052)],6),([(1050,1040),(980,1066),(910,1070)],6),([(130,1100),(170,1124),(210,1120)],5)))
    return s+hatch([(1078,1080),(1096,1200)],[(1030,1096),(1040,1200)],16,4.6,.05,lo=.4,hi=.95)+hatch([(124,1100),(108,1200)],[(156,1110),(146,1200)],9,4,.05,lo=.4,hi=.9)
def gilet():
    m=masc([(450,900),(760,900),(780,960),(700,1180),(640,1290),(560,1290),(500,1180),(420,960)]);sp_=np.abs(((XX+YY*.6*np.sign(((XX/26)%2)-1))/7)%2-1);H=sp_*1.6
    s=stoffa(m,40,[([(604,1000),(606,1200)],7,8,0)],121,GI,.6);return s+''.join(brush([(x,y),(x+(9 if (x//18)%2 else -9),y+13)],2.6,.2,.3,'#c4aede',.34) for x in range(436,790,18) for y in range(930,1210,15))+brush([(612,960),(613,1100),(612,1230)],7,.05,.05)
def baveri():
    A=[(424,872),(372,890),(328,930),(306,986),(312,1016),(356,1026),(330,1062),(392,1140),(470,1222),(556,1300),(566,1210),(530,1100),(486,990)];B=[(782,872),(832,890),(880,930),(906,986),(900,1016),(856,1028),(884,1062),(826,1140),(742,1222),(664,1300),(650,1210),(684,1100),(728,990)];s=''
    for Q,sd,c in((A,131,(470,1060)),(B,132,(744,1060))):
        m=masc(cr(Q[:4])+Q[4:8]+cr(Q[8:]));s+=stoffa(m,30,[],sd,macchia=.7*qq(c[0],930,70,50)*np.clip(rm_(10,sd)+.5,0,1),scuro=.05*(sd==132));I=[((x*10+c[0])/11,(y*10+c[1])/11) for x,y in cr(Q[1:4])+Q[4:9]];s+=''.join(brush(I[i:i+3],3,.2,.2,'#5a4460',.85) for i in range(0,len(I)-3,3))
    return s
# ═══ LA RESINA che ha preso tutto il resto: un velo solo, versato. Le gocce si staccano dal bordo senza attaccature
def dist_(P_):   # distanza con segno da un poligono (negativa dentro)
    s,d,t,z=lin(P_+[P_[0]],3000,liscia=False);m=masc(P_)>.5;return np.where(m,-d,d)
def colata(P_,r0,r1,g=0.,n=10):   # goccia che scende: raggio r0 in alto, r1 a meta', g di pancia in fondo
    s,d,t,z=lin(P_,3000,n);r=r0+(r1-r0)*np.minimum(1,t/.55)**.6+g*sm(.62,.95,t);return d-r
def fuso(A,B,k):h=np.clip(.5+.5*(B-A)/k,0,1);return B*(1-h)+A*h-k*h*(1-h)
def velo(D,spess,giri,seme,sotto=None):   # dal contorno al volume: orlo tondo come l'acqua, dentro onde lente
    D=D+rm_(14,seme)*1.6;m=np.clip(.5-D,0,1);H=gonfia(m,spess,giri,3)+(rm_(30,seme+1)*2.2+rm_(12,seme+2)*.7)*sm(0,14,-D)
    return riempi(H if sotto is None else H+sotto,m),m
def vernice(H,m,seme,D,opaco=.90,scuro=None,bolle=(),largo=6,brace=.62,ombre=1):
    nz=normali(sfoca(H,2))[2];o=np.clip((.86-nz)/.5,0,1);fi=sm(3,26,-D);v=np.clip(.38+.34*rm_(30,seme)+.16*rm_(10,seme+1),0,1);p=fondi(('#ffdc7c','#d5801c','#4a1a16'),AR,np.clip(v*.55+o*.6+fi*.18,0,1));p=fondi(p,('#ffeaa0','#e2921e','#6e2a12'),np.clip(rm_(34,seme+2)*.55,0,.6)*(1-o));C,sp=ambra(H,p,seme=seme,scuro=scuro,brace=brace)
    a=m*np.clip(opaco+(1-opaco)*(o*1.2+(1-fi)*.7),0,1);k=sfoca(m,largo*.8);k=k+.35*(np.pad(k,((2,0),(2,0)),mode='edge')[:N,:N]-k);v=np.clip(.16+.05*rm_(26,seme),.05,.3)
    f=(1-sm(.60,.95,sfoca(m,1.6)))[...,None]*.85;C=C*(1-f)+esa('#2a0b12')*f
    return (ombra(m,9,16,10,.62)+ombra(m,3,5,3,.4) if ombre else '')+tinta_('#240a12',(k-v)*8)+immagine(C,a)+''.join(bolla(*b) for b in bolle)+lucido(sp,m)
CX,CY,CZ=600,1104,.60   # il ciondolo: dove sta e quanto e' grande
COR=[[(486,800),(474,850),(476,900),(500,962),(546,1010),(CX+1,CY-73)],[(730,800),(740,850),(736,900),(706,960),(650,1008),(CX+4,CY-73)]]   # il cordino: scende da dietro il collo, la resina lo ha coperto, poi torna libero sul petto
def cordone(k):return filo_(COR[k],11,CU,21+k)
def scialle():
    A=[(480,700),(484,770),(480,826),(462,866),(430,890),(390,906),(342,922),(284,946),(226,978),(196,1020),(222,1034),(276,1012),(318,1000),(364,998),(400,1012),(438,992),(476,972),(520,984),(556,966),(596,972),(640,968),(676,982),(716,964),(756,974),(786,990),(818,980),(850,950),(890,944),(940,958),(990,990),(1030,1010),(1040,1000),(1002,966),(940,936),(872,908),(806,896),(764,880),(738,850),(730,800),(730,700)]
    D=dist_(cr(A,True,5))
    for P_,a,b,g in(([(230,1000),(196,1060),(184,1124)],20,9,5),([(286,985),(270,1060),(276,1152)],25,10,8),([(334,980),(330,1020),(334,1052)],18,7,3),([(402,985),(392,1050),(398,1118)],26,11,8),([(450,975),(446,1010),(448,1034)],16,7,3),([(782,968),(784,1034),(778,1088)],24,11,7),([(738,962),(736,994),(733,1012)],14,6,3),([(1018,990),(1058,1056),(1072,1130)],22,10,7)):D=fuso(D,colata(P_,a,b,g),22)
    H,m=velo(D,26,150,141);sch=qq(604,836,190,84,2);mc=masc(cr([(478,690),(484,790),(480,846),(456,896),(428,940),(520,1000),(610,1020),(700,1000),(790,940),(752,890),(732,846),(730,790),(734,690)],True));C_=gonfia(mc,84)
    for q in(([(520,800),(540,880),(588,960)],10,20,14),([(690,800),(676,880),(628,960)],11,22,-14),([(596,850),(604,900),(608,950)],9,8,8),([(480,858),(556,886),(640,880),(738,852)],6,9,7),([(470,896),(556,922),(660,916),(748,890)],6,8,6)):solco(C_,*q,a=.25,b=.35)
    H=np.where(mc>.02,somma(H,np.where(mc>.02,C_,-1e3),22),H)
    st=sfoca(np.random.default_rng(72).standard_normal((N,N)).astype(np.float32),4);st=sum(np.roll(st,d,0) for d in range(-48,49,6));H=H+st/st.std()*1.3*sm(4,20,-D)
    s=vernice(riempi(H,m),m,141,D,.86,scuro=.34*sch+.04*sm(640,740,XX)*(1-sm(840,920,YY)),bolle=((312,962,6),(330,972,3),(274,1144,6),(398,1110,6),(452,934,7),(468,944,4),(756,930,7),(772,918,4),(866,936,6),(1071,1122,6),(966,964,4),(779,1080,5),(240,1000,4)))
    s+=brush([(522,850),(542,900),(576,950)],6,.5,.5)+brush([(690,840),(676,896),(640,946)],6.5,.5,.5)+brush([(492,872),(556,890),(604,892)],4,.4,.6)+brush([(728,862),(684,880),(640,888)],4,.4,.6)+hatch([(732,770),(732,846),(750,884)],[(694,780),(694,850),(708,894)],11,4.2,.06,lo=.4,hi=.95)
    return s,m
def corpo_():
    a=cordone(0)+cordone(1);s,m=scialle();y=np.clip(sfoca(m,1.5),0,1)*sm(848,930,YY)
    f=io.BytesIO();Image.fromarray((y*255).astype('uint8')).save(f,'PNG');b=base64.b64encode(f.getvalue()).decode()
    return a+s+f'<mask id="dentro" maskUnits="userSpaceOnUse" x="0" y="0" width="1200" height="1200"><image width="1200" height="1200" href="data:image/png;base64,{b}"/></mask><g mask="url(#dentro)" opacity=".40">{a}</g>'   # visto attraverso l'ambra
def asta_h(P_,w,pal,seme,facce=0,bagno=.5):
    H,m,T,u=tubo_h(P_,lambda t:w,.9)
    if facce:H=np.where(m>0,w*.42-np.maximum(0,np.abs(u)-.36)*w*.40,0)
    return H,m,T,u,ombra(m,6,10,5,.6)+contorno(m,6,seme)+immagine(luci(riempi(np.where(m>0,H,0),m,3),pal,base=.42,forza=.62,cavo=.05,bagno=bagno,luc=40,seme=seme),m,1)
def taschino():
    s='';g=masc([(812,1070),(1010,1056),(1016,1290),(818,1290)])
    # matita, stilografica, provetta: tutte prese
    _,_,_,_,a=asta_h([(842,1004),(860,1140)],19,('#cfd88e','#748440','#2c3420'),171,1,.25);s+=shape([(829,1008),(833,976),(853,1003)],INK)+a+shape([(833.5,1006),(835.5,985),(849.5,1003)],'#e0bb86')+shape([(834.6,993),(835.4,983),(840.5,991)],'#1a1020')+brush([(842,1030),(852,1034)],2.6,.2,.4,'#39421f')+brush([(847,1047),(856,1045)],2.2,.2,.4,'#39421f')
    _,_,_,_,b=asta_h([(902,994),(908,1140)],22,('#a58cbc','#43305a','#140b1e'),172,0,.9);s+=b+filo_([(908,996),(910,1024),(911,1058)],6,OTT,173,0)+filo_([(893,1062),(904,1064),(916,1061)],6,OTT,174,0)
    H,m,T_,u=tubo_h([(970,1000),(957,1140)],lambda t:34,.9);liq=m*sm(.20,.22,T_+.015*u);p=fondi(('#e8f4e4','#7fa698','#2c4048'),('#e6ff8c','#86c832','#234a1c'),liq);C=luci(riempi(np.where(m>0,H,0),m,3),p,base=.44,forza=.5,bagno=.9,luc=50,seme=175);k=(np.exp(-((u+.55)/.12)**2)*.5+np.exp(-((u-.72)/.16)**2)*.30)*m;C=C+(1-C)*k[...,None]*esa('#f6ffdc')
    s+=ombra(m,6,10,5,.6)+contorno(m,6,175)+immagine(C,m,1)+filo_([(950,996),(970,1000),(991,999)],9,('#eef8ee','#8fb4a6','#33484e'),176,0)+bolla(962,1050,4)+bolla(968,1070,3)+bolla(958,1078,2.4)
    # tasca
    To=[(812,1094),(860,1102),(920,1102),(972,1092),(1012,1076),(1016,1290),(818,1290)];m=masc(To);s+=tinta_('#060410',np.roll(sfoca(m,8),-7,0)*.6*(1-m)*sm(1050,1098,YY))+stoffa(m,30,[([(830,1130),(834,1200)],8,6,4),([(960,1110),(968,1200)],8,7,-5)],161,scuro=.05*sm(1100,1200,YY))
    s+=''.join(brush([(820+k*13.4,1114+math.sin(k/14*3.14)*6-k*1.1),(828+k*13.4,1114+math.sin((k+.6)/14*3.14)*6-k*1.1)],3,.2,.2,'#5a4460',.85) for k in range(14))
    D=dist_(cr([(822,1092),(846,1082),(872,1086),(900,1084),(932,1084),(962,1072),(990,1070),(1004,1080),(980,1096),(940,1110),(896,1114),(850,1110)],True,5))
    for P_,a,b,g_ in(([(856,1072),(860,1092)],11,15,0),([(907,1068),(909,1094)],13,16,0),([(963,1052),(960,1084)],19,22,0),([(842,1100),(838,1128),(841,1152)],13,6,4),([(884,1106),(888,1136),(885,1156)],13,6,3),([(934,1104),(939,1150),(934,1200)],18,8,6),([(982,1086),(988,1108),(986,1122)],11,5,4)):D=fuso(D,colata(P_,a,b,g_),13)
    H,m=velo(D,17,60,151);return s+vernice(H,m,151,D,.80,bolle=((880,1098,4),(952,1088,5),(934,1192,4),(908,1080,3)))
# ═══ L'ASSISTENTE: un punteruolo, quaranta milioni di anni di servizio, chiuso nel suo blocco
def punteruolo():   # di profilo, guarda a sinistra; tutto volume, niente tratti
    PI=('#b4dc9c','#1f4a3e','#070812');PV_=('#c58ed0','#3e1e52','#0c0616');CH=('#b87a48','#381a1a','#0c060c');H=np.full((N,N),-1e3,np.float32);M=np.zeros((N,N),np.float32);KZ=np.zeros((N,N),np.float32);R=random.Random(9)
    def z(P_,w,su=0.):   # un segmento di zampa: grosso in mezzo, stretto al giunto
        nonlocal H,M,KZ
        h,t_,T,u=tubo_h(P_,lambda t:w*(.62+.55*math.sin(math.pi*min(1,t*1.1))**.8),.9);H=np.where(t_>0,np.maximum(H,h+su),H);M=np.maximum(M,t_);KZ=np.maximum(KZ,t_)
    def zampa(A,B,C_,D_,w,su=0.):
        z([A,((A[0]+B[0])/2,(A[1]+B[1])/2-2),B],w,su);z([B,((B[0]+C_[0])/2+1,(B[1]+C_[1])/2),C_],w*.55,su);q=[(C_[0]+(D_[0]-C_[0])*k/3,C_[1]+(D_[1]-C_[1])*k/3) for k in range(4)]
        for a,b in zip(q,q[1:]):z([a,b],w*.42,su)
        z([D_,(D_[0]-4,D_[1]+5)],2.6,su);z([D_,(D_[0]+3,D_[1]+6)],2.4,su)
    zampa((664,1044),(694,1050),(704,1076),(716,1080),11);zampa((612,1044),(626,1066),(618,1090),(628,1098),10);zampa((576,1030),(556,1056),(562,1082),(550,1090),9);zampa((638,1048),(664,1068),(670,1098),(684,1103),12.5,2);zampa((588,1036),(590,1064),(580,1092),(566,1100),12,2)
    KS=np.full((N,N),-1e3,np.float32);KM=np.zeros((N,N),np.float32)
    def el(x,y,a,b,r,h,su=0):
        nonlocal KS,KM
        X,Y=loc(x,y,r);d=(X/a)**2+(Y/b)**2;KS=np.maximum(KS,np.where(d<1,np.sqrt(np.clip(1-d,0,1))*h+su,-1e3));KM=np.maximum(KM,np.clip((1-np.sqrt(d))*min(a,b)+.5,0,1));return X,Y,d
    h,t_,T,u=tubo_h([(560,1024),(538,1030),(522,1048),(514,1076)],lambda t:17-8.5*t+3.5*float(sm(.84,1,t)),.9);h=np.where(t_>0,h-1.0*np.exp(-((u+.1)/.18)**2),h);KS=np.maximum(KS,h);KM=np.maximum(KM,t_)
    el(560,1018,20,17.5,12,17);X0,Y0,d0=el(586,1017,26,27,8,24);X,Y,d=el(640,1020,58,39,9,38)
    e=(d<1)*1.;Yc=Y/np.sqrt(np.clip(1-(X/62)**2,.08,1));rg=((Yc/6.4)%1-.5);KS-=e*1.9*np.exp(-(rg/.16)**2)+e*1.5*np.exp(-(rg/.2)**2)*np.clip(np.sin(X*.9),0,1);KS-=2.2*np.exp(-((Y+9-X*.05)/1.4)**2)*e;KS-=((d0<1)&(d>=1))*1.1*np.clip(np.sin(X0*1.15)*np.sin(Y0*1.05)*2.4,0,1)
    H=np.where(KM>.02,np.maximum(H,KS+6),H);M=np.maximum(M,KM);KZ=KZ*(1-KM)
    bz=KZ.copy();KZ*=0;z([(536,1038),(516,1032),(500,1018)],4,10);z([(500,1018),(494,1028)],4.4,10);z([(494,1028),(489,1038),(486,1048)],8,10)
    KZ=np.maximum(KZ,bz);H=riempi(np.where(M>.02,np.maximum(H,0),0),M,3);p=fondi(PI,PV_,np.clip(.5+.55*np.sin((XX-YY*1.2)*.04-1.88)+.25*rm_(12,5),0,1));p=fondi(p,CH,KZ*.92);p=fondi(p,('#f3c477','#8a4a1c','#2a0e12'),.12+YY*0)   # l'ambra tinge tutto
    C=luci(leviga(H,0),p,base=.32,forza=.78,cavo=.08,bagno=.75,luc=38,seme=4);f=(1-sm(.45,.88,sfoca(M,1.2)))[...,None];C=C*(1-f)+esa('#1c0a0c')*f;k=sfoca(M,2.6);s=tinta_('#5a1f08',sfoca(M,9)*.55)+tinta_('#1c0a0c',(k-.22)*3.2)+immagine(C,M)
    # occhio composto: nero, lucido, a cellette
    X,Y=loc(555,1014,20);d=(X/8.6)**2+(Y/10.4)**2;m=np.clip((1-np.sqrt(d))*8.6+.5,0,1);h=np.sqrt(np.clip(1-d,0,1))*9;h-=.55*(np.sin(X*2.3)*np.sin(Y*2.1+X*1.1)>0);return s+tinta_('#1c0a0c',(sfoca(m,1.8)-.16)*3)+immagine(luci(h,('#d8a4b8','#3a1430','#08040c'),base=.34,forza=.75,bagno=1.,luc=26,seme=6),m)
BX,BY,BR=602,1028,-5.
def loc(x,y,r):c,s=math.cos(math.radians(r)),math.sin(math.radians(r));return (XX-x)*c+(YY-y)*s,-(XX-x)*s+(YY-y)*c
def filo_(P_,w,pal=OTT,seme=1,tacche=1,filo=6):
    H,m,T,u=tubo_h(P_,lambda t:w,.9);H=np.where(m>0,H-(1.0*np.abs(np.sin(T*len(P_)*26+u*1.4)) if tacche else 0),0);return ombra(m,5,8,4,.6)+contorno(m,filo,seme)+immagine(luci(riempi(H,m,3),pal,base=.40,forza=.64,cavo=.06,bagno=.6,luc=30,seme=seme),m,1)
PIE=[(-98,-84),(-52,-98),(10,-101),(66,-98),(104,-78),(116,-34),(113,20),(118,62),(100,92),(50,99),(-8,96),(-62,101),(-104,86),(-117,44),(-111,-8),(-115,-52)]   # un pezzo d'ambra vero: spigoli consumati, nessun lato uguale
P_B=lambda L:[(BX+x*math.cos(math.radians(BR))-y*math.sin(math.radians(BR)),BY+x*math.sin(math.radians(BR))+y*math.cos(math.radians(BR))) for x,y in L]
def blocco():
    Q=cr(P_B(PIE),True,6);D=dist_(Q);m=np.clip(.5-D,0,1);X,Y=loc(BX,BY,BR);c=np.clip(-D,0,200);R_=22.;H=np.where(c<R_,np.sqrt(np.clip(c*(2*R_-c),0,None)),R_)*1.05+rm_(44,4)*2.6+rm_(14,9)*.35
    for x,y,rx,ry,h,r in((694,944,34,14,-11,28),(498,1098,18,30,-10,30),(690,1118,30,13,-9,-24),(508,952,20,12,-7,-40)):bozza(H,x,y,rx,ry,h,r,3)
    H=riempi(np.where(m>.02,sfoca(H,1.4),0),m);v=np.clip(.45+.4*rm_(34,6)+.15*np.sin(Y*.06+rm_(20,7)*1.4),0,1);bo=np.clip(1-c/26,0,1)*m;p=fondi(('#ffeb9c','#eaa22a','#7e3410'),('#ffbd4c','#b8641a','#4a1a14'),np.clip(v*.55+bo*.6,0,1));C,sp=ambra(H,p,luce=.48,brace=.60,seme=17,viola=.2)
    lu=qq(BX+30,BY+40,100,70);C=C+(1-C)*(lu*.40*(1-bo))[...,None]*esa('#ffdc6a')
    s=ombra(m,10,18,11,.75)+contorno(m,9,9)+immagine(C,m,1)+tinta_('#7a3208',.40*qq(628,1072,88,34)*m)+scaglia(672,970,34,12,-14,.7)+scaglia(536,1100,26,8,14,.6)+punteruolo()
    # davanti all'insetto c'e' ancora ambra
    s+=tinta_('#ffb43c',(.08+.14*np.clip(rm_(26,31),0,1)+.26*qq(704,1030,26,60))*m*(1-bo*.5))+''.join(bolla(*q) for q in((534,980,7),(548,968,4),(524,996,3),(690,998,6),(698,986,3),(642,1108,5),(528,1112,4),(612,956,4),(664,1116,4),(580,970,3)))
    ri=np.clip(1-np.abs(X*.86+Y*.5+70)/8,0,1)*sm(-96,-50,Y)*(1-sm(0,56,Y))*.42+np.clip(1-np.abs(X*.86+Y*.5+51)/3,0,1)*sm(-92,-50,Y)*(1-sm(-20,30,Y))*.30;s+=lucido(np.clip(sp+ri*(1-bo),0,1),m);return s
def ciondolo():   # disegnato in grande e poi rimpicciolito: i dettagli restano fini
    g=[(x*1.045,y*1.05) for x,y in PIE];O=P_B(g);s=blocco();s+=filo_(O+O[:1],12,OTT,30,1,9)   # castone d'ottone che segue la pietra
    for a,b,c in(((-122,-20),(-106,-17),(-93,-19)),((121,30),(106,28),(92,33)),((-34,106),(-32,92),(-28,80)),((52,106),(51,92),(47,80)),((-70,-103),(-65,-89),(-60,-78)),((78,-104),(73,-90),(68,-80))):   # griffe
        H,m,T_,u=tubo_h(P_B([a,b,c]),lambda t:14-5*t,.8);s+=ombra(m,4,7,3,.6)+tinta_('#1c0a10',(sfoca(m,2.4)-.14)*4)+immagine(luci(riempi(H,m,3),OTT,base=.44,forza=.6,bagno=.8,luc=30,seme=34),m,1)
    s=s+filo_([(576,904),(581,880),(598,870),(615,880),(617,904),(605,920),(586,918),(576,904)],9,OTT,33,1,5)
    return f'<g transform="translate({CX} {CY}) rotate(3) scale({CZ}) translate({-BX} {-BY})">{s}</g>'
PEZZI=[camice,gilet,baveri,taschino,corpo_,ciondolo,testa]
def fai(k):random.seed(707+k);_n[0]=k*1000+500;return PEZZI[k]()
# ═══ LE ESPRESSIONI: cambia solo la testa. "guarda" = controlla la colata, in basso alla sua destra
VOLTI={'':{},'-chiusi':dict(chiusi=1),'-parla':dict(bocca=1),'-contento':dict(ap=.70,g=.7,riso=1.5,cip=(2,0,-12,-22),look=((3,1),(1,1))),'-duro':dict(ap=.40,riso=-.5,cip=(17,-2,17,-3),look=((4,6),(2,6))),'-guarda':dict(ap=.44,cip=(5,2,-7,-13),look=((-15,11),(-17,11)))}
def lavoro(j):
    if isinstance(j,int):return fai(j)
    random.seed(707+6);_n[0]=6500;return testa(**VOLTI[j])
if __name__=='__main__':
    from multiprocessing import Pool
    F=['' if f=='.' else f for f in sys.argv[1:]] or [*VOLTI]
    with Pool(4) as p:r=p.map(lavoro,[*range(len(PEZZI)-1),*F],1)
    for f,t in zip(F,r[len(PEZZI)-1:]):scrivi('resina'+f,''.join(r[:len(PEZZI)-1])+t)
