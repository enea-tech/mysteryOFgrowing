# pezzi comuni alle piante: ritagli, sfumature, zolle di terra
from china import *
nid=[0]
def nuovo():nid[0]+=1;return nid[0]
def dentro(Q):
    def f(x,y):
        c=False;j=len(Q)-1
        for i in range(len(Q)):
            if (Q[i][1]>y)!=(Q[j][1]>y) and x<(Q[j][0]-Q[i][0])*(y-Q[i][1])/(Q[j][1]-Q[i][1])+Q[i][0]:c=not c
            j=i
        return c
    return f
def clip(Q,s):
    i=nuovo();return f'<clipPath id="c{i}"><path d="{path(Q)}"/></clipPath><g clip-path="url(#c{i})">{s}</g>'
sf=lambda x,y,rx,ry,c,op=.8,b=3:f'<ellipse cx="{x:.0f}" cy="{y:.0f}" rx="{rx:.0f}" ry="{ry:.0f}" fill="{c}" opacity="{op}" filter="url(#b{b})"/>'
# zolle: ogni zolla ha luce, ombra e un filo d'inchiostro solo se e' grossa
def zolla(x,y,z,col=None):
    n=7;P=[(x+math.cos(k/n*6.283)*z*random.uniform(.6,1.3),y+math.sin(k/n*6.283)*z*random.uniform(.4,.95)) for k in range(n)];col=col or random.choice(('#6b4630','#5a3a28','#7a5236','#4a2f22'))
    s=(shape([(a+z*.06,b+z*.2) for a,b in P],'#160b0c','opacity=".85"') if z>4 else '')+shape(P,col)
    return s+shape([(x-z*.6,y-z*.1),(x-z*.3,y-z*.5),(x+z*.25,y-z*.5),(x+z*.1,y-z*.2)],'#a87a50','opacity=".85"')+(shape([(x-z*.4,y+z*.35),(x+z*.5,y+z*.1),(x+z*.6,y+z*.4),(x,y+z*.6)],'#2a1712','opacity=".7"') if z>5 else '')
def terra(f,x0,x1,n,z0,z1):   # f(x)=(alto,basso) della striscia di terra; dietro piccole e scure, davanti piu' grosse
    L=[]
    for _ in range(n):x=random.uniform(x0,x1);a,b=f(x);t=random.random();L.append((a+(b-a)*t,x,t))
    return ''.join(zolla(x,y,random.uniform(z0,z0+(z1-z0)*(.35+.65*t))) for y,x,t in sorted(L))
