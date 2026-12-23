import json,sys
a=float(sys.argv[1]); p='out/trim.json'
ex={"source":"main","box":[273.8,241.2,283.2,261.2]}
cut={"op":"cut","above":a,"why":"wall tops, arches and vaults over the halls and passages"}
ten={"op":"drop","names":["el_ten00","el_ten00j"],"why":"ceiling slabs of the halls and rooms, left over the pits where there is no floor to cut from"}
sl=[{"op":"drop","box":[253.5,234,258.5,238.6],"h":[-4,1],"why":"ceiling piece over the pit of the north hall"},
    {"op":"drop","box":[234,253.5,238.6,258.5],"h":[-4,1],"why":"ceiling piece over the pit of the west hall"}]
d={"format":"remapster-trim/1","layers":[
{"name":"halls","why":"the one storey of this map: the halls and rooms round the lift, the passage to Beaucedine Glacier, and the staircase of the east hall","target":[{"source":"main"}],"exclude":[{**ex,"h":[-16.4,-14.8]}],
"ops":[cut,ten,{"op":"keep","names":["el_h_sco00"],"why":"the staircase of the east hall, its landing and parapets: the way up to 9/5"}]},
{"name":"under-stairs","why":"the same storey with the staircase of the east hall taken away: the hall's floor goes on under the landing and the upper flight","target":[{"source":"main"}],"exclude":[{**ex,"h":[-15.9,5]}],
"ops":[cut,ten,{"op":"drop","names":["el_h_sco00"],"why":"the staircase and its landing, shown on halls"}]}]}
json.dump(d,open(p,'w'),indent=1)
