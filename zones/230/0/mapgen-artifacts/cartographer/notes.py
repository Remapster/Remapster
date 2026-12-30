import json
p='out/handoff.json'; h=json.load(open(p))
e={x['id']:x for x in h}
e['tanners-one-room']['text']="Remark tanners-one-room: rooms 326 and 327 are one outline in the group room-326, open at the corner where doors _6e6 and _6e7 meet. There is no group room-327 on purpose. The walkway follows the newer remark tanners-walkway-steps: one edge line with the steps of the game map, its middle bulge included. The texture shows planks at both of its ends, so it runs to both ends. The guild's wall is drawn 3 to 5 px nearer the street than on the game map, so the two ends meet it at (510,964) and (597,1051)."
t=e['tavern']
t['text']="Remark tavern-front-closed: the wall between the tavern (room 329) and its balcony is one unbroken line from (1424,758) to (1475,707), with no opening at the doors _6ek, _6el and _6en on purpose. So the room is closed all round and svgq reach calls it an island. Its last piece in the south-west, from the room's corner to the balcony's, is wall-45. The ground floor runs up to 6 px further out under the balcony."
t['meant']=True
h.append({"id":"victory-openings","for":["decorator","reviewer"],"text":"Remark keep-victory-openings: the ledges beside the middle way are open from y 990 to 1026 on purpose. The ground is level there and people walk across.","applies_to":{"box":[1120,986,1184,1030]}})
for i in('arcade-west','arcade-east'): e[i]['text']+=" Remark keep-arcade-ways: keep it so."
json.dump(h,open(p,'w'),indent=2,ensure_ascii=False); open(p,'a').write('\n')
