import json
p='out/review-delta.json'; d=json.load(open(p))
d['summary']="The remark hollows-with-water is followed: all ten hollows are green ponds up to their wall line, with no brown and no floor inside, and the bridges between them stay floor. Ways, doors, ladder ledges and the ways to 27/1 and 27/3 are as they should be. One question goes to the editors: the sewer beds have deep water in the data too, and are drawn as dry floor."
d['remarks']={"cartographer:hollows-with-water":"followed"}
d['changes']=[]
d['new']=[{"role":"data","cell":"H-8","box":[1018,924,1030,1228],"ids":["floor-16","floor-20","floor-21","floor-22"],
"severity":"medium","category":"design","title":"For the editors: are the sewer channels water too?",
"text":"The brief's table Hollows with water lists the sewer beds with deep water about 1.1 yalms under the walkways, beside the ten hollows that are ponds now. W-12 asks that each hollow of that table is a pond; here the beds are plain floor between two thin lines. In the texture they are as dark as the ponds. Against it: the remark hollows-with-water names only the ten, the game map shows plain ground, steps lead down into the beds, and F002 settled that the floor stays whole over them, as on 27/1. So no role can decide it alone. If they are water: the cartographer takes the floor out of the beds of floor-16, floor-20, floor-21 and floor-22 and keeps the ledge lines, the decorator fills them, the editors say in which water colour, and 27/1 is drawn alike. If they are not, a remark that says so settles it. Also in: G-8, G-9, H-7, H-9, H-10, I-3, I-9, J-2, J-3, J-9, K-3, K-5, K-6, K-7, L-3, L-5, L-6, L-7, L-8, L-9, M-5, M-6, M-8."}]
json.dump(d,open(p,'w'),indent=1); print(len(d['coverage']))
r=open('out/report.md').read()
a=r.index('## Routes'); 
top="""# Review r0 of map 27/2, Phomiuna Aqueducts, regeneration ticket

All 78 cells looked at. The remark hollows-with-water is followed: pond-9, pond-20, pond-21, pond-29, pond-40, pond-41, pond-54, pond-55, pond-60 and pond-86 fill their hollows up to the wall line; no data-pit and no brown is left. The remark ledges-at-ladder-openings still holds at all six openings. One finding, for the editors: whether the sewer channels are water too.

"""
r=top+r[a:]
r=r.replace("## Unsure\n","## Unsure\n\n- **Sewer channels.** The data has deep water in them, as in the ten ponds, but no remark names them and the game map shows plain ground. Raised for the editors; 27/1 has the same channels.\n- **Two rests of the channel at I-5**, at (1151,676) and (1181,642), are in the brief's table of hollows too. They are about 6 px wide, so I took them as nooks (W-07).",1).replace("(W-07).\n\n- **Ladder","(W-07).\n- **Ladder")
r=r.replace("Pit hall","Pond hall").replace("pit hall","pond hall").replace("between the pits","between the ponds").replace("People pass the narrow channel","People pass the narrow pond")
r=r.replace("I saw a ladder at each of the six in 3D","The last review saw a ladder at each of the six in 3D; I did not look again, as nothing changed there")
open('out/report.md','w').write(r)
