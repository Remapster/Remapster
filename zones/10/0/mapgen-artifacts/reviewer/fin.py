import json
p='out/review-delta.json'
d=json.load(open(p))
d['summary']="A plain, clean map: walls join, the stairs read as stairs, and the exit to Pso'Xja is clear. One fault: the north arm ends open though there is no exit. Three questions wait for an editor: the doorway with the veil, the shut double door, and whether people ever get north of the exit line."
d['new']=[{"role":"cartographer","cell":"H-4/d1","box":[1048,406,1062,490],"ids":["wall-tb6f68","wall-tc6c9d"],
"severity":"medium","category":"wrong","title":"The north arm ends open, though no exit is there",
"text":"The way west at the top of the north stairs is open at x 1052, from y 410 to 486, so it looks as if it went on or led out. The brief has no exit and no passage there, and the 3D view (of the whole zone too) shows an arch with nothing behind it: the ground itself ends. E-01 asks for a wall line at the end of the floor in that case (sheet: 'The ground ends, no exit: closed'). Right: one built wall line across the end of floor-1 at x 1052, joining the ends of wall-tb6f68 at 1052,410 and wall-tc6c9d at 1052,486. Nothing else there changes. Also in: H-3."}]
json.dump(d,open(p,'w'),indent=1,ensure_ascii=False)
