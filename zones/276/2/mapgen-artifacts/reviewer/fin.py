import json
p='out/review-delta.json'; d=json.load(open(p))
d["summary"]="The central shaft is now a pit filled brown with one line, the corridor at I-8 ends on it, and Ra'Kaznar Turris has a leader and no arrow, as the remarks ask. Halls, corridors and doors match the data and the game map; all 87 cells were seen. No finding."
d["remarks"]={
"cartographer:central-shaft-pit":"followed: wall-9 is one closed line with data-pit, x 1014 to 1158, y 992 to 1136, filled brown with no floor inside; the corridor's floor and both walls end at x 1158 and nothing is drawn past it",
"decorator:central-shaft-label":"followed: no second outline of the square, no arrow; the name stands below it, and a straight leader ends in a dot at (1205, 1064), 46 px from (1159, 1064)",
"reviewer:central-shaft-pit":"followed: checked at I-8, H-8, H-9 and I-9 and not raised"}
d["new"]=[]; d["changes"]=[]
json.dump(d,open(p,'w'),indent=1)
