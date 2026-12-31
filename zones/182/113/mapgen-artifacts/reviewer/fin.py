import json
p='out/review-delta.json'; d=json.load(open(p))
d['summary']="The arena reads at once: three terraces joined by two open ramps, a closed rim that follows the data, four broken stairs and the fountain. The one fault is the trees: all eight are drawn as conifers, but the game has broadleaf trees there."
c=d['coverage']
c['J-8']="south bay and earth patch right; tree-high-1 and tree-high-2 are the wrong kind of tree (see the finding)"
c['K-8']+="; tree-high-3 is the wrong kind of tree"
c['F-9']="bay and earth patch as in the texture; tree-low-1 and tree-low-2 are the wrong kind of tree"
c['F-10']="broken south edge is natural and joins the built rim; tree-low-3 and tree-low-5 are the wrong kind of tree"
c['G-9']="ramp between low and middle terrace is open and plain, slanted rims join; tree-low-4 is the wrong kind of tree"
d['new']=[{"role":"decorator","cell":"J-8/b2","box":[1240,952,1298,1030],
"ids":["tree-high-1","tree-high-2","tree-high-3","tree-low-1","tree-low-2","tree-low-3","tree-low-4","tree-low-5"],
"severity":"medium","category":"wrong","title":"The eight broadleaf trees are drawn as conifers",
"text":"All eight trees use rm-conifer, which the stencil gallery keeps for a fir or pine. The 3D view shows broadleaf trees: a bare grey trunk that forks into boughs, and a wide crown of separate oval leaves, no needles. See ./mg view 182/113 --at 1240,1000 --yaw 90 --height 9 --fov 50, and --at 725,1235 --yaw 350 --height -5 --fov 45. Right is rm-tree (broadleaf tree) for these eight, with the feet of the trunks where they stand now. rm-tree is wider (44 px against 32), so look again at the space to the bay's corner at 706,1131 beside tree-low-1, and between tree-high-1 and tree-high-2; move a tree a few px on its patch if it needs it. Also in: K-7, K-8, E-9, F-9, F-10, G-9, G-10."}]
json.dump(d,open(p,'w'),indent=1)
