import json
r=json.load(open('scratch/rocks.json'))
open('scratch/c.svg','w').write(open('scratch/base.svg').read().replace('</svg>','\n'.join('<path id="rock-%d" d="M%s Z"/>'%(i,' L'.join('%d,%d'%tuple(p) for p in q['r'])) for i,q in enumerate(r))+'</svg>'))
