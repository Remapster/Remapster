import json
p='out/handoff.json'; h=json.load(open(p))
h.append({"applies_to":{"box":[907,942,924,1029]},"for":["decorator","reviewer"],"id":"garden-beds-edge",
"text":"The two flower beds at the west side of the Central Garden (x 909 to 922) are as high as the corridor; the drop of 1.8 yalms to the lawn is at x 922. The line stands at x 909, at the corridor's edge, as on the game map, and x 922 has none on purpose: it is the edge of a planted bed."})
json.dump(h,open(p,'w'),indent=2,ensure_ascii=False); open(p,'a').write('\n')
open('out/report.md','w').write("""# Chateau d'Oraguille (233/0), round r0

One remark, no findings. The rest of the floorplan is as it was.

- **cellar-left-out**: done. The dashed outline of the cellar, room 376 (wall-tdb1a8), is gone, and its empty group with it. Nothing takes its place. The previews before and after differ only inside the cellar's box; the Audience Chamber, the west corridor and the way to Bostaunieux Oubliette, with its short fading piece, are untouched.
- **Handoff**: the entry on the dashed cellar is replaced by one that says it is left out on purpose. A new one names the flower beds of the Central Garden.

## Left as it is, though the checks name it

- Two gaps of 5 and 6 px at x 1047, y 956 to 965: the doorway to the north-east corridor.
- The ledge of the galleries inside the two Knights' Quarters: rooms stay empty.
- The edge of the two flower beds at x 922 in the Central Garden: the line stands at the corridor's edge, x 909, as on the game map.

## Unsure

- Whether the galleries in the Knights' Quarters should have a line. The game map draws them, and the drop is almost 4 yalms.
- Whether the pale north-east room should stay for the sake of the game map (F-06) or not (F-04). It is not drawn.
- Whether the flower beds should have their line at x 922, where the ground drops, in place of x 909.
""")
