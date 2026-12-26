import numpy as np
from PIL import Image,ImageChops,ImageDraw,ImageFilter
import os;S=os.environ.get('USCITA','scena/img/');o=lambda n:Image.open(f'fin/{n}.png').convert('RGBA');LZ=Image.LANCZOS
A=Image.open('fin/garage.png').convert('RGB');B=Image.open('fin/garage_neon.png').convert('RGB')
A.crop((0,0,1080,1722)).save(S+'garage.webp',quality=86,method=6);A.crop((0,1546,1080,1722)).save(S+'banco.webp',quality=88,method=6)
n=B.crop((620,290,1010,470)).convert('RGBA');m=Image.new('L',n.size,0);ImageDraw.Draw(m).rectangle((14,14,375,165),fill=255);n.putalpha(m.filter(ImageFilter.GaussianBlur(6)));n.save(S+'neon.webp',quality=90,method=6)
for p in('zorbo','nebula','kaktus','micelio','sgrinfio','tarantola','lumacosmo','resina'):
    for e in('','-chiusi','-parla','-contento','-duro')+(('-guscio',) if p=='lumacosmo' else ('-guarda',) if p=='resina' else ()):o(p+e).resize((900,900),LZ).save(S+p+e+'.webp',quality=84,method=6)
def tinta(im,h,s=1.15,v=1.05):
    a=np.asarray(im).astype(float)/255;r,g,b=a[...,0],a[...,1],a[...,2];mx=a[...,:3].max(-1);mn=a[...,:3].min(-1);d=mx-mn+1e-9
    H=np.where(mx==r,((g-b)/d)%6,np.where(mx==g,(b-r)/d+2,(r-g)/d+4))/6;S_=d/(mx+1e-9);m=np.clip((H-.64)/.03,0,1)*np.clip((.95-H)/.03,0,1)*np.clip((S_-.1)/.06,0,1)*np.clip((mx-.1)/.08,0,1)
    k=h*6;C=np.minimum(np.clip(mx*v,0,1)*np.clip(S_*s,0,1)*1.35,mx);X=C*(1-abs(k%2-1));z=mx-C;q=np.stack([C+z,X+z,z],-1);a[...,:3]=a[...,:3]*(1-m[...,None])+q*m[...,None];return Image.fromarray((np.clip(a,0,1)*255).astype('uint8'))
for n in['vaso','pianta-foglie','pianta-comune','pianta-occhio']:o(n).resize((600,600),LZ).save(S+n+'.webp',quality=86,method=6)
tinta(o('pianta-comune'),.055).resize((600,600),LZ).save(S+'pianta-brace.webp',quality=86,method=6)
def quad(im,z):
    im=im.crop(im.getbbox());w=max(im.size);q=Image.new('RGBA',(w,w),(0,0,0,0));q.alpha_composite(im,((w-im.width)//2,(w-im.height)//2));return q.resize((z,z),LZ)
f=o('fiore');quad(f,256).save(S+'fiore-viola.webp',quality=88);quad(tinta(f,.055),256).save(S+'fiore-brace.webp',quality=88)
P=[(800,30),(1240,190),(1540,560),(1550,1010),(1290,1400),(860,1560),(400,1450),(90,1090),(50,640),(280,240)];im=o('pianta-occhio').crop((400,250,800,650));bg=Image.new('RGBA',(400,400),(18,12,20,255));bg.alpha_composite(im)
m=Image.new('L',(1600,1600),0);ImageDraw.Draw(m).polygon(P,fill=255);b=Image.new('L',(1600,1600),0);ImageDraw.Draw(b).line(P+P[:2],fill=255,width=64,joint='curve');q=Image.new('RGBA',(400,400),(0,0,0,0));q.paste(bg,(0,0),m.resize((400,400),LZ));q.paste((18,12,20,255),(0,0),b.resize((400,400),LZ));q.resize((256,256),LZ).save(S+'fiore-occhio.webp',quality=88)
for n in['cristallo','seme','spora','goccia','foglia-secca','brodo-cometa','brodo-rugiada','brodo-stella','disco']:quad(o(n),192).save(S+n+'.webp',quality=90)
# ritrattini per la testata e toppa K (turno di guardia), ritagliati dai disegni interi
for n,q in(('zorbo',(310,380,890,960)),('nebula',(300,420,900,1020)),('kaktus',(250,150,950,850)),('micelio',(280,330,920,970)),('sgrinfio',(275,290,885,900)),('tarantola',(300,300,890,890)),('lumacosmo',(215,360,765,910)),('resina',(330,330,890,890))):o(n).crop(q).resize((160,160),LZ).save(S+n+'-mini.webp',quality=88)
# la mano di Sgrinfio (aperta e chiusa, stesso ritaglio), la mano svelta da baratto e lo zerbino steso
for n in('aperta','chiusa'):o('mano-'+n).crop((0,440,1110,840)).resize((777,280),LZ).save(S+'mano-'+n+'.webp',quality=86,method=6)
quad(o('mano-aperta').crop((378,430,1110,850)).rotate(38,Image.BICUBIC,expand=True),192).save(S+'mano-svelta.webp',quality=90)
o('zerbino').crop((140,510,1080,840)).resize((564,198),LZ).save(S+'zerbino.webp',quality=86,method=6)
# il cucito di Tarantola: pezza, ago, ago calato dal soffitto, rocchetto, nodo, ragnatela e legatura (stessa inquadratura del vaso)
c=lambda n,q,z,k=88:o('cu-'+n).crop(q).resize(z,LZ).save(S+n+'.webp',quality=k,method=6)
c('pezza',(42,250,1158,895),(900,520),80);c('ago',(100,552,1100,648),(312,30));c('calata',(520,0,680,1000),(96,600),86);c('nodo',(180,250,1020,950),(168,140));c('ragna',(110,0,1080,1180),(340,414),84);quad(o('cu-rocchetto'),192).save(S+'rocchetto.webp',quality=90);[o('cu-'+n).resize((600,600),LZ).save(S+n+'.webp',quality=86,method=6) for n in('legatura','legatura-dente','legatura-capel','legatura-orecchio')]
# la posta di Lumacosmo: busta, timbri, scia (da baratto, passata sul bancone, sul pavimento), buca delle lettere, specchio e calzino. Buca e calzino prendono la luce della Tana
c=lambda n,q,z,k=88:o('po-'+n).crop(q).resize(z,LZ).save(S+n+'.webp',quality=k,method=6)
c('busta',(20,364,1180,840),(900,369),86);c('ok',(108,196,1092,1004),(290,238));c('no',(92,248,1118,934),(290,194));c('lunga',(10,520,1190,700),(1000,153),86);c('traccia',(230,60,1090,1160),(344,440),86);quad(o('po-scia'),192).save(S+'scia.webp',quality=90);quad(o('po-specchio').crop((230,80,970,960)),160).save(S+'specchio.webp',quality=90)
def penombra(im,t):a=np.asarray(im).astype(float);a[...,:3]*=np.array(t);return Image.fromarray(np.clip(a,0,255).astype('uint8'),'RGBA')
penombra(o('po-buca').crop((70,310,1150,910)),(.74,.66,.84)).resize((288,160),LZ).save(S+'buca.webp',quality=88,method=6);penombra(o('po-calza').crop((350,140,990,1000)),(.86,.76,.90)).resize((160,215),LZ).save(S+'calza.webp',quality=88,method=6)
# la colata di Resina: i vetri a strati con lo stesso ritaglio (dietro, resina, davanti, troppo pieno), superficie, getto, mestolo; poi il fiore in ambra, il registro sul frigo e la laurea al muro
c=lambda n,q,z,k=88,t=(1,1,1):penombra(o('re-'+n).crop(q),t).resize(z,LZ).save(S+n+'.webp',quality=k,method=6)
for v in('becher','beuta','pallone'):
    for n in('retro','pieno','fronte','colato'):c(f'{v}-{n}',(180,190,1060,1170),(440,490),84)
c('pelo',(40,516,1160,684),(480,72));c('riccio',(385,560,815,740),(172,72));c('getto',(530,0,670,1200),(60,514),86);c('mestolo',(0,220,1130,660),(565,220),86)
c('registro',(74,390,1110,760),(300,107),88,(.80,.70,.86));c('laurea',(120,70,1090,980),(260,244),86,(.82,.74,.88))
# la cassa di Micelio: dorme e sveglia, con la luce della Tana e un filo di verde dalla porta
for n in('cassa','cassa-sveglia'):
    a=np.asarray(penombra(o(n).crop((96,6,1096,1156)),(.86,.76,.90))).astype(float);x=np.arange(a.shape[1])[None,:,None];k=.30*np.exp(-np.clip(x-14,0,None)/70)*(a[...,:3].max(-1,keepdims=True)>60);a[...,:3]=a[...,:3]+(255-a[...,:3])*k*np.array([.62,.86,.22]);Image.fromarray(np.clip(a,0,255).astype('uint8'),'RGBA').resize((340,391),LZ).save(S+n+'.webp',quality=88,method=6)
# la valvola di Kaktus: chiusa e aperta. A sinistra ha l'insegna accesa, quindi un filo d'arancio
for n in('valvola','valvola-aperta'):
    a=np.asarray(penombra(o(n).crop((140,16,950,1196)),(.88,.80,.90))).astype(float);x=np.arange(a.shape[1])[None,:,None];k=.26*np.exp(-x/150)*(a[...,:3].max(-1,keepdims=True)>60);a[...,:3]=a[...,:3]+(255-a[...,:3])*k*np.array([.95,.50,.16]);Image.fromarray(np.clip(a,0,255).astype('uint8'),'RGBA').resize((270,393),LZ).save(S+n+'.webp',quality=88,method=6)
# il pentolino di Nonna Nebula: socchiuso e scoperchiato, appeso sotto la mensola. A destra prende il verde della porta
for n in('pentolino','pentolino-bolle'):
    a=np.asarray(penombra(o(n).crop((196,0,996,1176)),(.84,.76,.90))).astype(float);x=np.arange(a.shape[1])[None,::-1,None];k=.22*np.exp(-np.clip(x-14,0,None)/90)*(a[...,:3].max(-1,keepdims=True)>60);a[...,:3]=a[...,:3]+(255-a[...,:3])*k*np.array([.62,.86,.22]);Image.fromarray(np.clip(a,0,255).astype('uint8'),'RGBA').resize((300,441),LZ).save(S+n+'.webp',quality=88,method=6)
# i semi della Tana e la bustina cucita: chiusa, e sveglia con la lingua fuori (il seme ci si appoggia nel gioco)
for n in('viola','brace','dente','capel','orecchio','occhio'):o('seme-'+n).crop((70,54,1130,1114)).resize((208,208),LZ).save(S+'seme-'+n+'.webp',quality=90)
# nel vaso vuoto il seme sta gia' nella terra: stessa tela del vaso (600), sepolto per un quarto, con la sua ombra
q=o('seme-viola').crop((70,54,1130,1114)).resize((190,190),LZ).rotate(-9,Image.BICUBIC);a=np.array(q);a[133:,:,3]=0;q=Image.fromarray(a);z=o('seme-zolla').crop((300,540,900,740)).resize((174,58),LZ);b=Image.new('RGBA',(600,600));d=Image.new('L',(600,600),0);ImageDraw.Draw(d).ellipse((226,410,392,446),fill=150);b.paste((14,8,14,255),(0,0),d.filter(ImageFilter.GaussianBlur(6)));b.alpha_composite(q,(208,300));y,x=np.mgrid[0:600,0:600];c=Image.new('RGBA',(600,600));c.alpha_composite(z,(214,397));e=np.array(c).astype(float);e[...,:3]*=.80;e[...,3]*=np.clip(424+13*np.sqrt(np.clip(1-((x-300)/104)**2,0,1))-y+.5,0,1);b.alpha_composite(Image.fromarray(e.astype('uint8'),'RGBA'));penombra(b,(.86,.78,.90)).save(S+'seme-in-terra.webp',quality=90)
# il Dente di Leone: le cinque eta' sulla tela del vaso, il fiore raccolto e il dente d'oro da solo
for k in('-1','-2','-3','-4',''):o('pianta-dente'+k).resize((600,600),LZ).save(S+'pianta-dente'+k+'.webp',quality=86,method=6)
# la Capelvenere: le cinque eta', la treccia tagliata, le doppie punte
for k in('-1','-2','-3','-4',''):o('pianta-capel'+k).resize((600,600),LZ).save(S+'pianta-capel'+k+'.webp',quality=86,method=6)
quad(o('fiore-capel'),256).save(S+'fiore-capel.webp',quality=88);quad(o('doppie-punte'),256).save(S+'doppie-punte.webp',quality=88)
# l'Orecchio d'Elefante: le cinque eta' e le due zanne
for k in('-1','-2','-3','-4',''):o('pianta-orecchio'+k).resize((600,600),LZ).save(S+'pianta-orecchio'+k+'.webp',quality=86,method=6)
quad(o('fiore-orecchio'),256).save(S+'fiore-orecchio.webp',quality=88)
quad(o('fiore-dente'),256).save(S+'fiore-dente.webp',quality=88);quad(o('dente-oro'),192).save(S+'dente-oro.webp',quality=90)
for n in('bustina','bustina-aperta'):o(n).crop((180,60,1030,1200)).resize((380,510),LZ).save(S+n+'.webp',quality=88,method=6)
q=o('re-sasso-sotto');f=o('fiore');f=f.crop(f.getbbox());f=f.resize((int(f.width*600/f.height),600),LZ).rotate(-14,Image.BICUBIC,expand=True);a=np.asarray(f).astype(float);a[...,:3]=a[...,:3]*np.array([1.0,.80,.58])*.92+np.array([40,18,0]);a[...,3]*=.94;f=Image.fromarray(np.clip(a,0,255).astype('uint8'),'RGBA')
q.alpha_composite(f,(604-f.width//2,590-f.height//2));q.alpha_composite(o('re-sasso-sopra'));q.save('fin/fiore-ambra.png');quad(q,256).save(S+'fiore-ambra.webp',quality=90)
import math
im=o('kaktus');z=im.width/1200;cx,cy,g,k=(33+1046*.95)*z,(-2+1132*.95)*z,math.radians(9),.95*z*.98
P=[(cx+k*(x*math.cos(g)-y*math.sin(g)),cy+k*(x*math.sin(g)+y*math.cos(g))) for x,y in((-58,-40),(4,-46),(58,-38),(62,6),(54,44),(-6,48),(-60,40),(-64,0))]
m=Image.new('L',(im.width*2,im.height*2),0);ImageDraw.Draw(m).polygon([(x*2,y*2) for x,y in P],fill=255);t=Image.new('RGBA',im.size,(0,0,0,0));t.paste(im,(0,0),m.resize(im.size,LZ));quad(t,192).save(S+'guardia.webp',quality=90)
# versioni con bordo arancio, da consegnare
def bordo(n,out,pelo=False):
    im=o(n);a=im.getchannel('A')
    if pelo:   # sagome piene di peli: via le ombre rimaste nel vuoto, e i forellini tra un pelo e l'altro si chiudono
        s=a.point(lambda v:255 if v>170 else 0).filter(ImageFilter.MedianFilter(3)).filter(ImageFilter.MaxFilter(5)).filter(ImageFilter.GaussianBlur(1.2));a=ImageChops.multiply(a,s);im.putalpha(a)
    d=a.filter(ImageFilter.GaussianBlur(9)).point(lambda v:max(0,min(255,int((v-14)*12))))
    if pelo:
        k=Image.new('L',(1320,1320));k.paste(d,(60,60));k.paste(d.crop((0,1190,1200,1200)).resize((1200,60)),(60,1260))
        for f in(ImageFilter.MaxFilter,)*5+(ImageFilter.MinFilter,)*5:k=k.filter(f(7)).filter(ImageFilter.GaussianBlur(2)).point(lambda v:255 if v>127 else 0)
        b=k.crop((0,1255,1320,1256)).getbbox();ImageDraw.Draw(k).rectangle((b[0],1262,b[2],1319),fill=255);ImageDraw.floodfill(k,(0,0),128);k=k.point(lambda v:0 if v==128 else 255)   # i vuoti chiusi tra le zampe diventano fondo arancio
        d=k.filter(ImageFilter.GaussianBlur(4)).point(lambda v:max(0,min(255,int((v-110)*7)))).crop((60,60,1260,1260))
    q=Image.new('RGBA',im.size,(224,122,53,255))
    if n in('ninfea-2','ninfea-3') or n.startswith(('canna','alga','bollicina','palombaro','loto')):   # tra la mano e il viso, o tra una canna e l'altra, restano finestrelle chiuse: li' va china, l'arancio solo attorno alla sagoma
        f=d.point(lambda v:255 if v>127 else 0);ImageDraw.floodfill(f,(0,0),128);
        while (np.asarray(f)==0).any():   # i vuoti grandi restano aperti, si chiudono solo le fessure
            y,x=np.argwhere(np.asarray(f)==0)[0];ImageDraw.floodfill(f,(int(x),int(y)),60);ImageDraw.floodfill(f,(int(x),int(y)),128 if (np.asarray(f)==60).sum()>(2500 if n=='canna-0' else 9000) else 200)
        f=f.point(lambda v:255 if v==128 else 0);d=ImageChops.lighter(d,ImageChops.invert(f.filter(ImageFilter.MaxFilter(3))));v=f
        if n.startswith(('alga','bollicina','palombaro','loto')):v=v.filter(ImageFilter.GaussianBlur(13)).point(lambda k:255 if k>14 else 0)   # tondo
        else:
            for _ in range(4):v=v.filter(ImageFilter.MaxFilter(11))
        q.paste((13,9,18,255),mask=ImageChops.invert(v.filter(ImageFilter.GaussianBlur(1.5))))
    if n.startswith(('alga','bollicina','palombaro','loto')):   # contorno senza gradini: gli angoli vivi si arrotondano
        d=d.filter(ImageFilter.GaussianBlur(9)).point(lambda v:max(0,min(255,int((v-100)*9))));d=ImageChops.lighter(d,a.filter(ImageFilter.GaussianBlur(5)).point(lambda v:max(0,min(255,int((v-14)*12)))))
    q.putalpha(d);q.alpha_composite(im);q.resize((1024,1024),LZ).save(out)
R=os.environ.get('INTERI','../assets/orto/');bordo('zorbo',R+'zorbo.png');bordo('nebula',R+'nebula.png');bordo('kaktus',R+'kaktus.png');bordo('micelio',R+'micelio.png');bordo('sgrinfio',R+'sgrinfio.png');bordo('tarantola',R+'tarantola.png',True);bordo('ninfea',R+'ninfea.png');bordo('canna',R+'canna.png');bordo('alga',R+'alga.png');bordo('bollicina',R+'bollicina.png');bordo('palombaro',R+'palombaro.png');bordo('loto',R+'loto.png');Image.open('fin/palude-molo.png').convert('RGB').save(R+'palude.webp',quality=88,method=6);Image.open('fin/palafitta.png').convert('RGB').resize((1080,1920),LZ).save(R+'palafitta.webp',quality=88,method=6);bordo('lumacosmo',R+'lumacosmo.png');bordo('resina',R+'resina.png');bordo('muffetta',R+'muffetta.png');bordo('bulbo',R+'bulbo.png');bordo('fungo',R+'fungo.png');bordo('elettrico',R+'elettrico.png');bordo('golosa',R+'golosa.png');bordo('regina',R+'regina.png');[bordo(f'{n}-{i}',R+f'{n}-{i}.png') for n in('muffetta','bulbo','fungo','elettrico','golosa','regina','ninfea','canna','alga','bollicina','palombaro','loto') for i in range(4)];A.save(R+'garage.webp',quality=88,method=6)
v=o('vaso');v.alpha_composite(o('pianta-occhio'));v.save('fin/pianta-intera.png');bordo('pianta-intera',R+'pianta-occhio.png')
G=os.environ.get('GIOCO','../assets/orto/scena/');os.makedirs(G,exist_ok=True)
# la scena dell'orto: parete, mensola con la stessa luce viola, e le sei piante in strisce da cinque fasi (senza bordo arancio)
Image.open('fin/muro.png').convert('RGB').save(G+'orto-muro.webp',quality=84,method=6)
m=o('mensola').crop((60,484,1140,720));a=np.asarray(m).astype(float);x=np.linspace(-1,1,a.shape[1])[None,:,None];a[...,:3]*=np.array([.86,.74,.92])*(1.04-.5*abs(x)**2.4);Image.fromarray(np.clip(a,0,255).astype('uint8'),'RGBA').save(G+'orto-mensola.webp',quality=86,method=6)
# la Palude: paesaggio, i due moli (stessa larghezza della scena, tagliati attorno alle assi: l'orlo sta a 177 e a 117 dall'alto) e altre sei strisce. Sfondo e moli in penombra, cosi' le piante restano davanti
penombra(Image.open('fin/palude.png').convert('RGB').convert('RGBA').resize((1080,1240),LZ),(.80,.74,.82)).convert('RGB').save(G+'orto-palude.webp',quality=80,method=6)
for k,y0 in((1,105),(2,165)):penombra(Image.open(f'fin/molo{k}f.png').convert('RGBA').crop((90,int(y0*1.5),1710,int(545*1.5))).resize((1080,545-y0),LZ),(.84,.78,.86)).save(G+f'orto-molo{k}.webp',quality=82,method=6)
for n in('muffetta','bulbo','fungo','elettrico','golosa','regina','ninfea','canna','alga','bollicina','palombaro','loto'):
    q=Image.new('RGBA',(2400,480),(0,0,0,0))
    for i in range(5):q.paste(o(n+(f'-{i}' if i<4 else '')).resize((480,480),LZ),(i*480,0))
    q.save(G+f'orto-{n}.webp',quality=80,method=6)
