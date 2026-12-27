"""Places the labels after decorator:labels-after-sketch. Start: the labels.json handed in."""
import json
d = json.load(open('labels.json'))
L = {l['id']: l for l in d['labels']}
V = [
 # id, type, anchor, offset, align, extra
 ('exit.ferry:north','exit',(1127,628),(0,-143),'center',{'arrow':(270,6,40)}),
 ('exit.ferry:south','exit',(1050,1548),(0,149),'center',{'arrow':(90,6,40)}),
 ('place.port-ephramad','place',(1088,690),(301,-142),'center',{}),
 ('place.port-al-zahbi','place',(1088,1485),(-282,167),'center',{}),
 ('guild.alchemists','building',(832,664),(-219,-67),'right',{'lead':[(-67,-67)]}),
 ('place.philosophers-alley','place',(736,772),(24,-94),'right',{}),
 ('auction-house','building',(663,813),(-141,-3),'right',{'lead':[]}),
 ('exit.low-gate:north','exit',(971,913),(-403,21),'right',{}),
 ('exit.low-gate:south','exit',(969,1265),(-361,-27),'right',{}),
 ('exit.zone_line:z1e0','exit',(582.1,1088),(-177.1,30),'right',{'arrow':(180,62,84)}),
 ('place.victory-gate','region',(608,1088),(-56,0),'center',{'rotate':90}),
 ('place.way-of-the-devout','region',(1400,1088),(15,-20),'center',{}),
 ('place.serpentking-square','door',(1096,1033),(0,0),'center',{'text':'Serpentking'}),
 ('place.serpentking-square.2','door',(1088,1140),(0,0),'center',{'text':'Square'}),
 ('exit.residential:zmry','exit',(723.2,1344),(-85.2,29),'right',{'arrow':(180,14,52)}),
 ('place.stoneserpent-square','place',(774,1440),(50,59),'center',{}),
 ('temple.walahra','building',(1344,953),(72,-200),'left',{'lead':[(56,-215)],'wrap':190}),
 ('chamber.passage','building',(1494,932),(161,-169),'left',{'lead':[(126,-169)],'wrap':220}),
 ('commissions-agency','building',(1508,1211),(152,47),'left',{'lead':[(92,47)]}),
 ('way.colosseum','building',(1525,1343),(203,29),'left',{'lead':[(29,29)]}),
 ('way.pit','building',(1344,1524),(422,0),'left',{'lead':[]}),
 ('teahouse.shararat','building',(1316,1512),(320,171),'left',{'lead':[(171,171)],'text':'Shararat\nTeahouse'}),
 ('place.gladiators-alley','place',(1440,1420),(14,23),'left',{}),
]
WHY = {
 'exit.low-gate:north': 'its arrow is bhaflau.arrow in decor.svg',
 'exit.low-gate:south': 'its arrow is wajaom.arrow in decor.svg',
 'place.serpentking-square': 'the first word, above the fountain',
 'place.serpentking-square.2': 'the second word, below the fountain',
}
for id_, typ, a, o, al, x in V:
    l = L.get(id_)
    if l is None:
        l = {'id': id_, 'label': {}, 'note': L['place.serpentking-square']['note']}
        i = d['labels'].index(L['place.serpentking-square'])
        d['labels'].insert(i + 1, l); L[id_] = l
    l['type'] = typ; l['anchor'] = {'map': list(a)}
    t = x.get('text', l['label'].get('text'))
    l['label'] = {'text': t, 'offset': list(o), 'align': al, 'valign': 'middle',
                  **{k: x[k] for k in ('rotate', 'wrap') if k in x}}
    l.pop('leader', None); l.pop('arrow', None)
    if 'lead' in x:
        l['leader'] = {'points': [list(p) for p in x['lead']], 'shape': 'straight', 'start': 'dot'}
    if 'arrow' in x:
        l['arrow'] = dict(zip(('angle', 'gap', 'length'), x['arrow']))
    base = l['note'].split(';')[0]
    if id_.startswith('exit.ferry') or id_.startswith('exit.low'):
        base = l['note'].split('; the name as')[0]
    l['note'] = base + '; placed by feedback labels-after-sketch' + (', ' + WHY[id_] if id_ in WHY else '')
json.dump(d, open('out/labels.json', 'w'), indent=2, ensure_ascii=False)

s = open('decor.svg').read()
N = '''<path id="bhaflau.arrow" data-layer="decorations" class="rm-s-leader" d="M971,913 L942,942 L622,942"/>
<path id="bhaflau.arrow.head" data-layer="decorations" class="rm-f-label" d="M604,942 L622,934 L622,950 Z"/>
'''
S = '''<path id="wajaom.arrow" data-layer="decorations" class="rm-s-leader" d="M969,1265 L928,1224 L658,1224"/>
<path id="wajaom.arrow.head" data-layer="decorations" class="rm-f-label" d="M640,1224 L658,1216 L658,1232 Z"/>
'''
for g, add in (('north-port', N), ('south-port', S)):
    i = s.index('<g id="%s"' % g); j = s.index('</g>', i)
    s = s[:j] + add + s[j:]
open('out/decor.svg', 'w').write(s)
