import sys
b = open('src/data_loader.py','rb').read()
sys.stdout.write(repr(b[:2000]))
