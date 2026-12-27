import json
h=json.load(open('out/handoff.json'))
for e in h:
    if e['id']=='ledges':
        e['text']=e['text'].replace("The gaps between them and their open ends are places where the ground can be walked up.","Between ledge-7 and ledge-8, near (1100, 1313), rock and fence stop and people can walk up (F012). The other ends are left open where the rock runs out in the pictures.")
json.dump(h,open('out/handoff.json','w'),indent=2)
json.dump([
{"id":"F012","reply":"fixed","changed":["ledge-9","ledge-10","ledge-11","ledge-12","ledge-13","ledge-14","ledge-18","ledge-19"],
"text":"All five gaps are closed along the pale rock line of the texture map. Ledges 9, 10 and 11 are now one line, ledge-9; 12, 13 and 14 are ledge-12; 18 and 19 are ledge-18. The other five ids are gone. measure.py line finds steps over 1 yalm in each gap. The outer ends and the gap between ledge-7 and ledge-8 are open as before. walkable.geojson has floor across much of this rock, so it does not settle where people can climb; I went by the rock, the steps and your 3D view."},
{"id":"F013","reply":"fixed","changed":["wall-tbe288","wall-t290f6","wall-t59286"],
"text":"The three walls have their full length from the height map: (806, 932) to (806, 950), (806, 960) to (806, 977) and (811, 986) to (829, 986). Some other field walls are 3 to 7 px short of the height map, the most wall-taae10, wall-t57462 and wall-t31c7b. I left those, as no finding names them and trees stand near some."}],
open('out/replies.json','w'),indent=2)
p='out/report.md'; r=open(p).read()
def sub(a,b):
    global r
    assert r.count(a)==1,a; r=r.replace(a,b)
sub("map 91/0: cartographer, r0","map 91/0: cartographer, r1")
sub("with two changes. There was no feedback.","with the changes below. There was no feedback.")
sub("## What is drawn","""- F012: five gaps in the ledges are closed, where the rock runs on. `ledge-9` now takes in 10 and 11, `ledge-12` takes in 13 and 14, and `ledge-18` takes in 19.
- F013: three field walls (`wall-tbe288`, `wall-t290f6`, `wall-t59286`) have their full length.

## What is drawn""")
sub("(`ledge-1` to `ledge-24`)","(`ledge-1` to `ledge-24`, without the five numbers joined to others)")
sub("## Unsure\n\n","## Unsure\n\n- Some other field walls are still 3 to 7 px shorter than in the height map, the most `wall-taae10`, `wall-t57462` and `wall-t31c7b`. No finding names them, so they are as they were.\n")
open(p,'w').write(r)
