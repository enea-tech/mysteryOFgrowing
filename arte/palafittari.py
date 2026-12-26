# i quattro della Palude: dalle facce finite ai file del gioco. python3 palafittari.py cartella/
import sys
from PIL import Image
S=sys.argv[1];LZ=Image.LANCZOS
for n,q in(('remo',(215,150,965,900)),('ottavio',(240,170,790,720)),('zanzara',(330,250,880,800)),('ilpalombaro',(330,220,870,760))):
    for e in('','-chiusi','-parla','-contento','-duro'):
        i=Image.open(f'fin/{n}{e}.png').convert('RGBA');i.resize((900,900),LZ).save(S+n+e+'.webp',quality=82,method=6)
        if not e:b=Image.new('RGBA',i.size,(51,35,60,255));b.alpha_composite(i);b.crop(q).convert('RGB').resize((160,160),LZ).save(S+n+'-mini.webp',quality=88)
