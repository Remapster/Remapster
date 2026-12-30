p='out/report.md'
t=open(p).read()
t=t.replace('# Decorator, map 16/0, r2\n','''# Decorator, map 16/0, r0

## This run, round r0

There were no remarks and no findings for the decorator. The run is for the remark yard-fences-missing, which is the cartographer's: the missing pieces of fence on the South-West Island are now drawn (wall-91 to wall-106).

- Unchanged: decor.svg and labels.json. The new fences touch no decor and no label. The label, leader and decor checks are clean.
- Looked at: the whole preview, the South-West Island beside the texture map, the Spire and its exit beside the game map and the texture map, and all islands on the game map.
- The exit to Hall of Transferrence (F004) still has no name. That question is with the editors.

The sections below are from the run before this one.
''',1)
t=t.replace('## Round r2','## Earlier run, round r2').replace('## Round r1','## Earlier run, round r1').replace('## Round r0','## Earlier run, round r0')
open(p,'w').write(t)
p='out/handoff.json'
t=open(p).read()
assert 'before this run it stood' in t
t=t.replace('before this run it stood','before 2026-12-30 it stood')
open(p,'w').write(t)
