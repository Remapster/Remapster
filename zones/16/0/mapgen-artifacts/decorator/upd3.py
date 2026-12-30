p='out/report.md';t=open(p).read()
t=t.replace("""# Decorator, map 16/0, r1
""","""# Decorator, map 16/0, r2

## Round r2

The cartographer shortened two fences on the South-West Island (wall-34 and wall-65), so that the way near 834,1077 is open. They touch no decor and no label: decor.svg and labels.json are as after r0. The way was looked at in the preview.
""",1)
open(p,'w').write(t)
