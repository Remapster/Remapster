import json
json.dump([
{"id":"F004","reply":"fixed","text":"one-way-mamook added: rm-one-way at K 0.3, crossing the tunnel's mouth at about (893,784) and pointing east into the tunnel. The brown arrow and the name stay. At this size its head is as wide as the way, so it just touches the dashed sides. I found no proof of the direction beyond the brief's table (people only leave here). The marker zone_from_1 replaces z1ga in features.geojson, but nothing there says which way it means.","changed":["one-way-mamook"]},
{"id":"F005","reply":"fixed","text":"The outline of thicket-m-5 is smaller and ends farther west. Its bush now stands at about (1118,1016) to (1168,1049), between the arrow to Jade Sepulcher and the mountain, clear of both. The mountain did not move. A changed outline makes compose scatter all bushes anew, so thicket-m-2 moved by a few px too, to get a spread where every thicket has a bush and none lies on a name.","changed":["thicket-m-5","thicket-m-2"]}
],open('out/replies.json','w'),indent=2)
p='out/handoff.json'; h=json.load(open(p))
for e in h:
    if e['id']=='bush-spread':
        e['text']="compose places the bushes, and any change to an outline scatters all of them anew. The outlines of thicket-m-1, thicket-m-2, thicket-m-5 and thicket-m-17 were adjusted so that every thicket has a bush and none lies on a name or runs into a mountain's peak. Bushes that stand off the middle of their outline come from compose."
    if e['id']=='woods-moved-for-name':
        e['text']+=" thicket-m-5 is also smaller than on the game map, to keep clear of the mountain (F005)."
h.append({"id":"mamook-one-way-direction","for":["reviewer"],"applies_to":{"box":[880,774,918,804]},"text":"The red arrow into the islet's Mamook tunnel follows the brief's table: people only leave here. The hand-set marker zone_from_1 could mean the opposite, and no file here settles it. A try in the game would. If people only arrive, one-way-mamook turns west and the brown arrow goes."})
json.dump(h,open(p,'w'),indent=2,ensure_ascii=False)
