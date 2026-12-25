# la mano di Sgrinfio che striscia sul bancone: aperta (allunga) e chiusa (ha preso). Stesso braccio nelle due, cambiano solo le dita
exec(open('sgrinfio.py').read().replace("if __name__=='__main__':","if 0:"))
def braccio():
    random.seed(41);P=[(-80,640),(60,628),(200,622),(330,618),(440,616)];W=lambda t:196-34*t+8*math.sin(t*14)
    s,q,N=tubo(P,W,lambda t:LA,lambda t:.07*math.sin(t*23+1),19,1,12,20);k=lambda t,m:q(max(0,min(N-1,int(t*(N-1)))),m);Q=[k(t/20,1) for t in range(21)]+[k(t/20,-1) for t in range(21)][::-1]
    c=pieghe([([k(.30,-.9),k(.36,-.2),k(.33,.5)],20,1),([k(.55,.9),k(.50,.2),k(.54,-.5)],24,1),([k(.74,-.9),k(.79,-.3),k(.76,.4)],18,1),([k(.16,.8),k(.13,.1),k(.17,-.6)],20,1)],'#6d82a8','#120d22','#b4c4de')
    for a,b in((.42,-.8),(.63,.75),(.24,-.75),(.86,.7)):c+=brush([k(a,b),k(a+.03,b*.5),k(a+.01,b*.05)],7,.2,.7)
    return s+clip(Q,c+lana(Q,700,.0,6)+hatch([k(t,-.98) for t in(0,.3,.6,.9)],[k(t,-.52) for t in(0,.3,.6,.9)],34,4.6,.05,lo=.2,hi=.9)),k
def polso(k):   # polsino rivoltato: la mano ci entra dentro, col buio in fondo
    Q=cr([(380,524),(420,508),(462,516),(482,560),(488,616),(482,672),(462,716),(420,726),(382,712),(372,616)],True)
    return f'<path d="{path(Q)}" fill="{INK}" stroke="{INK}" stroke-width="17" stroke-linejoin="round"/>'+clip(Q,f'<path d="{path(Q)}" fill="#3c4b6e"/>'+sf(420,560,34,30,'#8fa3c4',.9,1)+sf(430,672,40,40,'#120d22',.95,2)+lana(Q,300,-.1,8)+cuci(cr([(402,524),(394,580),(394,650),(404,712)],False,9))+hatch([(478,690),(486,560)],[(450,690),(462,560)],16,4,.05)+sf(486,616,12,100,'#120d22',.7,1))
def dorso(sotto):   # dorso della mano: copre l'attacco delle dita e sfuma verso le nocche, cosi' le dita nascono da qui
    B=cr([(400,532),(500,522),(590,501),(676,482),(716,512),(742,560),(752,612),(738,662),(700,684),(600,690),(500,690),(400,690)],True)
    c=f'<path d="{path(B)}" fill="{PE[1]}"/>'+sf(560,556,110,34,'#d9e58a',.85,2)+sf(560,680,150,34,'#2a1838',.85,2)+sf(660,560,50,40,'#c4d272',.7,2)
    for (a,b,d),w in((((470,590),(580,560),(690,520)),13),(((470,604),(590,586),(716,552)),14),(((470,620),(590,614),(732,598)),14),(((470,636),(585,642),(716,646)),12)):c+='<g filter="url(#b5)">'+brush([(a[0],a[1]+9),(b[0],b[1]+10),(d[0]-14,d[1]+13)],w,.4,.5,'#3f4a2a',.75)+brush([a,b,(d[0]-10,d[1])],w*.7,.4,.5,'#eef4b0',.75)+'</g>'
    c+=brush([(486,600),(540,598),(570,574),(620,568)],7,.5,.6,'#5a7a5c',.6)+brush([(500,650),(560,640),(610,648),(650,630)],6,.5,.6,'#5a7a5c',.55)+dots(590,600,90,50,16,1.4,3.6,'#5c3a6a',.45)+sf(540,540,40,14,'#6a3a7c',.35,1)+hatch([(480,694),(600,694),(690,690)],[(480,660),(600,662),(690,664)],22,4.2,.05,lo=.2,hi=.9)
    i=nuovo();return f'<linearGradient id="sfu{i}" gradientUnits="userSpaceOnUse" x1="610" y1="0" x2="704" y2="0"><stop offset="0" stop-color="#fff"/><stop offset="1" stop-color="#000"/></linearGradient><mask id="ma{i}" maskUnits="userSpaceOnUse" x="0" y="0" width="1200" height="1200"><rect width="1200" height="1200" fill="url(#sfu{i})"/></mask><g mask="url(#ma{i})">{clip(B,c)}</g>'+brush([(470,543),(540,522),(610,498),(690,480)],12,.05,.25)+brush([(520,700),(590,694),(650,682),(712,670)],12,.3,.2)
DITA={'aperta':[([(440,580),(560,548),(680,508),(800,484),(900,506),(948,560)],42),([(438,592),(570,568),(715,538),(860,526),(980,556),(1034,616)],48),([(438,612),(580,600),(735,586),(890,586),(1020,624),(1072,690)],51),([(438,634),(575,638),(725,642),(870,660),(985,704),(1028,764)],49)],
 'chiusa':[([(440,580),(560,546),(680,506),(778,508),(822,556),(806,612)],43),([(438,592),(570,566),(715,534),(832,540),(886,600),(868,668)],49),([(438,612),(580,598),(735,582),(860,596),(914,662),(890,734)],52),([(438,634),(575,636),(725,636),(842,662),(888,730),(856,794)],50)]}
POL={'aperta':[(450,660),(545,706),(640,748),(740,776),(820,780)],'chiusa':[(450,660),(545,710),(640,756),(730,790),(806,792)]}
import sys
for n in(sys.argv[1:] or DITA):
    s,k=braccio();o=s
    random.seed(52);pol=ditoP(POL[n],55)
    for j,(P,w) in enumerate(DITA[n]):random.seed(60+j);o+=ditoP(P,w)
    random.seed(77);o+=dorso(0)+pol
    # la radice del pollice sparisce nel dorso
    o+='<g filter="url(#b3)">'+brush([(470,664),(530,686),(590,714)],34,.4,.6,PE[1],.9)+'</g>'+brush([(444,690),(500,716),(560,744)],11,.2,.5)
    random.seed(78);o+=polso(k)
    open(f'strati/mano-{n}.svg','w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 1200" width="1200" height="1200"><defs>{DEF}</defs>{o}</svg>')
