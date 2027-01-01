import json
p='out/review-delta.json'
d=json.load(open(p))
d["summary"]="The cave is right and easy to read. The raised bank in the hall now has one line, ledge-1 at its outer foot, as the regeneration ticket asks, and nothing else was lost with ledge-2. Both ways to Wajaom Woodlands and the one-way way down to map 5 are open and marked."
d["coverage"]["G-8"]="the west way and the small chamber are open all along and their walls join; the exit way fades out above its brown arrow. The ground at the back of the small chamber, called out of reach, is rightly floor: in the middle it climbs by two steps of about 0.7 and 0.9 yalm, at (921, 1053) and (921, 1061). Only the short flanks rise about 1.6 to 2 yalm, along a shelf of about 10 px at the foot of the wall, which needs no line (W-05)"
json.dump(d,open(p,'w'),indent=1)
