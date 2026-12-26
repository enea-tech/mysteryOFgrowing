# Il seme dell'Orecchio d'Elefante: la zampa di un elefante che non e' ancora nato. Pelle vecchia, quattro unghie, e di sopra lo strappo
# da cui e' gia' spuntata una zanna: sotto la pelle c'e' solo osso
import sys
from orecchio import *
from semi import gocce,posa,agg,china_
from resina import _n
def seme():
    cx,cy,rx,ry,g=596,664,366,430,-7;c,s_=math.cos(math.radians(g)),math.sin(math.radians(g));X=(XX-cx)*c+(YY-cy)*s_;Y=-(XX-cx)*s_+(YY-cy)*c;v=np.clip(Y/ry,-1,1)
    st=lambda y:16*np.sin(np.clip(y/ry,-1,1)*2.4);X=X-st(Y)+rm_(90,1201)*3
    w=np.where(v<0,rx*np.clip(1-v*v,0,1)**(.5+.42*np.clip(-v,0,1)**1.4),rx*(1+.05*np.sin(np.clip(v,0,1)*3))*np.clip(1-np.clip(v,0,1)**4.2,0,1)**.5);w=np.maximum(w,.5)   # a punta di sopra, larga e piatta di sotto
    m=np.clip(np.minimum(w-np.abs(X),(1-np.abs(Y/ry))*ry)+.5,0,1);m=np.clip((sfoca(m,3)-.5)*4+.5,0,1);u=np.clip(X/w,-1,1);lo=np.arcsin(u);H=np.sqrt(np.clip(1-u*u,0,1))*(w/rx)**.8*rx*.86-70*sm(.80,1.02,v)
    W=lambda x,y:(cx+(x+float(st(y)))*c-y*s_,cy+(x+float(st(y)))*s_+y*c);n1,n2,n3=rm_(60,1202),rm_(14,1203),rm_(4,1204)
    # ─── la pelle: pieghe larghe che girano intorno, e dentro ogni piega le grinze a rete
    pi=Y+34*np.cos(lo*1.1)-8*rm_(80,1205)-6*n2;PG=np.zeros((N,N),np.float32)
    for y0,a in((-268,.7),(-176,.9),(-84,1.),(6,1.15),(84,1.2),(152,1.2),(212,1.)):
        d=pi-y0-10*np.sin(lo*2.3+y0);PG+=a*np.exp(-(d/6.5)**2);H=H-15*a*np.exp(-(d/10)**2)+9*a*np.exp(-((d-26)/18)**2)
    qx,qy=lo*330+rm_(30,1231)*9,Y+rm_(26,1232)*8;b,i=squame(58,1207,1.7,.72,.30,qx,qy);b2,i2=squame(21,1211,1.4,.75,.25,qx,qy);z1,z2=sm(-1.1,.7,rm_(50,1233)),sm(-.5,1.2,rm_(36,1234));ca=sfoca(sm(.24,0,b),1.2)*(.35+.65*z1);cb=sfoca(sm(.26,0,b2),1.)*(.15+.75*z2);Hl=H.copy();H=H-8*ca-2.4*cb+5*(i-.5)*sm(.1,.6,b)+n2*1.6+n3*.7
    p=fondi(('#d2bfc0','#7a626e','#1e1220'),('#b0a878','#5c5838','#17151a'),np.clip(.32+.42*n1+.16*n2,0,.85));p=fondi(p,('#b08aa0','#5c3a58','#1a0c20'),np.clip(sm(.2,1.2,rm_(44,1213))*.8+.4*sm(.5,1.3,lo),0,1)*.65);p=fondi(p,('#5c4058','#2a1632','#0c0414'),np.clip(ca*.42+cb*.20+PG*.72,0,1))
    ter=np.clip(sm(150,330,Y+20*n1+9*n2)*.75,0,1);p=fondi(p,('#8a6444','#4a2e22','#180c12'),ter*(.55+.35*n2))
    # ─── le unghie: corno giallo, a righe, una scheggiata
    UN=[(-268,286,58,60,-14,1),(-124,338,82,68,-4,2),(62,342,88,71,3,3),(232,294,66,62,13,4)];MU=np.zeros((N,N),np.float32)
    for x0,y0,a,h_,ro,k in UN:
        q=math.radians(ro);ex=((X-x0)*math.cos(q)+(Y-y0)*math.sin(q))/a;ey=(-(X-x0)*math.sin(q)+(Y-y0)*math.cos(q))/h_
        lim=.92-(.46*np.exp(-((ex-.40)/.20)**2)*(1+.3*np.sin(ex*23)) if k==2 else .22*np.exp(-((ex+.5)/.13)**2) if k==4 else 0)+.03*np.sin(ex*9+k)+.05*n2;r_=np.where(ey<0,np.hypot(np.abs(ex)**1.12,ey),(np.abs(ex)**2.6+np.clip(ey,0,3)**2.6)**(1/2.6))+.025*n2;M=np.clip((1-r_)*a*.9+.5,0,1)*np.clip((lim-ey)*h_+.5,0,1);M=np.clip((sfoca(M,2)-.5)*2.2+.5,0,1);bu=np.exp(-((sfoca(M,3)-.42)/.24)**2)*(1-M*.6)
        ri=np.sin(ex*17+n1*1.2+n2*.5);H=H+20*np.exp(-((r_-1.22)/.17)**2)*sm(.35,-.2,ey)-13*np.exp(-((r_-1.02)/.055)**2)*sm(.9,.5,ey);mm=sfoca(M,1.6);H=H*(1-mm)+mm*(Hl*.62+40*np.sqrt(np.clip(1-ex*ex*.9,0,1))-20*sm(.35,1,ey)+1.5*ri-2.2*np.exp(-((ey-.30+.34*ex*ex+.05*n1)/.05)**2)*sm(-.9,.6,n1+n2*.4)-2.*np.exp(-((ey+.20+.34*ex*ex+.05*n1)/.05)**2)*sm(-.3,.9,n2-n1))
        z=fondi(('#fbeec4','#c4a468','#402618'),('#b89458','#6c4a2c','#24121a'),np.clip(.16+.22*ri+.32*n1+.50*sm(-.35,-.95,ey),0,1));z=fondi(z,('#6e4a30','#38201c','#140a10'),np.clip(sm(.45,.85,ey+.12*n2)*.7,0,1));cr_=np.exp(-((ex-.32*math.sin(k*2.)-.10*np.sin(ey*7+k))/.028)**2)*sm(-.55,.1,ey);z=fondi(z,('#4a2620','#200e12','#0a0408'),cr_*.9);H=H-6*cr_*M
        p=fondi(p,z,M);p=fondi(p,('#3a1622','#1a0812','#080308'),np.clip(bu*1.1,0,1)*.92);MU=np.maximum(MU,M)
    # ─── lo strappo: pelle arricciata, carne scura, e sotto l'osso
    TS_=[(-206,-12),(-150,-74),(-128,-146),(-74,-186),(-46,-250),(10,-262),(34,-318),(72,-286),(128,-300),(176,-262),(168,-206),(206,-158),(158,-118),(120,-60),(66,-34),(38,24),(4,-8),(-42,12),(-66,64),(-92,16),(-150,30)];T=masc([W(*q) for q in TS_]);T=np.clip((sfoca(T,4)+.05*n2+.03*n3-.5)*7+.5,0,1)
    D=sfoca(T,16);co=np.exp(-((D-.30)/.16)**2)*(1-T);H=H+15*co*sm(0,.2,D);os=sm(.40,.96,D)*T
    Ho=np.sqrt(np.clip(1-u*u,0,1))*rx*.62+n2*2+n3*.6;ck=np.zeros((N,N),np.float32)
    for P,q in(([(-128,-60),(-96,-96),(-104,-128),(-70,-160)],5),([(-96,-96),(-60,-90),(-34,-110)],4.4),([(-20,-236),(-6,-206),(-34,-180)],4.4),([(20,-20),(6,-50),(26,-74)],4),([(-70,20),(-84,-16),(-66,-40)],3.6)):s,d,t,_z=lin([W(*o) for o in P],q*4);k=np.zeros((N,N),np.float32);k[s]=np.exp(-(d/q)**2)*punta(t,.2,.4);ck=np.maximum(ck,k)
    # l'astuccio d'osso: la zanna nasce li' dentro, come nel cranio
    zP,zW=[W(-10,-104),W(104,-196),W(228,-262),W(330,-356),W(348,-492)],[118,116,94,60,7];dx,dy=zP[1][0]-zP[0][0],zP[1][1]-zP[0][1];l=math.hypot(dx,dy);dx,dy=dx/l,dy/l;av=(XX-zP[0][0])*dx+(YY-zP[0][1])*dy;pe=-(XX-zP[0][0])*dy+(YY-zP[0][1])*dx
    r0=74+5*n2;bo_=52+30*np.sqrt(np.clip(1-(pe/84)**2,0,1))+3.5*n2+1.6*n3+6*np.sin(pe/9.);As=np.sqrt(np.clip(1-(pe/r0)**2,0,1))*70*sm(-120,20,av)*sm(8,-10,av-bo_);Ho=Ho+As+9*np.exp(-((av-bo_+15)/11)**2)*(np.abs(pe)<r0)*sm(1.,.8,np.abs(pe/r0));H=H*(1-T)+(Ho-34*(1-os)-7*ck)*T
    p=fondi(p,('#d07a80','#7a2038','#22061a'),np.clip(co*(1.0+.45*n2+.2*n3),0,1)*sm(.14,.36,D+.04*n2)*.85);po=fondi(OSS,('#c89a5c','#6e4a30','#22121a'),np.clip(.30+.35*n1+.2*n2,0,1));po=fondi(po,('#8a1c30','#3c0814','#10040a'),np.clip(1-os*1.35,0,1)*.95);po=fondi(po,('#5a2c1e','#280e12','#10060a'),ck*.95);p=fondi(p,po,T)
    C=luci(riempi(H,m,3),p,base=.35,forza=.72,cavo=.040,bagno=.40+.6*MU,luc=26,viola=.12);bl=np.clip(sfoca(np.abs(T-.5)<.42,1.1)*1.0,0,1);C=C*(1-bl[...,None]*.72)+esa(INK)*bl[...,None]*.72
    corpo=posa(H,m,C,1220)
    # ─── la zanna: nasce dall'osso, passa sopra lo strappo ed esce
    z,mz=zanna_e(zP,zW,1230,colta=1)
    L=np.clip((bo_-av)*.9+.5,0,1)*m;bL=np.clip(sfoca(mz*(av<90),16)*3.2-.1,0,1)   # davanti l'orlo dell'osso copre la radice della zanna
    s=corpo+sotto(mz,m,12,20,13,.85)+z+ombra(L,9,0,9,.80,mz*(1-L))+immagine(C,L*bL)+tinta_(INK,np.exp(-((av-bo_)/3.4)**2)*sm(66,56,np.abs(pe))*.92)
    return s+sangue([W(-66,58),W(-70,96),W(-64,150)],[17,10,7],1241,9)+sangue([W(40,20),W(44,44),W(42,72)],[13,8,6],1243,6.5)
if __name__=='__main__':random.seed(1987);_n[0]=640000;scrivi('seme-orecchio',seme())
