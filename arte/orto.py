# la parete dell'orto e la mensola di legno, con gli stessi mattoni, tubi e lampade del garage
import sys,base64
g=open('garage.py').read();d={};exec(compile(g[:g.index('# ═══ graffito BOH')]+g[g.index('def tubo('):g.index("o.append(tubo([(-20,176)")],'g','exec'),d);globals().update({k:v for k,v in d.items() if k[:2]!='__'})
W,H=1080,1240;random.seed(420)
DEF='<filter id="b1" x="-60%" y="-60%" width="220%" height="220%"><feGaussianBlur stdDeviation="9"/></filter><filter id="b2" x="-60%" y="-60%" width="220%" height="220%"><feGaussianBlur stdDeviation="30"/></filter>'
if sys.argv[1]=='1':
    m=f'<rect y="1200" width="{W}" height="60" fill="#5d4244"/><g transform="translate(0 -84)">'+''.join(o)+'</g>'
    # crepa, muffa buona, tacche a gesso: un mucchietto per ogni raccolto
    m+=brush([(0,560),(66,588),(98,640),(170,664),(196,724)],9,.05,.8)+brush([(98,640),(92,700),(120,744)],6,.05,.9)+brush([(1080,250),(1010,292),(984,350),(930,372)],8,.05,.9)
    for x,y,s in((330,214,1),(706,196,1),(352,806,1.05),(708,792,1)):
        for k in range(4):m+=brush([(x+k*19*s,y+random.uniform(-4,4)),(x+k*19*s+random.uniform(-3,3),y+27*s),(x+k*19*s-3,y+54*s)],7,.1,.25,'#e6dccb',.82,j=.25)
        m+=brush([(x-15,y+46*s),(x+30*s,y+25*s),(x+74*s,y+5)],7,.1,.25,'#e6dccb',.82,j=.25)
    for x,y,a,b,n in((40,1010,80,150,150),(1046,1000,70,170,150),(540,1120,300,60,120)):m+=dots(x,y,a,b,n,2,9,'#58762f',.55)+dots(x,y,a*.8,b*.8,n//3,2,5,'#9db84a',.6)
    # trave e tubo in alto
    m+=rett(-20,-40,1120,72,'#4a3a34',2,12)+hatch([(0,0),(540,0),(1080,0)],[(20,28),(560,28),(1100,28)],80,5,0)+brush([(0,8),(540,6),(1080,9)],5,.02,.02,'#8d7262',.7)
    m+=tubo([(-20,66),(500,66),(1100,66)],26,'#7d6a62','#4b3c42','#c9b5a0')
    for x in(96,960):m+=rett(x,44,32,46,'#a98d6a',1,9)+hatch([(x+19,48),(x+19,86)],[(x+30,48),(x+30,86)],7,3,0)
    # filo che scende dal tubo e gira dietro le mensole
    for c,w in((INK,17),('#5a7a5c',8)):m+=brush([(1000,78),(1012,180),(996,330),(1016,480),(1000,640),(1018,820),(1002,1000),(1010,1240)],w,.01,.01,c,j=.03)
    for y in(300,700,1060):m+=rett(984,y,46,20,'#a98d6a',1,8)
    # lampada lunga da coltivazione, appesa a due catene
    for x in(300,780):
        for k in range(3):m+=f'<ellipse cx="{x+random.uniform(-1,1):.1f}" cy="{84+k*15}" rx="{6 if k%2 else 8}" ry="11" fill="none" stroke="{INK}" stroke-width="9"/><ellipse cx="{x}" cy="{84+k*15}" rx="{6 if k%2 else 8}" ry="11" fill="none" stroke="#a89cb0" stroke-width="3.4"/>'
    m+=poly(cr([(214,120),(540,115),(866,120),(906,156),(902,166),(540,162),(178,166),(174,156)],True,8),'#4a4454',f'stroke="{INK}" stroke-width="12" stroke-linejoin="round"')+hatch([(600,122),(862,124)],[(640,156),(900,158)],26,5,0)+brush([(224,128),(420,124),(640,127)],6,.1,.5,'#b3a7bd')
    for x in(262,818):m+=f'<circle cx="{x}" cy="140" r="8" fill="{INK}"/><circle cx="{x-1}" cy="139" r="4.6" fill="#a89cb0"/>'
    m+=rett(190,160,700,20,'#f0d6ff',1,10)
    open('muro_base.svg','w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}"><defs>{DEF}</defs>{m}</svg>')
    # ═══ mensola: un'asse vera, consumata, su staffe di ferro. Disegnata su 1200, poi si taglia il centro
    s='';Y=500
    for x in(150,600,1050):   # staffe
        s+=poly(cr([(x-17,Y+120),(x+17,Y+120),(x+15,Y+186),(x+6,Y+206),(x-7,Y+206),(x-15,Y+186)],True,8),'#4b3c42',f'stroke="{INK}" stroke-width="12" stroke-linejoin="round"')+hatch([(x+14,Y+126),(x+12,Y+192)],[(x-6,Y+128),(x-4,Y+192)],9,5,0)+brush([(x-9,Y+132),(x-9,Y+176)],4,.1,.4,'#a89cb0')+f'<circle cx="{x}" cy="{Y+182}" r="7" fill="{INK}"/><circle cx="{x-1}" cy="{Y+181}" r="3.6" fill="#c9b5a0"/>'
    onda=lambda x,a,f:a*math.sin(x*.011+f)+a*.6*math.sin(x*.031+f*2)
    X=list(range(-60,1261,60));su=cr([(x,Y+onda(x,2.6,1)) for x in X]);sp=cr([(x,Y+52+onda(x,2.6,2.4)) for x in X]);gi=cr([(x,Y+128+onda(x,3.4,4)) for x in X])
    T=su+sp[::-1];F=sp+gi[::-1];tra2=lambda A,B:lambda t:[(p[0],p[1]+(r[1]-p[1])*t) for p,r in zip(A,B)]
    q=tra2(su,sp);c=poly(T,'#a3713f')
    for i,(a,b) in enumerate(((0,.24),(.24,.5),(.5,.76),(.76,1))):
        c+=poly(q(a)+q(b)[::-1],['#7a5131','#906039','#a3703f','#b47f4b'][i])
        if i:c+=brush(q(a),4,.01,.01,j=.05,op=.8)
    for _ in range(20):
        x=random.uniform(-20,1140);y=Y+random.uniform(12,44);c+=brush([(x,y),(x+50,y+random.uniform(-2,2)),(x+random.uniform(80,160),y+1)],3,.4,.6,op=.7)
    c+=f'<rect x="-60" y="{Y-16}" width="1320" height="34" fill="#120818" opacity=".6" filter="url(#b1)"/>'+dots(600,Y+32,600,16,60,1.5,4,'#3a2218',.6)+dots(300,Y+30,90,12,18,1.5,4,'#e2b46a',.6)
    q=tra2(sp,gi);f=poly(F,'#7d5032')+poly(q(.5)+q(1)[::-1],'#69422a')+poly(q(.82)+q(1)[::-1],'#4a2c20')
    # poche venature, che si aprono attorno ai nodi
    N=[(236,Y+92,22,12),(842,Y+88,25,13)]
    for k in range(5):
        L=[]
        for x,y in q(.2+k*.155):
            for a,b,r,_ in N:
                e=math.exp(-((x-a)/(r*2.4))**2);y+=(1 if y>=b else -1)*e*max(0,r*1.05-abs(y-b)*.5)
            L.append((x,y))
        z=0
        while z<len(L)-30:   # linee spezzate, mai da un capo all'altro
            u=z+random.randint(50,120);f+=brush(L[z:u:6] if len(L[z:u:6])>2 else L[z:u],3.6,.25,.4,op=.85,j=.05);z=u+random.randint(6,30)
    for a,b,r,v in N:f+=f'<ellipse cx="{a}" cy="{b}" rx="{r}" ry="{v}" fill="#4a2c1c" stroke="{INK}" stroke-width="4"/>'+brush([(a-r*.5,b+2),(a-2,b-v*.4),(a+r*.5,b+v*.1)],3,.3,.4,'#a07044')
    f+=hatch(q(1),q(.7),70,4.6,.05,lo=.3,hi=1)+brush([(x,y+7) for x,y in sp],6,.01,.01,'#c78f55',.8,j=.06)
    # scheggiature e chiodi
    for x,w in((356,30),(706,42)):f+=poly(cr([(x-w,Y+49),(x-w*.5,Y+60),(x+w*.1,Y+64),(x+w*.5,Y+57),(x+w,Y+49)],False,6),'#c08a50',f'stroke="{INK}" stroke-width="5" stroke-linejoin="round"')+hatch([(x-w*.6,Y+53),(x+w*.6,Y+52)],[(x-w*.4,Y+61),(x+w*.3,Y+59)],5,2.6,0)
    for x in(150,600,1050):f+=f'<circle cx="{x}" cy="{Y+88}" r="9" fill="{INK}"/><circle cx="{x-1}" cy="{Y+86}" r="5.6" fill="#8d8290"/><circle cx="{x-2.5}" cy="{Y+84.5}" r="2" fill="#e9dff0"/>'+brush([(x+1,Y+96),(x+2,Y+108),(x,Y+122)],4.4,.1,.8,'#7a3d22',.8)
    s+=clip('t',T,c)+clip('f',F,f)+brush(su,12,.01,.01,j=.05)+brush(sp,7,.01,.01,j=.12)+brush(gi,14,.01,.01,j=.05)
    open('strati/mensola.svg','w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 1200"><defs>{DEF}</defs>{s}</svg>')
else:
    b=base64.b64encode(open('fin/muro_base.png','rb').read()).decode()
    open('muro_f.svg','w').write(f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}"><defs>{DEF}<filter id="b3" x="-60%" y="-60%" width="220%" height="220%"><feGaussianBlur stdDeviation="70"/></filter>
<linearGradient id="cono" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#b86be0" stop-opacity=".6"/><stop offset="1" stop-color="#c47be8" stop-opacity=".04"/></linearGradient><radialGradient id="vig" cx=".5" cy=".44" r=".78"><stop offset=".45" stop-color="#120818" stop-opacity="0"/><stop offset="1" stop-color="#120818" stop-opacity=".85"/></radialGradient>
<filter id="grana"><feTurbulence type="fractalNoise" baseFrequency=".6" numOctaves="3" seed="4"/><feColorMatrix values="0 0 0 0 .05  0 0 0 0 .03  0 0 0 0 .06  1.5 0 0 0 -.62"/></filter><filter id="mac"><feTurbulence type="fractalNoise" baseFrequency=".006 .009" numOctaves="4" seed="23"/><feColorMatrix values="0 0 0 0 .07  0 0 0 0 .04  0 0 0 0 .1  0 2 0 0 -.82"/></filter></defs>
<image href="data:image/png;base64,{b}" width="{W}" height="{H}"/><g style="mix-blend-mode:multiply"><rect width="{W}" height="{H}" fill="#6c5e8c" opacity=".78"/><rect width="{W}" height="{H}" filter="url(#mac)" opacity=".7"/></g>
<g style="mix-blend-mode:screen"><path d="M200 170L880 170L1060 1240L20 1240Z" fill="url(#cono)" filter="url(#b3)"/><ellipse cx="540" cy="210" rx="420" ry="90" fill="#b86be0" opacity=".5" filter="url(#b3)"/><ellipse cx="60" cy="1180" rx="260" ry="200" fill="#7fb82a" opacity=".3" filter="url(#b3)"/><ellipse cx="1080" cy="560" rx="150" ry="260" fill="#ff7a2a" opacity=".26" filter="url(#b3)"/></g>
<rect x="196" y="161" width="688" height="17" fill="#f3c8ff" filter="url(#b1)" opacity=".9"/><rect x="202" y="164" width="676" height="10" rx="4" fill="#fff4ff"/><rect width="{W}" height="{H}" fill="url(#vig)"/><rect width="{W}" height="{H}" filter="url(#grana)" opacity=".5"/></svg>''')
