import json
p='scratch/build.py'; s=open(p).read()
for a,b in [("1031,830 1034,800 1037,768 1038,736'))","1031,830 1032,818'))\nTHIN=[pts('1032,818 1034,800 1037,768 1038,736'),pts('1133,736 1133,768 1132,784 1128,800 1127,818')]"),
 ("pts('1133,736 1133,768 1132,784 1128,800 1127,822","pts('1127,818 1127,822"),
 ("o=head+'\\n'","for p in THIN: add('hills','walls','rm-s-detail',p)\no=head+'\\n'")]:
    assert s.count(a)==1,a; s=s.replace(a,b)
open(p,'w').write(s)
p='out/handoff.json'; s=open(p).read()
a="They end at y 736, level with the end of the drawn road."; assert a in s
s=s.replace(a,"North of y 818, where the road starts to fade, they go on as thin lines to y 736, like the road's own sides.")
open(p,'w').write(s)
