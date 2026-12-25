# Bulbo Insonne: bulbo alieno che non dorme da anni, un occhio solo e sbarrato, piantato in una tazza da caffe'
from china import *
FASE=globals().get('FASE',4)   # 0 punta che spunta, 1 dorme, 2 occhio a fessura, 3 sbarrato col fiore in boccio, 4 maturo (vedi bulbo_fasi.py)
random.seed(23+(4-FASE)*17)
VI=('#b088b4','#80548c','#452a55');CA=('#e0b878','#b07e48','#64401f');RA=('#e6dbb4','#b9a57a','#75603f')
G=[('#a9b955','#6d8538','#3c5029'),('#93a94c','#587332','#314526'),('#bcc06a','#84893f','#4e5228')]
mix=lambda a,b,k:'#'+''.join(f'{int(int(a[i:i+2],16)*(1-k)+int(b[i:i+2],16)*k):02x}' for i in(1,3,5))
# ── superficie del bulbo: u da sinistra a destra, v dall'alto in basso. Tutto cio' che ci sta sopra ne segue la curva
PR=cr([(0,60),(-.02,70),(.05,62),(.12,84),(.22,164),(.36,254),(.52,288),(.68,284),(.83,236),(.94,150),(1,70),(1,60)][1:-1],False,12)
def W(v):
    for a,b in zip(PR,PR[1:]):
        if a[0]<=v<=b[0]:return a[1]+(b[1]-a[1])*(v-a[0])/(b[0]-a[0]+1e-9)
    return PR[-1][1]
cx=lambda v:606-26*math.sin(v*3.0)+18*math.sin(v*5.5+.6)
def M(u,v):
    k=math.sin(max(-1,min(1,u))*1.5708);return (cx(v)+k*W(v)*(1+.02*math.sin(v*9+u*3)),318+v*600+(1-abs(k))*20*(v-.35)+7*math.sin(u*5+v*2))
mer=lambda u,a,b,du=0,n=9:[M(u+du*(i/(n-1))**1.5+.012*math.sin(i*1.3+u*20),a+(b-a)*i/(n-1)) for i in range(n)]
LEMBI=[M(.86,-.03),M(.62,-.062),M(.34,-.012),M(.1,-.05),M(-.16,-.072),M(-.42,-.016),M(-.68,-.05),M(-.9,-.03)]
SIL=[M(-1,i/16) for i in range(17)]+[M(1,1-i/16) for i in range(17)]+LEMBI
def nervi(n,u0,u1,v0,v1,pal,w=4,op=.8):
    o=''
    for i in range(n):
        u=random.uniform(u0,u1);a=random.uniform(v0,v0+(v1-v0)*.55);b=min(v1,a+random.uniform(.16,.5)*(v1-v0)+.05);c=random.choice((pal[0],pal[2],pal[2]) if u<.15 else (pal[2],pal[2],INK));o+=brush(mer(u,a,b,random.uniform(-.05,.05)),w*random.uniform(.5,1.2),.3,.6,c,op)
    return o
nid=[0]
def pelle(B,pal,nerv,giu=(7,15),orlo=(),ruv=1):
    # tunica di carta: strappo irregolare a piu' frequenze, bordo che si arriccia, ombra sotto, nervature e grinze
    nid[0]+=1;i=nid[0];Q=[];n=len(B);or_=[];f1,f2=random.uniform(0,6),random.uniform(0,6)
    for k in range(n):
        (a,b),(c,d)=B[k],B[(k+1)%n];e=k in orlo;m=max(3,int(math.hypot((c-a)*290,(d-b)*600)/(7 if e else 14)));seg=[];tacca=0
        for j in range(m):
            t=j/m;z=0
            if e:
                q=k*3+t*3;z=.024*math.sin(q*1.9+f1)+.013*math.sin(q*5.3+f2)+.007*math.sin(q*13+f1*2)+random.gauss(0,.0022)
                if tacca>0:tacca-=1;z-=.03*(tacca+1)/2
                elif random.random()<.03:tacca=3
            dx,dy=(c-a),(d-b);l=math.hypot(dx,dy*2) or 1;p=M(a+dx*t+z*ruv*dy*2/l*1.4,b+dy*t-z*ruv*dx/l);Q.append(p);seg.append(p)
        if e:or_.append(seg)
    p=path(Q);r=f'<path d="{p}" fill="#160b1a" opacity=".62" transform="translate({giu[0]} {giu[1]})" filter="url(#b2)"/><path d="{p}" fill="{pal[1]}" stroke="{INK}" stroke-width="5" stroke-linejoin="round"/><clipPath id="p{i}"><path d="{p}"/></clipPath><g clip-path="url(#p{i})">'
    us=[b[0] for b in B];vs=[b[1] for b in B];a,z,c,d=min(us),max(us),min(vs),max(vs)
    for _ in range(5):
        x,y=M(random.uniform(a,z),random.uniform(c,d));r+=f'<ellipse cx="{x:.0f}" cy="{y:.0f}" rx="{random.uniform(20,46):.0f}" ry="{random.uniform(50,110):.0f}" fill="{random.choice((pal[0],pal[2],VI[1]))}" opacity=".4" filter="url(#b1)"/>'
    r+=nervi(nerv,a,z,c,d,pal,5,.9)
    for _ in range(int(nerv*.5)):   # nervature di traverso, a rete
        u=random.uniform(a,z);v=random.uniform(c,d);w=random.uniform(.03,.07);r+=brush([M(u,v),M(u+w*.5,v+random.uniform(-.008,.012)),M(u+w,v+random.uniform(-.012,.012))],3,.3,.5,pal[2],.7)
    r+='</g>'
    for seg in or_:
        # lembo arricciato solo a tratti, mai lungo tutto il bordo
        T=[(x-giu[0]*.5,y-giu[1]*.35) for x,y in seg];z=0
        while z<len(T)-8:
            m=random.randint(7,16);t=T[z:z+m:2]
            if len(t)>3:r+=brush(t,random.uniform(8,15),.45,.45,mix(pal[0],'#ffffff',.18),.95,.12)+brush([(x-giu[0]*.55,y-giu[1]*.4) for x,y in t],3.5,.4,.4,INK,.75)
            z+=m+random.randint(3,9)
    return r
# ── foglie a nastro, spettinate ──
def nastro(x,y,L,rot,w,pal,bend=0,onda=0,secca=0,piega=None,ink=8):
    a=math.radians(rot);S=[(x,y)];n=30;f=random.uniform(0,6)
    for i in range(n):
        t=(i+1)/n;g=a+math.radians(bend)*t**1.5+onda*math.sin(t*7+f)*t
        if piega and t>piega[0]:g+=math.radians(piega[1])*min(1,(t-piega[0])*9)
        S.append((S[-1][0]+math.cos(g)*L/n,S[-1][1]+math.sin(g)*L/n))
    U=[];D=[]
    for i,(p,q) in enumerate(S):
        u=S[min(n,i+1)];v=S[max(0,i-1)];dx,dy=u[0]-v[0],u[1]-v[1];d=math.hypot(dx,dy) or 1;t=i/n;h=w/2*(.62+.6*math.sin(min(1,t*1.7)*1.57)*.65)*(1-t**3.2)*(1+.07*math.sin(t*17+f))
        U.append((p+dy/d*h,q-dx/d*h));D.append((p-dy/d*h,q+dx/d*h))
    A,B=(U,D) if U[n//2][0]+U[n//2][1]<D[n//2][0]+D[n//2][1] else (D,U);nid[0]+=1;i=nid[0];p=path(U+D[::-1])
    o=f'<path d="{p}" fill="{INK}" stroke="{INK}" stroke-width="{ink}" stroke-linejoin="round"/><clipPath id="n{i}"><path d="{p}"/></clipPath><g clip-path="url(#n{i})"><path d="{p}" fill="{pal[1]}"/><path d="{path(A+S[::-1])}" fill="{pal[0]}" opacity=".9"/><path d="{path([at(B,.0),at(B,.25),at(B,.5),at(B,.8),at(S,.75),at(S,.3),at(S,0)])}" fill="{pal[2]}" opacity=".7"/>'
    lung=lambda f,a,b:[(S[int(a+(b-a)*k/7)][0]+(U[int(a+(b-a)*k/7)][0]-S[int(a+(b-a)*k/7)][0])*f,S[int(a+(b-a)*k/7)][1]+(U[int(a+(b-a)*k/7)][1]-S[int(a+(b-a)*k/7)][1])*f) for k in range(8)]
    for k in range(15 if w>30 else 7):f_=random.uniform(-.88,.88);a_=random.randint(0,14);o+=brush(lung(f_,a_,random.randint(a_+8,n)),max(2,w*random.uniform(.05,.1)),.2,.7,random.choice((INK,pal[2],pal[2],mix(pal[0],'#ffffff',.25))) if k%3 else mix(pal[2],INK,.5),.8)
    if L>200:
        for k in range(16):f_=random.uniform(-.95,.95);o+=brush(lung(f_,0,int(n*random.uniform(.2,.42))),w*.2,.02,.9,random.choice(('#8a6a92','#a98bb0','#c3c79a')),.6)
    if secca:
        for k in range(12):f_=random.uniform(-.95,.95);o+=brush(lung(f_,int(n*random.uniform(.55,.78)),n),w*.2,.7,.1,random.choice(('#b98a4a','#8a5c30','#d2ad68')),.75)
    return o+brush(lung(0,0,n),max(4,w*.09),.05,.7)+'</g>'
o=[]
# foglie: nascono tutte dentro il collo, quelle esterne dietro e quelle centrali davanti
FO=[(576,344,420,-122,50,G[1],-54,.16,1),(636,344,318,-60,48,G[1],58,.14,1),(594,344,330,-103,50,G[1],-14,.24,1),(622,344,300,-74,46,G[1],22,.24,0),(566,340,300,-138,42,G[1],-92,.12,1)]
if FASE<4:FO=[[(590,350,250,-99,46,G[1],-14,.1,0)],[(584,344,300,-118,48,G[1],-44,.12,0),(630,344,270,-62,46,G[1],40,.12,0)],[(580,344,350,-122,48,G[1],-52,.14,1),(632,344,330,-60,46,G[1],54,.14,0),(612,344,320,-80,44,G[1],14,.2,0)],[(576,344,390,-123,50,G[1],-54,.16,1),(634,344,330,-58,48,G[1],60,.14,1),(596,344,340,-102,48,G[1],-14,.22,0)]][FASE]
for a in FO:o.append(nastro(*a))
# il fiore che dorme, appeso al suo gambo
ST=[None,None,[(616,410),(636,290),(664,196)],[(618,410),(660,264),(736,168),(824,132)],0][FASE] or [(618,410),(668,262),(800,150),(916,142),(972,214)]
if FASE>1:o.append(brush(ST,40,.01,.05,mn=.7)+brush(ST,25,.01,.05,'#6d8538',mn=.7)+brush([(x-5,y-5) for x,y in ST],8,.05,.2,'#b3c263')+brush([(x+6,y+5) for x,y in ST],7,.05,.2,'#3c5029')+hatch([(x+11,y+7) for x,y in ST],[(x-2,y) for x,y in ST],30,4,.1))
def petalo(P,c,l,s):
    nid[0]+=1;i=nid[0];Q=cr(P,True);d=f'<path d="{path(Q)}" fill="{c}" stroke="{INK}" stroke-width="9" stroke-linejoin="round"/><clipPath id="pe{i}"><path d="{path(Q)}"/></clipPath><g clip-path="url(#pe{i})">'
    x0,x1=min(p[0] for p in P),max(p[0] for p in P);y0,y1=min(p[1] for p in P),max(p[1] for p in P)
    d+=shape([(x0+(x1-x0)*.62,y0),(x0+(x1-x0)*.72,(y0+y1)/2),(x0+(x1-x0)*.55,y1),(x1+9,y1),(x1+9,y0)],s,'opacity=".75"')
    for k in range(11):
        t=(k+.5)/11;xm=x0+(x1-x0)*t;d+=brush([((x0+x1)/2+(xm-(x0+x1)/2)*.35,y0+6),(xm,(y0+y1)/2),((x0+x1)/2+(xm-(x0+x1)/2)*.6,y1-random.uniform(4,40))],random.uniform(2.5,5),.2,.7,random.choice((l,s,s)),.8)
    return d+'</g>'
if FASE==4:
    fi='<g transform="translate(978 214) rotate(9)">'
    fi+=petalo([(-20,4),(-66,60),(-78,130),(-52,196),(-22,150),(-10,60)],'#7a4a86','#b088b4','#40264e')+petalo([(20,4),(66,58),(80,124),(60,190),(26,150),(12,60)],'#6a3f77','#96699d','#351f43')
    fi+=petalo([(0,-6),(-40,30),(-58,96),(-44,156),(-12,206),(4,214),(24,200),(48,150),(56,90),(38,28)],'#96649e','#cfa6cc','#553263')
    fi+=petalo([(-26,-20),(-44,16),(-34,44),(-16,30),(0,52),(16,30),(36,42),(44,14),(24,-20),(0,-28)],'#6d8538','#b3c263','#3c5029')
    fi+=shape([(-36,104),(0,86),(38,102),(30,130),(0,142),(-28,130)],'#7d4f88')+brush([(-40,108),(-20,126),(2,132),(24,125),(42,106)],11,.2,.2)+''.join(brush([(x,y),(x+a,y+b)],7,.02,.7) for x,y,a,b in((-30,118,-11,13),(-12,129,-5,17),(8,131,3,18),(28,121,10,14)))+brush([(-34,96),(0,80),(36,94)],5,.4,.4)+brush([(-14,168),(2,172),(16,165)],7,.3,.3)+'</g>'
    o.append(fi)
    for a in((572,346,390,-130,54,G[2],-98,.14,1),(642,346,262,-46,50,G[2],96,.14,1),(588,346,360,-112,58,G[0],-58,.2,0),(622,346,310,-76,56,G[0],30,.24,1)):o.append(nastro(*a))
    o.append(nastro(604,350,310,-92,52,G[0],-8,.12,1,(.52,112)))
else:
    # il boccio: prima tutto verde e stretto, poi il viola preme per uscire
    if FASE>1:
        x,y=ST[-1];g,z=((-160,.66),(-108,1.0))[FASE-2];o.append(f'<g transform="translate({x} {y}) rotate({g}) scale({z})">'+petalo([(-14,0),(-46,44),(-48,98),(-24,150),(-10,120),(-8,50)],'#7a4a86','#b088b4','#40264e')+petalo([(14,0),(44,44),(46,96),(26,152),(10,120),(8,50)],'#6a3f77','#96699d','#351f43')+petalo([(0,-6),(-30,40),(-36,92),(-16,152),(4,178),(20,150),(34,90),(28,38)],'#96649e','#cfa6cc','#553263')+(petalo([(-24,-20),(-46,18),(-44,74),(-20,132),(-9,88),(3,146),(14,86),(26,126),(45,70),(44,16),(24,-20),(0,-28)],'#6d8538','#b3c263','#3c5029') if FASE==3 else petalo([(-24,-20),(-48,22),(-50,90),(-30,150),(-12,128),(3,170),(16,126),(32,146),(50,86),(46,18),(24,-20),(0,-28)],'#7a9040','#bccb6c','#46592e'))+'</g>')
    for a in[[(612,346,215,-76,44,G[0],18,.1,0)],[(602,346,340,-96,54,G[0],-12,.14,0),(616,346,220,-78,44,G[2],24,.12,0)],[(574,346,300,-132,48,G[2],-80,.12,0),(638,346,250,-48,46,G[2],84,.12,0),(596,346,350,-104,56,G[0],-26,.16,0)],[(572,346,380,-130,54,G[2],-94,.14,1),(642,346,270,-46,50,G[2],94,.14,1),(588,346,360,-111,58,G[0],-50,.2,0),(618,346,320,-80,56,G[0],22,.22,0)]][FASE]:o.append(nastro(*a))
# ── bulbo ──
S_=path(cr(SIL,True,4));o.append(f'<path d="{S_}" fill="{VI[1]}"/><clipPath id="bu"><path d="{S_}"/></clipPath><g clip-path="url(#bu)">')
o.append('<ellipse cx="470" cy="560" rx="150" ry="230" fill="#b98fbc" opacity=".75" filter="url(#b3)"/><ellipse cx="850" cy="690" rx="150" ry="330" fill="#331d42" opacity=".9" filter="url(#b3)"/><ellipse cx="620" cy="930" rx="330" ry="90" fill="#2a1737" opacity=".85" filter="url(#b3)"/>')
o.append(nervi(210,-1,1,0,1,VI,6,.85))
for u in(-.5,-.36,-.2,.16,.34,.5) if FASE!=1 else():o.append(brush(mer(u,.6 if abs(u)<.4 else .2,.99,random.uniform(-.06,.06)),11,.5,.3,INK,.7)+brush([(x-7,y) for x,y in mer(u,.64 if abs(u)<.4 else .24,.96)],6,.5,.4,VI[0],.6))
o.append(hatch([M(.97,i/8) for i in range(2,9)],[M(.52,.02+i/8) for i in range(2,9)],30,5,.06,lo=.2,hi=.6)+hatch([M(-.98,i/8) for i in range(4,9)],[M(-.72,.02+i/8) for i in range(4,9)],22,5,-.06,lo=.3,hi=.8))
# occhiaie: pelle livida attorno all'occhio
o.append(f'<ellipse cx="596" cy="700" rx="196" ry="108" fill="#3d2347" opacity="{(0,.2,.45,.7,.8)[FASE]}" filter="url(#b3)"/><ellipse cx="596" cy="716" rx="150" ry="58" fill="#7a3a58" opacity="{(0,.1,.3,.5,.55)[FASE]}" filter="url(#b3)"/>')
o.append('</g>')
# ── occhio ──
def occhione(cx_,cy,a,h,ir,ap=1,borse=4):
    f=lambda L:[(cx_+x*a,cy+y*h) for x,y in L]
    top=f([(x,c+(y-c)*ap) for x,y,c in((-1.02,.2,.2 if ap else .02),(-.72,-.34,.4 if ap else .42),(-.3,-.62,.52 if ap else .66),(.12,-.6,.54 if ap else .68),(.6,-.34,.42 if ap else .46),(1.0,.12,.12 if ap else -.02))]);bot=f([(1.0,.08),(.72,.5*(.8+.2*ap)),(.2,.76*(.8+.2*ap)),(-.3,.74*(.8+.2*ap)),(-.76,.52*(.8+.2*ap)),(-1.02,.2)]);E=cr(top)+cr(bot);r=''
    # palpebra gonfia sopra e borse sotto
    lid=f([(-1.2,.18),(-1.02,-.44),(-.5,-.98),(.1,-1.02),(.74,-.72),(1.16,-.16),(1.22,.16)]);r+=f'<path d="{path(cr(lid)+cr(top)[::-1])}" fill="#96699d"/>'+hatch(top,lid,34,4,.06,lo=.25 if ap>.5 else .1,hi=.62 if ap>.5 else .3)
    r+=brush(lid,11,.25,.25)+brush(f([(-.9,-.42),(-.44,-.82),(.1,-.84),(.66,-.56),(1.0,-.14)]),6,.4,.4)
    if ap<.5:   # palpebra calata: pieghe e capillari
        for d,w in((.0 if ap else .12,6),(-.26,5),(-.5,5)):r+=brush(f([(-.86+abs(d)*.2,.12+d*.5),(-.34,-.06+d),(.14,-.08+d),(.72-abs(d)*.2,.08+d*.6)]),w,.4,.45)
        for _ in range(9):
            x=random.uniform(-.7,.7);y=random.uniform(-.5,.1);p=[(x,y)]
            for _ in range(4):x+=random.uniform(-.07,.07);y+=random.uniform(.04,.1);p.append((x,y))
            r+=brush(f(p),4,.2,.6,'#7a2f4e',.7)
    if ap==0:
        r=f'<ellipse cx="{cx_}" cy="{cy+h*1.0:.0f}" rx="{a*.95:.0f}" ry="{h*.62:.0f}" fill="#a884b0" opacity=".9" filter="url(#b1)"/>'+r+brush(top,26,.12,.12)
        for t,l in((.1,44),(.26,54),(.42,60),(.58,60),(.74,54),(.9,44)):p=at(cr(top),t);k=(p[0]-cx_)*.0052*l;r+=brush([p,(p[0]+k*.35,p[1]+l*.6),(p[0]+k,p[1]+l*.86)],15,.02,.85)
        for q in(((-1.1,.2),(-1.32,.16),(-1.5,.02)),((-1.08,.32),(-1.3,.42),(-1.5,.42)),((1.08,.14),(1.28,.1),(1.44,-.02)),((1.06,.26),(1.28,.36),(1.46,.36))):r+=brush(f(q),7,.05,.7)
        return r
    r+=f'<clipPath id="oc"><path d="{path(E)}"/></clipPath><g clip-path="url(#oc)"><path d="{path(E)}" fill="#e2d5a8"/><ellipse cx="{cx_+a*.8}" cy="{cy+h*.1}" rx="{a*.5}" ry="{h}" fill="#a8604e" opacity=".6" filter="url(#b1)"/><ellipse cx="{cx_-a*.92}" cy="{cy+h*.2}" rx="{a*.34}" ry="{h*.6}" fill="#b0664e" opacity=".6" filter="url(#b1)"/>'
    x,y=cx_+4,cy+2
    def vena(p,g,l,w,d=0):
        q=[p];s=''
        for i in range(5):g+=random.uniform(-.42,.42);p=(p[0]+math.cos(g)*l/5,p[1]+math.sin(g)*l/5);q.append(p)
        if d<2:
            for k in(2,3):
                if random.random()<.8:s+=vena(q[k],g+random.choice((-.75,.75)),l*.5,w*.62,d+1)
        return s+brush(q,w,.05,.8,'#a5281f',.9)
    for i in range(17):
        g=i/17*6.283+random.uniform(-.12,.12);p=(cx_+math.cos(g)*a*1.0,cy+math.sin(g)*h*.72);r+=vena(p,math.atan2(y-p[1],x-p[0]),a*random.uniform(.3,.5),7)
    r+=f'<circle cx="{x}" cy="{y}" r="{ir+9}" fill="{INK}"/><circle cx="{x}" cy="{y}" r="{ir}" fill="#8aa23a"/><circle cx="{x}" cy="{y+ir*.2}" r="{ir*.72}" fill="#c9d65a" opacity=".85" filter="url(#b1)"/>'
    for k in range(64):
        g=k/64*6.283+random.uniform(-.05,.05);q=random.uniform(.38,.7);r+=brush([(x+math.cos(g)*ir*.99,y+math.sin(g)*ir*.99),(x+math.cos(g+.06)*ir*(q+1)/2,y+math.sin(g+.06)*ir*(q+1)/2),(x+math.cos(g)*ir*q,y+math.sin(g)*ir*q)],5,.02,.9,('#2c3a16','#eef0a0','#4f6420')[k%3],.85)
    r+=f'<circle cx="{x}" cy="{y}" r="{ir*.27}" fill="#0b070d"/><path d="{path(cr(top)+[(cx_+a*1.1,cy+h*.1),(cx_+a*.5,cy-h*.26),(cx_,cy-h*.42),(cx_-a*.5,cy-h*.3),(cx_-a*1.1,cy+h*.3)])}" fill="#1a0f1e" opacity=".55" filter="url(#b0)"/>'
    r+=shape([(x-ir*.62,y-ir*.36),(x-ir*.4,y-ir*.62),(x-ir*.16,y-ir*.6),(x-ir*.24,y-ir*.34),(x-ir*.5,y-ir*.2)],'#fffbe6')+f'<circle cx="{x+ir*.46}" cy="{y+ir*.44}" r="{ir*.09}" fill="#fffbe6"/></g>'
    r+=brush(top,22,.15,.15)+brush(bot,12,.2,.2)
    for k,(d,w) in enumerate(((.96,9),(1.16,8),(1.38,7),(1.6,5))[:borse]):
        s=1-.08*k;r+=brush(f([(-1.0*s,.3+.1*k),(-.6*s,d-.1),(-.05,d+.04),(.52*s,d-.1),(.98*s,.24+.12*k)]),w,.35,.4)
    r+=hatch(f([(-.7,.62),(-.1,.86),(.6,.64)]),f([(-.72,.9),(-.1,1.14),(.62,.92)]),26,4,.05,lo=.4,hi=.95)
    # ciglia rade e rughe d'espressione
    for t,l in((.18,26),(.3,34),(.44,36),(.58,34),(.72,30),(.86,24)):
        p=at(cr(top),t);g=math.atan2(p[1]-cy-30,p[0]-cx_);r+=brush([p,(p[0]+math.cos(g)*l*.6,p[1]+math.sin(g)*l*.6-4),(p[0]+math.cos(g+.25)*l,p[1]+math.sin(g+.25)*l-6)],10,.02,.85)
    for q in((-1,(-1.06,.16),(-1.3,.06),(-1.52,-.16)),(-1,(-1.06,.24),(-1.34,.3),(-1.6,.24)),(-1,(-1.0,.34),(-1.26,.54),(-1.5,.62)),(1,(1.06,.1),(1.28,.04),(1.46,-.14)),(1,(1.06,.18),(1.32,.26),(1.52,.22)),(1,(1.0,.3),(1.24,.52),(1.44,.62))):r+=brush(f(q[1:]),8,.05,.7)
    return r
# tuniche: prima quelle dietro all'occhio
BU=(0,.2,.1,.04,0)[FASE]
if FASE==0:o.append(pelle([(-1,-.02),(-.2,-.03),(-.34,.06),(-.12,.17),(.02,.3),(.16,.15),(.3,.05),(.16,-.03),(1,-.02),(1,1),(-1,1)],CA,90,(4,8),(1,2,3,4,5,6)))
if FASE:o.append(pelle([(-.86,.7),(-.42,.72),(-.3,.8),(-.1,.83),(.12,.88),(.1,1),(-1,1)],('#a57bab','#74497f','#3c2249'),40,(4,-12),(0,1,2,3))+pelle([(u+(BU if u>-1 else 0),v) for u,v in((-1,.17),(-.62,.15),(-.42,.2),(-.5,.3),(-.62,.42),(-.58,.56),(-.66,.68),(-.84,.8),(-1,.95))],CA,64,(10,7),(0,1,2,3,4,5,6)))
if FASE:o.append(pelle([(u-(BU if u<1 else 0),v) for u,v in((1,.14),(.66,.12),(.44,.17),(.52,.27),(.66,.4),(.62,.58),(.7,.7),(.54,.83),(.62,.95),(1,1))],('#cda06a','#966840','#553322'),64,(-8,9),(0,1,2,3,4,5,6,7)))
o.append(f'<g clip-path="url(#bu)"><ellipse cx="608" cy="296" rx="120" ry="62" fill="#a3ab62" opacity=".85" filter="url(#b3)"/>'+''.join(brush(mer(u,-.03,random.uniform(.2,.34),random.uniform(-.03,.03)),random.uniform(6,11),.1,.75,INK,.85)+brush([(x-7,y+4) for x,y in mer(u,-.02,.24)],6,.1,.8,'#cfc0a6' if u<.1 else VI[0],.6) for u in(-.78,-.52,-.3,-.06,.18,.42,.68))+hatch([M(.98,i/40-.02) for i in range(0,6)],[M(.3,i/40-.01) for i in range(0,6)],10,6,.06,lo=.4,hi=.9)+'</g>')
o.append(brush(SIL[:17],20,.02,.02)+brush(SIL[17:34],24,.02,.02)+brush([SIL[33]]+LEMBI+[SIL[0]],15,.02,.02))
# fronte corrugata
for d in((.0,1),(-.034,.8),(-.066,.55))[:(0,1,2,3,3)[FASE]]:o.append(brush([M(-.36*d[1],.292+d[0]),M(-.18*d[1],.268+d[0]),M(.0,.288+d[0]),M(.2*d[1],.262+d[0]),M(.4*d[1],.286+d[0])],8,.4,.4))
if FASE:o.append(occhione(592,618,166,132,62,(0,0,.4,1,1)[FASE],(0,1,2,3,4)[FASE]))
# naso no; bocca: denti stretti dal nervoso
if FASE>2:
    bo=[(506,838),(540,812),(578,806),(616,812),(660,802),(704,826),(684,840),(650,846),(606,848),(560,846),(528,850)]
    o.append(shape([(520,862),(566,868),(616,872),(668,862),(690,846),(680,874),(620,890),(550,884)],'#9c6a94')+shape(bo,'#1a0c14'))
    o.append(f'<clipPath id="bc"><path d="{path(cr(bo,True))}"/></clipPath><g clip-path="url(#bc)">'+''.join(shape([(x,y),(x+w*.5,y-3),(x+w,y),(x+w-2,y+h*.7),(x+w*.6,y+h),(x+2,y+h*.75)],c,f'stroke="{INK}" stroke-width="5" stroke-linejoin="round"') for x,y,w,h,c in((536,812,25,24,'#cdbb82'),(562,808,30,30,'#d9ca94'),(593,810,24,22,'#c4ae74'),(622,808,31,27,'#d6c68e'),(655,808,22,20,'#b9a269')))+'</g>')
    o.append(brush([(520,860),(566,868),(612,871),(662,862),(696,844)],9,.35,.35)+brush(bo,11,closed=True)+brush([(478,800),(492,826),(484,858),(496,882)],10,.3,.6)+brush([(728,786),(716,814),(726,846),(714,868)],10,.3,.6)+brush([(556,880),(604,892),(656,880)],8,.4,.4)+hatch([(540,870),(604,880),(670,868)],[(548,890),(606,904),(664,888)],16,4,.05))
elif FASE:
    o.append(shape([(528,838),(566,846),(610,848),(664,836),(690,826),(672,852),(616,868),(556,862)],'#9c6a94')+brush([(500,846),(520,830),(560,826),(604,832),(650,820),(696,818),(714,834)],13,.25,.25)+brush([(540,858),(604,870),(668,852)],7,.4,.4)+brush([(484,812),(494,834),(486,858)],9,.3,.6)+brush([(724,796),(716,820),(726,846)],9,.3,.6)+hatch([(550,868),(604,880),(660,862)],[(556,884),(606,898),(656,880)],13,4,.05))
# foglie davanti: ciuffo spettinato dal collo
# ── tazza ──
if FASE<4:
    random.seed(900);k,dy=((.6,200),(.6,48),(.76,6),(.9,2))[FASE];o=[f'<g transform="translate(604 {905+dy}) scale({k}) translate(-604 -905)">']+o+['</g>']
V=[(378,892),(384,980),(396,1070),(420,1140),(470,1170),(600,1180),(732,1170),(780,1140),(804,1070),(816,980),(822,892)]
el=lambda a0,a1,rx=222,ry=36,cy=896,n=26:[(600+math.cos(math.radians(a0+(a1-a0)*k/n))*rx,cy+math.sin(math.radians(a0+(a1-a0)*k/n))*ry) for k in range(n+1)]
CE='#d9cfb2'
man=[(806,950),(880,936),(934,968),(938,1036),(894,1094),(792,1106)]
manico=brush(man,64,.02,.02,mn=.8)+brush(man,42,.02,.02,'#b5a988',mn=.8)+brush([(x-6,y-10) for x,y in man],15,.05,.2,'#eee6cb')+brush([(x+4,y+13) for x,y in man],14,.05,.1,'#6d6058')
dietro=f'<path d="{path(el(0,360))}" fill="#1c1010"/>'+brush(el(180,360),25,.02,.02,mn=.8)+brush(el(180,360),12,.02,.02,'#b5a988',mn=.8)
terra=shape(el(0,360,204,28,902)[::3],'#2c1a14')+dots(600,900,190,22,90,2,7,'#5e3b28',.9)+dots(590,898,180,18,26,2,5,'#a5764a',.85)
b=f'<clipPath id="tz"><path d="{path(cr(V)+el(0,180)[1:-1])}"/></clipPath><g clip-path="url(#tz)"><rect x="350" y="860" width="500" height="340" fill="{CE}"/>'
b+='<ellipse cx="830" cy="1040" rx="150" ry="230" fill="#4c4048" opacity=".9" filter="url(#b3)"/><ellipse cx="470" cy="1010" rx="50" ry="130" fill="#fbf4dc" opacity=".9" filter="url(#b1)"/>'
b+=shape([(370,1108),(480,1140),(600,1148),(730,1138),(830,1100),(830,1130),(730,1168),(600,1178),(480,1170),(370,1140)],'#6b4a86')
# luna consumata stampata sulla tazza
b+='<g transform="translate(520 1034) rotate(-14)">'+shape([(26,-62),(-20,-56),(-52,-18),(-48,30),(-10,60),(34,56),(4,34),(-10,2),(-2,-34)],'#6b4a86')+brush([(26,-62),(-20,-56),(-52,-18),(-48,30),(-10,60),(34,56)],8,.2,.2)+brush([(26,-62),(-2,-34),(-10,2),(4,34),(34,56)],6,.2,.2)+brush([(-38,0),(-28,8),(-16,4)],6,.2,.2)+brush([(-30,26),(-20,30),(-12,26)],5,.2,.2)+dots(-20,30,30,24,16,2,5,CE,.9)+'</g>'
for x,y,s in((612,990,15),(640,1050,10),(604,1082,8)):b+=brush([(x-s,y),(x+s,y+2)],5,.4,.4)+brush([(x+1,y-s),(x-1,y+s)],5,.4,.4)
# colature di caffe'
for x,l,w in((430,70,17),(462,132,22),(668,96,20),(704,176,26),(742,84,17)):
    P=[(x,900),(x+random.uniform(-5,5),900+l*.5),(x+random.uniform(-7,7),915+l)];b+=brush(P,w,.05,.02,'#4a2a18',.92,mn=.55)+f'<ellipse cx="{P[2][0]:.0f}" cy="{P[2][1]:.0f}" rx="{w*.62:.0f}" ry="{w*.8:.0f}" fill="#4a2a18"/>'+brush([(x-w*.2,912),(P[1][0]-w*.2,P[1][1]),(P[2][0]-w*.2,P[2][1])],w*.24,.2,.3,'#8a5634',.9)
b+=shape([(380,880),(480,926),(600,936),(720,926),(822,880),(822,916),(720,950),(600,956),(480,946),(380,914)],'#4a2a18','opacity=".85"')
# crepa e scheggiatura
b+=brush([(612,1180),(626,1132),(606,1104),(640,1070),(630,1030),(660,1004)],9,.05,.75)+brush([(640,1070),(672,1084),(690,1110)],6,.05,.8)+hatch([(820,930),(812,1040),(784,1140)],[(742,950),(740,1050),(716,1150)],26,6,.05)+hatch([(384,960),(398,1060),(430,1140)],[(412,964),(424,1060),(452,1136)],10,4)
b+='</g>'+brush(V,21,.03,.03)+brush(el(180,0),26,.02,.02,mn=.8)+brush(el(180,0),13,.02,.02,CE,mn=.8)+brush([(x,y-3) for x,y in el(172,80)],5,.2,.3,'#fffbe6',.9)
# il bulbo affonda nella terra mista a caffe': bordo smosso, briciole, tre chicchi
OR=[(392,902),(430,892),(476,899),(520,886),(566,896),(612,889),(660,898),(704,885),(748,897),(784,891),(810,902)]
if FASE<2:OR=[(x,y-(16,7)[FASE]*math.exp(-((x-604)/110)**2)) for x,y in OR]
suolo=f'<ellipse cx="604" cy="892" rx="{(90,130,160,185,196)[FASE]}" ry="24" fill="#12080c" opacity=".75" filter="url(#b1)"/>'+shape(OR+el(0,180,212,36,900)[2:-2:3],'#3a2318',f'stroke="{INK}" stroke-width="6" stroke-linejoin="round"')
suolo+=shape([(400,906),(476,906),(566,904),(640,900),(620,922),(500,924),(420,914)],'#5e3b28','opacity=".8"')
for k in range(150):
    x=random.uniform(398,804);t=(x-600)/206;y=random.uniform(894,902+34*math.sqrt(max(0,1-t*t)));z=random.uniform(2.5,7.5);suolo+=shape([(x-z,y),(x-z*.3,y-z*.8),(x+z*.8,y-z*.4),(x+z,y+z*.4),(x-z*.2,y+z*.7)],random.choice(('#7a5034','#5e3b28','#8f6542','#24130f','#4a2c1e')))
for x,y,g in((462,912,-24),(486,921,30),(724,908,12)):
    suolo+=f'<g transform="translate({x} {y}) rotate({g})">'+shape([(-17,1),(-9,-10),(8,-11),(18,-1),(9,10),(-8,11)],'#6b4028',f'stroke="{INK}" stroke-width="6" stroke-linejoin="round"')+brush([(-12,-5),(2,-8),(12,-5)],4,.3,.3,'#b98a5e',.9)+brush([(-15,2),(-4,-2),(5,3),(15,-1)],5,.2,.2)+'</g>'
tutto=manico+dietro+terra+''.join(o)+suolo+b
# il bulbo sta dentro: il bordo davanti lo copre
F='<filter id="{}" x="-60%" y="-60%" width="220%" height="220%"><feGaussianBlur stdDeviation="{}"/></filter>'
open('strati/bulbo'+('' if FASE==4 else f'-{FASE}')+'.svg','w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 1200" width="1200" height="1200"><defs>{F.format("b0",5)}{F.format("b1",9)}{F.format("b2",6)}{F.format("b3",34)}<filter id="al" x="-5%" y="-5%" width="110%" height="110%" color-interpolation-filters="sRGB"><feGaussianBlur in="SourceAlpha" stdDeviation="7" result="a"/><feComponentTransfer in="a" result="i"><feFuncA type="linear" slope="16" intercept="-2.6"/></feComponentTransfer><feFlood flood-color="{INK}"/><feComposite in2="i" operator="in" result="ne"/><feMerge><feMergeNode in="ne"/><feMergeNode in="SourceGraphic"/></feMerge></filter></defs><g transform="translate(36 14) scale(.94)" filter="url(#al)">{tutto}</g></svg>')
