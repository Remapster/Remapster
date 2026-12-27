import json
h=json.load(open('out/handoff.json'))
for e in h:
    if e['id']=='channel-water-unsure':
        e['id']='channels-dry'; e['for']=['reviewer']
        e['text']="The two channels have no water, though the brief's water table lists them: they are dry, with a bare earth bottom at the height of the data's water (F006). The floor runs on through them, and the six fire bowls stand in them."
    if e['id']=='beyond-game-map-decor':
        e['text']=e['text'].replace('The channels, fire bowls and statue come','The fire bowls and the statue come')
json.dump(h,open('out/handoff.json','w'),indent=2)
json.dump([{"id":"F006","reply":"fixed","text":"Both water shapes are taken out. The six fire bowls stay, on the floor that now runs through the channels.","changed":["water.channel-west","water.channel-east"]}],open('out/replies.json','w'),indent=2)
p='out/report.md';s=open(p).read()
a="- Channels: the water now ends at y 814, with the floor's cut-out.\n"
b="- Channels: the data flags water, the 3D view shows dark, dry trenches. They stay water for now.\n"
assert a in s and b in s
s=s.replace(a,'').replace(b,'')+"\n## Round r1\n\n- F006: fixed. The water is gone from the two channels, which are dry. Their six fire bowls stay. The map now has no water.\n- The rest of the decor is unchanged. The floorplan changed only at the channels.\n"
open(p,'w').write(s)
