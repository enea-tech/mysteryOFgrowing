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
