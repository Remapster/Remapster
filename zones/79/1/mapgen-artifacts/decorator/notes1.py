import json
def dump(o,p): open(p,'w').write(json.dumps(o,indent=2,ensure_ascii=False)+'\n')
dump([{"id":"F008","reply":"fixed","text":"\"Aht Urhgan Whitegate\" stands on the sea at 1712,1200 to 1944,1216 in the type door, without an exit arrow. It was not left out on purpose. Its leader runs between the names Azouph Isle Staging Point and Leujaoam Sanctum, which keep their places, and keeps over 12 px from both their leaders. The dot is at 1411,1170, not at the 1407,1158 of the brief, which is not exact and lies under the tent: the texture shows four small posts round 1411,1171, where the data has door _274, a flat square of 4 by 4 yalm. I take that for the portal. The tent moved 2 px west and 1 px north, so that both dots in the camp are clear of it.","changed":["region.aht-urhgan-whitegate","camp-tent"]}],'out/replies.json')
p='out/handoff.json'; h=json.load(open(p))
h=[e for e in h if e['id'] not in('whitegate-portal','cleft-ponds-filled')]
for e in h:
    if e['id']=='camp-names': e['text']=e['text'].replace(', and a dot close to the tent','')
    if e['id']=='camp-and-tree': e['text']=e['text'].replace('about 12 px south of them','about 11 px south of them')
h+=[{"id":"whitegate-portal","for":["reviewer"],"applies_to":{"box":[1404,1160,1950,1220]},"text":"Meant: Aht Urhgan Whitegate, the zone the runic portal of the camp leads to (N-02, F008), stands on the sea with a leader of about 300 px. Nearer places are taken by the camp's two other names, their leaders and the bushes. The dot is at door _274 and the four posts round it in the texture, not at the inexact point of the brief."},
{"id":"cleft-ponds-filled","for":["reviewer","cartographer"],"applies_to":{"box":[744,1218,764,1249]},"text":"The two cleft ponds of wall-81 and wall-82 are filled with pond water up to their wall lines. They have no thin edge, as the wall line is their edge."}]
dump(h,p)
p='out/report.md'; old=open(p).read()
old=old.replace('# Decorator, 79/1, regeneration round r0 of 2027-01-01','## Round r0 of 2027-01-01',1)
new='''# Decorator, 79/1, regeneration round r1 of 2027-01-01

- F008: Aht Urhgan Whitegate, where the runic portal of the camp leads, now has its name on the sea east of the camp, small and pale, with a leader and no arrow. The names and leaders of staging-point-name and leujaoam-sanctum-name are unchanged.
- The tent of the camp moved 2 px west and 1 px north. Both dots in the camp are now clear of it, so the first doubt of round r0 is settled.
- The two small ponds that the cartographer drew at the cleft, near 752,1224 and 755,1242, are filled with pond water.
- Nothing else changed. All five remarks still hold.

Unsure:
- The dot stands at 1411,1170, where the texture shows four small posts round door _274. I take that for the portal; the brief's point, 1407,1158, is marked as not exact.
- The leader is about 300 px long and passes between the two other names of the camp. There was no nearer free place.

'''
open(p,'w').write(new+old)
