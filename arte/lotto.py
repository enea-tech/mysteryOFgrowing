import sys
from PIL import Image
from finitura import finitura
n=sys.argv[1];k={}
if n.startswith(('garage_base','muro_base')):k=dict(onda=3.2,vol=.5,ao=.55,linea=.7,seme=11)
elif n.startswith(('pianta','fiore')):k=dict(onda=2.5,vol=.6,ao=.42,giri=60,linea=.75)
elif n.startswith('brodo') or n in('seme','spora','goccia','vaso','foglia-secca'):k=dict(onda=6,vol=.8,ao=.4,giri=200)
if n.startswith('fungo'):k=dict(onda=3,vol=.6,ao=.5,giri=26,linea=.7,morbido=.13)
if n.startswith('elettrico'):k=dict(onda=3,vol=.6,ao=.5,giri=26,linea=.7,morbido=.13)
if n.startswith(('golosa','regina','ninfea','canna','alga','bollicina','palombaro','loto')):k=dict(onda=3,vol=.6,ao=.5,giri=30,linea=.7,morbido=.13)
if n.startswith(('micelio','sgrinfio','mano','zerbino','tarantola','cu-')):k=dict(onda=1.2 if n.startswith(('tarantola','cu-')) else 3,vol=.5,ao=.5,giri=30,linea=.7,morbido=.13)
if n.startswith('lumacosmo'):k=dict(onda=1.2,vol=.38,ao=.42,giri=30,linea=.7,morbido=.13)
if n.startswith('resina'):k=dict(onda=0,vol=.34,ao=.42,giri=24,linea=.8,morbido=.10)
if n.startswith(('remo','ottavio','zanzara','ilpalombaro')):k=dict(onda=0,vol=.34,ao=.42,giri=24,linea=.8,morbido=.10)
if n.startswith('po-'):k=dict(onda=1.2,vol=.3,ao=.35,giri=20,linea=.7,morbido=.13)
if n.startswith('re-'):k=dict(onda=0,vol=.3,ao=.35,giri=20,linea=.8,morbido=.10)
if n.startswith(('palude_base','molo','palafitta_base')):k=dict(onda=2.4,vol=.5,ao=.5,giri=26,linea=.62,morbido=.12,seme=7)
if n.startswith(('cassa','valvola','pentolino','cristallo','seme-','goccia-','sanguisuga','posto-','bustina','pianta-dente','fiore-dente','dente-oro','pianta-capel','fiore-capel','doppie-punte','pianta-orecchio','fiore-orecchio','stella-','sole-marito','luna-velata','pelle-luna','palpebra')):k=dict(onda=.8,vol=.36,ao=.42,giri=24,linea=.8,morbido=.10)
if n=='mensola':k=dict(onda=3,vol=.55,ao=.5,linea=.75)
if n.startswith('bulbo'):k=dict(onda=3,vol=.62,ao=.5,giri=26,linea=.7,morbido=.12)
if n.startswith('muffetta'):k=dict(onda=2.5,vol=.66,ao=.5,giri=40,linea=.7,morbido=.3)
r=Image.open(f'strati/{n}.png').convert('RGBA') if n in('po-scia','po-lunga','po-traccia','po-ok','po-no') or n.startswith('re-') and n not in('re-mestolo','re-registro','re-laurea') else finitura(Image.open(f'strati/{n}.png'),**k)   # cielo, inchiostro e vetro restano come sono
if n.startswith(('resina','remo','ottavio','zanzara','ilpalombaro','cassa','valvola','pentolino','cristallo','seme-','goccia-','sanguisuga','posto-','bustina','pianta-dente','fiore-dente','dente-oro','pianta-capel','fiore-capel','doppie-punte','pianta-orecchio','fiore-orecchio','stella-','sole-marito','luna-velata','pelle-luna','palpebra')):   # la luce e' gia' una sola: la finitura entra a meta', cosi' ciocche, filo ritorto e insetto restano nitidi
    import numpy as np;o=np.asarray(Image.open(f'strati/{n}.png').convert('RGBA'),np.float32);q=np.asarray(r,np.float32).copy();q[...,:3]=q[...,:3]*.36+o[...,:3]*.64;r=Image.fromarray(q.round().astype('uint8'),'RGBA')
if n.startswith('lumacosmo'):
    import numpy as np;from finitura import sfoca,lum,S;from lumacosmo import maschera   # gia' scolpito: la finitura unisce, poi torna la grana fine; il cielo resta intatto
    o=np.asarray(Image.open(f'strati/{n}.png').convert('RGBA'),np.float32)/255;q=np.asarray(r,np.float32)/255;L=lum(o[...,:3]);d=np.clip(L-sfoca(L,4),-.10,.10)*(1-S(.02,.25,sfoca((L<.16)*1.,2)))*(o[...,3]>.99);q[...,:3]=np.clip(q[...,:3]*(1+.85*d[...,None]/np.maximum(lum(q[...,:3]),.25)[...,None]),0,1);r=Image.fromarray((q*255).round().astype('uint8'),'RGBA')
    r=Image.composite(Image.open(f'strati/{n}.png').convert('RGBA'),r,Image.fromarray((maschera()*255).astype('uint8')))
if n.startswith('canna'):   # l'esca fa luce davvero: verde sul fianco del viso, sulle foglie e sull'orlo; la china resta nera
    import numpy as np;from finitura import lum,S
    q=np.asarray(r,np.float32)/255;H_,W_=q.shape[:2];Y,X=np.mgrid[0:H_,0:W_].astype(np.float32)*1200/H_;X=(X-26)/.955;Y=(Y-22)/.955;G=lambda x,y,a,b:np.exp(-((X-x)/a)**2-((Y-y)/b)**2);L_=lum(q[...,:3]);su=(.06+.94*S(.10,.34,L_))[...,None]
    c=q[...,:3]*(1-.20*(1-np.clip(G(950,350,330,330)*1.5+G(600,960,130,60)+G(600,560,170,110)*.6,0,1)))[...,None]
    if n!='canna':   # fasi giovani: la stessa luce, dov'e' l'esca in quel momento
        f=int(n[-1]);T,V=(.30,1.,.66),(.22,1.,.62)
        LL=(((T,.34*G(720,664,150,44)+.30*G(650,560,60,90)+.34*G(606,690,70,24)+.18*G(880,540,60,70)+.16*G(779,850,50,50)),),((T,.34*G(730,590,130,50)+.26*G(744,386,90,90)+.30*G(600,608,70,24)+.20*G(934,470,60,60)+.20*G(800,720,60,60)),(V,.36*G(600,774,210,30)+.26*G(604,930,150,24))),((T,.36*G(790,520,120,70)+.28*G(800,300,90,110)+.32*G(782,680,60,90)+.24*G(930,680,80,60)+.22*G(960,410,60,80)),(V,.36*G(600,924,170,30)+.22*G(400,716,60,26))),((T,.40*G(800,570,90,180)+.26*G(780,470,80,80)+.30*G(870,260,70,110)+.26*G(950,664,90,60)+.30*G(840,720,60,40)),(V,.22*G(520,930,60,30)+.22*G(380,712,60,26))))[f]
        c=q[...,:3]*(1-.17*(1-np.clip(G(860,(560,520,400,360)[f],330,300)*1.5+G(600,(690,740,680,600)[f],220,110),0,1)))[...,None]
    else:LL=((( .30,1.,.66),.40*G(822,560,95,190)+.30*G(790,452,90,80)+.34*G(905,190,70,110)+.26*G(960,650,90,60)+.30*G(840,720,60,40)),((.55,1.,.66),.30*G(944,336,26,70)),((.22,1.,.62),.34*G(600,955,110,46)+.22*G(380,712,60,26)+.16*G(1070,360,70,90)))
    for col,k in LL:c=1-(1-c)*(1-np.array(col,np.float32)*k[...,None]*su)
    q=q.copy();q[...,:3]=np.clip(c,0,1);r=Image.fromarray((q*255).round().astype('uint8'),'RGBA')
if n.startswith('alga'):   # la voce fa luce: dalla gola sulle labbra, sul doccino, sulle dita
    import numpy as np;from finitura import lum,S
    q=np.asarray(r,np.float32)/255;H_,W_=q.shape[:2];Y,X=np.mgrid[0:H_,0:W_].astype(np.float32)*1200/H_;X=(X-52)/.94;Y=(Y-52)/.94;G=lambda x,y,a,b:np.exp(-((X-x)/a)**2-((Y-y)/b)**2);su=(.05+.95*S(.10,.34,lum(q[...,:3])))[...,None]
    c=q[...,:3]*(1-.18*(1-np.clip(G(515,560,300,300)*1.4+G(600,860,420,60)*.5,0,1)))[...,None]
    LL=(((1.,.88,.30),.42*G(515,628,60,64)+.22*G(515,560,130,190)+.34*G(690,560,46,60)+.26*G(745,640,50,80)+.16*G(515,770,170,40)),((.35,.95,.70),.22*G(250,800,130,30)+.24*G(840,806,120,26)))
    if n!='alga':   # fasi giovani: la voce e' ancora sott'acqua, o dentro la bolla
        f=int(n[-1]);V,A_=(1.,.88,.30),(.35,.95,.70);acq=((A_,.22*G(250,800,130,30)+.24*G(840,806,120,26)),)
        c=q[...,:3]*(1-.17*(1-np.clip(G((560,515,515,515)[f],(780,700,700,560)[f],330,280)*1.4+G(600,870,420,70)*.5,0,1)))[...,None]
        LL=(((V,.34*G(560,776,56,40)+.24*G(560,830,150,26)),),((V,.20*G(515,814,220,16)+.05*G(515,740,90,60)),),((V,.42*G(515,818,230,14)+.12*G(515,780,120,40)),),((V,.40*G(515,684,40,34)+.24*G(500,690,130,90)+.16*G(700,610,50,60)+.16*G(515,820,150,24)),))[f]+acq
    for col,k in LL:c=1-(1-c)*(1-np.array(col,np.float32)*k[...,None]*su)
    q=q.copy();q[...,:3]=np.clip(c,0,1);r=Image.fromarray((q*255).round().astype('uint8'),'RGBA')
if n.startswith('bollicina'):   # le bolle fanno luce di sogno: rosa e viola sui petali, sulle foglie, sul collo; il vetro rimanda la luna verde
    import numpy as np;from finitura import lum,S
    q=np.asarray(r,np.float32)/255;H_,W_=q.shape[:2];Y,X=np.mgrid[0:H_,0:W_].astype(np.float32)*1200/H_;X=(X-26)/.95;Y=(Y-40)/.95;G=lambda x,y,a,b:np.exp(-((X-x)/a)**2-((Y-y)/b)**2);su=(.05+.95*S(.10,.34,lum(q[...,:3])))[...,None]
    c=q[...,:3]*(1-.20*(1-np.clip(G(540,700,360,260)*1.4+G(600,240,460,170)*.8,0,1)))[...,None]
    LL=(((.96,.56,1.),.30*G(320,300,70,70)+.30*G(540,215,60,50)+.30*G(800,245,70,60)+.20*G(600,330,110,40)+.16*G(420,420,120,70)+.12*G(218,430,110,30)+.20*G(700,640,60,26)),((.40,1.,.70),.20*G(280,640,60,140)+.14*G(960,760,40,140)+.12*G(760,960,120,60)),((1.,.86,.50),.14*G(420,960,240,70)))
    if n=='bollicina-3':LL+=(((.92,.60,1.),.12*G(150,880,90,50)),((1.,.84,.58),.18*G(215,1000,90,110)))   # la bolla scende sul pescatore
    if n in('bollicina-0','bollicina-1'):LL=LL[1:]+(((.80,.66,1.),.12*G(606,764,120,110)),)
    for col,k in LL:c=1-(1-c)*(1-np.array(col,np.float32)*k[...,None]*su)
    q=q.copy();q[...,:3]=np.clip(c,0,1);r=Image.fromarray((q*255).round().astype('uint8'),'RGBA')
if n.startswith('palombaro'):   # luna calda sul rame, luce d'acqua marcia dagli oblo', ombra viola a destra
    import numpy as np;from finitura import lum,S
    q=np.asarray(r,np.float32)/255;H_,W_=q.shape[:2];Y,X=np.mgrid[0:H_,0:W_].astype(np.float32)*1200/H_;X=(X-34)/.965;Y=(Y-32)/.965;G=lambda x,y,a,b:np.exp(-((X-x)/a)**2-((Y-y)/b)**2);su=(.05+.95*S(.10,.34,lum(q[...,:3])))[...,None]
    c=q[...,:3]*(1-.22*(1-np.clip(G(540,600,330,330)*1.4+G(774,130,130,150)+G(120,520,130,140)+G(930,560,150,170)*.8,0,1)))[...,None]
    LL=(((1.,.84,.52),.16*G(470,330,120,90)+.12*G(330,960,190,70)+.10*G(470,520,120,120)),((.72,1.,.36),.22*G(140,560,110,80)+.20*G(556,300,80,50)+.14*G(860,600,50,90)+.10*G(400,790,60,90)),((.72,.56,1.),.16*G(860,760,120,110)+.12*G(700,640,60,140)+.12*G(980,1040,120,70)))
    for col,k in LL:c=1-(1-c)*(1-np.array(col,np.float32)*k[...,None]*su)
    q=q.copy();q[...,:3]=np.clip(c,0,1);r=Image.fromarray((q*255).round().astype('uint8'),'RGBA')
if n.startswith('remo'):   # la fiamma in gola tiene insieme tutto: calda vicino, piu' buio lontano
    import numpy as np;from finitura import lum,S
    q=np.asarray(r,np.float32)/255;H_,W_=q.shape[:2];Y,X=np.mgrid[0:H_,0:W_].astype(np.float32)*1200/H_;G=lambda x,y,a,b:np.exp(-((X-x)/a)**2-((Y-y)/b)**2);su=(.04+.96*S(.10,.34,lum(q[...,:3])))[...,None]
    c=q[...,:3]*(1-.24*(1-np.clip(G(560,820,360,330)*1.5+G(590,420,300,240)*1.2,0,1)))[...,None];g=lum(c)[...,None];c=c*.88+g*np.array([1.08,1.,.84],np.float32)*.12
    for col,k in (((1.,.60,.22),.16*G(520,880,330,300)*(1-.6*G(520,880,150,150))+.07*G(560,560,300,200)),((.62,.50,1.),.07*G(980,980,150,260))):c=1-(1-c)*(1-np.array(col,np.float32)*k[...,None]*su)
    q=q.copy();q[...,:3]=np.clip(c,0,1);r=Image.fromarray((q*255).round().astype('uint8'),'RGBA')
if n.startswith('ottavio'):   # una luce sola, dalla coda: piu' buio dove non arriva
    import numpy as np;from finitura import lum,S
    q=np.asarray(r,np.float32)/255;H_,W_=q.shape[:2];Y,X=np.mgrid[0:H_,0:W_].astype(np.float32)*1200/H_;G=lambda x,y,a,b:np.exp(-((X-x)/a)**2-((Y-y)/b)**2);su=(.04+.96*S(.10,.34,lum(q[...,:3])))[...,None]
    o=np.asarray(Image.open(f'strati/{n}.png').convert('RGBA'),np.float32)/255;w=S(.86,1.,o[...,3])[...,None];q=q.copy();q[...,:3]=q[...,:3]*w+o[...,:3]*(1-w)   # l'alone resta com'e': la finitura lo scalinerebbe
    c=q[...,:3]*(1-.26*(1-np.clip(G(930,574,420,380)*1.6+G(520,520,250,280)*1.1,0,1)))[...,None];g=lum(c)[...,None];c=c*.90+g*np.array([1.08,1.,.84],np.float32)*.10
    for col,k in (((1.,.86,.30),.12*G(930,574,420,330)*(1-.8*G(930,574,130,170))),((.50,.42,1.),.06*G(200,900,220,330))):c=1-(1-c)*(1-np.array(col,np.float32)*k[...,None]*su)
    c=c*w+q[...,:3]*(1-w);q=q.copy();q[...,:3]=np.clip(c,0,1);r=Image.fromarray((q*255).round().astype('uint8'),'RGBA')
if n.startswith('zanzara'):   # luce di candela da sinistra, viola di palude da destra: volto, ali e velluto stanno nella stessa stanza
    import numpy as np;from finitura import lum,S
    q=np.asarray(r,np.float32)/255;H_,W_=q.shape[:2];Y,X=np.mgrid[0:H_,0:W_].astype(np.float32)*1200/H_;G=lambda x,y,a,b:np.exp(-((X-x)/a)**2-((Y-y)/b)**2);o=np.asarray(Image.open(f'strati/{n}.png').convert('RGBA'),np.float32)/255;w=S(.90,1.,o[...,3])[...,None];q=q.copy();q[...,:3]=q[...,:3]*w+o[...,:3]*(1-w);su=(.04+.96*S(.10,.34,lum(q[...,:3])))[...,None]
    c=q[...,:3]*(1-.24*(1-np.clip(G(590,500,300,360)*1.5+G(350,870,170,170),0,1)))[...,None];g=lum(c)[...,None];c=c*.90+g*np.array([1.10,1.,.82],np.float32)*.10
    for col,k in (((1.,.74,.36),.17*G(400,430,300,420)+.10*G(330,900,200,200)),((.52,.40,1.),.07*G(1000,700,200,420)),((.62,.86,.30),.05*G(600,1220,620,160))):c=1-(1-c)*(1-np.array(col,np.float32)*k[...,None]*su)
    q[...,:3]=np.clip(c,0,1);r=Image.fromarray((q*255).round().astype('uint8'),'RGBA')
if n.startswith('ilpalombaro'):   # una finestra fredda in alto a sinistra: l'acqua tiene il centro, la tela si spegne verso il basso, viola di palude da destra
    import numpy as np;from finitura import lum,S
    q=np.asarray(r,np.float32)/255;H_,W_=q.shape[:2];Y,X=np.mgrid[0:H_,0:W_].astype(np.float32)*1200/H_;G=lambda x,y,a,b:np.exp(-((X-x)/a)**2-((Y-y)/b)**2);o=np.asarray(Image.open(f'strati/{n}.png').convert('RGBA'),np.float32)/255;w=S(.90,1.,o[...,3])[...,None];q=q.copy();q[...,:3]=q[...,:3]*w+o[...,:3]*(1-w);su=(.04+.96*S(.10,.34,lum(q[...,:3])))[...,None]
    c=q[...,:3]*(1-.32*(1-np.clip(G(560,480,330,370)*1.7+G(880,700,170,190)*1.1+G(420,900,230,150)*.55,0,1)))[...,None];g=lum(c)[...,None];c=c*.94+g*np.array([1.10,1.,.84],np.float32)*.06
    b=G(600,450,250,270)[...,None];g=lum(c)[...,None];c=np.clip(g+(c-g)*(1+.34*b),0,1);c=np.clip(c+(c-.30)*.26*b*S(.05,.2,g),0,1);c=1-(1-c)*(1-np.array([.74,.95,.62],np.float32)*(.13*(G(527,478,46,26)+.8*G(673,474,46,26)))[...,None]*su)   # volto e branchie si leggono anche da lontano
    for col,k in (((.96,.94,.62),.12*G(420,330,300,330)+.07*G(300,880,240,140)),((.40,.80,.52),.055*G(600,860,420,150)),((.52,.40,1.),.09*G(1050,900,200,380))):c=1-(1-c)*(1-np.array(col,np.float32)*k[...,None]*su)
    q[...,:3]=np.clip(c,0,1);r=Image.fromarray((q*255).round().astype('uint8'),'RGBA')
if n.startswith('loto'):   # la luna dal buco, le candele a sinistra, il lume degli occhi; ombra viola a destra
    import numpy as np;from finitura import lum,S
    q=np.asarray(r,np.float32)/255;H_,W_=q.shape[:2];Y,X=np.mgrid[0:H_,0:W_].astype(np.float32)*1200/H_;X=(X-34)/.965;Y=(Y-32)/.965;G=lambda x,y,a,b:np.exp(-((X-x)/a)**2-((Y-y)/b)**2);su=(.05+.95*S(.10,.34,lum(q[...,:3])))[...,None]
    c=q[...,:3]*(1-.20*(1-np.clip(G(590,560,300,330)*1.4+G(604,300,220,170)+G(540,960,330,110)+G(300,960,120,130),0,1)))[...,None]
    fl=dict(zip(('loto-0','loto-1','loto-2','loto-3'),(.10,.35,.6,.85))).get(n,1);oc=n in('loto','loto-3')
    LL=(((.80,1.,.36),.26*fl*G(604,360,250,80)+.10*oc*G(520,560,90,70)+.10*oc*G(690,560,90,70)+.10*G(604,960,150,50)),((1.,.66,.30),.22*G(300,950,70,60)+.30*G(350,890,170,130)),((.66,.54,1.),.16*G(860,860,130,180)+.12*G(750,720,60,150)+.10*G(980,820,60,260)))
    for col,k in LL:c=1-(1-c)*(1-np.array(col,np.float32)*k[...,None]*su)
    q=q.copy();q[...,:3]=np.clip(c,0,1);r=Image.fromarray((q*255).round().astype('uint8'),'RGBA')
r.save(f'fin/{n}.png')
