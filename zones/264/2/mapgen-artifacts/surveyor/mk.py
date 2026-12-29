import json,sys
above=float(sys.argv[1]); nf=int(sys.argv[2])
import subprocess,re
o=subprocess.run(['./mg','extract','meshes','264/2','--trim','none','--name','^yok_(ro|wl)_','--ids'],capture_output=True,text=True).stdout
ids=json.loads(o[o.index('['):o.rindex(']')+1])
ids.remove('0:187')
ops=[{"op":"cut","above":above,"why":"tree crowns, trunks and arching roots over the forest floor"},
{"op":"keep","ids":ids,"why":"the ground itself, paths and banks: the cut would take the bank tops away in ragged patches"}]
if nf: ops.append({"op":"notfloor","box":[186,205,316,303],"h":[4.5,40],"why":"tops of the banks, 6 to 10 yalms over the paths, with the roots and logs on them: doors stand only on the paths, and no stairs, path or bridge leads up"})
json.dump({"format":"remapster-trim/2","trims":[{"name":"forest","why":"the forest paths and clearings between their banks","target":[{"source":"main","level":0}],"ops":ops}]},open('out/trim.json','w'),indent=1)
t=json.load(open('out/trim.json')); o=t['trims'][0]['ops']
o.insert(2,{"op":"keep","ids":["0:187"],"box":[247.0,286,251,302.5],"why":"the bank behind the hollow tree; the trunk is the same object and is cut, since the path goes inside it"})
o.insert(3,{"op":"keep","ids":["0:187"],"box":[235,286,251,289.4],"why":"the bank north of the hollow tree"})
o.insert(4,{"op":"keep","ids":["0:187"],"box":[235,298.8,251,302.5],"why":"the bank south of the hollow tree"})
json.dump(t,open('out/trim.json','w'),indent=1)
if nf:
    n=o.pop(); w=n["why"]
    B=[([186,205,316,286],4.5,w),([186,286,238,303],4.5,"the same banks, west of the hollow tree"),([238,286,251,290.6],4.5,"the same bank, north of the hollow tree"),([238,298.4,251,303],4.5,"the same bank, south of the hollow tree"),([247,290.6,251,298.4],4.5,"the same bank, behind the hollow tree"),([238,290.6,247,298.4],10,"the trunk of the hollow tree; the floor inside it climbs to 9 yalms at the back and stays floor")]
    o+= [{"op":"notfloor","box":b,"h":[h,40],"why":x} for b,h,x in B]
    json.dump(t,open('out/trim.json','w'),indent=1)
