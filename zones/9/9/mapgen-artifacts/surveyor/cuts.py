import json,subprocess
t=json.load(open('out/trim.json'))
for o in [o for o in t['trims'][0]['ops'] if o['op']=='scenery']:
    op={"op":"cut","box":o['box'],"h":-5,"why":"takes "+o['why'].split(':')[0]+" off the picture: no floor of this map (surveyor:only-the-floor-players-reach)"}
    r=subprocess.run(['./mg','trim','9/9','add-op','halls',json.dumps(op)],capture_output=True,text=True); print(r.stdout[-10:],r.stderr[-300:])
