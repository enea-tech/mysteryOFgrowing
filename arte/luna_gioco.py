# La Luna Storta dentro il gioco: paesaggio, i due ripiani, gli sguardi dell'occhio, le sei strisce da cinque fasi e i sassi che girano attorno al Fior di Marea.
# python3 luna_gioco.py cartella/ -> i webp, e stampa i numeri dell'anello
import sys,json,numpy as np
from PIL import Image,ImageDraw,ImageFilter
LZ=Image.LANCZOS;o=lambda n:Image.open(f'strati/{n}.png').convert('RGBA')
def penombra(im,t):a=np.asarray(im).astype(float);a[...,:3]*=np.array(t);return Image.fromarray(np.clip(a,0,255).astype('uint8'),im.mode)
SFO,RIP=(.88,.84,.88),(1.26,1.20,1.22)   # lo sfondo un filo in penombra, i ripiani piu' chiari: si deve capire dove poggiano i vasi
def esporta(G):
    penombra(Image.open('fin/luna.png').convert('RGB'),SFO).save(G+'orto-luna.webp',quality=80,method=6)
    for k,h in((1,208),(2,156)):penombra(Image.open(f'fin/lastra{k}.png').convert('RGBA').crop((0,218,1080,218+h)),RIP).save(G+f'orto-lastra{k}.webp',quality=82,method=6)
    # l'occhio: quattro sguardi, tagliati tondi sul bordo del bulbo (centro 236,214; il quinto, a riposo, sta gia' nello sfondo)
    m=Image.new('L',(768,768),0);ImageDraw.Draw(m).ellipse((384-338,384-338,384+338,384+338),fill=255);m=m.resize((192,192),LZ).filter(ImageFilter.GaussianBlur(.8));q=Image.new('RGBA',(768,192),(0,0,0,0))
    for i in range(4):q.paste(penombra(Image.open(f'fin/sguardo-{i+1}.png').convert('RGB'),SFO),(i*192,0),m)
    q.save(G+'orto-sguardi.webp',quality=84,method=6)
    for n in('crateria','muschio','girasasso','polverella','gesso','marea'):
        q=Image.new('RGBA',(2400,480),(0,0,0,0))
        for i in range(5):q.paste(o(n+(f'-{i}' if i<4 else '')).resize((480,480),LZ),(i*480,0))
        q.save(G+f'orto-{n}.webp',quality=80,method=6)
    q=Image.new('RGBA',(2400,480),(0,0,0,0))
    fio=o('marea-dietro')
    for n in('vaso','pianeta','davanti'):fio.alpha_composite(o('marea-'+n))
    for i in range(5):q.paste((o(f'marea-{i}-corpo') if i<4 else fio).resize((480,480),LZ),(i*480,0))   # il pianeta senza sassi, con la polvere dell'anello
    q.save(G+'orto-marea-nudo.webp',quality=80,method=6)
    # i venticinque sassi, 72 punti l'uno, cinque per riga; un'unita' del disegno vale .5472 punti
    S=[o('marea-sassi0'),o('marea-sassi1')];q=Image.new('RGBA',(360,360),(0,0,0,0))
    for i in range(25):x,y=(i%16%4)*300,(i%16//4)*300;q.paste(S[i//16].crop((x,y,x+300,y+300)).resize((72,72),LZ),(i%5*72,i//5*72))
    q.save(G+'orto-sassi.webp',quality=86,method=6)
    # i numeri dell'anello, da copiare in index.html
    O=json.load(open('strati/marea-orbita.json'));print('S',json.dumps([[round(s['g'],2),round(s['r'],3)] for s in O['sassi']],separators=(',',':')));print('finale',O['ax'],O['ay'],O['ox'],O['oy'],round(O['gi'],4))
    for f in range(4):j=json.load(open(f'strati/marea-{f}.json'));print(f,j['anello'],json.dumps([[s['i'],round(s['g'],2),round(s['k'],2)] for s in j['sassi']],separators=(',',':')))
if __name__=='__main__':esporta(sys.argv[1])
