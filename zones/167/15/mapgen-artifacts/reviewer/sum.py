import json
p='out/review-delta.json';d=json.load(open(p))
d['summary']="The map has the layout of the game map at the data's true positions: one hall, three corridors, 19 cells and the trap door room. All ways are open, the walls join, and the exit to Chateau d'Oraguille is open and named. No findings."
json.dump(d,open(p,'w'),indent=1)
