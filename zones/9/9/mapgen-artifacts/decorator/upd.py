import re,json
p='out/decor.svg'; s=open(p,encoding='utf-8').read()
css=open('style/tokens.css',encoding='utf-8').read().strip()
s,n=re.subn(r'(<style id="rm-tokens">\n).*?(\n</style>)',lambda m:m[1]+css+m[2],s,flags=re.S); assert n==1
open(p,'w',encoding='utf-8').write(s)
p='out/handoff.json'; h=json.load(open(p,encoding='utf-8'))
for e in h:
    if e['id']=='hall-ring-across-arms':
        e['text']="The game's map draws the round hall as a closed circle, across the mouths of its four arms too (M-03, L-01). Those four arcs are decor (hall-ring-n, -e, -s, -w), in the thinner brown decoration line so that they do not read as walls: the hall is open to each arm, and there is no step or drop at the arcs. If they still read as closed, they can be taken out without touching anything else."
    if e['id']=='beaucedine-exit-no-link':
        e['text']="exits.json lists no exits, so the label and arrow to Beaucedine Glacier were made from the game's map. The label has no link: no file here gives the zone id to put in it. The arrow starts at y 1380, where the drawn corridor has faded out (E-05), as on the game's map."
json.dump(h,open(p,'w',encoding='utf-8'),indent=2,ensure_ascii=False)
open('out/report.md','w',encoding='utf-8').write("""# Report, map 9/9, decorator, r0

A regeneration ticket asks to bring the map to the style guide of today. There are no remarks and no findings for the decorator.

## Changed

- `decor.svg`: its built-in style block was an old copy of the classes; it is now that of `style/tokens.css`. No shape changed.
- `handoff.json`: both entries brought up to date.

## Checked against the style guide and kept

- Exits (E-02, E-04, E-05): the label is the zone's name alone. The arrow starts where the corridor has faded out, and its head is clear of lines and text.
- Labels (N-03, N-05, N-06): Beaucedine Glacier stands where the game map prints it, between two grid lines, in the type `exit`. It is the only name on the game map besides the title.
- Landmark (L-01): the ring of the round hall, closed across its four arms as the game map has it, in the thinner brown line because the way is open.
- Holes and pits (W-11, W-12), water: the map has none.
- Stairs (F-08): none. The step in the round hall and in the square and long rooms is about 0.3 yalm, has no treads in the texture, and the game map does not draw it.
- Walls and floors are the cartographer's; I saw nothing to send back.

## Unsure of

- Whether the ring's arcs across the four arms could be taken for walls. The style guide has no rule for a line the game map draws across open floor.
- The exit label has no `link`, as no file here gives the zone id of Beaucedine Glacier.
""")
