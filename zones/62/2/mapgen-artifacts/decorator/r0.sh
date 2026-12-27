q(){ ./mgpy svgq.py "$@"; }
circ(){ q add $1 "<circle id=\"$2\" data-layer=\"$3\" class=\"rm-f-paper $4\" cx=\"$5\" cy=\"$6\" r=\"$7\"/>"; }
circ lower-caves furnace landmarks rm-s-building 894 905 8
circ lower-caves furnace.inner landmarks rm-s-building 894 905 3
circ upper-caves cauldron landmarks rm-s-building 1312 1069 8
circ upper-caves cauldron.inner landmarks rm-s-building 1312 1069 4
q add upper-caves '<path id="throne-barrier" data-layer="landmarks" class="rm-s-building" d="M1360,1452 L1360,1442 L1368,1436 L1384,1436 L1392,1442 L1392,1452"/>'
circ upper-caves pillar.nw decorations rm-s-decoration 1366 1395 3
circ upper-caves pillar.ne decorations rm-s-decoration 1386 1395 3
circ upper-caves pillar.sw decorations rm-s-decoration 1366 1421 3
circ upper-caves pillar.se decorations rm-s-decoration 1386 1421 3
python3 - <<'E'
import json
p='out/labels.json';d=json.load(open(p))
cfg={'z1qi':dict(a=[852,843],ang=270,ln=26,t='Mount\nZhayolm',off=[40,-46],al='center',va='bottom',n='wrapped, as the game map prints it, and set over the end of the drawn road: one line does not fit between the tunnel and the upper cave'),
'z1qk':dict(a=[588,862],ang=180,ln=52,t='Mount Zhayolm',off=[-76,0],al='right',va='middle',n='arrow starts at the outer bend of the tunnel: where its road ends in the east there is no room between the caves'),
'z1qm':dict(a=[480,1118],ang=270,ln=52,t='Mount Zhayolm',off=[-40,-78],al='center',va='bottom',n='set over the end of the drawn road, close to where the game map prints the name')}
for l in d['labels']:
    c=cfg[l['id'].split(':')[1]]
    l['anchor']={'map':c['a']};l['arrow']={'angle':c['ang'],'gap':0,'length':c['ln']}
    l['label'].update(text=c['t'],offset=c['off'],align=c['al'],valign=c['va'])
    l['note']='gamemap: printed at (430, 1022), once for the three exits; '+c['n']+'; '+l['note']
json.dump(d,open(p,'w'),indent=2)
json.dump([
{"id":"high-tunnel-stub","for":["cartographer"],"text":"The way past the exit z1qk turns east under the rock and ends at about (666, 866), with no room for an arrow there. The game map lets the tunnel fade at about (608, 850), going south. Ending the floor of the way past at about (608, 867) would follow E-02 and let the arrow start at the road's end; until then it starts at the outer bend, (588, 862).","applies_to":{"box":[590,830,670,880]}},
{"id":"two-small-pools","for":["cartographer"],"text":"Two small lava pools at the south wall of the upper cave are not drawn as pits: (1040, 784) to (1053, 794) and (1060, 787) to (1075, 797). They lie on both sides of the way south; see the main trim.","applies_to":{"box":[1038,782,1078,799]}},
{"id":"throne-barrier-front","for":["reviewer"],"text":"The line in the southern hall is a tall barrier in front of the raised throne floor. People go up round both its ends, by slopes without steps, so there are no stairs. The game map leaves this hall out.","applies_to":{"box":[1346,1430,1406,1466]}},
{"id":"lava-stays-ochre","for":["reviewer"],"text":"decor.svg has no water: the map has only lava, which the cartographer drew as pits and compose fills (W-12, M-04).","applies_to":{"box":[700,704,1504,1450]}}
],open('out/handoff.json','w'),indent=2)
E
