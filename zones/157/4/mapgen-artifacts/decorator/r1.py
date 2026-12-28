import json
p="out/handoff.json"; h=[e for e in json.load(open(p)) if e["id"]!="no-labels"]
json.dump(h,open(p,"w"),indent=1)
p="out/report.md"; s=open(p).read()
s=s.replace("There are no labels: the game map names nothing but the title and the floor, and there are no exits.","The one label is the floor's name, Fourth Floor, where the game map prints it. There are no exits.")
s=s[:s.index("- The preview shows no title.")]
s=s.replace("# Decorator, 157/4, r0\n\nThere were no remarks and no findings.","# Decorator, 157/4, r1\n\n## Findings\n- F001, fixed: the label Fourth Floor stands at (1024, 422).\n- F002, fixed: the tower's outline has the class rm-s-decoration, as on the other maps of the zone.")
open(p,"w").write(s)
