#!/bin/bash
# Rigenera tutte le immagini del gioco dai sorgenti: disegno (python) -> svg -> png -> finitura pittorica -> webp.
# Serve python3 con numpy e pillow, node con playwright. Lavora in una cartella temporanea.
set -e
Q=$(cd "$(dirname "$0")" && pwd); T=$(mktemp -d); export NODE_PATH=${NODE_PATH:-$(npm root -g)}
export USCITA=${USCITA:-$Q/scena/img/} INTERI=${INTERI:-$Q/../assets/orto/} GIOCO=${GIOCO:-$Q/../assets/orto/scena/}
cp "$Q"/*.py "$Q"/*.js "$T"; cd "$T"; mkdir strati fin; cp zorbo.py z_src.py; cp zorbo.py zorbo_src.py; cp pianta.py p_src.py
python3 espr_k.py & python3 tarantola.py & python3 espr_t.py & python3 cucito.py & python3 lumacosmo.py & python3 posta.py & python3 resina.py & python3 vetri.py & python3 cassa.py & python3 valvola.py & python3 pentolino.py & python3 semi.py & python3 cristallo.py & python3 muffetta.py & python3 muffetta_fasi.py & python3 bulbo.py & python3 bulbo_fasi.py & python3 fungo.py & python3 fungo_fasi.py & python3 elettrico.py & python3 elettrico_fasi.py & python3 golosa.py & python3 golosa_fasi.py & python3 regina.py & python3 regina_fasi.py & python3 ninfea.py & python3 ninfea_fasi.py & python3 canna.py & python3 alga.py & python3 canna_fasi.py & python3 alga_fasi.py & python3 bollicina.py & python3 palombaro.py & python3 palombaro_fasi.py & python3 loto.py & python3 loto_fasi.py & python3 bollicina_fasi.py & python3 palude.py 1 & python3 palafitta.py 1 & python3 molo.py 1 & python3 molo.py 2 & python3 strati.py & python3 espr.py & python3 brodo.py & python3 micelio.py & python3 espr_m.py & python3 disco.py & python3 sgrinfio.py & python3 espr_s.py & python3 mano_s.py & python3 zerbino.py & python3 orto.py 1 & python3 garage_fin.py 1 & python3 garage_fin.py 1 n & wait
for n in pianta-dente pianta-dente-1 pianta-dente-2 pianta-dente-3 pianta-dente-4 seme-dente fiore-dente dente-oro; do echo $n; done | MANI=1 OPENBLAS_NUM_THREADS=1 xargs -P4 -n1 python3 dente.py
for n in remo ottavio zanzara ilpalombaro; do echo $n; done | OPENBLAS_NUM_THREADS=1 xargs -P4 -n1 python3 espr_p.py
(echo capelvenere.py; for n in 1 2 3 4; do echo capelvenere_fasi.py $n; done; for n in seme-capel fiore-capel doppie-punte; do echo capelvenere_cose.py $n; done; echo orecchio.py; echo orecchio.py raccolto; echo orecchio_cose.py; for n in 1 2 3 4; do echo orecchio_fasi.py $n; done) | OPENBLAS_NUM_THREADS=1 xargs -P4 -L1 python3
node fondo.js palude_base.svg 1620 1860 strati/palude_base.png & node fondo.js palafitta_base.svg 1620 2880 strati/palafitta_base.png & node trasp.js 1800 870 molo1 onde1 molo2 onde2 & node fondo.js garage_base.svg 1080 1920 strati/garage_base.png & node fondo.js garage_base_n.svg 1080 1920 strati/garage_base_n.png & node fondo.js muro_base.svg 1080 1240 strati/muro_base.png &
ls strati/*.svg | grep -v '/molo\|/onde' | xargs -n1 basename -s .svg | xargs -P3 -n8 node strati.js; wait
for f in strati/*.svg; do [ -s "${f%.svg}.png" ] || { echo "manca ${f%.svg}.png"; exit 1; }; done
ls strati/*.png | grep -v '/onde' | xargs -n1 basename -s .png | OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 xargs -P4 -I{} python3 lotto.py {}
(python3 garage_fin.py 2 && node fondo.js garage_f.svg 1080 1920 fin/garage.png) & (python3 garage_fin.py 2 n && node fondo.js garage_fn.svg 1080 1920 fin/garage_neon.png) & (python3 orto.py 2 && node fondo.js muro_f.svg 1080 1240 fin/muro.png) & wait
[ -s fin/garage.png ] && [ -s fin/garage_neon.png ] && [ -s fin/muro.png ]
(python3 palude.py 2 & python3 palafitta.py 2 & python3 molo.py 1 fin & python3 molo.py 2 fin & wait); python3 insieme.py; [ -s fin/palude-molo.png ] && [ -s fin/palafitta.png ] && [ -s fin/ninfea.png ] && [ -s fin/canna.png ] && [ -s fin/canna-3.png ] && [ -s fin/alga.png ] && [ -s fin/alga-3.png ] && [ -s fin/bollicina.png ] && [ -s fin/palombaro.png ] && [ -s fin/palombaro-3.png ] && [ -s fin/loto.png ] && [ -s fin/loto-3.png ] && [ -s fin/bollicina-3.png ]   # il secondo mondo: luci del paesaggio, i due moli, poi tutto insieme
for n in remo ottavio zanzara ilpalombaro; do echo $n; done | OPENBLAS_NUM_THREADS=1 xargs -P2 -n1 python3 espr_p.py volto
python3 monta.py; PIANTE="$USCITA/" python3 ambrata.py; node strati.js ambra-comune ambra-dente ambra-capel ambra-orecchio; python3 ambrata.py salva; mkdir -p "$GIOCO"; cp "$USCITA"/*.webp "$GIOCO"; python3 palafittari.py "$GIOCO/"
# i premi dei quattro della Palude: pizzo, lucciola, la barca nella nebbia, il fondale
P="pizzo lucciola lucciola2 barca fondo-d fondo-a mani pesce"; echo $P | OPENBLAS_NUM_THREADS=1 xargs -P4 -n1 python3 premi.py; node strati.js $(printf 'pr-%s ' $P); python3 premi.py esporta "$GIOCO/"
# il bancone della palafitta: i sei semi, la goccia, la sanguisuga, il ceppo e il fango su cui stanno le piante
P=$(python3 semi_palude.py nomi); echo $P | OPENBLAS_NUM_THREADS=1 xargs -P4 -n1 python3 semi_palude.py; node strati.js $P; echo $P | OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 xargs -P4 -n1 python3 lotto.py; python3 semi_palude.py esporta "$GIOCO/"
# il terzo mondo, la Luna Storta: cielo e suolo, i pezzi, poi luci e ripiani (fin/luna.png, fin/lastra1.png, fin/lastra2.png)
bash "$Q"/luna.sh; rm -rf "$T"
