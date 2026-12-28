# La stanza dentro la testa: pezzi, ombre di contatto e luci. python3 testa_monta.py -> fin/casa_luna.png (1080x1920). Prima: testa.py, testa_pezzi.py, i loro png
import numpy as np,math
from PIL import Image
from finitura import sfoca,rumore
F=1.5;W,H=1620,2880;D='strati/';G_=3.6
YY,XX=np.mgrid[0:H,0:W].astype(np.float32);X,Y=XX/F,YY/F
esa=lambda c:np.array([int(c[i:i+2],16) for i in(1,3,5)],np.float32)/255
sm=lambda a,b,x:(lambda k:k*k*(3-2*k))(np.clip((x-a)/(b-a),0,1))
c_,s_=math.cos(math.radians(G_)),math.sin(math.radians(G_))
T=lambda x,y:(540+(x-540)*c_-(y-900)*s_,900+(x-540)*s_+(y-900)*c_)
C=np.asarray(Image.open(D+'testa_base.png').convert('RGB'),np.float32)/255
def posto(n,ax,ay,x,y,kx,ky=None,gira=True):   # il punto (ax,ay) del pezzo va in (x,y) della stanza dritta; con gira pende con la casa
    ky=ky or kx;g=math.radians(G_ if gira else 0);c,s=math.cos(g),math.sin(g);X0,Y0=T(x,y) if gira else (x,y);a=Image.open(D+'te-'+n+'.png').convert('RGBa');z=min(1,max(kx,ky)*F*1.0)
    q=max(200,round(1200*z));a=a.resize((q,q),Image.LANCZOS);r=q/1200
    # uscita (u,v) -> ingresso: togli lo spostamento, raddrizza, riscala
    A=c/(kx*F)*r;B=s/(kx*F)*r;E=-s/(ky*F)*r;G=c/(ky*F)*r;u0,v0=X0*F,Y0*F;return np.asarray(a.transform((W,H),Image.AFFINE,(A,B,ax*r-A*u0-B*v0,E,G,ay*r-E*u0-G*v0),Image.BICUBIC),np.float32)/255
def su(L,om=None):
    global C
    if om:
        dx,dy,s,o=om;z=sfoca(np.roll(np.roll(L[...,3],dy,0),dx,1),s)*o;C=C*(1-z[...,None])
    C=C*(1-L[...,3:])+L[...,:3];return L[...,3]
def buio(x,y,rx,ry,o=.7,s=10,gira=True):
    global C
    if gira:x,y=T(x,y)
    z=sfoca(np.clip(1.6-np.hypot((X-x)/rx,(Y-y)/ry)*1.3,0,1),s)*o;C=C*(1-z[...,None])
def foglio(n):a=np.asarray(Image.open(D+n+'.png').convert('RGBA'),np.float32)/255;a[...,:3]*=a[...,3:];return a
su(foglio('te-nervi'));su(posto('orecchio',610,740,150,985,.33),(16,26,16,.55))
su(posto('moncone',600,520,922,900,.20,.24),(6,10,8,.4))
su(posto('fronte',612,360,548,512,.68),(16,30,20,.6))
buio(545,1290,330,26,.75)
su(posto('portello',600,1050,545,1268,.53),(16,24,18,.6))
buio(545,1300,150,26,.6)
ml=su(posto('lingua',600,60,547,1264,.62,.262),(8,16,12,.7))
buio(547,1264,84,12,.95,6)
su(foglio('te-catene'));mc=su(posto('cervello',603,600,578,308,.50,gira=False),(26,44,30,.62))
br=posto('cervello-luce',603,600,578,308,.50,gira=False);C=C*(1-br[...,3:])+br[...,:3]
mt=su(posto('tenditore',612,360,548,512,.68),(8,14,9,.5))
b0=C.copy();C0=C;mb=su(posto('banco',600,60,540,1546,.92,gira=False),(0,-26,26,.55))
# ═══ LE LUCI: il cervello arde e illumina dall'alto; dalla finestra di destra entra l'azzurro dell'occhio
Lu=C.mean(2);G=lambda x,y,a,b:np.exp(-(((X-x)/a)**2+((Y-y)/b)**2))
r=np.hypot((X-578),(Y-330)*.80);cal=1/(1+(r/400)**2);R_e=T(*(548+(906-612)*.68,512+(388-360)*.68));vet=np.hypot(X-R_e[0],Y-R_e[1])
notte=np.stack([np.interp(Y,[0,500,1200,1560,1920],[esa(q)[k] for q in('#6a5c9c','#8074b0','#8a7cb4','#a493b8','#7a6a92')]) for k in range(3)],-1)
Tn=notte*1.*.58+esa('#ffdcae')*(cal*1.12)[...,None];ve=1-.42*sm(.66,1.16,np.hypot((X-560)/780,(Y-900)/1180));Tn*=ve[...,None]
em=np.clip(br[...,3]*1.4,0,1);o=C*Tn
# gli occhi restano accesi, ognuno con la sua luce
q=posto('fronte',612,360,548,512,.68)
def vetro(P):   # le due finestre: quello che si vede fuori non prende la luce di dentro
    from PIL import ImageDraw
    i=Image.new('L',(W//2,H//2),0);ImageDraw.Draw(i).polygon([(T(548+(x-612)*.68,512+(y-360)*.68)[0]*F/2,T(548+(x-612)*.68,512+(y-360)*.68)[1]*F/2) for x,y in P],fill=255);return sfoca(np.asarray(i.resize((W,H),Image.BICUBIC),np.float32)/255,3)
vd=vetro([(735,335),(910,248),(1080,192),(1020,524),(900,532),(790,518)])*(1-mt);vs=vetro([(152,204),(320,256),(500,340),(446,520),(330,530),(220,528)])*(1-mt)
chi=sm(.16,.40,C.mean(2));o=o*(1-(vd*.80)[...,None])+C*(vd*.80)[...,None]*1.0;o=o*(1-(vs*.42)[...,None])+C*(vs*.42)[...,None]*esa('#b8c4ff')
luce=lambda o,c,m:o+(1-o)*esa(c)*np.clip(m,0,1)[...,None]*(.10+.90*sm(.06,.36,Lu))[...,None]
o=luce(o,'#ff8a2e',.46*G(578,300,250,190)*(1-mc*.55)+.20*G(578,120,420,150)+.16*G(560,1420,330,120)+.20*G(560,1610,460,90))
o=luce(o,'#58b8ff',(.40*np.exp(-(np.maximum(0,vet-90)/90)**2)+.20*G(960,820,130,330)+.18*G(860,1390,190,90))*(1-vd))
pt=T(548+(786-600)*.0+130,1000);o=luce(o,'#7a8cff',.26*G(T(675,1010)[0],T(675,1010)[1],60,160))
o=o*(1-em[...,None])+np.clip(C*1.06,0,1)*em[...,None];al=sfoca(br[...,3],9)*1.2+sfoca(br[...,3],30)*1.3;o=1-(1-np.clip(o,0,1))*(1-esa('#ff8a24')*np.clip(al,0,1)[...,None]*.62)
# il fumo della rabbia ristagna sotto il soffitto
neb=np.asarray(Image.fromarray(rumore((H//4,W//4),34,8)).resize((W,H),Image.BICUBIC));o=o+(1-o)*esa('#c8a8b8')*np.clip(G(600,96,480,110)*(.10+.10*neb),0,.34)[...,None]
o=np.clip(o,0,1);l=o.mean(2,keepdims=True);o=np.clip(l+(o-l)*1.20,0,1);o=np.clip(o*1.06,0,1)**1.05
im=Image.fromarray((o*255+.5).astype('uint8')).resize((1080,1920),Image.LANCZOS);im.save('fin/casa_luna.png')
