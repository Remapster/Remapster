import json
p='out/handoff.json'; h=json.load(open(p))
for e in h:
    if e['id']=='canal-label':
        e['text']="The game map does not name Toraimarai Canal; the name comes from exits.json. The remark labels-dots-inside puts it east of the lake. Its leader crosses the lake, the isle's edge and three ledges, and goes on into the arrow. `svgq.py leaders` says it runs along ledge-t85956 for 19 px; in the picture it only crosses that ledge at a slant. The place is the editor's."
        e['applies_to']={'box':[960,360,1820,480]}
h.append({"id":"dots-off-room-floor","for":["reviewer"],"text":"`svgq.py leaders` says the dots of the Consulate of Jeuno (10 px) and Shantotto's Manor (0.6 px) lie off the room's data floor. Both stand where labels-dots-inside puts them, well inside the gold shape, clear of its lines.","applies_to":{"box":[1400,740,1475,960]}})
h.append({"id":"auction-leader","for":["reviewer"],"text":"The leader of North Auction House, placed as labels-dots-inside asks, crosses the street's edge and ledge-t303b4 close to where they meet, near (1267,1421), and passes the upper end of the wall beside the stairs at (1254,1434). The dot itself is clear.","applies_to":{"box":[1225,1400,1290,1465]}})
json.dump(h,open(p,'w'),indent=2,ensure_ascii=False)
