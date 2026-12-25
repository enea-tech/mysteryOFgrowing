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
# occhio chiuso
def chiuso(cx_,cy,a,h,rot,fl,pal,strizza=0):
    f=lambda L:[(x*a*fl,y*h) for x,y in L];li=f([(-1.02,.08),(-.55,.2),(0,.22),(.5,.14),(1.04,-.06)] if strizza else [(-1.02,.08),(-.6,.4),(0,.54),(.6,.4),(1.04,.02)]);cre=f([(-1.12,-.18),(-.66,-.82),(-.05,-1.0),(.56,-.86),(1.18,-.3)])
    q=f'<g transform="translate({cx_} {cy}) rotate({rot})"><path d="{path(cr(cre)+cr(li)[::-1])}" fill="{pal[0]}"/>'+sf(0,-h*.3,a*.62,h*.3,pal[1],.95,1)+hatch(li,[(x*.96,y-h*.3) for x,y in li],16,4,.05,lo=.3,hi=.9)+brush(li,16,.15,.15)+brush(cre,9,.3,.3)+brush([(x*.8,y*.62-h*.02) for x,y in cre],5,.4,.45)
    for k in range(6):x,y=at(cr(li),.14+k*.145);q+=brush([(x,y),(x+x*.05,y+7),(x+x*.13,y+14)],7,.05,.8)
    if strizza:
        for P in([(1.02,-.02),(1.24,-.1),(1.42,-.3)],[(1.02,.06),(1.26,.08),(1.46,.0)],[(.98,.16),(1.2,.28),(1.4,.3)]):q+=brush(f(P),7,.05,.7)
        q+=brush(f([(-.7,.5),(0,.62),(.7,.42)]),7,.35,.4)
    return q+brush(f([(-.7,.86),(0,1.02),(.66,.84)]),5,.4,.45)+'</g>'
