import json
p='out/review-delta.json';d=json.load(open(p))
d['summary']="The map matches its original wherever the game does, and shows each real change: the new way to Fort Karugo-Narugo [S], the closed ways, the solid towers and the stone tower in place of the outpost. Both exits can be reached and nothing is drawn behind a closing. No findings."
json.dump(d,open(p,'w'),indent=1)
