import json
p = 'out/review-delta.json'
d = json.load(open(p))
d["coverage"].update({
    "H-8": "ledge-1 alone marks the bank; it joins the wall at (1059, 1080) and runs out to a point at (1072, 1044), where the ground rises gently to the lower shelf. The upper bank has no line, as the ticket asks. The pillars wall-1, wall-2 and wall-4 are closed outlines with bare paper inside; all ways into the hall are open",
    "I-8": "the hall's east side and the mouth of the south-east tunnel are open, the walls join, and the pillar wall-3 stands clear of them",
    "H-9": "the south end of the hall is closed by one wall with no gap; the pillar wall-5 stands free",
    "I-9": "the tunnel is open round its bend, gets darker on the way down and fades out before the brown arrow to Wajaom Woodlands"})
json.dump(d, open(p, 'w'), indent=1)
