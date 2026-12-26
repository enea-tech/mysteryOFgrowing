# le quattro fasi prima dell'Alga Canterina: una vasca libera, e chi la occupa
import sys
for f in map(int,sys.argv[1:] or '0123'):exec(compile(open('alga.py').read(),'alga.py','exec'),{'FASE':f})
