# strumenti da disegno: curve, pennellate a china con spessore variabile, tratteggio
import math,random
INK='#120c14'
def cr(P,closed=False,n=14):
    if len(P)<3 and not closed:
        (a,b),(c,d)=P[0],P[-1];return [(a+(c-a)*i/n,b+(d-b)*i/n) for i in range(n+1)]
    o=[];N=len(P);R=range(N) if closed else range(N-1)
    for i in R:
        g=lambda k:P[k%N] if closed else P[max(0,min(N-1,k))]
        p0,p1,p2,p3=g(i-1),g(i),g(i+1),g(i+2)
        for s in range(n):
            t=s/n;o.append(tuple(.5*((2*p1[k])+(-p0[k]+p2[k])*t+(2*p0[k]-5*p1[k]+4*p2[k]-p3[k])*t*t+(-p0[k]+3*p1[k]-3*p2[k]+p3[k])*t**3) for k in(0,1)))
    if not closed:o.append(P[-1])
    return o
def path(Q,z=True):return 'M'+'L'.join(f'{x:.1f} {y:.1f}' for x,y in Q)+('Z' if z else '')
def shape(P,fill,extra='',closed=True):return f'<path d="{path(cr(P,closed))}" fill="{fill}" {extra}/>'
def brush(P,w,a=.25,b=.25,c=INK,op=1,j=.06,closed=False,mn=.08):
    Q=cr(P,closed);N=len(Q);L=[];R=[];f=random.uniform(0,9)
    for i,(x,y) in enumerate(Q):
        u=Q[min(N-1,i+1)];v=Q[max(0,i-1)]
        if closed:u=Q[(i+1)%N];v=Q[i-1]
        dx,dy=u[0]-v[0],u[1]-v[1];d=math.hypot(dx,dy) or 1;t=i/(N-1)
        k=1 if closed else min(1,(t/a if a else 1),((1-t)/b if b else 1));k=mn+(1-mn)*math.sin(k*math.pi/2)
        if closed:k=.72+.28*math.sin(t*6.283*2+f)
        h=w/2*k*(1+j*math.sin(i*1.7+f)+j*math.sin(i*.6+f*2));L.append((x-dy/d*h,y+dx/d*h));R.append((x+dy/d*h,y-dx/d*h))
    if closed:return f'<path d="{path(L)}{path(R[::-1])}" fill="{c}" fill-rule="evenodd" opacity="{op}"/>'
    return f'<path d="{path(L+R[::-1])}" fill="{c}" opacity="{op}"/>'
def at(Q,t):
    i=t*(len(Q)-1);k=int(i);k=min(k,len(Q)-2);f=i-k;return (Q[k][0]+(Q[k+1][0]-Q[k][0])*f,Q[k][1]+(Q[k+1][1]-Q[k][1])*f)
def hatch(A,B,n,w=4,bow=.12,c=INK,op=1,lo=.55,hi=1.0,a=.1,b=.8,t0=0,t1=1):
    A,B=cr(A),cr(B);o=''
    for i in range(n):
        t=t0+(t1-t0)*(i+random.uniform(-.2,.2))/max(1,n-1);t=max(0,min(1,t));p=at(A,t);q=at(B,t);k=random.uniform(lo,hi)
        q=(p[0]+(q[0]-p[0])*k,p[1]+(q[1]-p[1])*k);m=((p[0]+q[0])/2-(q[1]-p[1])*bow,(p[1]+q[1])/2+(q[0]-p[0])*bow)
        o+=brush([p,m,q],w*random.uniform(.75,1.15),a,b,c,op)
    return o
def dots(cx,cy,rx,ry,n,r0,r1,c,op=1,rot=0):
    o='';s,k=math.sin(math.radians(rot)),math.cos(math.radians(rot))
    for _ in range(n):
        a=random.uniform(0,6.283);d=math.sqrt(random.random());x=math.cos(a)*d*rx;y=math.sin(a)*d*ry;r=random.uniform(r0,r1)
        o+=f'<ellipse cx="{cx+x*k-y*s:.1f}" cy="{cy+x*s+y*k:.1f}" rx="{r:.1f}" ry="{r*random.uniform(.6,1):.1f}" fill="{c}" opacity="{op}"/>'
    return o

def occhio(cx,cy,a,h,rot,ir,c1,c2,look,flip=1,spess=1,i=0,pal=('#8d9c3c','#b7c353')):
    f=lambda L:[(x*a*flip,y*h) for x,y in L]
    top=f([(-1,.12),(-.62,-.1),(-.1,-.17),(.45,-.14),(1.02,.0)]);bot=f([(1.02,.0),(.6,.46),(.02,.62),(-.55,.46),(-1,.12)]);cre=f([(-1.14,-.16),(-.66,-.92),(-.05,-1.12),(.56,-.96),(1.2,-.3)])
    E=cr(top)+cr(bot);x,y=look;r=f'<g transform="translate({cx} {cy}) rotate({rot})">'
    r+=f'<path d="{path(cr(cre)+cr(top)[::-1])}" fill="{pal[0]}"/>'+shape(f([(-.7,-.8),(-.05,-1.0),(.5,-.86),(.1,-.7),(-.4,-.62)]),pal[1])
    r+=f'<path d="{path(cr(cre)+cr(top)[::-1])}" fill="none"/>'+hatch(f([(.2,-.3),(.6,-.24),(1.0,-.06)]),f([(.05,-.8),(.5,-.8),(1.0,-.36)]),8,4,.05,lo=.6,hi=.95)
    r+=f'<clipPath id="o{i}"><path d="{path(E)}"/></clipPath><g clip-path="url(#o{i})"><path d="{path(E)}" fill="#d9cc98"/><ellipse cx="{a*.75*flip}" cy="{h*.1}" rx="{a*.45}" ry="{h}" fill="#8f6a58" opacity=".55" filter="url(#b1)"/>'
    for s in range(9):
        q=random.uniform(-.35,.45)*h;k=random.choice((-1,1));r+=brush([(k*a*.98,q*.5),(k*a*.78,q),(k*a*.6,q*1.1+random.uniform(-6,6))],3.2,.1,.8,'#a83a2a',.8)
    r+=f'<circle cx="{x}" cy="{y}" r="{ir+6}" fill="{INK}"/><circle cx="{x}" cy="{y}" r="{ir}" fill="{c2}"/><path d="M{x-ir} {y+2}A{ir} {ir} 0 0 0 {x+ir} {y+2}Q{x} {y+ir*.2} {x-ir} {y+2}Z" fill="{c1}"/>'
    for k in range(30):
        g=k/30*6.283+random.uniform(-.06,.06);r+=brush([(x+math.cos(g)*ir*.98,y+math.sin(g)*ir*.98),(x+math.cos(g)*ir*random.uniform(.55,.72),y+math.sin(g)*ir*random.uniform(.55,.72))],4,.02,.9,INK if k%3 else '#f3e3a4',.8)
    r+=f'<ellipse cx="{x}" cy="{y}" rx="{ir*.36}" ry="{ir*.46}" fill="#08050a"/><path d="{path(cr(top)+[(a*1.1*flip,h*.12),(0,-h*.12),(-a*1.1*flip,h*.24)])}" fill="#1a1016" opacity=".62"/><ellipse cx="{x-ir*.36}" cy="{y-ir*.2}" rx="{ir*.17}" ry="{ir*.13}" fill="#fffbe6"/><circle cx="{x+ir*.34}" cy="{y+ir*.4}" r="{ir*.07}" fill="#fffbe6"/></g>'
    r+=brush(top,17*spess,.2,.15)+brush(bot,8*spess,.3,.3)+brush(cre,10*spess,.3,.3)+brush(f([(-1.0,.34),(-.5,.8),(.06,.94),(.62,.76),(1.02,.3)]),7*spess,.4,.4)+brush(f([(-.62,1.06),(.02,1.24),(.6,1.04)]),5*spess,.4,.4)
    return r+'</g>'
