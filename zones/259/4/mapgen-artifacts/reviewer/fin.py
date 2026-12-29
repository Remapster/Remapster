import json,re
p='out/review-delta.json'; d=json.load(open(p))
ids=[]
for f in ('drawing.svg','decor.svg'):
    for l in open(f):
        if '1144,880' in l or '1144,912' in l: ids+=re.findall(r' id="([^"]+)"',l)
d['new'][0]['ids']=['wall-41']+[i for i in ids if i!='wall-41']
d['summary']="The map matches the data and the game map: all walkways, platforms, the hall, the nine passages, both doors and the two crossings are open and in place, and the canals are water as on the game map. One blemish: the two 8 px strips beside the way east of the stone platform are drawn as land, but are canal."
json.dump(d,open(p,'w'),indent=1)
open('out/report.md','w').write("""# Review r0 of 259/4, Rala Waterways [U]

All 52 cells were looked at. One finding, severity low.

- **Strips beside the way east of the stone platform (I-7).** The surveyor and the cartographer call them masonry. The height map (-5.0 yalm, the canal bed) and the 3D view show an open gap between way and wall. The game map draws neither: its way is as wide as the whole opening, with no green beside it. So an editor may prefer to leave it as it is.

Unsure of, and not raised:

- **Lower ways at the two east crossings.** They are drawn paler, as a part nobody can reach. On the maps they belong to, people walk them. I followed the handoffs: from this map they cannot be reached, and the game map draws them.
- **North-east crossing.** Its canal and outer walls are not in this map's data; they are copied from the south-east one. I compared them with the game map only.
- **Small dark stubs.** Where the outer wall meets the way at a passage, the full wall line runs about 3 px past the corner before the dashes begin. compose makes them, and at normal size they hardly show.
- **Height tone.** The bridges lie about 4 yalm above the walkways and have the same tone. `mg tone` takes 15 yalm for one step, so this is by the rule.

What the checks flag and is fine: the seven doors with "no line" are the open passages; the drops of 1.1 yalm in the hall are barrels and crates; the four islands are the lower ways.
""")
