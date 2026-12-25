from china import *
random.seed(77)
W,H=1080,1920
def poly(P,f,e=''):return f'<path d="{path(P)}" fill="{f}" {e}/>'
def rett(x,y,w,h,f,q=3,ink=10,e=''):
    j=lambda:random.uniform(-q,q);P=[(x+j(),y+j()),(x+w+j(),y+j()),(x+w+j(),y+h+j()),(x+j(),y+h+j())]
    return poly(P,f,f'stroke="{INK}" stroke-width="{ink}" stroke-linejoin="round" {e}')
def riga(a,b,w=8,**k):
    m=((a[0]+b[0])/2+random.uniform(-3,3),(a[1]+b[1])/2+random.uniform(-3,3));return brush([a,m,b],w,.06,.12,**k)
def clip(i,P,c):return f'<clipPath id="{i}"><path d="{path(P)}"/></clipPath><g clip-path="url(#{i})">{c}</g>'
o=[]
# ═══ muro di mattoni
o.append(f'<rect width="{W}" height="1330" fill="#241b26"/>')
BR=['#6a4a48','#735050','#5d4244','#664a4e','#7c5850','#574048','#6f5450']
bh=46;r=0
for y in range(120,1330,bh):
    x=-60-(r%2)*56+random.uniform(-5,5)
    while x<W:
        w=112;c=random.choice(BR);manca=random.random()<.02
        if not manca:
            j=lambda:random.uniform(-2.5,2.5);P=[(x+4+j(),y+4+j()),(x+w-4+j(),y+4+j()),(x+w-4+j(),y+bh-4+j()),(x+4+j(),y+bh-4+j())]
            if random.random()<.12:P=[P[0],(x+w*.7,P[1][1]),(x+w-14,y+12),P[2],P[3]]
            o.append(poly(P,c)+poly([(P[0][0]+3,P[0][1]+3),(P[1][0]-5,P[1][1]+3),(P[1][0]-8,P[1][1]+9),(P[0][0]+8,P[0][1]+10)],'#94706a','opacity=".5"')+poly([(x+6,y+bh-13),(x+w-6,y+bh-12),(x+w-6,y+bh-5),(x+6,y+bh-5)],'#33232e','opacity=".55"'))
            if random.random()<.3:o.append(hatch([(x+w-44,y+7),(x+w-8,y+7)],[(x+w-60,y+bh-7),(x+w-24,y+bh-7)],5,3.4,0,op=.75))
            if random.random()<.18:o.append(brush([(x+20,y+8),(x+32,y+20),(x+28,y+36)],4,.1,.8))
            if random.random()<.2:o.append(dots(x+56,y+23,44,14,6,1.4,3,INK,.6))
        x+=w
    r+=1
# intonaco scrostato
for P in([(0,820),(60,800),(96,850),(80,930),(110,1010),(70,1090),(0,1110)],[(1080,300),(1010,320),(980,390),(1020,450),(990,520),(1080,560)]):
    o.append(shape(P,'#8a7a72',f'stroke="{INK}" stroke-width="7"')+shape([(a+(8 if a<500 else -8)*0,b+10) for a,b in P],'#6f6260','opacity=".5"'))
o.append(hatch([(1040,320),(1030,420),(1050,540)],[(1080,340),(1080,440),(1080,556)],12,4))
# ═══ graffito BOH: lettere gonfie con colature
def gonfia(strokes,c1,c2,hi):
    a=lambda d,w,c,e='':f'<path d="{d}" fill="none" stroke="{c}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round" {e}/>'
    d=' '.join(strokes);return a(d,92,'#e9dfc8')+a(d,80,INK)+a(d,60,c2)+a(d,50,c1,'transform="translate(-3 -4)"')+a(d,9,hi,'transform="translate(-13 -15)" stroke-dasharray="60 26 14 400" opacity=".9"')
G1=['M116 268V424M116 268C196 256 200 340 124 342C214 340 212 432 116 424'];G2=['M290 270C232 274 234 424 292 424C350 424 350 268 290 270Z'];G3=['M408 262L402 428M484 268L480 432M406 346L482 348']
o.append('<g transform="translate(-26 44) scale(.8) rotate(-4 300 340)" opacity=".96">'+''.join(gonfia(g,a,b,c) for g,a,b,c in((G3,'#d9782c','#8f4a1c','#ffd9a0'),(G2,'#8fae3d','#4f6e2c','#eef7b4'),(G1,'#8a5ca8','#4f2f68','#ecd2f4'))))
for x,y,l,c in((104,470,74,'#4f2f68'),(150,466,42,'#4f2f68'),(286,470,96,'#4f6e2c'),(400,474,60,'#8f4a1c'),(486,476,92,'#8f4a1c')):o.append(brush([(x,y-20),(x+1,y+l*.5),(x,y+l)],12,.01,.1)+brush([(x,y-20),(x+1,y+l*.5),(x,y+l-4)],6,.01,.1,c)+f'<circle cx="{x}" cy="{y+l}" r="7" fill="{INK}"/><circle cx="{x}" cy="{y+l-1}" r="4" fill="{c}"/>')
o.append(dots(300,340,270,120,60,1.5,5,'#d9782c',.7)+'</g>')
# ═══ soffitto, travi, tubi
o.append(rett(-20,-20,1120,142,'#2a2230',2,12)+hatch([(0,20),(540,20),(1080,20)],[(0,112),(540,112),(1080,112)],60,6,.02,lo=.5)+rett(-20,96,1120,40,'#4a3a34',2,10)+hatch([(0,104),(540,104),(1080,104)],[(20,132),(560,132),(1100,132)],70,4,0))
def tubo(P,w,c1,c2,c3):return brush(P,w+18,.001,.001,mn=1,j=0)+brush(P,w,.001,.001,c1,mn=1,j=0)+brush([(x+w*.2*(abs(P[0][0]-P[-1][0])<9),y+w*.22*(abs(P[0][1]-P[-1][1])<9)) for x,y in P],w*.5,.001,.001,c2,mn=1,j=0)+brush([(x-w*.26*(abs(P[0][0]-P[-1][0])<9),y-w*.26*(abs(P[0][1]-P[-1][1])<9)) for x,y in P],w*.14,.01,.01,c3,mn=1,j=0)
o.append(tubo([(-20,176),(500,176),(1100,176)],30,'#7d6a62','#4b3c42','#c9b5a0')+tubo([(1034,190),(1034,700),(1034,1330)],30,'#6d7a5a','#3c4636','#b9c498'))
for x in(210,640,930):o.append(rett(x,152,34,50,'#a98d6a',1,9)+hatch([(x+20,156),(x+20,198)],[(x+32,156),(x+32,198)],7,3,0))
for y in(520,980):o.append(rett(1008,y,52,34,'#8f9a70',1,9))
o.append(brush([(655,206),(652,228),(655,244)],9,.1,.1,'#7fb0a8')+f'<circle cx="655" cy="252" r="8" fill="{INK}"/><circle cx="655" cy="251" r="5" fill="#a9d6cc"/>')
# ═══ mensola con barattoli
def baratto(x,y,w,h,liq,lucc,tap,sem):
    P=cr([(x+8,y-h),(x+w-8,y-h),(x+w,y-h+18),(x+w,y-8),(x+w-8,y),(x+8,y),(x,y-8),(x,y-h+18)],True,6);i=f'j{x}'
    s=poly(P,'#2d2a34',f'stroke="{INK}" stroke-width="10"')
    s+=clip(i,P,f'<rect x="{x}" y="{y-h*.66:.0f}" width="{w}" height="{h}" fill="{liq}"/><ellipse cx="{x+w*.4}" cy="{y-h*.25}" rx="{w*.42}" ry="{h*.26}" fill="{lucc}" opacity=".7" filter="url(#b1)"/>'+sem(x,y,w,h)+hatch([(x+w-4,y-h+20),(x+w-4,y-6)],[(x+w*.7,y-h+26),(x+w*.7,y-4)],9,4,0))
    return s+brush([(x+12,y-h+26),(x+11,y-h*.5),(x+13,y-18)],6,.2,.4,'#f6f3e2',.85)+rett(x+2,y-h-20,w-4,24,tap,1,9)+brush([(x+8,y-h-12),(x+w*.6,y-h-13)],4,.1,.5,'#fff2cf',.6)
def semi(c1,c2):
    def f(x,y,w,h):
        s=''
        for _ in range(16):
            a,b=x+random.uniform(8,w-8),y-random.uniform(4,h*.55);s+=f'<g transform="translate({a:.0f} {b:.0f}) rotate({random.uniform(0,180):.0f})"><ellipse rx="12" ry="8" fill="{c1}" stroke="{INK}" stroke-width="4"/><path d="M-7 -2q7 -5 12 -1" stroke="{c2}" stroke-width="2.4" fill="none"/></g>'
        return s
    return f
def occhi(x,y,w,h):
    s=''
    for a,b,r in((x+w*.34,y-h*.2,17),(x+w*.68,y-h*.3,15),(x+w*.42,y-h*.5,14)):s+=f'<circle cx="{a}" cy="{b}" r="{r+4}" fill="{INK}"/><circle cx="{a}" cy="{b}" r="{r}" fill="#e6dcb4"/><circle cx="{a+3}" cy="{b+2}" r="{r*.55}" fill="#8a5ca8"/><circle cx="{a+3}" cy="{b+2}" r="{r*.27}" fill="{INK}"/><circle cx="{a-2}" cy="{b-4}" r="{r*.17}" fill="#fff"/>'
    return s
def germ(x,y,w,h):return brush([(x+w*.5,y),(x+w*.46,y-h*.3),(x+w*.55,y-h*.6)],9)+shape([(x+w*.55,y-h*.6),(x+w*.2,y-h*.78),(x+w*.12,y-h*.55)],'#8fae3d',f'stroke="{INK}" stroke-width="5"')+shape([(x+w*.55,y-h*.6),(x+w*.9,y-h*.8),(x+w*.92,y-h*.54)],'#a9bd48',f'stroke="{INK}" stroke-width="5"')
o.append(f'<rect x="46" y="630" width="420" height="34" fill="#0c0810" opacity=".55" filter="url(#b1)"/>')
o.append(baratto(66,592,84,112,'#4f7a30','#b6f04a','#a8742a',semi('#8a7a3a','#e3d890'))+baratto(166,592,96,132,'#5a3a72','#c08be0','#6d5f80',occhi)+baratto(280,592,76,96,'#7a4a20','#f0a850','#a8742a',semi('#c0602c','#ffcf90'))+baratto(372,592,82,120,'#2f5a58','#7fe0c8','#8f9a70',germ))
o.append(rett(44,594,424,26,'#7a5230',2,11)+brush([(54,601),(250,599),(456,602)],5,.1,.2,'#c08a52',.9)+hatch([(60,604),(450,604)],[(76,618),(466,618)],40,3,0)+poly([(84,620),(112,620),(112,664),(84,640)],'#4a3a34',f'stroke="{INK}" stroke-width="9"')+poly([(400,620),(428,620),(428,640),(400,664)],'#4a3a34',f'stroke="{INK}" stroke-width="9"'))
# ═══ pavimento
o.append(f'<rect y="1326" width="{W}" height="260" fill="#5b5058"/>'+poly([(0,1326),(1080,1326),(1080,1360),(0,1362)],'#2e2530'))
o.append(rett(-20,1306,1120,30,'#4b3c42',2,10))
for a,b in(((-60,1590),(210,1340)),((250,1590),(390,1340)),((560,1590),(560,1340)),((880,1590),(735,1340)),((1180,1590),(910,1340))):o.append(riga(a,b,7))
o.append(riga((0,1440),(1080,1436),7)+hatch([(0,1350),(540,1346),(1080,1350)],[(30,1420),(560,1416),(1100,1420)],70,5,0,op=.75)+dots(540,1460,520,90,170,1.5,5,'#2e2530',.7)+dots(540,1450,500,90,60,2,4,'#8a7c82',.6)+brush([(150,1500),(230,1470),(260,1430),(340,1420)],8,.1,.6)+brush([(230,1470),(290,1488)],6,.1,.8))
# ═══ porta
PX,PY,PW,PH=560,520,330,800
o.append(f'<path d="M{PX-20} {PY}h{PW+70}v{PH}h-{PW+70}Z" fill="#0c0810" opacity=".5" filter="url(#b2)"/>')
o.append(rett(PX-34,PY-34,PW+68,PH+40,'#4b3c42',2,14)+hatch([(PX+PW+6,PY-20),(PX+PW+6,PY+PH)],[(PX+PW+30,PY-20),(PX+PW+30,PY+PH)],46,5,0)+hatch([(PX-30,PY+40),(PX-30,PY+PH)],[(PX-8,PY+44),(PX-8,PY+PH)],26,4,0))
# dentro: luce aliena
o.append(f'<rect x="{PX}" y="{PY}" width="{PW}" height="{PH}" fill="url(#ali)" stroke="{INK}" stroke-width="12"/>')
o.append(dots(PX+290,PY+420,34,360,40,2,6,'#fbffd8',.9))
# anta socchiusa (prospettiva): da x=560 a 800, più bassa ai lati
A=[(PX+4,PY+4),(PX+246,PY+34),(PX+246,PY+PH-6),(PX+4,PY+PH)]
ant=poly(A,'#56505f')+poly([(PX+150,PY),(PX+250,PY),(PX+250,PY+PH),(PX+176,PY+PH)],'#3b3546','opacity=".8"')
def pan(x0,y0,x1,y1):
    k=lambda x:(x-PX)/246*30;P=[(x0,y0+k(x0)),(x1,y0+k(x1)),(x1,y1),(x0,y1)]
    return poly(P,'#4a4454',f'stroke="{INK}" stroke-width="9"')+brush([(x0+8,y1-10),(x0+9,(y0+y1)/2),(x0+9,y0+k(x0)+12)],6,.1,.1,'#8d8499',.8)+brush([(x0+9,y0+k(x0)+11),((x0+x1)/2,y0+k((x0+x1)/2)+10),(x1-14,y0+k(x1)+9)],6,.1,.4,'#8d8499',.8)+hatch([(x1-6,y0+40),(x1-6,y1-6)],[(x1-40,y0+34),(x1-44,y1-4)],int((y1-y0)/14),4.5,.03)
ant+=pan(PX+34,PY+60,PX+214,PY+330)+pan(PX+34,PY+470,PX+214,PY+PH-50)
for y in(PY+34,PY+400,PY+PH-26):
    for x in(PX+20,PX+228):ant+=f'<circle cx="{x}" cy="{y+ (x-PX)/246*20:.0f}" r="8" fill="{INK}"/><circle cx="{x-1}" cy="{y-1+(x-PX)/246*20:.0f}" r="5" fill="#a89cb0"/>'
# spioncino a occhio, chiavistelli, maniglia
ant+=f'<rect x="{PX+66}" y="{PY+150}" width="118" height="58" rx="8" fill="#241b26" stroke="{INK}" stroke-width="10"/><ellipse cx="{PX+125}" cy="{PY+180}" rx="46" ry="17" fill="#e6dcb4"/><circle cx="{PX+134}" cy="{PY+180}" r="16" fill="#8fae3d"/><circle cx="{PX+134}" cy="{PY+180}" r="7" fill="{INK}"/><circle cx="{PX+129}" cy="{PY+174}" r="4" fill="#fff"/><path d="M{PX+70} {PY+154}h110v20q-55 -14 -110 0Z" fill="#2d2434"/>'
for y in(392,424):ant+=rett(PX+180,PY+y,54,18,'#a8742a',1,8)+brush([(PX+184,PY+y+5),(PX+224,PY+y+5)],4,.1,.4,'#f0cc6c')
ant+=f'<circle cx="{PX+214}" cy="{PY+468}" r="22" fill="{INK}"/><circle cx="{PX+213}" cy="{PY+466}" r="15" fill="#a8742a"/><path d="M{PX+204} {PY+464}q4 -10 12 -9" stroke="#f7e3a0" stroke-width="4" fill="none"/>'
# adesivi e scritta a pennarello sull'anta
ant+=f'<g transform="translate({PX+92} {PY+560}) rotate(-8)">'+rett(-46,-32,92,64,'#e8dfc4',1,8)+f'<rect x="-42" y="-28" width="84" height="17" fill="#d9782c"/><path d="M-26 14L-12 -2L2 14L16 -2L28 14" stroke="{INK}" stroke-width="7" fill="none" stroke-linecap="round" stroke-linejoin="round"/></g>'
ant+=f'<g transform="translate({PX+148} {PY+640}) rotate(10)"><circle r="36" fill="{INK}"/><circle r="29" fill="#8a5ca8"/><path d="M-20 6Q0 -14 20 6Q0 18 -20 6Z" fill="#fff8e0" stroke="{INK}" stroke-width="5"/><circle cy="4" r="6" fill="{INK}"/></g>'
ant+=brush([(PX+56,PY+286),(PX+74,PY+262),(PX+84,PY+292),(PX+100,PY+266),(PX+118,PY+296),(PX+150,PY+276),(PX+190,PY+290)],8,.1,.4,'#b6f04a',.85)
o.append(clip('anta',A,ant)+''.join(brush([A[k],((A[k][0]+A[k+1][0])/2,(A[k][1]+A[k+1][1])/2),A[k+1]],14,.01,.01,mn=.9) for k in range(3))+brush([(PX+256,PY+40),(PX+257,PY+400),(PX+256,PY+PH-8)],7,.02,.02,'#fbffd8'))
# zerbino
o.append(poly([(566,1346),(886,1346),(930,1412),(530,1414)],'#6b3f2a',f'stroke="{INK}" stroke-width="11" stroke-linejoin="round"')+poly([(588,1356),(866,1356),(894,1400),(562,1402)],'none','stroke="#d9a45a" stroke-width="5"')+hatch([(566,1350),(886,1350)],[(556,1410),(906,1408)],46,4,0,op=.7)+f'<path d="M664 1379Q728 1352 792 1379Q728 1406 664 1379Z" fill="#e6c98a" stroke="{INK}" stroke-width="6"/><circle cx="728" cy="1379" r="11" fill="{INK}"/>')
# ═══ neon ORTO, l'ultima lettera è rotta
N=[('M572 408C540 408 540 338 572 338C604 338 604 408 572 408Z','#ff8a3d'),('M626 408V338C672 334 672 374 628 374L664 408','#ff8a3d'),('M688 339H750M719 339V408','#ff8a3d'),('M804 408C772 408 772 338 804 338C836 338 836 408 804 408Z','')]
o.append('<g transform="translate(108 6)">')
o.append(rett(520,300,340,146,'#1d1622',2,12)+hatch([(530,312),(850,312)],[(544,438),(858,438)],44,3,0,op=.6)+brush([(560,300),(556,250),(566,196)],8)+brush([(820,300),(826,250),(818,196)],8))
for d,c in N:
    a=lambda w,k,e='':f'<path d="{d}" fill="none" stroke="{k}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round" {e}/>'
    o.append(a(26,INK)+(a(30,c,'filter="url(#b1)" opacity=".95"')+a(14,c)+a(5,'#fff1d6') if c else a(13,'#5a4a58')+a(4,'#94829a','opacity=".7"')))
for p in([(836,372),(850,360),(846,382),(864,374)],[(832,352),(846,340),(854,350)]):o.append(brush(p,5,.05,.6,'#ffe9a0'))
o.append('</g>')
# ═══ frigorifero che respira
FX,FY,FW,FH=92,690,336,660
F=cr([(FX+4,FY+70),(FX+22,FY+20),(FX+80,FY),(FX+FW-80,FY),(FX+FW-22,FY+20),(FX+FW-4,FY+70),(FX+FW+8,FY+FH*.5),(FX+FW-2,FY+FH-16),(FX+FW-20,FY+FH),(FX+20,FY+FH),(FX+2,FY+FH-16),(FX-8,FY+FH*.5)],True)
o.append(f'<ellipse cx="{FX+FW/2+30}" cy="{FY+FH+14}" rx="220" ry="26" fill="#0c0810" opacity=".7" filter="url(#b1)"/>'+rett(FX+30,FY+FH-6,46,28,'#3b3546',1,9)+rett(FX+FW-76,FY+FH-6,46,28,'#3b3546',1,9))
f=poly(F,'#7fa08a')+shape([(FX+210,FY),(FX+236,FY+200),(FX+240,FY+460),(FX+216,FY+680),(FX+380,FY+680),(FX+380,FY)],'#56786a')+shape([(FX+288,FY),(FX+300,FY+240),(FX+300,FY+480),(FX+280,FY+680),(FX+380,FY+680),(FX+380,FY)],'#36504c')+shape([(FX+20,FY+80),(FX+34,FY+34),(FX+90,FY+16),(FX+190,FY+14),(FX+90,FY+34),(FX+50,FY+80),(FX+40,FY+180),(FX+24,FY+180)],'#c2d6b4')
f+=hatch([(FX+FW,FY+60),(FX+FW+6,FY+330),(FX+FW,FY+640)],[(FX+230,FY+40),(FX+244,FY+330),(FX+226,FY+650)],54,6.5,.06)+hatch([(FX+4,FY+300),(FX,FY+480),(FX+10,FY+640)],[(FX+50,FY+310),(FX+44,FY+490),(FX+60,FY+650)],20,5)
f+=dots(FX+90,FY+600,90,50,50,2,7,'#9a5a34',.8)+dots(FX+280,FY+100,40,60,20,2,6,'#8a5232',.7)+brush([(FX+70,FY+560),(FX+72,FY+600),(FX+68,FY+650)],9,.1,.6,'#8a5232',.8)
o.append(clip('fr',F,f)+f'<path d="{path(F)}" fill="none" stroke="{INK}" stroke-width="17" stroke-linejoin="round"/>')
# fessura: labbra di gomma socchiuse, buio con due luci
Y=FY+214
o.append(shape([(FX-4,Y),(FX+90,Y-13),(FX+180,Y-17),(FX+280,Y-11),(FX+FW+6,Y),(FX+280,Y+18),(FX+180,Y+26),(FX+80,Y+18)],INK)+shape([(FX+30,Y),(FX+110,Y-5),(FX+200,Y-6),(FX+290,Y),(FX+200,Y+10),(FX+110,Y+9)],'#3f6e2c')+shape([(FX+80,Y+1),(FX+170,Y-2),(FX+250,Y+2),(FX+170,Y+6)],'#b6f04a')+brush([(FX,Y-10),(FX+90,Y-23),(FX+180,Y-27),(FX+280,Y-21),(FX+FW,Y-9)],7,.1,.1,'#a9c4a4')+brush([(FX,Y+12),(FX+80,Y+30),(FX+180,Y+37),(FX+280,Y+30),(FX+FW,Y+12)],8,.1,.1))
# pieghe del respiro
o.append(brush([(FX+34,Y+66),(FX+120,Y+84),(FX+210,Y+78)],7,.4,.5)+brush([(FX+44,Y+96),(FX+110,Y+108),(FX+170,Y+104)],5,.4,.5)+brush([(FX+50,Y-58),(FX+120,Y-72),(FX+200,Y-68)],6,.4,.5))
# maniglie, targhetta, calamite
for y0,y1 in((FY+96,FY+176),(FY+270,FY+420)):o.append(brush([(FX+302,y0),(FX+318,(y0+y1)/2),(FX+302,y1)],36,.02,.02,mn=.9)+brush([(FX+302,y0+3),(FX+317,(y0+y1)/2),(FX+302,y1-3)],19,.02,.02,'#b9ad9c',mn=.9)+brush([(FX+298,y0+8),(FX+311,(y0+y1)/2),(FX+298,y1-10)],6,.1,.2,'#fff6de'))
o.append(f'<g transform="translate({FX+100} {FY+96}) rotate(-4)">'+shape([(-52,-4),(-20,-20),(30,-20),(56,-2),(26,16),(-26,16)],'#a8742a',f'stroke="{INK}" stroke-width="9"')+brush([(-34,2),(-22,-8),(-10,4),(2,-8),(14,4),(34,-6)],6,.1,.3)+'</g>')
o.append(f'<g transform="translate({FX+112} {FY+392}) rotate(5)">'+rett(-62,-56,124,122,'#e8dfc4',2,9)+f'<path d="M-44 -28H38M-44 -8H24M-44 12H34" stroke="#5a4a58" stroke-width="6" stroke-linecap="round"/><path d="M-46 38l12 12 26 -28" stroke="#8a3a2a" stroke-width="8" fill="none" stroke-linecap="round"/><circle cy="-54" r="14" fill="{INK}"/><circle cx="-1" cy="-55" r="9" fill="#d9782c"/></g>')
o.append(f'<g transform="translate({FX+212} {FY+500}) rotate(-14)"><path d="M0 -44C26 -20 38 2 34 24C28 48 -28 48 -34 24C-38 2 -22 -22 0 -44Z" fill="#8d9c3c" stroke="{INK}" stroke-width="9"/><ellipse cy="-6" rx="12" ry="7" fill="#fff8e0" stroke="{INK}" stroke-width="4"/><ellipse cx="-13" cy="16" rx="11" ry="7" fill="#fff8e0" stroke="{INK}" stroke-width="4"/><ellipse cx="14" cy="16" rx="11" ry="7" fill="#fff8e0" stroke="{INK}" stroke-width="4"/><circle cy="-5" r="4"/><circle cx="-12" cy="17" r="4"/><circle cx="15" cy="17" r="4"/></g>')
# fiato
P=[(FX+230,Y+2),(FX+300,Y+10),(FX+350,Y-22),(FX+346,Y-78),(FX+306,Y-112),(FX+316,Y-166),(FX+362,Y-196),(FX+366,Y-244),(FX+340,Y-290)]
Q=[(FX+262,Y+2),(FX+318,Y-14),(FX+322,Y-60),(FX+290,Y-88),(FX+282,Y-130),(FX+300,Y-172)]
o.append(f'<g filter="url(#b2)" opacity=".55"><ellipse cx="{FX+170}" cy="{Y+30}" rx="190" ry="34" fill="#b9d69a"/><ellipse cx="{FX+330}" cy="{Y-120}" rx="60" ry="150" fill="#a9b4a4"/></g>')
for K,w,a in((Q,17,.8),(P,32,.9)):o.append(f'<g opacity="{a}">'+brush(K,w+11,.45,.85,j=0)+brush(K,w,.45,.85,'#8f9d94',j=0)+brush([(x-w*.14,y-w*.05) for x,y in K],w*.62,.45,.85,'#bccab4',j=0)+brush([(x-w*.24,y-w*.1) for x,y in K],w*.2,.45,.85,'#eef4e0',j=0)+'</g>')
# ═══ casse e gomma a destra
o.append(rett(934,1180,160,170,'#7a5230',3,12))
for y in(1192,1246,1300):o.append(rett(936,y,170,40,'#94683c',2,8)+hatch([(944,y+6),(1080,y+6)],[(960,y+34),(1096,y+34)],20,4,0)+brush([(944,y+8),(1000,y+7),(1060,y+9)],4,.1,.5,'#d3a468',.8))
o.append(f'<g transform="translate(1000 1140)"><path d="M-54 40L-62 -36H52L46 40Z" fill="#8f4a1c" stroke="{INK}" stroke-width="12" stroke-linejoin="round"/><path d="M8 -30H46L40 36H14Z" fill="#5a2c18"/>'+hatch([(48,-30),(42,36)],[(16,-26),(18,36)],9,5,0)+f'<ellipse cx="-5" cy="-36" rx="58" ry="13" fill="#2a1a17" stroke="{INK}" stroke-width="10"/></g>')
for p in([(990,1100),(976,1050),(940,1020)],[(996,1100),(1004,1040),(1040,1000)],[(992,1100),(992,1040),(986,980)]):
    o.append(brush(p,18,.01,.3)+brush(p,9,.01,.3,'#6f8c34'));x,y=p[-1];g=math.degrees(math.atan2(p[-1][1]-p[1][1],p[-1][0]-p[1][0]))
    o.append(f'<g transform="translate({x} {y}) rotate({g:.0f})">'+shape([(-6,0),(22,-20),(66,0),(22,20)],'#8fa63d',f'stroke="{INK}" stroke-width="9"')+shape([(-2,2),(22,18),(62,1)],'#58762f')+brush([(0,0),(50,0)],5,.05,.5)+'</g>')
# ═══ lampada da coltivazione
o.append('<g transform="translate(30 -34)">'+brush([(480,160),(478,200),(482,236)],9)+brush([(384,276),(480,228),(576,276)],8)+'</g>')
# ═══ bancone in primo piano
T=[(-20,1560),(1100,1560),(1160,1690),(-80,1690)]
bn=poly(T,'#8a5a34')
for i in range(5):
    y0=1560+130*((i)/5)**1.25;y1=1560+130*((i+1)/5)**1.25;bn+=poly([(-90,y0),(1170,y0),(1170,y1),(-90,y1)],['#94643a','#7f5230','#9c6b40','#865834','#a07044'][i])+riga((-20,y1),(1100,y1),7)
    for _ in range(7):
        x=random.uniform(0,1040);yy=random.uniform(y0+4,y1-4);bn+=brush([(x,yy),(x+60,yy+random.uniform(-3,3)),(x+random.uniform(90,170),yy)],3.6,.3,.6)
bn+=''.join(f'<ellipse cx="{x}" cy="{y}" rx="{r}" ry="{r*.32:.0f}" fill="none" stroke="#4a2c1c" stroke-width="7" opacity=".75"/>' for x,y,r in((180,1625,86),(540,1632,90),(900,1625,86)))
bn+=dots(540,1630,520,46,90,2,6,'#3a2218',.7)+dots(330,1600,120,20,20,2,5,'#d9a45a',.7)
o.append(f'<rect y="1530" width="{W}" height="40" fill="#0c0810" opacity=".6" filter="url(#b1)"/>'+clip('bn',T,bn)+riga((-10,1560),(1090,1560),13))
o.append(rett(-20,1688,1120,34,'#b98350',2,13)+brush([(0,1697),(540,1695),(1080,1698)],6,.02,.02,'#eec48a')+hatch([(0,1700),(1080,1700)],[(14,1718),(1094,1718)],80,4,0))
xs=[-20,160,352,540,730,918,1100]
for i in range(6):
    x=xs[i];w=xs[i+1]-x;c=['#5d3a26','#6a4329','#573524','#64402a','#5a3725','#4d2f22'][i];o.append(rett(x,1722,w,220,c,2,11)+brush([(x+14,1734),(x+15,1820),(x+13,1910)],5,.1,.4,'#94683c',.8)+hatch([(x+w-10,1732),(x+w-10,1915)],[(x+w-52,1730),(x+w-56,1915)],16,5,.04))
    for _ in range(3):
        a=x+random.uniform(30,w-60);b=random.uniform(1740,1860);o.append(brush([(a,b),(a+random.uniform(-8,8),b+40),(a,b+random.uniform(60,100))],4,.3,.6))
o.append(hatch([(0,1724),(1080,1724)],[(0,1760),(1080,1760)],90,6,0,lo=.5))
o.append(f'<g transform="translate(446 1826) rotate(-5)">'+rett(-120,-44,240,88,'#e8dfc4',2,10)+brush([(-92,14),(-70,-18),(-52,14),(-36,-16),(-14,16),(10,-18),(28,14),(52,-14),(74,12),(98,-8)],10,.05,.3,'#5a3a72')+'</g>')
o.append(f'<g transform="translate(800 1834) rotate(9)"><circle r="54" fill="{INK}"/><circle r="45" fill="#8fae3d"/><path d="M-32 4Q0 -28 32 4Q0 26 -32 4Z" fill="#fff8e0" stroke="{INK}" stroke-width="7"/><circle cy="2" r="11" fill="{INK}"/><circle cx="-4" cy="-3" r="3.5" fill="#fff"/></g>')
base=''.join(o)
# lampada sopra tutto, poi luce
lamp=poly([(392,276),(568,276),(612,322),(348,322)],'#4a4454',f'stroke="{INK}" stroke-width="12" stroke-linejoin="round"')+hatch([(500,280),(566,280)],[(520,318),(606,318)],12,5,0)+brush([(400,284),(470,283),(520,284)],5,.1,.5,'#a89cb0')+rett(352,320,256,20,'#f0d6ff',1,10)
svg=f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}"><defs>
<filter id="b1" x="-60%" y="-60%" width="220%" height="220%"><feGaussianBlur stdDeviation="9"/></filter><filter id="b2" x="-60%" y="-60%" width="220%" height="220%"><feGaussianBlur stdDeviation="26"/></filter><filter id="b3" x="-60%" y="-60%" width="220%" height="220%"><feGaussianBlur stdDeviation="60"/></filter>
<linearGradient id="ali" x1="0" y1="0" x2="1" y2="0"><stop offset=".6" stop-color="#6d9a2a"/><stop offset=".82" stop-color="#d8ff7a"/><stop offset="1" stop-color="#f4ffd0"/></linearGradient>
<linearGradient id="cono" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#c47be8" stop-opacity=".62"/><stop offset="1" stop-color="#c47be8" stop-opacity="0"/></linearGradient>
<radialGradient id="vig" cx=".5" cy=".5" r=".78"><stop offset=".5" stop-color="#120818" stop-opacity="0"/><stop offset="1" stop-color="#120818" stop-opacity=".8"/></radialGradient>
<filter id="grana"><feTurbulence type="fractalNoise" baseFrequency=".6" numOctaves="3" seed="4"/><feColorMatrix values="0 0 0 0 .05  0 0 0 0 .03  0 0 0 0 .06  1.5 0 0 0 -.62"/></filter><filter id="mac"><feTurbulence type="fractalNoise" baseFrequency=".006 .009" numOctaves="4" seed="12"/><feColorMatrix values="0 0 0 0 .07  0 0 0 0 .04  0 0 0 0 .1  0 2 0 0 -.82"/></filter></defs>
{base}<g style="mix-blend-mode:multiply"><rect width="{W}" height="{H}" fill="#8274a0" opacity=".5"/><rect width="{W}" height="{H}" filter="url(#mac)" opacity=".7"/></g>
<g style="mix-blend-mode:screen"><path d="M390 302L630 302L850 1330L170 1330Z" fill="url(#cono)" filter="url(#b2)"/><path d="M806 556L890 540L890 1320L1010 1560L640 1560L806 1320Z" fill="#a8e03a" opacity=".42" filter="url(#b2)"/><ellipse cx="850" cy="940" rx="150" ry="420" fill="#8fd02a" opacity=".34" filter="url(#b3)"/><ellipse cx="790" cy="378" rx="250" ry="130" fill="#ff7a2a" opacity=".5" filter="url(#b3)"/><ellipse cx="260" cy="{Y}" rx="190" ry="40" fill="#8fd02a" opacity=".4" filter="url(#b2)"/><ellipse cx="260" cy="540" rx="230" ry="70" fill="#a070d0" opacity=".34" filter="url(#b3)"/><ellipse cx="540" cy="1640" rx="560" ry="90" fill="#d9944a" opacity=".3" filter="url(#b3)"/></g>
<g transform="translate(30 -34)">{lamp}<rect x="356" y="322" width="248" height="17" fill="#f3c8ff" filter="url(#b1)" opacity=".9"/><rect x="360" y="324" width="240" height="11" fill="#fff4ff"/></g>
<rect width="{W}" height="{H}" fill="url(#vig)"/><rect width="{W}" height="{H}" filter="url(#grana)" opacity=".5"/></svg>'''
open('garage.svg','w').write(svg)
