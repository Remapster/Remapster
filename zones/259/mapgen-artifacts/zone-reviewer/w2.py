import json
ch=[('F017','the end past the stairs is open between y 887 and 905, and the floor runs on and fades as on maps 2, 5 and 15. Not a duplicate of F003: that one was the missing chamber, this one the wall behind its stairs'),
('F018','past both gates the sides are dashed now, as on the other maps'),
('F019','past all three gates the sides are dashed now, as on the other maps')]
json.dump({"format":"remapster-review-delta/1","summary":"The 15 maps fit together. All passages line up and are open on both sides, and gates, water, stairs and halls look the same on every map. Nothing is open.","new":[],"changes":[{"id":a,"status":"fixed","why":b} for a,b in ch]},open('out/review-delta.json','w'),indent=1)
s=open('out/report.md').read()
i=s.index('## Unsure')
open('out/report.md','w').write('''# Zone review r2 of 259, Rala Waterways [U]

Maps 1, 3 and 10 changed. Their last three findings are fixed, and there is no new one. No wall line crosses a passage on any map.

F017 is no duplicate of F003: F003 was the chamber missing from map 3, F017 the wall behind its stairs. Both are fixed, so F003 stays closed.

'''+s[i:])
