# le quattro fasi prima di diventare regina
import sys
for f in map(int,sys.argv[1:] or '0123'):exec(compile(open('regina.py').read(),'regina.py','exec'),{'FASE':f})
