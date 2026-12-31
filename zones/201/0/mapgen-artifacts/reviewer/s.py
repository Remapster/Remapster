import json
p='out/review-delta.json'; d=json.load(open(p))
d["summary"]="The cave reads well: one wide tunnel from Cape Teriggan to the hall, a closed rim, an open and named exit, and plain ground. One thing is missing: the ledge of a rock shelf at the west wall of the tunnel, up to 1.5 yalm high (F-9, F-10)."
json.dump(d,open(p,'w'),indent=1)
