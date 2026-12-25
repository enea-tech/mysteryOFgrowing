# espressioni di Sgrinfio: palpebre, bocca e sopracciglia. Guscio, cappotto e zerbino restano identici, filo per filo
import re,sys
M=open('sgrinfio.py').read();CH=open('china.py').read();OC=CH[CH.index('def occhio('):]
TOP="top=f([(-1,.12),(-.62,-.1),(-.1,-.17),(.45,-.14),(1.02,.0)])";assert TOP in OC
CHI="top=f([(-1,.12),(-.62,.36),(-.1,.5),(.45,.38),(1.02,.02)])";MEZ="top=f([(-1,.12),(-.62,.04),(-.1,.03),(.45,.04),(1.02,.03)])";APE="top=f([(-1,.12),(-.62,-.24),(-.1,-.36),(.45,-.28),(1.02,-.04)])"
def cambia(s,inizio,nuova):   # esegue la riga originale, butta il risultato e rimette il caso com'era: tutto quello che viene dopo non si muove
    k='\n    '+inizio;assert s.count(k)==1,(s.count(k),inizio);i=s.index(k)+1;j=s.index('\n',i);r=s[i:j];I='    '
    return s[:i]+I+"_n=len(F);_a=random.getstate()\n"+r+"\n"+I+"_b=random.getstate();del F[_n:];random.setstate(_a)\n"+nuova(r)+"\n"+I+"random.setstate(_b)"+s[j:]
def occhi(s,top,pal=0):
    f=OC.replace('def occhio(','def occhio_(').replace(TOP,top);assert top in f
    return cambia(s.replace('def faccia():',f+'\ndef faccia():'),"F.append(occhio(504,612",lambda r:r.replace('occhio(','occhio_(').replace(',p1)',",('#4c2a6c','#7d5aa0'))").replace(',p2)',",('#40205c','#69488a'))") if pal else r.replace('occhio(','occhio_('))
def piega(r,f):return re.sub(r'\((\d{3}),(\d{3})\)',lambda m:'(%d,%d)'%f(int(m[1]),int(m[2])),r)
def bocca(s,f):
    for q in("F.append(sf(600,846,70,9,OM","F.append(shape([(520,846)","LS=[(494,840)","F.append(f'<path d=\"{path([(x+3,y+7)"):s=cambia(s,q,lambda r:piega(r,f))
    return s
def ciglia(s,f):
    for q in("F.append(brush([(424,556)","for N,a,b,C in((60,7,11"):s=cambia(s,q,lambda r:piega(r,f))
    return s
def dopo(s,inizio,extra):return cambia(s,inizio,lambda r:r+extra)
su=lambda x,y:(round(608+(x-608)*1.09),round(y-34*min(1.3,abs(x-612)/126)**1.7+4))
giu=lambda x,y:(x,round(y+26*min(1.2,abs(x-590)/130)**1.6-6))
def apre(x,y):return x,round(y+40*max(0,1-((x-600)/120)**2))
def parla(s):
    s=cambia(s,"F.append(sf(600,846,70,9,OM",lambda r:"    F.append(shape([(508,838),(560,828),(620,820),(676,808),(724,790),(712,832),(664,872),(604,890),(546,874)],'#0f0410')+shape([(616,822),(652,812),(700,800),(706,808),(694,818),(660,826),(630,832)],'#8a3440')+sf(664,816,24,5,'#d0707a',.8,0)+shape([(552,872),(590,856),(640,854),(676,858),(648,878),(604,888),(570,882)],'#7e3444')+sf(610,864,30,5,'#c4707a',.8,0))")
    s=cambia(s,"F.append(shape([(520,846)",lambda r:piega(r,apre))
    a="F.append(brush([(x,y),(x+u*5";assert s.count(a)==1;return s.replace(a,"(F.append if not(500<x<716 and y<906-abs(x-606)*.3) else (lambda q:0))(brush([(x,y),(x+u*5")
GOTE="+brush([(448,700),(474,716),(510,714)],8,.4,.5)+brush([(700,708),(734,712),(764,694)],8,.4,.5)+brush([(436,626),(424,642),(430,660)],6,.3,.6)+brush([(772,618),(784,634),(778,654)],6,.3,.6)+sf(478,694,30,11,'#eef4b0',.7,0)+sf(728,690,26,10,'#c2cf6a',.6,0)"
BASSO=lambda x,y:(x,round(y+20-26*min(1,abs(x-604)/170)));ALTO=lambda x,y:(x,y-(16 if x>606 else 2))
FRONTE="+brush([(584,520),(596,552),(588,584)],11,.3,.5)+brush([(622,520),(611,552),(618,586)],11,.3,.5)+brush([(560,602),(580,610),(594,622)],7,.4,.4)+brush([(646,600),(626,610),(612,622)],7,.4,.4)"
V={'sgrinfio-chiusi':occhi(M,CHI,1),'sgrinfio-parla':parla(M),
 'sgrinfio-contento':ciglia(dopo(bocca(occhi(M,MEZ),su),"F.append(sf(502,694,38,8",GOTE and "\n    F.append("+GOTE[1:]+")"),ALTO),
 'sgrinfio-duro':ciglia(dopo(bocca(occhi(M,APE),giu),"F.append(sf(502,694,38,8","\n    F.append("+FRONTE[1:]+")"),BASSO)}
for k in(sys.argv[1:] or V):s=V[k];exec(compile(s.replace("open('strati/sgrinfio.svg'",f"open('strati/{k}.svg'"),k,'exec'),{'__name__':'__main__'})
