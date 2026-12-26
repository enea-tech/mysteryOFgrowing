# prova: la Ninfea sul molo, dentro il paesaggio. Prima servono palude.py, ninfea.py e molo.py 1 e 2 (ZOOM=1.5)
import sys,numpy as np
from PIL import Image
from finitura import sfoca
Z=1.5;esa=lambda c:np.array([int(c[i:i+2],16) for i in(1,3,5)],np.float32)/255;sm=lambda a,b,x:(lambda k:k*k*(3-2*k))(np.clip((x-a)/(b-a),0,1))
F=np.asarray(Image.open('fin/palude.png').convert('RGB'),np.float32)/255;h,w=F.shape[:2];Y,X=np.mgrid[0:h,0:w].astype(np.float32)/Z
def su(F,A,al):a=np.clip(al,0,1)[...,None];return F*(1-a)+A*a
def posa(A,dy):   # porta il disegno del molo (300 = fondo delle assi) all'altezza giusta
    B=np.zeros((h,w,4),np.float32);s=int(dy*Z);y0,y1=max(0,s),min(h,A.shape[0]+s);B[y0:y1]=A[y0-s:y1-s,:w];return B
def scena(piante):
    G=F.copy()
    for k,dy in((1,262),(2,808)):
        A=np.load(f'fin/molo{k}.npy');B=posa(A,dy);yf=501.2+dy;yb=300+104*.951+dy;x0,x1=(26,1058) if k==1 else(-60,1140)
        # buio sotto le assi, e il molo che si specchia tremando
        q=sm(yb-40,yb,Y)*sm(yf+34,yf-30,Y)*sm(x0-14,x0+26,X)*sm(x1+14,x1-26,X);G=su(G,np.broadcast_to(esa('#0a0516'),G.shape),q*.80)
        r=np.clip((2*yf-Y)+0,0,h/Z-1);on=3.2*np.sin(Y/3.1+1.7*np.sin(X/47))*np.clip((Y-yf)/30+.35,0,1.6);i,j=np.clip((r*Z).astype(int),0,h-1),np.clip(((X+on)*Z).astype(int),0,w-1);R=B[i,j];al=sfoca(R[...,3],2)*sm(yf-3,yf+2,Y)*sm(yf+112,yf+8,Y)*.66;G=su(G,R[...,:3]*.50+esa('#1b0e36')*.35,al)
        if k==1 or k==2:   # increspature attorno ai pali
            for px in np.linspace(x0+24 if k==1 else -6,x1-24 if k==1 else 1088,5):
                d=np.hypot((X-px)/1.,(Y-yf+5)/.30)
                for rr,o in((30,.40),(44,.22),(60,.12)):G=G+(1-G)*(esa('#b9b6dc')*np.clip(o*np.exp(-((d-rr-1.6*np.sin(X/7+rr))/2.0)**2)*(Y>yf-9),0,1)[...,None])
        G=su(G,B[...,:3],B[...,3])
        for nome,cx,s in piante.get(k,()):
            P=Image.open(nome).convert('RGBA');t=int(s*Z);P=np.asarray(P.resize((t,t),Image.LANCZOS),np.float32)/255;yp=dy+300+330*.31*.93;px,py=int(cx*Z-t/2),int(yp*Z-t*1.157/1.2)
            m=np.zeros((h,w),np.float32);m[max(0,py):py+t,px:px+t]=P[max(0,-py):h-py,:,3][:h-max(0,py)];f=s/1200;ex=np.exp(-(np.clip(np.hypot((X-cx-14*f*3)/(425*f),(Y-(py/Z+1036*f)-8)/(150*f))-.86,0,9)/.16)**2)*B[...,3];G=su(G,np.broadcast_to(esa('#08040e'),G.shape),ex*.80)
            y0=max(0,py);y1=min(h,py+t);c=P[y0-py:y1-py];G[y0:y1,px:px+t]=su(G[y0:y1,px:px+t],c[...,:3],c[...,3])
    return Image.fromarray((np.clip(G,0,1)*255).round().astype('uint8'))
if __name__=='__main__':scena({2:[('fin/ninfea.png',540,470)]}).save('fin/palude-molo.png')
