import json
json.dump({"format":"remapster-review-delta/1",
"summary":"The lava pit in the south-west chamber now runs round the lava only, and the rock inside it is floor with an open way in. Nothing else changed, and the map is clean: every way, both passages and the three bridges are open.",
"remarks":{},
"coverage":{"F-9":"unchanged and clean; north pool as in the data","G-9":"unchanged; bridge, ledges and tunnel mouth open; lava ring at 853,1203 stays floor, see report","H-9":"unchanged; south ledge joins bridge and tunnel mouth openly","F-10":"unchanged; pool and end chamber clean","G-10":"pit wall-33 is now a C round the lava, both rock lobes are floor and the way in at 860,1250 is open"},
"new":[],
"changes":[{"id":"F001","status":"fixed","why":"wall-33 follows the lava as a C, the two rock lobes are floor, and the way in from the south-west is clear; the west arm ends 7 px early, which keeps the rock and its way in legible and is fine"}]},open('out/review-delta.json','w'),indent=1)
