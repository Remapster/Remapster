import json
sel=[([106,356,114.3,360],[-1,13]),([106,360,109.5,368],[-1,6.5]),([106.5,368,112,373.5],[3,14.5]),([112,370.5,115.5,374.4],[11,25]),([112,374.4,116,378.3],[11,25]),([186.5,372.4,194.5,379.5],[-10,7.5])]
S=[{"source":"main","level":0,"box":b,"h":h} for b,h in sel]
d={"format":"remapster-trim/2","trims":[
 {"name":"desert","why":"the open desert with its cliffs and oases, as seen from above; sand fills the ruin trenches of the original here",
  "target":[{"source":"main","level":0},{"source":"main","level":1}],"exclude":S,"ops":[]},
 {"name":"tunnels","why":"the two natural caves left under the desert, at C-11 to D-12 and at F-12; the ruin ways of the original are filled with sand here",
  "target":S,"ops":[
  {"op":"drop","names":["de_fl_*","de_mob_st*","de_mob_coi*","de_mob_coo1*","de_mob_coo2_*","de_mob_coo3*","de_mobhi*","de_hi*","de_sl*","de_moa*","de_oa*","de_koisi*","ga_*"],
   "why":"the desert land, its plants and the filled ruins; the desert trim shows them. de_mob_coo2b and de_tua are the caves and stay"},
  {"op":"cut","above":2,"why":"the ceilings of the caves, 4 to 6 over the floor in the middle and only 2 to 3 at their sides"}]}]}
json.dump(d,open('out/trim.json','w'),indent=1)
