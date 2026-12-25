import json
s=open('scratch/build.py').read()
a="d(flat,True))]"; assert s.count(a)==1
s=s.replace(a,"d(flat,True)+' '+d(P(POND),True))]")
s=s.replace("# covered ways:","# the oasis pond, a hole in the floor along its traced shore, wound against the ring\nPOND='813,1186 816,1184 822,1181 823,1174 819,1162 810,1159 801,1161 790,1169 786,1178 787,1184 808,1191 802,1203 804,1210 809,1211 815,1210 819,1203 817,1194'\n# covered ways:",1)
open('scratch/build.py','w').write(s)
h=json.load(open('out/handoff.json'))
o=next(e for e in h if e['id']=='oasis'); o['for']=['decorator','reviewer']
o['text']='The Oasis of Garidav: two joined pools with palms round them. floor-1 has a hole for the water, on the traced shore (wall-t84e51 and wall-tcb8e9), closed at the neck and at the south-east. Its points: M813,1186 L816,1184 L822,1181 L823,1174 L819,1162 L810,1159 L801,1161 L790,1169 L786,1178 L787,1184 L808,1191 L802,1203 L804,1210 L809,1211 L815,1210 L819,1203 L817,1194 Z. I cannot see decor.svg: if pond.garidav has other points, put it and pond.garidav.edge on these. No wall line is drawn there: the edge is the decorator\'s (S-04).'
json.dump(h,open('out/handoff.json','w'),indent=1)
json.dump([{'id':'F001','reply':'fixed','text':'floor-1 now has a hole for both pools and the neck between them, along the traced shore (wall-t84e51, wall-tcb8e9). No wall line was added. decor.svg is not in my sandbox, so I could not compare the hole with pond.garidav itself; its points are in the handoff entry oasis. Please check on the finished map that water and hole meet.','changed':['floor-1']}],open('out/replies.json','w'),indent=1)
r=open('out/report.md').read()
r=r.replace("# Eastern Altepa Desert, 114/0, round r0\n\nThere were no remarks and no findings.\n","# Eastern Altepa Desert, 114/0, round r1\n\n## This round\n- F001: floor-1 now has a hole for the oasis pond, along the traced shore. I had missed the brief's section on water in r0. Nothing else changed.\n- Not checked: whether the hole matches the decorator's `pond.garidav`, as `decor.svg` is not in the sandbox. The points are in the handoff entry `oasis`.\n\nThere are no remarks.\n")
assert 'F001' in r
r=r.replace("the ponds, the tent and","the pond's edge, the tent and")
open('out/report.md','w').write(r)
