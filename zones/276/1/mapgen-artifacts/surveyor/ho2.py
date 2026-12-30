import json
p='out/handoff.json'; h=json.load(open(p)); d={x['id']:x for x in h}
def r(i,a,b):
    assert a in d[i]['text'],(i,a); d[i]['text']=d[i]['text'].replace(a,b)
r('east-hall',' (P74 in the brief, at 463 to 472)',' (at 463 to 472)')
r('broken-bridges','is in the data since this run, as a shape','is in the data as a shape')
r('broken-bridges','(281, 266) and (309, 358).','(281, 266) and (309, 358). The one at (281, 266) is P75 in the brief\'s table of upper pieces: no bridge over other floor.')
w=d['missing-west-hall']; w['for'].append('decorator')
w['text']+=" This west way is the exit to Outer Ra'Kaznar: the brief now lists it at (279.5, 222), set by hand, 5 map units past the end of the floor and on the east side of the square. The data has no zone line there. The end of the corridor at x 285 is where the data stops, not a wall: leave it open."
json.dump(h,open(p,'w'),indent=2,ensure_ascii=False)
