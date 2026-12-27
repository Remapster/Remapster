import json
p='out/review-delta.json';d=json.load(open(p))
d['summary']="The map follows the game map closely and has the looks of today's style guide: built walls that join, plain laid floor, faint stairs, an exit that fades out with its arrow and name, and title and compass. All ways are open. The data has no holes or pits here, so none are drawn. Nothing needs to go back to a role."
d['coverage']['G-10']="two straight walls, thin faint stair lines across the climb, plain landing between the flights"
d['coverage']['G-11']="the way fades out past the zone line, the arrow starts at its end, the name stands clear below it where the game map prints it"
d['changes']=[
{"id":"F001","status":"fixed","why":"exits.json and brief.md now read Beaucedine Glacier, as the label on the map does"},
{"id":"F002","status":"fixed","why":"map.svg now has the title banner PSO'XJA at the top and the compass at the bottom right"}]
json.dump(d,open(p,'w'),indent=1,ensure_ascii=False)
