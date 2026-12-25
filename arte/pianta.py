from china import *
from china import occhio
random.seed(42)
G=[('#a9bd48','#6f8c34','#3f5a2a'),('#8fa63d','#58762f','#33492a'),('#7d9540','#4b6630','#2a3d28')]
P=[('#b18bc0','#7c5590','#4a2f5c'),('#9c74b0','#694581','#3e264f'),('#a5b04e','#73823a','#44532d')]
def spina(x,y,L,rot,bend,n=26):
    o=[];a=math.radians(rot);X,Y=x,y
    for i in range(n+1):
        o.append((X,Y));a2=a+math.radians(bend)*(i/n)**1.3;X+=math.cos(a2)*L/n;Y+=math.sin(a2)*L/n
    return o
def foglia(x,y,L,rot,bend=0,w=.13,pal=G[0],cr0=0,ink=9):
    S=spina(x,y,L,rot,bend);N=len(S)-1;U=[];D=[];nor=[]
    for i,(a,b) in enumerate(S):
        p=S[max(0,i-1)];q=S[min(N,i+1)];dx,dy=q[0]-p[0],q[1]-p[1];d=math.hypot(dx,dy) or 1;nor.append((dx/d,dy/d))
    prof=lambda t:L*w*math.sin(math.pi*t**.72)**.9 if 0<t<1 else 0
    for i in range(N):
        for f,k,av in((0,.84,0),(.72,1.2,.35)):
            t=(i+f)/N;a,b=at(S,t);dx,dy=nor[i];h=prof(t)*k;v=av*L/N
            U.append((a+dy*h+dx*v,b-dx*h+dy*v));D.append((a-dy*h+dx*v,b+dx*h+dy*v))
    tip=S[-1];lu=dirluce=1 if nor[N//2][0]>=0 else -1
    A,B=(U,D) if nor[N//2][0]>=0 else (D,U)   # A = lato in alto (luce)
    o=f'<path d="{path(U+[tip]+D[::-1])}" fill="{INK}" stroke="{INK}" stroke-width="{ink*1.7}" stroke-linejoin="round"/><path d="{path(U+[tip]+D[::-1])}" fill="{pal[1]}"/><path d="{path(A+[tip]+S[::-1])}" fill="{pal[0]}"/>'
    sg=1 if A is U else -1
    # ombra alla base e luce lungo il bordo
    o+=f'<path d="{path(A[:len(A)//4]+S[:N//4+1][::-1])}" fill="{pal[2]}" opacity=".8"/><path d="{path(B[:len(B)//2]+S[:N//2+1][::-1])}" fill="{pal[2]}" opacity=".6"/>'
    for k in range(7):
        t=.13+k*.115
        for m in(1,-1):
            a=at(S,t);i=min(N,int((t+.09)*N));c=S[i];dx,dy=nor[i];h=prof(min(.98,t+.09))*.86*m;e=(c[0]+dy*h,c[1]-dx*h)
            o+=brush([a,((a[0]+e[0])/2+dx*L*.012,(a[1]+e[1])/2+dy*L*.012),e],max(2,L*.0105),.08,.75)
            if m==sg and k<6:
                j=(a[0]+(e[0]-a[0])*.2+dx*L*.03,a[1]+(e[1]-a[1])*.2+dy*L*.03);q=(a[0]+(e[0]-a[0])*.85+dx*L*.036,a[1]+(e[1]-a[1])*.85+dy*L*.036);o+=brush([j,q],L*.014,.4,.5,'#d6df82',.8)
    o+=brush([S[0],S[N//3],S[2*N//3],S[-1]],max(4,L*.026),.02,.7)
    for _ in range(int(cr0*L/10)):
        t=random.uniform(.03,.62);a=at(S,t);i=int(t*N);h=prof(t)*random.uniform(-.9,.9);r=random.uniform(1.6,3.6);x1,y1=a[0]+nor[i][1]*h,a[1]-nor[i][0]*h
        o+=f'<circle cx="{x1:.0f}" cy="{y1:.0f}" r="{r+1.3:.1f}" fill="{INK}" opacity=".55"/><circle cx="{x1:.0f}" cy="{y1:.0f}" r="{r:.1f}" fill="#eef3dc"/>'
    return o
def ventaglio(x,y,L,rot,n=7,pal=G[0],sp=27,b=0):
    o='';I=sorted(range(n),key=lambda i:-abs(i-n//2))
    for i in I:
        k=i-n//2;l=L*(1-.17*abs(k)-.02*k*k);o+=foglia(x,y,l,rot+k*sp,b+k*6,.115,pal,ink=8)
    return o
def calice(x,y,s,rot,pal,crist=8):
    T=[(0,-1.28),(.34,-.8),(.62,-.2),(.6,.36),(.28,.74),(-.26,.74),(-.6,.36),(-.62,-.2),(-.32,-.8)];t=lambda L:[(a*s,b*s) for a,b in L]
    a=math.radians(rot);o=f'<g transform="translate({x:.0f} {y:.0f}) rotate({rot:.0f})">'
    o+=f'<path d="{path(cr(t(T),True,8))}" fill="{pal[1]}" stroke="{INK}" stroke-width="{s*.2:.1f}" stroke-linejoin="round" paint-order="stroke"/>'
    o+=shape(t([(-.04,-1.1),(.06,-.5),(-.02,.1),(-.14,.62),(-.44,.46),(-.52,.1),(-.5,-.24),(-.26,-.78)]),pal[0])+shape(t([(.12,-.9),(.4,-.4),(.54,.1),(.48,.44),(.24,.66),(.34,.2),(.26,-.3)]),pal[2])
    o+=brush(t([(-.3,-.58),(-.44,-.14),(-.38,.24)]),s*.1,.4,.5,'#f1e4ee' if pal[0]!=P[2][0] else '#e8edb0',.8)
    o+=hatch(t([(.36,-.6),(.56,-.1),(.5,.4)]),t([(.1,-.4),(.22,.1),(.2,.5)]),6,s*.06,.1)+brush(t([(.02,-1.1),(.04,-.5),(-.02,-.06)]),s*.07,.05,.8)
    for _ in range(crist):
        u,v=random.uniform(-.48,.46),random.uniform(-.7,.55);r=random.uniform(.035,.085)*s
        if abs(u)<.55-.35*max(0,-v):o+=f'<circle cx="{u*s:.1f}" cy="{v*s:.1f}" r="{r+1.3:.1f}" fill="{INK}" opacity=".6"/><circle cx="{u*s:.1f}" cy="{v*s:.1f}" r="{r:.1f}" fill="#f4f7e6"/>'
    return o+'</g>'
def pelo(x,y,l,g):
    a=math.radians(g);p=[(x,y)];k=random.choice((-1,1))
    for i in range(5):
        a+=k*random.uniform(.15,.75);k=-k if random.random()<.45 else k;x+=math.cos(a)*l/5;y+=math.sin(a)*l/5;p.append((x,y))
    return brush(p,13,.05,.5)+brush(p,7,.05,.5,'#d9782c')+brush([(a-1.2,b-1.2) for a,b in p[:4]],2.6,.2,.6,'#f8c06a')
def cima(x,y,H,Wd,rot=0,file=9,sc=1,viola=.6,occ=None):
    # colonna di calici: dall'alto in basso, i più bassi coprono la base dei più alti
    o=f'<g transform="translate({x} {y}) rotate({rot})"><path d="{path(cr([(0,-H*1.0),(Wd*.2,-H*.84),(Wd*.5,-H*.4),(Wd*.44,0),(0,Wd*.12),(-Wd*.44,0),(-Wd*.5,-H*.4),(-Wd*.2,-H*.84)],True))}" fill="{INK}"/>'
    for r in range(file):
        t=r/(file-1);wy=-H*(1-t)*.96;ww=Wd*(.02+.51*math.sin(math.pi*min(1,.035+t*.72))**.85);n=max(1,round(ww*2/(46*sc)))
        L=[k for k in range(n)];L.sort(key=lambda k:-abs(k-(n-1)/2))
        for k in L:
            u=0 if n==1 else (k/(n-1)-.5)*2;s=(41+9*t)*sc*random.uniform(.9,1.1);pal=random.choice(P[:2]) if random.random()<viola*(1.25-t*.75) else (P[2] if random.random()<.7 else G[1])
            o+=calice(u*ww*.86,wy+abs(u)*18*sc+random.uniform(-5,5),s,u*52+random.uniform(-9,9),pal,9)
        for _ in range(2 if r else 1):
            u=random.uniform(-1,1);o+=pelo(u*ww*.8,wy+random.uniform(-14,14),random.uniform(48,84)*sc,-90+u*70+random.uniform(-25,25))
    return o+(occ or '')+'</g>'
o=[]
# ── foglie dietro
for a in((596,770,430,-172,G[2],14),(604,770,410,-6,G[2],-14),(600,650,330,-150,G[2],0),(600,650,330,-30,G[2],0)):o.append(ventaglio(a[0]+math.cos(math.radians(a[3]))*110,a[1]+math.sin(math.radians(a[3]))*70,a[2]*.86,a[3],7,a[4],25,a[5]))
# rami e fusto
for p,w in(([(600,884),(606,820),(596,700),(602,520)],46),([(602,800),(520,730),(410,640)],26),([(602,790),(690,720),(800,630)],26),([(600,850),(500,822),(380,800)],20),([(604,850),(700,822),(824,800)],20)):
    o.append(brush(p,w+18,.01,.2)+brush(p,w,.01,.2,'#6f7f38')+brush([(x-w*.18,y-w*.1) for x,y in p],w*.28,.05,.4,'#b9c45e')+brush([(x+w*.25,y+w*.12) for x,y in p],w*.3,.05,.4,'#3c4b27'))
o.append(hatch([(622,872),(626,810),(616,720)],[(600,880),(604,820),(596,730)],14,5))
# foglie medie
for a in((446,742,290,170,G[1],10),(756,742,280,8,G[1],-6),(500,650,230,-160,G[1],-8),(706,648,230,-20,G[1],8)):o.append(ventaglio(a[0],a[1],a[2],a[3],7,a[4],26,a[5]))
# cime laterali
o.append(cima(384,706,270,170,-28,6,.86,.55));o.append(cima(816,690,320,176,21,7,.86,.55))
# zuccherine attorno alla cima
for x,y,L,g,b in((560,640,210,-164,14),(642,636,210,-16,-14),(560,540,190,-150,16),(646,536,190,-30,-16),(566,430,170,-140,18),(640,426,170,-40,-18),(580,330,130,-128,16),(624,326,130,-52,-16)):o.append(foglia(x,y,L,g,b,.12,G[0],1.1))
occ=''
o.append(cima(606,706,650,306,-2,12,1.0,.8))
# occhio addormentato dentro la cima
random.seed(5)
pal=('#8a62a0','#c3a2cf')
eye=shape([(486,500),(520,436),(604,404),(690,434),(724,498),(694,560),(606,590),(516,562)],'#3e264f')+brush([(486,500),(520,436),(604,404),(690,434),(724,498),(694,560),(606,590),(516,562)],15,closed=True)+hatch([(492,520),(540,574),(606,590),(670,574),(716,520)],[(520,508),(556,540),(606,552),(656,540),(692,508)],24,5,0)
eye+=occhio(604,500,92,62,-3,35,'#e0a238','#8f4a1c',(4,6),1,1.1,9,pal)
o.append(eye)
for x,y,s,g in((500,436,38,-58),(556,398,40,-24),(622,392,40,6),(684,412,38,40),(728,462,36,66),(478,498,36,-86),(536,596,42,-20),(604,612,44,2),(676,596,42,24)):o.append(calice(x,y,s,g,random.choice(P[:2]),9))
for x,y,l,g in((520,584,90,130),(690,588,84,40),(612,640,80,80),(560,410,70,-120),(660,404,74,-50),(740,480,60,0)):o.append(pelo(x,y,l,g))
# foglie davanti, alla base
for a in((536,792,250,146,G[0],14),(672,800,230,34,G[0],-14)):o.append(ventaglio(a[0],a[1],a[2],a[3],7,a[4],24,a[5]))
o.append(foglia(600,690,170,112,12,.15,G[0],1.2)+foglia(612,690,176,62,-12,.15,G[0],1.2))
# ── vaso
V=[(392,900),(408,1010),(438,1120),(470,1164),(600,1178),(730,1164),(764,1120),(794,1010),(810,900)];RI=[(366,872),(370,934),(392,952),(600,972),(810,952),(832,934),(836,872),(810,858),(600,846),(392,858)]
vaso=f'<clipPath id="cv"><path d="{path(cr(V)+[(810,880),(392,880)])}"/></clipPath><g clip-path="url(#cv)"><rect x="360" y="860" width="480" height="340" fill="#a4562c"/>'
vaso+=shape([(640,880),(660,1000),(640,1190),(840,1190),(840,880)],'#7a3c22')+shape([(736,880),(742,1000),(706,1190),(860,1190),(860,880)],'#512618')+shape([(410,960),(424,1040),(458,1140),(486,1140),(456,1040),(446,960)],'#d38a4e')+shape([(392,930),(400,985),(600,1010),(806,985),(812,930)],'#3a1a14','opacity=".75"')
vaso+=dots(520,1070,110,80,40,1.5,4,'#5c2c1a',.7)+dots(480,1060,60,80,20,2,5,'#e0a466',.6)+hatch([(806,960),(790,1050),(748,1160)],[(690,980),(694,1070),(670,1168)],24,7,.06)+hatch([(396,960),(416,1050),(452,1150)],[(440,970),(452,1050),(480,1140)],10,4)+hatch([(420,990),(600,1010),(790,985)],[(424,1018),(600,1040),(784,1016)],34,5,0)
# crepa e adesivo
vaso+=brush([(640,1178),(652,1120),(632,1086),(660,1050),(648,1018)],10,.05,.7)+brush([(632,1086),(604,1072),(592,1050)],6,.05,.8)
vaso+='</g>'+brush(V,22,.03,.03)
ade=f'<g transform="translate(520 1092) rotate(-9)"><path d="M-74 -46L70 -50L78 44L-70 48Z" fill="{INK}" stroke="{INK}" stroke-width="12" stroke-linejoin="round"/><path d="M-74 -46L70 -50L78 44L-70 48Z" fill="#e8dfc4"/><path d="M78 44L40 47Q58 30 74 14Z" fill="#a99c78" stroke="{INK}" stroke-width="5" stroke-linejoin="round"/><path d="M-74 -46L70 -50L71 -26L-73 -22Z" fill="#6b4a86"/>'+shape([(-46,12),(-20,-8),(6,-12),(30,-6),(50,10),(26,26),(0,30),(-26,26)],'#fff8e0')+brush([(-46,12),(-20,-8),(6,-12),(30,-6),(50,10)],8,.2,.2)+brush([(-46,12),(-26,26),(0,30),(26,26),(50,10)],5,.2,.2)+f'<circle cx="3" cy="9" r="15" fill="{INK}"/><circle cx="3" cy="9" r="10" fill="#8fae3d"/><circle cx="3" cy="9" r="4.5" fill="{INK}"/><circle cx="-1" cy="4" r="3" fill="#fff"/></g>'
ter=shape([(396,872),(470,858),(600,852),(730,858),(806,872),(730,896),(600,904),(470,896)],'#2a1a17')+dots(600,876,180,16,70,2,6,'#5e3b28',.9)+dots(600,874,180,14,24,2,5,'#9a6b42',.8)
bordo=f'<path d="{path(cr(RI,True))}" fill="#b9683a"/><clipPath id="cb2"><path d="{path(cr(RI,True))}"/></clipPath><g clip-path="url(#cb2)">'+shape([(660,850),(668,980),(850,980),(850,850)],'#83432a')+shape([(766,850),(762,980),(850,980),(850,850)],'#512618')+shape([(384,884),(480,898),(600,902),(600,914),(470,910),(384,900)],'#eab077')+hatch([(834,880),(832,940)],[(740,892),(744,960)],8,7,0)+hatch([(400,962),(600,976),(800,962)],[(402,938),(600,952),(798,938)],36,5,0)+'</g>'+brush(RI,20,closed=True)+shape([(400,874),(470,862),(600,857),(730,862),(802,874),(730,890),(600,896),(470,890)],'#1d1210')+dots(600,876,170,11,60,2,5,'#5e3b28',.9)
vetta=o[:];corpo=''.join(o)
mont=shape([(520,886),(560,866),(604,860),(650,867),(692,887),(600,900)],'#4a2f22')+brush([(520,886),(560,866),(604,860),(650,867),(692,887)],7)+dots(604,880,70,9,26,2,5,'#9a6b42',.9)
tutto=vaso+ade+bordo+mont+f'<g>{corpo}</g>'
# foglia che cade sul bordo, davanti al vaso
tutto+=ventaglio(452,894,190,140,5,G[0],28,18)
svg=f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 1200" width="1200" height="1200"><defs>
<filter id="b1" x="-60%" y="-60%" width="220%" height="220%"><feGaussianBlur stdDeviation="9"/></filter>
<filter id="al" x="-5%" y="-5%" width="110%" height="110%" color-interpolation-filters="sRGB"><feGaussianBlur in="SourceAlpha" stdDeviation="9" result="a"/><feComponentTransfer in="a" result="i"><feFuncA type="linear" slope="16" intercept="-2.6"/></feComponentTransfer><feGaussianBlur in="SourceAlpha" stdDeviation="17" result="c"/><feComponentTransfer in="c" result="d"><feFuncA type="linear" slope="26" intercept="-2.6"/></feComponentTransfer><feFlood flood-color="#e07a35"/><feComposite in2="d" operator="in" result="or"/><feFlood flood-color="{INK}"/><feComposite in2="i" operator="in" result="ne"/><feTurbulence type="fractalNoise" baseFrequency=".55" numOctaves="3" seed="4" result="n"/><feColorMatrix in="n" values="0 0 0 0 .5  0 0 0 0 .45  0 0 0 0 .4  1.5 0 0 0 -.66" result="g"/><feMerge><feMergeNode in="or"/><feMergeNode in="ne"/><feMergeNode in="SourceGraphic"/></feMerge></filter>
<linearGradient id="om" x1="0" y1="0" x2="1" y2=".35"><stop offset=".52" stop-color="#1a0f24" stop-opacity="0"/><stop offset="1" stop-color="#1a0f24" stop-opacity=".62"/></linearGradient>
<filter id="lu" x="-5%" y="-5%" width="110%" height="110%" color-interpolation-filters="sRGB"><feOffset in="SourceAlpha" dx="-8" dy="1" result="s"/><feComposite in="SourceAlpha" in2="s" operator="out" result="e"/><feFlood flood-color="#b6f04a"/><feComposite in2="e" operator="in" result="r"/><feFlood flood-color="#1a0f24"/><feComposite in2="SourceAlpha" operator="in"/></filter></defs>
<g transform="translate(42 44) scale(.93)" filter="url(#al)">{tutto}</g></svg>'''
open('pianta.svg','w').write(svg)
