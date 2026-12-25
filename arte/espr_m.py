# espressioni di DJ Micelio: palpebre, bocca, pieghe e occhiali. Il resto del disegno resta identico, filo per filo
import re
M=open('micelio.py').read();CH=open('china.py').read();OC=CH[CH.index('def occhio('):]
TOP="top=f([(-1,.12),(-.62,-.1),(-.1,-.17),(.45,-.14),(1.02,.0)])"
CHI="top=f([(-1,.12),(-.62,.36),(-.1,.5),(.45,.38),(1.02,.02)])";MEZ="top=f([(-1,.12),(-.62,.06),(-.1,.06),(.45,.06),(1.02,.03)])"
assert TOP in OC
APE="top=f([(-1,.12),(-.62,-.2),(-.1,-.3),(.45,-.24),(1.02,-.02)])"
def riga(s,inizio):
    assert s.count('\n'+inizio)==1,(s.count('\n'+inizio),inizio);i=s.index('\n'+inizio)+1;return i,s.index('\n',i)
def cambia(s,inizio,nuova):   # esegue la riga originale e butta il risultato, cosi' il caso prosegue uguale per tutto quello che viene dopo
    i,j=riga(s,inizio);r=s[i:j];return s[:i]+"_n=len(F);_a=random.getstate();"+r+"\n_b=random.getstate();del F[_n:];random.setstate(_a)\n"+nuova(r)+"\nrandom.setstate(_b)"+s[j:]
def occhi(s,top,nude=0):
    f=OC.replace('def occhio(','def occhio_(').replace(TOP,top);assert top in f
    return cambia(s,"F.append(occhio(508",lambda r:f+"\n"+(r.replace('occhio(','occhio_(') if not nude else r.replace('occhio(','occhio_(').replace(',pl)',",('#9a8492','#d6c6bc'))").replace(',pd)',",('#6f5a70','#a8929a'))")))
def occhiali(s,dx,dy,rot):
    a="+occhiali()+";assert s.count(a)==1;return s.replace(a,f"+'<g transform=\"translate({dx} {dy}) rotate({rot} 601 610)\">'+occhiali()+'</g>'+")
BOCCA="F.append(shape(LI,'#a8635e')"
PIEGHE="for P,w in(([(534,768),(500,790)"
APERTA='''F.append(shape([(520,818),(556,806),(590,800),(606,806),(624,800),(660,803),(700,810),(686,842),(650,872),(606,880),(560,870),(532,846)],'#7a4048')+shape([(536,822),(606,818),(686,814),(664,850),(608,862),(560,850)],'#170a12')+shape([(548,824),(606,821),(674,817),(660,829),(608,833),(562,832)],'#d9cda8')+brush([(576,823),(577,832)],3.6)+brush([(604,821),(604,833)],3.6)+brush([(634,820),(633,831)],3.6)+shape([(572,852),(608,844),(646,846),(622,859),(594,860)],'#8a3f4c')+shape([(556,858),(608,868),(658,852),(640,872),(606,879),(566,870)],'#a8635e')+brush([(560,862),(608,872),(654,858)],4,.3,.4,'#e0a498',.8)+brush([(508,816),(550,807),(590,801),(606,807),(624,801),(664,804),(712,802)],10,.25,.25)+brush([(512,820),(536,850),(564,874),(608,884),(652,875),(688,844),(708,808)],10,.25,.25)+brush([(712,804),(722,792),(720,776)],8,.2,.6)+brush([(504,820),(494,826),(490,838)],8,.2,.6))'''
def sorriso(r):return r.replace("(504,820),(548,829),(604,830),(656,826),(712,804)","(496,808),(544,828),(604,834),(660,826),(720,794)").replace("(712,804),(722,792),(720,776)","(720,794),(736,778),(738,756)").replace("(504,820),(494,826),(490,838)","(496,808),(482,794),(480,774)")
def broncio(r):return r.replace("(504,820),(548,829),(604,830),(656,826),(712,804)","(506,832),(548,824),(604,820),(656,822),(708,828)").replace("(712,804),(722,792),(720,776)","(708,828),(720,838),(724,856)").replace("(504,820),(494,826),(490,838)","(506,832),(494,842),(490,858)")
GUANCE="\nF.append(brush([(440,690),(470,704),(504,700)],8,.4,.5)+brush([(702,696),(738,700),(768,684)],8,.4,.5)+brush([(424,628),(412,646),(420,664)],6,.3,.6)+brush([(782,622),(794,640),(788,660)],6,.3,.6)+sf(476,684,30,12,'#fff6df',.7,0)+sf(730,682,26,10,'#e8d4bc',.6,0))"
FRONTE="\nF.append(brush([(580,496),(592,528),(586,566)],11,.3,.5)+brush([(624,496),(612,528),(618,566)],11,.3,.5)+brush([(601,488),(602,512),(601,536)],7,.4,.4)+brush([(566,584),(584,594),(596,606)],7,.4,.4)+brush([(636,584),(618,594),(606,606)],7,.4,.4)+soprac([(442,554),(478,538),(530,540),(584,578)],1)+soprac([(764,548),(728,532),(678,540),(620,580)],-1))"
SOPRAC="""def soprac(P,v):   # sopracciglia folte: fili di micelio che nascono dalla pelle e scendono verso il naso
    s=brush([(x,y+10) for x,y in P],15,.3,.3,INK,.9);Q=cr(P,False,24)
    for N,w,C in((34,8,('#24395a','#3d5b7a')),(44,6,('#5d87a0','#86aebf')),(30,4,('#b9d6da','#e2f0ee'))):
        for _ in range(N):
            t=random.uniform(0,.86);x,y=Q[int(t*(len(Q)-1))];x2,y2=Q[min(len(Q)-1,int((t+random.uniform(.12,.24))*(len(Q)-1)))];d=random.uniform(-9,8);s+=brush([(x,y+d+3),((x+x2)/2,(y+y2)/2+d-4),(x2,y2+d*.5)],w*random.uniform(.7,1.1),.2,.6,random.choice(C),.96)
    for _ in range(9):t=random.uniform(.05,.8);x,y=Q[int(t*(len(Q)-1))];x2,y2=Q[min(len(Q)-1,int((t+.16)*(len(Q)-1)))];d=random.uniform(-6,7);s+=brush([(x,y+d),((x+x2)/2,(y+y2)/2+d-3),(x2,y2+d)],3.4,.3,.6,INK,.8)
    return s"""
def dopo(s,inizio,extra):i,j=riga(s,inizio);return cambia(s,inizio,lambda r:r+extra)
V={'micelio-chiusi':occhi(M,CHI),'micelio-parla':cambia(M,BOCCA,lambda r:APERTA),
 'micelio-contento':cambia(occhi(M,MEZ),BOCCA,lambda r:sorriso(r)+GUANCE),
 'micelio-duro':occhiali(cambia(cambia(cambia(occhi(M,APE,1),"F.append(hatch([(796,540)",lambda r:r.replace('(796,540),(796,650)','(797,612),(794,690)').replace('(738,560),(736,660)','(752,622),(738,700)').replace('(406,560),(410,650)','(404,612),(412,680)').replace('(436,566),(444,650)','(428,618),(444,680)')),BOCCA,broncio),"F.append(brush([(452,650)",lambda r:SOPRAC+'\n'+r+FRONTE),0,88,0)}
for k,s in V.items():exec(compile(s.replace("open('strati/micelio.svg'",f"open('strati/{k}.svg'"),k,'exec'),{'__name__':k})
