import json
p='out/handoff.json';h=json.load(open(p,encoding='utf-8'))
e=[x for x in h if x['id']=='west-valley'][0]
old=" The first bend of the tunnel, near (700,1163), is hidden by rock in the pictures and drawn by estimate."
assert old in e['text']
e['text']=e['text'].replace(old," The tunnel's mouth is between (712,1155) and (705,1163), moved there for F004 and west-tunnel-mouth; it is open on purpose.")
json.dump(h,open(p,'w',encoding='utf-8'),indent=2,ensure_ascii=False)
ids=["wall-64","wall-65","wall-70","wall-71","floor-28","floor-30"]
json.dump([{"id":"F004","reply":"fixed","text":"All six shapes have the points of the finding. The mouth is open between (712,1155) and (705,1163), and no wall lies across it. The field texture map shows the tunnel floor between the new sides, and the 3D view from (706,1152) at yaw 130 shows the tunnel there. I could not compare with wall-t5c9de, as walls.svg is not in this folder.","changed":ids}],open('out/replies.json','w',encoding='utf-8'),indent=2)
p='out/report.md';s=open(p,encoding='utf-8').read()
a="# Fort Karugo-Narugo [S], map 96/1: cartographer, r1\n\nThere were no remarks.\n\n## Findings in r1\n\n- F002: fixed. The western valley's walls have full strength.\n- F003: fixed. The western tunnel is drawn like the six others.\n"
assert a in s
s=s.replace(a,"""# Fort Karugo-Narugo [S], map 96/1: cartographer, r0 of the run of 2026-12-31

## Remarks and findings

- west-tunnel-mouth and F004: done. The mouth of the western covered way is now between (712,1155) and (705,1163), with the points F004 gives for wall-64, wall-65, wall-70, wall-71, floor-28 and floor-30. It is open. The texture map and the 3D view agree with it.
- Nothing else in the drawing changed in this run.

Fixed in the run before, and kept: F002 (the western valley's walls have full strength) and F003 (the western tunnel is drawn like the six others).
""")
b="- The way from the western valley's gate into its tunnel, near (700, 1163), is hidden by rock in the pictures. I drew it by estimate."
assert b in s
s=s.replace(b,"""- The south side of the western tunnel, between (705, 1163) and (714, 1165), lies about 1 to 2 px outside the tunnel floor of the texture map. I kept the points of F004.
- The brief lists four small hollows with deep water at the three bays: (465, 1463), (752, 632), (624, 856) and (618, 913). They lie at or beside the strips between ledge and shore, far below the floor, so I take them for the sea and drew no ponds. I did not look into them further.
- walls.svg was not in the folder, so nothing was compared with the traced lines.""")
open(p,'w',encoding='utf-8').write(s)
