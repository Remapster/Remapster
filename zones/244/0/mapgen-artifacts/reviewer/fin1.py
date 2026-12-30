import json
p="out/review-delta.json";d=json.load(open(p))
d["changes"]=[
{"id":"F008","status":"fixed","why":"wall-8 closes the alley from hall to hall at the barrier, as on the game map; the floor behind stays and its end wall wall-7 is at half strength"},
{"id":"F009","status":"fixed","why":"the gold reaches the court wall on three sides and hides the strip nobody reaches. It is a few px larger than the corners I gave, which is better: the game map has one line there, and no sliver of floor is left"}]
json.dump(d,open(p,"w"),indent=1,ensure_ascii=False)
p="out/report.md";s=open(p).read()
i=s.index("## Routes")
s="""# Review r1, map 244/0 Upper Jeuno

F008 (east alley) and F009 (gold of M & P's Market) are fixed. There are no new findings, and none is open.

The ticket's point is met: Artisan Bridge has the type place, turned 60 degrees along the street. Looked at in r0 at zoom 16, no letter touches a wall or the grid line at x 960. What `labels` reports are the corners of the text box. Nothing there changed since.

"""+s[i:]
for a,b in [
("The strip round the shop looks like a way but is out of reach: raised.","The strip round the shop, which nobody reaches, is under the gold now (F009, fixed)."),
("looks open, but a rope barrier closes it: raised.","ends at a wall line where the rope barrier stands; the part behind it is paler (F008, fixed)."),
("so I raised it. I have not tried it in the game.","so I raised it, and it is closed now. Nobody has tried it in the game."),
("- Market: the corners I give for the gold are read off the game map, to about 2 px.\n",""),
("- Checks: the six islands of `reach`","- East alley: the last 4 px or so of the paler end wall, at the southern hall, are still dark. Too small to raise.\n- Checks: the seventh island of `reach` is the closed end of the alley, meant (handoff alley-barrier). The other six islands")]:
    assert a in s,a
    s=s.replace(a,b)
open(p,"w").write(s)
