import json
p='out/review-delta.json';d=json.load(open(p))
d['summary']="The map follows the game map's plan and adds the two chambers and the round room from the data. Walls join, the ways are open, the exit and its label stand where the game map has them. Only the tower's name under the title is missing, which is for the editors."
d['coverage'].update({
"H-8":"ring, pillars and stairs clean; stairs open onto the ring's west side; _5eg is a device stone, no doorway; _5e1 opens at about corridor width, the stubs are too short to show; the undrawn sides of the platform steps are 2.5 px long",
"H-9":"south chamber closed and joined, open to the ring through _5e2; _5eh and _5ei are device stones, no doorways",
"I-9":"ring corner and platform clean; _5ej is a device stone, no doorway",
"H-7":"north chamber closed and joined, open to the ring; platform with its two sides, front open for the steps; _5ef is a device stone, no doorway",
"J-8":"round room open to the corridor, dome whole; _5ec is a small slot in the round room's east wall, seen in 3D, and no doorway, so the closed wall is right"})
d['new']=[{"role":"compose","cell":"H-2","box":[890,192,1160,240],"ids":["title.line"],"severity":"low","category":"missing",
"title":"The tower's name is not under the title",
"text":"The game map prints ~Marguerite Tower~ under its title. The finished map has Map #3 there (title.line), and the tower's name is nowhere on it. Right would be Marguerite Tower as the line under the title, instead of or beside the number, if the editors want it. See the decorator's handoff tower-name-in-title."}]
json.dump(d,open(p,'w'),indent=1)
open('out/report.md','w').write("""# Review r0, map 194/3

One low finding, for `compose`: the tower's name, Marguerite Tower, is missing under the title.

Unsure of:

- The room at I-8 and the round room look cut off from the ring. The way in is a false wall (_5e3) below the entrance stairs, and the corridor behind it lies exactly under them, so the drawing cannot show it. R-07 allows no label, as neither the game map nor a remark names the door. The editors may want a note there.
- The false walls _5e1 and _5e2 are 4.5 yalm wide in a corridor of 7.5. On the map they look as wide as the corridor (R-06). The difference is about 2 px on each side, so I did not raise it.
- The cross hall north of the exit stairs is floor in the data, past the zone line. It is left out, as on the game map. The data does not say whether players ever stand there.
""")
