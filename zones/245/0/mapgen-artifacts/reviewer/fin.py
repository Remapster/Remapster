import json
p='out/review-delta.json'; d=json.load(open(p))
d['summary']="The map is close to the game map and reads well: every shop, landmark and name is there, all four exits can be reached, and each room opens at its doors. No wall closes a way people walk, and the two stairs down and the walkway's stairs are open. This review raises no finding."
d['remarks']={
"surveyor:review-shops":"followed: the Meadhouse and the stacked shops show whole over the two trims and are drawn, each open at its door",
"surveyor:review-stables":"followed: the stables show whole and are drawn with front room and stalls",
"surveyor:review-tenshodo":"followed: inn, back door, stairs, hall, second passage and Aldo's Room are joined",
"surveyor:review-fountain":"followed: the fountain shows in the street trim and is drawn",
"surveyor:review-arcs":"followed: the pictures have gaps, which the handoff arcs names; the map carries the lines on as the game map does",
"surveyor:review-stairs":"followed: both stairways show to their ends in the street trim; the map draws the first part and fades it",
"surveyor:review-kshama":"followed: the strip shows as floor at +6 and lies inside the shop's outline",
"surveyor:inn-room-6td":"followed: the handoff inn-door-6td says the data neither confirms nor rules out a lock; the room is drawn, open at its door",
"surveyor:keep-context":"followed: fountain, arcs and both stairways are in the pictures",
"surveyor:five-problems":"followed: all five are put right in the pictures and on the map",
"cartographer:tenshodo-hall":"followed",
"cartographer:aldos-room":"followed",
"cartographer:kshama-counter-strip":"followed: the strip lies inside the outline of room 459",
"cartographer:merchants-house":"followed: the wall is closed at _6t2 and no room is drawn",
"cartographer:rolanberry-road":"followed: the road ends by about y 1570",
"decorator:kshama-counter":"followed: the counter stands between the shop's floor and the strip",
"decorator:fountain-basin":"followed: basin edge and inner shape are drawn over the floor",
"decorator:lower-auction-house":"followed: the leader ends in the narrow strip on the east side; the gold block has only the Chamber's label",
"decorator:rolanberry-label":"followed: the arrow leads on from the road's end and the label stands clear",
"decorator:stable-stalls":"followed: the stall lines end on the room's outline",
"reviewer:every-cell":"followed: map.webp and sheet.webp of all 9 pictures, which show the 26 cells, were opened; each cell has its words. No longer road is asked for"}
json.dump(d,open(p,'w'),indent=1)
r=json.load(open('round.json'))['new_remarks']; print(set(r)^set(d['remarks']),len(d['coverage']),d['new'])
