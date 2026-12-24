import json
h=json.load(open('out/handoff.json'))
for x in h:
    if x['id']=='rock-tops': x['text']="The picture shows a rim of land about 5 map units wide around the floor, not only floor. The thin brown strips southwest of (212, 300) and around (235, 375) are distant scenery (meshes back_3_m to back_5_m), no floor people reach. Take the floor from walkable.geojson, not from the brown of the picture."
    if x['id']=='road-lines': x['text']="Several wall lines on the open ground follow the pale road the game map draws. There is walkable floor on both sides and the ground is uneven: at (242, 197) to (245, 197) it goes from -35 to -25 yalms within about 10 yalms. Some lines may be real ledges, some only steep slopes: check each against the heights."
json.dump(h,open('out/handoff.json','w'),indent=1)
json.dump([],open('out/replies.json','w'))
