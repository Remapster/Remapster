import json
p="out/handoff.json"; h=json.load(open(p))
h=[e for e in h if e["id"]!="dark-stubs-south-crossing"]
h.append({"applies_to":{"box":[1134,686,1300,1368]},"for":["reviewer"],"id":"rocks-beside-closing-lines",
"text":"The rocks at the four closed ways stand clear of the new wall lines. At (1280, 812) and (1152, 1335) they lie behind the line, on the unreached side; at (1280, 700) and (1280, 1345) before it, where people get some way into the heap. Some are moved up to 4 px from the heap of the data for this."})
json.dump(h,open(p,"w"),indent=2); open(p,"a").write("\n")
p="out/report.md"; r=open(p).read()
a=r.index("No remarks and no findings were open."); b=r.index("## Drawn")
r=r[:a]+"""No remarks and no findings were open for the decorator. The run is for a regeneration ticket.

## Changed in this run
- The floorplan now has a wall line across each of the four ways closed by rubble. The rocks there lay on the line at (1280, 812) and close to it at (1152, 1330), so they moved behind it. At (1280, 700) and (1280, 1345) they stay before the line; a few were made a little smaller, so that no rock touches a wall or another rock.
- The fallen slab at (815, 832) is as it was, with no line.
- The dark stubs at the south crossing (F001) are gone in the preview. The note about them is out of `handoff.json`.
- The low platform in the great hall has lost its line (F003). Its two short stairs stay and show the step.
- Labels, other stairs, small shapes and furniture are unchanged.

"""+r[b:]
r="\n".join(l for l in r.split("\n") if not l.startswith("- Two dark stubs"))
r=r.replace("simplified and moved a few px, to keep the dashed lines of the low ways clear.","simplified and moved a few px, to keep the wall lines and the dashed lines clear.")
open(p,"w").write(r)
