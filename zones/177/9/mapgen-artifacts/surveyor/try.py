import json
t=json.load(open('scratch/n2-3.json'));ops=t['trims'][0]['ops'];c=ops[0];nf=ops[1:]
def w(n,o): t['trims'][0]['ops']=o; json.dump(t,open(f'scratch/{n}.json','w'),indent=1)
A={**c,"above":2,"box":[205,170,308,304]};B={**c,"above":3,"box":[214,304,266,330]}
w('box',[A,B]+nf); C={**c,"above":2.5}; w('c25',[C]+nf); w('c225',[{**c,"above":2.25}]+nf)
