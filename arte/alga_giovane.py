# fasi 0-3 dell'Alga Canterina: stessa vasca, stessa luce; cambia chi c'e' dentro. Lo richiama alga.py
retro=zampe_d+dentro_v+rotolo(180,360);corpo_v=clip(VQ,v)
fronte=lambda:clip([(0,VY)]+el(VX,VY,RX,RY,180,0,40)+[(1200,VY),(1200,1200),(0,1200)],nero(VQ,20)+corpo_v)+rotolo(0,180)
orlo=lambda x:VY+RY*math.sqrt(max(0,1-((x-VX)/RX)**2))   # quota dell'orlo davanti
def esce(s,x,y,rx,xl,ry=6):   # esce dall'acqua in x,y, scavalca l'orlo e da xl in poi scende fuori
    return clip([(0,0),(1200,0),(1200,y),(x+rx,y)]+el(x,y,rx,ry,0,180,16)+[(xl,y),(xl,1200),(0,1200)],s)+onda(x,y+2,rx*1.1,ry+2)
def tuffi(s,L,y0=788):   # piu' cose nella stessa acqua: il taglio segue ogni sagoma e tra l'una e l'altra ondeggia
    q=[(0,0),(1200,0)];x=1200
    for cx,cy,rx,ry in sorted(L,reverse=True):q+=[(a,y0+3*math.sin(a*.11)) for a in range(int(x),int(cx+rx),-9)]+el(cx,cy,rx,ry,0,180,20);x=cx-rx
    q+=[(a,y0+3*math.sin(a*.11)) for a in range(int(x),0,-9)]+[(0,y0)];return clip(q,s)+''.join(onda(cx,cy+2,rx*1.08,ry+2) for cx,cy,rx,ry in L)
def corda(P,W,segni=1,china=1,colore=1,t0=0,t1=1,oro=.84):   # un tralcio tondo, fatto di sfere: dove gira resta tondo anche il contorno
    C_=cr(P,False,16);w_=cr([(i*50,v) for i,v in enumerate(W)],False,16);n=min(len(C_),len(w_));D=[0]
    for a,b in zip(C_,C_[1:n]):D.append(D[-1]+math.dist(a,b))
    m=max(2,int(D[-1]/2.6));L=[]
    for i in range(int(t0*m),int(t1*m)+1):
        d=D[-1]*min(1,i/m);j=min(n-2,max(0,int(np.searchsorted(D,d))-1));f=(d-D[j])/((D[j+1]-D[j]) or 1);L.append((C_[j][0]+(C_[j+1][0]-C_[j][0])*f,C_[j][1]+(C_[j+1][1]-C_[j][1])*f,max(1.2,w_[j][1]/2),i/m,(C_[j+1][0]-C_[j][0],C_[j+1][1]-C_[j][1])))
    s=''.join(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r+5.5:.1f}"/>' for x,y,r,_,_ in L);s=f'<g fill="{INK}">{s}</g>' if china else ''
    if colore:
        for k in range(8):   # dal bordo in ombra al filo di luce
            for x,y,r,t,_ in L:s+=f'<circle cx="{x-r*.045*k:.1f}" cy="{y-r*.06*k:.1f}" r="{r*(1-.115*k):.1f}" fill="{tinta(tra(KE,KA,(t-oro)*5),.22+.085*k)}"/>'
    if segni:
        for i in range(2,len(L)-2,4):
            x,y,r,t,(dx,dy)=L[i];d=math.hypot(dx,dy) or 1;nx,ny=-dy/d,dx/d
            if nx*.5+ny*.62<0:nx,ny=-nx,-ny
            if nx*.5+ny*.62>.25:s+=brush([(x+nx*r*1.02,y+ny*r*1.02),(x+nx*r*(.5+.1*(i%3))+1,y+ny*r*(.5+.1*(i%3)))],3.8,.05,.85)
    return s
# ═══ CARTELLO di cartone, appeso all'orlo con lo spago ═══
LET={'L':[[(0,0),(0,1)],[(0,1),(.85,1)]],'I':[[(.4,0),(.45,1)]],'B':[[(0,0),(0,1)],[(0,.02),(.75,.1),(.72,.42),(.05,.5)],[(.05,.5),(.92,.58),(.86,.94),(0,1)]],'E':[[(0,0),(0,1)],[(0,0),(.85,.02)],[(0,.5),(.65,.48)],[(0,1),(.9,.98)]],'R':[[(0,0),(0,1)],[(0,.02),(.85,.1),(.8,.44),(.05,.52)],[(.35,.55),(.95,1)]],'A':[[(0,1),(.42,0)],[(.42,0),(.95,1)],[(.18,.66),(.74,.64)]],'O':[[(.5,0),(.05,.3),(.1,.8),(.5,1),(.9,.72),(.9,.25),(.45,0)]],'C':[[(.9,.14),(.5,0),(.06,.3),(.08,.78),(.5,1),(.92,.84)]],'U':[[(0,0),(.04,.75),(.45,1),(.86,.76),(.9,0)]],'P':[[(0,0),(0,1)],[(0,.02),(.88,.12),(.84,.48),(.04,.56)]],'T':[[(0,.02),(.95,0)],[(.47,.02),(.48,1)]]}
CT=('#f2d6a0','#c0945e','#4a2e28')
def scritta(t,x0,x1,y0,y1,c,w,seme):
    R=random.Random(seme);L_=[.5 if l=='I' else .82 if l=='L' else 1 for l in t];p=(x1-x0)/sum(L_);s='';z0=.68;x=x0
    for i,l in enumerate(t):
        a,b=x-(p*.2 if l=='I' else 0)+R.uniform(-1.5,1.5),y0+R.uniform(-3,3);x+=p*L_[i]
        for S in LET[l]:P=[(a+u*p*z0,b+z_*(y1-y0)) for u,z_ in S];s+=brush(P if len(P)>2 else [P[0],((P[0][0]+P[1][0])/2+R.uniform(-1.5,1.5),(P[0][1]+P[1][1])/2),P[1]],w*R.uniform(.9,1.15),.06,.18,c,.95,mn=.7)
    return s
def cartello(testo,cx,cy,g=0,fili=2,seme=3,w=112,X0=430):   # cx,cy: centro; g: quanto pende
    R=random.Random(seme);a_=math.radians(g);q=lambda x,y:(cx+x*math.cos(a_)-y*math.sin(a_),cy+x*math.sin(a_)+y*math.cos(a_));h=40
    Q0=[(-w,-h+3),(-w*.5,-h-1),(0,-h+2),(w*.6,-h-2),(w-13,-h+1),(w-2,-h+14),(w+1,2),(w-3,h-4),(w*.5,h+1),(w*.1,h-3),(-w*.4,h+2),(-w+4,h-2),(-w-2,h*.3),(-w+2,-h*.3)];Q=cr([q(*p) for p in Q0],True,4);s=f'<path d="{path([(x+9,y+11) for x,y in Q])}" fill="#0a0610" opacity=".6" filter="url(#b0)"/>'
    for m in((-1,1) if fili==2 else (-1,)):   # spago: gira sull'orlo e scende al buco
        F_=q(m*(w-24),-h+14);X=X0+m*(26 if fili==2 else 0);Y=orlo(X);P=[(X-m*3,Y-20),(X,Y-8),(X+m*2,Y+14),((X+F_[0])/2+m*2,(Y+14+F_[1])/2),F_];s+=brush(P,11,.02,.02,mn=.8)+brush(P,5,.02,.02,'#c9a878',mn=.8)+''.join(brush([(a-3,b+2),(a+3,b-2)],2.4,.1,.1) for a,b in[at(cr(P,False,8),i/12) for i in range(1,12)])
    c=volume(Q,CT,q(0,0),(w*1.5,h*2.2),50,7,.50,.42)
    for i in range(9):y=-h+9+i*7.6;c+=brush([q(-w,y),q(0,y+R.uniform(-1.5,1.5)),q(w,y)],2,.1,.1,'#6e4c32',.35)   # le onde del cartone
    c+=sf(*q(20,34),70,8,'#5a3e30',.4,0)+sf(*q(-w+18,-26),26,12,'#5c4034',.4,0)+brush([q(-w*.2,-h),q(-w*.14,0),q(-w*.2,h)],4,.1,.3,'#5c3e2c',.8)+brush([q(-w*.2+3,-h),q(-w*.14+3,0),q(-w*.2+3,h)],2.2,.1,.3,CT[0],.8)
    c+=hatch([q(w,-h*.6),q(w,h*.6),q(w*.4,h)],[q(w*.93,-h*.5),q(w*.92,h*.5),q(w*.4,h*.76)],14,4,.05,lo=.4,hi=1)
    T_=scritta(testo,-w+17,w-10,-21,24,'#3c0a18',11.5,seme+1);c+=f'<g transform="translate({cx:.1f} {cy:.1f}) rotate({g})">{T_}</g>'
    for x in(-52,20,58)[:2 if fili==2 else 3]:c+=brush([q(x,22),q(x+1,31),q(x,39)],5,.1,.7,'#3c0a18',.85)   # vernice colata
    s+=nero(Q,13)+clip(Q,c)
    for m in(-1,1):x,y=q(m*(w-24),-h+14);s+=f'<circle cx="{x:.1f}" cy="{y:.1f}" r="6.5" fill="{INK}"/>'+(brush([(x-6,y-4),(x,y-7),(x+6,y-3)],4,.2,.2,'#c9a878') if fili==2 or m<0 else brush([(x-4,y-8),(x+8,y-12),(x+15,y-4)],3.4,.2,.4))
    return s
# ═══ TAPPO con la catenella: e' fuori, eppure l'acqua non scende ═══
GO=('#8a7f8c','#3c3444','#120c18')
def tappo(x,l=104,giri=11):
    y0=orlo(x)-16;s='';P=cr([(x-10,y0),(x-2,y0+12),(x+3,y0+34),(x-2,y0+l*.7),(x+2,y0+l)],False,10)
    for i in range(giri):
        a,b=at(P,i/(giri-.2));u,w_=at(P,min(1,(i+.5)/giri));g=math.degrees(math.atan2(w_-b,u-a)) if i<giri-1 else 90;rx,ry=(6.4,3.6) if i%2 else (6.4,2)
        s+=f'<g transform="translate({a:.1f} {b:.1f}) rotate({g:.0f})"><ellipse rx="{rx}" ry="{ry}" fill="none" stroke="{INK}" stroke-width="8.5"/><ellipse rx="{rx}" ry="{ry}" fill="none" stroke="{CR_[1]}" stroke-width="3.8"/><path d="M{-rx+1},{-ry}Q0,{-ry-1.6} {rx-2},{-ry}" stroke="{CR_[0]}" stroke-width="1.8" fill="none"/></g>'
    X,Y=x+2,y0+l+26;Q=cr([(X-20,Y-18),(X,Y-23),(X+20,Y-18),(X+25,Y+8),(X+24,Y+17),(X,Y+23),(X-24,Y+17),(X-25,Y+8)],True,7);s+=f'<path d="{path([(a+8,b+9) for a,b in Q])}" fill="#0a0610" opacity=".55" filter="url(#b0)"/>'+nero(Q,12)+clip(Q,volume(Q,GO,(X,Y),(27,27),32,6,.5)+brush([(X-25,Y+6),(X,Y+12),(X+25,Y+6)],5,.1,.1)+brush([(X-23,Y+3),(X,Y+8),(X+16,Y+5)],2.6,.1,.3,GO[0])+hatch([(X+22,Y-12),(X+25,Y+14)],[(X+8,Y-10),(X+9,Y+18)],8,4.4,.05,lo=.4,hi=1))
    return s+f'<ellipse cx="{X}" cy="{Y-24}" rx="6" ry="5" fill="none" stroke="{INK}" stroke-width="8"/><ellipse cx="{X}" cy="{Y-24}" rx="6" ry="5" fill="none" stroke="{CR_[1]}" stroke-width="3.4"/>'
def flessibile(P,w=18):
    T=Tubo(P,[w]*len(P),seme=9);n=int(sum(math.dist(a,b) for a,b in zip(P,P[1:]))/7.5);return nero(T.giro(),11)+clip(T.giro(),T.pelle(CR_,int(n*1.4),6)+''.join(brush([T.p(i/n,0),T.p(i/n+.012,.5),T.p(i/n,1)],3.4,.05,.05) for i in range(n+1)))
def manico(P,W,x,y,g,k=1.12):   # l'impugnatura col suo collo, e la rosetta
    H=Tubo(P,W,seme=8);return nero(H.giro(),12)+clip(H.giro(),H.pelle(CR_,24,7)+H.tratti(12,4.6,.4,.9)+brush([H.p(.86,0),H.p(.86,.5),H.p(.86,1)],6,.05,.05)+brush([H.p(.08,0),H.p(.08,.5),H.p(.08,1)],6,.05,.05))+soffione(x,y,g,k)
def goccia(x,y,k=1):Q=cr([(x,y-13*k),(x+6*k,y),(x+5*k,y+7*k),(x,y+10*k),(x-5*k,y+7*k),(x-6*k,y)],True,5);return nero(Q,7)+f'<path d="{path(Q)}" fill="{AC[1]}"/>'+brush([(x-3*k,y+3*k),(x-2*k,y-4*k)],2.6*k,.2,.3,'#f0ffe8')
def fuori_bordo(avvolto=0):   # il doccino penzola fuori dalla vasca
    s=esce(flessibile([(322,840),(312,806),(280,782),(236,778),(196,796),(172,836),(164,892),(170,938)]),318,808,13,262)
    s+=manico([(170,930),(171,962),(166,1000),(152,1030)],(20,24,25,18),136,1050,-52,1.02)
    return s
# ═══ BOLLE ═══
def bolle_(L):return ''.join(f'<circle cx="{x}" cy="{y}" r="{r+3.4}" fill="{INK}"/><circle cx="{x}" cy="{y}" r="{r}" fill="{AC[1]}"/><circle cx="{x}" cy="{y}" r="{r*.72}" fill="{mix(AC[1],AC[2],.45)}"/>'+brush([(x-r*.6,y-r*.1),(x-r*.4,y-r*.55),(x,y-r*.68)],r*.3,.2,.3,'#f4ffe8') for x,y,r in L)
def bolla_bocca(X,Y,r):   # una bolla posata sull'acqua, e dentro la voce che aspetta un corpo
    B=cerchio(X,Y-r*.56,r,r*.96,44);B=[(x+2.5*math.sin(i*.9),y) for i,(x,y) in enumerate(B)]
    c=f'<path d="{path(B)}" fill="{mix(AC[1],AC[2],.55)}"/>'+sf(X,Y-r*.5,r*.72,r*.62,'#0c1a26',.8,1)+sf(X,Y+r*.1,r*.8,r*.34,'#c8c04a',.42,1)
    yb=Y-r*.56+4;m=lambda a,b:(X+a*r/96,yb+b*r/96)
    LQ_=cr([m(-60,2),m(-44,-20),m(-20,-33),m(0,-26),m(20,-34),m(44,-21),m(60,0),m(46,24),m(24,39),m(0,43),m(-24,39),m(-46,25)],True,7);BO_=cr([m(-47,2),m(-30,-10),m(-8,-14),m(14,-14),m(34,-10),m(47,0),m(32,16),m(12,23),m(-12,23),m(-33,16)],True,7)
    c+=f'<path d="{path([(x+5,y+7) for x,y in LQ_])}" fill="#04080c" opacity=".7" filter="url(#b0)"/>'+nero(LQ_,8)+clip(LQ_,volume(LQ_,LA,m(0,4),(66*r/96,42*r/96),50,6,.47,.48)+''.join(brush([m(x*.92,y*.86),m(x*.72,y*.55)],4,.2,.6,INK if i%3 else LA[0],.8) for i,(x,y) in enumerate((60*math.cos(a),40*math.sin(a)+4) for a in np.arange(0,6.28,.21)))+brush([m(-40,-18),m(-19,-29),m(0,-21),m(20,-30),m(40,-18)],4.4,.3,.3,'#d88a9a',.9)+brush([m(-22,33),m(0,37),m(20,33)],5,.4,.4,'#c87a8c',.9))
    k=r/96;D=lambda L:denti([(m(x,y)[0],m(x,y)[1],w*k,h*k,s_) for x,y,w,h,s_ in L],0,0,0)
    c+=nero(BO_,7)+clip(BO_,f'<path d="{path(BO_)}" fill="#14060f"/>'+sf(X,yb+6,26*k,12*k,'#b8a83c',.7,0)+D([(-32,16,13,-13,1),(-18,22,15,-17,-1),(-2,25,15,-15,1),(14,25,15,-18,0),(29,19,13,-12,-1)])+D([(-35,-11,12,12,1),(-22,-15,14,19,0),(-7,-17,15,17,1),(9,-17,15,22,-1),(24,-14,13,15,0),(36,-9,11,11,-1)]))+brush(BO_+[BO_[0]],5,.02,.02,mn=.7)
    # il vetro d'acqua sopra
    c+=brush(cerchio(X,Y-r*.56,r*.90,r*.86,20,150,262),r*.10,.35,.35,'#eafff0',.85)+brush(cerchio(X,Y-r*.56,r*.90,r*.86,10,276,296),r*.07,.3,.3,'#eafff0',.7)+brush(cerchio(X,Y-r*.56,r*.90,r*.86,16,-20,62),r*.07,.4,.4,AC[0],.65)+hatch(cerchio(X,Y-r*.56,r*.98,r*.95,16,-34,70),cerchio(X,Y-r*.56,r*.84,r*.80,16,-30,66),18,4.4,.05,lo=.3,hi=.9)
    return base(nero(B,12)+clip(B,c),X,Y,r*.86,r*.15)
# ═══ DITA sull'orlo: la mano e' sotto, l'acqua la nasconde ═══
def presa(X,m=1,n=4,seme=40,su=0,pollice_=0):   # m: da che parte guarda il mignolo
    R=random.Random(seme);Lg=(40,48,45,34) if m>0 else (34,45,48,40);D='';Yo=orlo(X)
    dorso=cr([(X-58,Yo+4),(X-56,Yo-18-su),(X-34,Yo-34-su),(X,Yo-39-su),(X+34,Yo-34-su),(X+56,Yo-18-su),(X+58,Yo+4)],True,7)
    D+=nero(dorso,13)+clip(dorso,volume(dorso,PD,(X,Yo-10-su),(64,38),40,6,.46)+''.join(riga([(X-42+28*i+m*6,Yo-34-su),(X-42+28*i+m*2,Yo-22-su),(X-42+28*i,Yo-8)],5,.4,.4,PD[0],-4,0) for i in range(4))+hatch([(X+58,Yo-14),(X+30,Yo-34-su)],[(X+38,Yo-4),(X+18,Yo-14)],10,4.6,.05,lo=.4,hi=1)) if su else ''
    s=''
    for i in range(n):x=X-39+26*i;y=orlo(x);l=Lg[i]+R.uniform(-2,2);s+=f'<path d="{path(cerchio(x+7,y+8,14,l*.72))}" fill="#0a0610" opacity=".5" filter="url(#b0)"/>'+ditone([(x+m*3,y-17),(x+m*1,y-2),(x-m*1,y+l*.35),(x-m*2,y+l*.72)],(26,28,25,18),1,seme+i,8)
    return D,s
# ═══ TESTA: capelli e cranio una pelle sola, come da grande ═══
def rilievo(z,naso=1):
    z=z+cresta(z,[(515,340),(515,400),(515,450)],11,8)*naso
    if naso:z=z+gonfia([NQ_],BT)*1.25*sm(366,450,YY)
    for m in(-1,1):
        X=lambda a:FX+m*a
        if naso:z=z+cresta(z,[(X(66),462),(X(104),454),(X(136),436)],15,14)-cresta(z,[(X(98),500),(X(100),545),(X(84),590)],15,12)+cresta(z,[(X(20),372),(X(56),352),(X(100),362)],16,12)-cresta(z,[(X(36),398),(X(82),396)],24,18)+cresta(z,[(X(44),500),(X(66),540),(X(66),590)],12,7)
        for a,b,h in((14,30,7),(44,74,8),(78,108,8)):z=z+cresta(z,[(X(a*.7),272),(X(a),304),(X(b*.95),336)],10,h)*(1-sm(318,352,YY))
    return z
def capo(GB,vol,naso=1,soglia=(.74,1.06),dy0=0):
    TT={k:Tubo(P,W,seme=i,nodi=.03) for i,(k,(P,W)) in enumerate(GB.items())};z=rilievo(gonfia([vol]+[T.giro() for T in TT.values()],BT),naso)
    d=np.hypot((XX-FX)/150,(YY-400)/170);far=np.abs(XX-FX);K=np.where(YY<400,sm(*soglia,d),sm(148,176,far));K=np.maximum(K*sm(300,330,far+np.where(YY<400,400,170)),K*(YY<400))
    S_=pelle_unica(z,BT,(PD,KE,lambda x,y:K));pi=''
    for k in TT:
        T=TT[k];n=sum(math.dist(p,q) for p,q in zip(GB[k][0],GB[k][0][1:]))
        for j,(a,b,e) in enumerate(((.30,.17,.60),(.66,.014,.46)) if k!='C' else ((.34,.035,.62),(.70,.0,.4))):pi+=riga(T.r(a,b,e,12,.02),7.5 if j else 6,.45,.55,'#f4f2d0',-3,-2)
        pi+=T.tratti(int(n/11),5.5,.3,.85,.16,1)
    return TT,S_,pi
def ciuffi(TT,L,scala=1.3,w=29,s0=300):
    s='';sd=s0
    for k,l_ in L:
        for t,m,l in l_:sd+=1;s+=fronda(lungo(TT[k],t,m,l*scala),w,sd,.22 if sd%2 else .06)
    return s
def in_cima(T,sc,seme,f=corista):a,b=T.p(.94,.5),T.p(1,.5);g=math.degrees(math.atan2(-(b[0]-a[0]),b[1]-a[1]));r=math.radians(g);return f(b[0]-math.sin(r)*46*sc,b[1]+math.cos(r)*46*sc,g,sc,seme)
def muto(x,y,g,k,seme):   # il coro non e' ancora sveglio: occhi chiusi, labbra cucite
    Q=cr([(10,-60),(13,-44),(24,-28),(32,-6),(26,18),(16,38),(0,45),(-16,38),(-26,18),(-32,-6),(-24,-28),(-13,-44),(-10,-60)],True);c=volume(Q,lambda a,b:tra(KE,tra(PD,KE,.22),(b+46)/26),(0,2),(33,56),40,8,.46)
    for m in(-1,1):c+=sf(m*13,-5,12,11,'#150f26',.85,0)+brush([(m*4,-4),(m*13,3),(m*24,-5)],5,.2,.2)+riga([(m*2,-14),(m*13,-18),(m*27,-12)],5,.2,.4,PD[0],0,5)+brush([(m*24,3),(m*17,15),(m*19,27)],4.6,.2,.5)+brush([(m*8,5),(m*13,13),(m*12,20)],3.2,.2,.6)
    c+=brush([(-4,8),(0,2),(4,8)],4,.2,.2)+brush([(-15,25),(0,22),(15,26)],5,.15,.15)+''.join(brush([(a,17+abs(a)*.1),(a+R.uniform(-1,1),31)],2.8,.1,.1) for a in(-10,-4,3,9))+riga([(-5,-58),(-7,-42),(-12,-28)],4,.2,.6,KE[0],-2,0)+riga([(5,-58),(7,-42),(12,-30)],4,.2,.6)
    return f'<g transform="translate({x} {y}) rotate({g}) scale({k})">{nero(Q,11)+clip(Q,c)}</g>'
def cute(S_,l=1):   # la fronte: rughe e luci fredde, uguali a quelle di dopo
    s=S_+(sf(515,300,60,26,'#f4eef0',.4,1) if l else sf(515,306,150,30,'#6a5c86',.55,1)+sf(590,290,60,36,'#3c3058',.6,1))
    for y,a,b,c in((300,-46,40,5),(284,-34,30,5)):s+=riga([(FX+a,y+8),(FX+a*.4,y),(FX+b*.3,y+3),(FX+b,y+9)],c,.35,.4,PD[0],0,5)
    return s
def viso(S_,sopr,oc=1):   # dalla fronte al naso, come l'adulta; la bocca la aggiunge chi serve
    s=cute(S_)
    for x,y,a,b,c,o in((455,402,58,46,'#241a3c',.95),(575,400,58,46,'#1e1534',.97),(452,436,30,16,'#5a7a6a',.45),(580,470,18,30,'#4c6c60',.4),(515,430,26,30,'#f6f0f4',.35),(440,446,26,12,'#f8f0f4',.7),(586,446,24,11,'#e4dcec',.55)):s+=sf(x,y,a,b,c,o,1)
    for P in([(398,470),(412,500),(404,532)],[(412,500),(426,512)],[(634,462),(620,494),(622,524)],[(470,300),(462,322),(470,340)]):s+=brush(P,4.6,.1,.8,'#5f7f78',.7)
    for P in sopr:s+=brush(P,9,.25,.6)+brush([(x,y-7) for x,y in P],3.4,.3,.5,'#fff8fa',.6)
    s+=riga([(500,322),(505,344),(500,374)],7,.3,.6,PD[0])+riga([(531,320),(526,344),(530,374)],7,.3,.6,PD[0])
    s+=hatch([(664,404),(668,440),(654,476),(634,520),(624,566),(604,620),(566,662)],[(620,404),(622,436),(612,466),(596,508),(588,556),(570,604),(544,644)],34,6.5,.05,lo=.4,hi=1)+hatch([(368,404),(362,440),(376,476),(396,520),(406,566),(426,618)],[(398,408),(396,438),(406,466),(424,506),(432,552),(448,600)],20,5.5,-.05,lo=.35,hi=1)
    for m,l,n_ in((-1,'#f0ece4',5),(1,'#c8bed4',7)):
        for i in range(n_):y=486+i*13;s+=brush([(FX+m*(120-i*3.6),y),(FX+m*(106-i*3),y+9),(FX+m*(92-i*2),y+12)],6-i*.3,.1,.7)
        for a,b in((-10,-14),(-2,2),(8,16)):s+=riga([(FX+m*108,400+a),(FX+m*120,400+a+b*.5),(FX+m*132,400+a+b)],5,.15,.6,l,0,-4)
    s+=hatch([(420,372),(440,360),(470,352)],[(432,392),(448,380),(474,372)],8,4.4,0,lo=.4,hi=1)+hatch([(560,350),(592,360),(616,376)],[(556,372),(584,382),(604,394)],9,4.8,0,lo=.4,hi=1)+hatch([(418,424),(436,440),(462,446)],[(428,442),(444,456),(466,462)],9,4.4,0,lo=.4,hi=1)+hatch([(566,446),(594,440),(614,424)],[(562,462),(588,458),(606,444)],10,4.8,0,lo=.4,hi=1)
    return s
def testa_(TT,S_,pi,vol,F_,sopra=''):return ''.join(nero(T.giro(),13) for T in TT.values())+nero(vol,16)+''.join(clip(T.giro(),S_) for T in TT.values())+clip(vol,F_)+pi+sopra
if FASE==0:
    b=bolla_bocca(560,812,100)+bolle_(((676,814,15),(702,820,9),(446,818,12),(424,810,7),(650,826,8),(790,806,8),(334,806,6)))+onda(562,818,150,13)
    tutto=retro+b;davanti=fronte()+cartello('LIBERA',430,918,-3)+tappo(706)+zampe+fuori_bordo()+goccia(118,1092,.9)
elif FASE==1:
    DY=500;GB={'L3':([(420,352),(368,316),(322,318),(296,352)],(76,46,31,4)),'L2':([(446,330),(398,252),(336,214),(276,226),(250,272)],(76,46,32,20,3)),'L1':([(480,306),(452,214),(408,150),(352,126)],(76,44,29,3)),'C':([(514,300),(524,204),(500,128),(520,64),(566,52)],(76,46,31,23,17)),'R1':([(546,306),(584,214),(640,158),(696,152)],(76,44,29,3)),'R2':([(576,330),(634,262),(702,240),(750,272),(762,318)],(76,46,32,20,3)),'R3':([(604,352),(660,316),(706,326),(726,356)],(76,44,29,4))}
    CU_=cr([(515,232),(584,244),(634,288),(660,350),(660,420),(370,420),(370,350),(396,288),(446,244)],True,9);TT,S_,pi=capo(GB,CU_,0)
    die=ciuffi(TT,(('L2',((.42,-1,84),(.62,1,80),(.84,-1,60))),('L1',((.46,1,60),(.66,-1,84),(.90,1,70),(.96,-1,56))),('C',((.40,-1,60),(.58,1,84),(.76,-1,60))),('R1',((.42,-1,60),(.62,1,84),(.86,-1,70),(.96,1,56))),('R2',((.40,1,84),(.62,-1,76),(.86,1,56))),('L3',((.6,1,56),)),('R3',((.6,-1,50),))),1.25,27)
    fo=''.join(fronda([(FX+math.cos(a)*80,330+math.sin(a)*70),(FX+math.cos(a)*150,330+math.sin(a)*140),(FX+math.cos(a+.10)*206,330+math.sin(a+.10)*196),(FX+math.cos(a+.04)*246,340+math.sin(a+.04)*226)],42,400+i,.52,0) for i,a in enumerate([math.radians(g) for g in(200,222,246,270,294,318,340)]))
    t=testa_(TT,S_,pi,CU_,cute(S_,0))+in_cima(TT['C'],.92,3,muto)
    D,dd=presa(388,1,4,44)
    # un'alga sola: esce dall'acqua, scavalca l'orlo, si avvita al doccino e tiene la punta in fuori
    xm=lambda y:float(np.interp(y,(830,892,938,962,1000,1030),(170,164,170,171,166,152)));giri=3;NP=8
    EL=[(xm(848+46*k/NP)+22*math.cos(k/NP*6.283),848+46*k/NP+6*math.sin(k/NP*6.283)) for k in range(giri*NP+1)]
    al_t=esce(corda([(366,846),(357,806),(320,776),(268,762),(224,774),(204,808)]+EL+[(212,996),(236,1012),(238,1038),(222,1056),(232,1080)],[22,26,27,26,25,24]+[23]*len(EL)+[21,18,14,9,2]),360,808,17,300);al_f=''
    for g_ in range(giri):   # davanti passa solo mezzo giro alla volta; dove torna dietro, niente linea che tagli
        A_=EL[g_*NP:g_*NP+NP//2+1];pr=EL[g_*NP-1] if g_ else (200,828);dp=EL[g_*NP+NP//2+1];mezzo=lambda a,b,k:(a[0]+(b[0]-a[0])*k,a[1]+(b[1]-a[1])*k)
        al_f+=f'<path d="{path([(x+3,y+4) for x,y in A_]+[(x+2,y+20) for x,y in A_[::-1]])}" fill="#0a0610" opacity=".5" filter="url(#b0)"/>'+corda(A_,[23]*len(A_),0,1,0)+corda([mezzo(A_[0],pr,.8)]+A_+[mezzo(A_[-1],dp,.35)],[23]*(len(A_)+2),1,0,oro=2)
    tutto=retro+base(sposta(fo+die+t,0,DY),FX,814,166,13)+bolle_(((706,812,11),(728,820,7),(300,818,8),(674,824,6)))
    davanti=fronte()+cartello('OCCUPATA',440,924,4,w=132)+dd+tappo(706)+zampe+al_t+fuori_bordo()+al_f
elif FASE==2:
    DY=362;GB={'L3':([(442,372),(388,318),(322,322),(272,382),(250,470)],(84,54,40,33,28)),'L2':([(452,330),(406,244),(338,198),(262,218),(222,284)],(84,52,37,27,18)),'L1':([(482,306),(456,208),(410,142),(350,118),(304,140)],(82,50,34,25,18)),'C':([(514,300),(520,196),(546,134),(534,92)],(80,48,31,12)),'R1':([(546,306),(582,212),(642,148),(708,134),(752,170)],(82,50,35,26,18)),'R2':([(574,330),(630,250),(706,216),(782,246),(816,312)],(84,52,37,28,18)),'R3':([(588,372),(648,318),(716,328),(764,386),(786,470)],(84,54,39,32,28))}
    TT,S_,pi=capo(GB,VOLTO)
    die=ciuffi(TT,(('L2',((.40,-1,110),(.54,1,110),(.70,-1,90),(.86,1,90))),('L1',((.42,1,64),(.58,-1,84),(.74,1,100),(.88,-1,60))),('R1',((.40,-1,64),(.58,1,96),(.74,-1,76),(.90,1,80))),('R2',((.40,1,110),(.54,-1,96),(.70,1,100),(.86,-1,80))),('R3',((.48,1,96),(.66,-1,90),(.84,1,90))),('L3',((.46,-1,96),(.64,1,90),(.84,-1,80))),('C',((.52,-1,64),(.64,1,70),(.90,1,44)))))
    fo=''.join(fronda([(FX+math.cos(a)*90,370+math.sin(a)*110),(FX+math.cos(a)*180,370+math.sin(a)*176),(FX+math.cos(a+.10)*242,372+math.sin(a+.10)*230),(FX+math.cos(a+.05)*288,384+math.sin(a+.05)*262)],46,420+i,.52,0) for i,a in enumerate([math.radians(g) for g in(184,204,224,244,262,280,298,318,338,356)]))
    F_=viso(S_,([(494,346),(470,340),(436,344),(404,362)],[(538,342),(562,336),(598,344),(630,364)]))
    t=testa_(TT,S_,pi,VOLTO,F_,clip(VOLTO,nd)+occhio_d(455,400,-1,2,0,4)+occhio_d(575,398,1,5,0,4))+in_cima(TT['L2'],.94,1)+in_cima(TT['R2'],.94,5)+in_cima(TT['L1'],.84,2,muto)+in_cima(TT['R1'],.84,4,muto)
    A_,a_=presa(296,-1,4,50,1);B_,b_=presa(736,1,4,60,1)
    rif=''.join(brush([(x-w_,y),(x-w_*.2,y+2.5),(x+w_*.3,y-1),(x+w_,y+1)],h_,.3,.3,c,o) for x,y,w_,h_,c,o in((470,819,46,4.4,PD[1],.8),(552,820,40,4.4,PD[1],.75),(505,814,30,3.6,PD[0],.7),(600,810,24,3.6,PD[1],.7),(424,810,24,3.6,PD[0],.6),(516,825,60,4,'#d8d060',.75)))
    per=base(manico([(960,850),(959,790),(957,734),(950,698),(933,671)],(20,22,25,24,17),918,662,32,1.06),958,800,20,5)
    tutto=retro+tuffi(sposta(fo+die+t,0,DY),((259,790,18,6),(FX,788,160,24),(775,790,18,6)))+rif+per+bolle_(((470,822,7),(560,824,9),(578,820,5),(806,816,8),(214,808,7)))+A_+B_
    davanti=fronte()+cartello('OCCUPATA',470,968,66,1,w=126)+a_+b_+tappo(628)+zampe+fronda([(222,802),(186,806),(164,840),(158,896),(140,950),(146,1004)],36,72,.06,0,.5)+fronda([(900,812),(928,812),(946,846),(938,898),(956,950)],32,75,.0,0,.5)
else:
    DY=96;GB={'L3':([(442,372),(388,312),(330,320),(298,396),(308,500),(294,600),(300,740)],(84,54,40,33,30,28,26)),'L2':([(452,330),(404,238),(322,188),(238,200),(182,254),(170,316)],(84,52,37,29,23,18)),'L1':([(482,306),(452,200),(392,128),(320,102),(264,124)],(82,50,36,27,18)),'C':([(514,300),(520,190),(547,124),(535,82)],(80,48,32,12)),'R1':([(546,306),(584,202),(650,136),(732,114),(790,142)],(82,50,36,27,18)),'R2':([(574,330),(632,246),(718,208),(808,230),(858,296)],(84,52,37,28,19)),'R3':([(588,372),(648,314),(726,318),(784,374),(796,446)],(84,54,39,30,21))}
    V3=cr([(515,236),(584,246),(632,290),(655,348),(654,404),(658,440),(644,476),(628,520),(616,566),(598,618),(566,658),(534,674),(515,676),(496,674),(464,658),(432,618),(414,566),(402,520),(386,476),(372,440),(376,404),(375,348),(398,290),(446,246)],True,9)
    TT,S_,pi=capo(GB,V3)
    die=ciuffi(TT,(('L2',((.40,-1,120),(.52,1,130),(.66,-1,100),(.78,1,110),(.90,-1,56))),('L1',((.42,1,64),(.55,1,120),(.70,-1,66),(.84,1,96),(.93,-1,56))),('R1',((.40,1,110),(.54,-1,70),(.68,1,120),(.84,-1,60),(.93,1,76))),('R2',((.40,1,120),(.54,-1,110),(.68,1,120),(.82,-1,86),(.92,1,80))),('R3',((.48,1,110),(.62,-1,110),(.78,1,100),(.90,-1,76))),('L3',((.30,1,110),(.42,1,110),(.56,-1,90),(.68,1,90))),('C',((.52,-1,70),(.62,1,74),(.86,-1,50),(.94,1,44)))),1.35)
    fo=''.join(fronda([(FX+math.cos(a)*90,370+math.sin(a)*110),(FX+math.cos(a)*186,370+math.sin(a)*184),(FX+math.cos(a+.10)*254,376+math.sin(a+.10)*242),(FX+math.cos(a+.05)*306,390+math.sin(a+.05)*274)],46,440+i,.52,0) for i,a in enumerate([math.radians(g) for g in(172,196,216,236,254,272,290,308,328,350,12)]))
    F_=viso(S_,([(494,350),(470,346),(436,350),(404,366)],[(538,332),(562,318),(598,322),(632,350)]))
    for m in(-1,1):
        q=lambda a,b:(FX+m*a,b);lu=PD[0] if m<0 else '#cfc6dc';F_+=riga([q(38,494),q(60,520),q(70,554),q(64,588)],8.5,.25,.5,lu,-4,-1)+riga([q(58,470),q(80,484),q(92,512)],7,.3,.6,lu,-3,-3)+riga([q(94,540),q(90,574),q(78,606)],6,.3,.6,lu,-3,-1)
    F_+=riga([(488,650),(515,643),(544,650)],6.5,.3,.4,PD[0],0,6)+hatch([(486,664),(515,672),(548,664)],[(490,652),(515,658),(544,652)],10,4.4,0,lo=.4,hi=1)
    LQ3=cr([(515,540),(528,533),(548,538),(566,556),(573,580),(566,604),(546,622),(515,630),(484,622),(464,604),(457,580),(464,556),(482,538),(502,533)],True,8);BO3=cr([(515,553),(538,557),(551,570),(554,584),(546,600),(530,609),(515,611),(500,609),(484,600),(476,584),(479,570),(492,557)],True,8)
    bc=nero(LQ3,8)+clip(LQ3,volume(LQ3,LA,(515,582),(60,50),54,6,.45,.47)+''.join(brush([(515+math.cos(a)*40,583+math.sin(a)*31),(515+math.cos(a)*55,583+math.sin(a)*45)],4.2,.2,.6,INK if i%3 else LA[0],.8) for i,a in enumerate(np.arange(0,6.28,.2)))+brush([(478,552),(500,538),(515,545),(531,538),(552,552)],4,.3,.3,'#d88a9a',.8)+brush([(490,619),(515,625),(542,618)],5,.4,.4,'#c87a8c',.8))
    bc+=nero(BO3,7)+clip(BO3,f'<path d="{path(BO3)}" fill="#14060f"/>'+sf(515,590,26,20,'#c8b844',.75,0)+denti([(492,611,13,-12,1),(505,613,14,-14,0),(520,613,14,-12,-1),(535,610,13,-14,0)],0,0,0)+denti([(484,556,12,13,1),(497,553,14,17,0),(512,551,15,20,1),(527,551,15,17,-1),(541,555,13,14,-1)],0,0,0))+brush(BO3+[BO3[0]],6,.02,.02,mn=.7)
    t=testa_(TT,S_,pi,V3,F_,clip(V3,nd)+bc+occhio_d(455,400,-1,2,-1,4,5)+occhio_d(575,398,1,5,-3,4,-2))
    t+=in_cima(TT['L2'],.98,1)+in_cima(TT['R1'],.88,4)+in_cima(TT['R2'],.98,5)+in_cima(TT['R3'],.90,6)+in_cima(TT['L1'],.86,2,muto)
    # collo e spalle a pelo d'acqua
    CO=cr([(462,700),(462,770),(436,800),(396,816),(396,880),(640,880),(640,816),(600,800),(570,770),(570,700)],True,8);col=nero(CO,14)+clip(CO,volume(CO,PD,(516,790),(130,100),60,8,.46)+sf(516,764,80,24,'#1c1434',.9,1)+riga([(494,762),(498,790),(508,816)],7,.4,.4,PD[0])+riga([(540,762),(536,790),(526,816)],7,.4,.4,PD[0])+hatch([(570,740),(572,772),(604,802),(640,820)],[(544,744),(546,780),(572,810),(606,826)],16,6,.05,lo=.4,hi=1)+''.join(riga([(472,766+i*13),(482,772+i*13),(484,781+i*12)],6,.2,.5,'#d8708a',-3,0)+riga([(561,766+i*13),(551,772+i*13),(549,781+i*12)],6,.2,.5,'#b85a78',3,0) for i in range(3)))
    # la mano che tira via la lisca: polso, dorso e dita lunghe, una pelle sola
    AR=Tubo([(236,880),(238,820),(252,764),(276,722)],(60,54,44,38),seme=1);M3=cr([(262,738),(256,706),(268,676),(294,664),(322,672),(336,694),(328,722),(304,742),(282,748)],True,7)
    DI=[Tubo(P,W,seme=i) for i,(P,W) in enumerate((([(312,690),(342,668),(374,676),(392,702)],(31,27,23,16)),([(302,682),(322,636),(346,602),(368,582)],(30,26,22,16)),([(284,680),(290,628),(304,590),(324,564)],(29,25,21,15)),([(268,688),(260,646),(258,612),(266,582)],(26,22,19,14))))];DP_=[punta(T) for T in DI]
    b3=(180,530,440,900);z3=gonfia([AR.giro(),M3]+[g for g,_ in DP_],b3);Y3,X3=np.mgrid[b3[1]:b3[3],b3[0]:b3[2]].astype(np.float32);PE3=pelle_unica(z3,b3,(PD,PD,lambda x,y:0*x));sag=[AR.giro(),M3]+[g for g,_ in DP_]
    ma=''.join(nero(q_,14) for q_ in sag)+''.join(clip(q_,PE3) for q_ in sag)+AR.tratti(18,6,.3,.85,.3,.98)+riga(AR.r(.36,.45,.98,8,.03),4.6,.4,.6,PD[0])+brush([AR.p(.5,.55),AR.p(.68,.6),AR.p(.86,.5)],4,.1,.7,'#5f7f78',.7)
    for T in DI:
        for t_ in(.40,.70):ma+=''.join(brush([T.p(t_+d+.01,.16),T.p(t_+d-.01,.5),T.p(t_+d+.01,.80)],3.4,.35,.35) for d in(-.02,.02))
        ma+=T.tratti(10,4.4,.3,.8,.05,.95)
    ma+=riga([(300,712),(288,704),(276,712)],5,.3,.5,PD[0])+hatch([(334,700),(326,722),(302,742)],[(316,698),(308,714),(290,730)],9,4.6,.05,lo=.4,hi=1)+''.join(u_ for _,u_ in DP_)
    ma=nero(cerchio(350,706,30,20),14)+ma;pol=ditone([(304,734),(334,742),(364,736),(388,722)],(30,28,24,17),1,33,8)
    # LISCA: chi canta deve prima liberarsi la gola
    A0,B0=(396,714),(520,682);dx,dy=B0[0]-A0[0],B0[1]-A0[1];Ld=math.hypot(dx,dy);nx,ny=-dy/Ld,dx/Ld;L_=lambda k,h:(A0[0]+dx*k+nx*h,A0[1]+dy*k+ny*h+10*math.sin(k*3.14));OS=('#fbf4d8','#cbbd94','#4c4048');li=''
    for i in range(7):   # spine: curve, si accorciano verso la coda
        k=.20+i*.093;h=12+i*3.4;
        for s_ in(-1,1):P=[L_(k,0),L_(k-.02,s_*h*.55),L_(k-.07,s_*h)];li+=brush(P,10,.02,.35,mn=.7)+brush(P,4.4,.02,.4,OS[0],mn=.7)
    P=[L_(k,0) for k in(-.02,.2,.4,.6,.8,.92)];li+=brush(P,15,.02,.02,mn=.9)+brush(P,8,.02,.02,OS[1],mn=.9)+brush([(x-1,y-2) for x,y in P],3.4,.05,.05,OS[0])+''.join(brush([L_(k,-4),L_(k,4)],2.6,.1,.1) for k in np.arange(.12,.88,.062))
    CD=cr([L_(.06,0),L_(-.05,-7),L_(-.17,-25),L_(-.15,-9),L_(-.20,0),L_(-.15,10),L_(-.17,26),L_(-.05,7)],True,5);li=nero(CD,10)+clip(CD,volume(CD,OS,L_(-.1,0),(26,26),24,5,.5)+''.join(brush([L_(-.02,h*.2),L_(-.17,h)],2.4,.1,.3) for h in(-18,-9,0,9,18)))+li
    TE_=cr([L_(.86,-12),L_(.95,-21),L_(1.08,-20),L_(1.2,-8),L_(1.22,4),L_(1.08,17),L_(.95,19),L_(.86,10)],True,6);li+=clip([(x,y+DY) for x,y in BO3]+[],'')+nero(TE_,10)+clip(TE_,volume(TE_,OS,L_(1.03,0),(26,22),28,5,.5)+f'<circle cx="{L_(1.03,-5)[0]:.1f}" cy="{L_(1.03,-5)[1]:.1f}" r="6.5" fill="{INK}"/><circle cx="{L_(1.03,-5)[0]-2:.1f}" cy="{L_(1.03,-5)[1]-2:.1f}" r="1.8" fill="#d8e070"/>'+brush([L_(.92,-14),L_(.94,0),L_(.92,13)],3.4,.2,.3)+brush([L_(1.22,2),L_(1.12,6)],3,.1,.3))
    bav=''.join(brush(P,8,.1,.3,mn=.5)+brush(P,4,.1,.3,AC[0],.9,mn=.5) for P in([(474,694),(470,712),(472,730)],[(447,706),(445,722),(447,734)]))
    # il doccino: lo tiene ancora basso
    DO_=60;b4=(660,500,900,860);z4=gonfia([BD.giro(),DP,cr([(706,560),(740,530),(790,540),(836,590),(846,650),(800,690),(760,690)],True,6)],b4);PE4=pelle_unica(z4,b4,(PD,PD,lambda x,y:0*x));br4=[BD.giro(),DP]
    dx_=base(sposta(''.join(nero(q_,15) for q_ in br4)+''.join(clip(q_,PE4) for q_ in br4)+BD.tratti(30,6.5,.35,.95,.1,.98)+riga(BD.r(.36,.5,.95,8,.03),4.6,.4,.6,PD[0]),0,DO_),846,806,34,7)
    do=base(sposta(nero(HD.giro(),12)+clip(HD.giro(),HD.pelle(CR_,24,7)+HD.tratti(12,4.6,.4,.9))+soffione(698,536,38,1.12)+dita+pollice,0,DO_),786,812,15,5)
    tutto=retro+sposta(fo+die,0,DY)+base(sposta(nero(TT['L3'].giro(),13)+clip(TT['L3'].giro(),S_),0,DY),297,800,15,5)+base(col,516,822,122,8)+dx_+clip([(0,0),(1200,0),(1200,798),(0,798)],sposta(t,0,DY))+base(ma,239,802,32,7)+li+pol+do+bolle_(((742,814,9),(724,822,6),(372,816,8),(352,822,5),(640,824,7)))
    davanti=fronte()+zampe+fuori
