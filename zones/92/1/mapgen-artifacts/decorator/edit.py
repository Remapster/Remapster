import json
h=[e for e in json.load(open('out/handoff.json')) if e['id'] not in('rocks-in-basins','stair-ne-touches-way')]
json.dump(h,open('out/handoff.json','w'),indent=1)
json.dump([{"id":"F004","reply":"fixed","text":"Right. All four rocks are gone and the basin floor is plain. Their handoff rocks-in-basins is withdrawn.","changed":["rock.basin-west","rock.basin-east","rock.pit","rock.north-court"]}],open('out/replies.json','w'),indent=1)
