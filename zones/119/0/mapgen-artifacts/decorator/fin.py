import json
s=open('out/decor.svg').read()
g='<g id="galesmouth" data-name="Galesmouth">\n'
assert g in s and 'hill.60' not in s
def h(i,x,y): return f'<use id="hill.{i}" href="#rm-hill" data-layer="decorations" x="{x-16.2:.1f}" y="{y-28.8:.1f}" width="32.4" height="30.6"/>\n'
s=s.replace('<g id="galesmouth"',"\x00").replace('</g>\n\x00',h(60,737,1068)+h(61,641,1357)+'</g>\n\x00').replace("\x00",'<g id="galesmouth"')
assert 'hill.61' in s
open('out/decor.svg','w').write(s)
H=[{"id":"ledge-beside-spine","for":["cartographer","reviewer"],"text":"The ledges ledge-tea00a (x 645 to 750) and ledge-t27b09 (x 1110 to 1260) follow real cliffs, but they lie only 0 to 4 px north of the upper edge of Drogaroga's Spine, so the two lines read as one doubled line. The Spine is drawn at its true place and nearly true width (about 13 px at the widest, 11 in the data). If it disturbs, let the ledge run under the bone there: moved 4 to 6 px south it would be covered.","applies_to":{"box":[640,932,1270,1018]}},
{"id":"ledge-under-spine-road","for":["cartographer","reviewer"],"text":"ledge-6 (x 819, y 955 to 979) is a road bank that the Spine crosses, so only two short ends of 4 and 12 px show above and below the bone. They could be left out.","applies_to":{"box":[812,950,826,984]}},
{"id":"road-width","for":["reviewer"],"text":"The road is traced from the texture, where it is only 2 to 7 px wide. It is drawn 6.5 to 9 px wide, so that it still shows with its soft edges; the game map draws it about 10 px wide. The road-bank ledges lie on its edge, so decor-check names them: that is meant.","meant":True,"applies_to":{"feature":"road"}},
{"id":"castle-towers-left-out","for":["reviewer"],"text":"The three round towers of Castle Oztroja east of the gate are not drawn: the game map does not show them, and the arrow of the exit stands there.","applies_to":{"box":[1502,1004,1568,1104]}},
{"id":"plants-left-out","for":["reviewer"],"text":"The cacti and low plants in the texture are left out: the game map draws none (L-07).","applies_to":{"sub_area":"mountains"}}]
json.dump(H,open('out/handoff.json','w'),indent=1,ensure_ascii=False)
open('out/report.md','w').write("""# Decorator report, 119/0 Meriphataud Mountains, r0

No remarks and no findings came with this round.

## Drawn
- **Drogaroga's Spine**: one landmark from (596, 939) to (1425, 1010), traced from the texture, with a line at each joint, as the game map draws it as a chain. The road passes under it.
- **The second bone** in the west, in the same style.
- **Outpost**: the house filled with the paper colour. The game map marks it in red, not gold.
- **Road**: from the way to Sauromugue Champaign past the outpost to the fork, then west and south, and east. It starts and ends where the texture does.
- **Peaks** on the rocks inside the floor, where the game map draws them; fewer than there, so that they do not crowd.
- No water: neither the brief nor the game map has any. No stairs found.

## Names
- Galesmouth, Drogaroga's Spine and Outpost come from the game map; the four exits from exits.json.
- Galesmouth stands about 100 px west of the middle of its print, clear of the ledges. The game map spaces its letters over the whole canyon; one label cannot do that.
- Drogaroga's Spine stands east of the rock, as on the game map, a little higher to leave room for Castle Oztroja.
- The exit arrows start at the ends of the drawn ways, and the names stand beside them as printed.

## Unsure
- Two ledges run right along the upper edge of the Spine and look like a doubled line (handoff `ledge-beside-spine`).
- Drogaroga's Spine has no leader, as on the game map. With Castle Oztroja just below it, a leader may be clearer.
- The road is drawn wider than in the data, so that it can be seen.
- The three castle towers are left out.
""")
