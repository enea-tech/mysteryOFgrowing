# La Luna Storta tutta insieme: pezzi, ombre di contatto e luci. python3 luna_monta.py -> fin/luna.png (1080x1240), fin/lastra1.png, fin/lastra2.png. Con un numero da 1 a 4: solo l'occhio che guarda altrove (fin/sguardo-N.png)
import numpy as np,random,math,sys
from PIL import Image
from finitura import sfoca
SG=int(sys.argv[1]) if len(sys.argv)>1 else 0;F=1.5;W,H=1620,1860;D='strati/'
ap=lambda n:np.asarray(Image.open(D+n+'.png').convert('RGBA'),np.float32)/255
YY,XX=np.mgrid[0:H,0:W].astype(np.float32);X,Y=XX/F,YY/F
esa=lambda c:np.array([int(c[i:i+2],16) for i in(1,3,5)],np.float32)/255
sm=lambda a,b,x:(lambda k:k*k*(3-2*k))(np.clip((x-a)/(b-a),0,1))
C=ap('luna_base')[...,:3].copy()
def metti(n,ax,ay,x,y,k,om=None,taglia=None,scuro=1,lista=None):   # il punto (ax,ay) del pezzo va in (x,y) della scena
    global C
    a=Image.open(D+'lu-'+n+'.png').convert('RGBA');q=round(1200*k*F);p=np.asarray(a.convert('RGBa').resize((q,q),Image.LANCZOS),np.float32)/255;x0,y0=round(x*F-ax*k*F),round(y*F-ay*k*F);L=np.zeros((H,W,4),np.float32);u0,v0,u1,v1=max(0,x0),max(0,y0),min(W,x0+q),min(H,y0+q);L[v0:v1,u0:u1]=p[v0-y0:v1-y0,u0-x0:u1-x0]
    if taglia is not None:L*=taglia[...,None]
    if om:
        dx,dy,s,o=om;z=sfoca(np.roll(np.roll(L[...,3],dy,0),dx,1),s)*o;C*=1-z[...,None]
    C=C*(1-L[...,3:])+L[...,:3]*scuro;return L[...,3]
def sotto(x,y,rx,ry,o=.7,s=6):   # ombra di appoggio
    global C
    z=sfoca(np.clip(1.6-np.hypot((X-x)/rx,(Y-y)/ry)*1.3,0,1),s)*o;C*=1-z[...,None]
def corda(n):
    global C
    L=ap(n);C=C*(1-L[...,3:])+L[...,:3]*L[...,3:]
OR=lambda x:446-.092*x+7*np.sin(x/83.+1)+4*np.sin(x/31.)+2.4*np.sin(x/13.+2)
# occhio, corde, chiodo
mo=metti('occhio'+(str(SG) if SG else ''),520,660,236,214,.245)
corda('luna_corde')
metti('chiodo',800,330,612,146,.36,(10,16,10,.45))
# casa: sotto i piedi l'ombra
for x,y,r in((655,410,50),(960,372,34),(806,392,60),(760,388,34),(880,378,30)):sotto(x,y,r,9,.75)
mc=metti('casa',600,1036,812,392,.325,(14,18,14,.35));C0=C.copy();LC=metti('luce',600,1036,812,392,.325);C=C0
# chi e' caduto: dentro la buca, il bordo davanti lo copre
cx,cy,ra,rb=462,842,196,54
an=np.arctan2((Y-cy)/rb,(X-cx)/ra);i=0;bo=1+.05*np.sin(an*3+i)+.035*np.sin(an*7+i*2);den=np.hypot((X-cx)/ra,(Y-cy)/rb)/bo;dentro=np.clip((1-den)*rb*F,0,1);sopra=(Y<cy).astype(np.float32)
buio=sm(1.02,.55,den)*sm(cy-rb*1.2,cy+rb*.2,Y)*.62;C*=1-(buio*dentro)[...,None]
tg=np.maximum(dentro,np.maximum(sopra,(X>cx+ra*.80)*1.));sotto(614,796,60,10,.55);sotto(668,776,44,12,.6)
ma=metti('caduto',1080,560,660,760,.34,(8,14,10,.5),taglia=tg)
C*=1-(sm(cy-10,cy+rb*.95,Y)*dentro*ma*.80)[...,None]
corda('luna_orlo')
# il mucchio
sotto(198,896,120,15,.8);sotto(274,900,66,12,.6);mm=metti('mucchio',470,1130,206,900,.25,(10,14,10,.4))
# occhi nel buio delle buche: qualcuno li' sotto c'e' gia'
occhi=np.zeros((H,W),np.float32)
def bestia(x,y,r,p=0):
    global C
    for s in(-1,1):
        e=np.hypot((X-x-s*r*1.55)/r,(Y-y-s*p)/(r*.72));m=np.clip((1-e)*r*F*.8,0,1);o=np.clip((1.45-e)*r*F*.6,0,1);C=C*(1-o[...,None])+esa('#07040c')*o[...,None];pu=np.clip((1-np.hypot((X-x-s*r*1.55-1)/(r*.22),(Y-y-s*p)/(r*.62)))*4,0,1);c=esa('#ffd35a')*(1-.35*np.clip(e,0,1))[...,None]*(1-pu[...,None]);C=C*(1-m[...,None])+c*m[...,None];occhi[:]=np.maximum(occhi,m*(1-pu))
def nero_dentro(cx,cy,a,b,o=.72):   # il buio della buca, piu' fondo dietro, sotto l'orlo
    global C
    d=np.hypot((X-cx)/a,(Y-cy)/b);z=np.clip((1-d)*3.2,0,1)*sm(cy+b*.75,cy-b*.35,Y)*o;C=C*(1-z[...,None])+esa('#07040f')*z[...,None]
nero_dentro(906,700,96,24);nero_dentro(790,846,96,28);nero_dentro(960,900,124,38,.5);nero_dentro(620,985,100,32,.5);nero_dentro(120,966,116,34,.5)
bestia(912,698,6.4,1.2);bestia(866,700,4.2);bestia(796,842,6.6,-1);bestia(842,846,3.8)
# ═══ LE LUCI
suolo=(Y>OR(X))*1.
r=np.hypot(X-236,Y-214);occ=1/(1+(r/150)**2);rh=np.hypot((X-806),(Y-330)*1.2)
notte=.60+.62*occ+.06*sm(620,300,Y)+.20*np.exp(-((X-430)/300)**2-((Y-770)/130)**2);notte=notte*(1-.30*sm(.35,1.,np.hypot((X-540)/760,(Y-560)/860)))
tin=esa('#7f86d8')*1.05;L=C*notte[...,None]*(esa('#ffffff')*.52+tin*.52);fr=(occ*sm(76,96,r))[...,None]
L=1-(1-np.clip(L,0,1))*(1-esa('#5fc8ff')*fr*.46)   # alone freddo dell'occhio
Lu=C.mean(2,keepdims=True)
calda=np.zeros((H,W),np.float32)   # finestre e portello: luce che cade sulla sabbia davanti alla casa
v=(Y-398)/150.;calda+=suolo*np.exp(-((X-792+(Y-398)*.35)/(34+58*np.clip(v,0,3)))**2)*np.exp(-np.clip(v,0,9)*1.5)*sm(380,408,Y)*(1-mc)
fin=LC;calda2=sfoca(fin.astype(np.float32),26)*1.7+sfoca(fin.astype(np.float32),8)*.5
L=np.clip(L+C*esa('#ffa040')*(calda*1.15)[...,None]+esa('#ff8a2a')*(calda2*.42)[...,None]*(.35+.65*C),0,1)
em=np.maximum(LC,occhi)[...,None];L=L*(1-em)+np.clip(C*1.04,0,1)*em;L=1-(1-L)*(1-esa('#ffb030')*sfoca(occhi,9)[...,None]*.55)
L=L*(1-mo[...,None]*.0);st=((C.min(2)>.80)*(Y<OR(X)-30)*(1-mo)*(1-mc)).astype(np.float32)[...,None];L=L*(1-st*.7)+C*st*.7
L=L*(1-.0)+0;g=L.mean(2,keepdims=True);L=np.clip(g+(L-g)*1.16,0,1);L=np.clip(L,0,1)**1.04
im=Image.fromarray((L*255+.5).astype('uint8')).resize((1080,1240),Image.LANCZOS)
if SG:im.crop((140,118,332,310)).save(f'fin/sguardo-{SG}.png');sys.exit()
im.save('fin/luna.png')
# i ripiani, con la stessa notte
for k,DY,h in((1,318,440),(2,866,374)):
    a=Image.open(D+f'lu-lastra{k}.png').convert('RGBA').convert('RGBa').resize((1080,1080),Image.LANCZOS).crop((0,0,1080,h));p=np.asarray(a,np.float32)/255;y,x=np.mgrid[0:h,0:1080].astype(np.float32);y+=DY
    r=np.hypot(x-236,y-214);n=(.64+.50/(1+(r/190)**2))*(1-.25*sm(.35,1.,np.hypot((x-540)/760,(y-560)/860)));c=p[...,:3]*n[...,None]*(.50+esa('#7f86d8')*.60);w=np.exp(-((x-740)/120)**2)*sm(660,560,y)*(k==1)*.55;c+=p[...,:3]*esa('#ffa040')*w[...,None];g=c.mean(2,keepdims=True);c=np.clip(g+(c-g)*1.16,0,1);al=p[...,3:];Image.fromarray((np.concatenate([np.where(al>0,c/np.maximum(al,1e-3),0).clip(0,1),al],2)*255+.5).astype('uint8')).save(f'fin/lastra{k}.png')
S=im.convert('RGBA');S.alpha_composite(Image.open('fin/lastra1.png'),(0,318));S.alpha_composite(Image.open('fin/lastra2.png'),(0,866));S.convert('RGB').save('usc/luna_tutta.png')
