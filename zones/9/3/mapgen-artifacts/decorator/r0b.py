import re,json
p='out/decor.svg'; s=open(p).read()
s=re.sub(r'<path id="stairs-upper-[89]"[^>]*/>\n','',s); open(p,'w').write(s)
p='out/labels.json'; j=json.load(open(p))
next(l for l in j['labels'] if l['type']=='exit')['arrow']['length']=56
json.dump(j,open(p,'w'),indent=2)
p='out/handoff.json'; h=[e for e in json.load(open(p)) if e['id']=='hall-circle']
h.append({"id":"lift-name","for":["reviewer","editor"],"applies_to":{"box":[838,838,1210,1210]},"text":"The lifts @097, @098, @099 and @09a are plain floor with the label Elevator (E-10). The two squares and the name Lift of F001 are gone on purpose: they are older than that rule. By F001, maps 9/4, 9/13 and 9/15 said Lift; if they still do, they need the same change, so that the zone has one name (Z-01). The game map draws and names none of the lifts."})
h.append({"id":"corridor-stairs","for":["reviewer"],"applies_to":{"box":[752,1096,784,1256]},"text":"Known difference: the game map draws no stairs in the entrance corridor. The height map and the 3D view show two flights with a landing between them, about y 1200 to 1218, so they are drawn (F-08). The upper flight goes on past the last line, which stops where the way fades out."})
json.dump(h,open(p,'w'),indent=2)
open('out/report.md','w').write("""# Map 9/3, round 0 of the regeneration

No remarks and no open findings. Brought to the style guide of today:

- Lifts: the squares are gone; the four rooms are plain platforms, each with the label "Elevator" beside it (E-10). This replaces what F001 asked for.
- Stairs: the two flights of the entrance corridor are drawn, with the landing between them left plain (F-08).
- Exit: the arrow starts just past the end of the drawn way and its head keeps off the grid line; the label moved up 16 px with it (E-05).
- decor.svg carries the classes of today's tokens.css.
- Holes: the round shaft and the three pits have nothing of mine in them; compose fills them (W-11).
- Water: the brief lists none, so none is drawn.
- The old handoff about the spelling of Beaucedine is taken out: exits.json, the brief and the game map now agree.

## Unsure

- 9/4, 9/13 and 9/15 may still say "Lift". Their drawings are not in this folder, so this was not checked.
- "Elevator" is wider than a lift room, so it stands beside the room and has no leader. The style guide's picture has it inside.
- The treads are 5 px apart, fewer than the real steps, as the style guide has it.
""")
