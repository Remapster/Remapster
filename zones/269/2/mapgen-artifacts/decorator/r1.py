import json
json.dump({"units":"px","labels":[{"id":"teleport.morimar","type":"door","anchor":{"map":[672,1153]},
 "label":{"text":"Morimar Basalt Fields","offset":[-90,-2.6],"align":"center","wrap":169},
 "note":"brief: table of exits, Morimar Basalt Fields (265), Teleport to; N-02, F003. Wrapped to stand close to the chamber; the game map prints no name here"}]},
 open('out/labels.json','w'),indent=2)
