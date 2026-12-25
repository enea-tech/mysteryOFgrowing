# ricava dai disegni approvati gli strati animabili (niente disegni nuovi: stessa mano, stessi pezzi)
import re,os
Z=open('z_src.py' if os.path.exists('z_src.py') else 'zorbo.py').read();P=open('p_src.py' if os.path.exists('p_src.py') else 'pianta.py').read()
def sub(s,a,b):
    assert a in s,a[:80];return s.replace(a,b)
Z=sub(Z,'<g fill="#e07a35" stroke="#e07a35" stroke-width="58" stroke-linejoin="round">{sil}</g>','')
TOP="top=f([(-1,.12),(-.62,-.1),(-.1,-.17),(.45,-.14),(1.02,.0)])"
CHI="top=f([(-1,.12),(-.62,.36),(-.1,.5),(.45,.38),(1.02,.02)])"
MEZ="top=f([(-1,.12),(-.62,.06),(-.1,.06),(.45,.06),(1.02,.03)])"
APE="top=f([(-1,.12),(-.62,-.24),(-.1,-.36),(.45,-.3),(1.02,-.03)])"
BOC='''o.append(shape([(508,790),(560,782),(606,786),(660,778),(716,762),(690,806),(640,838),(596,844),(546,828)],'#1a0c14')+shape([(540,788),(600,792),(662,784),(690,776),(676,796),(604,806),(552,802)],'#d9cc98')+brush([(574,790),(576,803)],4)+brush([(606,791),(607,806)],4)+brush([(640,788),(641,802)],4)+shape([(566,832),(600,818),(646,824),(622,838),(594,842)],'#7a3a44')+brush([(504,788),(560,781),(606,785),(660,777),(724,756)],13,.2,.2)+brush([(504,790),(546,832),(598,848),(644,840),(694,806),(720,762)],14,.2,.2)+brush([(560,862),(602,872),(650,858)],9,.4,.4))
# stelo fra le labbra'''
SOR='''o.append(brush([(492,784),(470,768),(462,744)],13,.2,.6)+brush([(720,756),(752,728),(760,704)],14,.2,.6)+brush([(446,716),(440,744),(452,776)],8,.4,.4)+brush([(778,690),(784,716),(774,744)],8,.4,.4))
# stelo fra le labbra'''
GRU='''o.append(brush([(506,790),(488,806),(484,826)],13,.2,.6)+brush([(708,768),(730,784),(734,806)],14,.2,.6))
# stelo fra le labbra'''
ST='# stelo fra le labbra'
V={'zorbo':Z,'zorbo-chiusi':sub(Z,TOP,CHI),'zorbo-parla':sub(Z,ST,BOC),
 'zorbo-contento':sub(sub(sub(Z,TOP,MEZ),'dy=-14 if m else 6','dy=-24 if m else -16'),ST,SOR),
 'zorbo-duro':sub(sub(Z,'dy=-14 if m else 6','dy=16 if m else 20'),ST,GRU)}
P=sub(P,'<feMergeNode in="or"/>','')
# colonna senza occhio: stessi calici al posto dell'orbita
occhio0=P.index('# occhio addormentato dentro la cima');occhio1=P.index('# foglie davanti, alla base')
piena="random.seed(9)\nfor x,y,s,g in((540,470,44,-26),(604,452,46,2),(668,470,44,26),(512,530,44,-34),(572,528,46,-8),(638,530,46,10),(698,532,44,34),(540,596,44,-22),(604,604,46,2),(670,596,44,24)):o.append(calice(x,y,s,g,random.choice(P[:2]+[P[2]]),9))\nfor x,y,l,g in((530,560,80,-150),(690,560,80,-30),(612,640,80,80),(604,470,80,-80),(650,500,60,-20)):o.append(pelo(x,y,l,g))\n"
P0=P[:occhio0]+piena+P[occhio1:]
c0=P.index("# rami e fusto")
def senza(s,a,b):
    i=s.index(a);j=s.index(b,i);return s[:i]+s[j:]
PV=senza(senza(P0,'# cime laterali','# zuccherine'),"o.append(cima(606,706",'random.seed(9)')
PV=senza(PV,'random.seed(9)','# foglie davanti, alla base')
PV=sub(PV,'# foglie davanti, alla base',"for a in((604,600,250,-90,G[0],0),(560,640,230,-128,G[1],8),(650,640,230,-52,G[1],-8),(604,560,300,-90,G[0],4),(604,680,270,-90,G[1],-6)):o.append(ventaglio(a[0],a[1],a[2],a[3],7,a[4],25,a[5]))\n# foglie davanti, alla base")
T="tutto=vaso+ade+bordo+mont+f'<g>{corpo}</g>'"
ch=lambda s:sub(s,T,"tutto=f'<g>{corpo}</g>'")
G0=P.index("tutto+=ventaglio(")
V.update({'pianta-occhio':ch(P),'pianta-comune':ch(P0),'pianta-foglie':ch(PV)})
va=sub(P,T,'tutto=vaso+ade+bordo+mont');va=re.sub(r"tutto\+=ventaglio\(.*\n",'',va);V['vaso']=va
V['fiore']=P0[:P0.index('# rami e fusto')]+"o=[]\nrandom.seed(5)\no.append(brush([(600,1080),(596,960),(604,860)],46,.05,.05)+brush([(600,1076),(596,960),(604,860)],26,.05,.05,'#5f7032'))\nfor a in((590,900,300,-160),(610,900,300,-20)):o.append(ventaglio(a[0],a[1],a[2],a[3],5,G[0],26,0))\no.append(cima(600,900,760,400,-2,11,1.25,.8))\ntutto=''.join(o)\n"+P0[P0.index("svg=f'''"):]
OGG={
'seme':"P=[(330,640),(380,430),(560,300),(790,330),(890,500),(860,720),(690,880),(460,850)];t=shape(P,'#8a6a3a')+shape([(560,330),(800,350),(880,520),(840,720),(690,860),(560,860),(740,700),(760,500)],'#5a3f22')+brush([(380,700),(520,560),(700,480),(850,500)],26,.1,.3)+shape([(400,560),(470,430),(600,360),(520,470),(440,600)],'#c9a566')+hatch([(840,560),(800,740),(680,860)],[(700,560),(680,700),(580,800)],14,14,.05)+shape([(520,600),(610,560),(560,660)],INK)+shape([(660,500),(740,490),(690,560)],INK)+brush(P+[P[0]],40,.1,.1,closed=True)",
'spora':"C=cr([(600+300*math.cos(k*math.pi/8)*(1.12 if k%2 else .92),600+300*math.sin(k*math.pi/8)*(1.12 if k%2 else .92)) for k in range(16)],True);t=shape(C[::12],'#6f9a2c')+shape([(660,320),(860,440),(880,680),(720,880),(480,880),(700,760),(770,560)],'#41601f')+shape([(400,520),(460,400),(600,360),(500,460),(450,580)],'#dff58a')+dots(600,600,190,190,16,16,38,'#2c4418',.9)+dots(560,560,170,170,12,10,20,'#e9ffa0',.9)+brush(C[::12]+[C[0]],44,.1,.1,closed=True)+''.join(brush([(600+330*math.cos(a),600+330*math.sin(a)),(600+400*math.cos(a+.05),600+400*math.sin(a+.05)),(600+450*math.cos(a+.16),600+450*math.sin(a+.16))],30,.05,.4)+f'<circle cx=\"{600+462*math.cos(a+.18):.0f}\" cy=\"{600+462*math.sin(a+.18):.0f}\" r=\"34\" fill=\"{INK}\"/><circle cx=\"{600+462*math.cos(a+.18):.0f}\" cy=\"{600+462*math.sin(a+.18):.0f}\" r=\"18\" fill=\"#b6f04a\"/>' for a in [k*math.pi/4+.2 for k in range(8)])",
'goccia':"P=[(600,170),(760,440),(860,680),(780,930),(600,1010),(420,930),(340,680),(440,440)];t=shape(P,'#4f93a0')+shape([(640,260),(780,480),(840,700),(760,910),(600,985),(700,800),(720,560)],'#2a5a6b')+shape([(440,640),(480,520),(540,440),(520,600),(500,760)],'#c8f0ea')+hatch([(830,640),(790,860),(660,980)],[(720,640),(680,820),(560,920)],13,14,.05)+brush(P+[P[0]],44,.1,.1,closed=True)"}
for k,c in OGG.items():V[k]=f'''from china import *
random.seed(8)
{c}
open('{k}.svg','w').write(f"<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 1200 1200' width='1200' height='1200'>{{t}}</svg>")'''
V['foglia-secca']="""from china import *
"""+P[P.index('random.seed(42)'):P.index('def ventaglio')]+"""
random.seed(3);tutto=foglia(130,620,980,-8,-26,.17,('#d9b84a','#b0822e','#6b4420'),0,ink=26)
"""+P[P.index("svg=f'''"):]
for n,s in V.items():
    s=re.sub(r"open\('[\w-]+\.svg','w'\)",f"open('strati/{n}.svg','w')",s);exec(compile(s,n,'exec'),{'__name__':n})
print(list(V))
