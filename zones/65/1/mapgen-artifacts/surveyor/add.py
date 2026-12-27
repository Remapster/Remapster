import json
p='out/trim.json';d=json.load(open(p));f=d['trims'][0]
boxes=[([176.5,261.5,186.5,274.5],'F-8'),([273,263,283.5,265.8],'I-8'),([287,268.3,289.8,279.3],'I-8'),([321.5,277.2,332.5,279.7],'J-9'),([335.3,284.2,337.7,295.3],'K-9')]
g={"name":"under-bridges","why":"the ground and creek banks under the footbridges, which the fort trim shows from above",
"target":[{"source":"main","box":b,"h":[-18,-8.5]} for b,_ in boxes],
"ops":[dict(f['ops'][0]),{"op":"drop","names":["hasi1_base","hasi3_base_h","hasi1_tesuri","_hasi1_kazari1","_hasi1_kazari2","hasi1_hasira","_hasi3_kazari"],"why":"the footbridges and the platform with their rails and posts; the fort trim keeps them"}]}
d['trims'].append(g);json.dump(d,open(p,'w'),indent=1)
