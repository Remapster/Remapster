import json
t=json.load(open('out/trim.json'));p,b=t['trims']
p['exclude'].append({"source":"main","box":[272,288,286,302.2],"h":[-10,-2.4]})
tree={"op":"drop","names":["_ju_w06_h","_ju_w07_h"],"why":"the trees and shrubs over the planted beds: the beds stay"}
p['ops'].append(tree);b['ops'].append(dict(tree))
b['ops'].append({"op":"drop","names":["dammy_01","dammy_03","dammy_05"],"why":"black boxes round rooms 431, 433 and 435 that lie on their floors; the rooms have their own"})
json.dump(t,open('out/trim.json','w'),indent=1)
