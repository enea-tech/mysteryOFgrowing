# I contorni degli oggetti della casa lunare, per poterli toccare nel gioco. python3 testa_zone.py [foglio.png] -> stampa {nome:[riquadro, tracciato]} nei 1080x1920 della stanza. Prima: testa.sh
import sys,json,math,numpy as np
from PIL import Image,ImageDraw
src=open('testa_monta.py').read().split('# ═══ LE LUCI')[0]
G={};exec(compile(src,'testa_monta.py','exec'),G);F,T,posto,sfoca=G['F'],G['T'],G['posto'],G['sfoca']
PZ={'cervello':posto('cervello',603,600,578,308,.50,gira=False),'orecchio':posto('orecchio',610,740,150,985,.33),'lingua':posto('lingua',600,60,547,1264,.62,.262),'moncone':posto('moncone',600,520,922,900,.20,.24),'bocca':posto('portello',600,1050,545,1268,.53),'occhi':posto('fronte',612,360,548,512,.68)}
M={k:np.asarray(Image.fromarray((v[...,3]*255).astype('uint8')).resize((1080,1920),Image.LANCZOS),np.float32)/255 for k,v in PZ.items()}
M['lingua'][1538:]=0;M['cervello'][440:]=0
def giro(m):   # il contorno di fuori della macchia piu' grande, punto per punto (inseguimento del bordo)
    b=m>.5;h,w=b.shape;ys,xs=np.nonzero(b);D=[(1,0),(1,1),(0,1),(-1,1),(-1,0),(-1,-1),(0,-1),(1,-1)];fatti=np.zeros_like(b);best=[]
    for y0 in range(ys.min(),ys.max(),12):
        r=np.nonzero(b[y0])[0]
        if not len(r) or fatti[y0,r[0]]:continue
        x,y=r[0],y0;d=6;P=[(x,y)]
        for _ in range(20000):
            for q in range(8):
                e=(d+6+q)%8;nx,ny=x+D[e][0],y+D[e][1]
                if 0<=nx<w and 0<=ny<h and b[ny,nx]:x,y,d=nx,ny,e;break
            else:break
            fatti[y,x]=1;P.append((x,y))
            if (x,y)==P[0] and len(P)>20:break
        if len(P)>len(best):best=P
    return best
def sfoltisci(P,e):   # Douglas-Peucker
    if len(P)<3:return P
    (x0,y0),(x1,y1)=P[0],P[-1];L=math.hypot(x1-x0,y1-y0);d=[abs((x-x0)*(y1-y0)-(y-y0)*(x1-x0))/L if L else math.hypot(x-x0,y-y0) for x,y in P];i=max(range(len(P)),key=d.__getitem__)
    return sfoltisci(P[:i+1],e)[:-1]+sfoltisci(P[i:],e) if d[i]>e else [P[0],P[-1]]
def liscio(P,k=.16):
    n=len(P);s=f'M{P[0][0]:.0f} {P[0][1]:.0f}C'
    for i in range(n):a,b,c,d=P[i-1],P[i],P[(i+1)%n],P[(i+2)%n];s+=f'{b[0]+(c[0]-a[0])*k:.0f} {b[1]+(c[1]-a[1])*k:.0f} {c[0]-(d[0]-b[0])*k:.0f} {c[1]-(d[1]-b[1])*k:.0f} {c[0]:.0f} {c[1]:.0f} '
    return s.strip()+'Z'
def zona(P,e):
    if e:n=len(P)//2;P=sfoltisci(P[:n+1],e)[:-1]+sfoltisci(P[n:],e)[:-1]
    x0,y0,x1,y1=min(p[0] for p in P)-3,min(p[1] for p in P)-3,max(p[0] for p in P)+3,max(p[1] for p in P)+3;return [f'{max(0,x0):.0f} {y0:.0f} {min(1080,x1)-max(0,x0):.0f} {y1-y0:.0f}',liscio(P),P]
O={k:zona(giro(sfoca(M[k],2)),{'occhi':5,'bocca':6}.get(k,4)) for k in M}
f=lambda x,y:T(548+(x-612)*.68,512+(y-360)*.68)
O['finestra']=zona([f(x,y) for x,y in((690,300),(735,262),(910,196),(1100,130),(1118,190),(1060,560),(1010,590),(900,592),(770,560),(720,440))],0)
O['portello']=zona([(345,800),(420,777),(560,771),(680,784),(735,820),(751,900),(754,1100),(746,1220),(716,1290),(640,1338),(545,1352),(420,1345),(350,1302),(313,1210),(309,1100),(322,950),(325,860)],0)
O['testina']=zona([(262,652),(268,560),(280,490),(318,448),(352,428),(396,452),(424,500),(432,570),(432,630),(474,646),(470,662),(330,660),(246,648)],0)
O['denti']=zona([(402,880),(410,856),(440,850),(500,858),(560,866),(620,872),(664,880),(666,926),(640,940),(612,930),(586,918),(560,914),(530,940),(502,928),(470,916),(440,922),(410,916)],0)
print(json.dumps({k:v[:2] for k,v in O.items()}))
if len(sys.argv)>1:
    i=Image.open('fin/casa_luna.png').convert('RGB');d=ImageDraw.Draw(i)
    for k,v in O.items():d.line(v[2]+[v[2][0]],fill=(255,150,40),width=5);d.text(v[2][0],k,fill=(255,255,255))
    i.resize((720,1280)).save(sys.argv[1])
