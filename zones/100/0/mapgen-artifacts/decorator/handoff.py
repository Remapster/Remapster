import json
p='out/handoff.json'; h=json.load(open(p))
for e in h:
    if e['id']=='knightwell-name-moved':
        e['id']='knightwell-leader'
        e['applies_to']={'box':[936,1350,1280,1600]}
        e['text']="Knightwell's name now stands at the place given in water-names.json, as the ground that was in the way is left out (south-ground). It has the leader of the game map, though N-08 names ponds without one: the name is some 340 px from the pond and would not be understood alone. The leader ends in the water, so svgq leaders reports no drawn floor; it crosses the cliff line once."
json.dump(h,open(p,'w'),indent=2,ensure_ascii=False)
