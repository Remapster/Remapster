s=open('scratch/draw.py').read()
s=s.replace("t=open('drawing.svg').read()","t=open('drawing.svg').read(); t=t[:t.index('</defs>')+7]+'\\n</svg>\\n'")
open('scratch/draw.py','w').write(s)
