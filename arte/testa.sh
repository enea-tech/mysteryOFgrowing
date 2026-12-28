# L'interno della casa lunare (dentro la sua testa), dalla cartella dove si trova. Circa due minuti -> fin/casa_luna.png
mkdir -p strati fin; P="cervello fronte portello lingua orecchio banco tenditore moncone"
export OPENBLAS_NUM_THREADS=1; (echo testa.py; for n in $P catene nervi; do echo "testa_pezzi.py $n"; done) | xargs -P4 -L1 python3
node fondo.js strati/testa_base.svg 1620 2880 strati/testa_base.png & node trasp.js 1620 2880 te-catene te-nervi & node strati.js $(printf 'te-%s ' $P) te-cervello-luce & wait
python3 testa_monta.py
