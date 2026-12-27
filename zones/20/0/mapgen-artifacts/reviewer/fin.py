import json
p='out/review-delta.json'; d=json.load(open(p))
d['summary']="The five islands, their ways, the three gates and the exit to the Spire of Mea are right, and every outline follows the floor in the data. The tower stands where the game map has it and its name is clear. What is left are blemishes: two narrow slits in the floor are not drawn, two tree crowns lie on walls, the grass patches have angular outlines, and three wall ends in the ruin are cut off square."
d['remarks']={}; d['changes']=[]
d['new']=[
 {"role":"cartographer","cell":"K-5/a4","box":[1350,684,1360,692],"ids":["wall-tba28e"],"severity":"low","category":"missing",
  "title":"A narrow slit in the floor beside the small pit is not drawn",
  "text":"Just south-west of the pit wall-tba28e the floor has a second gap, about 10 by 7 px (some 21 square yalms) in the walkable floor. The texture shows open air through it and the height map has nothing below. The map has plain floor there. By W-08 and W-12 an open gap is drawn, however small: add one closed natural wall line round it with data-pit=\"1\" and take its floor out. wall-tba28e itself is right and stays as it is. Also in: J-9, the same slit at 1222,1132 to 1232,1140, south-west of the pit wall-tecaa6."},
 {"role":"decorator","cell":"I-9/c2","box":[1158,1115,1182,1132],"ids":["tree-23","tree-36"],"severity":"low","category":"readability",
  "title":"Crowns of tree-23 and tree-36 lie on the wall",
  "text":"The top of tree-23 covers about 20 px of the island's outline wall-tfe259 and stands out over the open air. Right is the whole crown inside the line: move tree-23 some 15 px down, or a little down and to the right, still on or beside grass-6. The right-hand crown of tree-36 lies on the same outline at about 1307,1367: move it some 8 px to the left. Also in: J-11."},
 {"role":"decorator","cell":"F-12/a1","box":[708,1463,764,1547],"ids":["grass-1","grass-2","grass-3","grass-4","grass-5","grass-6","grass-7","grass-8"],"severity":"low","category":"design",
  "title":"Grass patches have angular outlines",
  "text":"The green patches are straight-sided shapes with sharp corners, plainest at grass-2 and at the points of grass-1 and grass-5, beside outlines that are all rounded. In the texture they are soft, rounded mounds. By M-02 the map looks drawn by hand: keep each patch, its place and its size, and draw its outline with curves. Also in: F-10, G-11, K-9, K-10, I-9, F-4, E-5."},
 {"role":"compose","cell":"E-7/b2","box":[604,875,708,930],"ids":["wall-7","wall-8","wall-12"],"severity":"low","category":"design",
  "title":"Three free wall ends in the ruin are cut off square",
  "text":"The north end of wall-8 at 618,877, the west end of wall-7 at 606,928 and the north end of wall-12 at 705,893 stand free on the floor and are cut off square, while the like ends of wall-9, wall-11 and wall-14 taper to a point. By W-10 a line that ends in the open tapers; only the two ends at the doorway 618,918 keep their width. The lines in drawing.svg are plain and right, so the taper is compose's. Also in: F-7."}]
json.dump(d,open(p,'w'),indent=1,ensure_ascii=False)
