import json
p='out/review-delta.json'; d=json.load(open(p))
d['summary']="The map is ready for the editors: no finding is left open. The islet's exit to Mamook has its red arrow, and the bush by the northern mountain stands clear of it. The bushes were scattered anew in this round and touch no wall, way or name. Only a try in the game can settle which way the islet's Mamook exit works."
d['remarks']={}; d['new']=[]
d['changes']=[
{"id":"F004","status":"fixed","why":"one-way-mamook crosses the tunnel's mouth at about (893,784) and points east into the tunnel, as the brief's table says. It is small but readable, and the way stays legible. Not a duplicate of F002, which was about hills in place of woods. The direction itself is not proved; it is in the report for the editors."},
{"id":"F005","status":"fixed","why":"The bush of thicket-m-5 is smaller and stands between the arrow to Jade Sepulcher and mountain-1, clear of both. Not a duplicate of F002: that one was about the kind of symbol, this one about the place of a single bush."}]
json.dump(d,open(p,'w'),indent=1,ensure_ascii=False)
s=open('out/report.md').read()
i=s.index('## Routes')
s="""# Review of 52/2, Bhaflau Thickets, regeneration run, r1

F004 (red arrow at the islet's exit to Mamook) and F005 (bush in the northern mountain) are fixed. No new finding, and none is open. Neither was a duplicate of F002, which was about hills in place of woods. The four remarks of this run are still followed, and the ticket's bushes are on the map.

"""+s[i:]
s=s.replace("Open all the way; raised the missing red arrow at the Mamook end.","Open all the way; the red arrow at the Mamook end now says that people only leave there (F004).")
s=s.replace("z1ga: the brief says people only leave here.","z1ga: the red arrow follows the brief, which says people only leave here.")
s=s.replace("may mean the opposite. Somebody should try it in the game.","may mean the opposite. Somebody should try it in the game. If people only arrive, the red arrow turns west and the brown one goes.")
open('out/report.md','w').write(s)
