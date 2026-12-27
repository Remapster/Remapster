import json
t=json.load(open('out/trim.json'))
a,p=t['trims']
a['ops'][3:]=[{"op":"cut","h":-24.5,"box":[242,245.4,254,250.5],"why":"the roof over the south end of the west cave"},
{"op":"cut","h":-24.5,"box":[291,229.5,303,234.6],"why":"the roof over the north end of the east cave"}]
p['ops'][0]['box']=[242,208,303,272]
p['ops'][2]['box'][0]=285.7
json.dump(t,open('out/trim.json','w'),indent=1)
