import json
t=json.load(open('out/trim.json'))
c=t['trims'][0]
c['why']='the whole cave with the storehouse decks and the two rope bridges'
c['exclude']=[{"source":"main","level":0,"box":[177,259,182.5,266.5],"h":[15,18.6]},
{"source":"main","level":0,"box":[185.5,259,191,266.5],"h":[15,18.6]},
{"source":"main","level":0,"box":[206,262,210,282],"h":[-1,12.4]},
{"source":"main","level":0,"box":[214,286,234,290],"h":[-1,12.4]}]
c['ops'].append({"op":"notfloor","box":[172,204,358,324],"h":[23.5,40],"why":"tops of rock columns (35 to 36) and ledges over the tunnel mouths (30 to 33), 15 yalms over any way: nobody gets there"})
json.dump(t,open('out/trim.json','w'),indent=1)
