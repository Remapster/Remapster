import json
p='out/handoff.json'; h=json.load(open(p))
h=[e for e in h if e['id'] not in('south-corridor-door','root')]
b=["decorator","reviewer"]
h+=[{"id":"lift-shaft","for":b,"applies_to":{"box":[811,1239,981,1490]},"text":"The south corridor ends at the edge of an open lift shaft (remark lift-shaft-pit). The shaft is wall-2, one closed square with data-pit; compose fills it brown. Its north edge closes the corridor at y 1330, so svgq doors calls _pmg shut: that is meant. The short way past the end (floor-23) is gone, which replaces what F001 asked for. No lift, platform, name or arrow there."},
{"id":"root-outline","for":b,"applies_to":{"box":[1074,884,1102,912]},"text":"The great root in the northwest round chamber is now wall-1, a closed natural outline with bare paper inside and the floor taken out (remark root-outline). It replaces what F003 and F004 asked for. Decorator: take out your own outline great-root if it is still in the decor, or the root is drawn twice. It is no hole and no pit."},
{"id":"hall-piers","for":b,"applies_to":{"box":[941,1064,1044,1169]},"text":"The four shallow points in the walls of the square hall are solid piers (remark wall-blocks-in-halls). The game map does not draw them. The doorways are unchanged."}]
json.dump(h,open(p,'w'),indent=2,ensure_ascii=False); open(p,'a').write('\n')
