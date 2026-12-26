# le quattro fasi prima della Canna: chi ha aperto il bidone, e che fine ha fatto
import sys
for f in map(int,sys.argv[1:] or '0123'):exec(compile(open('canna.py').read(),'canna.py','exec'),{'FASE':f})
