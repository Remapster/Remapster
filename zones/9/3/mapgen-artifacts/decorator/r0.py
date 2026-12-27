import re,json
p='out/decor.svg'; s=open(p).read()
s=re.sub(r'<rect id="lift-[^>]*/>\n','',s)
# the token block is the old one: take today's
css=open('style/tokens.css').read().strip()
s=re.sub(r'(<style id="rm-tokens">\n).*?(\n?</style>)',lambda m:m[1]+css+m[2],s,flags=re.S)
def flight(i,a,b):
    n=round((b-a)/5); ys=[round(a+(b-a)*k/n) for k in range(n+1)]
    return ''.join(f'<path id="stairs-{i}-{k+1}" data-layer="stairs" class="rm-s-stair" d="M757,{y} L779,{y}"/>\n' for k,y in enumerate(ys))
g='<g id="entrance-corridor" data-name="Entrance Corridor">\n'
assert g in s and 'stairs-' not in s
s=s.replace(g,g+flight('lower',1102,1198)+flight('upper',1220,1260))
open(p,'w').write(s)
p='out/labels.json'; j=json.load(open(p))
for l in j['labels']:
    if l['type']=='exit':
        l['arrow'].update(gap=40,length=62); l['label']['offset']=[0,124]
        l['note']="gamemap: printed at (791, 1474), on two lines with the grid line y=1472 between them. Moved up into row 11 so that no grid line runs through it, centred under the arrow. The arrow starts where the drawn way ends (E-05); its head stays above the grid line y=1344."
    else:
        l['label']['text']='Elevator'
        l['note']="brief: lift in the passages table; the word is the style guide's (E-10). The game map prints no name here. Beside its room, as it is wider than the room."
json.dump(j,open(p,'w'),indent=2)
