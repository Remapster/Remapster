p='out/report.md'; s=open(p).read()
s=s.replace("round r0","rounds r0 and r1",1)
a=s.index("I did not mark these halls"); b=s.index("## The trim\n")
s=s[:a]+"""I did not mark these halls `notfloor`: it is real floor, and that would only hide the gap from the count. Of the target floor that can show, the trim shows 97.9% (0.6777 of 0.6919); the rest is mostly under the overhanging walls of the ramp.

### Round r1: the same failure, checked again

`trim.json` is unchanged: no operation can show floor that has no surface. On scratch copies I left the four hall floors out of the count, to see what the rest does:

| `above` | trim | whole floor | passes |
|---|---|---|---|
| 2.5 (as it is) | 0.978 | 0.967 | no |
| 2 | 0.989 | 0.978 | no |
| 1.8 | 0.992 | 0.981 | yes |

So my r0 line that leaving the halls out would bring the share to about 98% was too good: the whole floor would reach 96.7%.

**To decide, for the coordinator or the editors:** either accept this cover as it is, or excuse the four hall floors by a remark or in the cover tool (it could count floor under a ceiling alone, with no surface of its own, as bare). If they are excused and the gate must pass, set `above` to 1.8. The price is worse wall lines: at 2 and 2.3 the preview had stray triangles and gaps on the ramp. I did not preview 1.8.

"""+s[b:]
open(p,'w').write(s)
