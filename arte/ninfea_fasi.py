# le quattro fasi prima della Ninfea: la storia di chi e' finito in quel copertone
import sys
for f in map(int,sys.argv[1:] or '0123'):exec(compile(open('ninfea.py').read(),'ninfea.py','exec'),{'FASE':f})
