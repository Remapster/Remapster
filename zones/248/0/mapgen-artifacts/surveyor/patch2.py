import json
t=json.load(open('out/trim.json'))
s=t['trims'][0]; o=s['ops']; keep=o.pop()
o+=[{"op":"cut","h":10.3,"box":[238,277,274.7,301.5],"why":"roof left over the two guild rooms (floor 7.3), where the cut above follows the head of the roof stairs"},
{"op":"cut","h":18.3,"box":[284.5,260.5,309.8,284.6],"why":"roof left over the inn's room (floor 15.3)"},
{"op":"cut","h":14.3,"box":[196.5,283,220.5,305.5],"why":"roof left over the Mayor's room (floor 11.3)"},
{"op":"scenery","box":[253,337.5,268.3,350.5],"h":[-1,7],"why":"cabin of the ferry at the pier: a ship, not on the game map"},keep]
json.dump(t,open('out/trim.json','w'),indent=1)
