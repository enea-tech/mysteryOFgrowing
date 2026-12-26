# le cose da cucito di Tarantola: la pezza, l'ago, il rocchetto, il nodo, la ragnatela, l'ago calato dal soffitto e la legatura per le piante
import sys
S0=open('tarantola.py').read();exec(S0[:S0.index("if __name__=='__main__':")])
LE=('#f0b878','#8a4e2c','#2a121c')
def salva(n,s,w=1200,h=1200):open(f'strati/cu-{n}.svg','w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 1200" width="1200" height="1200"><defs>{DEF}</defs>{s}</svg>')
def seta(P,w,R,ombra=1,pezzi=9,c=SE):   # filo ritorto disegnato a tratti: dove si incrocia, il tratto dopo passa davvero sopra quello prima
    Q=ris(P,4);n=len(Q);T=np.gradient(Q,axis=0);T/=np.hypot(*T.T)[:,None]+1e-6;N=np.stack([-T[:,1],T[:,0]],1);o=''
    if ombra:o+=f'<path d="{path([(x+w*.35,y+w*.8) for x,y in Q],False)}" fill="none" stroke="#0a0412" stroke-width="{w*1.3:.1f}" stroke-linecap="round" stroke-linejoin="round" opacity=".55" filter="url(#b0)"/>'
    pa=max(6,int(pezzi))
    for a in range(0,n-1,pa):
        q=[tuple(p) for p in Q[a:min(n,a+pa+1)]];cap='round' if a==0 or a+pa>=n-1 else 'butt';e=[tuple(p) for p in Q[max(0,a-1):min(n,a+pa+2)]]
        o+=f'<path d="{path(q,False)}" fill="none" stroke="{INK}" stroke-width="{w*1.75:.1f}" stroke-linecap="{cap}" stroke-linejoin="round"/>';o+=f'<path d="{path(e,False)}" fill="none" stroke="{c[1]}" stroke-width="{w:.1f}" stroke-linecap="round" stroke-linejoin="round"/>'
        for i in range(a,min(n-1,a+pa)):
            l=.40+.34*(-(N[i][0]*LU[0]+N[i][1]*LU[1])*(1 if N[i][1]<0 else -1))+R.gauss(0,.05)
            if i%2==0:p,z=Q[i]+N[i]*w*.40,Q[min(n-1,i+2)]-N[min(n-1,i+2)]*w*.40;o+=f'<path d="M{p[0]:.1f} {p[1]:.1f}L{z[0]:.1f} {z[1]:.1f}" stroke="{tinta(c,min(1,l+.36))}" stroke-width="{w*.32:.1f}" stroke-linecap="round"/><path d="M{p[0]+T[i][0]*w*.34:.1f} {p[1]+T[i][1]*w*.34:.1f}L{z[0]+T[i][0]*w*.34:.1f} {z[1]+T[i][1]*w*.34:.1f}" stroke="{tinta(c,max(0,l-.28))}" stroke-width="{w*.16:.1f}" stroke-linecap="round"/>'
    return o
def pezza():
    random.seed(11);r=random.Random(11);B=[]
    for a,b,n in(((40,32),(1146,30),16),((1162,46),(1166,646),9),((1150,664),(46,668),16),((30,652),(30,50),9)):
        for k in range(n):B.append((a[0]+(b[0]-a[0])*k/n+r.uniform(-5,5),a[1]+(b[1]-a[1])*k/n+r.uniform(-5,5)))
    Q=cr(B,True,4);C=('#8f9150','#444a2c','#140e1c');c=f'<path d="{path(Q)}" fill="{C[1]}"/>'
    lu=lambda x,y:.47-(x-600)/5600-(y-345)/2600+.10*math.sin(x*.006+y*.009)+.06*math.sin(x*.017-y*.004)
    for y in range(18,690,9):
        for x in range(14,1190,9):
            g=1 if (x//54)%2 else -1;l=lu(x,y)+(.12 if (y//9)%2 else -.12)+r.gauss(0,.07);c+=f'<path d="M{x+r.uniform(-1,1):.1f} {y+r.uniform(-1,1):.1f}l{6.5*g} 7" stroke="{tinta(C,max(0,min(1,l)))}" stroke-width="{r.uniform(3,4.4):.1f}" stroke-linecap="round" opacity="{r.uniform(.7,1):.2f}"/>'
    for _ in range(330):x,y=r.uniform(20,1180),r.uniform(26,676);c+=f'<path d="M{x:.0f} {y:.0f}q{r.uniform(-3,3):.1f} {r.uniform(-3,3):.1f} {r.uniform(-5,5):.1f} {r.uniform(-4,4):.1f}" fill="none" stroke="{r.choice(("#c08a48","#a8a670","#6a4e7a"))}" stroke-width="{r.uniform(1.4,2.6):.1f}" opacity=".6" stroke-linecap="round"/>'
    c+=sf(1160,360,40,330,'#0e0814',.4,2)+sf(600,690,600,30,'#0e0814',.45,2)+sf(200,90,220,60,'#c8c484',.22,2)
    for P in([(60,250),(200,210),(360,240)],[(840,560),(980,500),(1120,520)],[(700,90),(820,130),(960,110)]):c+='<g filter="url(#b5)">'+brush([(x,y+9) for x,y in P],22,.3,.5,'#120c18',.45)+brush(P,13,.3,.5,'#b8b67a',.4)+'</g>'
    # orlo ripiegato e imbastito, con qualche spillo
    H=[(64,72),(1136,66),(1140,630),(62,636)];
    for a,b in zip(H,H[1:]+H[:1]):P=[(a[0]+(b[0]-a[0])*k/6+r.uniform(-3,3),a[1]+(b[1]-a[1])*k/6+r.uniform(-3,3)) for k in range(7)];c+='<g filter="url(#b0)">'+brush([(x+3,y+5) for x,y in P],9,.05,.05,'#0e0814',.6)+'</g>'+brush(P,4,.05,.05,'#140e1c',.8)
    for a,b in(((44,50),(1156,44)),((1158,44),(1162,650)),((1158,652),(42,656)),((42,650),(46,54))):c+=punti([(a[0]+(b[0]-a[0])*k/8,a[1]+(b[1]-a[1])*k/8) for k in range(9)],34,'#d8b070',5)
    fr=''
    for i in range(0,len(Q),1):   # orlo vivo: i fili della trama che scappano
        for _ in range(3):
            x,y=Q[i];x+=r.uniform(-9,9);y+=r.uniform(-7,7);d=(x-600)/600,(y-350)/350;k=(d[0],0) if abs(d[0])>abs(d[1]) else (0,d[1]);h=math.hypot(*k)+.01;fr+=pelo(x-k[0]/h*8,y-k[1]/h*8,k[0]/h+r.gauss(0,.25),k[1]/h+r.gauss(0,.25),r.uniform(14,26),r.uniform(3,5),tinta(C,max(.1,min(.95,lu(x,y)+r.gauss(.1,.2)))),r.uniform(-.1,.1))
    salva('pezza',f'<g transform="translate(42 250) scale(.93)"><path d="{path(Q)}" fill="{INK}" stroke="{INK}" stroke-width="13" stroke-linejoin="round"/>'+fr+clip(Q,c)+'</g>')
def corpo_ago(L=940,w=54,y=600,x0=130):   # punta a destra, cruna a sinistra
    q=lambda t:w*(.62+.38*math.sin(min(1,t/.16)*math.pi/2))*(1-.10*t)*(1 if t<.62 else max(0,1-((t-.62)/.38)**1.7)**.9);K=60;U=[(x0+L*k/K,y-q(k/K)/2) for k in range(K+1)];D=[(x0+L*k/K,y+q(k/K)/2) for k in range(K+1)];Q=U+D[::-1];c=''
    for k in range(K):
        for j in range(8):
            m=-1+j/4;t=k/K;h=q(t)/2;n=m+.125;l=.42+.62*(-n*LU[1]*-1*-1 if 0 else (n*LU[1]))+.34*math.sqrt(max(0,1-n*n))+.12*math.sin(t*9)+random.gauss(0,.012);c+=f'<path d="{path([(x0+L*t-1,y+m*h),(x0+L*(t+1/K)+2,y+m*h),(x0+L*(t+1/K)+2,y+(m+.27)*h),(x0+L*t-1,y+(m+.27)*h)])}" fill="{tinta(AC,max(0,min(1,l)))}"/>'
    c+=brush([(x0+150,y-w*.20),(x0+L*.5,y-w*.22),(x0+L*.93,y-2)],w*.15,.2,.4,'#ffffff',.95,j=0)+sf(x0+L*.72,y+w*.2,150,6,'#2a2440',.6,0)
    ey=f'<ellipse cx="{x0+98}" cy="{y}" rx="62" ry="{w*.19:.1f}" fill="{INK}"/><path d="M{x0+44} {y+w*.2:.1f}Q{x0+98} {y+w*.36:.1f} {x0+152} {y+w*.2:.1f}" stroke="#ffffff" stroke-width="3" fill="none" opacity=".8"/>'
    return f'<path d="{path(Q)}" fill="{INK}" stroke="{INK}" stroke-width="22" stroke-linejoin="round"/>'+clip(Q,c)+ey
def ago_():random.seed(12);salva('ago',corpo_ago())
def calata():   # l'ago che scende dal condotto: il filo passa nella cruna e si annoda
    random.seed(13);R=random.Random(13);a=f'<g transform="translate(600 640) rotate(90) scale(.72) translate(-600 -600)">{corpo_ago(w=62)}</g>';e=(600,640-(600-228)*.72)
    dietro=seta([(600,-40),(603,120),(597,230),(588,300),(e[0]-4,e[1]+4)],15,R);avanti=seta([(e[0]-2,e[1]),(622,e[1]-46),(610,e[1]-100),(590,e[1]-128),(606,e[1]-146),(622,e[1]-128),(600,e[1]-112),(578,e[1]-98),(570,e[1]-60),(566,e[1]-20)],13,R,0,7)
    salva('calata',dietro+a+avanti)
def rocchetto():
    random.seed(14);R=random.Random(14);cx=600
    def piatto(y,rx,ry,h):   # un disco di legno: fianco e faccia di sopra
        F=[(cx+rx*math.cos(t/40*6.283),y+ry*math.sin(t/40*6.283)) for t in range(40)];L=[(cx+rx*math.cos(t/20*math.pi),y+ry*math.sin(t/20*math.pi)) for t in range(21)];fi=L+[(x,b+h) for x,b in L[::-1]];c=''
        for k in range(40):a0,a1=k/40*math.pi,(k+1.4)/40*math.pi;l=.40+.42*(math.cos(a0)*LU[0]+.55*math.sin(a0))+R.gauss(0,.03);c+=f'<path d="{path([(cx+rx*math.cos(a0),y+ry*math.sin(a0)-3),(cx+rx*math.cos(a1),y+ry*math.sin(a1)-3),(cx+rx*math.cos(a1),y+h+ry*math.sin(a1)),(cx+rx*math.cos(a0),y+h+ry*math.sin(a0))])}" fill="{tinta(LE,max(0,min(1,l)))}"/>'
        c+=''.join(brush([(cx+rx*math.cos(a)+R.uniform(-2,2),y+ry*math.sin(a)+h*u) for a in np.linspace(.2+R.random()*1.4,1.6+R.random()*1.3,5)],3,.3,.5,'#3a1820',.5) for u in(.25,.45,.62,.8) for _ in(0,1))
        f=f'<path d="{path(F)}" fill="{LE[1]}"/>'+sf(cx-rx*.35,y-ry*.3,rx*.6,ry*.5,LE[0],.95,1)+sf(cx+rx*.6,y+ry*.4,rx*.45,ry*.5,'#4a2220',.8,1)+''.join(f'<ellipse cx="{cx+R.uniform(-6,6):.0f}" cy="{y+R.uniform(-3,3):.0f}" rx="{rx*q:.0f}" ry="{ry*q:.0f}" fill="none" stroke="#4a2220" stroke-width="3" opacity=".5"/>' for q in(.34,.46,.6,.72,.86))+f'<ellipse cx="{cx}" cy="{y}" rx="{rx*.20:.0f}" ry="{ry*.24:.0f}" fill="{INK}"/>'+brush([(cx+rx*.20*math.cos(a),y+ry*.24*math.sin(a)) for a in(.4,1.2,2,2.8)],6,.3,.3,LE[0])
        return f'<path d="{path(fi)}" fill="{INK}" stroke="{INK}" stroke-width="24" stroke-linejoin="round"/><path d="{path(F)}" fill="{INK}" stroke="{INK}" stroke-width="24"/>'+clip(cr(fi,True,2),c)+clip(F,f)+brush([(cx+rx*.985*math.cos(a),y+ry*.985*math.sin(a)) for a in np.linspace(.15,3.0,12)],6,.3,.3,'#ffd8a0',.9)
    o=f'<ellipse cx="620" cy="1010" rx="300" ry="60" fill="#0a0412" opacity=".6" filter="url(#b1)"/>'+piatto(890,272,78,58)
    W=lambda t:196+34*math.sin(math.pi*min(1,max(0,t)))**.7;y0,y1=330,872;Z=[(cx-W(k/20),y0+(y1-y0)*k/20) for k in range(21)]+[(cx+W(k/20),y0+(y1-y0)*k/20) for k in range(20,-1,-1)];o+=f'<path d="{path(Z)}" fill="{INK}" stroke="{INK}" stroke-width="22" stroke-linejoin="round"/><ellipse cx="{cx}" cy="{y1}" rx="200" ry="56" fill="{INK}"/>'
    for k in range(30):   # giri di seta, uno accanto all'altro, un po' storti
        t=k/29;y=y0+(y1-y0)*t;w=W(t)+R.uniform(-3,6);st=R.uniform(-9,9)+(16 if k%7==3 else 0);P=[(cx+w*math.cos(a),y+54*math.sin(a)+st*math.cos(a)) for a in np.linspace(math.pi,0,17)];o+=f'<path d="{path(P,False)}" fill="none" stroke="#1c1028" stroke-width="25" stroke-linecap="round"/>'
        for j in range(16):
            n=math.cos(math.pi*(1-(j+.5)/16));l=.34+.52*(n*LU[0]+math.sqrt(1-n*n)*.62)+.10*(1-2*t)*.6+R.gauss(0,.03);a,b=P[j],P[j+1];o+=f'<path d="M{a[0]:.1f} {a[1]:.1f}L{b[0]:.1f} {b[1]:.1f}" stroke="{tinta(SE,max(0,min(1,l)))}" stroke-width="17" stroke-linecap="round"/><path d="M{a[0]:.1f} {a[1]-4:.1f}L{b[0]:.1f} {b[1]-4:.1f}" stroke="{tinta(SE,max(0,min(1,l+.25)))}" stroke-width="4.5" stroke-linecap="round" opacity=".9"/>'
    o+=seta([(cx+205,560),(cx+150,640),(cx+40,700),(cx-90,690),(cx-190,620)],19,R)+f'<ellipse cx="{cx}" cy="350" rx="214" ry="62" fill="#120818" opacity=".75" filter="url(#b0)"/>'+piatto(270,272,78,58)
    o+=seta([(cx+208,556),(cx+262,600),(cx+300,700),(cx+262,800),(cx+318,900),(cx+396,930)],19,R)
    salva('rocchetto',o)
def nodo():   # un groviglio vero: un filo solo che gira su se' stesso
    random.seed(15);R=random.Random(15);cx,cy=600,600;P=[(40,640),(190,600)]
    for k in range(50):a=k*1.16+R.uniform(-.12,.12);r=(40+240*abs(math.sin(k*.61+.4))**.8)*R.uniform(.9,1.06);P.append((cx+r*1.12*math.cos(a),cy+r*.88*math.sin(a)))
    P+=[(1000,590),(1160,560)];salva('nodo',f'<ellipse cx="620" cy="650" rx="330" ry="250" fill="#0a0412" opacity=".55" filter="url(#b1)"/>'+seta(P,46,R,0,12,('#ffffff','#cdbce0','#5a4676')))
def ragna():   # la ragnatela tesa tra lo stipite e il tubo, con le Spore che ci restano attaccate
    random.seed(16);R=random.Random(16);c=np.array([560,520.]);A=[(150,60),(470,20),(800,40),(1010,190),(1040,520),(1010,860),(760,1150),(430,1120),(190,900),(150,480)];o=''
    st=lambda P,w,op=1:f'<path d="{path(cr(P,False,8),False)}" fill="none" stroke="{INK}" stroke-width="{w+7}" stroke-linecap="round" opacity="{op*.75}"/><path d="{path(cr(P,False,8),False)}" fill="none" stroke="#cdbfe0" stroke-width="{w}" stroke-linecap="round" opacity="{op}"/><path d="{path([(x-1.4,y-1.4) for x,y in cr(P,False,8)],False)}" fill="none" stroke="#ffffff" stroke-width="{w*.35:.1f}" stroke-linecap="round" opacity="{op*.9}"/>'
    A=[np.array(a,float) for a in A];Ra=[a-c for a in A]
    for a in A:m=(a+c)/2+np.array([R.uniform(-6,6),10]);o+=st([tuple(a),tuple(m),tuple(c)],7)
    K=[];
    for g in range(9):
        q=.15+.087*g
        for i in range(10):
            if g>6 and i in(3,4) or R.random()<.05:continue
            p,z=c+Ra[i]*q*R.uniform(.97,1.03),c+Ra[(i+1)%10]*(q+.0087)*R.uniform(.97,1.03);m=(p+z)/2;m=m+(c-m)*.13+np.array([0,7]);o+=st([tuple(p),tuple(m),tuple(z)],4.6,.95)
            if R.random()<.10:K.append(tuple(m))
    o+=st([tuple(c+Ra[3]*.76),(905,330),(930,430),(918,470)],4.6)
    for x,y in K:   # gocce di Spore
        r=R.uniform(13,24);o+=f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{r*2.1:.0f}" fill="#b6f04a" opacity=".28" filter="url(#b0)"/><circle cx="{x:.0f}" cy="{y:.0f}" r="{r+4:.0f}" fill="{INK}"/><circle cx="{x:.0f}" cy="{y:.0f}" r="{r:.0f}" fill="#6f9a2c"/><circle cx="{x-r*.15:.0f}" cy="{y-r*.15:.0f}" r="{r*.72:.0f}" fill="#a8dc4a"/><circle cx="{x-r*.35:.0f}" cy="{y-r*.4:.0f}" r="{r*.28:.0f}" fill="#fbffe0"/>'
    salva('ragna',o)
def spillo(x,y,a,l,c):   # uno dei suoi, piantato nel coccio
    d=(math.cos(a),math.sin(a));p=[(x,y),(x+d[0]*l/2,y+d[1]*l/2),(x+d[0]*l,y+d[1]*l)];b=p[2];return sf(x+4,y+4,10,7,'#0a0412',.7,0)+brush(p,15,.05,.05,INK,mn=.8,j=0)+brush(p,7,.05,.05,'#c4c8d8',mn=.8,j=0)+f'<circle cx="{b[0]:.0f}" cy="{b[1]:.0f}" r="21" fill="{INK}"/><circle cx="{b[0]:.0f}" cy="{b[1]:.0f}" r="15" fill="{c[1]}"/><circle cx="{b[0]-3:.0f}" cy="{b[1]-4:.0f}" r="9" fill="{c[0]}"/><circle cx="{b[0]-5:.0f}" cy="{b[1]-6:.0f}" r="3" fill="#fff"/>'
def giro(P,w,R,fa=46):   # un giro di filo attorno a qualcosa di tondo: ai due capi si scurisce e sparisce dietro
    i=nuovo();Q=[tuple(p) for p in ris(P,4)];L=[math.dist(a,b) for a,b in zip(Q,Q[1:])];T=sum(L);m='';d=0
    for k,(a,b) in enumerate(zip(Q,Q[1:])):d+=L[k];v=max(0,min(1,min(d,T-d)/fa));m+=f'<path d="M{a[0]:.1f} {a[1]:.1f}L{b[0]:.1f} {b[1]:.1f}" stroke="rgb({int(255*v**.8)},{int(255*v**.8)},{int(255*v**.8)})" stroke-width="{w*4:.0f}"/>'
    e=''.join(brush(q,w*1.1,.1,.6,'#0c0512',.6) for q in(Q[:max(3,int(len(Q)*fa/T))],Q[::-1][:max(3,int(len(Q)*fa/T))]))
    return f'<mask id="m{i}" maskUnits="userSpaceOnUse" x="0" y="0" width="1200" height="1200">{m}</mask><g mask="url(#m{i})">{seta(P,w,R)}{e}</g>'
def legatura():   # stessa inquadratura del vaso: ogni ramo e' preso da due giri e tirato giu' fino al filo che stringe il collo del vaso
    random.seed(17);R=random.Random(17);o='';SP=((('#ff9a4a','#c4481c')),('#fff4d0','#c49a4c'),('#d8f0e4','#3f8a7c'))
    o+=seta([(352,650),(376,720),(420,800),(470,868),(492,926)],10,R)+seta([(862,618),(846,700),(806,790),(748,868),(722,926)],10,R)+seta([(604,680),(616,760),(598,850),(608,942)],10,R)
    for c,u,a in(((348,628),(.93,-.36),74),((866,596),(.95,.30),76)):   # rami di lato
        v=(-u[1],u[0])
        for q in(-13,13):o+=giro([(c[0]+u[0]*t*a+v[0]*(q+22*(1-t*t)),c[1]+u[1]*t*a+v[1]*(q+22*(1-t*t))) for t in(-1,-.6,0,.6,1)],10,R,34)
    for q in(-14,13):o+=giro([(456,632+q),(516,664+q),(602,680+q),(690,664+q),(752,630+q)],11,R,48)   # cima
    for q in(-13,13):o+=giro([(396,902+q),(470,934+q),(604,950+q),(736,934+q),(806,900+q)],12,R,44)   # collo del vaso
    o+=spillo(492,934,-2.0,54,SP[0])+spillo(608,952,-1.45,58,SP[1])+spillo(722,932,-1.1,54,SP[2])
    salva('legatura',o)
def legatura_dente():   # la stessa, per chi ha un collo solo: due giri attorno alla trachea, uno per foglia, poi giu' fino al coccio
    random.seed(19);R=random.Random(19);o='';SP=((('#ff9a4a','#c4481c')),('#fff4d0','#c49a4c'),('#d8f0e4','#3f8a7c'))
    o+=seta([(404,812),(424,856),(456,896),(490,930)],10,R)+seta([(802,812),(784,858),(754,896),(722,928)],10,R)+seta([(604,748),(618,806),(600,872),(608,942)],10,R)
    for x,y,i in((402,797,-9),(806,797,9)):   # le foglie grandi, prese a meta' della costa
        for q in(-13,13):o+=giro([(x+q-i,y-62),(x+q+i*.6,y-32),(x+q+i*1.4,y),(x+q+i*.8,y+32),(x+q-i*.6,y+60)],10,R,32)
    for q in(-13,13):o+=giro([(552,726+q),(574,739+q),(602,744+q),(630,739+q),(652,725+q)],10,R,17)   # il collo
    for q in(-13,13):o+=giro([(396,902+q),(470,934+q),(604,950+q),(736,934+q),(806,900+q)],12,R,44)   # il vaso
    o+=spillo(492,934,-2.0,54,SP[0])+spillo(608,952,-1.45,58,SP[1])+spillo(722,932,-1.1,54,SP[2])
    salva('legatura-dente',o)
def legatura_capel():   # la treccia e' una sola: tre giri alla base, come un elastico, poi giu' ai lati della fronte fino al coccio
    random.seed(23);R=random.Random(23);SP=((('#ff9a4a','#c4481c')),('#fff4d0','#c49a4c'),('#d8f0e4','#3f8a7c'));o=seta([(528,704),(494,752),(462,806),(456,860),(490,930)],10,R)+seta([(676,704),(710,752),(742,806),(752,860),(722,928)],10,R)
    for q in(-22,0,22):o+=giro([(504,682+q),(546,699+q),(602,707+q),(658,699+q),(700,681+q)],11,R,20)
    for q in(-13,13):o+=giro([(396,902+q),(470,934+q),(604,950+q),(736,934+q),(806,900+q)],12,R,44)
    o+=spillo(602,708,-1.35,50,SP[1])+spillo(492,934,-2.0,54,SP[0])+spillo(722,932,-1.1,54,SP[2])
    salva('legatura-capel',o)
def legatura_orecchio():   # al teschio fa da museruola: tre giri attorno alle mascelle e alla proboscide, poi giu' fino al coccio
    random.seed(29);R=random.Random(29);SP=((('#ff9a4a','#c4481c')),('#fff4d0','#c49a4c'),('#d8f0e4','#3f8a7c'));o=seta([(500,736),(482,790),(466,850),(470,898),(490,930)],10,R)+seta([(694,738),(716,790),(738,850),(738,898),(722,928)],10,R)
    for q in(-23,0,23):o+=giro([(476,704+q),(530,727+q),(596,738+q),(662,731+q),(712,710+q)],11,R,26)
    for q in(-13,13):o+=giro([(396,902+q),(470,934+q),(604,950+q),(736,934+q),(806,900+q)],12,R,44)
    o+=spillo(596,741,-1.75,50,SP[1])+spillo(492,934,-2.0,54,SP[0])+spillo(722,932,-1.1,54,SP[2])
    salva('legatura-orecchio',o)
for n in(sys.argv[1:] or('pezza','ago','calata','rocchetto','nodo','ragna','legatura','legatura-dente','legatura-capel','legatura-orecchio')):{'ago':ago_,'legatura-dente':legatura_dente,'legatura-capel':legatura_capel,'legatura-orecchio':legatura_orecchio}.get(n,globals().get(n))()
