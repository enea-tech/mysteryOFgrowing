from china import *
import re
random.seed(21)
SK,SH,DK,HI,HH,RIM='#a88690','#75546a','#46324c','#cdaaa6','#efd9c6','#b6f04a'
CA,CS,CD,CL='#aeaabd','#746c8c','#423a59','#e6e2ea'
VI,VS,VL='#6d2638','#3d1424','#9c4650'
X0=612
o=[]
def tr(P,c,s=''):return f'<path d="{path(cr(P,True))}" fill="{c}" {s}/>'
def clip(i,P,c):return f'<clipPath id="{i}"><path d="{path(cr(P,True))}"/></clipPath><g clip-path="url(#{i})">{c}</g>'
FACE=[(612,372),(704,388),(772,440),(800,520),(806,596),(796,664),(768,724),(752,778),(736,828),(700,872),(658,908),(612,920),(566,908),(524,872),(490,828),(474,778),(456,724),(428,664),(418,596),(424,520),(452,440),(520,388)]
EL=[(440,552),(402,540),(378,584),(384,648),(404,704),(430,716),(450,660)];ER=[(786,552),(826,536),(850,582),(842,648),(822,706),(796,716),(778,660)]
HAIR=[(560,52),(636,70),(700,40),(772,62),(800,112),(870,150),(906,230),(896,296),(938,352),(936,430),(886,484),(850,556),(806,560),(780,480),(712,418),(612,398),(512,418),(446,480),(420,560),(372,556),(330,506),(322,440),(288,384),(296,300),(352,256),(372,170),(430,96),(496,60)]
SCI=[(470,996),(350,1034),(226,1090),(146,1166),(110,1270),(1116,1270),(1084,1166),(1004,1088),(880,1032),(756,994)]
NECK=[(526,840),(530,930),(514,1030),(612,1090),(716,1030),(696,930),(704,840)]
# anello
RX,RY,RR,RC=424,84,9,(612,268)
def an(a,k=1.0):
    a=math.radians(a);x,y=math.cos(a)*RX*k,math.sin(a)*RY*k;r=math.radians(RR);return (RC[0]+x*math.cos(r)-y*math.sin(r),RC[1]+x*math.sin(r)+y*math.cos(r))
def fascia(a0,a1):
    n=60;s='';arc=lambda k:[an(a0+(a1-a0)*i/n,k) for i in range(n+1)]
    f=lambda k,k2,c:f'<path d="{path(arc(k)+arc(k2)[::-1])}" fill="{c}"/>'
    s+=f(1.075,.835,INK)+f(1.05,.955,'#a8742a')+f(1.045,1.012,'#dfae4c')+f(.93,.862,'#7c5590')+f(.925,.9,'#ab84ba')
    for i in range(70):
        a=a0+(a1-a0)*random.random();k=random.uniform(.875,1.04);x,y=an(a,k);s+=f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{random.uniform(1.4,3.6):.1f}" fill="{random.choice([INK,"#f3dc9a",INK])}" opacity=".8"/>'
    return s
def bigodino(a,rot,z=1):
    x,y=an(a,.95);s=f'<g transform="translate({x:.0f} {y:.0f}) rotate({rot}) scale({z})">'
    s+=shape([(-58,-27),(0,-31),(58,-27),(64,0),(58,27),(0,31),(-58,27),(-64,0)],'#c9b98e',f'stroke="{INK}" stroke-width="15" stroke-linejoin="round"')+shape([(-56,4),(0,8),(58,2),(56,26),(0,29),(-56,25)],'#8d7650')+shape([(-50,-22),(0,-25),(46,-22),(0,-14),(-48,-13)],'#f1e6c2')
    for i in range(5):
        for j in(-1,0,1):s+=f'<ellipse cx="{-42+i*21+(j%2)*8}" cy="{j*15}" rx="5" ry="3.8" fill="{INK}"/>'
    return s+f'<ellipse cx="59" cy="0" rx="13" ry="26" fill="#6d5a3c" stroke="{INK}" stroke-width="8"/><ellipse cx="60" cy="0" rx="6" ry="15" fill="{INK}"/>'+brush([(-20,-38),(-10,0),(-18,38)],9)+brush([(-20,-34),(-10,0),(-18,34)],4,c='#d9a45a')+'</g>'
o.append('@TESTA')
o.append(fascia(180,360))
# ── mestolo come spillone
o.append(brush([(640,330),(800,170),(930,40)],44,.01,.01,mn=1)+brush([(640,330),(800,170),(930,40)],23,.01,.01,'#7a4a2a',mn=1)+brush([(634,322),(794,162),(924,34)],7,.01,.1,'#c08a52')+brush([(700,276),(780,200),(850,128)],4,.3,.5))
MES=[(872,44),(910,14),(968,8),(1016,40),(1026,92),(996,136),(944,146),(896,118)]
o.append(tr(MES,'#8a5a34',f'stroke="{INK}" stroke-width="18"')+shape([(890,58),(930,34),(980,38),(1004,76),(990,116),(950,126),(906,104)],'#2e1a14')+shape([(912,84),(950,74),(996,84),(986,114),(950,122),(914,104)],'#6f9a2c')+shape([(926,86),(956,80),(982,88),(954,92)],'#c9e86a')+f'<circle cx="942" cy="104" r="7" fill="#c9e86a"/><circle cx="970" cy="106" r="5" fill="#c9e86a"/>'+hatch([(1018,60),(1016,110),(970,142)],[(1000,66),(998,104),(962,126)],12,5,0)+brush([(880,52),(918,24),(964,18)],6,.2,.4,'#d9a068'))
# ── massa dei capelli
c=tr(HAIR,CS)
for x,y,rx,ry,k,q in[(470,170,150,120,CA,.9),(780,360,120,220,CD,.9),(620,120,150,70,'#8f7aa8',.7),(400,420,70,120,'#9a6f8e',.55),(720,200,80,80,'#a8674a',.35)]:c+=f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="{k}" opacity="{q}" filter="url(#b)"/>'
# un'unica massa: ciocche che seguono un flusso con piu' vortici, come una nebulosa
VO=[(545,205,165,1),(772,232,128,-1),(402,338,118,-1),(846,392,104,1),(388,486,74,1),(690,96,84,1)]
def flusso(x,y):
    fx,fy=(x-612)*.0011,-.28-(560-y)*.0004;top=1;near=9
    for cx,cy,r,d in VO:
        dx,dy=x-cx,y-cy;q=math.hypot(dx,dy)+1e-3;w=math.exp(-(q/r)**2*1.15)*2.2;near=min(near,q/r);fx+=w*(-dy*d-dx*.34)/q;fy+=w*(dx*d-dy*.34)/q
    k=math.hypot(fx,fy)+1e-6;return fx/k,fy/k,near
def ciocca(x,y,n,st=9):
    P=[(x,y)];nn=[]
    for _ in range(n):
        a,b_,q=flusso(x,y);a2,b2,_q=flusso(x+a*st/2,y+b_*st/2);x+=a2*st;y+=b2*st;P.append((x,y));nn.append(q)
    return P[::3]+[P[-1]] if len(P)%3!=1 else P[::3],sum(nn)/len(nn)
def dentro(P,x,y):
    c_=False
    for (a,b_),(d_,e_) in zip(P,P[1:]+P[:1]):
        if (b_>y)!=(e_>y) and x<(d_-a)*(y-b_)/(e_-b_)+a:c_=not c_
    return c_
def luce(x,y):   # alto a sinistra chiaro, solchi fra i vortici scuri
    v=.62-(x-612)*.00085-(y-280)*.0011
    b=min(VO,key=lambda o_:math.hypot(x-o_[0],y-o_[1])/o_[2]);q=math.hypot(x-b[0],y-b[1])/b[2];v+=.30*(-(x-b[0])*.6-(y-b[1])*.8)/b[2]-.34*max(0,q-.8);return v
SC=['#2c2540','#443b5c','#5f5678','#7d7596','#9d97b0','#bcb8c8','#dad7e0','#f3efec']
HP=cr(HAIR,True)[::6];random.seed(77)
for ln,(N,wa,wb,la,lb,dv,op) in enumerate(((420,13,20,18,34,-.12,1),(620,7,12,18,40,.0,.95),(520,3.5,7,16,40,.13,.9))):
    for _ in range(N):
        while 1:
            x,y=random.uniform(310,915),random.uniform(60,565)
            if dentro(HP,x,y):break
        P,q=ciocca(x,y,random.randint(la,lb));mx,my=P[len(P)//2];v=luce(mx,my)+dv+random.gauss(0,.07);k=max(0,min(7,int(v*8)));c+=brush(P,random.uniform(wa,wb),.35,.6,SC[k],op,j=.03)
for _ in range(120):
    x,y=random.uniform(320,905),random.uniform(70,560);P,q=ciocca(x,y,random.randint(14,34))
    if dentro(HP,x,y):c+=brush(P,random.uniform(3.5,7.5),.4,.7,INK,.9)
for cx,cy,r,d in VO:
    for z in range(3):
        a=z*2.1+cx;P,q=ciocca(cx+math.cos(a)*r*.98,cy+math.sin(a)*r*.98,46);c+=brush(P,[13,9,7][z],.3,.45)
    c+=f'<circle cx="{cx}" cy="{cy}" r="{r*.055:.1f}" fill="#fff3c0"/>'
for _ in range(110):
    x,y=random.uniform(330,900),random.uniform(80,540)
    if luce(x,y)<.45:c+=f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{random.choice([1.6,2.2,3.2,4.2])}" fill="#fff6dc"/>'
o.append(clip('ca',HAIR,c)+brush(HAIR,17,closed=True))
o.append(brush([(800,124),(858,160),(890,232),(882,300),(920,358),(918,424),(872,474)],8,.4,.4,RIM,.85))
# ── velo che scende dai capelli
VE=[(398,470),(372,600),(352,740),(366,880),(420,1010),(612,1060),(806,1010),(860,880),(874,740),(852,600),(826,470)]
ve=tr(VE,'#33263f')+shape([(700,600),(720,900),(660,1060),(900,1060),(900,560)],'#1f1628')+shape([(392,560),(366,740),(384,880),(410,960),(404,820),(408,680)],'#5a4868')
for k in range(9):
    t=k/8;x=386+t*452;ve+=brush([(x,600),(x+(612-x)*-.08,780),(x+(612-x)*.12,1010)],[10,5,8][k%3],.2,.3)
ve+=''.join(f'<circle cx="{x}" cy="{y}" r="4" fill="{"#8f7aa0" if x<612 else "#5e4d6c"}"/>' for r_,y in enumerate(range(640,1000,30)) for x in range(372+(r_%2)*14,870,28))
o.append(clip('ve',VE,ve)+brush(VE[:5],15,.1,.1)+brush(VE[6:],16,.1,.1)+brush([(866,610),(886,740),(872,870)],0.1)+brush([(846,620),(864,740),(850,870),(806,990)],7,.3,.3,RIM,.8))
o.append('@COLLO')
# ── collo
o.append(clip('cn',NECK,tr(NECK,SH)+shape([(520,830),(530,920),(612,962),(700,918),(710,830)],DK)+shape([(650,900),(690,1000),(660,1100),(740,1100),(730,840)],DK)+shape([(540,960),(552,1010),(566,1060),(572,1000),(560,950)],SK)+brush([(560,930),(576,990),(596,1060)],10)+brush([(668,930),(652,990),(628,1060)],10)+brush([(610,950),(606,1000),(612,1050)],6)+hatch([(530,900),(612,950),(700,900)],[(536,990),(612,1040),(690,990)],22,5,.03))+brush([(528,850),(530,930),(518,1010)],14)+brush([(702,850),(698,930),(712,1010)],14))
# ── abito nero e colletto alto di pizzo
o.append(tr([(480,1000),(612,1050),(744,1000),(860,1270),(360,1270)],'#231a2b')+hatch([(640,1080),(700,1120),(760,1200)],[(600,1200),(660,1240),(720,1270)],16,5,op=.9)+brush([(500,1080),(540,1160),(556,1250)],6,.3,.5,'#54455f'))
COL=[(500,928),(556,964),(612,974),(668,964),(724,928),(730,1000),(748,1076),(612,1122),(476,1076),(494,1000)]
o.append(clip('co',COL,tr(COL,'#2e2338')+shape([(500,930),(560,966),(566,1110),(470,1080)],'#4c3c58')+shape([(690,940),(730,920),(760,1090),(660,1110)],'#191220')
  +''.join(f'<g transform="translate({x} {y})"><path d="M0 -15C10 -8 10 8 0 15C-10 8 -10 -8 0 -15Z" fill="none" stroke="{"#8f7aa0" if x<640 else "#5e4d6c"}" stroke-width="4"/><circle r="3.4" fill="{"#b9a4c6" if x<640 else "#7c6a8c"}"/></g>' for r,y in enumerate((992,1028,1064)) for x in range(486+(r%2)*17,745,34)))
  +''.join(f'<circle cx="{x}" cy="{y}" r="15" fill="#2e2338" stroke="{INK}" stroke-width="7"/><circle cx="{x}" cy="{y}" r="5" fill="{INK}"/><path d="M{x-9} {y-6}Q{x} {y-15} {x+8} {y-8}" stroke="#a08ab0" stroke-width="3" fill="none"/>' for x,y in((502,922),(528,940),(556,954),(584,962),(612,965),(640,962),(668,954),(696,940),(722,922)))+brush([(494,936),(490,1004),(474,1078)],13,.05,.1)+brush([(730,936),(734,1004),(750,1078)],14,.05,.1))
# ── scialle
SL=[(478,1040),(440,1012),(350,1034),(226,1090),(146,1166),(104,1280),(600,1280),(590,1210),(540,1140)];SR=[(746,1040),(786,1010),(880,1032),(1004,1088),(1084,1166),(1120,1280),(560,1280),(610,1204),(690,1130)]
def sci(P,i,m):
    X=(lambda x:1224-x) if m else (lambda x:x)
    c=tr(P,VI)+shape([(X(500),1040),(X(470),1110),(X(480),1200),(X(520),1280),(X(660),1280),(X(560),1150)],VS)+shape([(X(300),1060),(X(220),1110),(X(170),1190),(X(210),1170),(X(280),1100),(X(380),1050)],VL if not m else '#81333f')+shape([(X(120),1200),(X(180),1220),(X(250),1290),(X(90),1290)],VS)
    # ricamo di lune e stelle
    for x,y,r in((330,1100,24),(236,1180,20),(400,1176,22),(320,1240,18),(456,1250,16)):
        x=X(x);g='#d9a45a' if not m else '#a8742a';c+=f'<g transform="translate({x} {y}) rotate(-24) scale({r/20})"><path d="M6 -22A22 22 0 1 0 6 22A40 40 0 0 1 6 -22Z" fill="{g}" stroke="{INK}" stroke-width="6" stroke-linejoin="round"/></g>'+''.join(f'<path d="M{x+dx-q} {y+dy}L{x+dx} {y+dy-q*.4}L{x+dx+q} {y+dy}L{x+dx} {y+dy+q*.4}ZM{x+dx} {y+dy-q}L{x+dx+q*.4} {y+dy}L{x+dx} {y+dy+q}L{x+dx-q*.4} {y+dy}Z" fill="{g}"/>' for dx,dy,q in((44,-18,9),(-40,14,8)))
    c+=hatch([(X(500),1050),(X(520),1130),(X(590),1240)],[(X(420),1060),(X(430),1150),(X(490),1260)],22,6,.06*(-1 if m else 1))+hatch([(X(136),1190),(X(210),1100),(X(330),1046)],[(X(190),1240),(X(260),1150),(X(350),1090)],20,6)+brush([(X(430),1030),(X(390),1110),(X(410),1230)],10)+brush([(X(300),1056),(X(270),1140),(X(290),1260)],8)
    s=clip(i,P,c)+brush(P,19,closed=True)
    B=cr([(X(470),1036),(X(536),1138),(X(588),1210),(X(600),1280)]);return s+''.join(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="10" fill="{"#c79a3a" if not m else "#a8742a"}" stroke="{INK}" stroke-width="6"/>' for x,y in B[3::5])
o.append(sci(SR,'sr',1)+sci(SL,'sl',0))
o.append(brush([(800,1006),(884,1030),(1008,1086),(1090,1166),(1120,1250)],8,.2,.2,RIM,.85)+brush([(420,1014),(346,1034),(222,1090),(140,1166)],7,.2,.2,'#d9834a',.85))
# ── perle, due giri
for dy,r in((0,13),(38,15)):
    Q=cr([(492,1052),(530,1100+dy*.8),(612,1128+dy),(694,1100+dy*.8),(732,1052)],n=22);d=0;l=Q[0]
    for q in Q:
        d+=math.hypot(q[0]-l[0],q[1]-l[1]);l=q
        if d>=r*2+1:
            d=0;x,y=q;o.append(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{r+3}" fill="{INK}"/><circle cx="{x:.0f}" cy="{y:.0f}" r="{r-2}" fill="{"#d8cbb8" if x<650 else "#a3958f"}"/><path d="M{x-r*.7:.0f} {y+r*.2:.0f}A{r*.75:.0f} {r*.75:.0f} 0 0 0 {x+r*.75:.0f} {y+r*.1:.0f}Q{x:.0f} {y+r*.6:.0f} {x-r*.7:.0f} {y+r*.2:.0f}Z" fill="#7a6678"/><circle cx="{x-r*.3:.0f}" cy="{y-r*.35:.0f}" r="{r*.24:.0f}" fill="#fffaf0"/>')
# cammeo: occhio che guarda di lato
o.append(f'<g transform="translate(612 1034)"><ellipse rx="50" ry="60" fill="{INK}"/><ellipse rx="43" ry="53" fill="#a8742a"/><path d="M-38 18A43 53 0 0 1 14 -50A40 49 0 0 0 -38 18Z" fill="#f0cc6c"/><ellipse rx="32" ry="42" fill="{INK}"/><ellipse rx="27" ry="37" fill="#3d1424"/><path d="M-25 2Q0 -26 25 2Q0 22 -25 2Z" fill="#efe0be" stroke="{INK}" stroke-width="5"/><circle cx="6" cy="0" r="10.500" fill="#8fae3d"/><ellipse cx="7" cy="0" rx="3.4" ry="8" fill="{INK}"/><circle cx="2" cy="-4" r="2.6" fill="#fff"/></g>'+''.join(f'<circle cx="{612+math.cos(a)*46:.0f}" cy="{1034+math.sin(a)*56:.0f}" r="5" fill="#f3dc9a" stroke="{INK}" stroke-width="3"/>' for a in[k*.5236 for k in range(12)]))
o.append('@TESTA')
# ── orecchie
for P,m in((EL,0),(ER,1)):
    X=(lambda x:1228-x) if m else (lambda x:x);o.append(tr(P,SH if not m else DK)+shape([(X(398),566),(X(390),620),(X(406),680),(X(414),640),(X(424),584)],SK if not m else SH)+brush(P,14,closed=True)+brush([(X(426),580),(X(402),600),(X(404),650),(X(424),670)],7,.3,.3))
# ── volto
random.seed(5)
f=tr(FACE,SK)
for x,y,rx,ry,k,q in[(520,470,90,90,HI,.8),(760,660,110,260,SH,.95),(500,700,60,50,'#b0665a',.55),(712,700,60,50,'#8a4650',.5),(612,440,120,40,'#8a7aa0',.5),(612,880,90,40,'#7d6478',.6),(612,690,50,60,'#b0705f',.4)]:f+=f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="{k}" opacity="{q}" filter="url(#b)"/>'
f+=(shape([(704,380),(738,450),(752,520),(790,590),(778,650),(724,700),(716,760),(700,820),(660,868),(620,930),(760,930),(840,700),(830,480),(770,390)],SH)
 +shape([(776,440),(790,520),(796,590),(778,660),(734,716),(740,770),(722,830),(680,886),(660,930),(800,900),(850,620),(820,450)],DK)
 +shape([(420,600),(446,662),(492,706),(520,742),(520,800),(546,872),(500,850),(466,770),(440,710),(414,650)],SH)+shape([(486,740),(508,770),(516,820),(534,866),(496,836),(476,780)],DK)
 +shape([(716,716),(690,752),(690,810),(712,812),(740,770),(752,712)],DK)
 +shape([(436,560),(486,536),(546,548),(586,588),(588,640),(548,668),(480,664),(440,630)],SH)+shape([(638,588),(676,546),(738,534),(790,562),(784,634),(740,666),(676,668),(636,640)],SH)
 +shape([(556,560),(586,580),(590,630),(564,618)],DK)+shape([(668,560),(640,580),(636,632),(664,620)],DK)
 +shape([(400,430),(460,400),(560,392),(680,394),(780,420),(820,480),(760,452),(690,424),(612,416),(530,424),(462,454),(410,520)],SH)
 +shape([(584,600),(580,680),(566,734),(588,756),(614,762),(644,752),(662,734),(646,690),(640,600),(632,690),(612,740),(592,710)],SH))
f+=(shape([(604,590),(600,650),(594,704),(606,734),(622,722),(622,660),(618,600)],HI)+shape([(608,640),(606,690),(612,712),(616,680)],HH)
 +shape([(470,474),(520,440),(590,430),(560,456),(500,486)],HI)+shape([(488,474),(530,450),(566,446),(520,470)],HH)
 +shape([(436,662),(476,690),(530,694),(556,680),(530,714),(484,712),(450,694)],HI)+shape([(462,690),(500,700),(536,694),(506,708)],HH)
 +shape([(680,688),(720,694),(760,672),(742,704),(704,712)],SK)
 +shape([(582,878),(612,870),(640,876),(622,900),(594,900)],HI)+shape([(600,880),(616,877),(620,888),(604,890)],HH))
f+=dots(470,560,30,60,10,3,8,SH,.6)+dots(740,470,30,30,9,4,9,DK,.5)+dots(520,480,46,20,8,3,7,'#8a5a5e',.6)+dots(500,740,24,26,8,2,5,'#6d4456',.8)
f+=(hatch([(740,410),(784,480),(806,570),(800,660),(768,740),(750,800),(706,876)],[(690,430),(724,500),(748,570),(738,660),(700,730),(690,800),(650,850)],48,6.5,.1)
 +hatch([(424,650),(452,720),(478,790),(524,868)],[(470,680),(500,730),(520,790),(560,850)],24,6,-.1)
 +hatch([(424,470),(424,540),(424,610)],[(456,476),(452,540),(450,600)],14,4,.05)
 +hatch([(560,556),(588,588),(590,630)],[(530,566),(560,600),(562,634)],8,4.5,.05)+hatch([(664,556),(638,588),(636,632)],[(694,566),(666,600),(664,636)],8,4.5,.05)
 +hatch([(640,884),(676,870),(706,840)],[(604,922),(640,912),(684,880)],8,5,.05)+hatch([(470,424),(540,404),(690,404),(760,424)],[(484,452),(546,434),(684,434),(746,452)],26,5,0))
for P,w in[([(500,470),(560,454),(640,454),(712,472)],7),([(520,492),(580,478),(650,480),(700,494)],6),([(560,512),(612,504),(660,514)],5),([(600,540),(594,566),(600,592)],8),([(628,536),(634,566),(628,592)],8),
 ([(552,724),(520,750),(502,800),(510,836)],12),([(674,724),(706,748),(724,796),(716,834)],12),([(494,836),(516,862),(520,884)],8),([(732,832),(710,862),(706,882)],8),
 ([(436,626),(424,640),(422,660)],5),([(444,640),(436,662),(442,682)],5),([(786,622),(800,640),(800,664)],5),([(780,638),(788,662),(782,684)],5),([(434,610),(420,614),(416,626)],5),
 ([(456,672),(500,686),(548,680),(576,664)],6),([(770,670),(724,686),(676,680),(650,664)],6),([(466,700),(490,716),(500,740)],5),([(758,700),(734,716),(724,738)],5),([(580,872),(612,862),(642,870)],7)]:f+=brush(P,w,.35,.45)
f+=brush([(762,424),(800,510),(808,596),(798,668),(766,736),(752,790),(730,840),(690,886)],9,.4,.5,RIM,.8).replace('<path','<path transform="translate(-5 0)"')
o.append(clip('ch',FACE,f))
# ── occhi: uno vivo, uno velato con la galassia
random.seed(12)
pal=('#7b5a78','#a987a0')
LOOK=[(8,5),(4,5)]
e1=occhio(512,606,78,54,5,27,'#b9cf4a','#4a6420',LOOK[0],-1,1,1,pal);e2=occhio(714,602,78,54,-5,27,'#e3e2dc','#8e93a8',LOOK[1],1,1,2,pal)
x,y=LOOK[1];e2=e2.replace('<path d="'+'M','<path d="M');gal=f'<g transform="translate(714 602) rotate(-5) translate({x} {y})">'+''.join(brush([(math.cos(a+t*4)*(3+t*21),math.sin(a+t*4)*(3+t*21)*.8) for t in(0,.2,.4,.6,.8)],4.5,.2,.6,'#5e4a78') for a in(0,2.1,4.2))+'<circle r="4.500" fill="#fffbe6"/></g>'
e2=re.sub(r'<ellipse cx="4" cy="5" rx="[\d.]+" ry="[\d.]+" fill="#08050a"/>','<circle cx="4" cy="5" r="9" fill="#c9c6d2"/>',e2)
o.append(e1+e2+f'<clipPath id="gx"><rect x="640" y="600" width="150" height="40"/></clipPath><g clip-path="url(#gx)">{gal}</g>')
# ciglia lunghe e sopracciglia disegnate, sottili
for m in(0,1):
    X=(lambda x:1226-x) if m else (lambda x:x);d=-16 if m else 0
    for a,b_ in(((438,606),(410,590)),((446,596),(420,574)),((458,588),(438,562))):o.append(brush([(X(a[0]),a[1]),(X((a[0]+b_[0])/2-3),(a[1]+b_[1])/2+3),(X(b_[0]),b_[1])],8,.02,.8))
    o.append(brush([(X(582),540+d*.2),(X(540),506+d),(X(486),494+d),(X(440),520+d),(X(420),550+d*.7)],15,.15,.6)+brush([(X(566),524+d*.4),(X(530),504+d),(X(488),496+d)],4,.3,.5,'#7a5a78'))
# ── naso
o.append(brush([(574,690),(556,728),(566,752),(588,752)],10,.5,.3)+brush([(652,690),(672,728),(660,754),(638,752)],11,.5,.3)+shape([(580,738),(594,732),(602,746),(594,754)],INK)+shape([(626,746),(634,732),(650,738),(640,754)],INK)+brush([(598,760),(614,768),(630,760)],8))
# ── bocca dipinta, sorriso appena accennato
o.append(shape([(528,800),(568,790),(596,782),(613,788),(630,782),(660,788),(702,792),(664,806),(613,808),(562,808)],'#6d1f33')+shape([(546,808),(613,812),(684,802),(656,836),(613,846),(572,836)],'#8f2f42')+shape([(576,820),(604,824),(636,818),(608,834)],'#d08078')+brush([(512,790),(530,804),(570,808),(613,812),(660,806),(700,796),(722,774)],14,.2,.25)+brush([(536,798),(570,787),(596,780),(613,788),(632,780),(662,786),(696,790)],6,.4,.4)+brush([(556,834),(584,848),(613,852),(642,848),(670,832)],8,.4,.4)+brush([(506,778),(504,794),(512,808)],8)+brush([(726,758),(734,774),(728,792)],8))
for x,l in((556,9),(578,7),(650,8),(674,10)):o.append(brush([(x,776-l),(x+(613-x)*.05,779),(x+(613-x)*.07,786)],3,.6,.5,'#5a3a50'))
o.append(f'<circle cx="540" cy="762" r="7.500" fill="{INK}"/><circle cx="538" cy="760" r="2" fill="#7a5a68"/>')
o.append(brush(FACE,19,closed=True))
# ── attaccatura: ciocche davanti alla fronte
for P in([(612,424),(560,404),(480,414),(424,470),(408,548)],[(612,424),(664,404),(744,412),(800,466),(820,544)]):
    m=P[-1][0]>612;o.append(brush(P,56,.12,.3)+brush(P,38,.12,.3,CA if not m else CS)+brush([(x,y-9) for x,y in P],12,.2,.5,CL if not m else CA)+brush([(x,y+9) for x,y in P],6,.2,.4)+brush([(x,y-2) for x,y in P],4,.3,.4))
o.append(brush([(430,470),(416,540),(428,610),(414,660)],16,.1,.6)+brush([(430,470),(416,540),(428,610),(415,656)],7,.1,.6,CL))
# ── occhiali a mezzaluna, bassi sul naso
def lente(cx,rot,g):
    s=f'<g transform="translate({cx} 684) rotate({rot})">';D='M-62 -8H62C62 34 34 52 0 52C-34 52 -62 34 -62 -8Z'
    return s+f'<path d="{D}" fill="#d9e8c0" opacity=".2"/><path d="M-44 2L-20 2L-34 34Q-46 24 -44 2Z" fill="#fffbe6" opacity=".55"/><path d="M-8 2H2L-12 44L-20 42Z" fill="#fffbe6" opacity=".4"/><path d="{D}" fill="none" stroke="{INK}" stroke-width="16" stroke-linejoin="round"/><path d="{D}" fill="none" stroke="{g}" stroke-width="7" stroke-linejoin="round"/><path d="M-58 -9H30" stroke="#ffe9a8" stroke-width="3"/></g>'
o.append(brush([(574,686),(613,668),(652,686)],17,.02,.02,mn=.9)+brush([(574,686),(613,668),(652,686)],8,.02,.02,'#c79a3a',mn=.9)+brush([(450,676),(424,664),(404,650)],13,.05,.05,mn=.9)+brush([(450,676),(424,664),(404,650)],6,.05,.05,'#c79a3a',mn=.9)+brush([(776,674),(800,662),(822,648)],13,.05,.05,mn=.9)+brush([(776,674),(800,662),(822,648)],6,.05,.05,'#a8742a',mn=.9)+lente(512,2,'#c79a3a')+lente(714,-2,'#b0842f'))
# catenella
for P in([(404,652),(366,740),(376,890),(468,1032)],[(824,650),(866,740),(858,890),(770,1024)]):
    o.append(brush(P,8,.02,.02,mn=1,j=0)+brush(P,3,.02,.02,'#c79a3a',mn=1,j=0)+''.join(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="7.500" fill="#dfae4c" stroke="{INK}" stroke-width="5"/>' for x,y in cr(P)[3::4]))
# ── orecchini: pianeti con anello
for x,y,m in((414,772,0),(816,772,1)):
    o.append(brush([(x,y-62),(x+1,y-44),(x,y-26)],10,.02,.02,mn=1)+brush([(x,y-62),(x+1,y-44),(x,y-26)],4,.02,.02,'#c79a3a',mn=1)+f'<g transform="translate({x} {y}) rotate(-18)"><circle r="33" fill="{INK}"/><circle r="26" fill="{"#4f8f8a" if not m else "#35686a"}"/><path d="M-6 25A26 26 0 0 0 25 -6A34 34 0 0 1 -6 25Z" fill="#1f3f48"/><path d="M-20 -8Q-14 -20 0 -21" stroke="#c8f0e2" stroke-width="6" fill="none" stroke-linecap="round"/><path d="M-47 3C-30 13 30 9 47 -7" fill="none" stroke="{INK}" stroke-width="15" stroke-linecap="round"/><path d="M-47 3C-30 13 30 9 47 -7" fill="none" stroke="#dfae4c" stroke-width="7" stroke-linecap="round"/></g>')
# ── anello davanti e bigodini in orbita
o.append(fascia(0,180)+hatch([an(k,1.05) for k in(10,40,70)],[an(k,.87) for k in(6,36,66)],26,5,0,lo=.6)+bigodino(152,24,1.0)+bigodino(78,8,1.12)+bigodino(17,-14,.98))
o.append('@FINE')
ov=lambda k:f'<path d="{path([an(i*6,k) for i in range(60)])}{path([an(-i*6,.86) for i in range(60)])}" fill-rule="evenodd"/>'
def bs(a,rot,z):
    x,y=an(a,.95);return f'<rect x="-66" y="-31" width="140" height="62" rx="14" transform="translate({x:.0f} {y:.0f}) rotate({rot}) scale({z})"/>'
TI='rotate(4 612 940)'
sil=tr(SCI,'inherit').replace('fill="inherit"','')+f'<g transform="{TI}">'+''.join(tr(P,'inherit').replace('fill="inherit"','') for P in(FACE,HAIR,EL,ER,MES,VE))+ov(1.05)+bs(152,24,1)+bs(78,8,1.1)+bs(17,-14,1)+brush([(640,330),(800,170),(930,40)],30,.01,.01,mn=1).replace(f'fill="{INK}"','')+''.join(f'<circle cx="{x}" cy="{y}" r="{r}"/>' for x,y,r in((414,772,40),(816,772,40)))+'</g>'
halo=f'<g fill="#e07a35" stroke="#e07a35" stroke-width="58" stroke-linejoin="round">{sil}</g><g fill="{INK}" stroke="{INK}" stroke-width="26" stroke-linejoin="round">{sil}</g>'
Z=open('zorbo.py').read();fi=re.search(r'<filter id="b" .*?(?=\n<clipPath id="hl")',Z,re.S).group(0)
corpo=''.join(o).replace('@TESTA',f'<g transform="{TI}">').replace('@COLLO','</g>').replace('@FINE','</g>')
svg=f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 1200" width="1200" height="1200"><defs>{fi}</defs><g transform="translate(24 62) scale(.95)">{halo}<g filter="url(#gr)">{corpo}</g></g></svg>'
open('nebula.svg','w').write(svg)
