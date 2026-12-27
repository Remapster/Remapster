import json
p='out/labels.json'; d=json.load(open(p)); l=d['labels'][0]
l['anchor']={'map':[482,767]}
l['arrow']={'angle':50,'gap':6,'length':52}
l['label'].update(align='center',offset=[22,97]); l['label'].pop('wrap',None)
l['note']="exits: Western Altepa Desert, the text of exits.json. The arrow starts at the end of the drawn way, and points south-east, where the tunnel runs on. The name stands on the free paper south of it: to the east lies the E-5 chamber."
json.dump(d,open(p,'w'),indent=2)
json.dump([
 {"id":"no-decor-meant","for":["reviewer"],"meant":True,"applies_to":{"box":[360,484,1256,1208]},
  "text":"decor.svg is empty on purpose. The game map draws no water, landmark or name here, only the hall and its six chambers. The boulders, sacks, jars and cocoons in the texture are furnishings the game map leaves out, and the floorplan leaves the boulders out too. The rows of lines at the west walls of the G-9 and H-9 chambers are sacks, not stairs. The pit in the G-7 chamber is a trap floor and stays plain floor (R-07), with no label and no arrow."},
 {"id":"exit-arrow-turned","for":["reviewer"],"applies_to":{"box":[424,744,740,900]},
  "text":"The anchor of the exit label z5sc is moved from the zone line at (426, 772) to the end of the drawn way at (482, 767), so that its arrow can start there. It points south-east because the tunnel runs on that way in the data, to (531, 831)."}
],open('out/handoff.json','w'),indent=2)
