import json
p="out/labels.json"
d=json.load(open(p))
open(p,"w").write(json.dumps(d,indent=2,ensure_ascii=False)+"\n")
