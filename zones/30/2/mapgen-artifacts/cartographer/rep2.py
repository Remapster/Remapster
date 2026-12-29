import json
json.dump([{"id":"F006","reply":"fixed","text":"The points of the second part of floor-6 run the other way round now, so the mound is cut out and shows bare paper inside wall-25. The wall is unchanged. floor-5, the only other floor with a second part, was right already.","changed":["floor-6"]}],open('out/replies.json','w'),indent=1)
r=open('out/report.md').read().split('\n## Round r2')[0].rstrip()
open('out/report.md','w').write(r+'\n\n## Round r2\n- F006: the mound at F-10 is cut out of the floor and shows bare paper. In the earlier rounds it was filled as floor by mistake.\n')
