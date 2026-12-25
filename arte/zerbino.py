# lo zerbino steso davanti alla porta: lo stesso cocco e la stessa scritta di quello che Sgrinfio teneva sotto il braccio
exec(open('sgrinfio.py').read().replace("if __name__=='__main__':","if 0:"))
r=random.Random(12);LU2=(.5,.62)
def P2(u,v):   # u,v in 0..1 sul tappeto, visto da davanti e un po' dall'alto; l'orlo ondeggia appena
    k=1/(1+.42*(1-v));x=600+(u-.5)*860*k+4*math.sin(v*9);y=760-300*(1-v)*k*1.02+5*math.sin(u*7+1);return x,y
SE_=[];W_,G_=.125,.045
for n,ch in enumerate('SALVE'):
    for P in LET[ch]:
        x0=.5+(n-2)*(W_+G_)-W_/2
        for p,q in zip(P,P[1:]):SE_.append(((x0+p[0]*W_)*860,(.24+p[1]*.52)*380,(x0+q[0]*W_)*860,(.24+q[1]*.52)*380))
B=[P2(u/30,0) for u in range(31)]+[P2(1,v/12) for v in range(1,13)]+[P2(1-u/30,1) for u in range(1,31)]+[P2(0,1-v/12) for v in range(1,12)]
o=f'<path d="{path([(x+10,y+26) for x,y in B])}" fill="#0a0614" opacity=".7" filter="url(#b1)"/><path d="{path([(x,y+14) for x,y in B])}" fill="{INK}" stroke="{INK}" stroke-width="22" stroke-linejoin="round"/><path d="{path([(x,y+13) for x,y in B])}" fill="#3a3242"/><path d="{path(B)}" fill="#7a4c2c"/>'
L=[]
for _ in range(15000):
    u,v=r.random(),r.random();x,y=P2(u,v);d=min(ds(u*860,v*380,s_) for s_ in SE_);e=min(u*860,(1-u)*860,v*380,(1-v)*380);w=d<16+r.uniform(-2,2) or 26<e+r.uniform(-2,2)<40
    us=math.exp(-((u-.46)/.2)**2-((v-.6)/.3)**2);l=.60-.22*(u-.3)+.12*v+r.gauss(0,.13)-.10*us+(.12 if e<8 else 0);c=tinta(CV if w and r.random()>.10+.38*us else CC,max(0,min(1,l)))
    h=r.uniform(9,17)*(.7+.4*v);dx=r.uniform(-3,3);L.append((v,f'<path d="M{x:.1f} {y+2:.1f}l{dx:.1f} {-h:.1f}" stroke="{c}" stroke-width="{r.uniform(2.6,4.6):.1f}" stroke-linecap="round"/>'+(f'<path d="M{x+3:.1f} {y+3:.1f}l{dx:.1f} {-h*.7:.1f}" stroke="{INK}" stroke-width="1.8" stroke-linecap="round" opacity=".6"/>' if r.random()<.16 and not w else '')))
o+=''.join(q for v,q in sorted(L,key=lambda k:k[0]))
for _ in range(420):   # frangia davanti: le setole che escono dal bordo
    u=r.random();x,y=P2(u,1);o+=f'<path d="M{x:.1f} {y-4:.1f}l{r.uniform(-3,3):.1f} {r.uniform(6,14):.1f}" stroke="{tinta(CC,max(0,min(1,r.gauss(.42,.14))))}" stroke-width="{r.uniform(2.4,4):.1f}" stroke-linecap="round"/>'
open('strati/zerbino.svg','w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 1200" width="1200" height="1200"><defs>{DEF}</defs>{o}</svg>')
