import json
p='out/review-delta.json';d=json.load(open(p))
d['coverage']['J-10']="stable leader crosses the yard wall and cliff line wall-39 once each, on the game map's course; walls join; clean"
d['summary']="The map has what the ticket asks: Dynamis - Bastok stands beside the Mog Court and Dynamis - Bastok [D] north of its hourglass by the South Gate, both small and pale, each with a leader to its place. The tone edge of the last review before the exit to Bastok Markets is gone. Nothing new is wrong; the map reads well and follows the game map."
d['remarks']={"decorator:dynamis-name":"followed"}
d['new']=[]
d['changes']=[{"id":"F016","status":"fixed","why":"The flat square south of the exit has one shade now. The only change of tone is at about y 738, on the ramp that climbs from y 715 on."}]
json.dump(d,open(p,'w'),indent=1,ensure_ascii=False)
p='out/report.md';r=open(p).read()
a=r.index('## Routes')
r="""# Review r0 of 234/0, Bastok Mines

The ticket is done: the map names both ways into Dynamis, as the remark dynamis-name asks.

- **Dynamis - Bastok** (K-8, L-8): the dot is at the given place in the Mog Court, px (1415, 1042). The name stands outside, east of the court, which is too narrow for it. The leader crosses the east wall once, north of the three doors.
- **Dynamis - Bastok [D]** (H-9, I-9): the name is on two lines, north of the South Gate steps. The dot is 8 px east of the hourglass, clear of the steps. The leader crosses nothing.

Both have the lettering of a door (N-02) and keep clear of walls, grid lines and other names.

F016, the tone edge on flat floor before the exit to Bastok Markets, is fixed: the tone now changes on the ramp. There are no new findings.

"""+r[a:]
def sub(a,b):
    global r
    assert a in r,a
    r=r.replace(a,b)
sub("Clear; raised the tone edge in F-5.","Clear; the tone edge in F-5 is gone.")
sub("three narrow doors with one arrow.","three narrow doors with one arrow. The new Dynamis leader passes north of them and does not read as a wall.\n- Square to the two ways into Dynamis: H-9, I-9 and K-8. Clear; each dot stands on open floor people reach.")
i=r.index("- **Dynamis.**");j=r.index("- **High ground.**")
r=r[:i]+"""- **Dynamis - Bastok.** Its name stands just above Residential Area, outside the court. The leader and the pale lettering keep the two apart, but a player may first take it for a second way out to the east.
- **Gate in the lower street.** The data has a wide door, _6is, across the lower street in J-7 (y 872). The game map, the texture and the 3D view show no gate there, so I left the way open. If it stands shut in the game, it needs the two lines of R-03.
"""+r[j:]
open(p,'w').write(r)
