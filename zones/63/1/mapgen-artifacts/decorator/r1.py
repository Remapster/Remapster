import json
h=json.load(open('out/handoff.json'))
h[0]['text']="The game map draws no lava pools. The six small pools have only a thin edge from the decorator, because the data has level ground over them. The two round pools each have a small free-standing rock, a plain outline filled with paper. The rocks in the three big pools are hall floor, so nothing of mine lies on them. The pools have no colour, because lava stays ochre (M-04)."
json.dump(h,open('out/handoff.json','w'),indent=1)
json.dump([{"id":"F002","reply":"fixed","text":"The new ledges run along the edges of the three rocks and leave their necks open, so I took the three shapes out. The hall floor shows there and the edge has one line. rock.pool-s and rock.pool-e stay.","changed":["rock.pool-ne","rock.pool-se","rock.pool-w"]}],open('out/replies.json','w'),indent=1)
r=open('out/report.md').read()
r=r.replace("round r0","round r1").replace("There were no remarks and no findings to answer.","There were no remarks.\n\n- **F002:** fixed. The rocks in the three big pools are hall floor, so their shapes are out; the cartographer's ledges now draw their edges.")
r=r.replace("and rocks in the five larger ones, traced","and a small rock in each of the two round ones, traced")
open('out/report.md','w').write(r)
