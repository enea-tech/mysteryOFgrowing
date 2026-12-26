# le quattro fasi prima del Fungo Palombaro: nel casco restano un occhio, una fede e un dente d'oro. la muffa rimette insieme i pezzi
import sys
for f in map(int,sys.argv[1:] or '0123'):exec(compile(open('palombaro.py').read(),'palombaro.py','exec'),{'FASE':f})
