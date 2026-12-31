import json
t=json.load(open('out/trim.json'))
def w(n,ops):
    u=json.loads(json.dumps(t)); u['trims'][0]['ops']+=ops; json.dump(u,open(f'scratch/{n}.json','w'),indent=1)
w('keepice',[{"op":"keep","ids":["0:358"],"why":"the ice sheet"}])
w('dropun',[{"op":"drop","ids":["0:93","0:94","0:95","0:96","0:97"],"why":"cave bed under the ice"}])
w('dropall',[{"op":"drop","ids":["0:93","0:94","0:95","0:96","0:97","0:367","0:368","0:369","0:370","0:371","0:372","0:373","0:374","0:378"],"why":"all under the ice"}])
