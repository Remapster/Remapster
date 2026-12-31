import json
p='out/review-delta.json'; d=json.load(open(p))
d["summary"]="The hollow in the east cliff is now a pond, as the ticket asks: pond colour up to its line, no brown, no floor inside. The name West Sarutabaruta [S] and its leader moved south to keep clear of it and read well. All else follows the game map and the earlier remarks, every way is open or shut as meant, and nothing new was found."
d["remarks"]={"cartographer:hollows-with-water":"followed"}
json.dump(d,open(p,"w"),indent=1,ensure_ascii=False)
