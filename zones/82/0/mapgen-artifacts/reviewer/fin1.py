import json,re
p='out/review-delta.json'; d=json.load(open(p))
d['summary']="The map now has what the ticket asks: all seven shut gates are drawn across their ways, and the locked one at H-7 is yellow between its lines. Both open findings are fixed, and no new fault was found."
d['changes']=[
{"id":"F008","status":"fixed","why":"Gate _2a3 has two thin lines from wall-50 to wall-51, parallel to the slanted gate, with the colour of a locked gate between them up to the blocks. Walls and floor are unchanged, and the yellow shows at zoom 1."},
{"id":"F009","status":"fixed","why":"All six gates have two thin plain lines straight from block to block, halfway along the blocks, with no gap at either end. Each reads as shut at zoom 1, and tree-40 is clear of the gate at G-11."}]
json.dump(d,open(p,'w'),indent=1)
q='out/report.md'; r=open(q).read(); r=r[r.index('## Routes'):]
def s(a,b):
    global r
    assert a in r,a
    r=r.replace(a,b,1)
s("All routes through the seven gates were walked again.","All routes through the seven gates were walked again with the gates drawn.")
s("is shut in the game and looks open (raised)","now reads as shut, to be opened")
s("That one is locked and looks open (raised). As wall-65 and wall-66 let people go north only, a player without the key item would be misled here.","That one now reads as locked. As wall-65 and wall-66 let people go north only, it is the way south from there. Clear.")
s("The gate _2a2 at L-5 looks open (raised).","The gate _2a2 at L-5 reads as shut. Clear.")
s("the way is open, but the gate _2a1 looks open too (raised).","the gate _2a1 reads as shut, and the way goes on behind it. Clear.")
s("the way is open, but the gate _2a4 looks open too (raised).","the gate _2a4 reads as shut, and the way goes on behind it. Clear.")
s("the gate _2a6 looks open (raised), then","the gate _2a6 reads as shut, then")
s("Both arrows read well.","Both arrows read well. Clear.")
s("the gate _2a5 looks open (raised); tree-40 stands clear of it.","the gate _2a5 reads as shut; tree-40 stands clear of it. Clear.")
s("which is right. What is missing is the gate across it.","which is right. The list still says \"no line\" for six: it looks at walls only, and the gates are on decorations, as R-03 wants.")
s("so I asked for them plain.","so they are plain.")
s("I asked only for the yellow, as the ticket does. An editor may say whether both are wanted.","The map has only the yellow, as the ticket asks. An editor may say whether both are wanted.\n- **The yellow at H-7.** compose tones it down with all colours of a [S] zone, to #b28b40. It can still be told from the plain gates, but it is duller than on other maps. An editor may want it brighter.")
s("I asked for the lines about halfway along the blocks,","The lines are about halfway along the blocks,")
open(q,'w').write("""# Review r1 of 82/0, Jugner Forest [S]

The ticket is met: all seven shut gates are drawn by R-03, the locked one at H-7 in yellow and the other six plain. F008 and F009 are fixed, and there is no new finding. I looked at all 46 cells of this review.

"""+r)
