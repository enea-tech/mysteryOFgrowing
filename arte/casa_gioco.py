# La casa lunare dentro il gioco: la stanza, i quattro che arrivano, i semi, gli oggetti piccoli e le figure delle prove. python3 casa_gioco.py cartella-orto/ (dentro ci sta scena/)
import sys
from concurrent.futures import ProcessPoolExecutor
from PIL import Image
import semi_luna,prove_luna
LZ=Image.LANCZOS
def faccia(v):
    n,e,S=v;i=Image.open(f'fin/{n}{e}.png').convert('RGBA');i.resize((900,900),LZ).save(S+n+e+'.webp',quality=82,method=6)
    if not e:i.crop(QUADRI[n]).resize((160,160),LZ).save(S+n+'-mini.webp',quality=88)
def stanza(G):Image.open('fin/casa_luna.png').convert('RGB').save(G+'casa_luna.webp',quality=86,method=6)
def esporta(G):
    S=G+'scena/'
    with ProcessPoolExecutor(4) as p:a=[p.submit(stanza,G),p.submit(semi_luna.esporta,S),p.submit(prove_luna.esporta,S)]+[p.submit(faccia,(n,e,S)) for n in QUADRI for e in('','-chiusi','-parla','-contento','-duro')];[x.result() for x in a]
QUADRI={'cosimo':(292,170,932,810),'eclissi':(270,190,890,810),'plenilunio':(280,170,920,810),'sarta':(300,180,920,800)}
if __name__=='__main__':esporta(sys.argv[1])
