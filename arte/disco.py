# il disco di DJ Micelio: stesso vinile del cappello, piatto, visto di tre quarti, con l'orlo che cola
import re
T=open('micelio.py').read();exec(T[:T.index('# ciocca di micelio')])
random.seed(5);nt,na=60,150;T_,A=np.meshgrid(np.linspace(0,1,nt+1),np.linspace(0,2*math.pi,na+1),indexing='ij')
RR=500*T_*(1+.012*np.sin(3*A+1)+.01*np.sin(7*A)*T_**4);HH=16*np.exp(-(T_/.2)**2)-(26*np.sin(2*A+.4)+12*np.sin(5*A))*T_**4-30*T_**9
D=Giro(RR,HH,rot(-58,0,-14),(600,560))
if D.N[nt//2,na//4,2]<0:D.N=-D.N
VIN=('#6f5b8a','#2c1f39','#0b060f');ETI=('#ffb27a','#cf4a3a','#5a1830')
def col(t,a):return (ETI,.12) if t<.33 else (VIN,(math.sin(t*126)*.05 if .36<t<.93 else 0)-.40)
def bri(c,t,a,k,m):return c if t<.33 else mix(c,'#dcc2f6',min(.85,k**46*max(0,float(m@LU)+.3)*.62*(1+.35*math.sin(t*126))))
C=[D.g(nt,q) for q in range(0,na,2)];giu=[(x,y+34) for x,y in C]
o=f'<path d="{path(giu)}" fill="{INK}" stroke="{INK}" stroke-width="46" stroke-linejoin="round"/><path d="{path(C)}" fill="{INK}" stroke="{INK}" stroke-width="46" stroke-linejoin="round"/>'
for x,l,w in((330,150,46),(420,86,34),(690,176,50),(790,90,34),(930,70,30)):   # colature: nascono dall'orlo e si gonfiano in fondo
    y=max(q[1] for q in C if abs(q[0]-x)<30)+20;L=[];R=[]
    for i in range(25):
        d=l*i/24;h=w*(.34+1.3*math.exp(-d/(l*.16))+.3*math.exp(-((d-l*.85)/(l*.17))**2))*(1 if d<l*.88 else math.sqrt(max(0,1-((d-l*.88)/(l*.12))**2)));L.append((x-h,y+d-(16 if i==0 else 0)));R.append((x+h,y+d-(16 if i==0 else 0)))
    o+=f'<path d="{path(L+R[::-1])}" fill="#0d0711" stroke="{INK}" stroke-width="20" stroke-linejoin="round"/>'+brush([(x-w*.12,y+l*.3),(x-w*.1,y+l*.6),(x-w*.2,y+l*.84)],w*.24,.3,.35,'#a58fc0')
o+=D.disegna(col,None,bri)
for t in[.40+.075*k for k in range(8)]:
    a=random.uniform(0,1)
    while a<6.2:l=random.uniform(.7,1.7);o+=brush([D.p(t,a+l*q/10) for q in range(11)],8,.3,.3,INK,.85);a+=l+random.uniform(.1,.4)
o+=brush([D.g(nt-.6,q) for q in range(int(na*.06),int(na*.46),3)],9,.3,.3,'#8f77ad',.9)
o+=''.join(brush([D.p(.335,q/20*6.283),D.p(.335,(q+.5)/20*6.283),D.p(.335,(q+1.05)/20*6.283)],15,.01,.01) for q in range(20))
E_=lambda P,w:brush([D.p(min(.31,math.hypot(x,y)*.0062),math.atan2(y,x)) for x,y in P],w,.12,.2,'#4a1626')
for y_,a_,b_ in((-26,-20,20),(27,-24,24)):o+=E_([(a_+(b_-a_)*q/7,y_+(3 if q%2 else -3)) for q in range(8)],11)
c=D.p(0,0);o+=f'<ellipse cx="{c[0]:.0f}" cy="{c[1]:.0f}" rx="20" ry="17" fill="{INK}"/>'
open('strati/disco.svg','w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 1200" width="1200" height="1200">{o}</svg>')
