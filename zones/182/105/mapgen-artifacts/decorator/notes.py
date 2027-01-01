import json
p='out/handoff.json'; h=json.load(open(p))
for e in h:
    if e['id']=='sand-left-plain':
        e['id']='sand-patches'
        e['text']="The three large sand patches (floor-2, floor-3, floor-4) are the cartographer's natural floor. Six trees and bushes were moved so that they stand on them (finding F001). In the preview they read as ground to me, not as holes: the trees and bushes stand on them and no dark line runs round them. floor-2 is the closest to the colour of the land outside. The small patches and the strips at the breaks stay laid floor; trees and bushes mark some of them."
json.dump(h,open(p,'w'),indent=2); open(p,'a').write('\n')
p='out/report.md'; s=open(p).read()
a="No feedback and no findings to answer. The map has no water and no game map.\n"
assert a in s
s=s.replace(a,a+"""
Changed in this run: the cartographer gave the three large sand patches the natural floor colour. Three trees and three bushes that stood half beside the sand, or at its edge, now stand on it: tree-1, tree-2, bush-1 (E-6), bush-3 (near 815, 770), tree-6 and bush-6 (E-10). All else is as it was.
""")
a="- The sand has no colour of its own.\n"; assert a in s
s=s.replace(a,"- The sand patch at E-6 has nearly the colour of the land outside. With its trees and bushes, and no line round it, it reads as ground to me, not as a hole; the reviewer may see it otherwise.\n")
s=s.replace("moved by up to about 25 px to stay clear","moved a little to stay clear")
s=s.replace("- Decorations: six trees and six bushes on the sand patches.","- Decorations: six trees and six bushes on and near the sand patches.")
open(p,'w').write(s)
