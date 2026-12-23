import json
s=open('scratch/build.py').read();assert '(501,561)' in s
open('scratch/build.py','w').write(s.replace('(501,561)','(503,563)'))
s=open('scratch/labels.py').read()
for a,b in (("[-196,124]","[-208,124]"),("870,941","870,928"),("(310,771),al='right'","(72,771)"),
 ("d['labels']=out","[l['leader'].update(attach='bottom') for l in out if l['id']=='auction-house'];d['labels']=out")):
    assert a in s,a; s=s.replace(a,b)
open('scratch/labels.py','w').write(s)
h=[x for x in json.load(open('out/handoff.json')) if x['id'] not in('west-gate-court','firewater-label')]
h.insert(0,{"id":"firewater-label","for":["reviewer"],"text":"Firewater Circle is printed over the fountain and grid line y=960 on the game's map. No strip of the plaza holds the name with clear floor round it, so it stands on the wide floor just east, with a leader into the plaza.","applies_to":{"box":[866,908,1180,948]}})
json.dump(h,open('out/handoff.json','w'),indent=1)
json.dump([
{"id":"F043","reply":"fixed","text":"truss-n.1 now runs on to the bank line and truss-s.1 to the edge of its foot, both along their own slant.","changed":["truss-n.1","truss-s.1"]},
{"id":"F044","reply":"fixed","text":"Moved, but not to the south strip: that is only about 22 px high between fountain.ring (bottom at y 1129) and the wall at y 1152, less than the smallest type needs, and two lines beside the fountain meet the ring or a wall. The label now stands on the wide floor just east of the plaza, with clear floor round its letters and a level leader into the plaza.","changed":["place.firewater"]},
{"id":"F045","reply":"fixed","text":"Mjoll's and Brunhilde's labels are now set flush right, so their lines end at one place in any font and the leader starts past it. The West Auction House leader now starts below the text.","changed":["shop.mjoll","shop.brunhilde","auction-house"]}
],open('out/replies.json','w'),indent=1)
n=open('out/notes.md').read()
n=n.replace("- Firewater Circle has very little room (see handoff firewater-label).","- Firewater Circle stands east of the plaza with a leader, as no strip of the plaza has room for it (see handoff firewater-label).")
n+="""
## Round 2

- F043, F044, F045: answered in replies.json.
- The river's west edge follows the new bank lines and ends at the new cliff by the West Gate.
- South Gustaberg moved west, clear of the new cliff outline.
"""
open('out/notes.md','w').write(n)
