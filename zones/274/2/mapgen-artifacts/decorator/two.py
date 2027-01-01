import json
p='out/labels.json';d=json.load(open(p))
L=[l for l in d['labels'] if l['id']!='lift.elevator.east.zone']
g={l['id']:l for l in L}
e=g['lift.elevator.east']
e['label']={"text":"Elevator","align":"left","valign":"middle","offset":[18,-109]}
e.pop('leader',None)
e['note']="brief: lift-shaft handoff, the label Elevator (E-10). The game map prints no name here. First line of one block with lift.elevator.east.zone, which has the leader for both: three lines in one label do not fit between the grid line at y 960 and the walls (N-05, N-06)."
z={"id":"lift.elevator.east.zone","type":"door","anchor":{"map":[1113,1052]},
 "label":{"text":"Ra'Kaznar\nInner Court","align":"left","valign":"middle","offset":[18,-62]},
 "leader":{"attach":"bottom","points":[],"shape":"straight","start":"dot"},
 "note":"brief: table of exits, Ra'Kaznar Inner Court (276), \"Elevator to\", at (1112, 1056). N-02 and ticket-2026-12-31 ask for the zone's name beside the word. The game map prints no name here."}
L.insert(L.index(e)+1,z)
n=g['lift.elevator.north']; n['label']['offset']=[-86,-50]; n['leader']['attach']='right'
n['note']="brief: lift-shaft handoff, the label Elevator (E-10). The game map prints no name here. Beside the way to the north platform (F004); west of it, no longer east, to leave room for the east Elevator and its zone's name, and 4 px higher, off the grid line at y 960 (N-05)."
d['labels']=L
json.dump(d,open(p,'w'),indent=2,ensure_ascii=False)
