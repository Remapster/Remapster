import json
p='out/trim.json'
d=json.load(open(p)); t=d['trims'][1]; t.pop('tracing',None)
B=[([0,0,512,196],"north of the northern gate"),([0,204,512,283],"between the northern and the eastern gate"),([0,293,512,355],"between the eastern and the southern gate"),([0,365,512,512],"south of the southern gate"),([0,196,219,204],"west of the northern gate"),([229,196,512,204],"east of the northern gate"),([0,283,270,293],"west of the eastern gate"),([277,283,512,293],"east of the eastern gate"),([0,355,158.5,365],"west of the southern gate"),([165.5,355,512,365],"east of the southern gate")]
t['ops']=[{"op":"cut","above":3,"why":"towers and rock beside the decks"}]+[{"op":"cut","h":-60,"box":b,"why":"everything "+w+": the field trim shows it"} for b,w in B]
json.dump(d,open(p,'w'),indent=1)
