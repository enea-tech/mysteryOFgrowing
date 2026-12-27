# anteprima: i sassi girano, il pianeta dondola. python3 marea_giro.py [fotogrammi] [lato] -> usc/giro/*.png, poi ffmpeg
import json,math,sys,os,shutil,subprocess
import numpy as np
from PIL import Image,ImageDraw,ImageFilter,ImageEnhance
from multiprocessing import Pool
NF=int(sys.argv[1]) if len(sys.argv)>1 else 150;L=int(sys.argv[2]) if len(sys.argv)>2 else 720;Z=L/1200
O=json.load(open('strati/marea-orbita.json'));ap=lambda n:Image.open(f'strati/marea-{n}.png').convert('RGBA')
rid=lambda im:im.resize((L,L),Image.LANCZOS)
VASO,PIA,DIE,DAV=(rid(ap(n)) for n in('vaso','pianeta','dietro','davanti'));SH=[ap('sassi0'),ap('sassi1')]
SP=[SH[i//16].crop(((i%16%4)*300,(i%16//4)*300,(i%16%4)*300+300,(i%16//4)*300+300)) for i in range(len(O['sassi']))]
y,x=np.mgrid[0:L,0:L]/L;q=np.hypot(x-.5,y-.46)*1.5;FO=Image.fromarray(np.dstack([np.clip(a+(b-a)*q,0,255) for a,b in((50,46),(45,41),(92,84))]).astype(np.uint8)).convert('RGBA')
def orb(g,r,dy):
    x,y=O['ax']*r*math.cos(g),O['ay']*r*math.sin(g);c,s=math.cos(O['gi']),math.sin(O['gi']);return O['ox']+x*c-y*s,O['oy']+x*s+y*c+dy,math.sin(g)
def grani(im,G,dav,dy,fa):
    K=3;o=Image.new('RGBA',(L*K,L*K),(0,0,0,0));d=ImageDraw.Draw(o)
    for h in G:
        x,y,p=orb(h['g']+fa,h['r'],dy)
        if (p>=0)!=dav:continue
        k=(.90+.24*p);P=[((x+a*k)*Z*K,(y+b*k)*Z*K) for a,b in h['P']];f=1 if dav else .72;co=[tuple(int(int(c[j:j+2],16)*f) for j in(1,3,5)) for c in h['c']];d.polygon(P,fill=co[0]+(255,));U=[P[j] for j,(a,b) in enumerate(h['P']) if a+b<0]
        if len(U)>1:d.polygon(U+[(x*Z*K,y*Z*K)],fill=co[1]+(255,))
        d.line(P+[P[0],P[1]],fill=(20,14,24,255),width=max(2,round((1.3+h['q']*.17)*Z*K)),joint='curve')
    im.alpha_composite(o.resize((L,L),Image.LANCZOS))
def metti(im,S,dav,dy,fa):
    for i,x,y,p in sorted(((i,)+orb(h['g']+fa,h['r'],dy) for i,h in enumerate(S)),key=lambda q:q[3]):
        if (p>=0)!=dav:continue
        k=(.90+.24*p)/3/.76*Z;w=max(4,round(300*k));s=SP[i].rotate(-math.degrees(fa)*(1 if i%2 else -1)*(1+i%2)*0,Image.BICUBIC).resize((w,w),Image.LANCZOS)
        if not dav:a=s.getchannel('A');s=ImageEnhance.Brightness(s.convert('RGB')).enhance(.60+.30*(p+1)).convert('RGBA');s.putalpha(a)
        im.alpha_composite(s,(max(0,round(x*Z-w/2)),max(0,round(y*Z-w/2))))
def foto(n):
    u=n/NF;fa=-u*2*math.pi;dy=9*math.sin(u*4*math.pi);im=FO.copy();sp=lambda I:I.transform((L,L),Image.AFFINE,(1,0,0,0,1,-dy*Z),Image.BICUBIC)
    im.alpha_composite(sp(DIE));grani(im,O['ghiaia'],False,dy,fa);metti(im,O['sassi'],False,dy,fa);im.alpha_composite(VASO);P=sp(PIA);im.alpha_composite(P);om=Image.new('L',(L,L),0);d=ImageDraw.Draw(om)
    for h in O['sassi']:
        x,y,p=orb(h['g']+fa,h['r'],dy)
        if p>0:k=(.90+.24*p)*h['q'];x+=15;y+=24;d.ellipse([(x-k)*Z,(y-k*.8)*Z,(x+k)*Z,(y+k*.8)*Z],fill=168)
    om=om.filter(ImageFilter.GaussianBlur(7*Z));om=Image.fromarray((np.array(om).astype(float)*(np.array(P.getchannel('A'))>250)*(np.mgrid[0:L,0:L][0]<(664+dy)*Z)).astype(np.uint8));b=Image.new('RGBA',(L,L),(12,5,20,255));b.putalpha(om);im.alpha_composite(b)
    im.alpha_composite(sp(DAV));grani(im,O['ghiaia'],True,dy,fa);metti(im,O['sassi'],True,dy,fa);im.convert('RGB').save(f'usc/giro/{n:03d}.png',compress_level=1)
if __name__=='__main__':
    os.makedirs('usc/giro',exist_ok=True)
    for f in os.listdir('usc/giro'):os.remove('usc/giro/'+f)
    with Pool(4) as p:p.map(foto,range(NF),chunksize=4)
