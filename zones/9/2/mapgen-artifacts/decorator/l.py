import json
p='out/labels.json';d=json.load(open(p));L=d['labels'];e=L[0]
e['label'].update(text='Beaucedine Glacier',align='left',offset=[75.8,-157.8],valign='middle',wrap=320)
e['arrow'].update(gap=46,length=100)
e['note']="gamemap: printed at (1490, 706), left edge 1356, spelled Beaucedine (exits.json has Beaucidine). Two lines there lie across the grid line at y 704, so it sits in the row above, beside the arrow as printed"
L[:]=[e,{"id":"shaft.lift","type":"callout","anchor":{"map":[1031,1017]},"label":{"text":"Lift","offset":[98,-95],"align":"center","valign":"middle"},"leader":{"points":[[68,-68]],"shape":"straight","start":"none"},"note":"brief: lift @091, down to map 9/0. Not on the game's map; added because it is the only way on from here. Placed in the empty square north-east of the shaft with a leader: no room in the shaft"}]
json.dump(d,open(p,'w'),indent=2)
