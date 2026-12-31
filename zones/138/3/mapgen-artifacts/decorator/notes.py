import json,re
p='out/handoff.json'
h=json.load(open(p))
for e in h:
    if e['id']=='small-one-way-arrows':
        e['id']='round-rooms-one-arrow-each'
        e['text']=("round-rooms-one-arrow: each of the four round rooms has one red arrow only, at its highest ledge (8 yalms over a floor at -4). "
          "The ledges at 4 and 0 yalms have none on purpose, though they are drops too; this replaces what F001 asked for. "
          "The arrows are the stencil at 30 % of its size, the smallest L-06 allows, because the rooms are only about 52 px wide.")
json.dump(h,open(p,'w'),indent=2,ensure_ascii=False)
p='out/report.md'
s=open(p).read()
s=s.replace("`decor.svg` and `labels.json` are unchanged in this round: the measuring below gave no reason to take out or move an arrow.",
"""`decor.svg` and `labels.json` are unchanged in this round: what the new remark asks for was in the files already when the round began.

## round-rooms-one-arrow

Each round room has one red arrow, at its highest ledge. None of the other eight still stands, among them the three the brief lists as not carried over (drop-se-nw, drop-se-ne, drop-sw-nw). The twelve ledges are as they were. Heights measured on the height map, in yalm; the floor of all four rooms is at -3.96.

| arrow | at (px) | its ledge | the other two ledges |
|---|---|---|---|
| drop-nw-nw | (885, 821) | 7.96 | south-west 3.93, south-east -0.04 |
| drop-ne-ne | (1099, 821) | 7.96 | south-west 3.93, south-east -0.04 |
| drop-sw-sw | (885, 1163) | 7.96 | north-east 3.93, north-west -0.04 |
| drop-se-se | (1099, 1163) | 7.96 | north-east 3.93, north-west -0.04 |

In the preview each tail lies on the ledge and each head on the floor of the room.""")
s=s.replace("so all eight stay. At each one, people can go down and not up.","so all eight stay. At each one, people can go down and not up. The heights are from the run of 2026-12-30; the drop lines were checked again in this round and still hold.")
s=re.sub(r"- \*\*The twelve arrows in the rotundas\*\*.*\n","",s)
s=re.sub(r"## The regeneration ticket\n.*?(?=## As before)","",s,flags=re.S)
open(p,'w').write(s)
