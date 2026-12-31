import json
p='out/review-delta.json';d=json.load(open(p))
d['summary']="The map shows only what players reach: the round hall, the south rooms, the stairs to Beaucedine Glacier and three corridors. A red, a green and a blue wave stand across the corridors at their portals, and each corridor fades out behind its wave. All ways are open, the walls join, and nothing needs to go back to a role."
d['remarks']={k:"followed" for k in ["surveyor:only-the-floor-players-reach","cartographer:corridors-fade-behind-portals","decorator:portal-waves","reviewer:corridors-fade-behind-portals"]}
json.dump(d,open(p,'w'),indent=1)
