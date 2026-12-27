# le quattro fasi prima del Fior di Marea: la pazienza che finisce. 0: una testa di pietra dorme mezza sepolta e soffia via la polvere. 1: e' fuori, il primo sassolino gli gira attorno e lui apre un occhio.
# 2: e' cresciuto sul gambo, i sassi sono sei, stringe i denti e uno comincia a ballare. 3: urla, il dente vola via, e il gambo si strappa: resta attaccato per quattro fibre. python3 marea_fasi.py [0 1 2 3] -> strati/marea-N.svg, marea-N-corpo.svg, marea-N.json
import sys,json
import marea as g
from marea import *
F=0;NOMI=('XX','YY','masc','brush','shape','clip','tubo_h','solco','bozza')
def _pari():globals().update({n:getattr(g,n) for n in NOMI})
def dentro_viso():g.entra(g.PIC);_pari()
def fuori():g.foglio();_pari()
LETT.update({'F':[[(.10,1),(.08,.02),(.84,.0)],[(.08,.48),(.62,.46)]],'1':[[(.20,.22),(.50,0),(.52,1)]],'0':[[(.5,0),(.08,.24),(.06,.72),(.46,1),(.86,.74),(.88,.24),(.5,0)]]})
SCRITTE=(('STO BUONO',112,24),('RESPIRO',98,26),('CONTO FINO A 10',146,23),('ORA BASTA',112,24))
# raggio, centro, quanto e' stretta, quanto e' storta, giro del viso
CORPO=((176,600,888,.90,.022,-10),(207,600,750,.89,.016,-5),(238,602,546,.93,.010,-9),(277,604,396,.97,.004,-8))
CALMO=NAS=g.NAS
B_=g.PIEG   # 0-1 naso; 2-5 borse; 6-9 zampe; 10-12 ciglio; 13-14 guance; 15 mento; 16-17 fronte
FRONTE=([(452,276),(512,262),(566,262),(622,260),(680,262),(738,280)],6.4,17,7),([(474,238),(530,226),(590,224),(650,226),(712,242)],5.6,14,6),([(506,204),(560,194),(620,194),(676,206)],5,11,5)
PIE_=(B_[0:6]+B_[6:10]+FRONTE[:2],
      B_[0:10]+B_[13:15]+(FRONTE[0],([(470,238),(530,228),(590,222),(650,208),(716,212)],5.6,14,6),([(580,322),(586,348)],5.4,14,4)),
      B_[0:15]+B_[16:18]+(([(470,560),(478,604),(498,640)],5,13,6),([(718,556),(712,600),(694,632)],5,13,-6)),
      (([(556,500),(512,530),(472,580),(452,650),(462,716)],8.4,22,10),([(632,500),(678,528),(722,574),(744,640),(738,704)],8.4,22,-10))+B_[2:13]+(([(420,520),(424,590),(436,660)],5.4,15,6),([(774,512),(774,580),(766,650)],5.4,15,-6),([(566,750),(608,742),(652,746)],6.4,14,5))+B_[16:18])
QUALI=((1,2,10),(0,1,2,5,9),(0,1,2,4,5,6,9,10,12),tuple(range(len(g.CRA))));CRE_=((),(g.CREPE[0],),(g.CREPE[0],g.CREPE[1],g.CREPE[3]),g.CREPE+([(742,88+20),(728,132),(742,150),(734,176)],[(384,470),(402,486),(398,506),(416,520)]))
# l'anello: semiassi, centro, quali sassi (numero nel fiore finito, posto nel giro, distanza, grandezza)
AN=(None,(318,104,600,772),(410,138,602,592),(484,162,602,464))
SAS_=((),((8,-.16,1.,1.12),),((2,1.02,1.03,.86),(8,.12,.97,1.),(5,2.55,1.02,.9),(11,3.55,.98,.95),(15,5.55,1.03,.95),(21,1.86,1.05,1.)),
      tuple((i,None,None,1.) for i in(0,2,4,8,10,11,12,13,15,16,18,20,22,23)))
def imposta(f):
    global F,CRA_
    F=f;r,x,y,sx,ru,gi=CORPO[f];g.RP,g.PX,g.PY,g.SX,g.RUV=float(r),float(x),float(y),sx,ru;g.KP=r/290;k=g.KP;ks=(.98,.98,.94,.90)[f];g.PIC=Posto(595,440,x-8*k,y-28*k,ks*k,gi,k**.42);g.LID=((1,1),(1,0),(0,0),(0,0))[f];g.PIEG=PIE_[f];g.CRA=tuple({2:(806,206,26,.75),1:(500,116,19,.6) if f<2 else CRA_T[1]}.get(i,CRA_T[i]) for i in QUALI[f]);g.CREPE=CRE_[f];g._f=None
    if AN[f]:g.AX,g.AY,g.OX,g.OY=map(float,AN[f])
    fuori()
CRA_T=g.CRA
# ═══ GLI OCCHI
def chiuso(i):   # la palpebra e' la stessa pelle: qui solo le linee, le ciglia e il sopracciglio
    dentro_viso();(x,y),v=g.OCC[i],(1 if i==0 else -1);L=[(x-v*56,y+8),(x-v*34,y+19),(x-v*4,y+25),(x+v*28,y+21),(x+v*55,y+9)];s=brush(L,11,.12,.12)+brush([(a,b+7) for a,b in L[1:-1]],3.6,.3,.3,'#d89084',.55)+brush([(x-v*60,y-8),(x-v*36,y-27),(x-v*2,y-34),(x+v*32,y-27),(x+v*58,y-6)],5.6,.25,.3)+brush([(x-v*44,y-2),(x-v*6,y-12),(x+v*34,y-6)],3.4,.35,.5,INK,.72);C_=cr(L,False);R=random.Random(60+i)
    for j in range(15):a=at(C_,.06+.88*j/14);l=R.uniform(8,15);z=(j/14-.5)*-v*9;s+=brush([(a[0],a[1]+2),(a[0]+z*.4,a[1]+l*.6),(a[0]+z,a[1]+l)],3.2,.05,.9,INK,.9)
    for j in range(7):t=j/6;s+=brush([(x-v*(50-88*t),y-20-9*math.sin(math.pi*t)),(x-v*(46-84*t),y-12-9*math.sin(math.pi*t))],2.6,.1,.8,INK,.6)
    s+=ciglio(i,0 if F==0 else 2,.86);fuori();return s
def ciglio(i,ci,k=1.):   # il sopracciglio, pelo per pelo
    (x,y),v=g.OCC[i],(1 if i==0 else -1);R=random.Random(80+i);B=cr([(x-v*82,y-40+ci),(x-v*50,y-58+ci),(x-v*10,y-60+ci*.8),(x+v*28,y-52+ci*.4),(x+v*58,y-40)],False);s=''
    for w in range(2):
        for j in range(44):t=(j+.5*w)/44;a=at(B,t);l=R.uniform(10,18)*(.55+.8*math.sin(math.pi*min(1,t*.86+.14)))*k;h=(-math.pi if v>0 else 0)+v*(.10+.75*t)+R.uniform(-.25,.25);s+=brush([(a[0]+R.uniform(-2,2),a[1]+R.uniform(-4,5)),(a[0]+l*.5*math.cos(h),a[1]+l*.5*math.sin(h)-1),(a[0]+l*math.cos(h+.18*v),a[1]+l*math.sin(h+.18*v))],R.uniform(3.6,5.6),.05,.85,INK,.95)
    return s
def occhi_():
    fuori()
    if F==0:return chiuso(0)+chiuso(1)
    if F==1:return chiuso(0)+g.occhio(1,1.05,3520,24,0,8.,-10)
    if F==2:return g.occhio(0,.50,3500,6,1,6.6,4)+g.occhio(1,.56,3520,-2,1,6.6,16)
    return g.occhio(0,1.45,3500,8,1,5.2,-10,1.22)+g.occhio(1,1.50,3520,2,1,5.2,-6,1.22)
# ═══ LE BOCCHE
def denti(D,su,giu,b0,b1,seme,balla=None):   # due file; b0 e b1: dove finiscono i denti di sopra e di sotto
    R=random.Random(seme);t='';n=0;ul=''
    for fila,X in((1,su),(0,giu)):
        for i in range(len(X)-1):
            if fila and i==3 and balla=='via':continue
            a,b=X[i]+1.3,X[i+1]-1.3;q=(a+b)/2;bd=float(np.interp(q,*(b0 if fila else b1)))+R.uniform(-2,2);y0,y1=(bd-62,bd) if fila else (bd+62,bd);k=1 if fila else -1;P=[(a,y0),(b,y0),(b+.8,(y0+y1)/2),(b-2.6,y1-4*k),(q+R.uniform(-3,3),y1+1.2*k),(a+2.6,y1-4*k),(a-.8,(y0+y1)/2)]
            if fila and i==3 and balla=='balla':c=(q,bd-34);h=.46;P=[(c[0]+(x-c[0])*math.cos(h)-(y-c[1])*math.sin(h)+4,c[1]+(x-c[0])*math.sin(h)+(y-c[1])*math.cos(h)+17) for x,y in P]
            m=masc(cr(P,True,5));z=posa(scur(luci(gonfia(m,9*g.PIC.k/.9,70)+rm_(4,seme+i)*.6,fondi(DENTI,('#b89058','#684628','#2a1414') if (i+fila)%3 else SASSO,np.clip(.30+.3*rm_(12,seme+1+i),0,1)),base=.36,forza=.60,seme=seme+2+i+9*fila,cavo=.03,bagno=.3,luc=26),.44*(sm(22,48,bd-YY) if fila else sm(18,40,YY-bd))),m,3.8*g.PIC.kw,seme+3+i,(1,4,4,.6));n+=1
            if fila and i==3 and balla=='balla':ms=masc(cr([(a-1,612),(b+3,612),(b+2,626),(q+3,633),(a,627)],True,6));ul=posa(luci(gonfia(ms,8,50),('#d05a50','#7c1e28','#28060f'),base=.32,forza=.6,seme=seme+60,bagno=.3,luc=26),ms,3.2,seme+61,None)+z
            else:t+=z
    return t+ul
def bocca_():
    if F==0:return ''   # e' sotto la polvere
    dentro_viso();s=''
    if F==1:   # chiusa, tirata: cerca di stare calmo
        s=g.labbro([(500,652),(530,664),(566,671),(604,671),(642,664),(682,646)],lambda t:7+17*math.sin(math.pi*t)**.8,3640,1)+g.labbro([(494,650),(526,641),(560,635),(588,637),(602,639),(618,635),(654,633),(690,641)],lambda t:7+12*math.sin(math.pi*t)**.7,3650,-1)+brush([(490,654),(528,653),(566,653),(602,656),(640,651),(676,647),(698,640)],6.6,.15,.15)+brush([(488,650),(478,662),(480,676)],5.4,.1,.6)+brush([(698,638),(710,648),(710,662)],5.4,.1,.6)
        fuori();return s
    if F==2:BO=[(482,634),(520,618),(560,611),(600,609),(642,609),(684,614),(718,628),(700,656),(662,672),(612,678),(556,674),(508,660)];b0=([482,600,718],[640,643,637]);b1=([482,600,718],[643,647,640]);su=[486,515,546,577,609,641,672,700,720];gi=[498,526,555,584,613,642,670,698]
    else:BO=[(488,654),(504,610),(544,580),(596,570),(650,572),(698,592),(724,634),(716,676),(682,704),(622,716),(558,710),(508,686)];b0=([488,600,724],[640,622,634]);b1=([500,610,716],[672,682,666]);su=[492,522,556,590,626,662,694,722];gi=[512,540,570,601,633,664,692]
    D=cr(BO,True,8);m=masc(D);s=immagine(rampa(('#6a2438','#2a0a1a','#0a030a'),np.clip((.30 if F==3 else .40)+.12*rm_(14,3600)+(.30*sm(690,640,YY)-.34*np.exp(-(((XX-606)/60)**2+((YY-640)/30)**2)) if F==3 else 0),0,1)),m);t=''
    if F==3:   # la lingua, e il buco rosso dove c'era il dente
        LI=[(528,722),(534,686),(560,665),(592,666),(606,672),(622,665),(656,663),(684,682),(692,722)];ml=masc(cr(LI,True,8));H=gonfia(ml,40*g.PIC.k,600)+rm_(6,3680)*2-7*np.exp(-((XX-607)/7)**2)*sm(666,688,YY);t+=posa(scur(luci(H,fondi(('#c07078','#7a3248','#2a0a1c'),VIOLA,np.clip(.2+.3*rm_(16,3681),0,.5)),base=.33,forza=.62,cavo=.05,seme=3682,bagno=.25,luc=22),.35*sm(678,722,YY)),ml,4.4,3683,(0,-0,5,.5))+brush([(606,676),(609,694),(606,714)],4.6,.2,.6,INK,.85)
    t+=denti(D,su,gi,b0,b1,3610,'balla' if F==2 else 'via')
    if F==3:
        ms=masc(cr([(592,560),(626,560),(624,588),(616,597),(606,600),(596,594)],True,6));t+=posa(luci(gonfia(ms,10,60)+rm_(3,3690)*1.4,('#d05a50','#7c1e28','#28060f'),base=.36,forza=.6,seme=3691,bagno=.4,luc=26),ms,3.6,3692,None)+brush([(608,598),(610,612),(607,628)],4.4,.1,.7,'#8c1c22',.95)
    s+=g.ORI['clip']([g.PIC(p) for p in D],t+nero(np.clip(sfoca(1-m,5)*1.4-.35,0,.72)*m,'#0a0614'))
    if F==2:s+=g.labbro([(476,638),(504,664),(556,682),(612,687),(666,680),(704,660),(722,628)],lambda t:9+14*math.sin(math.pi*t)**.8,3640,1)+g.labbro([(472,642),(510,614),(556,602),(592,602),(606,605),(624,601),(676,604),(722,632)],lambda t:8+11*math.sin(math.pi*t)**.7,3650,-1)+brush([(472,640),(460,652),(458,672)],6,.1,.6)+brush([(722,630),(736,640),(740,660)],6,.1,.6)+brush([(452,628),(444,650),(448,674)],4.4,.2,.7,INK,.85)+brush([(748,616),(757,638),(754,662)],4.4,.2,.7,INK,.85)
    else:s+=g.labbro([(484,658),(500,690),(552,717),(622,725),(690,709),(724,676),(728,634)],lambda t:9+15*math.sin(math.pi*t)**.8,3640,1)+g.labbro([(480,666),(492,610),(536,573),(586,560),(606,565),(630,560),(694,578),(732,634)],lambda t:8+12*math.sin(math.pi*t)**.7,3650,-1)
    fuori();return s
# ═══ LA POLVERE CHE LO TIENE, le foglie, il gambo
BORDO=([(330,958),(376,950),(410,940),(434,922),(462,916),(492,922),(520,932),(552,930),(578,934),(604,938),(632,931),(664,921),(696,928),(728,917),(758,914),(782,928),(808,944),(848,954),(878,960)],
       [(334,956),(384,948),(424,932),(456,908),(480,900),(506,914),(536,926),(570,930),(604,926),(636,930),(668,924),(700,910),(722,898),(748,910),(778,934),(820,948),(872,958)])
def terra():
    P=BORDO[F];xs,ys=zip(*cr(P,False,6));te=masc(g.limbo());m=masc(cr(P,False,6)+[(860,984),(600,992),(344,984)]);H=gonfia(m,30,300)+rm_(12,4140)*3+grana_(4141,1.25)+2.6*np.sin((YY-900)/7+rm_(26,4142)*2.6+((XX-600)/150)**2)*sm(990,930,YY);C=luci(H,fondi(fondi(POL,OLIVA,np.clip(.16+.2*rm_(36,4143),0,1)),TERRA,np.clip(.10+.14*rm_(24,4144),0,.4)),base=.31,forza=.66,cavo=.05,seme=4145,viola=.2)
    C=scur(C,.46*np.exp(-((XX-660)/165)**2-((YY-944)/24)**2)+.24*sm(700,860,XX));lo=np.clip((990-YY)/26,0,1);s=nero(np.clip(sfoca(m,11)*1.5-.12,0,.72)*te*(1-m),'#0c0614')+ombra(m*lo,6,3,7,.35)+immagine(C,m*lo)+brush(P[1:-1],6,.25,.25,INK,.93);R=random.Random(19+F)
    for j in range(34):   # la polvere spinta via: righe che si aprono dalla testa
        x=R.uniform(400,800);y=float(np.interp(x,xs,ys))+R.uniform(9,24);l=R.uniform(10,24);k=(x-600)/200;s+=brush([(x,y),(x+k*l*.7,y+l*.35),(x+k*l*1.5,y+l*.6)],3.4,.05,.85,INK,.82) if y+l*.6<976 else ''
    for j in range(22):   # zolle in bilico sull'orlo
        x=R.uniform(420,790)
        if F==0 and 545<x<665:continue
        q=R.choice((3.,4.,5.4,7.,9.));y=float(np.interp(x,xs,ys))-q*.35+R.choice((0,0,R.uniform(8,30)));n=R.randint(6,9);g0=R.uniform(0,6);s+=f'<ellipse cx="{x+q*.5:.1f}" cy="{y+q*.75:.1f}" rx="{q*1.1:.1f}" ry="{q*.4:.1f}" fill="#0c0614" opacity=".55"/>'+g.grano(dict(q=q,c=R.choice((('#6c6e86','#c4c8dc'),('#77707e','#c4bcc8'),('#7c5c50','#cc9c7c'))),P=[(q*R.uniform(.75,1.2)*math.cos(g0+6.283*u/n),q*R.uniform(.60,.95)*math.sin(g0+6.283*u/n)) for u in range(n)]),1,x,y)
    if F==0:   # il respiro: due soffi che scavano la polvere sotto le narici
        for x0,v in((580,-1),(612,1)):
            for j in range(6):h=.30+j*.21;l=R.uniform(26,44);a=(x0+v*4*math.sin(h),943+3*j*.4);s+=brush([a,(a[0]+v*l*.5*math.sin(h),a[1]+l*.34*math.cos(h*.7)),(a[0]+v*l*math.sin(h),a[1]+l*.50*math.cos(h*.7))],3.6,.05,.9,INK,.85)
            for j in range(6):h=R.uniform(.2,1.3);l=R.uniform(34,62);s+=g.grano(dict(q=2.6,c=('#8a8ca2','#dfe1ee'),P=[(2.6*R.uniform(.7,1.2)*math.cos(6.283*u/5),2.4*R.uniform(.7,1.2)*math.sin(6.283*u/5)) for u in range(5)]),1,x0+v*l*math.sin(h),950+l*.36*math.cos(h))
    return s
FOGL_=((([(486,944),(450,896),(410,866),(368,860),(328,882)],44,1),([(716,944),(752,890),(794,866),(838,872),(870,900)],40,-1)),
       (([(500,944),(436,884),(364,852),(292,862),(238,908)],60,1),([(704,944),(766,886),(836,860),(906,876),(954,926)],56,-1)),
       (([(566,922),(500,852),(414,806),(318,812),(246,878)],76,1),([(640,922),(706,852),(792,810),(884,824),(952,896)],72,-1)),
       (([(566,922),(510,840),(430,772),(332,730),(226,720)],84,1),([(640,922),(700,842),(786,780),(882,744),(982,740)],80,-1)))
def foglia_(i):crateria.FOG[i]=FOGL_[F][i];return crateria.foglia(i)
def gambo():   # intero: si allarga in alto per diventare la nuca del pianeta, in basso affonda nella polvere
    P=[(604,740),(598,790),(609,836),(599,884),(602,940)];W=lambda t:float(np.interp(t,[0,.16,.5,.8,1],[126,92,74,84,96]))+2.4*math.sin(t*26);H,m,T,S=tubo_h(P,W,.86,24);H=np.maximum(H,0)-6*np.abs(np.sin(S*5.2+.6))**5+rm_(10,4120)*2+grana_(4121,.9);p=fondi(fondi(GAMBO,SASSO,np.clip(.35+.3*rm_(24,4122)+.5*sm(.30,0,T),0,1)),TERRA,.10);C=scur(luci(H,p,base=.31,forza=.68,cavo=.05,seme=4123,viola=.26,bagno=.12,luc=18),.50*sm(.1,1.,S)+.55*sm(838,776,YY));q=[off(P,W,t,1) for t in np.linspace(0,1,24)]+[off(P,W,t,-1) for t in np.linspace(1,0,24)];k='';R=random.Random(41)
    for u in(-.56,-.14,.36):k+=brush([off(P,W,t,u+.06*math.sin(t*9+u*4)) for t in np.linspace(.10,.86,8)],4.4,.3,.5,INK,.86)
    for j in range(20):t=.12+j*.042;l=R.uniform(.25,.55);k+=brush([off(P,W,t,.99),off(P,W,min(1,t+.02),.99-l)],3.4,.03,.9,INK,.85)+brush([off(P,W,t,-.99),off(P,W,min(1,t+.02),-.99+l*.6)],2.8,.03,.9,INK,.8)
    k+=brush([off(P,W,.40,.98),off(P,W,.415,.55),off(P,W,.40,.30),off(P,W,.43,.05)],6,.05,.8,INK,.93)+brush([off(P,W,.56,.98),off(P,W,.55,.62),off(P,W,.57,.44)],5,.05,.8,INK,.9)   # le prime crepe
    return posa(C,m,7,4124,(6,9,9,.5))+clip(q,k)
def fibre():   # quello che ancora lo tiene
    s='';R=random.Random(51)
    for P in([(588,706),(572,718),(560,736),(561,754),(571,760)],[(634,704),(652,720),(662,740),(658,758),(647,760)],[(580,826),(562,806),(550,788),(556,774),(567,778)],[(626,828),(646,806),(660,786),(655,771),(644,774)]):s+=brush(P,10.5,.02,.55,INK,.95)+brush(P,5.6,.02,.6,'#cfc896',1)+brush([(x-1,y-1) for x,y in P],1.8,.1,.6,'#f4efcc',.8)   # quelle gia' saltate, arricciate
    for x0,x1,w,cu in((580,588,8,3),(597,602,11,-2),(615,613,7,3),(632,628,9,-3)):
        P=[(x0,836),(x0*.66+x1*.34+cu,794),(x0*.34+x1*.66-cu,752),(x1,700)];W=lambda t:w*(1.30-.62*math.sin(math.pi*t));H,m,T,S=tubo_h(P,W,.9,20);H=np.maximum(H,0)+np.sin(T*60)*.5;C=scur(luci(H,fondi(('#ece6ba','#a8a474','#3c3a34'),GAMBO,np.clip(.10+.3*rm_(9,4300+x0),0,1)),base=.40,forza=.62,cavo=.03,seme=4301+x0,bagno=.2,luc=22),.40*sm(.2,1.,S));s+=posa(C,m,2.6,4302+x0,None)
    return s
# ═══ QUELLO CHE GIRA
def scie(davanti):   # le righe del giro, corte, dietro a ogni sasso
    s='';R=random.Random(61+davanti)
    for i,a,r,k in SAS_[F]:
        q=g.SAS[i]['q']*k
        for j in range(5 if F==1 else 4):
            r0=r+R.uniform(-1,1)*q*.55/g.AY*.62;b=a+q/g.AX*1.5+R.uniform(.02,.16);c=b+R.uniform(.20,.42)*(1.3 if F==1 else 1);P=[g.orbita(b+(c-b)*u/7,r0) for u in range(8)]
            if (P[3][1]>=0)!=davanti:continue
            s+=brush([p for p,_ in P],R.uniform(2.6,4.),.08,.85,INK,.80)+brush([(x-1,y-2.4) for (x,y),_ in P[:6]],1.8,.1,.85,'#f0c49a',.55)
    return s
def velo(davanti):return f'<g opacity="{.62 if davanti else .5}">{g.polverina(davanti)}</g>'
def volo():   # il dente parte
    s='';R=random.Random(71);X,Y=788,596
    for a,b,c in(((664,556),(716,560),(764,580)),((660,570),(706,580),(752,598)),((668,546),(724,542),(776,560)),((656,584),(698,598),(738,614))):s+=brush([a,b,c],R.uniform(3.4,5.),.75,.1,INK,.88)+brush([(a[0],a[1]-2.6),(b[0],b[1]-2.6),(c[0],c[1]-2.6)],1.9,.6,.1,'#f0e6da',.6)
    s=ORI['clip'](g.limbo(),f'<filter id="sfv"><feGaussianBlur stdDeviation="7"/></filter><ellipse filter="url(#sfv)" cx="{X-2}" cy="{Y+22}" rx="42" ry="24" fill="#0c0514" opacity=".62"/>')+s
    for x,y,l,w,c in((690,566,17,4.6,0),(712,552,13,3.4,1),(722,584,20,5.4,0),(741,566,12,3.2,0),(700,592,11,3.,1),(676,548,9,2.6,0),(748,606,10,2.8,0)):   # le gocce: tonde davanti, la coda tirata dalla corsa
        h=.44;ch,sh=math.cos(h),math.sin(h);G=lambda a,b:(x+a*ch-b*sh,y+a*sh+b*ch);f=lambda k:[G(-l,0),G(-l*.4,-w*.55*k),G(0,-w*k),G(w*.85*k,-w*.5*k),G(w*1.05*k,0),G(w*.85*k,w*.5*k),G(0,w*k),G(-l*.4,w*.55*k)];s+=shape(cr(f(1+2./w),True,5),INK)+shape(cr(f(1),True,5),('#a02430','#b4bcd8')[c])+brush([G(-w*.2,-w*.45),G(w*.5,-w*.4)],1.5,.3,.3,'#fbe9ea',.9)
    s+=f'<g transform="translate({X},{Y}) rotate(-58) scale(.44) translate(-600,-600)">{g.dente_()}</g>'
    return s
def sassi_():   # dietro e davanti, con l'ombra sul viso
    o=[]
    for i,a,r,k in SAS_[F]:q=g.SAS[i];a=q['g'] if a is None else a;r=q['r'] if r is None else r;(x,y),d=g.orbita(a,r);o.append((d,i,x,y,g.scala(d)*k,q['q']))
    return sorted(o)
def ghiaia():
    n=(0,0,26,86)[F];R=random.Random(5);return sorted((g.orbita(h['g'],h['r'])[1],i)+g.orbita(h['g'],h['r'])[0] for i,h in enumerate(g.GHI) if i in set(R.sample(range(len(g.GHI)),n)))
SEQ={0:[g.dentro,partial(foglia_,0),partial(foglia_,1),g.corpo,g.segni,occhi_,terra,g.vaso,lambda:g.targa(*SCRITTE[F])],
     1:[g.dentro,partial(foglia_,0),partial(foglia_,1),g.corpo,g.segni,occhi_,bocca_,terra,g.vaso,lambda:g.targa(*SCRITTE[F]),partial(scie,False),partial(scie,True)],
     2:[g.dentro,partial(foglia_,0),partial(foglia_,1),gambo,g.marea_,g.vaso,lambda:g.targa(*SCRITTE[F]),g.corpo,g.segni,occhi_,bocca_,partial(scie,False),partial(scie,True)],
     3:[g.dentro,partial(foglia_,0),partial(foglia_,1),fibre,g.gambo_giu,g.marea_,g.vaso,lambda:g.targa(*SCRITTE[F]),g.granelli,g.gambo_su,g.corpo,g.segni,occhi_,bocca_,partial(velo,False),partial(velo,True),volo]}
NCO=(9,10,11,14)   # quante parti sono il corpo fermo
def lavori(f):return [(f,k) for k in range(len(SEQ[f]))]+[(f,1000+i) for i,*_ in SAS_[f]]
def fai(a):
    import pezzi;f,k=a;imposta(f);pezzi.nid[0]=11000000+f*400000+(k if k<1000 else 60+k-1000)*3000;random.seed(7700+k+f*50);Q.seed(7750+k+f*50);return SEQ[f][k]() if k<1000 else g.sasso(k-1000)
def monta(f,s):   # s: dizionario parte -> svg
    imposta(f);n=NCO[f];corpo=''.join(s[k] for k in range(n));o=sassi_();gh=ghiaia();met=lambda d,i,x,y,k,q:f'<g transform="translate({x:.1f},{y:.1f}) scale({k/3:.4f}) translate(-600,-600)"'+(f' style="filter:brightness({.60+.30*(d+1):.2f})"' if d<0 else '')+f'>{s[1000+i]}</g>'
    om='<filter id="sfo"><feGaussianBlur stdDeviation="7"/></filter><g filter="url(#sfo)" fill="#0c0514" opacity=".66">'+''.join(f'<ellipse cx="{x+15:.1f}" cy="{y+24:.1f}" rx="{q*k*.98:.1f}" ry="{q*k*.80:.1f}"/>' for d,i,x,y,k,q in o if d>0)+'</g>' if o else ''
    die=s.get(n,'')+'<g style="filter:brightness(.72)">'+''.join(g.grano(g.GHI[i],g.scala(d),x,y) for d,i,x,y in gh if d<0)+'</g>'+''.join(met(*q) for q in o if q[0]<0);dav=s.get(n+1,'')+''.join(g.grano(g.GHI[i],g.scala(d),x,y) for d,i,x,y in gh if d>=0)+''.join(met(*q) for q in o if q[0]>=0)
    salva(f'strati/marea-{f}-corpo.svg',1200,1200,corpo if f<3 else s[n]+corpo+s[n+1]+s[n+2]);salva(f'strati/marea-{f}.svg',1200,1200,(die if o else '')+corpo+(ORI['clip'](g.limbo(),om)+dav if o else '')+''.join(s[k] for k in range(n+2,len(SEQ[f]))))
    json.dump(dict(anello=AN[f],gi=g.GI,sassi=[dict(i=i,g=g.SAS[i]['g'] if a is None else a,r=g.SAS[i]['r'] if r is None else r,k=k) for i,a,r,k in SAS_[f]],ghiaia=[i for _,i,_,_ in gh]),open(f'strati/marea-{f}.json','w'))
if __name__=='__main__':
    from multiprocessing import Pool
    ff=list(map(int,sys.argv[1:])) or [0,1,2,3];L=[a for f in ff for a in lavori(f)]
    with Pool(4) as p:r=dict(zip(L,p.map(fai,L,chunksize=1)))
    for f in ff:monta(f,{k:v for (h,k),v in r.items() if h==f})
