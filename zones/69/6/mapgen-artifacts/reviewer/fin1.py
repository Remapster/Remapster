import json
p='out/review-delta.json';d=json.load(open(p));c=d['coverage']
d['summary']="The big cave now shows its seven solid rocks and the whole rock spur, and the red arrow there runs clear between two of them. All ways and passages are open, the arrow at the end of the passage in J-9 is still there, and no new fault was found."
c['I-9']="As before: the south end of the big cave and the tunnels west and east are open; the lines join."
c['J-9']="As before: the passage to 69/4 is open and its small red arrow points out along the way; the lines flagged at _1xl are the tunnel's sides."
d['changes']=[
{"id":"F002","status":"fixed","why":"wall-3 to wall-9 each close round the steep part of one rock in the height map, with bare paper inside and no mark. The floor between them and to the cave wall is open."},
{"id":"F003","status":"fixed","why":"wall-t40790 runs round the spur to x 1032, as in the height map; the way south of it stays open."},
{"id":"F004","status":"fixed","why":"drop-big-cave has size 0.6, crosses the ledge at y 1023 and ends at x 1133 with floor to wall-7, wall-9 and the ice pillar. It is no duplicate of F001: that one was about how the ice pillars are drawn, this one about the arrow's head on a rock."}]
json.dump(d,open(p,'w'),indent=1,ensure_ascii=False)
r=open('previous/r0/out/report.md').read() if __import__('os').path.exists('previous/r0/out/report.md') else open('out/report.md').read()
i=r.index('## Routes')
r='''# Report, review r1 of map 69/6, regeneration ticket #898

F002, F003 and F004 are fixed, and there is no new finding. F004 is a point of its own and no duplicate of F001. The remark drop-behind-passage-j9 is still followed.

'''+r[i:]
def s(a,b):
    global r
    assert a in r,a; r=r.replace(a,b)
s("Clear; the rocks there are missing: raised.","Clear; the rocks there are drawn now (F002), with ways between them. Walked again.")
s("The arrow says down only; its head lies on a rock: raised. The spur in H-8 is short: raised.","The arrow says down only and leads between two rocks (F004). The spur in H-8 is whole (F003), and the way south of it is narrow but open. Walked again.")
s("- **The rocks**: earlier reviews did not raise them; the rule W-08 for free rocks is of 2026-12-30, after the last drawing. Three of the seven are 8 to 10 px across, right at the rule's \"about 10 px\".","- **The rocks**: three of the seven are 8 to 10 px across, right at the \"about 10 px\" of W-08.")
open('out/report.md','w').write(r)
