import json
for h in (-28.5,-28,-27.5,-27,-26.5,-26,-25):
  for c in (3,1.5):
    json.dump({"format":"remapster-trim/2","trims":[{"name":"cave","why":"x","target":[{"source":"main"}],"ops":[{"op":"notfloor","box":[225,203,275,306],"h":[h,-15],"why":"x"},{"op":"cut","above":c,"why":"x"}]}]},open(f"scratch/n{-h}_{c}.json","w"))
