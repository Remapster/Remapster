import json
json.dump({"format":"remapster-review-delta/1","summary":"Both open findings are fixed on 54/2. Its coast and sea now fade out where the data ends, in the north as in the south, and no tunnel of another map lies in the sea. The shore of 54/3 and the passage to 54/6 are unchanged. Nothing new.","new":[],"changes":[
{"id":"F010","status":"fixed","why":"coast.north-west fades out at about (742, 560) and coast.north-east at about (1412, 598), and the sea fades with them. The coast beside the reef has not moved, and the tunnels of 54/1 and 54/3 lie on paper. No duplicate of F009: that one was about pale lines, this one about where the coast ends, and the lines that are left keep their full strength."},
{"id":"F011","status":"fixed","why":"The assumed line between the headland and the reef is gone. With the floors of the other maps laid over it, the tunnels of 54/3 and 54/9 lie clear of the sea. That the north side of the headland ends at x 400 is fine, as no data shows water there. Headland, cove and south point still follow 54/3. No duplicate of F008, which was about the cove, nor of F009."}]},open('out/review-delta.json','w'),indent=1)
open('out/report.md','w').write("""# Zone review of 54, r1

Only 54/2 has changed. I looked at it whole beside the game map, closer at the changed coast, beside 54/3, and with the floors of all other maps laid over it. F010 and F011 are fixed. Nothing is new and nothing is open.

F010 and F011 are no duplicates of F008 and F009. F009 was about pale lines and F008 about the cove of 54/3; both stay fixed.

## What I am unsure of

- **The northern coast of 54/2.** The remark assumed-coast names only the south. The north now fades out for the same reason. If the editors want the long coast back, it was a choice of mine to ask for this.
- **Two waters on 54/2.** The sea is now in two parts with paper between them, in the west and round the reef. No data shows what lies there, so paper is the honest answer, but it looks different from before.
- **A faint edge in the water** at about (634, 1040-1078) on 54/2, where the sea ends at the tip of coast.reef-west. It shows only zoomed in, so I raised nothing.
- **Solid and dashed sides of passages** still differ between some maps, such as 54/2 and 54/6. All are open and in line.
- **Dead ends** on 54/5, 54/6, 54/9 and 54/10 are closed on the game map too. A warp there would not be in passages.json.
""")
