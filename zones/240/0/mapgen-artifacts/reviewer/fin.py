import json
p='out/review-delta.json'; d=json.load(open(p))
d["summary"]="The map reads well and matches the data: all four exits and ten doors are open, streets, piers and ships are whole, and every name and landmark of the game's map is there. One thing needs work: the Orastery's gold fill hides the hall's south door, the only way to the half ring behind it. Four blemishes are left besides: a pinched gap behind the consulate, wavy quay sides at the river bridge, one leader along a gangway, and a cape tip under a grid line."
r="followed: both passages are in land colour with thin side lines and open mouths; the reach check's cut-off exits and middle harbour come only from this"
i="followed: all five islets of the game's map are drawn in land colour, clear of the shores"
d["notes"]={"cartographer:rock-passages":r,"reviewer:rock-passages":r,"cartographer:islets":i,"reviewer:islets":i}
json.dump(d,open(p,'w'),indent=1)
print(len(d["coverage"]),[(x["severity"],x["agent"],x["title"]) for x in d["new"]])
