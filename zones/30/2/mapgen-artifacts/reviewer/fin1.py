import json
p='out/review-delta.json'; d=json.load(open(p))
d['coverage'].update({"L-10":"as before, clean","M-10":"as before, small island closed, clean"})
d['summary']="Both names the ticket asks for are on the map: Monarch Linn above its island at E-8 and Misareaux Coast beside its island at M-9, lettered alike and clear of every line. Nothing else changed, and nothing is left for a role to fix."
d['new']=[]
d['changes']=[
{"id":"F009","status":"fixed","why":"Monarch Linn stands close above the island, small and pale, whole and between the grid lines at y 960 and 1088. It keeps clear of wall-37 and the jump lines, and it is plain which island it names."},
{"id":"F010","status":"fixed","why":"Misareaux Coast stands right of the island, level with the exit at (1613, 1105), 12 px from wall-28 and clear of the jump line. It is lettered as Monarch Linn is."}]
json.dump(d,open(p,'w'),indent=1)
r=open('out/report.md').read()
i=r.index('## Routes')
r="""# Review r1 for the regeneration ticket, Riverne - Site #A01 (30/2)

The 14 cells of this review looked at, and all 44 in r0. Nothing is left for a role to fix.

- **F009, fixed**: Monarch Linn stands above its island at E-8.
- **F010, fixed**: Misareaux Coast stands beside its island at M-9.
- **F005, fixed in r0**: pale lines meet in one even tone.
- **The ticket**: both names are on the map, and the new drawing by compose is in place. The map has no road and no leaves over a way, so those parts of the ticket show nothing here.
- **New findings**: none.

"""+r[i:]
for a,b in [("None of the routes below raised anything but the two names.","In r0 the routes raised only the two missing names; in r1 the two routes that end at them were walked again."),
("the start has no name, raised.","the start has its name now (F010)."),
("the end has no name, raised.","the end has its name now (F009)."),
("I asked for the small pale lettering of a teleport (N-02), without an arrow.","They have the small pale lettering of a teleport (N-02), without an arrow; the decorator found no door, gate or boat there either."),
("I did not measure them this time;","I did not measure them in this run;")]:
    assert a in r,a
    r=r.replace(a,b)
open('out/report.md','w').write(r)
