import json
p='out/review-delta.json'; d=json.load(open(p))
d['summary']="The map reads well: five islands with closed outlines, open gates, brown pits, and the Spire of Mea as a tower on plain floor at the end of its way. All eight new remarks are followed, and the four older findings are settled. What is left is the exit to the Hall of Transferrence, which has no name, and a row of six pillars missing in the ruin."
d['coverage']['G-6']="tip of the northwest island closed in open air, outlines clean; the platform of the exit to Hall of Transferrence at 832,704 has no name, raised"
d['coverage']['E-7']="wall-8 runs through from 877 to 954, shut as the remark asks; free wall ends taper now; grid-4 off the floor; a row of six pillars at x 627 is missing, raised"
d['remarks']={
"cartographer:spire-gate-side-walls":"followed: wall-15 and wall-16 at y 736, 10 px open between them",
"cartographer:close-shut-ruin-door":"followed: wall-8 is one straight line from 618,877 to 618,954; the 3D view shows the shut double door",
"cartographer:spire-ground-plain-floor":"followed: one floor with the island, one closed outline in full strength, no fade",
"decorator:grass-rounded":"followed: all eight patches have curved outlines, place and size kept",
"decorator:trees-off-the-edge":"followed: tree-23 and tree-36 lie wholly inside the lines on both sides",
"decorator:spire-tower-from-front":"followed: the stencil spire, 71 by 85 px, its foot at about y 941; the drawing from above is gone",
"decorator:spire-no-exit-arrow":"followed: no arrow and no leader, the name starts at x 1288 beside the tower",
"decorator:grid-signs-at-edges":"followed: all 37 pieces at the given places, six moved 1 to 3 px to meet the edge; none covers floor, a gate or the name"}
d['changes']=[
{"id":"F001","status":"accepted","why":"W-12 has since 2026-12-30 that a small gap one can look through but nobody can fall into stays plain floor, and its sheet shows this very case. The gaps here are of that size. The data does not prove that nobody can fall in; I have nothing that says otherwise."},
{"id":"F002","status":"fixed","why":"tree-23 and tree-36 stand wholly inside the outline and clear of the wall on the other side; tree-4 and tree-9 too."},
{"id":"F003","status":"fixed","why":"grass-1 to grass-8 have curves all round, with no sharp corner left; place and size are kept."},
{"id":"F004","status":"fixed","why":"The free ends of wall-7, wall-8 and wall-12 narrow now, the short ones to half their width as W-10 asks. The doorway at 618,918 is shut, so no end stands there."}]
d['new']=[
{"role":"decorator","cell":"G-6/a1","box":[820,692,846,716],"ids":[],"severity":"medium","category":"missing",
"title":"The exit to the Hall of Transferrence has no name",
"text":"The brief's table of exits has a way to the Hall of Transferrence (zone 14) at 844,706, set by hand and not exact. The marker promyvion_exit with zone 14 is at the same spot. The texture and the 3D view show what it is: a round platform with four posts, its middle at about 832,704, on the arm of the northwest island. It is on walked floor and is no zone line, so no exit label was made for it. By N-02 a teleport to another zone has that zone's name beside it, small and pale. The map shows plain floor there, and nobody could tell that a way out of the zone is here. Right is one label \"Hall of Transferrence\" of type door, without an arrow, close to the platform and clear of the walls. The bare paper just west of the arm, between this island and the west island, is a place to try; if it does not fit there, use a leader (N-10). The other four promyvion_exit markers name no zone and need no name."},
{"role":"decorator","cell":"E-7/b2","box":[622,875,632,961],"ids":["pillar-13","pillar-21"],"severity":"low","category":"missing",
"title":"A row of six pillars is missing in the ruin",
"text":"East of wall-8 the texture shows six pillars in one line at x 627, at y 880, 889, 899, 909, 928 and 956. Each has the same square foot on dark paving as the pillars that are drawn, such as pillar-13 and pillar-21, and the 3D view shows them standing on the floor and carrying beams. The map leaves the strip between wall-8 and wall-11 empty. Right is a square like the others at each of the six places; the drawn pillars stay as they are."}]
json.dump(d,open(p,'w'),indent=1,ensure_ascii=False)
print(len(d['coverage']),len(d['remarks']),len(d['changes']),len(d['new']))
