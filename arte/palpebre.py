# Le palpebre dei quattro della Luna: di solito ferme. espr_l.py le abbassa, le stringe, le aggrotta
APRE=[0.,0.,0.]   # quanto scende quella di sopra, quanto sale quella di sotto, quanto si aggrotta verso il naso
def palp(A,naso=1):   # A = otto punti: cinque sopra (da un angolo all'altro), tre sotto. naso = da che parte sta il naso (1 verso l'ultimo punto di sopra)
    c,g,ira=APRE
    if not(c or g or ira):return A
    S=list(A[:5]);G=[A[7],A[6],A[5]];h=max(q[1] for q in G)-min(q[1] for q in S);pesi=(.04,.30,.62) if naso>0 else (.62,.30,.04)
    for i in(1,2,3):
        (x,y),(x2,y2)=S[i],G[i-1];y=min(y+ira*h*pesi[i-1],y2-3);d=y2-y;S[i]=(x+(x2-x)*c*.5,y+d*c);G[i-1]=(x2,y2-d*g)
    return S+[G[2],G[1],G[0]]
chiuso=lambda:APRE[0]>.8
ciglio=lambda g:-g*.62 if chiuso() else g   # a occhi chiusi le ciglia di sopra vanno in giu'
