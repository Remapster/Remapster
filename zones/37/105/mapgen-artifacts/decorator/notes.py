import json
p="out/handoff.json"; h=json.load(open(p))
h=[e for e in h if e["id"]!="south-beams"]
h.append({"id":"south-beams","for":["reviewer"],"applies_to":{"box":[800,1262,1248,1322]},
"text":"The south beam of each tower crosses the pale south panel and ends at the pale wall (wall-105, wall-205). It keeps its full strength on purpose: it is scenery that runs above the panel to the pylon at the platform, and the three beams of a tower are one kind of thing, drawn alike. Only the panel's outer wall is pale. Note that reachable.geojson counts the west panel as reached by foot; the 3D view shows solid pillars on both sides of it, so the pale wall looks right."})
json.dump(h,open(p,"w"),indent=2); open(p,"a").write("\n")
