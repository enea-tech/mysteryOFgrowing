# la Palude intera: paesaggio, molo grande e molo davanti -> fin/palude-molo.png. Con un argomento appoggia anche la Ninfea, per prova
import sys,numpy as np
from PIL import Image
Z=1.5;DY={1:318,2:866};LZ=Image.LANCZOS
def scena(piante={}):
    F=Image.open('fin/palude.png').convert('RGBA')
    for k in(1,2):
        M=Image.open(f'fin/molo{k}f.png');F.alpha_composite(M.crop((int(60*Z),0,int(1140*Z),min(M.height,F.height-int(DY[k]*Z)))),(0,int(DY[k]*Z)))
        for n,cx,s in piante.get(k,()):   # base della pianta poco dietro l'orlo, ombra di contatto spostata a destra
            t=int(s*Z);P=Image.open(f'fin/{n}.png').convert('RGBA').resize((t,t),LZ);h,w=F.height,F.width;by=DY[k]+274;Y,X=np.mgrid[0:h,0:w].astype(np.float32)/Z
            a=np.exp(-(np.clip(np.hypot((X-cx-12)/(s*.36),(Y-by+s*.075)/(s*.10))-.80,0,9)/.16)**2)*.80*(Y<DY[k]+284);O=np.zeros((h,w,4),np.uint8);O[...,:3]=(8,4,14);O[...,3]=(a*255).astype('uint8');F.alpha_composite(Image.fromarray(O,'RGBA'))
            F.alpha_composite(P,(int(cx*Z-t/2),max(0,int(by*Z-t*.955))))
    return F.convert('RGB')
if __name__=='__main__':
    scena().save('fin/palude-molo.png')
    if len(sys.argv)>1:scena({1:[('ninfea',540,440)],2:[('ninfea',180,440)]} if sys.argv[1]=='due' else {2:[('ninfea',540,468)]}).save('fin/palude-prova.png')
