import json
ids=[f'platform-{n}-step-{i}' for n in range(1,5) for i in (1,2,3)]
json.dump([
 {"id":"F004","reply":"fixed","text":"Moved 6 px east and 5 px south, so its middle is at (1024, 1024), as on 157/4, 157/5 and 157/8. The shape is the same. For the record: the shift of (4, 3) px was already in the picture I traced; the game map itself has the line some 6 px off the hall. The match with the other maps goes before that.","changed":["tower-outline"]},
 {"id":"F005","reply":"fixed","text":"Three lines across each of the four ways up, 4 px apart, between the sides of ledge-1 to ledge-4, from the lowest step in the height map up to the platform. The foot stays plain, as the floor is level there. The 3D view shows the steps; I had wrongly taken them for slopes.","changed":ids}],
 open('out/replies.json','w'),indent=1)
h=json.load(open('out/handoff.json'))
for e in h:
    if e['id']=='tower-outline':
        e['text']="The large faint outline round the hall is the outer line of the tower as the game map draws it. The data has no shape for it, so its shape is traced from the game map, thin and pale (data-unreached), because nobody can reach it. Since F004 its middle is at (1024, 1024), as on the other maps of the zone, so it lies 6 px east and 5 px south of the line on the game map. This is meant."
        e['applies_to']={"box":[490,490,1558,1558]}
    if e['id']=='stairs-cut':
        e['text']="The treads end just before ledge-5 at y 832 in the west, which stands in place of the last one. They are 9 degrees apart, about 6 px in the middle of the flight."
json.dump(h,open('out/handoff.json','w'),indent=1)
