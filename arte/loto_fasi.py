# le quattro fasi prima del Loto Stralunato: la luna cresce, la barca si riempie, la mano sale lungo il bordo
import sys
for f in map(int,sys.argv[1:] or '0123'):exec(compile(open('loto.py').read(),'loto.py','exec'),{'FASE':f})
