p='out/report.md';s=open(p).read()
i=s.index('## Routes')
s='''# Review r1 of map 26/1, regeneration ticket #860

F007 is fixed: the open shaft inside the ring (H-8) is a brown pit, as the new rule W-12 wants. No new finding, nothing open. The other half of the ticket, N-02, asks nothing of this map: the brief lists no teleport, Elevator or exit to another zone. The changed floor-4 (G-9) is in the finished map, and the remark southwest-gate-shut stays followed. In r1 I walked again only the routes round the ring.

'''+s[i:]
a='The stairs read well, but the shaft beside them looks like solid rock: raised.'
assert a in s
s=s.replace(a,'The stairs run down beside the brown pit and stay clear of it; raised in r0 (F007), right in r1.')
b='The finding keeps the one line of the game map, so the brown also covers that rock.'
assert b in s
s=s.replace(b,'The pit keeps the one line of the game map, so the brown also covers that rock.')
open(p,'w').write(s)
