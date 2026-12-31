import json
p='out/review-delta.json';d=json.load(open(p))
d['summary']="The map is right and easy to read: 28 areas, all 32 doorways open, and the closed walls and shut doors agree with the 3D views. The four stairs and the four platforms are drawn as in the data. One blemish is left, for compose: the free ends of the partitions are cut off square."
d['new']=[{"role":"compose","cell":"G-4/c2","box":[904,470,984,584],
"ids":["wall-"+x for x in "td9095 t09a16 tf5fab t2222d tdc407 t045d1 ta21fa tae635 tdd2a9 td5f4b tf5dd3 t7fc8c te7983 t21397 tf9012 t8288e".split()],
"severity":"low","category":"design","title":"The free ends of the partitions are cut off square",
"text":"The 24 free ends of the partitions keep the full 3 px to a square end, for instance at 908,508, 980,508 and 944,544. In map.svg each is one plain stroke of even width. W-10 asks that a wall line ending in the open is never cut off square; a short built wall narrows to half its width over its last quarter. The lines in drawing.svg are plain, as W-10 wants them, and their places are right, so only the taper of compose is missing. Also in: H-4, H-7, I-7, E-8, F-8, J-8, K-8, H-9, I-9, G-12, H-12."}]
json.dump(d,open(p,'w'),indent=1)
