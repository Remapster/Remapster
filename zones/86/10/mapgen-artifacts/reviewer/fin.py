import json
p='out/review-delta.json'
d=json.load(open(p))
d['coverage']["I-9"]="The passage to 86/11 at (1152,1120) is open and fades out; the rock island wall-t8f981 is closed, with bare paper inside. Clean."
d['summary']="The red arrow at ledge-1 is gone, as the remark no-drop-arrows asks, and the ledge stays. The map has no red arrow left, so the ticket's new look of the arrows has nothing to show on here. The rest is right, with all four passages open. No findings."
json.dump(d,open(p,'w'),indent=1)
open('out/report.md','w').write("""# Review r0 (third loop), map 86/10

No findings. The remark no-drop-arrows is followed: the red arrow at ledge-1 is gone, nothing took its place, and the ledge keeps its line and its shadow.

**The ticket**: it is about the look of the red arrows (glow, faded line, longer two-way tail). This map has no red arrow now, so none of it can be seen here. Nothing got lost: the remark ranks before the ticket.

## Routes

- 86/9 (928,1024) to 86/11 (1152,1120), by G-8, H-8, H-9, I-9: open all the way, round the rock island on either side. Nothing raised.
- 86/11 (1152,1120) to 86/4 (1152,928), by I-9, I-8, J-8, I-7: open, up and down the two stairs and past the ponds. Nothing raised.
- 86/9 (896,1184) to ledge-1, by G-9, H-9: the way ends at the ledge. Without the arrow the line reads as closed, which is what the remark says of the place. Nothing raised.

## What I am unsure of

- **ledge-1**: that nobody can drop here rests on the collision data (a wall 6.9 yalm high) and on tries at the same kind of wall in other zones. This spot itself was not walked.
- **The stair lines in I-8**: carried over from the earlier review. They stand for rough stone treads that do not all reach from wall to wall, and the game map draws none. An editor may prefer a plain slope.
- **The ponds in J-8**: carried over too. The south pond fills a cave nobody walks, where the data has some rock over its west part; the north pond is smaller than the green of the game map.
- **Drops**: the tool lists 10 beside walked floor with no line, the tallest 1.8 yalm and 1.6 long. I did not crop each one; they are short pieces, and I saw no missing ledge in the pictures.
""")
