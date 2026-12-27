import json
p='out/handoff.json'; h=json.load(open(p))
for e in h:
    if e['id']=='sunken-east':
        e['text']="The hall's east part lies at -4.5 yalms, the hall at 0 to 0.5. The edge between them, round the platform with the basin, is a real drop without stairs or ramp. The collision data has something 4 yalms high at most points sampled along that edge, which the pictures do not show, probably a barrier. It was not found from about 247.5 to 248.5 on the edge at x 271, so players may be able to drop down there. Whether they can reach the east part is not settled: do not lighten its lines on this remark alone. The game map draws the east part as one with the hall and leaves out the drop."
json.dump(h,open(p,'w'),indent=1)
p='out/report.md'; s=open(p).read()
a=s.index('- `sunken-east`'); b=s.index('- `past-the-exit`')
s=s[:a]+"- `sunken-east`: whether players can get down to the east part, 4.5 yalms under the hall. Samples of the collision data show a barrier along most of the edge, seen in no picture, with a gap near 271,248. It may be a place to drop down, or only a seam in the data.\n"+s[b:]
open(p,'w').write(s)
