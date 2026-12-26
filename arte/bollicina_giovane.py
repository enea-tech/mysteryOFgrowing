# Bollicina Pigra da giovane. Due parti, richiamate da bollicina.py: i gambi (prima del rilievo) e la scena (alla fine)
def boccio(T,k=1):   # il calice ancora chiuso, arrotolato a punta
    a,b=T.p(.93,.5),T.p(1,.5);d=math.dist(a,b);f=((b[0]-a[0])/d,(b[1]-a[1])/d);e=lambda u,n:(b[0]+f[0]*u*k-f[1]*n*k,b[1]+f[1]*u*k+f[0]*n*k)
    return e,cr([e(-26,-13),e(0,-20),e(24,-30),e(50,-25),e(72,-11),e(92,3),e(98,12),e(82,13),e(66,19),e(46,27),e(22,29),e(0,20),e(-26,13)],True,7)
if PARTE=='gambi':
    GAMBI={0:{},
     1:{'C':([(600,540),(602,430),(602,350),(600,300),(584,262),(558,244)],(56,42,30,27,24,20))},
     2:{'S':([(556,540),(570,440),(572,372),(564,312),(524,270),(466,262),(418,284)],(60,46,34,31,28,25,22)),'C':([(600,540),(602,430),(602,350),(600,290),(588,240),(572,206)],(60,46,34,31,27,22)),'D':([(642,540),(634,440),(630,372),(640,318),(676,280),(724,266)],(60,46,32,28,24,19))},
     3:{'S':([(556,540),(570,440),(572,372),(556,302),(486,252),(384,246),(286,296),(214,390),(180,500),(166,596),(164,664)],(60,46,36,34,32,31,30,29,28,27,26)),'C':GAMBI['C'],'D':GAMBI['D']}}[FASE]
    TG={k:Tubo(P,W,seme=i,nodi=.03) for i,(k,(P,W)) in enumerate(GAMBI.items())}
    CAL={0:lambda:{},1:lambda:{'C':boccio(TG['C'],.80)},2:lambda:{'S':calice(TG['S'],.82),'C':boccio(TG['C'],.98),'D':boccio(TG['D'],.72)},3:lambda:{'S':calice(TG['S'],1.02),'C':calice(TG['C'],.90),'D':calice(TG['D'],1.0)}}[FASE]()
else:
    velo=lambda s,b:(lambda i:f'<mask id="m{i}" maskUnits="userSpaceOnUse" x="0" y="0" width="1200" height="1200"><rect width="1200" height="1200" fill="#fff"/>{b}</mask><g mask="url(#m{i})">{s}</g>')(nuovo())
    foro=lambda P,f='b0',o=1,c='#000':f'<path d="{path(P)}" fill="{c}" opacity="{o}" filter="url(#{f})"/>'
    # ═══ NEBBIA: nuvole a bozzoli, con la stessa luce di tutto il resto ═══
    BN=(214,320,986,1100);Xn,Yn=campo(BN);R=random.Random(31);zn=np.zeros_like(Xn);BZ=[];chi=np.zeros(Xn.shape,np.int16)
    for i in range(92):
        x,y=R.uniform(230,970),R.uniform(330,1080);r=R.uniform(38,92)*(.55 if y<470 else 1);BZ.append((x,y,r));u=np.hypot(Xn-x+10*np.sin(Yn/31+i),(Yn-y)*1.18+9*np.sin(Xn/27+i*2));v=np.where(u<r,np.sqrt(np.maximum(0,r*r-u*u))*.62+R.uniform(0,16),0);chi=np.where(v>zn,i,chi);zn=np.maximum(zn,v)
    zn=sfoca(zn.astype(np.float32),3.2)
    NB=(('#e6ead6','#8d9f9c','#38465a'),('#cbbede','#75688f','#2c2546'));fumo=pelle_unica(zn,BN,(NB[0],NB[1],lambda x,y:np.clip(.42+.34*rum(x.shape,60,4)+sm(700,1050,y)*.35,0,1)),.56,.42,.010,1.7,.03*rum(zn.shape,7,5))
    E_=lambda x,y:chi[int(min(max(y-BN[1],0),chi.shape[0]-1)),int(min(max(x-BN[0],0),chi.shape[1]-1))]
    for k,(x,y,r) in enumerate(BZ):   # riccioli di china, solo dove il bozzolo finisce davvero sopra al vicino
        P=[];PP_=[]
        for g in range(-40,330,7):
            c,d=math.cos(math.radians(g)),math.sin(math.radians(g));f=next((u for u in np.arange(1.02,.3,-.03) if E_(x+c*r*u,y+d*r*u)==k),0)
            if f>.5 and abs(x+c*r*f-600)<350 and 340<y+d*r*f<1080 and (not P or abs(f-P[-1][2])<.09):P.append((x+c*r*f,y+d*r*f,f))
            else:PP_.append(P);P=[]
        for P in sorted(PP_+[P],key=len)[-1:]:
            if len(P)>7 and k%3:
                P=[(a,b) for a,b,_ in P[1:13:2]];fumo+=brush(cr(P,False,5),R.uniform(4,6),.45,.75,INK,.72)+brush([(a-(a-x)*.07,b-(b-y)*.07) for a,b in cr(P,False,5)],3,.45,.75,'#f8faea',.7)
    collo=clip([(500,300),(700,300),(700,452),(500,452)],pie)
    corpo_=lambda capo,velo_,mano_='':nero(VE,18)+clip(VE,fondo_v+capo+collo+mano_+velo_)+(vetro if FASE>1 else vetro_s)
    intera=man_s+man_d+piede_d+nero(CES,14)+clip(CES,PAGL+righe)+piede_c+f'<path d="{path([(x,float(su(x))+24) for x in range(222,980,14)],False)}" fill="none" stroke="#1a0e18" stroke-width="18" opacity=".5" filter="url(#b0)"/>'+orlo_c
    lancetta=lambda h,m:dict(rotta=0,corta=[(-3*math.cos(math.radians(h*30-90)),-3*math.sin(math.radians(h*30-90))),(15*math.cos(math.radians(h*30-90)),15*math.sin(math.radians(h*30-90))),(25*math.cos(math.radians(h*30-90)),25*math.sin(math.radians(h*30-90)))],lunga=[(k*math.cos(math.radians(m*6-90)),k*math.sin(math.radians(m*6-90))) for k in(-6,18,39)])
    CX,CY=1096,1022   # la sveglia sta in piedi sulle assi, accanto alla cesta
    # un cuscino pronto in ogni bolla vuota
    CU=cr([(-52,34),(-40,30),(-8,20),(24,24),(46,20),(56,24),(52,40),(56,60),(62,70),(48,70),(10,76),(-28,72),(-50,76),(-56,68),(-50,54)],True,7)
    cuscino=f'<path d="{path([(a+4,b+8) for a,b in CU])}" fill="#0c0820" opacity=".6" filter="url(#b1)"/>'+nero(CU,8)+clip(CU,volume(CU,('#f4ecd8','#a894b0','#3a2c54'),(0,44),(62,34),50,7,.50)+sf(2,42,26,11,'#5a4678',.55,1)+riga([(-24,38),(-6,48),(20,46),(32,36)],5,.4,.5,'#fff8e6',0,5)+riga([(-46,36),(-34,42),(-26,40)],4,.1,.7,'#fff8e6',0,3)+riga([(50,28),(40,34),(34,34)],4,.1,.7,'#fff8e6',0,3)+riga([(-48,70),(-36,62),(-26,62)],4,.1,.7,'#fff8e6',0,3)+riga([(54,66),(42,60),(34,60)],4,.1,.7,'#fff8e6',0,3)+hatch([(50,44),(52,62),(20,74)],[(38,46),(38,58),(14,64)],10,3,.05,lo=.4,hi=1))
    bordo_l=brush(el(600,335,50,11,8,172),6,.1,.1);dalla_bocca=lambda s:clip(FVV,s)
    # ═══ CERALACCA: qualcuno l'aveva chiusa bene ═══
    CL=('#e0685a','#8a2230','#2a0a1c')
    def colata(P,W,seme):return corda(P,W,CL,1,1,1)
    if FASE==0:
        # l'impronta: la mano non c'e' piu', ma nel vetro pulito c'e' un occhio
        M=lambda P,g=-7,x=604,y=766,k=1.24:[(x+k*(a*math.cos(math.radians(g))-b*math.sin(math.radians(g))),y+k*(a*math.sin(math.radians(g))+b*math.cos(math.radians(g)))) for a,b in P]
        ov=lambda a,b,ra,rb,g=0,s=0:[(a+math.cos(t)*ra*(1+.025*math.sin(3*t+s))*math.cos(math.radians(g))-math.sin(t)*rb*(1+.02*math.sin(2*t+s))*math.sin(math.radians(g)),b+math.cos(t)*ra*(1+.025*math.sin(3*t+s))*math.sin(math.radians(g))+math.sin(t)*rb*(1+.02*math.sin(2*t+s))*math.cos(math.radians(g))) for t in [i/40*6.283 for i in range(40)]]
        palmo=cr([(-60,-40),(-50,-62),(-24,-72),(4,-70),(30,-74),(56,-60),(66,-30),(66,8),(60,46),(40,70),(14,64),(-4,70),(-30,74),(-54,54),(-68,16)],True,7);DT=[(-52,-86,-15,1.),(-17,-97,-4,1.12),(20,-96,5,1.06),(55,-80,17,.86)]
        pads=[palmo]
        for i,(a,b,g,k) in enumerate(DT):
            ux,uy=math.sin(math.radians(g)),-math.cos(math.radians(g))
            for d,ra,rb in((-2,17.5,20),(33,17,21),(72,18,25)):pads.append(ov(a+ux*d*k,b+uy*d*k,ra,rb*k,g,i+d))
        for a,b,ra,rb,g in((-86,4,19,25,-40),(-113,-32,19,28,-36)):pads.append(ov(a,b,ra,rb,g,a))
        PR=[M(p) for p in pads];GO=[([(566,846),(564,866),(566,882)],8),([(640,846),(643,862),(641,872)],7),([(676,806),(679,830),(677,852)],6),([(486,776),(484,806),(486,836)],7)]
        cola=''.join(brush(P,w*2,.05,.05,'#000') for P,w in GO)
        ex,ey=q(152,-40);k_=.86;capo=f'<g transform="translate({606-ex*k_:.1f} {764-ey*k_:.1f}) scale({k_})">{CAPO}</g>'+sf(604,676,96,34,'#0c1420',.75,2)+sf(604,856,80,34,'#0c1420',.7,2);capo=f'<path d="{path(VE)}" fill="#0a1826" opacity=".62"/>'+sf(560,610,120,70,'#1c4440',.55,2)+sf(480,750,70,60,'#1c4440',.45,2)+sf(650,560,60,60,'#1c4440',.35,2)+clip(M(palmo),capo)
        orli=''.join(f'<path d="{path(p)}" fill="none" stroke="#f2f4e2" stroke-width="15" opacity=".75" filter="url(#b0)"/>' for p in PR)
        corpo0=corpo_(capo,velo(fumo+orli,''.join(foro(p) for p in PR)+cola))
        segni=''
        for p in PR:   # il bordo bagnato dell'impronta: china in basso a destra, luce dall'altra parte
            n=len(p);cx_=sum(a for a,_ in p)/n;cy_=sum(b for _,b in p)/n;a0=sorted(p,key=lambda v:math.atan2(v[1]-cy_,v[0]-cx_));f_=[v for v in a0 if -.6<math.atan2(v[1]-cy_,v[0]-cx_)<2.1];g_=[v for v in a0 if math.atan2(v[1]-cy_,v[0]-cx_)<-1.5];segni+=brush(f_,6.5,.3,.4)+(brush(g_,3.6,.3,.4,INK,.8) if len(g_)>3 else '')
        for P,w in GO:x,y=P[-1];segni+=brush([(a+w*.9,b) for a,b in P],3.4,.4,.2,INK,.8)+f'<ellipse cx="{x}" cy="{y+5}" rx="{w}" ry="{w*1.3}" fill="#dff4e6" stroke="{INK}" stroke-width="3.4"/><circle cx="{x-w*.3}" cy="{y+1}" r="{w*.32}" fill="#fff"/>'
        CE_=cr([(544,352),(538,336),(544,318),(562,304),(584,296),(604,293),(628,297),(648,306),(660,322),(662,340),(656,356),(640,362),(622,358),(600,364),(578,358),(560,362)],True,8)
        cera=colata([(552,346),(549,378),(552,412),(550,436)],(22,17,15,21),1)+colata([(590,352),(592,376),(590,392)],(24,18,20),2)+colata([(634,350),(637,388),(634,424),(637,466),(635,482)],(24,17,14,15,22),3)+colata([(656,340),(660,362),(658,376)],(18,14,17),4)+nero(CE_,13)+clip(CE_,volume(CE_,CL,(596,328),(70,42),60,8,.46,.55)+hatch([(658,330),(650,354),(618,358)],[(640,326),(634,344),(608,350)],14,5,.05,lo=.4,hi=1)+riga([(562,322),(590,314),(622,318)],5,.3,.5,CL[0],0,-5)+brush([(560,318),(582,306),(604,303)],6,.3,.5,'#ffd8c8',.9))
        for a,b,w in((552,346,17),(590,352,19),(634,350,19)):cera+=corda([(a,b-14),(a,b),(a,b+15)],(w*.8,w*1.2,w),CL,0,0,1)
        sp0=brush([(560,398),(548,350),(556,312),(584,286),(600,280)],10,.02,.02,mn=.9)+brush([(560,398),(548,350),(556,312),(584,286),(600,280)],5,.02,.02,PG[0],mn=.9)
        S=orlo_d+corpo0+clip(VE,segni)+labbro+spago+tappo(602,282,3,.98)+cera+sp0+brush([(584,284),(601,290),(619,284)],10,.02,.02,mn=.9)+brush([(584,284),(601,290),(619,284)],5,.02,.02,PG[0],mn=.9)+intera+sveglia(CX,CY,3,**lancetta(7.9,54))
    if FASE==1:
        naso=cr(qq([(-24,-74),(0,-82),(26,-74),(60,-44),(104,-14),(132,26),(120,64),(72,82),(0,86),(-72,82),(-122,62),(-132,24),(-100,-14),(-56,-44)]),True,8)
        fiato=''.join(sf(*q(m*74,132),66,40,'#f8faec',.95,1)+sf(*q(m*96,170),50,26,'#f8faec',.8,1)+''.join(brush(qq([(m*(x+math.cos(math.radians(g+i*13))*r),y+math.sin(math.radians(g+i*13))*r*.8) for i in range(8)]),w,.4,.7,INK,.85) for x,y,r,g,w in((92,132,42,-20,6),(62,150,30,30,5),(120,162,26,-10,5))) for m in(-1,1))
        fiato+=''.join(brush([(x,y-26),(x+1,y-10),(x,y)],6,.3,.05,'#f0fff4',.7)+f'<ellipse cx="{x:.0f}" cy="{y:.0f}" rx="6" ry="8" fill="#dff4e6" stroke="{INK}" stroke-width="3"/>' for x,y in(q(-70,180),q(-150,150),q(64,176),q(150,140),q(-262,120)))
        ombre=''.join(sf(*q(a,b),c,d,'#3a2a50',o,2) for a,b,c,d,o in((-160,-52,96,40,.42),(158,-60,92,38,.42),(-20,150,120,36,.20),(0,-60,60,60,.16)))   # il resto della faccia si indovina soltanto
        S=orlo_d+corpo_(CAPO,velo(fumo,foro(naso,'b1')+foro([q(-236+a*.8,62+b*.8) for a,b in el(0,0,84,98,0,360,24)],'b2',.30)+foro([q(a*.8,-186+b) for a,b in el(0,0,84,22,0,360,24)],'b2',.28))+ombre+fiato)+labbro+spago+intera+gambi_f
        S+=dalla_bocca(foglia([(594,392),(584,344),(562,306),(526,294),(484,306),(448,334),(420,372)],54,7)+foglia([(622,392),(632,342),(654,308),(690,298),(726,312),(756,338),(778,370)],48,9))+bordo_l
        S+=''.join(colata(P,w,1) for P,w in(([(546,342),(543,362),(545,384)],(17,15,19)),([(652,344),(657,368),(655,398),(657,410)],(18,14,13,18))))   # la ceralacca spezzata
        S+=tap+sveglia(CX,CY,3,**lancetta(8.7,42))
    if FASE==2:
        # contro il vetro si vede solo quello che tocca: mezza faccia, e cinque polpastrelli dall'altra parte
        libero=cr([(226,560),(330,470),(470,440),(566,430),(612,470),(604,540),(640,596),(710,640),(734,706),(724,760),(720,830),(690,900),(640,980),(300,980),(200,800)],True,8)
        dita=''.join(foro(el(x,y+4,a*2.0,b*1.9,0,360,20),'b0',.97) for x,y,a,b in MZ[:5]);palmo_=''.join(foro(el(x,y,a*1.2,b*1.2,0,360,20),'b1',.62) for x,y,a,b in MZ[5:])
        orlo_n='';pieni=''
        for x,y,r,g0,g1 in((648,500,52,150,262),(690,560,56,150,232),(748,622,58,150,240),(778,700,56,130,236),(768,790,58,120,232),(728,872,54,128,250),(690,948,56,150,250)):orlo_n+=brush(el(x,y,r,r*.9,g0,g1,16),6.5,.35,.6)+brush([(a+5,b+4) for a,b in el(x,y,r,r*.9,g0+6,g1-6,16)],4,.4,.6,'#f8faea',.85);pieni+=foro(el(x,y,r,r*.9,0,360,30),'b0',1,'#fff')
        B2=HL[3:12]+HR[3:12][::-1]
        cx0=(684,676,682,680);cx1=(790,798,794,784);hl,hr=[],[]
        for i in range(4):
            r=i+1.1;f=lambda x,k:float(su(x)+(gi(x)-su(x))/NR*(r+k));a,b=cx0[i],cx1[i];hl+=[(a+3,f(a,.12)),(a+10,f(a,.5)),(a+3,f(a,.88))];hr+=[(b-3,f(b,.12)),(b-10,f(b,.5)),(b-3,f(b,.88))]
        B2=hl+hr[::-1];mo=''
        for i in range(4):
            for (x,y),m in((hl[i*3+1],1),(hr[i*3+1],-1)):
                for k in range(3):l=R.uniform(6,13);d=R.uniform(-9,9);mo+=brush([(x-m*8,y+(k-1)*4),(x+m*l*.5,y+(k-1)*4+d*.3),(x+m*l,y+(k-1)*4+d)],6,.02,.5)+brush([(x-m*8,y+(k-1)*4),(x+m*l*.5,y+(k-1)*4+d*.3),(x+m*l*.8,y+(k-1)*4+d*.8)],2.8,.02,.6,PG[0])
        ces2=man_s+man_d+piede_d+nero(CES,14)+clip(B2,f'<path d="{path(B2)}" fill="#0b141c"/>'+piede)+f'<path d="{path(B2+[B2[0]])}" fill="none" stroke="{INK}" stroke-width="10" stroke-linejoin="round"/>'+clip_e(CES,B2,PAGL+righe)+mo+piede_c+f'<path d="{path([(x,float(su(x))+24) for x in range(222,980,14)],False)}" fill="none" stroke="#1a0e18" stroke-width="18" opacity=".5" filter="url(#b0)"/>'+orlo_c
        e=CAL['S'][0];r=74;b2=bolla(*e(56+r/.82,0),r,cuscino)
        V2=[(616,392),(624,346),(650,312),(690,312),(738,344),(812,392),(896,426),(966,482),(1012,560),(1040,640),(1062,712),(1064,764),(1036,790),(1004,776),(1002,744),(1024,736)];W2=[25,25,25,25,24,23,22,21,20,19,18,17,15,12,9,5]
        suona=''.join(brush([(CX+math.cos(math.radians(g))*k,CY-66+math.sin(math.radians(g))*k) for g in(c-13,c,c+13)],w,.35,.35)+brush([(CX+math.cos(math.radians(g))*k,CY-66+math.sin(math.radians(g))*k) for g in(c-11,c,c+11)],w*.5,.35,.35,'#ffe2a0') for c in(-122,-58) for k,w in((56,11),(74,11)))
        S=orlo_d+corpo_(CAPO,velo(fumo,foro(libero,'b2')+foro(libero,'b1',.6)+pieni+dita+palmo_)+orlo_n,mano_v)+labbro+spago+ces2+b2+gambi_f
        S+=dalla_bocca(foglia([(592,392),(580,340),(556,304),(520,308),(474,344),(430,384),(388,424),(356,470),(340,516)],64,7)+foglia([(622,392),(634,342),(662,320),(698,338),(732,370),(764,402),(792,436),(814,474)],56,9))+bordo_l+tap+dalla_bocca(corda(V2,W2,lambda t:tra(KE,('#e8c470','#8a5a34','#2a1a28'),(t-.86)*6)))+sveglia(CX,CY,-4,**lancetta(9.5,30))+suona
    if FASE==3:
        # ═══ IL PESCATORE: si e' seduto un momento, la schiena contro la cesta. Sbadiglia, il caffe' gli cade di mano ═══
        ro=lambda P,x,y,g=0,k=1,m=1:[(x+k*(m*a*math.cos(math.radians(g))-b*math.sin(math.radians(g))),y+k*(m*a*math.sin(math.radians(g))+b*math.cos(math.radians(g)))) for a,b in P]
        t=lambda P,W,pal,w=8,seme=1,tr=0,**k:tubo(P,W,pal,w,seme,tr,3.4,.03,18,**k)
        CEp=('#ecc866','#94662c','#2a1826');PAN=('#8f8aa2','#4a4460','#181426');STp=('#a8bc8c','#48604a','#121c20');BEp=('#c8604c','#6e2a2c','#200e1c');VISO=('#f0d2ae','#a87a6a','#2c1a2c');PEb=('#b0744a','#5e3222','#1f0f18')
        def stivale(x,y,g,k):
            Q=cr(ro([(-12,-34),(11,-35),(12,-9),(16,0),(28,4),(35,9),(34,16),(-12,16),(-14,2)],x,y,g,k,-1),True,6);So=cr(ro([(-15,13),(8,14),(35,13),(36,20),(11,21),(8,18),(-4,18),(-5,22),(-15,22)],x,y,g,k,-1),True,4);c=ro([(4,-6)],x,y,g,k,-1)[0]
            s=nero(Q,8)+clip(Q,volume(Q,STp,c,(27*k,30*k),40,7,.48)+riga(ro([(-11,-6),(0,-2),(10,-8)],x,y,g,k,-1),4,.3,.3,STp[0],0,3.4)+riga(ro([(-10,-14),(-1,-11),(9,-16)],x,y,g,k,-1),3.4,.3,.5,STp[0],0,3)+brush(ro([(-6,-30),(-7,-6),(-5,10)],x,y,g,k,-1),4.6,.2,.4,'#e6f2cc',.8)+brush(ro([(18,4),(28,8)],x,y,g,k,-1),4,.3,.4,'#e6f2cc',.7))
            s+=nero(So,4)+f'<path d="{path(So)}" fill="#2a2030"/>'+brush(ro([(-13,14),(8,15),(34,14)],x,y,g,k,-1),2.6,.2,.2,'#6a5a72',.9);B=cr(ro([(-14,-36),(0,-40),(13,-37),(13,-29),(0,-32),(-14,-28)],x,y,g,k,-1),True,5);return s+nero(B,5)+f'<path d="{path(B)}" fill="{STp[1]}"/>'+brush(ro([(-10,-34),(0,-37)],x,y,g,k,-1),3,.2,.4,STp[0])
        om=f'<ellipse cx="170" cy="1112" rx="150" ry="16" fill="#120a18" opacity=".0"/>'
        om+=t([(232,1086),(186,1034),(158,1016),(144,1040),(138,1078)],(46,42,38,34,30),PAN,8,3,8)+stivale(134,1088,-4,1.12)
        om+=t([(222,1084),(172,1088),(120,1092)],(44,42,34),PAN,8,2,10)+brush([(192,1076),(180,1088),(186,1102)],4,.2,.6)+brush([(204,1078),(196,1090)],3.6,.2,.6)+stivale(98,1090,86,1.16)
        BU=cr([(290,1096),(300,1050),(290,1008),(268,980),(238,968),(210,976),(194,1002),(188,1040),(190,1076),(204,1102),(248,1108)],True,8)
        om+=nero(BU,9)+clip(BU,volume(BU,CEp,(236,1034),(60,76),56,9,.47)+hatch([(292,1010),(296,1056),(284,1100)],[(272,1014),(274,1056),(262,1096)],14,5,.05,lo=.4,hi=1)+riga([(214,984),(206,1030),(212,1086)],4.4,.3,.3,CEp[0],-4,0)+riga([(246,1086),(262,1070),(284,1072)],4.4,.3,.5,CEp[0])+riga([(222,1064),(236,1056),(252,1060)],4,.3,.5,CEp[0])+''.join(f'<circle cx="{x}" cy="{y}" r="4.6" fill="{INK}"/><circle cx="{x-1}" cy="{y-1.4}" r="2.4" fill="#e8c884"/>' for x,y in((219,1008),(215,1034),(217,1060))))
        CO=cr([(206,988),(214,966),(240,956),(268,966),(282,986),(262,994),(238,990),(218,998)],True,7);om+=nero(CO,8)+clip(CO,volume(CO,CEp,(240,976),(42,22),40,6,.5)+riga([(222,982),(240,974),(262,978)],4,.3,.5,CEp[0]))
        # testa: cade all'indietro, un colore solo dal naso alla fronte
        h=lambda P:ro(P,222,928,13,1.06)
        ORE=cr(h([(24,-10),(32,-14),(37,-6),(34,6),(27,10),(22,4)]),True,6);TS=cr(h([(-25,-8),(-25,-24),(-6,-34),(16,-32),(29,-18),(30,2),(24,20),(8,28),(-12,26),(-22,14),(-24,4)]),True,7)
        om+=nero(ORE,7)+clip(ORE,volume(ORE,VISO,h([(30,-3)])[0],(9,13),24,5,.5)+brush(h([(30,-9),(33,-3),(29,3)]),3,.2,.4))+nero(TS,8)+clip(TS,volume(TS,VISO,h([(0,-4)])[0],(31,36),48,8,.48)+sf(*h([(4,8)])[0],13,9,'#a04a48',.45,0)+sf(*h([(-2,-6)])[0],20,7,'#5a3450',.45,0))
        # occhi: le palpebre pesano
        for (a,w_,sq) in((1,11,1),):
            E_=cr(h([(a-w_,-6),(a-w_*.3,-9.5),(a+w_*.6,-9),(a+w_,-6),(a+w_*.4,-1.6),(a-w_*.5,-1.8)]),True,6);x,y=h([(a-w_*.18,-4)])[0]
            om+=nero(E_,3.4)+clip(E_,f'<path d="{path(E_)}" fill="#f2e6d2"/><circle cx="{x:.1f}" cy="{y:.1f}" r="{4.4*sq}" fill="#3a2a30"/><circle cx="{x-1.4:.1f}" cy="{y-1.4:.1f}" r="1.3" fill="#fff"/>')
            LP=cr(h([(a-w_-1,-6),(a-w_*.5,-13.5),(a+w_*.5,-13.5),(a+w_+1,-6.4),(a+w_*.4,-5),(a-w_*.4,-4.8)]),True,6);om+=nero(LP,2.4)+clip(LP,volume(LP,VISO,h([(a,-11)])[0],(w_*1.2,8),20,4,.56))+brush(h([(a-w_-1,-6),(a-w_*.4,-4.8),(a+w_*.4,-5),(a+w_+1,-6.4)]),4,.15,.15)+brush(h([(a-w_*.9,1),(a,4),(a+w_*.8,1.4)]),2.6,.3,.5)
        om+=brush(h([(-10,-17),(0,-21),(14,-17)]),6,.2,.5,'#5e3222')
        BA=cr(h([(-24,12),(-30,24),(-29,46),(-18,66),(-4,74),(12,64),(24,46),(31,22),(30,2),(24,2),(20,14),(8,15),(-6,11),(-16,10)]),True,7)
        om+=nero(BA,8)+clip(BA,volume(BA,PEb,h([(-2,36)])[0],(34,42),50,9,.46)+''.join(brush(h([(x,14+abs(x)*.1),(x*1.02-2,38),(x*.6-4,72)]),3,.2,.7) for x in range(-26,30,6))+''.join(brush(h([(x+2,16+abs(x)*.1),(x*1.02,38),(x*.6-3,68)]),2.2,.2,.7,PEb[0]) for x in range(-26,28,6)))
        BC=cr(h([(-18,30),(-15,21),(-6,17),(4,20),(9,31),(7,44),(-3,50),(-13,45)]),True,6);x,y=h([(-4,44)])[0]
        om+=nero(BC,7)+f'<path d="{path(BC)}" fill="#1c0812"/>'+clip(BC,sf(x,y,10,8,'#c0606a',.95,0)+brush(h([(-13,22),(-5,20),(4,23)]),6,.05,.05,'#efe2bc'))+brush(h([(-17,24),(-6,15),(6,20)]),3,.3,.3,'#e8b494',.9)
        NA=cr(h([(-13,-10),(-17,-6),(-26,5),(-32,13),(-29,20),(-20,20),(-12,17),(-6,12),(-8,2),(-8,-8)]),True,6);om+=nero(NA[5:-8],6) if 0 else ''
        om+=clip(NA,volume(NA,VISO,h([(-19,8)])[0],(15,17),30,6,.52)+sf(*h([(-24,15)])[0],9,7,'#b04c48',.55,0))+brush(h([(-14,-9),(-18,-5),(-27,5),(-33,13),(-29,21),(-20,21)]),6.4,.25,.2)+brush(h([(-20,21),(-14,18),(-9,13),(-9,7)]),4.6,.2,.5)+brush(h([(-26,17),(-22,16)]),3.4,.2,.3)
        CP=cr(h([(-29,-19),(-25,-42),(-8,-57),(12,-56),(29,-42),(34,-18),(16,-24),(-10,-26)]),True,7);RI=cr(h([(-33,-17),(-12,-27),(14,-26),(38,-14),(37,-3),(15,-14),(-10,-16),(-31,-7)]),True,6)
        om+=nero(CP,9)+clip(CP,volume(CP,BEp,h([(0,-36)])[0],(33,28),48,8,.47)+''.join(brush(h([(x,-24),(x*.74,-44),(x*.3,-57)]),3.2,.2,.5) for x in(-22,-13,-4,5,14,23)))+nero(RI,7)+clip(RI,volume(RI,BEp,h([(2,-16)])[0],(37,13),40,5,.54)+hatch(h([(-32,-8),(0,-16),(36,-5)]),h([(-32,-16),(0,-27),(36,-14)]),17,3,0,lo=.7,hi=1))
        # il braccio, la tazza di latta che si rovescia
        TZ=cr(ro([(-15,-17),(15,-17),(14,15),(-14,15)],150,1040,-64,1.3),True,3);BO_=ro(el(0,-17,15,5,0,360,20),150,1040,-64,1.3)
        mug=brush(ro(el(17,-1,10,10,-90,90,12),150,1040,-64,1.3),10,.02,.02,mn=.9)+brush(ro(el(17,-1,10,10,-90,90,12),150,1040,-64,1.3),4.5,.02,.02,'#a9b0bc',mn=.9)+nero(TZ,8)+clip(TZ,volume(TZ,('#f6f4ea','#a8b0b8','#34344c'),(150,1038),(28,28),34,6,.48)+brush(ro([(-15,-11),(0,-7),(15,-11)],150,1040,-64,1.3),5,.05,.05,'#3a5a8a'))+nero(BO_,5)+f'<path d="{path(BO_)}" fill="#2a1410"/>'
        caffe=nero(cr([(136,1042),(127,1033),(117,1037),(111,1050),(109,1064),(106,1074),(93,1078),(88,1084),(98,1088),(116,1086),(122,1080),(116,1072),(117,1060),(122,1050),(131,1050)],True,6),5)+f'<path d="{path(cr([(136,1042),(127,1033),(117,1037),(111,1050),(109,1064),(106,1074),(93,1078),(88,1084),(98,1088),(116,1086),(122,1080),(116,1072),(117,1060),(122,1050),(131,1050)],True,6))}" fill="#4a2618"/>'+brush([(124,1038),(116,1046),(113,1062)],2.6,.2,.6,'#b87a4c')
        MA=cr([(208,1044),(194,1036),(178,1036),(166,1044),(164,1056),(174,1066),(192,1068),(210,1060)],True,6)
        om+=mug+caffe+t([(262,1000),(268,1044),(238,1062),(204,1053)],(42,42,38,30),CEp,8,5,10)+riga([(276,1034),(262,1044),(250,1040)],4.4,.3,.5,CEp[0])+nero(MA,7)+clip(MA,volume(MA,VISO,(184,1050),(22,16),30,5,.52)+''.join(brush([(166+i*2,1046+i*7),(180+i,1044+i*7)],3,.2,.4) for i in(0,1,2)))
        e=CAL['S'][0];r=84;bs=bolla(*e(56+r/1.02,0),r,cuscino);bz=[bolla(*CAL[k][0](56+r/{'C':.9,'D':1.}[k],0),r,cuscino) for k,r in(('D',96),('C',82))]
        FU3=[(0,0),(1200,0),(1200,460),(680,460),(664,340)]+el(600,335,52,11,0,180)+[(536,340),(520,452),(420,470),(300,560),(236,650),(236,800),(0,800)]
        gf=clip(FU3,''.join(nero(T.giro(),13) for T in TG.values())+''.join(nero(Q,12) for _,Q in CAL.values())+''.join(clip(T.giro(),FIORE) for T in TG.values())+''.join(clip(Q,FIORE) for _,Q in CAL.values())+pie+sf(600,332,54,12,'#10201c',.7,0))+brush(el(600,335,50,11,8,172),5,.1,.1)
        V3=[(616,392),(624,346),(650,312),(690,310),(738,342),(812,390),(906,424),(994,478),(1056,560),(1096,656),(1118,748),(1120,826),(1106,884),(1091,916)];W3=[28,28,28,28,27,26,25,24,23,22,21,20,20,21]
        svg=sveglia(CX,CY,3,**lancetta(10.05,3))
        # l'ultima nebbia, in basso
        resto=sf(330,860,120,50,'#dfe4d6',.0,2)
        S=orlo_d+corpo_(CAPO,nebbia,mano_v)+labbro+spago+cesta+bs+''.join(bz)+gf+foglie+bordo_l+tap+svg+dalla_bocca(corda(V3,W3,KE))+om
