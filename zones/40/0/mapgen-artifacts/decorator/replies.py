import json
r=[{"id":"F004","reply":"fixed","text":"The label dynamis-buburimu and its leader are gone from labels.json, with nothing in their place. The wall and the road are as they were.","changed":["dynamis-buburimu"]},
{"id":"F005","reply":"fixed","text":"The label teleport.maw_abyssea_right:215 and its leader are gone from labels.json, with nothing in their place. This zone's exits and markers list no maw.","changed":["teleport.maw_abyssea_right:215"]}]
json.dump(r,open('out/replies.json','w'),indent=2); open('out/replies.json','a').write('\n')
