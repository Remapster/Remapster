import json,subprocess
def ids(n):
    o=subprocess.run(['./mg','extract','meshes','275/13','--name',n,'--ids'],capture_output=True,text=True).stdout
    return json.loads(o[o.index('["'):])
e2=ids('me1_enter02');e1=ids('me1_enter01');lk=ids('light_kabe');ls=ids('light_shita1');e3=ids('me1_enter03');bm=ids('me1_beam01')
ops=[
 {"op":"cut","above":3,"why":"ceilings and upper walls over the halls and corridors"},
 {'op': 'notfloor', 'box': [192, 265, 206.5, 279], 'h': [-76, -50], 'why': 'tops of door frames, wall ornaments, lamps, cornices and ceilings, 4 yalm and more over the floor of the octagon at F-9 (floor at -80)'},
 {'op': 'notfloor', 'box': [192, 297, 206.5, 311], 'h': [-76, -50], 'why': 'tops of door frames, wall ornaments, lamps, cornices and ceilings, 4 yalm and more over the floor of the octagon at F-10 (floor at -80)'},
 {'op': 'notfloor', 'box': [224, 265, 238.5, 279], 'h': [-86, -60], 'why': 'tops of door frames, wall ornaments, lamps, cornices and ceilings, 4 yalm and more over the floor of the octagon at G-9 (floor at -90)'},
 {'op': 'notfloor', 'box': [224, 297, 238.5, 311], 'h': [-86, -60], 'why': 'tops of door frames, wall ornaments, lamps, cornices and ceilings, 4 yalm and more over the floor of the octagon at G-10 (floor at -90)'},
 {'op': 'notfloor', 'box': [256, 203, 300.5, 245], 'h': [-106, -70], 'why': 'tops of door frames, wall ornaments, lamps, cornices and ceilings, 4 yalm and more over the floor of the hall at I-7 (floor at -110), with the back of its west wall'},
 {'op': 'notfloor', 'box': [256.5, 266, 302.5, 294], 'h': [-96, -70], 'why': 'tops of door frames, wall ornaments, lamps, cornices and ceilings, 4 yalm and more over the floor of the hall at I-9 (floor at -100), with the top of its dividing wall'},
 {"op":"drop","ids":e2+lk,"why":"ornaments and lamps that hang on the walls beside the doors, over the floor of the halls"},
 {"op":"drop","ids":["0:3764"],"why":"the same hanging lamp, over the red floor in the middle of the hall"},
 {"op":"drop","ids":ls,"why":"the four standing lamps in the hall at I-9; the floor goes on under them"},
 {"op":"notfloor","ids":e3,"why":"sloped plinths of 1 yalm along the walls of the hall at I-9; their ends stick out behind the walls, where nobody gets"},
 {"op":"drop","ids":e3,"why":"the same plinths: their ends look like side ways outside the hall"},
 {"op":"drop","ids":bm,"why":"cornices high on the walls of both halls; two run on behind the west wall at I-7 and look like floor"}]
json.dump({"format":"remapster-trim/2","trims":[{"name":"main","why":"every hall and corridor of the map, ceilings taken off; no walkable floor lies over another","target":[{"source":"main"}],"ops":ops}]},open('out/trim.json','w'),indent=1)
