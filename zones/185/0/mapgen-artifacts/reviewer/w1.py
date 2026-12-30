import json
c={
"S1":"Manor room, name and leader gone; wall-17 closes the porch at the shut door. Forecourt, porch and steps stay, as the texture has them.",
"S2":"House room gone; the street wall runs straight past its door, behind the walkway.",
"S3":"Three house rooms gone; one unbroken wall behind the walkway, which keeps its edge as on the height map.",
"S4":"Tavern room, name and leader gone. wall-45 closes the balcony's back and meets both ends, as the original's new line there does.",
"S5":"wall-t223bb closes the Residential opening over its full width; no floor, name or arrow behind it.",
"S6":"House room gone; the wall runs on unbroken behind the walkway."}
json.dump({"format":"remapster-review-delta/1","summary":"in work","remarks":{},"coverage":c,"new":[],"changes":[]},open("out/review-delta.json","w"),indent=1)
