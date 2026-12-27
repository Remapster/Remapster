import json
p='out/handoff.json'
d=[e for e in json.load(open(p)) if e['id']!='cave-rocks-left-out']
d.append({"id":"pit-rims-no-arrow","for":["reviewer"],"text":"The rims of the two sand bowls at E-11 and M-9 have no red arrow: each is drawn open where the slope is gentler, so the ledge is not the only way in or out, and the trap floor inside gets none (E-09, R-07)."})
json.dump(d,open(p,'w'),indent=2)
p='out/report.md'
s=open(p).read()
s=s.replace("# Quicksand Caves, map 208/2, r0\n\nThere were no remarks and no findings.\n","""# Quicksand Caves, map 208/2, r1

There were no remarks and no findings for the decorator in r0 or r1.

## r1
The floorplan now has the rims of the two sand bowls, seven rocks, and solid walls past the exits. The labels and arrows are still clear of every line, so they stay as they were. The rims get no red arrow: each is open where the slope is gentler.
""")
s=s.replace("- **Rocks in the caves**: the game map draws none.\n","")
s=s.replace("- Whether the editors want the loose rocks in the caves. They are real obstacles, but small.\n","- The red arrow at the rims of the sand bowls: I took the gaps in the ledges as the way back up from the cartographer's note, and did not measure the slope there.\n")
s=s.replace("compose makes it, not the decor.","It is not from the decor; F002 has it, for compose.")
open(p,'w').write(s)
