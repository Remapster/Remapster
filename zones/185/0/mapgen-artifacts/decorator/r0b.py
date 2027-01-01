import json
def dump(p,x): open(p,'w').write(json.dumps(x,indent=2,ensure_ascii=False)+'\n')
p='out/handoff.json'; h=json.load(open(p))
h.append({"id":"way-out-to-city","for":["reviewer"],"applies_to":{"box":[1612,540,1950,660]},"text":"Southern San d'Oria (type door, N-02) names the way out of the brief's table at (1632, 601). Its dot is at (1659, 627), about 37 px south-east of that spot: the tree covers the floor beside it, and the nearer clear floor is tight between tree and wall (N-11). The brief calls the position not exact. It is no zone line, so it has no arrow. The closed way to the Residential Area behind it stays nameless (E-11)."})
h.append({"id":"dynamis-names-gone","for":["reviewer"],"text":"The original's labels door.dynamis and door.dynamis-d are left out on purpose: they name ways from the city into Dynamis, and this map is that zone itself."})
dump(p,h)
dump('out/replies.json',[
{"id":"F003","reply":"fixed","text":"Both labels are out of labels.json with their leaders. The trees and all other names are as they were.","changed":["door.dynamis","door.dynamis-d"]},
{"id":"F004","reply":"fixed","text":"Added Southern San d'Oria, type door, on the empty paper east of the street, with a thin leader and no arrow. The dot is at (1659, 627), about 37 px from the brief's spot (1632, 601): nearer to it the dot would stand close to the tree or the wall. The leader crosses one line, the street's edge.","changed":["door.southern-sandoria"]}])
open('out/report.md','w').write("""# Decorator, 185/0, round r0

There was no feedback. The work is for two findings, F003 and F004.

## Changed

- F003: removed the names Dynamis - San d'Oria and Dynamis - San d'Oria [D] with their leaders. They name ways from the city into Dynamis and came over from the original.
- F004: added the name Southern San d'Oria, small and pale, east of the street at M-5, with a leader and no arrow.

## Checked, nothing to change

- decor.svg is unchanged. The other 9 labels are the original's, unchanged.
- Nothing of the decor lies behind the four closed ways.

## Unsure

- The spot of the way out is set by hand in the data and not exact. The dot stands about 37 px south-east of it, on the nearest floor with room round it, as a tree covers the floor beside the spot. If the editors know the true spot, the dot should move there.
- Chocobo Stables has no name, from the run before: the data has floor inside, but no door and no room. If people can go in, the name should come back.
- `svgq.py labels` still reports Victory Square (1.2 px from the wall ends) and the slanted street names, and `svgq.py leaders` the auction house. All are as in the original.
""")
