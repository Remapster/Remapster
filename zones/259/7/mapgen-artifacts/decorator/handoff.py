import json
p='out/handoff.json'; h=json.load(open(p))
e=next(x for x in h if x['id']=='basins-water')
e['text']="The basins have the river colour (rm-f-water), as they are waterways; the game map shows them green. The data has no water surface there, the game map decides. By the cartographer's remark channels-run-on-beside-the-ways the water now goes on through the 28 strips beside the walkways, though the game map leaves them dry. All of it is one shape, water.basins, in the area walkways, so that no seam shows where a strip meets a basin; it runs under the walkways, and compose lays the floor over it."
json.dump(h,open(p,'w'),indent=2,ensure_ascii=False); open(p,'a').write('\n')
