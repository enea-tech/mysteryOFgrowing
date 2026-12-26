import sys
from PIL import Image
from finitura import finitura
n=sys.argv[1];k={}
if n.startswith(('garage_base','muro_base')):k=dict(onda=3.2,vol=.5,ao=.55,linea=.7,seme=11)
elif n.startswith(('pianta','fiore')):k=dict(onda=2.5,vol=.6,ao=.42,giri=60,linea=.75)
elif n.startswith('brodo') or n in('seme','spora','goccia','vaso','foglia-secca'):k=dict(onda=6,vol=.8,ao=.4,giri=200)
if n.startswith('fungo'):k=dict(onda=3,vol=.6,ao=.5,giri=26,linea=.7,morbido=.13)
if n.startswith('elettrico'):k=dict(onda=3,vol=.6,ao=.5,giri=26,linea=.7,morbido=.13)
if n.startswith(('golosa','regina','ninfea')):k=dict(onda=3,vol=.6,ao=.5,giri=30,linea=.7,morbido=.13)
if n.startswith(('micelio','sgrinfio','mano','zerbino','tarantola','cu-')):k=dict(onda=1.2 if n.startswith(('tarantola','cu-')) else 3,vol=.5,ao=.5,giri=30,linea=.7,morbido=.13)
if n.startswith('lumacosmo'):k=dict(onda=1.2,vol=.38,ao=.42,giri=30,linea=.7,morbido=.13)
if n.startswith('resina'):k=dict(onda=0,vol=.34,ao=.42,giri=24,linea=.8,morbido=.10)
if n.startswith('po-'):k=dict(onda=1.2,vol=.3,ao=.35,giri=20,linea=.7,morbido=.13)
if n.startswith('re-'):k=dict(onda=0,vol=.3,ao=.35,giri=20,linea=.8,morbido=.10)
if n.startswith(('palude_base','molo')):k=dict(onda=2.4,vol=.5,ao=.5,giri=26,linea=.62,morbido=.12,seme=7)
if n=='mensola':k=dict(onda=3,vol=.55,ao=.5,linea=.75)
if n.startswith('bulbo'):k=dict(onda=3,vol=.62,ao=.5,giri=26,linea=.7,morbido=.12)
if n.startswith('muffetta'):k=dict(onda=2.5,vol=.66,ao=.5,giri=40,linea=.7,morbido=.3)
r=Image.open(f'strati/{n}.png').convert('RGBA') if n in('po-scia','po-lunga','po-traccia','po-ok','po-no') or n.startswith('re-') and n not in('re-mestolo','re-registro','re-laurea') else finitura(Image.open(f'strati/{n}.png'),**k)   # cielo, inchiostro e vetro restano come sono
if n.startswith('resina'):   # la luce e' gia' una sola: la finitura entra a meta', cosi' ciocche, filo ritorto e insetto restano nitidi
    import numpy as np;o=np.asarray(Image.open(f'strati/{n}.png').convert('RGBA'),np.float32);q=np.asarray(r,np.float32).copy();q[...,:3]=q[...,:3]*.36+o[...,:3]*.64;r=Image.fromarray(q.round().astype('uint8'),'RGBA')
if n.startswith('lumacosmo'):
    import numpy as np;from finitura import sfoca,lum,S;from lumacosmo import maschera   # gia' scolpito: la finitura unisce, poi torna la grana fine; il cielo resta intatto
    o=np.asarray(Image.open(f'strati/{n}.png').convert('RGBA'),np.float32)/255;q=np.asarray(r,np.float32)/255;L=lum(o[...,:3]);d=np.clip(L-sfoca(L,4),-.10,.10)*(1-S(.02,.25,sfoca((L<.16)*1.,2)))*(o[...,3]>.99);q[...,:3]=np.clip(q[...,:3]*(1+.85*d[...,None]/np.maximum(lum(q[...,:3]),.25)[...,None]),0,1);r=Image.fromarray((q*255).round().astype('uint8'),'RGBA')
    r=Image.composite(Image.open(f'strati/{n}.png').convert('RGBA'),r,Image.fromarray((maschera()*255).astype('uint8')))
r.save(f'fin/{n}.png')
