import json
d=json.load(open('labels.json')) if json.load(open('labels.json')).get('labels') else json.load(open('out/labels.json'))
L={l['id']:l for l in json.load(open('out/labels.json'))['labels']}
a=L['exit.zone_line:z0x0']; a['anchor']={'map':[1024,1240]}
a['arrow']={'angle':270.0,'gap':4,'length':40}
a['label'].update(offset=[0,-65],wrap=270,text="Grand Palace\nof Hu'Xzoi")
a['note']="exits.json: rid:z0x0>z0y1; the causeway is drawn on to the Celestial Capital as on the game map, so the arrow starts where it ends and the name stands inside the disc, clear of the ring"
b=L['exit.zone_line:z0x2']; b['anchor']={'map':[1024,446]}
b['arrow']={'angle':270.0,'gap':10,'length':84}; b['label']['offset']=[0,-134]
b['note']="exits.json: rid:z0x2>z111; the arrow starts where the drawn way ends"
c={'id':'place.celestial-capital','type':'place','anchor':{'map':[1024,1018]},'label':{'text':'The\nCelestial\nCapital','offset':[0,0],'align':'center','valign':'middle'},'note':"gamemap: printed at (1024, 1080), in three lines; moved up inside the disc so that the exit's name fits under it"}
json.dump({'units':'px','labels':[a,b,c]},open('out/labels.json','w'),indent=1)
