# espressioni di Kaktus Kowalski: palpebre, arcate, bocca sotto i baffi e fiore, che segue l'umore
K=open('kaktus.py').read();CH=open('china.py').read();OC=CH[CH.index('def occhio('):]
TOP="top=f([(-1,.12),(-.62,-.1),(-.1,-.17),(.45,-.14),(1.02,.0)])"
CHI="top=f([(-1,.12),(-.62,.36),(-.1,.5),(.45,.38),(1.02,.02)])";MEZ="top=f([(-1,.12),(-.62,.1),(-.1,.1),(.45,.08),(1.02,.03)])"
def sub(s,a,b):
    assert s.count(a)==1,(s.count(a),a[:70]);return s.replace(a,b)
def occhi(s,top):return sub(s,"random.seed(6);pal=",OC.replace(TOP,top)+"\nrandom.seed(6);pal=")
def arcate(s,sx,dx):   # sposta le sopracciglia: su = sorpresa, giu' = severo
    i=s.index("o.append(brush([(348,520)");j=s.index("\n",i);r=s[i:j]
    r=r.replace("(348,520),(420,500),(510,512),(578,556),(600,584)",f"(348,{520+sx*.4}),(420,{500+sx}),(510,{512+sx}),(578,{556+sx*.8}),(600,{584+sx*.4})").replace("(856,508),(786,490),(694,504),(628,552),(608,584)",f"(856,{508+dx*.4}),(786,{490+dx}),(694,{504+dx}),(628,{552+dx*.8}),(608,{584+dx*.4})")
    return s[:i]+r+s[j:]
def fiore(s,l,w,giu=0):
    s=sub(s,"def petalo(a,l,w,c1,c2):",f"def petalo(a,l,w,c1,c2):\n    l*={l};w*={w};a+={giu}*(1 if math.cos(a)>0 else -1)");return s
LAB="+brush([(530,916),(612,930),(694,912)],9,.4,.4)"
APERTA="+shape([(508,872),(560,866),(612,872),(664,866),(712,870),(690,924),(612,946),(536,926)],'#5b5448')+shape([(520,868),(612,866),(704,866),(676,908),(612,922),(548,910)],'#170c12')+shape([(560,900),(612,890),(664,898),(640,914),(588,916)],'#7a3f42')+brush([(516,874),(546,922),(612,946),(682,922),(712,872)],10,.3,.3)"
V={'kaktus':K,'kaktus-chiusi':occhi(K,CHI),'kaktus-parla':sub(K,LAB,APERTA),
 'kaktus-contento':fiore(arcate(occhi(K,MEZ),-14,-16),1.2,1.2),
 'kaktus-duro':fiore(arcate(occhi(K,MEZ),16,18),.86,.72,.55)}
V['kaktus-contento']=sub(V['kaktus-contento'],"# ── un fiore solo","o.append(brush([(380,690),(420,718),(478,716)],9,.4,.4)+brush([(738,712),(796,716),(840,686)],9,.4,.4)+brush([(366,640),(352,664),(362,690)],7,.4,.4)+brush([(858,634),(872,658),(862,684)],7,.4,.4))\n# ── un fiore solo")
for k,s in V.items():exec(compile(s.replace("open('kaktus.svg'",f"open('strati/{k}.svg'"),k,'exec'),{})
