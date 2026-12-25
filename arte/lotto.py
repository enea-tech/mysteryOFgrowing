import sys
from PIL import Image
from finitura import finitura
n=sys.argv[1];k={}
if n.startswith(('garage_base','muro_base')):k=dict(onda=3.2,vol=.5,ao=.55,linea=.7,seme=11)
elif n.startswith(('pianta','fiore')):k=dict(onda=2.5,vol=.6,ao=.42,giri=60,linea=.75)
elif n.startswith('brodo') or n in('seme','spora','goccia','vaso','foglia-secca'):k=dict(onda=6,vol=.8,ao=.4,giri=200)
if n.startswith('fungo'):k=dict(onda=3,vol=.6,ao=.5,giri=26,linea=.7,morbido=.13)
if n.startswith('elettrico'):k=dict(onda=3,vol=.6,ao=.5,giri=26,linea=.7,morbido=.13)
if n.startswith(('golosa','regina')):k=dict(onda=3,vol=.6,ao=.5,giri=30,linea=.7,morbido=.13)
if n.startswith(('micelio','sgrinfio','mano','zerbino','tarantola','cu-')):k=dict(onda=1.2 if n.startswith(('tarantola','cu-')) else 3,vol=.5,ao=.5,giri=30,linea=.7,morbido=.13)
if n=='mensola':k=dict(onda=3,vol=.55,ao=.5,linea=.75)
if n.startswith('bulbo'):k=dict(onda=3,vol=.62,ao=.5,giri=26,linea=.7,morbido=.12)
if n.startswith('muffetta'):k=dict(onda=2.5,vol=.66,ao=.5,giri=40,linea=.7,morbido=.3)
finitura(Image.open(f'strati/{n}.png'),**k).save(f'fin/{n}.png')
