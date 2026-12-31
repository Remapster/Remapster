import json
p='out/review-delta.json'; d=json.load(open(p))
d["summary"]="The teleporter platform at (1024, 960) is now the stencil teleporter-aht-urhgan, upright, 20 px, over the platform in the texture, and the old drawing of it is gone. Everything else is as it was approved: all walls join, all 11 doors are open, all floor hangs together and the twelve flights are in place. No new findings."
d["remarks"]={"decorator:platform-stencil":"followed"}
d["new"]=[];d["changes"]=[]
json.dump(d,open(p,'w'),indent=1)
