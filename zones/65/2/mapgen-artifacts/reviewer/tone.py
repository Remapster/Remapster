import json
p='out/review-delta.json'; d=json.load(open(p))
d['new'].append(dict(role='cartographer',cell='I-6/d1',box=[1140,652,1264,812],ids=['floor-1'],severity='low',category='design',title='The high north has the same tone as the low tunnels',
 text="The whole floor has one tone (#eac883 in the north, the middle and the west alike), though the north chambers lie at about -21 yalm and the main floor at -45.4, 24 yalm lower. Higher floor should be lighter (H-01), and the long climb in J-6 should go from shade to shade (H-02). `mg tone 65/2` shows the highest point at 14.6, far above any floor here (the top is -14.6). Try a lower highest point, such as -15, and keep the main floor plain. If the program's smallest range does not allow it, say so. Also in: I-5, J-5, J-6."))
d['coverage']['J-6']="chamber and tunnel follow the data and the game map; the climb has no change of tone"
json.dump(d,open(p,'w'),indent=1)
