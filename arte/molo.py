# Il molo della Palude: assi storte inchiodate sulla spina dorsale di un bestione. python3 molo.py 1|2 (molo intero, molo davanti) = disegno; con "fin" = ombre e riflesso
# foglio 1200x580: 190 fondo delle assi, 282 orlo davanti, 432 pelo dell'acqua
import sys
from fumetto import *
K=int(sys.argv[1]);random.seed(70+K);B,F,SP,AC=190,282,28,432
X0,X1=(86,1116) if K==1 else(-60,1260)
LEG=(('#cdb39c','#8a6c64','#3a2836'),('#b8b098','#777060','#302c34'),('#d2ab88','#946850','#3e2632'),('#bba6a4','#7a6270','#32243a'))
DE=(('#e4eebc','#8aa886','#2c4244'))
su=lambda x,v:(600+(x-600)*(1-.10*v),F+(B-F)*v)   # x sull'orlo davanti, v profondita'
def asse(xa,xb,i,rotta=False):
    R=random.Random(i*7+K);pal=R.choice(LEG);d=[R.uniform(-5,5) for _ in range(4)];v0=.46 if rotta else 0
    def p(u,v):x,y=su(xa+(xb-xa)*u,v);return (x,y+(d[0]+(d[1]-d[0])*u)*(1-v)+(d[2]+(d[3]-d[2])*u)*v)
    n=7;da=[p(k/n,v0+((.10*(k%2)+R.uniform(0,.12)) if rotta else R.uniform(-.012,.012))) for k in range(n+1)];di=[p(k/4,1+R.uniform(-.02,.03)) for k in range(4,-1,-1)];Q=da+di
    s=nero(Q,13);c='';t0=R.uniform(-.07,.07)
    for a in range(7):
        for b in range(10):
            u=(a+.5)/7;v=(b+.5)/10;l=.60+t0-.30*abs(u-.42)**1.6*2-.16*v+R.gauss(0,.025);c+=f'<path d="{path([p(a/7,b/10),p(min(1,(a+1.3)/7),b/10),p(min(1,(a+1.3)/7),(b+1.3)/10),p(a/7,(b+1.3)/10)])}" fill="{tinta(pal,max(0,min(1,l)))}"/>'
    N=[(R.uniform(.3,.7),R.uniform(.25,.8))] if R.random()<.55 else []
    def g(u,v):   # vena: gira attorno al nodo
        for a,b in N:u+=(1 if u>=a else -1)*.17*math.exp(-((v-b)/.16)**2)*max(0,1-abs(u-a)*1.8)
        return p(max(.02,min(.98,u)),v)
    for k in range(6):
        u=(k+.6)/6.2;a=R.uniform(0,.2);b=R.uniform(.5,1);w=R.uniform(.006,.03);q=[g(u+w*math.sin(t*1.2+k),a+(b-a)*t/9) for t in range(10)];c+=riga(q,R.uniform(3.6,6),.15,.5,pal[0],-3,0,.4,.7)
        if b<.8:c+=brush([g(u+.02,b+.06+t*.04) for t in range(4)],3.4,.3,.4)
    for a,b in N:x,y=p(a,b);r=(xb-xa)*.10;c+=f'<ellipse cx="{x:.1f}" cy="{y:.1f}" rx="{r+3:.1f}" ry="{r*.62+2.5:.1f}" fill="{INK}"/><ellipse cx="{x:.1f}" cy="{y:.1f}" rx="{r:.1f}" ry="{r*.62:.1f}" fill="{pal[2]}"/>'+brush([(x-r*.6,y+1),(x,y-r*.35),(x+r*.6,y+1)],2.6,.2,.3,pal[0],.8)
    if not rotta:
        for _ in range(R.choice((1,1,2))):   # spacchi dall'orlo
            u=R.uniform(.15,.85);l=R.uniform(.14,.36);c+=brush([p(u,-.03),p(u+R.uniform(-.03,.03),l*.5),p(u+R.uniform(-.06,.06),l)],R.uniform(8,13),.0,.9)
        for u in(.24,.76):   # chiodi con la ruggine che cola
            x,y=p(u,.15);c+=brush([(x,y),(x+1,y+9),(x,y+18)],7,.05,.8,'#8a3f24',.8)+f'<ellipse cx="{x:.1f}" cy="{y:.1f}" rx="6.4" ry="5" fill="{INK}"/><ellipse cx="{x-.8:.1f}" cy="{y-.8:.1f}" rx="3.6" ry="2.6" fill="#a59cac"/>'
    for u in(.28,.74):x,y=p(u,.88);c+=f'<ellipse cx="{x:.1f}" cy="{y:.1f}" rx="5" ry="3.6" fill="{INK}"/><ellipse cx="{x-.6:.1f}" cy="{y-.6:.1f}" rx="2.6" ry="1.8" fill="#8f8798"/>'
    c+=hatch([p(1,v/8) for v in range(9)],[p(.72,v/8) for v in range(9)],15,4.4,.04,lo=.3,hi=1)
    s+=clip(Q,c)
    if not rotta:   # la testa dell'asse: anelli del legno
        h=[SP+R.uniform(-4,5) for _ in range(2)];T=[p(k/n,0) for k in range(n+1)]+[(p(1,0)[0]+R.uniform(-2,1),p(1,0)[1]+h[1]),(p(.5,0)[0],p(.5,0)[1]+sum(h)/2+R.uniform(-3,3)),(p(0,0)[0]+R.uniform(-1,2),p(0,0)[1]+h[0])];x,y=p(R.uniform(.3,.7),0);e=nero(T,13)+f'<path d="{path(T)}" fill="{mix(pal[1],pal[2],.45)}"/>'
        z=''.join(brush([(x-r,y+4),(x-r*.7,y+r*.6),(x,y+r*.8),(x+r*.7,y+r*.6),(x+r,y+4)],3.6,.15,.15) for r in(9,18,28,40))+brush([p(k/n,0) for k in range(n+1)],9,.05,.05)+brush([(a,b+5) for a,b in[p(k/n,0) for k in range(n+1)]],3.4,.1,.1,pal[0],.8)+hatch([p(1,0),(p(1,0)[0],p(1,0)[1]+SP)],[p(.6,0),(p(.6,0)[0],p(.6,0)[1]+SP)],6,4,0);s+=e+clip(T,z)
    return s
def vertebra(x,y,z):
    f=lambda L:[(x+a*z,y+b*z) for a,b in L];Q=cr(f([(-27,-21),(-14,-14),(12,-14),(26,-22),(30,-2),(27,20),(12,13),(5,18),(0,34),(-7,18),(-14,13),(-27,20),(-31,-1)]),True,6)
    return nero(Q,12)+clip(Q,volume(Q,OSSO,(x-2,y-2),(33*z,26*z),30,6,.46)+brush(f([(-20,-14),(-17,0),(-20,14)]),5*z,.3,.3)+brush(f([(20,-15),(17,0),(20,14)]),5*z,.3,.3)+sf(x-6*z,y-5*z,11*z,5*z,'#fffbe0',.8,0)+f'<ellipse cx="{x+2*z:.1f}" cy="{y+3*z:.1f}" rx="{4.4*z:.1f}" ry="{5*z:.1f}" fill="{INK}"/>'+hatch(f([(28,-14),(26,18),(6,18),(0,34)]),f([(12,-6),(10,6),(-2,8),(-4,22)]),12,3.8,.05,lo=.4,hi=1))
def spina():
    s='';n=0;L=[];x=X1-96 if K==1 else 1250
    while x>X0+20:z=.70+.36*(x-X0)/(X1-X0) if K==1 else 1.08;L.append((x,342+5*math.sin(x*.011+K),z));x-=62*z
    BU=('#8f8098','#5a4a62','#241a30')
    for i,(x,y,z) in enumerate(L):   # costole di la', in ombra
        if i%2==1:s+=tubo([(x+18,y-4),(x+10,y+30),(x-6,y+62),(x-26,y+100)],(17*z,15*z,13*z,10*z),BU,10,i,10,4)
    for x,y,z in L:s+=nero(cerchio(x+31*z,y-1,9*z,17*z),8)+f'<ellipse cx="{x+31*z:.1f}" cy="{y-1:.1f}" rx="{8*z:.1f}" ry="{16*z:.1f}" fill="#5e2a44"/>'+brush([(x+28*z,y-11*z),(x+27*z,y),(x+28*z,y+9*z)],3.4,.3,.3,'#c07088')
    for v in L:s+=vertebra(*v)
    for i,(x,y,z) in enumerate(L):   # costole di qua
        if i%2==0 and (K==2 or i>0):
            T=lambda T:brush(T.r(.34,.06,.94,9),4,.2,.4,'#fffbe0',.8)+brush([T.p(.30,.3),T.p(.33,.6),T.p(.31,.95)],4,.2,.3);s+=tubo([(x+4*z,y+2),(x-6*z,y+34*z),(x-24*z,y+70*z),(x-54*z,y+112*z)],(25*z,20*z,19*z,14*z),OSSO,13,i,16,4.4,extra=T)
            s+=nero(cerchio(x+4*z,y+1,13*z,12*z),9)+clip(cerchio(x+4*z,y+1,13*z,12*z),volume(cerchio(x+4*z,y+1,13*z,12*z),OSSO,(x+4*z,y+1),(14*z,13*z),18,4,.48))+brush([(x-4*z,y+8*z),(x+5*z,y+11*z),(x+13*z,y+6*z)],4,.3,.3)
    return s
def teschio(x,y,z):   # il padrone della spina regge ancora il suo molo
    f=lambda L:[(x+a*z,y+b*z*.80) for a,b in L];Q=cr(f([(-58,-66),(-24,-78),(20,-79),(56,-68),(84,-44),(90,-14),(74,8),(56,16),(52,42),(46,74),(24,92),(-22,92),(-46,74),(-52,42),(-58,16),(-76,8),(-92,-14),(-86,-44)]),True,8);s=nero(Q,17)
    c=volume(Q,OSSO,(x-6,y),(94*z,96*z),56,11,.42,.56)
    for sg in(-1,1):
        O=cr(f([(sg*22,-22),(sg*40,-40),(sg*66,-36),(sg*74,-16),(sg*58,2),(sg*34,2)]),True,6);c+=shape(f([(sg*18,-24),(sg*38,-47),(sg*70,-42),(sg*81,-14),(sg*62,8),(sg*32,8)]),'#8d7a62','opacity=".75"')+nero(O,9)+f'<path d="{path(O)}" fill="#0c0810"/>'
        c+=riga(f([(sg*10,-30),(sg*32,-56),(sg*64,-54),(sg*84,-34)]),9,.3,.4,OSSO[0],0,-5);c+=shape(f([(sg*6,30),(sg*16,22),(sg*20,38),(sg*10,48)]),'#0c0810',f'stroke="{INK}" stroke-width="4"')+riga(f([(sg*28,14),(sg*32,40),(sg*30,64)]),6,.2,.5,OSSO[0],-3,-1)+riga(f([(sg*56,14),(sg*68,16),(sg*80,8)]),6,.3,.5,OSSO[0],0,-4)
    # nell'orbita qualcuno ha lasciato una candela
    c+=sf(x-50*z,y-10*z,20*z,12*z,'#ff8a2a',.9,0)+nero(f([(-56,2),(-56,-14),(-46,-14),(-46,2)]),5)+f'<path d="{path(f([(-56,3),(-56,-14),(-46,-14),(-46,3)]))}" fill="#ffe6b0"/>'+shape(f([(-51,-34),(-46,-22),(-51,-15),(-56,-22)]),'#ffd24a',f'stroke="{INK}" stroke-width="3.4"')+shape(f([(-51,-28),(-49,-21),(-51,-17),(-53,-21)]),'#fffbe0')
    c+=riga(f([(-4,-78),(2,-58),(-6,-42),(4,-26),(-2,-12)]),6,.05,.7,OSSO[0],-3,0)+riga(f([(-6,-42),(-18,-36)]),4.4,.1,.8)+riga(f([(38,-74),(44,-62),(38,-52)]),4.4,.1,.8)
    c+=hatch(f([(80,-54),(92,-14),(72,12),(54,20),(50,74),(20,94)]),f([(50,-50),(64,-10),(48,8),(38,24),(30,64),(10,76)]),40,5,.06,lo=.3,hi=1)
    s+=clip(Q,c)
    for a,l,w in((-34,40,17),(-20,22,12),(-7,26,13),(7,24,13),(20,22,12),(34,42,17)):P=f([(a-w/2,74),(a-w*.4,74+l*.5),(a+(3 if a<0 else -3),74+l),(a+w*.4,74+l*.5),(a+w/2,74)]);s+=nero(P,8)+f'<path d="{path(P)}" fill="#dccf9c"/>'+brush(f([(a-w*.2,76),(a-w*.16,74+l*.5),(a,74+l*.8)]),w*.22,.1,.6,'#fffae0')+brush(f([(a-w*.6,75),(a,79),(a+w*.6,75)]),5,.2,.2)
    return s
def corda(x):   # tre giri: escono da una fessura tra le assi, scavalcano l'orlo, stringono la spina e le passano sotto
    s=''.join(shape([(x+i*17-11,F-30),(x+i*17+3,F-35),(x+i*17+16,F-31),(x+i*17+4,F-24)],INK) for i in(-1,0,1))
    for i in(-1,1,0):
        a=x+i*17;q=[(a+5,F-31),(a+3,F-14),(a-1,F+2),(a-5+2*i,F+34),(a-4-2*i,F+66),(a+4,F+90),(a+12,F+99)];s+=brush(q,20,.10,.12,mn=.5)+brush(q,12.5,.10,.12,'#a8875c',mn=.45);c=cr(q)
        for k in range(17):u,v=at(c,.05+k*.054),at(c,.05+k*.054+.03);s+=brush([(u[0]-6,u[1]+4),((u[0]+v[0])/2,(u[1]+v[1])/2),(v[0]+6,v[1]-1)],3,.2,.2)
        s+=brush([(m-3,n) for m,n in q[1:-1]],3,.2,.3,'#f0d9a8',.9)
    n=[(x-34,F+42),(x-14,F+50),(x+10,F+46),(x+30,F+38),(x+38,F+48),(x+32,F+66),(x+35,F+88)];s+=brush(n,17,.12,.15,mn=.5)+brush(n,10,.12,.15,'#b8966a',mn=.45)
    for k in range(13):u=at(cr(n),.06+k*.07);s+=brush([(u[0]-3,u[1]-5),(u[0]+3,u[1]+5)],2.8,.2,.2)
    return s+brush([(p[0],p[1]-3) for p in n[:4]],2.8,.2,.3,'#f0d9a8',.9)+''.join(brush([(x+35,F+84),(x+35+d,F+96),(x+35+d*1.6,F+104)],4,.1,.7) for d in(-6,0,6))
def aggrappata(x,sp=1):   # chi sta sotto si tiene all'orlo: ogni dito si arrangia come puo'
    D=[([(x+sp*a,F+48),(x+sp*b,F+24),(x+sp*c,F-2),(x+sp*d,F-e)],(19,14,18,13,15,10,6)) for a,b,c,d,e in((-26,-42,-48,-40,17),(-10,-17,-17,-8,31),(8,7,12,19,34),(24,32,42,50,20))]+[([(x+sp*28,F+72),(x+sp*52,F+62),(x+sp*66,F+40),(x+sp*62,F+18)],(22,16,18,12,7))]
    DO=cr([(x-34,F+46),(x-20,F+34),(x+18,F+34),(x+34,F+46),(x+31,F+78),(x+19,F+102),(x-16,F+102),(x-30,F+78)],True,7);return ''.join(sf(x+sp*a,F-2,12,9,'#0c0612',.7,0) for a in(-44,-12,16,46))+mano(D,DO,DE,13,14,polso=Tubo([(x,F+80),(x+sp*4,F+116),(x+sp*18,F+170)],(40,31,42)),tr=9)
def palo():   # teschietto con la candela
    x=96;s=tubo([(x+4,AC+20),(x,F+40),(x-3,F-18),(x,F-42)],(48,44,40,44),LEG[0],16,4,34,5,extra=lambda T:''.join(riga(T.r(k,a,b,10,.05),5.5,.15,.5,LEG[0][0]) for k,a,b in((.3,.0,.55),(.5,.2,.8),(.7,.1,.6),(.36,.6,1),(.62,.66,1))))
    E=cerchio(x,F-43,22,8);s+=nero(E,11)+f'<path d="{path(E)}" fill="#b99a82"/>'+brush(cerchio(x,F-43,13,4.6),3,closed=True);y=F-70
    Q=cr([(x,y-34),(x+24,y-27),(x+32,y-4),(x+25,y+12),(x+18,y+28),(x,y+33),(x-18,y+28),(x-25,y+12),(x-32,y-4),(x-24,y-27)],True,7);s+=nero(Q,12)+clip(Q,volume(Q,OSSO,(x,y),(34,36),30,7,.46)+shape([(x-22,y-3),(x-11,y-9),(x-5,y+3),(x-12,y+11),(x-21,y+7)],INK)+shape([(x+5,y+3),(x+11,y-9),(x+22,y-3),(x+21,y+7),(x+12,y+11)],INK)+shape([(x-4,y+16),(x,y+8),(x+4,y+16)],INK)+brush([(x-17,y+22),(x,y+25),(x+17,y+22)],3.6,.1,.1)+''.join(brush([(x+k,y+19),(x+k,y+30)],2.8,.1,.1) for k in(-11,-5,1,7,12))+hatch([(x+31,y-14),(x+24,y+14)],[(x+14,y-14),(x+12,y+12)],10,3.4,.05))
    C=[(x-9,y-32),(x-9,y-58),(x+9,y-57),(x+9,y-32)];s+=nero(C,10)+f'<path d="{path(C)}" fill="#f0e2c0"/>'+hatch([(x+9,y-56),(x+9,y-32)],[(x,y-56),(x,y-32)],6,3,0)
    W_=cr([(x-13,y-36),(x-10,y-46),(x,y-40),(x+11,y-46),(x+15,y-32),(x+13,y-14),(x+8,y-20),(x+3,y-29),(x-4,y-22),(x-9,y-8),(x-14,y-20)],True,6);s+=nero(W_,9)+f'<path d="{path(W_)}" fill="#f0e2c0"/>'+brush([(x-8,y-38),(x-9,y-20)],3,.2,.4,'#fffdf0')
    return s+brush([(x,y-57),(x+1,y-65)],4,.1,.1)+shape([(x+1,y-94),(x+10,y-74),(x+1,y-62),(x-8,y-74)],'#ff9a2a',f'stroke="{INK}" stroke-width="6" stroke-linejoin="round"')+shape([(x+1,y-84),(x+5,y-73),(x+1,y-65),(x-3,y-73)],'#fff2b0')
def disegno():
    s=spina()+(teschio(1022,358,.98) if K==1 else '')
    # sotto le assi e' buio
    s+=f'<path d="{path([(X0+8,F+10),(X1-6,F+10),(X1-14,F+52),(X0+14,F+52)])}" fill="#0c0612" opacity=".72" filter="url(#b1)"/>'
    x=X0;i=0;AS=[];R=random.Random(20+K);bu=(438,) if K==1 else(792,)
    while x<X1-30:w=min(R.uniform(52,84),X1-x);w=X1-x if X1-x-w<34 else w;AS.append((x,x+w));x+=w
    fo='<path d="{}" fill="#170c22"/>'.format(path([su(X0+4,.02),su(X1-4,.02),su(X1-4,.98),su(X0+4,.98)]));s+=nero([su(X0+6,.02),su(X1-6,.02),su(X1-6,.98),su(X0+6,.98)],10)+fo
    for i,(a,b) in enumerate(AS):
        r=any(a<=q<b for q in bu)
        if r:   # asse rotta: nel buco qualcuno guarda in su
            m=(a+b)/2;x,y=su(m,.20);s+=clip([su(a,0),su(b,0),su(b,.9),su(a,.9)],f'<rect x="{a-20}" y="{B}" width="{b-a+40}" height="{F-B+10}" fill="#2a1840"/>'+sf(x,y,30,16,'#0c0612',.9,1))
            s+=nero([(a+4,F-4),(b-4,F-4),(b-5,F+SP),(a+5,F+SP)],8,'#150b20')
            for e in(-11,11):s+=f'<ellipse cx="{x+e}" cy="{y}" rx="9.5" ry="7.5" fill="{INK}"/><ellipse cx="{x+e}" cy="{y}" rx="7" ry="5.2" fill="#e2f45a"/><ellipse cx="{x+e}" cy="{y}" rx="1.9" ry="5" fill="{INK}"/>'+brush([(x+e-10,y-5),(x+e,y-7),(x+e+10,y-4)],5,.2,.2)
        s+=asse(a,b,i,r)
    # graffi, tacche, melma, muschio
    g=lambda x,v:su(x,v)
    for k in range(4):s+=brush([g((250 if K==1 else 470)+k*13,.18+.03*k),g((262 if K==1 else 484)+k*13,.45),g((282 if K==1 else 506)+k*13,.78-.05*k)],7,.2,.7)+brush([(p[0]+3,p[1]+1) for p in(g((250 if K==1 else 470)+k*13,.2+.03*k),g((262 if K==1 else 484)+k*13,.45),g((280 if K==1 else 504)+k*13,.7-.05*k))],2.6,.2,.6,'#e8cdb0',.9)
    for x,w,l,sd in(((214,56,44,1),(556,50,50,2),(918,58,46,4)) if K==1 else((330+40,48,40,6),(610,60,50,7),(916,44,40,8),(1140,56,36,9))):s+=tappeto(x,F+2,w*1.75,30,l*.8,sd)
    for x in((640,) if K==1 else(240,)):   # il succo della luna si e' fermato sulle assi e trabocca
        ME=[(x-74,F-30),(x-52,F-47),(x-12,F-53),(x+34,F-51),(x+68,F-40),(x+80,F-22),(x+66,F-7),(x+52,F),(x+48,F+16),(x+41,F+27),(x+34,F+14),(x+24,F+5),(x+14,F+20),(x+10,F+58),(x+2,F+76),(x-6,F+58),(x-9,F+22),(x-20,F+5),(x-33,F+9),(x-37,F+34),(x-44,F+43),(x-51,F+32),(x-54,F+5),(x-70,F-10)];MQ=cr(ME,True,7);s+=nero(MQ,13)+clip(MQ,f'<path d="{path(MQ)}" fill="#a4cc3a"/>'+sf(x-16,F-38,44,7,'#f8ffb0',.95,0)+sf(x+52,F-16,22,10,'#5c8a2c',.8,0)+brush([(x-68,F-14),(x-30,F-3),(x+20,F-4),(x+62,F-12)],6,.25,.3,'#f0ff9c',.95)+brush([(x-60,F-22),(x-20,F-13),(x+30,F-14)],4,.3,.5,'#5c8a2c',.9)+brush([(x+1,F+8),(x,F+40),(x+1,F+64)],5,.2,.4,'#f0ff9c',.9)+brush([(x-46,F+6),(x-46,F+32)],4,.2,.4,'#f0ff9c',.9)+brush([(x+40,F+4),(x+40,F+20)],3.6,.2,.4,'#f0ff9c',.9)+hatch([(x+13,F+6),(x+11,F+60)],[(x+3,F+6),(x+5,F+60)],10,3.6,0)+hatch([(x+76,F-30),(x+60,F-4)],[(x+50,F-32),(x+42,F-8)],8,4,0))
        for a,b,r in((x+20,F-32,7),(x+36,F-26,4.6),(x-44,F-28,5.4)):s+=f'<ellipse cx="{a}" cy="{b}" rx="{r+3}" ry="{r*.8+3}" fill="{INK}"/><ellipse cx="{a}" cy="{b}" rx="{r}" ry="{r*.8}" fill="#b8dc4a"/><circle cx="{a-r*.3}" cy="{b-r*.3}" r="{r*.32}" fill="#fdffe0"/>'
    for x in((330,860) if K==1 else(120,1010)):s+=corda(x)
    s+=aggrappata(778)+palo() if K==1 else ''
    s=clip([(-80,-40),(1290,-40)]+[(x,AC+2.4*math.sin(x*.08)+1.6*math.sin(x*.21)) for x in range(1290,-90,-8)],s)
    return s
def onde():   # dove costole e pali bucano l'acqua
    s='';R=random.Random(3)
    for x in [X0+24]+[X1-96-62*.9*i for i in range(1,17,2)]+([800,1022] if K==1 else []):
        x+=R.uniform(-10,4)-(40 if x not in(X0+24,800,1022) else 0);g=1.9 if x==1022 else 1
        for k in range(R.choice((2,3))):
            l=(20+16*k)*g*R.uniform(.8,1.3);y=AC+1+k*(9+3*k)+R.uniform(-1,1);a=x+R.uniform(-6,6);s+=brush([(a-l,y-2),(a-l*.4,y+3),(a+l*.4,y+3),(a+l,y-2)],R.uniform(5,7.5)-k*1.2,.4,.4)
            if R.random()<.55:s+=brush([(a-l*.6,y+5),(a,y+8),(a+l*.5,y+5)],2.8,.35,.4,'#cfc6ee',.75)
    return s
if len(sys.argv)<3:
    salva(f'strati/molo{K}.svg',1200,580,disegno());salva(f'strati/onde{K}.svg',1200,580,onde())
else:
    from PIL import Image;from finitura import sfoca,lum
    A=np.asarray(Image.open(f'fin/molo{K}.png').convert('RGBA'),np.float32)/255;O=np.asarray(Image.open(f'strati/onde{K}.png').convert('RGBA'),np.float32)/255;h,w=A.shape[:2];Z=w/1200;Y,X=np.mgrid[0:h,0:w].astype(np.float32)/Z;esa=lambda c:np.array([int(c[i:i+2],16) for i in(1,3,5)],np.float32)/255
    G=lambda x,y,a,b:np.exp(-(((X-x)/a)**2+((Y-y)/b)**2));C,al=A[...,:3].copy(),A[...,3];L=lum(C);su_=(.10+.90*sm(.09,.34,L))[...,None];T=np.stack([np.interp(Y,[B,F,F+20,F+70,AC],[esa(c)[k] for c in('#b4a8cc','#ccbed6','#b4a6c6','#b0a2c4','#8474b0')]) for k in range(3)],-1)
    fu=np.zeros((h,w),np.float32)
    if K==1:fu=np.clip(1.4*G(96,F-144,18,26)+1.2*G(973,344,30,22),0,1)
    C*=T*(1-fu[...,None])+fu[...,None];C=C+(1-C)*esa('#a8d83a')*(.16*G(300,F-70,360,90)+(.20*G(640,F+16,90,70) if K==1 else .26*G(240,F+16,110,80)))[...,None]*su_
    if K==1:C=C+(1-C)*esa('#ff9434')*(.55*G(96,F-120,90,80)+.40*G(973,348,64,50))[...,None]*su_
    l=lum(C)[...,None];C=np.clip(l+(C-l)*1.2,0,1)
    # riflesso che trema, buio sotto, poi le increspature
    r=2*AC-Y;on=4*np.sin(Y/3.4+1.6*np.sin(X/41))*np.clip((Y-AC)/30+.3,0,1.6);i,j=np.clip((r*Z).astype(int),0,h-1),np.clip(((X+on)*Z).astype(int),0,w-1);ol=AC+2.6*np.sin(X/17)+1.6*np.sin(X/6.3+1);k=sm(ol-3,ol+3,Y);RA=al[i,j]*k*sm(AC+92,AC+6,Y)*.72;RC=C[i,j]*.42+esa('#1b0e36')*.4
    bu=sm(F+14,F+46,Y)*(1-.75*sm(AC-20,AC+110,Y))*sm(AC+116,AC+20,Y)*(sm(X0-10,X0+70,X)*sm(X1+10,X1-70,X) if K==1 else 1)*.62
    out=np.zeros((h,w,4),np.float32)
    def sopra(out,c,a):a=a[...,None];oa=out[...,3:];na=a+oa*(1-a);out[...,:3]=np.where(na>1e-4,(c*a+out[...,:3]*oa*(1-a))/np.maximum(na,1e-4),0);out[...,3:]=na;return out
    out=sopra(out,np.broadcast_to(esa('#140a26'),C.shape),bu);out=sopra(out,RC,RA);out=sopra(out,C,al);out=sopra(out,O[...,:3]*.8,O[...,3])
    Image.fromarray((np.clip(out,0,1)*255).round().astype('uint8'),'RGBA').save(f'fin/molo{K}f.png')
