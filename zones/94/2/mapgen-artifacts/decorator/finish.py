import json
p='out/handoff.json'; h=json.load(open(p))
for e in h:
    if e['id']=='river-name':
        e['applies_to']={'box':[1520,480,1552,640]}
        e['text']="Blacktea River lies on the river, on one line and turned 90 degrees, where the remark river-name-on-water puts it. That differs on purpose from water-names.json and from the game map, which prints it beside the river's south end. The horizontal grid line y=576 runs between its two words; turned text only has to keep clear of the vertical ones (N-05)."
h.append({"id":"pond-green","for":["reviewer"],"meant":True,"applies_to":{"box":[776,440,1626,1306]},
"text":"The pond and the Blacktea River have the greener pond colour (rm-f-pond), as the remark pond-green-water asks. It goes before S-03 and before finding F005, which had asked for the lake colour. The remark says that 94/1 turns green as well; that map cannot be seen from here."})
json.dump(h,open(p,'w'),indent=2,ensure_ascii=False)
p='out/report.md'; s=open(p).read()
def r(a,b):
    global s
    assert s.count(a)==1,a
    s=s.replace(a,b)
i=s.index("Two remarks were new"); j=s.index("## Drawn in the earlier run")
s=s[:i]+"""Two remarks were new; no findings were open. Only the colour of the water and the place of the river's name changed; all else is as it was.

## Remarks
- pond-green-water: done. The pond and the Blacktea River have the greener pond colour; shapes and edges are unchanged.
- river-name-on-water: done. Blacktea River lies on the river, on one line, turned to read downwards, at the place the remark gives. Type and wording are unchanged.
- west-gate-one-way: done in the last run and kept. The red arrow runs out through the west gate, from the road to the street.
- south-gate-one-way: done in the last run and kept. The red arrow runs north through the south gate, from the road to the street.

"""+s[j:]
r("## Drawn in the earlier run","## Drawn in earlier runs")
r(", both in the lake and river colour.",", both in the pond colour since this run.")
r("- Blacktea River stands about 145 px below the river's true end. A place beside the water would read better, but the position was given.\n","- The pond colour should match 94/1. The remark says that map turns green too; it cannot be checked from here.\n")
r("- F005: the lake has the lake colour, as on 94/1.","- F005: the lake got the lake colour, as on 94/1. The remark pond-green-water has since replaced this.")
open(p,'w').write(s)
