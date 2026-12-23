import json
h=json.load(open('out/handoff.json'))
h=[x for x in h if x['id'] not in('decor-stream','decor-exit-arrow')]
h.insert(1,{"id":"decor-pits","for":["reviewer"],"text":"The two openings at the east end are filled as dry pits, after finding F005. The brief lists them as a stream, but mg view shows bare rock at the bottom. The fill stops about 2 px inside the outlines so that it does not cover the walls.","applies_to":{"box":[1694,898,1750,1008]}})
h[0]["text"]+=" Checked again in mg view with the dark filter: those seen (the hall, the passage, the shell cave's east side) are blue-green water, unlike the two pits at the east end."
json.dump(h,open('out/handoff.json','w'),indent=1)
json.dump([
{"id":"F005","reply":"fixed","text":"Seen in mg view with the dark filter: the bottom is bare rock. Both holes are now filled with rm-f-edge_glow on the landmarks layer, as pit-north and pit-south, and the water and ripples are gone. The fill stops about 2 px inside wall-5 and wall-t3089e, because on the landmarks layer it would cover half of those lines.","changed":["pit-north","pit-south","water.stream-north","water.stream-south","ripple.stream-north","ripple.stream-south"]},
{"id":"F008","reply":"fixed","text":"The label is flush left, with its left edge at x 170 where the game's map prints it, and the same line break. The arrow now starts at y 1035, at the end of the new short way.","changed":["exit.zone_line:z4t2"]}],open('out/replies.json','w'),indent=1)
