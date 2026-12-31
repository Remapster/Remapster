import json
p='out/review-delta.json'
d=json.load(open(p))
d['summary']="The three teleporter platforms are now the stencil of the Remnants, at the places and in the size the remark asks, and the old shapes are gone. Halls, chambers, necks, columns and stairs match the data and the game map. I found no fault."
d['remarks']={"decorator:platform-stencil":"followed"}
d['new']=[];d['changes']=[]
json.dump(d,open(p,'w'),indent=1)
