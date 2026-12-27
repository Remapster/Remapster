import json,pathlib
r=pathlib.Path(__file__).resolve().parent.parent
d={"format":"remapster-review-delta/1",
"summary":"The four maps fit together. Map 3 now draws the five daises and the nine sealed corridor ends as map 4 does, and its passages to maps 2 and 4 are still open and in line. Nothing new.",
"new":[],
"changes":[
{"id":"F001","status":"fixed","why":"Five circles stand on the five daises of the height map, with the class and radius of the three on map 4, clear of every ledge and wall."},
{"id":"F002","status":"fixed","why":"All nine ends show their floor and two paler side walls, as the six on map 4 do, and the halls' own walls run closed in front of them."}]}
(r/"out/review-delta.json").write_text(json.dumps(d,indent=1)+"\n")
