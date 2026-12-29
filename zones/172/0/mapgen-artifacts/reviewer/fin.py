import json
p='out/review-delta.json';d=json.load(open(p))
d['summary']="The map is clean and readable: every way, chamber, dead end and exit of the game map is at its true place. The rocks in the small loop now close its west way, as the editors asked, and the rest of the loop still joins both sides. One low finding stays open for compose, the blunt ends of the canal's lines."
d['coverage'].update({
"H-10":"west way of the small loop ends closed at y 1332 and y 1340 with bare paper between, as the remark small-loop-rocks-closed asks; the rest of the loop and the west pocket are open and whole",
"I-10":"east side of the small loop and the bend from the great chamber, walls whole",
"H-11":"south stub of the closed way is joined to the tunnel; pond at the west end fills up to its walls, green as on the game map",
"I-11":"loop's way back and the eastern dead end open to each other, walls whole"})
d['changes']=[
{"id":"F001","status":"open","why":"Looked again at zoom 8 in the north and in the cell picture in the south: the two walls and the two bank lines still stop at full width with a round cap at y 512 and y 1152, while the water fades."},
{"id":"F002","status":"fixed","why":"The editors had it tried in the game: people cannot pass. The way now ends closed at y 1332 and y 1340 with no floor between, and reach finds both ends by the rest of the loop."}]
json.dump(d,open(p,'w'),indent=1,ensure_ascii=False)
