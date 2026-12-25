# espressioni di Tarantola: palpebre, bocca e sopracciglia. Zampe, addome, gilet e capelli restano identici, pelo per pelo. Gli spilli non li molla mai: parla con un angolo solo
import re,sys
M=open('tarantola.py').read();CH=open('china.py').read();OC=CH[CH.index('def occhio('):]
E_=open('espr_s.py').read();exec(E_[E_.index('TOP="top=f('):E_.index('\nsu=lambda')])   # palpebre e aiuti: gli stessi di Sgrinfio
def occhi(s,top,pal=0):
    f=OC.replace('def occhio(','def occhio_(').replace(TOP,top);assert top in f
    return cambia(s.replace('\ndef faccia():','\n'+f+'\ndef faccia():'),"F.append(occhio(522,612",lambda r:r.replace('occhio(','occhio_(').replace(',p1)',",('#5c3452','#9c7480'))").replace(',p2)',",('#432448','#7a566e'))") if pal else r.replace('occhio(','occhio_('))
i=M.index('\ndef faccia():');LAB=[q for q in M[i:].split('\n') if q.startswith('    LS=[(540,786)')][0]
def bocca(s,f):   # nella faccia, non negli spilli: quelli restano fermi
    k=s.index('\ndef faccia():');a,b=s[:k],s[k:]
    for q in("F.append(shape([(548,784)","F.append(f'<path d=\"{path([(x+1,y+5)"):b=cambia(b,q,lambda r:piega(r,f))
    assert b.count(LAB)==1;return a+b.replace(LAB,piega(LAB,f))
def ciglia(s,f):
    a="    for P in([(584,584),(560,566)";assert s.count(a)==1;j=s.index(a);k=s.index('\n',j);return s[:j]+piega(s[j:k],f)+s[k:]   # il seme viene dal primo punto: quello non si sposta
def parla(s):
    k=s.index('\ndef faccia():');a,b=s[:k],s[k:]
    b=cambia(b,"F.append(sf(604,784,58",lambda r:r+"\n    F.append(shape([(544,786),(576,786),(606,788),(640,787),(652,790),(636,808),(608,829),(578,830),(556,812)],'#160512')+shape([(556,784),(582,785),(608,787),(632,787),(626,796),(604,799),(580,798),(562,793)],'#d8ccae')+hatch([(562,784),(626,786)],[(566,796),(622,796)],7,2.2,.02,lo=.6,hi=1,c='#4a2c40')+sf(592,820,24,7,'#8a3048',.85,0))")
    return a+cambia(b,"F.append(shape([(548,784)",lambda r:piega(r,lambda x,y:(x,round(y+(33 if y<795 else 36)*max(0,1-((x-592)/66)**2)))))
GOTE="\n    F.append(brush([(476,664),(494,684),(528,688)],6,.4,.5)+brush([(470,612),(458,622),(452,634)],5,.3,.6)+brush([(520,770),(512,780),(514,792)],6,.3,.5))"
IRA="\n    F.append(brush([(566,592),(580,600),(590,612)],7,.4,.4)+brush([(640,590),(626,599),(616,611)],7,.4,.4)+brush([(596,520),(604,508),(612,520)],6,.4,.4))"
MEZ="top=f([(-1,.12),(-.62,-.02),(-.1,-.06),(.45,-.03),(1.02,.02)])"
su=lambda x,y:(x,round(y-15*max(0,(600-x)/64)**1.5));giu=lambda x,y:(x,round(y+13*max(0,(592-x)/56)**1.5+(3 if y>795 else 0)))
def dopo(s,q,extra):k=s.index('\ndef faccia():');return s[:k]+cambia(s[k:],q,lambda r:r+extra)
ROSSI=lambda s:s.replace('fill="#7a3060"/>','fill="#c23a1c"/>').replace('fill="#e0663a"/>','fill="#ffc058"/>')
NASO="F.append(sf(604,784,58"
V={'tarantola-chiusi':occhi(M,CHI,1),'tarantola-parla':parla(M),
 'tarantola-contento':ciglia(dopo(bocca(occhi(M,MEZ),su),NASO,GOTE),lambda x,y:(x,y-(0 if x in(584,620) else 13 if x<600 else 3))),
 'tarantola-duro':ROSSI(ciglia(dopo(bocca(occhi(M,APE),giu),NASO,IRA),lambda x,y:(x,y+(0 if x in(584,620) else round(17*max(0,1-abs(x-602)/150)))))) }
for k in(sys.argv[1:] or V):s=V[k];exec(compile(s.replace("open('strati/tarantola.svg'",f"open('strati/{k}.svg'"),k,'exec'),{'__name__':'__main__'})
