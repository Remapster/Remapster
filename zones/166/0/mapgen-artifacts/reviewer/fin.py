import json
p='out/review-delta.json'; d=json.load(open(p))
d['summary']="The map has what the regeneration ticket asks for: the hollow at D-5 is a closed pit with the brown fill of W-12, in its true place. The rest matches the game map, with whole walls and every way open. Two low blemishes stay for compose: the red arrow's light border fades the walls, and high ground is no lighter than the main floor."
d['new']=[]; d['remarks']={}
d['coverage']['E-5']+="; the 2.8 yalm drop listed there is the rock over that mouth, the walkable floor runs through"
d['coverage']['F-11']+="; the small steps listed near (790,1326) lie inside unbroken walkable floor, so no line"
d['changes']=[
{"id":"F002","status":"open","why":"Looked again on the new map: the light border still fades wall-te2e15, wall-t54790 and ledge-tfe22d to a pale brown. It is for compose."},
{"id":"F003","status":"open","why":"Looked again on the new map: the ground at the Beaucedine Glacier end and in the north-west chamber is still #eac883, the same as near the main floor, and map.svg has no tone above the main floor. It is for compose."}]
json.dump(d,open(p,'w'),indent=1)
open('out/report.md','w').write("""# Review r0 of 166/0, Ranguemont Pass (regeneration ticket #435)

All 37 cells were looked at. The hollow at D-5 has the pit fill (W-12): one closed wall line, brown right up to it, no arrow and no water. Its edge follows the edge of the walkable floor. Nothing new was found. F002 and F003 are unchanged and stay open, both low and for compose.

## Unsure

- **The pit**: that nobody can walk in is the ticket's word. The data agrees, as it has no walkable floor there. The game map shows no pit.
- **F003, tone of high ground**: the style guide does not say whether natural ground is kept from getting lighter on purpose. If so, it can be accepted.
- **F002, red arrow in the narrow tunnel**: the arrow in its own size is wider than the way. The editors may want a smaller one for such places.
- **Dark sheets**: the data flags them as water, the game map shows plain ground. I agree with drawing none; the editors may decide otherwise.
- **Small drops**: the tool lists 25 beside walked floor with no line. I measured three of the tallest and found no fault; I did not measure the others in this review.
- **START.md** says there are no open findings, but findings.json has F002 and F003 as open. I answered both.
""")
