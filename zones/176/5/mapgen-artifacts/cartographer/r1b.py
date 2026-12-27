import json
p='out/handoff.json'; h=json.load(open(p))
h=[e for e in h if e['id']!='tunnel-steps-island']
h.append({"id":"tunnel-steps-island","for":["decorator","reviewer"],"meant":True,"text":"The floor between the ledges is shut off on the drawing because the steps cross the whole way. People coming from the north drop down through it, so it is reached and no mistake.","applies_to":{"box":[1008,1070,1085,1144]}})
json.dump(h,open(p,'w'),indent=1)
json.dump([
{"id":"F001","reply":"fixed","text":"You are right: my reason was wrong. I had read single height lines, where a step spread over two px does not show. ledge-2 now ends on wall-t78e15 at (1041, 1101), ledge-4 on wall-tefec8 at (1043, 1143), and ledge-1 goes on to (1071, 1084). I have no proof that people walk up at any of these ends. I also lengthened ledge-3, which you said can stay, to (1029, 1112): from x 1030 to 1036 the ground drops about 1.7 yalm within 2 px (-6.4 to -8.1 at x 1030). West of about x 1026 it is a steep slope. The handoff tunnel-ledges now says that the lines cross the way. reach therefore reports the floor between them as an island; tunnel-steps-island marks it as meant.","changed":["ledge-1","ledge-2","ledge-3","ledge-4"]},
{"id":"F003","reply":"fixed","text":"The shelf has two ledges along the traced line wall-ta100d: from the east wall at (786, 1173) to (779, 1189), and from (785, 1202) to the wall at (815, 1200). The slope between them is open. The narrower banks have no line. The handoff southwest-tunnel says so.","changed":["ledge-ta100d.1","ledge-ta100d.2"]}
],open('out/replies.json','w'),indent=1)
p='out/report.md'; s=open(p).read()
def r(a,b):
    global s
    assert a in s,a; s=s.replace(a,b)
r("# Report, map 176/5, round r0\n\nFirst round: no remarks and no findings to answer.\n","""# Report, map 176/5, round r1

## Findings
- F001, fixed: ledge-1, ledge-2 and ledge-4 go on as far as their steps do. The reason I gave in r0, a slope at each open end, was wrong. ledge-3 had the same fault, so I lengthened it too, although the finding let it stay.
- F003, fixed: two ledges at the shelf in the bend of the southwest tunnel, open at the slope between them.
""")
r("- Four ledges in the tunnel at H-9, each open at one end where the ground slopes without a step.","- Four ledges in the tunnel at H-9, across the way from wall to wall.\n- Two ledges at the shelf in the bend of the southwest tunnel.")
r("- The low banks at the pools have no line. Some are up to 1.4 yalm high over short stretches.","- The narrow banks at the pools have no line. Some are over 1 yalm high along short stretches.")
i=s.index("- The four ledges: that people"); j=s.index("\n",i)
s=s[:i]+"- The four ledges: the steps are 1.1 to 2 yalm high, more than the climb of 1 yalm. Whether people can get back up in the game, say on the steep ground beside the east wall at ledge-1, I cannot tell from the data."+s[j:]
i=s.index("- The checks still list")
s=s[:i]+"- The checks still list two near gaps, at the ends of ledge-1 and ledge-3 where the step turns into steep ground (compose closes them), and some short drops at the banks and rock edges. I left these as they are.\n"
open(p,'w').write(s)
