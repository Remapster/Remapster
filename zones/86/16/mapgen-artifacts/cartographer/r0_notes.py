import json
h=json.load(open('out/handoff.json'))
pond="Three ponds lie across the branches, by ticket-2026-12-31 and W-12: near (936, 1043), (1069, 1064) and (1128, 1003). Each fills its way from wall to wall, and the floor is left out there. Decorator: fill each with the pond colour (rm-f-pond), from shore to shore and up to the walls; a fill may run under the lines. The shores across the way (wall-8 and wall-9, wall-10 and wall-11, wall-12 and wall-13) are light on purpose (S-04), as people walk through; draw no wall there. The 3D view and the game map show no water. The old entry that asked for plain floor here no longer holds."
out=[]
for e in h:
    if e['id']=='dips-plain-floor': e={'id':'dip-ponds','for':['decorator','reviewer'],'applies_to':{'box':[904,984,1148,1092]},'text':pond}
    if e['id']=='holes-left-out': e['text']+=" The brief's table Hollows with water has points inside two of the holes, (921, 1054) and (1141, 1017): the water runs on into them, but they stay left out, so no pond is drawn there."
    out.append(e)
out+=[{'id':'island-between-ponds','for':['decorator','reviewer'],'meant':True,'applies_to':{'box':[1060,996,1138,1080]},'text':"The floor between the ponds at (1069, 1064) and (1128, 1003) is no island: people walk through the water at both ends. svgq.py reach counts the light shores as shut."},
{'id':'third-pond-source','for':['reviewer','editor'],'applies_to':{'box':[1116,992,1144,1026]},'text':"The brief's table Hollows with water does not name the dip at (1128, 1003) itself: its entry for I-8 has its point at (1141, 1017), in the side hole that opens off the dip. The dip is drawn as a pond because the brief's table Water lists it, the walkable floor is cut out there by the flag for deep water (terrain 9), and it has the same dark bed as the other two. If the entry means only the side hole, take this pond out again: wall-12 and wall-13 go, and the floor closes."}]
json.dump(out,open('out/handoff.json','w'),indent=1)
r=open('out/report.md').read()
a,b=r.index('# Everbloom'),r.index('## Drawn')
r="""# Everbloom Hollow, 86/16, round r0 of the ticket run

## Remarks
- ticket-2026-12-31, done: the three dips are now ponds. The floor is left out of them, and a light shore line crosses the way on each side, with no wall across. The decorator still has to fill them with the pond colour.
  - (936, 1043): the brief's table Hollows with water lists it, as deep, with points at (948, 1041) and (921, 1054).
  - (1069, 1064): listed, as deep, with its point at (1068, 1063).
  - (1128, 1003): listed less clearly. The entry's point, (1141, 1017), is in the side hole that opens off this dip. I drew the pond all the same: the table Water lists the dip itself, the walkable floor is cut out there by the flag for terrain 9, and it has the same dark bed as the other two.
- Shallow water (terrain 8) alone: none of the listed hollows here is marked shallow.

Nothing else in the drawing changed, but that three walls got extra points where the shores meet them.

"""+r[b:]
def sub(x,y):
    global r
    assert x in r,x
    r=r.replace(x,y)
sub("- The traced lines across the three sandy dips. The floor goes through.","- The traced lines across the three dips. Light shore lines stand there instead.")
sub("## Differences from the game map\n","## Differences from the game map\n- It shows no water at the three dips; here they are ponds (W-12).\n")
sub("- The three rock pillars in the large lake; F006 asks the decorator for the same.","- The three rock pillars in the large lake, as F006 settled.")
sub("F003 asks","F003 asks") if "F003 asks" in r else None
sub("## Unsure\n","## Unsure\n- Whether the entry for (1141, 1017) means the dip at (1128, 1003) too, or only its side hole.\n- The shores follow the edge of the walkable floor and of the dark bed; the real water line may lie a px or two off.\n- `svgq.py reach` calls the floor between two ponds an island, as it takes the light shores as shut. People walk through there, by the remark.\n- The zone's other maps may have the same dips; I see only this one.\n")
open('out/report.md','w').write(r)
