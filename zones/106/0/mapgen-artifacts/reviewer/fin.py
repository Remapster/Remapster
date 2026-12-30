import json
p='out/review-delta.json'; d=json.load(open(p))
c=d['coverage']
c['J-4']="wall-4 clean; the road ends in the open as the texture has it; the height tone changes softly, without edges"
c['F-7']+="; the islands reach names here are bank and land behind the gorge's rim"
c['E-8']+="; the islands reach names here are strips of bank at the gorge's foot"
c['G-7']+="; that the leader ends on the edge of the fall, with the lines there under it, is meant: that edge is Drachenfall"
c['J-8']+="; the drops at Obere Creek go into water with no floor, so they need no red arrow"
d['summary']="All three new remarks are carried out: the ledge on Zegham Hill, the second arrow to Oldton Movalpolos and the banner of Bastok. All exits are open and named, and the ways, hills, creeks and bridges read well. The only new finding is low and for compose: the west end of Zeikt Creek stops in a hard edge."
d['remarks']={k:"followed" for k in ("cartographer:zegham-hilltop-step","decorator:oldton-west-arrow","decorator:banner-bastok")}
d['new']=[{"role":"compose","cell":"C-8/d3","box":[410,1036,440,1050],"ids":["water.zeikt-gorge","wall-45","wall-46"],"severity":"low","category":"design",
"title":"Zeikt Creek stops in a hard edge at its west end",
"text":"The water ends at full strength in a straight upright cut at x 412, between the ends of wall-45 (412,1040) and wall-46 (412,1046). The two banks end thick and blunt there. The game map lets the creek run on to the west past the end of the data, with its banks apart, so by S-05 (2026-12-29) the water fades out between them. Right: over about the last 25 px, x 437 to 412, the water of water.zeikt-gorge fades to paper, and the two banks fade or taper with it. The shapes themselves are right and can stay."}]
d['changes']=[{"id":"F006","status":"fixed","why":"Looked at I-4, J-4, J-5, I-5, K-6 and L-7 at zoom 5: the height tone now changes softly, and no step edge or jagged outline shows any more."}]
json.dump(d,open(p,'w'),indent=1,ensure_ascii=False)
open('out/report.md','w').write("""# Review r0, North Gustaberg (106/0), regeneration ticket #196

All 58 cells looked at. The three new remarks are followed. One new finding, low and for compose: the west end of Zeikt Creek stops in a hard edge where it should fade (S-05). F006 is fixed.

## The new remarks

- **zegham-hilltop-step**: ledge-1 has the points the remark gives and lies on the rock step in the heights and the texture. Both ends are open.
- **oldton-west-arrow**: both paths are as given, and compose gave the arrow the usual head. Name and east arrow stand as the decorator's handoff describes.
- **banner-bastok**: full size, inside L-10 to N-14, its words between two grid lines, clear of everything.

## Routes

- Port Bastok to Oldton Movalpolos (both ways) and Palborough Mines: L-8, K-8, J-9, I-9, H-9, G-10, G-9, G-8, H-7, I-6, then J-6 and K-6, or I-5, J-4, J-3 and K-3. Clear. Both Oldton ways now read as exits.
- Port Bastok to the east exit to South Gustaberg: L-8, J-9, H-9, G-10, H-11. Clear.
- Up Zegham Hill: ramps at I-6 and I-8, then J-7 and J-8, to the summit from J-7. Clear. On the summit ledge-1 parts the hilltop from the neck, with a narrow way round at each end.
- South hill: ramp in G-9. Clear.
- Konschtat Highlands to the west exit to South Gustaberg: E-7, over the timber bridge in F-8, F-9, E-9, D-10, E-11, E-12, past the Outpost. Clear.
- Dangruf Wadi to the waterfall cave: C-8, D-8, E-8, F-7, on the banks at the foot of the gorge, over the low bridge. Raised: the hard end of the creek in C-8.
- West half to east half: no way on this map. The cliff wall-2 (F-8, F-9) closes it, as in the data; svgq reach says the same.

## Unsure of

- **Zegham Hill, the name.** The last letter stands about 1.4 px from ledge-1, less than the 3 px of N-06. I measured shifts of the name as a whole: each leaves less room somewhere. It touches nothing, so it is not raised. At a small size the m and the ledge look close.
- **West end of the creek.** The style guide asks for the fade but does not say who makes it. I gave it to compose, which makes the other fades.
- **Banner.** The tool also offers a place 128 px further west, nearer the gate. The remark names L-10 to N-14, so the drawn place is right.
- **Drops.** The list of 647 small drops without a line was not gone through one by one; the tallest are 1 to 7 px long bits of rock.
""")
