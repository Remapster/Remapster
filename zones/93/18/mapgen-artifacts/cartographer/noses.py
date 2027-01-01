# writes the four nose ledges into out/drawing.svg: one shape, turned about (992,992)
import sys,re
short=[(978,935),(982,936),(986,938),(990,937),(992,934)]
joined=short[:-1]+[(992,933),(993,929),(996,925)]
n=joined if sys.argv[1]=='joined' else short
d=[(x-992,y-992) for x,y in n]
sides=[n,[(992-y,992+x) for x,y in d],[(992-x,992-y) for x,y in d],[(992+y,992-x) for x,y in d]]
t=open('out/drawing.svg').read()
t=re.sub(r'<path id="ledge-[5-8]".*?/>\n','',t)
s=''.join(f'<path id="ledge-{k}" class="rm-s-wall" data-layer="walls" d="M'+' L'.join(f'{x},{y}' for x,y in p)+'"/>\n' for k,p in enumerate(sides,5))
m=re.search(r'<path id="ledge-4".*?/>\n',t)
open('out/drawing.svg','w').write(t[:m.end()]+s+t[m.end():]); print(s)
