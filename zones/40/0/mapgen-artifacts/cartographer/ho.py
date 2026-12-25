import json
p='out/handoff.json'; d=json.load(open(p)); d.pop()
d.append({"id":"d7-way-kept","for":["decorator","reviewer"],"text":"Place 4: the exit is gone, but nothing closes the way: its floor runs on to the end of the data at about x 448, and the game map draws it. It stays as in the original, open and fading out. No exit label.","applies_to":{"box":[464,808,547,872]}})
d.append({"id":"i9-way-kept","for":["decorator","reviewer"],"text":"Place 7: the exit is gone, but the floor runs on past it to the end of the data, and the game map draws the start of the way. It stays as in the original, open and fading out. The low fence under the gate at (1151, 1105) is not in the table of differences and has no line; if the reviewer reads it as closing the way, the way should end there. No exit label.","applies_to":{"box":[1144,1100,1198,1182]}})
json.dump(d,open(p,'w'),indent=1)
