import re,json
p='out/decor.svg';s=open(p).read()
d="M598,800 C598,797 602,793 605,793 C607,793 608,795 610,795 L613,790 L616,791 L614,797 L616,798 L616,802 L614,803 L616,809 L613,810 L610,805 C608,805 607,807 605,807 C602,807 598,803 598,800 Z"
s,n=re.subn(r'(<path[^>]*id="machine"[^>]*? d=")[^"]*',lambda m:m[1]+d,s);assert n==1
open(p,'w').write(s)
json.dump({"units":"px","labels":[{"id":"place.amaryllis-tower","type":"place","anchor":{"map":[608,800]},"label":{"text":"Amaryllis Tower","offset":[0,-60],"align":"center"},"note":"gamemap: printed at (1024, 370) as ~Amaryllis Tower~, the line under the title. Moved out to the chamber, as there it would stand alone on empty paper, far from the tower."}]},open('out/labels.json','w'),indent=2)
json.dump([
{"id":"machine-drawn","for":["reviewer"],"text":"The game map does not draw the machine in the middle of the chamber. It is added on purpose as a landmark: a solid thing about 10 yalm tall that people walk round. The outline follows its foot, simplified. It has the paper colour because the game map shows no gold there.","applies_to":{"box":[596,788,618,812]}},
{"id":"tower-name-place","for":["reviewer"],"text":"The game map prints ~Amaryllis Tower~ under its title, not at the chamber. The label stands at the chamber instead. The preview shows no title, so whether the title mapgen adds has this name as well is not known here; if it does, the label can go.","applies_to":{"box":[490,718,726,762]}}],open('out/handoff.json','w'),indent=2)
open('out/report.md','w').write("""# Report, 194/14, round r0

No remarks and no findings were open.

## Drawn
- **Machine** (608, 800): the solid machine in the middle of the round chamber, as a landmark with the paper colour inside. The game map does not show it; both earlier roles suggested it. The outline follows its foot, a round body with two horns to the east.
- **Amaryllis Tower**: the only name on the game map besides the title. It is printed under the title there; here it stands above the chamber.

## Left out
- Water, woods and stairs: there are none. The tunnel floor is uneven rock without steps.
- The patterned round floor in the chamber lies about half a yalm lower. People walk over that step and the game map does not show it, so it has no line.
- The big cave east of the tunnel belongs to 194/5.
- The passage to 194/5 has no label (E-04); the map has no exits.

## Unsure
- Whether the title mapgen adds already has "Amaryllis Tower" in it. The preview shows no title. If it does, the label is there twice and can go.
- Whether the editors want the machine, as the game map leaves it out.
""")
