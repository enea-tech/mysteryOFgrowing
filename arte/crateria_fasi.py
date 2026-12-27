# le quattro fasi prima della Crateria. 0: spunta storta dalla polvere, un occhio solo. 1: esce fino al naso, sul cranio si vedono gia' le cuciture lungo cui si rompera'.
# 2: la testa e' intera, la pelle in cima fa dei cerchi come un bersaglio; guarda in su, e negli occhi si vede che cosa arriva. 3: e' appena arrivato.
# python3 crateria_fasi.py [0 1 2 3] -> strati/crateria-N.svg
import sys
import crateria as c
from crateria import *
import china
F=0
KAPPA=(.66,.79,.90,1.);PERNO=((600,676),(604,724),(601,966),(600,600));DOVE=((604,984),(598,988),(600,968),(600,600));GIRO=(15,-5,0,0)
SP=1.
def brush(P,w,*a,**k):return china.brush(P,w*SP,*a,**k)   # quando la testa e' rimpicciolita, la china resta grossa uguale
def posa(C,m,w=9,seme=1,omb=(8,14,10,.6)):return c_posa(C,m,w*SP,seme,omb)
c_posa=c.posa
def sposta(s):k=KAPPA[F];x,y=PERNO[F];X,Y=DOVE[F];return clip([(0,-60),(1200,-60),(1200,1000),(0,1000)],f'<g transform="translate({X} {Y}) rotate({GIRO[F]}) scale({k}) translate({-x} {-y})">{s}</g>')
# ═══ IL CRANIO ANCORA INTERO
DOMO=[(392,470),(386,408),(406,344),(456,292),(526,262),(602,252),(680,260),(748,288),(796,340),(814,404),(810,470)]
BX,BY=606.,326.   # il punto dove cadra'
SAG=DOMO+[(806,506),(808,548)]+TE[::-1][3:-3]+[(394,548),(396,506)]
CUC=([(606,330),(596,372),(608,410),(598,452),(606,492),(600,520)],[(604,330),(560,352),(514,362),(470,392),(430,408),(394,446)],[(610,330),(656,346),(700,372),(744,380),(782,412),(810,440)],[(604,324),(584,300),(560,284),(536,266)],[(612,322),(640,302),(660,280),(690,266)])   # le ossa del cranio non sono ancora saldate
def zigzag(P,a,seme):   # cucitura d'osso: dentini irregolari
    R=random.Random(seme);q0=(34,72,112)[min(F,2)]+7;C=[p for p in cr(P,False,9) if math.hypot(p[0]-BX,(p[1]-BY)/.46)>q0];o=[]   # si fermano al cerchio piu' largo
    for i in range(0,len(C)-1,2):
        p,q=C[i],C[min(len(C)-1,i+2)];dx,dy=q[0]-p[0],q[1]-p[1];n=math.hypot(dx,dy) or 1;v=a*(1 if (i//2)%2 else -1)*R.uniform(.35,1.2);o.append((p[0]-dy/n*v+R.uniform(-1.5,1.5),p[1]+dx/n*v))
    return o+[C[-1]]
def spezzata(P,w,col=INK,op=.95):   # linea a spigoli, non lisciata
    s=''
    for i in range(len(P)-1):s+=china.brush([P[i],((P[i][0]+P[i+1][0])/2,(P[i][1]+P[i+1][1])/2),P[i+1]],w*SP*(1-.45*i/len(P)),.12,.12,col,op)
    return s
FRO=(([(468,506),(520,526),(566,528),(596,520)],5.4,9),([(630,524),(680,530),(732,518),(766,500)],5.4,9),([(484,546),(532,562),(584,556)],4.8,10),([(638,556),(690,562),(738,544)],4.8,10),([(520,484),(566,494),(618,490)],4,6))   # la fronte, a tratti spezzati
VENE=(([(404,470),(430,440),(424,408),(448,376),(440,344),(462,318)],5),([(424,408),(404,392),(402,372)],3),([(448,376),(476,364),(486,344)],3.4),([(806,466),(772,452),(764,420),(736,404)],4.4),([(764,420),(784,398),(780,372)],3),([(430,440),(462,448),(480,470)],3))
def buche():return [q for q in BUCHE+BUCH2 if F!=2 or not(440<q[0]<790 and 738<q[1]<862)]
def testa_g():
    m=masc(cr(SAG,True,4));fr=sm(470,560,YY);H=sfoca(gonfia(m,118,2400),7);H+=(rm_(26,300)*3+rm_(9,301)*(.7+1.1*fr)+rm_(3.2,302)*(.45+.55*fr))*m;H+=80*np.clip(1-((XX-600)/300)**2-((YY-400)/250)**2,0,1)**2*m;n_an=F+1
    # i cerchi: la pelle sa gia' dove cadra'
    r=np.hypot((XX-BX)/1.,(YY-BY)/.46);bers=np.zeros((N,N),np.float32);giri=(34,72,112)[:n_an]
    for q in giri:e=r+rm_(20,360+q)*4-q;H+=np.where(e<0,np.exp(-(e/9)**2),np.exp(-(e/15)**2))*(12 if F>1 else 8)-9*np.exp(-((e+17)/8)**2);bers+=np.exp(-((e+15)/10)**2)
    H-=10*np.exp(-(r/24)**2)
    for q,w,h in FRO:solco(H,q,w+1,h,h*.55,.3,.3)
    for P,w in VENE:solco(H,P,w*1.5,-w*1.5,0,.05,.6)   # vene gonfie sotto la pelle
    bozza(H,504,596,66,17,26,12,2.4);bozza(H,700,598,66,17,26,-10,2.4);bozza(H,602,612,30,26,10)
    for (x,y) in OC:bozza(H,x,y,66,42,-44,0,2.6)
    bozza(H,434,706,58,40,26,-24);bozza(H,776,704,56,40,26,22);bozza(H,466,790,40,56,-20,14);bozza(H,744,788,40,56,-20,-14)
    Hn,mn,tn,un=tubo_h([(598,590),(588,640),(609,684),(606,752)],lambda t:60+48*min(1,t*1.4),1.);H+=np.where(mn>.01,np.clip(1-un*un,0,1)**1.7*(30+20*np.clip(tn*1.4,0,1))*sm(0,.26,tn)*sm(.98,.74,tn),0)
    bozza(H,606,708,40,27,40,0,2.4);bozza(H,562,718,20,18,26,0,2.4);bozza(H,651,716,20,18,26,0,2.4)
    for q in([(542,700),(536,720),(550,737),(568,735)],[(670,698),(676,718),(663,735),(645,733)]):solco(H,q,4.5,15,0,.2,.2)
    for q,w in PIEG():solco(H,q,w,13 if w<6 else 20,(5 if w<5 else 9)*(1 if q[0][0]<604 else -1),.15,.25)
    bozza(H,602,892,66,24,22)
    if F==2:bozza(H,604,818,132,38,-16,0,3.);bozza(H,452,776,34,40,22,-20);bozza(H,756,772,34,40,22,20)   # il sorriso alza le guance
    for i,P in enumerate(CUC[:(3,5,3)[F]]):solco(H,zigzag(P,6,40+i),3.4,9,2.4,.04,.4)
    for x,y,a in buche():q=np.hypot((XX-x)/a,(YY-y)/(a*.80));H+=-a*.85*np.clip(1-q**2.4,0,1)+a*.36*np.exp(-((q-1.14)/.2)**2)
    ver=np.clip(.34+.42*rm_(58,303)+.25*sm(700,900,YY)+.16*sm(420,280,YY),0,1);p=fondi(SASSO,OLIVA,ver);p=fondi(p,CARNE,np.clip(.55*np.exp(-((XX-606)/50)**2-((YY-726)/34)**2)+.42*sum(np.exp(-((XX-x)/70)**2-((YY-y-8)/42)**2) for x,y in OC)+(.20+.20*F)*np.exp(-(r/(70+30*F))**2)+(.16+.12*F)*bers,0,.72))
    ve=np.zeros((N,N),np.float32)
    for P,w in VENE:sg,d,t,z=lin(P,w*5);ve[sg]=np.maximum(ve[sg],np.exp(-(d/(w*1.3))**2)*punta(t,.05,.6))
    p=fondi(p,('#9a8ad0','#4a3a86','#160e34'),np.clip(ve*.62,0,1));C=luci(riempi(H,m),p,base=.30,forza=.68,cavo=.034,seme=305,viola=.26,bagno=.10,luc=18)
    bu=.55*sm(890,985,YY)*(F>1)+.46*sum(np.exp(-(((XX-x)/72)**2+((YY-y+20)/34)**2)**1.3) for x,y in OC)+.34*sm(690,840,XX+rm_(20,308)*8)+.30*np.exp(-((XX-452)/40)**2-((YY-790)/62)**2)+.36*np.exp(-((XX-752)/44)**2-((YY-786)/66)**2)+.30*np.exp(-((XX-604)/120)**2-((YY-868)/22)**2)
    bu+=.50*sm(PERNO[F][1]-74,PERNO[F][1]-6,YY+(XX-600)*math.tan(math.radians(GIRO[F])))*(F<2);C=C*(1-np.clip(bu,0,.78)[...,None]*(1-.25*esa('#5a4ab0')));return posa(C,m,10,306,(10,18,16,.6))
BUCH2=[(452,372,12),(748,352,15),(700,318,8),(506,318,9),(790,430,8),(420,428,7),(560,404,6),(668,404,9),(520,430,5)]
RISO=[([(536,712),(494,734),(462,768),(452,808)],7),([(676,710),(716,732),(750,764),(762,806)],7)]
def PIEG():
    b=[q for q in c.PIE if max(y for _,y in q[0])<PERNO[F][1]-(10 if F<2 else -20)];b=b if F<2 else RISO+[q for q in c.PIE[2:]]
    return b if F!=1 else b
# ═══ GLI OCCHI
def occhio(i,apre,ix,iy,ri,pup,tinta,rif=0,giu=0.):   # apre: quanto e' alzata la palpebra; rif: nella pupilla si vede cadere il sasso
    x,y=OC[i];A=[(x+a,y+(b*apre+(1-apre)*8 if b<0 or a<-45 or a>45 else b*(1+giu))) for a,b in APR[i]];D=cr(A,True,8);m=masc(D);r=np.hypot((XX-x)/60,(YY-y+2)/52);H=np.sqrt(np.clip(1-r*r,0,1))*46;d=np.hypot(XX-ix,(YY-iy)*1.03);an=np.arctan2(YY-iy,XX-ix);iri=sm(ri+1.5,ri-1.5,d+np.sin(an*9)*.5);pu=sm(pup+.9,pup-.9,d)
    fib=.5+.5*np.sin(an*30+d*.5);p=fondi(('#f4eede','#b9a9a4','#4c3448'),('#d89088','#8a3c48','#2c1020'),np.clip(sm(24,58,d)*.75+.2*rm_(9,330+i),0,1));p=fondi(p,tinta,iri*(.6+.4*fib));p=fondi(p,('#0a0a14',)*3,pu);C=luci(H,p,base=.44,forza=.5,cavo=0,seme=332+i);om=sfoca(np.roll(1-m,9,0),7);C=C*(1-np.clip(om*1.25,0,.78))[...,None];s=immagine(C,m);R=random.Random(9+i);v=''
    for k in range(13):g=R.uniform(0,6.28);e=[(x+math.cos(g)*54,y+math.sin(g)*24),(ix+math.cos(g+.2)*33,iy+math.sin(g+.2)*24),(ix+math.cos(g+.05)*(ri+5),iy+math.sin(g+.05)*(ri+2))];v+=brush(e,2.4,.02,.8,'#a02434',.8)
    v+=brush([(ix+ri*math.cos(g),iy+ri*.97*math.sin(g)) for g in np.linspace(0,6.6,24)],3.6,.05,.05,INK,.9)
    if rif:   # il meteorite, con la coda, riflesso
        v+=brush([(ix+13,iy-13),(ix+6,iy-5),(ix-1,iy+3)],8,.95,.05,'#ff7a1c',.95)+brush([(ix+10,iy-10),(ix+4,iy-3),(ix-1,iy+3)],4.4,.95,.05,'#ffe08a',1)+f'<circle cx="{ix-2}" cy="{iy+4}" r="4.600" fill="#ff9a2c"/><circle cx="{ix-2.6}" cy="{iy+4.6}" r="2.700" fill="#fff4c0"/>'
    else:v+=f'<ellipse cx="{ix-7}" cy="{iy-8}" rx="5" ry="4" fill="#fff" opacity=".95"/>'
    s+=clip(D,v);up=A[:5];dn=A[4:]+[A[0]];s+=brush(up,13,.10,.10)+brush(dn,5.5,.15,.15)+brush([(a+1,b+5) for a,b in dn],3,.25,.25,'#e8b0a8',.8)
    if apre<.8:   # la palpebra pesante: pieghe sopra
        for k in(1,2):s+=brush([(a+(a-x)*.05*k,b-9*k-4) for a,b in up],4.6-k,.25,.35,INK,.9)
    else:s+=brush([(a+(a-x)*.08,b-13) for a,b in up[:3]],4,.3,.7)+brush([(a+(a-x)*.08,b-12) for a,b in up[3:]],3.6,.5,.4)
    return s
AZZ=('#d6ecff','#6a9ac8','#17305a')
def occhi_g():
    if F==0:return occhio(0,1.10,512,638,19,7.5,AZZ)+occhio(1,.92,700,640,19,7.5,AZZ)
    if F==1:return occhio(0,.55,528,640,19,7.5,AZZ)+occhio(1,.42,718,646,19,7.5,AZZ)   # assonnata: guarda il ricevitore, che ha sentito qualcosa
    return occhio(0,1.12,514,622,20,8.5,AZZ,1)+occhio(1,1.12,706,625,20,8.5,AZZ,1)
# ═══ LA BOCCA
def riso():   # sorriso di circostanza: va tutto bene
    su=lambda x:808-20*((x-604)/118)**2*1.15+3*math.sin(x*.06);gi=lambda x:852-54*abs((x-604)/118)**2.4-2*math.sin(x*.05);me=lambda x:.5*(su(x)+gi(x))+1.5;xs=np.linspace(488,720,24);BR=[(x,su(x)) for x in xs]+[(x,gi(x)) for x in xs[::-1]];D=cr(BR,True,3);m=masc(D);s=immagine(rampa(('#5a1c1c','#2c0a12','#0e0408'),np.clip(.4+rm_(9,370)*.3,0,1)),m);t='';R=random.Random(14)
    X=[494,514,535,557,581,606,631,655,677,697,715]
    for r_ in(1,0):
        for i in range(10):
            if (r_,i)==(0,7):continue
            a,b=X[i]+1.5+3*r_,X[i+1]-1.5+3*r_;q=(a+b)/2;y0,y1=((su(q)-10,me(q)+1.5+R.uniform(-1.5,2)) if not r_ else (gi(q)+10,me(q)-1+R.uniform(-2,1.5)));k=1 if not r_ else -1
            if abs(y1-y0)<9:continue
            P=[(a+1,y0),(b-1,y0),(b+1,(y0+y1)/2),(b-2,y1-3*k),(q+R.uniform(-3,3),y1+1.5*k),(a+2,y1-2*k),(a-1,(y0+y1)/2)]
            if (r_,i)==(0,4):P=[(a+1,y0),(b-1,y0),(b,y0+20),(q+4,y0+27),(q-2,y0+20),(a,y0+24)]
            mt=masc(cr(P,True,5));H=gonfia(mt,12,90)+rm_(4,340+i)*.6;p=fondi(('#f6ecd0','#b6a07c','#4a3230'),('#c8a060','#74502c','#2a1414'),np.clip(.35+.3*rm_(12,341+i+r_*9)+.25*((i*7+r_)%3),0,1));t+=c_posa(luci(H,p,base=.38,forza=.58,seme=342+i,cavo=.03,bagno=.3,luc=26),mt,5*SP,343+i,(2,5,4,.5))+brush([(q+4,y0+9*k),(q+5,(y0+y1)/2)],2.4,.2,.6,INK,.7)
    s+=clip(D,t+immagine(np.zeros((N,N,3),np.float32)+esa('#14060c'),np.clip(sfoca(1-m,7)*1.5-.35,0,.8)*m))
    for f,W,q in((su,lambda t:6+8*math.sin(math.pi*t)**.7,350),(gi,lambda t:6+11*math.sin(math.pi*t)**.8,353)):
        P=[(x,f(x)+(-3 if f is su else 3)) for x in np.linspace(484,724,9)];H,ml,tt,u=tubo_h(P,W,.8);H=np.maximum(H,0)+np.sin(tt*92+u*2)*1.3+rm_(5,q)*1.2;s+=c_posa(luci(H,fondi(CARNE,SASSO,np.clip(.58+.3*rm_(16,q+1),0,1)),base=.36,forza=.62,cavo=.03,seme=q+2,bagno=.18,luc=22,viola=.15),ml,4.4*SP,q+1,(3,6,6,.5));C_=cr(P,False)
        for k in range(13):g=.10+k*.066;a=at(C_,g);w=W(g)*.46;s+=brush([(a[0],a[1]-w),(a[0]+R.uniform(-3,3),a[1]),(a[0]+R.uniform(-3,3),a[1]+w*.8)],3,.1,.6,INK,.75)
    for x,y,v in((484,786,-1),(724,784,1)):s+=brush([(x-v*2,y+8),(x+v*8,y-2),(x+v*6,y-16)],6,.2,.5)+brush([(x+v*14,y+12),(x+v*20,y-2),(x+v*17,y-16)],4,.3,.5,INK,.85)   # le fossette tirate
    return s
def urlo():   # l'attimo dopo: la bocca si spalanca
    BU=[(508,826),(522,790),(558,768),(602,776),(646,766),(686,786),(704,824),(696,868),(654,890),(604,894),(552,890),(514,868)];D=cr(BU,True,8);m=masc(D);r=np.hypot((XX-604)/86,(YY-838)/50);s=immagine(rampa(('#b03018','#4a0e12','#10040a'),np.clip(.72-.5*r+.12*rm_(12,371),0,1)),m);t='';R=random.Random(12)
    Hl,ml,_,_=tubo_h([(548,890),(604,866),(660,892)],lambda t:46,.8);t+=c_posa(luci(np.maximum(Hl,0)+rm_(5,372)*1.6,('#d08088','#7c2c3c','#240a16'),base=.30,forza=.62,seme=373,bagno=.3,luc=24),ml,5,374,(2,4,5,.5))+brush([(604,850),(607,864),(602,880)],4,.2,.5)   # la lingua
    X=[506,527,548,570,594,618,642,665,687,707]
    for r_ in(1,0):
        for i in range(9):
            if (r_,i) in((0,6),(1,1)):continue
            a,b=X[i]+2+(3 if r_ else 0),X[i+1]-2+(3 if r_ else 0);e=abs(i-4)/4.;q=(a+b)/2;y0,y1=((760+14*e*e*2,800+R.uniform(-3,3)-2*e) if not r_ else (898-14*e*e*2,868+R.uniform(-3,3)+0*e));k=1 if not r_ else -1;P=[(a+1,y0),(b-1,y0),(b+1,(y0+y1)/2),(b-2,y1-3*k),(q+R.uniform(-3,3),y1+1.5*k),(a+2,y1-2*k),(a-1,(y0+y1)/2)]
            if (r_,i)==(0,3):P=[(a+1,y0),(b-1,y0),(b,y0+18),(q+3,y0+29),(q-2,y0+21),(a,y0+25)]
            mt=masc(cr(P,True,5));H=gonfia(mt,13,90)+rm_(4,340+i)*.6;p=fondi(('#f6ecd0','#b6a07c','#4a3230'),('#c8a060','#74502c','#2a1414'),np.clip(.35+.3*rm_(12,341+i+r_*9),0,1));t+=c_posa(luci(H,p,base=.40,forza=.58,seme=342+i,cavo=.03,bagno=.3,luc=26),mt,5,343+i,(2,5,4,.5))+brush([(q+4,y0+8*k),(q+5,(y0+y1)/2)],2.4,.2,.6,INK,.7)
    s+=clip(D,t+immagine(np.zeros((N,N,3),np.float32)+esa('#14060c'),np.clip(sfoca(1-m,8)*1.5-.35,0,.8)*m))
    for P,W,q in(([(500,834),(520,788),(558,763),(602,770),(646,761),(688,782),(710,832)],lambda t:7+10*math.sin(math.pi*t)**.7,350),([(502,830),(512,872),(552,896),(604,900),(656,896),(700,872),(709,828)],lambda t:7+12*math.sin(math.pi*t)**.8,353)):
        H,ml,tt,u=tubo_h(P,W,.8);H=np.maximum(H,0)+np.sin(tt*92+u*2)*1.3+rm_(5,q)*1.2;s+=c_posa(luci(H,fondi(CARNE,SASSO,np.clip(.58+.3*rm_(16,q+1),0,1)),base=.36,forza=.62,cavo=.03,seme=q+2,bagno=.18,luc=22,viola=.15),ml,4.4,q+1,(3,6,6,.5));C_=cr(P,False)
        for k in range(13):g=.10+k*.066;a=at(C_,g);b=at(C_,g+.01);dx,dy=b[0]-a[0],b[1]-a[1];n=math.hypot(dx,dy) or 1;w=W(g)*.46;s+=brush([(a[0]+dy/n*w,a[1]-dx/n*w),(a[0]+R.uniform(-3,3),a[1]),(a[0]-dy/n*w*.8,a[1]+dx/n*w*.8)],3,.1,.6,INK,.75)
    return s
# ═══ LA CHINA
def segni_g():
    s='';R=random.Random(3)
    for q,w,h in FRO:s+=brush(q,w,.3,.4,INK,.92)
    for P,w in VENE:s+=brush([(x+w*.8,y+w*.5) for x,y in P],2.6,.1,.7,'#2a1c58',.7)
    for j,q in enumerate((34,72,112)[:F+1]):   # i cerchi, a tratti spezzati
        for a,b in((.12,.88),(1.02,1.32),(1.45,1.9)):a,b=a+R.uniform(-.05,.05),b+R.uniform(-.05,.05);s+=brush([(BX+(q-12)*math.cos(g)+R.uniform(-1,1),BY+(q-12)*.46*math.sin(g)+R.uniform(-1,1)) for g in np.linspace(math.pi*a,math.pi*b,12)],4.6 if a<.5 else 3.4,.25,.25,INK,.9)
        for k in range(7+4*j):g=math.pi*(.06+.40*k/(7+4*j))+R.uniform(-.03,.03);z=q-10;l=R.uniform(9,17);s+=brush([(BX+z*math.cos(g),BY+z*.46*math.sin(g)),(BX+(z-l*.5)*math.cos(g),BY+(z-l*.5)*.46*math.sin(g)),(BX+(z-l)*math.cos(g),BY+(z-l)*.46*math.sin(g))],3,.03,.9)
    for i,P in enumerate(CUC[:(3,5,3)[F]]):Z_=zigzag(P,6,40+i);s+=spezzata(Z_,4.4)+spezzata([(x-2.6,y+2.4) for x,y in Z_],1.8,'#eef0ff',.5)
    for q,w in PIEG():s+=brush(q,w,.2,.45,INK,.95)
    s+=shape([(572,728),(582,719),(596,725),(592,736),(580,738)],'#0c050c')+shape([(618,725),(631,718),(643,727),(634,737),(622,735)],'#0c050c')+brush([(590,738),(607,745),(624,737)],4.6,.2,.2)+(brush([(598,752),(596,766)],3.6,.1,.7)+brush([(616,751),(619,765)],3.6,.1,.7) if F>1 else '')
    for x,y,a in buche():
        el=lambda g,z=1.:(x+a*z*math.cos(g),y+a*.8*z*math.sin(g));s+=brush([el(g) for g in np.linspace(-3.3,.25,9)],min(5,2.2+a*.13),.3,.3)
        for j in range(int(a/3)):g=-2.9+j*2.7/max(1,int(a/3));s+=brush([el(g,.95),el(g,.70),el(g+.1,.42)],2.6,.03,.9)
        s+=brush([el(g,1.02) for g in np.linspace(.5,2.6,7)],2.,.3,.3,'#eef0ff',.7)
    for k in range(52):   # il lato in ombra: segue il cranio e la guancia
        t=k/51;y=318+t*532;x=float(np.interp(y,[286,334,396,458,498,556,608,660,712,764,820,868],[740,794,818,822,810,804,824,830,808,790,770,724]))-4;l=R.uniform(18,46)*(1 if k%3 else 1.35);s+=brush([(x,y),(x-l*.5,y+3+t*3),(x-l,y+8+t*7)],4.6,.03,.9)
    for k in range(20):t=k/19;y=600+t*230;x=float(np.interp(y,[560,614,664,716,770,826],[398,378,382,408,414,432]))+4;l=R.uniform(9,22);s+=brush([(x,y),(x+l*.5,y+3),(x+l,y+7)],3.8,.03,.9,INK,.85)
    if F>1:
        for k in range(11):
            y=908+k*5.6;l=R.uniform(34,74)*(1-.03*k);s+=brush([(690,y-6),(690-l*.45,y+1),(690-l,y+3)],4.4,.03,.9)
            if k%2:l=R.uniform(12,28);s+=brush([(522,y-4),(522+l*.5,y+1),(522+l,y+3)],3.6,.03,.9,INK,.85)
        for k in range(3):s+=brush([(560+k*9,908+k*5),(604,916+k*5.4),(648-k*8,908+k*5)],4.2-k*.7,.3,.3,INK,.85)
    return clip(cr(SAG,True,4),s)
# ═══ LA POLVERE SMOSSA: un orlo di cratere attorno alla testa che esce
def buca():
    k=KAPPA[F];cx,cy=DOVE[F][0]+(6 if F==0 else 0),DOVE[F][1]-34;rx,ry=(176,182)[F],36;ar=np.arctan2((YY-cy)/ry,(XX-cx)/rx);e=np.hypot((XX-cx)/rx,(YY-cy)/ry);bord=1+.045*np.sin(ar*7+1)+.03*np.sin(ar*13)+.05*rm_(18,600+F);d=(e-bord)*ry*1.35
    H=24*np.exp(-((d-11)/13)**2)+rm_(12,601)*3.6+rm_(5,602)*2.4+rm_(2.2,603)*1.4;C=luci(H,fondi(('#c8cce0','#6c7094','#1c1c36'),('#c8bcb8','#786a80','#241c34'),np.clip(.4+.4*rm_(40,513),0,1)),base=.33,forza=.64,cavo=.03,seme=604);r=np.hypot((XX-PX)/(PRX-20),(YY-PY-4)/(PRY-9));m=np.clip(d+.5,0,1)*sm(cy-22,cy+2,YY+rm_(9,605)*4)*np.clip((1-r)*(PRY-9)+.5,0,1)*sm(56,34,d+rm_(16,606)*8);s=immagine(C,m);R=random.Random(60+F)
    orl=[(cx+rx*(1+.045*math.sin(g*7+1)+.03*math.sin(g*13))*math.cos(g),cy+ry*(1+.045*math.sin(g*7+1)+.03*math.sin(g*13))*math.sin(g)+R.uniform(-1.6,1.6)) for g in np.linspace(math.pi*1.02,-math.pi*.02,34)];s+=china.brush(orl,7,.12,.12,INK,.95)
    for j in range(24):g=math.pi*(.03+.94*j/23)+R.uniform(-.03,.03);z=1+R.uniform(.05,.12);l=R.uniform(.12,.42);s+=china.brush([(cx+rx*z*math.cos(g),cy+ry*z*math.sin(g)),(cx+rx*(z+l*.5)*math.cos(g),cy+ry*(z+l*.5)*math.sin(g)),(cx+rx*(z+l)*math.cos(g)+3,cy+ry*(z+l)*math.sin(g))],3.4,.05,.85,INK,.8)
    for j in range(40):g=math.pi*R.uniform(.02,.98);z=R.uniform(1.1,1.7);s+=f'<circle cx="{cx+rx*z*math.cos(g):.0f}" cy="{min(1024,cy+ry*z*math.sin(g)):.0f}" r="{R.uniform(1.2,2.8):.1f}" fill="{INK}" opacity=".8"/>'
    for x,y,a in((cx-rx*.92,cy+44,8),(cx+rx*.70,cy+58,10),(cx+rx*1.12,cy+30,6),(cx-rx*.35,cy+62,6)):s+=sf(x+3,y+5,a*1.4,a*.6,'#0c0818',.7,0)+shape([(x-a,y),(x-a*.6,y-a*.8),(x+a*.2,y-a),(x+a,y-a*.3),(x+a*.8,y+a*.4),(x-a*.5,y+a*.4)],'#8f94b8',f'stroke="{INK}" stroke-width="3.500"')+china.brush([(x-a*.5,y-a*.5),(x+a*.2,y-a*.7)],2.4,.2,.4,'#eef0ff',.9)
    return s
def zolla(i):   # il mucchietto da cui esce la fogliolina
    x,y=c.FOG[i][0][0];w=c.FOG[i][1]*.62;P=[(x-w*1.5,y+9),(x-w*.9,y+1),(x-w*.35,y-7),(x+w*.2,y-5),(x+w*.8,y-1),(x+w*1.5,y+9)];C_=cr(P,False,6);m=masc(C_+[(x+w*1.5,y+22),(x-w*1.5,y+22)]);cima=np.interp(XX,[a for a,_ in C_],[b for _,b in C_]).astype(np.float32);z=np.clip(YY-cima,0,60);H=16*(1-np.exp(-z/6))-z*.3+rm_(8,620+i)*2.6+rm_(3,624+i)*1.6
    C=luci(H,fondi(('#c8cce0','#6c7094','#1c1c36'),('#c8bcb8','#786a80','#241c34'),np.clip(.4+.4*rm_(40,513),0,1)),base=.34,forza=.62,cavo=.03,seme=628+i);s=immagine(C,m*sm(22,8,z)*np.clip((w*1.45-np.abs(XX-x))/14,0,1))+china.brush(P[1:-1],4.8,.3,.3,INK,.92);R=random.Random(630+i)
    for k in range(5):a=R.uniform(-w,w);s+=china.brush([(x+a-7,y+8+k),(x+a,y+6+k),(x+a+8,y+8+k)],2.6,.3,.6,INK,.75)
    return s
# ═══ LE FOGLIE crescono; alla botta si drizzano
FOGF=([([(404,978),(378,930),(332,904),(276,916)],42,1),([(806,976),(834,922),(878,900),(926,922)],44,-1),([(438,1004),(406,972),(364,966),(330,992)],32,1),([(764,1008),(798,978),(842,982),(872,1012)],32,-1)],
      [([(398,972),(362,892),(302,856),(238,888)],60,1),([(808,972),(850,876),(914,850),(972,888)],60,-1),([(436,1004),(392,960),(340,956),(298,1000)],44,1),([(768,1006),(812,964),(868,974),(904,1022)],44,-1)],
      [([(552,956),(494,900),(420,882),(344,904),(276,966)],72,1),([(650,956),(716,890),(790,866),(858,886),(904,938)],68,-1),([(560,968),(506,944),(450,952),(408,988),(384,1040)],54,1),([(642,966),(714,950),(784,972),(838,1012),(858,1056)],56,-1)],
      [([(548,952),(470,902),(384,850),(300,790),(238,712)],80,1),([(654,952),(736,890),(816,836),(884,764),(922,684)],76,-1),([(556,964),(490,930),(414,914),(344,924),(286,962)],62,1),([(646,962),(722,928),(800,918),(868,938),(912,980)],64,-1)])
LED=(('#5a4a58','#2c2234','#120c1a'),('#c8ff9a','#4aa83a','#0e3418'),('#ffe89a','#e0a020','#5a3408'),('#ffb090','#d42e1c','#4a0a12'))
# ═══ LA BOTTA: gli stessi cocci, appena sollevati
SCH3=[(192,96,92,1.00,2),(163,158,104,.72,3),(131,112,84,.46,0),(100,176,106,.06,1),(68,122,86,.34,2),(35,166,104,.68,0),(-10,94,90,1.00,3)]
def occhi_3():   # uno spalancato, l'altro strizzato: dalle palpebre filtra gia' il caldo
    s=occhio(0,1.28,512,628,17,4.6,AZZ,0,.25);x,y=OC[1];L=[(x-52,y-4),(x-26,y+7),(x+2,y+10),(x+30,y+5),(x+54,y-8)];sg=np.zeros((N,N),np.float32);S,d,t,z=lin(L,60);k=punta(t,.12,.12);sg[S]=np.exp(-(d/20)**2)*k;C=accendi(np.zeros((N,N,3),np.float32)+esa('#3a1418'),sg);s+=immagine(C,np.clip(sg*.85,0,1));s+=brush(L,14,.10,.10)+brush([(a,b-1) for a,b in L],5,.16,.16,'#ff9a30')+brush([(a,b-1) for a,b in L],2.2,.25,.25,'#fff0b0')
    for a,b,e,f in((-58,-8,-82,-20),(-60,2,-86,6),(-54,12,-76,26),(60,-12,84,-24),(62,-2,88,0),(58,8,80,20)):s+=brush([(x+a,y+b),(x+(a+e)/2,y+(b+f)/2+2),(x+e,y+f)],5,.1,.7)
    for h in(-13,-23):s+=brush([(a*1.0,b+h+(6 if 0<i<4 else 0)) for i,(a,b) in enumerate(L)],4.4,.25,.35,INK,.9)
    for h in(12,21):s+=brush([(a,b+h) for a,b in L[:4]],4,.3,.4,INK,.9)
    return s
def prepara(f):
    global F,SP
    F=f;SP=1/KAPPA[f]**.8;c.FOG=FOGF[f];c.SCRITTO=(0,3,5,8)[f];c.LUCE=LED[f]
    if f==3:c.BUCHE=[q for q in BUCHE if not(470<q[0]<742 and 780<q[1]<900)];c.PIE=[q for q in PIE if min(y for _,y in q[0])<860 or min(y for _,y in q[0])>905];c.SCH=SCH3;c.CREPE=[([(598,520),(590,548),(604,572),(594,592)],6.),([(604,572),(622,590)],3.6),([(712,500),(722,534),(712,556)],6.),([(470,506),(456,534),(464,556)],5)]
def in_testa(f):return lambda:sposta(f())
def parti(f):
    fo=[lambda i=i:c.foglia(i) for i in range(4)]
    if f==3:return [c.dietro,c.polvere,c.braccio,c.corona,c.meteorite,c.testa,occhi_3,urlo,c.segni,c.orlo]+fo+[c.cumulo,c.parabola]
    if f==2:return [c.dietro,c.polvere,c.braccio,in_testa(testa_g),in_testa(occhi_g),in_testa(riso),in_testa(segni_g)]+fo+[c.cumulo,c.parabola]
    return [c.dietro,c.polvere,c.braccio,in_testa(testa_g),in_testa(occhi_g),in_testa(segni_g),buca]+[f_ for i in range(4) for f_ in(fo[i],lambda i=i:zolla(i))]+[c.parabola]
def fai(q):
    f,k=q;prepara(f);import pezzi;pezzi.nid[0]=4000000+(f+1)*100000+k*3000;random.seed(900+k);c.Q.seed(950+k);return parti(f)[k]()
if __name__=='__main__':
    from multiprocessing import Pool
    ff=list(map(int,sys.argv[1:] or '0123'));L=[(f,k) for f in ff for k in range(len(parti(f)))]
    with Pool(4) as p:o=p.map(fai,L,chunksize=1)
    for f in ff:salva(f'strati/crateria-{f}.svg',1200,1200,''.join(s for (g,_),s in zip(L,o) if g==f))
