# le quattro fasi prima della Bollicina Pigra: una damigiana sigillata, e chi ci si siede accanto
import sys
for f in map(int,sys.argv[1:] or '0123'):exec(compile(open('bollicina.py').read(),'bollicina.py','exec'),{'FASE':f})
