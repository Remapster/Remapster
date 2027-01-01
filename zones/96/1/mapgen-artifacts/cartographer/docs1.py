import json
ids=json.load(open('scratch/r1ids.json'))
p='out/handoff.json';h=json.load(open(p,encoding='utf-8'))
e=[x for x in h if x['id']=='low-drops'][0]
e['id']='field-steps'
e['applies_to']={"box":[586,540,1560,1692]}
e['text']="The 24 short open ledges in the fields (ledge-20 to ledge-43) are curved rock steps of 2.5 to 3.7 yalm with a sheer face (F005). People walk round each, so none closes a way and none needs a red arrow. Left out on purpose: the lower steps of about 2 yalm and less, a few higher ones under 12 px, and the free-standing stone walls about 1.6 yalm high (F006, W-08)."
json.dump(h,open(p,'w',encoding='utf-8'),indent=2,ensure_ascii=False)
old=["ledge-t2961a","ledge-t34cad","ledge-t4d6fa","ledge-tebc27","ledge-t57dc2"]
json.dump([
{"id":"F005","reply":"fixed","text":"All 18 steps of the finding have a ledge with open ends, ledge-20 to ledge-37, their course taken from the gaps in the height map. I looked for more of the kind in the height map and barriers.geojson and added six: ledge-38 by (943,719), 26 px, and ledge-39 by (1172,1134), 22 px, both 2.9 yalm; and four of 12 to 16 px and 2.5 to 3.7 yalm, ledge-40 by (1139,1172), ledge-41 by (1129,1161), ledge-42 by (1173,1193) and ledge-43 by (1111,1333). Steps of about 2 yalm and less are left out, and so are the few higher ones under 12 px, such as by (1164,1175): they would read as specks. floor-2 and floor-3 are as they were.","changed":ids},
{"id":"F006","reply":"fixed","text":"The five lines are taken out. The 3D view shows the stone walls with posts at ledge-t57dc2 and ledge-t2961a; for the other three I go by the finding and the texture map. The rock steps beside them have their own ledges: ledge-37 by ledge-t2961a, ledge-22 by ledge-t34cad, ledge-38 by ledge-t4d6fa, ledge-39 by ledge-tebc27 and ledge-25 by ledge-t57dc2. The handoff low-drops is replaced by field-steps.","changed":old}],open('out/replies.json','w',encoding='utf-8'),indent=2)
p='out/report.md';s=open(p,encoding='utf-8').read()
def r(a,b):
    global s
    assert s.count(a)==1,a; s=s.replace(a,b)
r("cartographer, r0 of the run of 2026-12-31","cartographer, r1 of the run of 2026-12-31")
r("- Nothing else in the drawing changed in this run.\n","""- F005: fixed. The 18 rock steps it lists have ledges with open ends (ledge-20 to ledge-37). Six more of the same kind, which it does not list, have one too (ledge-38 to ledge-43).
- F006: fixed. The five stone walls drawn as ledges are taken out.
- Nothing else in the drawing changed in this run.
""")
r("- Low drops in the fields shorter than 12 px. They read as specks.","- Rock steps in the fields of about 2 yalm and less, up to 20 px long, and a few higher ones under 12 px. They read as specks.\n- The free-standing stone walls in the fields, about 1.6 yalm high (W-08).")
r("## Unsure\n","## Unsure\n\n- Whether the four shortest ledges, ledge-40 to ledge-43 (12 to 16 px), help or read as specks. They can go without harm to the rest.")
open(p,'w',encoding='utf-8').write(s)
