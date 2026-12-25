# espressioni di Nonna Nebula: stessi pezzi, cambiano palpebre, sopracciglia e bocca
import re,inspect
N=open('nebula.py').read();CH=open('china.py').read();OC=CH[CH.index('def occhio('):]
N=N.replace('<g fill="#e07a35" stroke="#e07a35" stroke-width="58" stroke-linejoin="round">{sil}</g>','').replace("open('zorbo.py')","open('zorbo_src.py')")
TOP="top=f([(-1,.12),(-.62,-.1),(-.1,-.17),(.45,-.14),(1.02,.0)])"
assert TOP in OC and N.count("random.seed(12)")==1
def con(top,n):return n.replace("random.seed(12)",OC.replace(TOP,top)+"\nrandom.seed(12)")
def sub(n,a,b):
    assert a in n,a[:60];return n.replace(a,b)
CHI="top=f([(-1,.12),(-.62,.36),(-.1,.5),(.45,.38),(1.02,.02)])";MEZ="top=f([(-1,.12),(-.62,.1),(-.1,.1),(.45,.08),(1.02,.03)])";APE="top=f([(-1,.12),(-.62,-.42),(-.1,-.62),(.45,-.5),(1.02,-.05)])"
i=N.index("o.append(shape([(528,800)");j=N.index("\nfor x,l in((556,9)")
PAR='''o.append(shape([(530,796),(568,782),(596,774),(613,780),(630,774),(660,780),(700,788),(676,836),(613,862),(556,838)],'#8f2f42')+shape([(546,800),(613,800),(686,794),(662,826),(613,840),(566,828)],'#1a0c14')+shape([(556,801),(613,803),(676,796),(664,810),(613,816),(566,812)],'#d9cc98')+shape([(580,832),(613,824),(648,828),(613,840)],'#8a3a48')+shape([(580,846),(612,850),(642,842),(612,858)],'#d08078')+brush([(514,788),(550,800),(613,803),(676,796),(718,776)],10,.2,.25)+brush([(534,794),(568,781),(596,773),(613,780),(632,773),(662,779),(696,786)],7,.4,.4)+brush([(520,800),(556,840),(613,864),(672,838),(708,792)],11,.3,.3)+brush([(506,776),(504,792),(512,806)],8)+brush([(726,758),(734,774),(728,792)],8)+''.join(brush([(x,803),(x+1,814)],3) for x in(584,602,622,642)))'''
SOR="\no.append(brush([(514,790),(496,774),(490,752)],12,.2,.6)+brush([(720,776),(742,752),(746,730)],12,.2,.6)+brush([(470,730),(462,756),(474,786)],7,.4,.4)+brush([(762,716),(768,742),(756,770)],7,.4,.4))"
V={'nebula':N,'nebula-chiusi':sub(con(CHI,N),'{gal}</g>','</g>'),'nebula-parla':N[:i]+PAR+N[j:],'nebula-contento':con(MEZ,N[:j]+SOR+N[j:]),'nebula-duro':sub(con(APE,N),"d=-16 if m else 0","d=-34 if m else -20")}
for k,s in V.items():
    exec(compile(s.replace("open('nebula.svg'",f"open('strati/{k}.svg'"),k,'exec'),{})
