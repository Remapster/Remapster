import json
W={}
W['F001']="The label Zhayolm Remnants stands at (1024, 384), like the names on 72/2, 72/3 and 72/5."
W['F002']="The label Silver Sea Remnants stands at (1024, 384), like the names on 72/2, 72/3 and 72/5."
for i in (3,4,5,6): W[f'F{i:03}']="The discs are plain brown rings without the pond fill, as on the other maps."
A={7:"south-east",8:"north-west",9:"south-west",10:"north, a little to the west",12:"west",13:"east",14:"north"}
for i,d in A.items(): W[f'F{i:03}']=f"One arrow in its own size leads from the hall over the ledge to the low court, pointing {d}, and touches no platform, column or wall."
W['F011']="Each of the three halls has one arrow in its own size, from the hall over the ledge to its low court."
W['F015']="Both halls have an arrow in its own size, from the hall over the ledge to the low court."
W['F016']="The arrow is 112 by 40 px now, the same size as on 72/6 and 72/9, and leads over the ledge to the low court."
for i in (17,18): W[f'F{i:03}']="The squares have the thin brown outline and the paper fill, as on 72/1."
W['F019']="The outline is the thin brown one now. The rings inside went with it, because my text said only \"plain square\"; that is a new finding."
W['F020']="All six squares have the paper fill and keep their ring."
W['F021']="Both are square, with paper fill and ring, as on 72/7."
W['F022']="Square corners and paper fill are there. The rings inside went with it, because my text said only \"plain square\"; that is a new finding."
W['F023']="The dots are gone; the four bases look like those on 72/3."
for i in (24,25,26): W[f'F{i:03}']="The lines go from x 1014 to 1034, from wall to wall."
for i in range(27,36): W[f'F{i:03}']="The columns stand beside the balcony as small closed outlines, as on 72/10."
W['F031']="All six columns stand beside the three balconies as small closed outlines, as on 72/10."
W['F035']="All four columns stand beside the two balconies as small closed outlines, as on 72/10."
W['F036']="Every doorway is one wall line with a gap, as on 72/3."
W['F037']="Both exits have their two jambs, and the way through is open."
assert len(W)==37
def f(m,cell,box,ids,cat,title,text): return dict(map=m,role="decorator",cell=cell,box=box,ids=ids,severity="low",category=cat,title=title,text=text)
new=[
f("72/4","H-7/c4",[970,911,1078,962],["teleporter-west","teleporter-east","teleporter-middle"],"missing","The rings inside the platforms are gone",
 "The three platforms are empty squares now. On the other maps, but for 72/11, the same platform is a square with a ring inside, for its round disc (Z-01). The earlier finding on these platforms said only \"plain square\"; it did not mean the ring to go. Right: in each square a circle of radius 6, rm-s-decoration, no fill, at (982, 950), (1066, 950) and (1024, 923), as teleporter-west-top, teleporter-east-top and teleporter-middle-top were. The squares stay as they are."),
f("72/11","H-8/b1",[970,943,1036,994],["platform-teleporter","platform-balcony"],"missing","The rings inside the platforms are gone",
 "Both platforms are empty squares now. On the other maps, but for 72/4, the same platform is a square with a ring inside, for its round disc (Z-01). The earlier finding on these platforms said only \"plain square\"; it did not mean the ring to go. Right: in each square a circle of radius 6, rm-s-decoration, no fill, at (982, 982) and (1024, 955), as platform-teleporter-disc and platform-balcony-disc were. The squares stay as they are."),
f("72/4","H-9/c2",[1012,1108,1036,1132],["stair-1110","stair-1115","stair-1120","stair-1125","stair-1130"],"design","The stair lines stop short of the walls now",
 "The five lines go from x 1018 to 1030 in a corridor 24 px wide; before this round they went from 1014 to 1034. On all the other maps the same flight goes from side to side (F-08, Z-01), and the height map climbs across the whole width. Right: each line from x 1014 to 1034 again.")]
json.dump({"format":"remapster-review-delta/1","summary":"All 37 findings are fixed. The halls now look alike on all twelve maps: every drop has its arrow, no platform reads as a pond, and the four Remnants and Nyzul Isle have their names. Three blemishes came with the fixes: the rings inside the platforms are gone on 72/4 and 72/11, and the stair lines on 72/4 became shorter.","new":new,"changes":[{"id":k,"status":"fixed","why":v} for k,v in sorted(W.items())]},open('out/review-delta.json','w'),indent=1,ensure_ascii=False)
