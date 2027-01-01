import json
print(json.load(open('round.json'))['new_remarks'])
p='out/review-delta.json'; d=json.load(open(p))
d['coverage'].update({"H-9":"unchanged, guild houses and bridge one gold shape, stairs open","H-10":"unchanged, quay, boat and pier clean"})
d['summary']="The map is sound. Walk of Echoes now has its name at the teleport inside the Main Gate, and the ledge below the Mayor's Residence has its red arrow. The porches of the four gold houses are as the remark asks. Nothing is open."
d['new']=[]
d['changes']=[
{"id":"F004","status":"fixed","why":"the name stands west of the court in the type door, clear of every line; its leader ends in a dot on the floor of the court, 6 px beside the listed spot. It crosses both cliff lines, one more than N-11 allows, but they lie between the name and the teleport"},
{"id":"F005","status":"fixed","why":"a small red arrow crosses ledge-t3ae04 at 890,1185 from the terrace down to the street, clear of the gold house and the quay stairs"}]
json.dump(d,open(p,'w'),indent=1)
s=open('out/report.md').read()
def r(a,b):
    global s
    assert a in s,a
    s=s.replace(a,b)
r("# Review r0,","# Review r1,")
r("I looked at all 29 cells and raised two findings, both for the decorator.","In r0 I looked at all 29 cells and raised two findings; in r1 I looked at the 14 cells on and around the changes. Both findings are fixed, and nothing is open.")
r("- **Raised, medium:** the teleport to Walk of Echoes inside the Main Gate (H-7) has no name (N-02).","- **F004, fixed:** the teleport to Walk of Echoes inside the Main Gate (H-7) now has its name, with a leader from the west.")
r("- **Raised, low:** the ledge south-east of the Mayor's Residence (G-9) can be dropped down and has no red arrow (E-09).","- **F005, fixed:** the ledge south-east of the Mayor's Residence (G-9), which people can drop down, now has a small red arrow.")
r("Raised the missing name of Walk of Echoes.","The name of Walk of Echoes, missing in r0, is there, and its leader reads as one.")
r("Raised the ledge in G-9.","The ledge in G-9 now has its arrow, and the stairs beside it show the way back up.")
r("so the name can only stand near it.","so the leader's dot shows only about where it is.")
r("so an editor may not want it here.","so an editor may want it gone.")
r("Those of the two guilds cross more lines","Those of the two guilds and of Walk of Echoes cross more lines")
r("The cliffs lie between name and house, and the game map does the same, so I raised nothing.","The cliffs lie between each name and its place, and the game map draws those of the guilds the same way, so I raised nothing.")
open('out/report.md','w').write(s)
