import json
p='out/review-delta.json'; d=json.load(open(p))
d["coverage"]["J-15"]="south tip of the islet, sea fading south; clean"
d["coverage"]["E-13"]+="; the name Mamook keeps about 5 px from wall-404, enough"
d["summary"]="The one thing asked for in this run is done: a red one-way arrow stands across ledge-1 at the Mamook clearing and points north. The ways are open and read well, and no new fault was found. The four low findings are unchanged and stay open."
d["remarks"]={"decorator:mamook-clearing-drop":"followed"}
w="Looked at the spot again: unchanged. The decorator held it back because mamook-clearing-drop allows no other change in this correction, which is a good reason to wait, and it agrees with the finding. Open for a later round. "
d["changes"]=[
{"id":"F015","status":"open","why":w+"The leader still lies along the middle of the dashed way."},
{"id":"F016","status":"open","why":w+"The leader still passes the last letter and ends in a hook."},
{"id":"F017","status":"open","why":w+"The leader still runs down close beside the west wall of the hollow."},
{"id":"F018","status":"open","why":"Looked at all four ponds again: the thin rim of floor behind them is unchanged. The cartographer did not run, and mamook-clearing-drop allows no other change in this correction. Open for a later round."}]
json.dump(d,open(p,"w"),indent=1,ensure_ascii=False)
