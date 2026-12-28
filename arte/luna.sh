# Il paesaggio della Luna Storta, dalla cartella dove si trova. Poco piu' di un minuto
mkdir -p strati fin usc; P="chiodo occhio occhio1 occhio2 occhio3 occhio4 casa luce caduto mucchio lastra1 lastra2"
( (for k in 1 corde orlo; do echo "luna.py $k"; done; for n in $P; do echo "luna_pezzi.py $n"; done) | OPENBLAS_NUM_THREADS=1 xargs -P4 -L1 python3 )
node fondo.js strati/luna_base.svg 1620 1860 strati/luna_base.png & node trasp.js 1620 1860 luna_corde luna_orlo & node strati.js $(printf 'lu-%s ' $P) & wait
for k in 1 2 3 4; do python3 luna_monta.py $k & done; wait; python3 luna_monta.py
# le piante della Luna Storta, una alla volta
OPENBLAS_NUM_THREADS=1 python3 crateria.py && OPENBLAS_NUM_THREADS=1 python3 crateria_fasi.py && node strati.js crateria crateria-0 crateria-1 crateria-2 crateria-3
OPENBLAS_NUM_THREADS=1 python3 muschio.py && node strati.js muschio
OPENBLAS_NUM_THREADS=1 python3 muschio_fasi.py && node strati.js muschio-0 muschio-1 muschio-2 muschio-3
OPENBLAS_NUM_THREADS=1 python3 girasasso.py && node strati.js girasasso
OPENBLAS_NUM_THREADS=1 python3 girasasso_fasi.py && node strati.js girasasso-0 girasasso-1 girasasso-2 girasasso-3
OPENBLAS_NUM_THREADS=1 python3 polverella.py && node strati.js polverella
OPENBLAS_NUM_THREADS=1 python3 polverella_fasi.py && node strati.js polverella-0 polverella-1 polverella-2 polverella-3
OPENBLAS_NUM_THREADS=1 python3 gesso.py && node strati.js gesso
OPENBLAS_NUM_THREADS=1 python3 gesso_fasi.py && node strati.js gesso-0 gesso-1 gesso-2 gesso-3
OPENBLAS_NUM_THREADS=1 python3 marea.py && node strati.js marea marea-vaso marea-pianeta marea-dietro marea-davanti marea-sassi0 marea-sassi1
OPENBLAS_NUM_THREADS=1 python3 marea_fasi.py && node strati.js marea-0 marea-1 marea-2 marea-3 marea-0-corpo marea-1-corpo marea-2-corpo marea-3-corpo
# i personaggi della Luna
OPENBLAS_NUM_THREADS=1 python3 cosimo.py && node strati.js cosimo && cp strati/cosimo.png fin/cosimo.png
OPENBLAS_NUM_THREADS=1 python3 eclissi.py && node strati.js eclissi && cp strati/eclissi.png fin/eclissi.png
OPENBLAS_NUM_THREADS=1 python3 plenilunio.py && node strati.js plenilunio && cp strati/plenilunio.png fin/plenilunio.png
OPENBLAS_NUM_THREADS=1 python3 sarta.py && node strati.js sarta && cp strati/sarta.png fin/sarta.png
# le loro espressioni (occhi, poi volto), i semi e gli oggetti piccoli della casa
L4="cosimo eclissi plenilunio sarta"; echo $L4 | OPENBLAS_NUM_THREADS=1 MANI=1 xargs -P4 -n1 python3 espr_l.py && node strati.js $(for n in $L4; do echo $n-chiusi $n-contento $n-duro; done) && echo $L4 | OPENBLAS_NUM_THREADS=1 xargs -P4 -n1 python3 espr_l.py volto
python3 semi_luna.py nomi | OPENBLAS_NUM_THREADS=1 xargs -P4 -n1 sh -c 'python3 semi_luna.py $0 && node strati.js $0 && python3 lotto.py $0'
python3 prove_luna.py nomi | OPENBLAS_NUM_THREADS=1 xargs -P4 -n1 sh -c 'python3 prove_luna.py $0 && node strati.js $0 && python3 lotto.py $0'
# dentro il gioco
python3 luna_gioco.py "${GIOCO:-usc/}"
# la casa lunare vista da dentro
bash testa.sh
# la casa, i quattro, i semi e le figure delle prove dentro il gioco
mkdir -p "${ORTO:-usc/}scena"; python3 casa_gioco.py "${ORTO:-usc/}"
