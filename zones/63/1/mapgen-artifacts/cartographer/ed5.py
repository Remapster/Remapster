import re,json
s=open('scratch/draw.py').read()
for i,d in {'434':"1003,978 1007,977 1010,981 1009,986 1005,989 1002,988 1001,983",'435':"999,997 1004,996 1007,1000 1006,1006 1002,1011 999,1010 998,1003",'436':"1102,999 1108,998 1115,998 1118,1001 1116,1006 1108,1007 1103,1004",'437':"1123,1003 1127,1001 1132,1002 1137,1005 1135,1010 1128,1011 1124,1008"}.items():
    s,n=re.subn(r"('ledge-%s',\")[^\"]*"%i,lambda m:m[1]+d,s); assert n==1
open('scratch/draw.py','w').write(s)
h=json.load(open('out/handoff.json'))
for e in h:
    if e['id']=='pools-by-wall': e['text']="The four small pools at the hall wall, ledge-434 to ledge-437, sit 1 to 3 px further into the hall than in the data, so that their line and the wall do not run into one."
json.dump(h,open('out/handoff.json','w'),indent=1)
new=['ledge-t16069','ledge-434','ledge-435','ledge-436','ledge-437','ledge-t56071']
json.dump([
{"id":"F004","reply":"fixed","text":"The six small pools have a closed wall line now, with the floor cut out inside. I cut the floor out of the five larger pools too, so that all eleven are drawn alike. The four at the hall wall sit 1 to 3 px further into the hall than in the data, or their line would merge with the wall. Left for the decorator: the lava fill (F003), and taking out the thin edges pool.west, pool.hall-1 to pool.hall-4 and pool.south, which are not in my drawing. Until then the pools show bare paper. It is in the handoff lava-pools.","changed":new+['floor-1']},
{"id":"F005","reply":"fixed","text":"data-covered is \"no\" on all four strips, and the preview shows solid sides that fade out. The handoff gates says so.","changed":['floor-2','floor-3','floor-4','floor-5']}],open('out/replies.json','w'),indent=1)
r=open('out/report.md').read()
def x(a,b):
    global r
    assert r.count(a)==1,a; r=r.replace(a,b)
x("rounds r0 and r1\n","rounds r0 to r2\n\n## Round r2\n- F004, fixed: the six small pools have a closed wall line, and the floor is cut out inside all eleven pools. The decorator still has to fill them with lava and take out the old thin edges.\n- F005, fixed: the four ways past the passages have solid sides.\n")
x("The rest of this report describes that drawing, corrected where r1 changed it.","The rest of this report describes the drawing as it is now.")
x("- Five lava pools in the great hall have a ledge: the three big ones and the two round ones. By","- Eleven lava pools, each a closed line with the floor cut out inside: three big and two round ones and four small ones in the great hall, one in the west and one in the south. By")
x("the ground over them lies about 1.1 to 2.5 yalm under the floor beside them.","the ground the data has over the big and the round ones lies about 1.1 to 2.5 yalm under the floor beside them; the lava is about 3 yalm down.")
x("All four are marked as covered, because the zone's geometry has a rock gate across each. compose had dashed only two of them.","Their sides are solid, as on 63/2 and 63/3, though the zone's geometry has a rock gate across each.")
x("- Six smaller pools have no line: the ground over them is less than 1 yalm lower.","- The four small pools at the hall wall sit 1 to 3 px further into the hall than in the data, so that line and wall stay apart.")
x("The next ones are the small pools (measured down to the lava, not to the ground over it) and the sills at the gates.","Most of the next ones are the sills at the gates.")
x("- Whether people can really stand on the ground over the lava pools. If not, the five ledges should be pits.\n","- Whether people can really stand on the ground the data has over the lava. The drawing shows no floor there, as on the other maps of the zone.\n")
x("- Whether the ways past the passages should be dashed or solid.\n","")
open('out/report.md','w').write(r)
