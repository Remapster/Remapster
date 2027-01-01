import json
d={"format":"remapster-review-delta/1",
"summary":"The way out now has the right name, Beaucedine Glacier, with the same place, leader and dot. Nothing else in the drawing changed. Only the editors' question on the three hollows is left open.",
"remarks":{},
"coverage":{
"H-9":"Unchanged. The hollow is still brown, F004, which waits for the editors; ledges and ramp are clean.",
"E-11":"Unchanged. wall-20 closes the way at the rocks; only the original's pale far cliffs beside it.",
"F-11":"The leader starts in the middle of the way, crosses one wall and runs clear of the pale cliff down to the name.",
"G-11":"The end of the name reaches in below, on empty paper; the low ground's wall is closed and clean.",
"H-11":"Unchanged. wall-23 closes the way at the trunk, nothing behind it.",
"F-12":"The name reads Beaucedine Glacier, on empty paper below the grid line, and its leader ends right above it."},
"new":[],
"changes":[
{"id":"F003","status":"fixed","why":"The label reads Beaucedine Glacier, the zone the way leads to by the brief. Type, place, leader and dot are as before, and the note cites the right exit."},
{"id":"F004","status":"open","why":"The three hollows are still brown, as on the original. It is for the editors to decide, for 111/0 and this map together; no role was to change it."}]}
json.dump(d,open("out/review-delta.json","w"),indent=1,ensure_ascii=False)
p="out/report.md";s=open(p).read()
i=s.index("The three ways through rock")
s="""# Review r1, 134/0 Dynamis - Beaucedine

No new finding. One is fixed, one waits for the editors.

- F003, fixed: the name at the way out (F-12) now reads "Beaucedine Glacier".
- F004, open, for the editors (`data`, does not send the map back): the three hollows in H-9, J-7 and G-10 are brown pits, as on the original, but the brief has deep water in them.

"""+s[i:]
a="The leader in F-11 points to the way out, but with the wrong name: raised."
assert a in s
s=s.replace(a,"The leader in F-11 joins the way out to its name, Beaucedine Glacier (walked again in r1).")
s=s.replace("reads as a dry pit: raised.","reads as a dry pit: F004.")
open(p,"w").write(s)
