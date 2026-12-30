import sys,re
s=open('scratch/new.svg').read()
x=int(sys.argv[1]); L=int(sys.argv[2])
s=s.replace('M667,531 L667,550 L671,552',f'M{x},531 L{x},550 L671,552')
s=s.replace('M979,417 L979,401 L973,401 L973,417',f'M979,417 L979,{417-L} L973,{417-L} L973,417')
s=s.replace('M1343,947 L1360,947 L1360,941 L1343,941',f'M1343,947 L{1343+L},947 L{1343+L},941 L1343,941')
s=s.replace('M1229,1407 L1229,1423 L1235,1423 L1235,1407',f'M1229,1407 L1229,{1407+L} L1235,{1407+L} L1235,1407')
open('out/drawing.svg','w').write(s)
