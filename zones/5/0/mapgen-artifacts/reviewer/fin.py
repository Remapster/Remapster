import json,re
p='out/review-delta.json'; d=json.load(open(p))
d['summary']="The eight small hollows are gone as the new remark asks, with the floor whole over each place, and the eleven round holes stay. The remarks of 2026-12-29 are still followed, and every way, ledge and exit reads. One old fault is back: the tone of Thousandfall Ridge's snow falls stops at a hard, stepped edge (F007, compose)."
d['remarks']={"cartographer:small-hollows-out":"followed: wall-25 to wall-32 are gone from drawing.svg, floor-5 and floor-6 have no hole at the eight places, and the finished map shows no line or fill there at zoom 8; wall-14 to wall-24 stay, all with data-hole"}
d['new']=[]
d['changes']=[
{"id":"F010","status":"fixed","why":"settled by the newer remark small-hollows-out: the eight cracks are taken out, not widened, and nothing is left of their lines, fills or floor holes"},
{"id":"F011","status":"open","why":"bearclaw-pinnacle-shade still has the class rm-f-rock (#c9ad7c) in map.svg, and its shaded sides are paler than those of the mountain stencils round it; it waits for a wash class from compose"},
{"id":"F007","status":"open","why":"The hard, stepped edge is back on the finished map, not only in the decorator's preview. West: at zoom 6 the pale tone stops in small squares along x 700 to 720, y 1045 to 1122. South: along y 1200 to 1218, x 795 to 871. Below it the ground has the plain tone at once, so it reads as a step or a separate piece of ground, although it is one even slope. The last review saw an even tone at the same places. Right: the tone goes from light to plain gradually down to the ledges at x 684 and y 1236 (H-01)."}]
json.dump(d,open(p,'w'),indent=1,ensure_ascii=False)
r=open('out/report.md').read()
i=r.index('## Routes'); j=r.index('## Checked and left')
head="""# Review r0, map 5/0 (Uleguerand Range)

All 49 cells were looked at. The new remark small-hollows-out is followed: the eight hollows are gone and the floor is whole there, and the eleven round holes stay. That settles F010. F007 is open again: the hard, stepped edge in the tone of the snow falls is back on the finished map (compose). F011, the pale shading of Bearclaw Pinnacle, still waits for compose. There is no new finding.

"""
tail="""## Checked and left

- `svgq reach`: the exits and islands it lists lie in tunnels under a field or behind drops. The handoffs explain most of them. The five small islands without a handoff (H-5, I-5, J-5, K-6) are pieces of tunnel where a field edge above runs across them. The four ways to 5/102 without floor (H-8, H-9) belong to the map below.
- `svgq doors`: _051, _056, _057 and _058 are open. _052 and _054 are mouths in the falls with dashed tunnel sides over them.
- `svgq lint`: the free ends are ramp mouths and the open end of z05a. The sliver of floor-5 at (708,1125) lies under the line of the ridge's edge and cannot be seen.
- `svgq labels` and `leaders`: the box of z056's name touches a tunnel corner and the bank, but its letters stay about 3 px clear. The leader of Thousandfall Ridge crosses five lines and has no shorter way.
- `measure drops`: the largest without a line is 2 yalm over 1.6 yalm of length. They are small steps in rough ground.

## Unsure of

- **The tone of the falls.** The last review found it even, this one does not. No role's shape lies there, so I take it for compose or the heights it uses; I did not find the cause.
- **Which mountain is Bearclaw Pinnacle.** The game map prints the name between two ranges, and the larger one stands above it, at about (890-1290, 750-940). The map follows the remark, which takes the one below. An editor should confirm it.
- **The ridge tunnels.** At full strength, three storeys in one place are hard to follow. The remark asks for it.
- **The pictures.** The brief names the trims surface, tunnels, ridge-middle and ridge-upper; this folder has only L0 and L1. I could not check the middle and upper storeys of the ridge in full.
"""
open('out/report.md','w').write(head+r[i:j]+tail)
