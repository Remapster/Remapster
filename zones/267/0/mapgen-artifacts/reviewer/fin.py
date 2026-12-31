import json
p='out/review-delta.json'; d=json.load(open(p))
d['summary']="The hollow in J-8 is a pond now, as the remark asks: filled green up to its edge, with no floor inside, while the two dry chasms stay brown pits. The earlier remarks and the ledge lines at the eleven cave mouths are still in place, and nothing new is wrong. The arrow to Leafallia still starts a little beside its road; an editor placed it, so it stays."
d['remarks']={"cartographer:hollows-with-water":"followed"}
json.dump(d,open(p,'w'),indent=1,ensure_ascii=False)
s=open('out/report.md').read()
a=s.index('## The new rule W-05'); b=s.index('## For an editor')
s="""# Review r0, map 267/0 Kamihr Drifts (regeneration ticket for the pond in J-8)

The pond is drawn as the remark asks. There is no new finding: nothing sends the map back. All 35 cells were looked at.

## The pond (remark hollows-with-water)

- The hollow at (1279, 1034) has the pond colour right up to its edge wall-64, no brown and no floor inside. Its shape matches the black hollow in the texture.
- It lies from rock to rock, so the east field and the way south still do not meet there.
- wall-62 (F-8, G-8) and wall-63 (I-11, J-11) are still brown pits. The brief lists no water in them.

## Changes of earlier runs, still in place

- The eleven ledge lines (wall-72 to wall-82) under their red arrows, seen in the cell pictures at zoom 5 and in the walk at zoom 2.
- The closed snow bank (I-6, J-6) with paler sides, and the closed west arm in F-11.

"""+s[b:]
def r(o,n):
    global s
    assert s.count(o)==1,(o,s.count(o)); s=s.replace(o,n)
r("ends at the pit, with the east field on the other side. In the texture the hollow is dark from rock to rock.","ends at the pond, with the east field on the other side. The pond reads as water that closes the way.")
i=s.index("- **The hollow in J-8**"); j=s.index("## Flagged by the tools")
s=s[:i]+"- **The pond in J-8** is small, about 22 by 16 px. At zoom 1 it is a green speck between dark lines; from zoom 2 on it reads as water. Its water is known from the floor data and the remark only: the pictures I have show a dark surface with one floe, the game map a filled shape.\n\n"+s[j:]
r("not each of the 205. The tallest lie on the ice spires.","not each of the 205. The tallest lie on the ice spires. I did not measure the heights at the cave mouths again; that was done in an earlier run.")
open('out/report.md','w').write(s)
