# Il molo della Palude: assi vecchie su pali. Le piante ci stanno appoggiate sopra
from scultura import *
CF,SF=.951,.31;YB=300;LU_=330;AC=-104   # quota delle assi, profondita', livello dell'acqua
mondo=lambda x,Y,z:(540+(x-540)*(1-.17*(1-z/LU_)),YB-Y*CF+z*SF,z*CF+Y*SF)   # verso il fondo le assi si stringono: e' un pavimento, non una staccionata
def asse(S,x0,w,L,seme,oid):
    R=np.random.default_rng(seme);T=tile(1.25,31,1,300,1.,1.);nv,nu=int(w*G*1.8),int(L*G*1.1);v,u=np.meshgrid(np.linspace(-1,1,nv),np.linspace(0,1,nu),indexing='ij');a,b,c=R.uniform(-1.6,1.6),R.uniform(-2.5,2.5),R.uniform(0,900)
    ve=samp(T,v*w*3.4+c,u*L*.16+c);cr_=samp(T,v*w*1.5+c+300,u*L*.05);Y=a*v+b*(u-.5)+.62*ve-2.4*sm(1.25,2.0,cr_)-4.5*np.abs(v)**9-2.*sm(.985,1.,u)+R.uniform(-1.4,1.4);x=x0+w/2+v*(w/2-1.1)*(1+.010*np.sin(u*9+c))
    S.mesh(*mondo(x,Y,u*L),20,oid,ve*.5+.5,u*L);S.mesh(*mondo(x[:,-1:]*np.ones(int(17*G*1.6)),Y[:,-1:]-np.linspace(0,17,int(17*G*1.6))[None],L-.8*np.abs(np.linspace(-1,1,int(17*G*1.6)))[None]**6*2+.7*samp(T,v[:,:1]*w*4+c,np.linspace(0,30,int(17*G*1.6))[None])),21,oid,v[:,:1]*w/2,np.linspace(0,17,int(17*G*1.6))[None])
    return [(x0+w*k,z) for k in(.26,.74) for z in(26,L-24)]
def palo(S,x,z,su,r,seme,oid):
    T=tile(1.25,32,1,200);g=random.Random(seme);X=tubo3([mondo(x+g.uniform(-3,3),su,z),mondo(x,(su+AC)/2,z),mondo(x+g.uniform(-2,2),AC,z)],lambda t:r*(1+.05*t),rilievo=lambda t,a:.045*samp(T,a*r*2.4+seme*50,t*.22)-.10*sm(1.2,1.9,samp(T,a*r*1.1+seme*70,t*.06)));S.mesh(X[0],X[1],X[2],22,oid,X[3],X[4])
    a,q=np.meshgrid(np.linspace(0,2*np.pi,int(7*r*G*1.4)),np.linspace(0,1,int(r*G*2)),indexing='ij');S.mesh(*mondo(x+r*q*np.cos(a),su+1.5*np.cos(q*16)*(q<.95)-3*q**8,z+r*q*np.sin(a)),21,oid,q*r,a)
def giri(S,x,z,y,r,n_,oid):   # corda attorno al palo
    for k in range(n_):
        P=[mondo(x+(r+4)*math.cos(a),y-k*8.6+2*math.sin(a+k),z+(r+4)*math.sin(a)) for a in np.linspace(-.6,math.pi+.6,14)];X=tubo3(P,lambda t:5.4,rilievo=lambda t,a:.16*np.abs(np.cos(1.5*a+t*.30))-.08);S.mesh(X[0],X[1],X[2],9,oid+k,X[3],X[4])
def molo(seme,x0=20,x1=1060,L=LU_):   # torna il disegno con la sua trasparenza e la riga dell'acqua
    R=random.Random(seme);S=Scena();x=x0;i=0;CH=[]
    while x<x1-30:
        w=min(R.uniform(56,84),x1-x);CH+=asse(S,x,w,L+R.gauss(0,6),seme*100+i,100+i);x+=w+R.uniform(.8,3.2);i+=1
    T=tile(1.3,33,1,300);h,v=np.meshgrid(np.linspace(0,30,int(30*G*1.6)),np.linspace(x0+6,x1-6,int((x1-x0)*G*1.4)),indexing='ij');S.mesh(*mondo(v,-17-h,L-16+1.6*samp(T,v*.10,h*3.2)-3*np.abs(h/15-1)**8),23,90,h,v)
    n_=5
    for k in range(n_):
        px=x0+24+(x1-x0-48)*k/(n_-1)+R.uniform(-14,14)*(0<k<n_-1);e=k in(0,n_-1);palo(S,px,L+(6 if e else -24),(46 if e else -19),19 if e else 17,seme*10+k,60+k)
        if e:giri(S,px,L+6,34,19,3,70+5*k)
    S.chiudi();q=Quadro(S,ombra=1.);U,V,M,I=S.U,S.V,S.M,S.I;var=np.random.default_rng(seme).random(400).astype(np.float32)[I]-.5;ba=np.clip(rum(40,51,4)*.4+.4,0,1)
    P=lambda k:[mc('#0b0614','#0a0b14',k),mc('#22162c','#1c2226',k),mc('#46343f','#3c4438',k),mc('#735d57','#6c7450',k),mc('#a39075','#a3a976',k),mc('#d6cba0','#dadcaa',k)]
    m=(M==20);q.tinta(m,P(ba*.7),tono=var*.15+.10*(U-.5)-.13+.05*sm(0,L,V),om=.26,luna=.05,viola=.10);m=(M==21);q.tinta(m,P(ba*.4),tono=var*.12-.02+.06*np.cos(U*1.5),om=.2,luna=.1);m=(M==22);w_=sm(.62,.95,V*0+U);q.tinta(m,P(np.clip(ba*.6+.5*w_,0,1)),tono=-.05-.22*sm(.72,1.,U),om=.24,luna=.12,viola=.40);m=(M==23);q.tinta(m,P(ba*.3),tono=-.16,om=.3,luna=.05,viola=.35);m=(M==9);q.tinta(m,['#1d1218','#554234','#957c58','#c9b488','#f0e4bc'],luna=.15)
    # chiodi arrugginiti
    for cx,cz in CH:
        X,Y,_=mondo(cx,1,cz);d=np.hypot(xx-X,(yy-Y)*1.7);on=(M==20);q.velo('#4a1f18',np.exp(-(np.hypot(xx-X,(yy-Y-5)*.5)/4.2)**2)*on*.55);q.velo('#0b0610',sm(4.2,3.2,d)*on);q.velo('#a58a78',sm(1.7,.8,np.hypot(xx-X+1,(yy-Y+.7)*1.6))*on*.9)
    # muschio agli orli e sui pali
    mu=sm(.55,1.45,rum(38,54,4)+.9*np.exp(-((V-(L-6))/34)**2)*(M==20)+.7*(M==21)+1.1*sm(.55,.95,U)*(M==22)-.35+.4*(M==23)*0)*np.isin(M,(20,21,22));F1,F2,Ic,dx,dy=cellule(xx/3.0+.5*rum(9,41,2),yy/2.4+.5*rum(9,42,2),13);mu=mu*sm(.05,.45,mu+.5*(Ic-.5));hm=sfoca(mu,2.6)+.45*sfoca(mu,7);gy_,gx_=np.gradient(hm*G*9);q.velo('#07040c',S.m*np.clip(np.roll(hm,(int(4*G),int(3*G)),(0,1))-hm,0,1)*1.4)
    q.velo(rampa(['#0e121a','#2a3626','#55663a','#8d9c55','#c9cf86'],np.clip(q.l*.62+.13+.55*np.clip(-gx_*.5-gy_*.8,-.7,.7)-.30*F1+.20*(Ic-.5)-.2*q.o,0,1)),mu*np.clip(1.15-.45*F1,0,.94));q.velo(INK,S.segni(t=2.2,grosso=.9)*S.m)
    a=S.m;k=sfoca(a,1.9);bo=np.clip((k-np.clip(.20+.05*rum(26,3),.10,.30))*9,0,1);y_=mondo(0,AC,L)[1];bo=bo*(yy<y_+7);A=np.maximum(bo,a);C=q.C*a[...,None]+INK*(1-a[...,None]);return np.dstack([np.clip(C,0,1),A]).astype(np.float32),y_
if __name__=='__main__':   # python3 molo.py 1|2 : la fila dietro e quella davanti
    import sys;k=int(sys.argv[1]);A,y=molo(k,*((26,1058) if k==1 else (-30,1112)));np.save(f'fin/molo{k}.npy',np.nan_to_num(A))
