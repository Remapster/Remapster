import json
p='out/review-delta.json'; d=json.load(open(p))
d['summary']="The map is clean and easy to read: every hall, corridor and doorway is there, all corners join, and each way people walk is open. The two missing corner columns of the great hall are now drawn, so all eight stand along its walls. One blemish is left, for compose: the foot of the dais ring has no shadow."
d['new']=[]
d['remarks']={"decorator:ticket-2026-12-31":"followed: both corner columns are drawn like the other six. The second part is only a perhaps: this map's data does not say whether the five round platforms are teleporters, so they keep the paper colour, and the decorator asks the editors about one look with 77/7"}
d['changes']=[
{"id":"F001","status":"fixed","why":"column-hall-7 at (923, 797) and column-hall-8 at (923, 1251) have the size and line of the other six, lie on the round shafts of the texture and the posts of the height map, and are clear of the walls"},
{"id":"F002","status":"open","why":"still so: the height map has the ring at about 6 yalms over a floor near 0, and the map has no shadow along wall-te1dda, while the edge of the great hall beside it has one. It is for compose, or for an editor to accept"}]
json.dump(d,open(p,'w'),indent=1)
r=open('out/report.md').read()
def s(a,b):
    global r
    assert a in r,a
    r=r.replace(a,b)
s("Two findings, both low.","No new finding. F001 (two corner columns) is fixed; F002 (no shadow at the dais ring, low, for compose) stays open.\n\nThe ticket: both columns are there, in G-6 and G-10. Its question about the five round platforms is open, see Unsure.")
s("The bay at the west end is a shut double door in 3D, so its line is right.","The bay at the west end is a shut double door in 3D (seen in the run before), so its line is right.")
s("the same, mirrored.","the same, mirrored. The west bay was looked at in 3D in this review: a shut double door too.")
s("- The traced bays: looked at in 3D in","- The traced bays, from the run before: looked at in 3D in")
s("## Unsure\n","""## Unsure

- Whether the five round platforms (F-7, F-9, I-6, K-8, I-10) are teleporters. Nothing in this map's data says so, and it has no water there, so paper colour is right by L-01 until an editor decides. 77/7 is not in this sandbox, so its green discs were not compared.
- The great hall has two square grates of machinery in its floor, at about (865, 854) and (865, 1193), beside the platforms. They lie level with the floor and are not drawn. Plain floor is right as far as the style guide goes; an editor may want them as marks.""")
open('out/report.md','w').write(r)
