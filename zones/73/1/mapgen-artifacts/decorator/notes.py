import json,re
s=open('out/decor.svg').read()
st=re.findall(r'id="(stair-[^"]+)"',s); te=re.findall(r'id="(teleporter-[^"]+)"',s)
print(len(st),te)
json.dump([
{"id":"F001","reply":"fixed","text":"Each of the four platforms is now a square of 20 by 20 px round a ring of r=6, both rm-s-decoration with no fill, at the four places named.","changed":te},
{"id":"F002","reply":"fixed","text":"All lines of the 14 flights are now 12 px long, centred in the corridor. Their number and spacing are as before.","changed":st}],open('out/replies.json','w'),indent=1)
h=json.load(open('out/handoff.json'))
h=[e for e in h if e['id']!='stairs-full-width']
for e in h:
    if e['id']=='teleporter-rings':
        e['id']='teleporter-platforms'
        e['text']="The four teleporter platforms, a square round a ring, are not on the game map. They are in the texture, and have the form that F001 gives as common to the zone's maps. They have no fill, as people walk on them."
json.dump(h,open('out/handoff.json','w'),indent=1)
