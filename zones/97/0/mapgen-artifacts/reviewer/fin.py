import json
p='out/review-delta.json'
d=json.load(open(p))
d['coverage']['whole']="no way, wall, road or building of this zone is missing beside the original; the closed ways, the two caves and the three gated ways match the walkable floor; both exit arrows point the right way with their own name nearest, and the four ways to Fort Karugo-Narugo [S] have signs and one box"
d['summary']="The map is sound. The two small blemishes of the last review are put right: the loose dashes north of Drogaroga's Spine at I-8 are gone, and the ledge end at the northern ramp of G-9 is wide. All six exits can be reached, and there is nothing new to raise."
d['remarks']={"cartographer:ledge-end-g9-ramp":"followed","decorator:spine-way-ticks-out":"followed"}
d['new']=[]
d['changes']=[
{"id":"F003","status":"fixed","why":"Both dashed lines are gone and the ground north of the Spine is plain; the chain and the ramp's two lines are whole."},
{"id":"F004","status":"fixed","why":"ledge-t329c1 now ends wide and round at (888, 1102), like the same end at G-8, and the opening to ledge-20 is still clear."}]
json.dump(d,open(p,'w'),indent=1,ensure_ascii=False)
p='out/report.md'
s=open(p).read()
a=s.index('## Routes')
s="""# Review r0 of 97/0, Meriphataud Mountains [S] (regeneration ticket #922)

The map is sound, and no finding is open. Both low ones of the last review are fixed:

- **F003, I-8:** the two loose dashes north of Drogaroga's Spine are gone; the chain and the ramp are whole.
- **F004, G-9:** the ledge end at the opening of the northern ramp is wide now, as at G-8, and the opening is still clear.

The four ways to Fort Karugo-Narugo [S] now end at signs, with the name once in a box at the top right (E-12).

"""+s[a:]
s=s.replace("Walked on the picture of the whole map and four pictures at zoom 2.","Walked again on the picture of the whole map and four pictures at zoom 2.")
s=s.replace("under the Spine; F003 is there.","under the Spine.")
s=s.replace("may want a mark after all.","may want a mark after all. With the dashes of F003 gone, nothing is left there at all.")
open(p,'w').write(s)
