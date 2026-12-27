p="out/handoff.json";s=open(p).read()
a=s.index("They are most of the new ground");b=s.index("The trim removes none.")
s=s[:a]+"The table names craters in rows 2, 3, 9, 10, 12 to 14, 16, 17, 19 and 21 to 30. Yagudo walls and towers are the change in rows 6 to 8, 11, 15 and 20. Row 18 is a tree. Rows 31 and 32 name no object, and I did not look at them closely. "+s[b:]
open(p,"w").write(s)
import json;print([x["id"] for x in json.loads(s)])
