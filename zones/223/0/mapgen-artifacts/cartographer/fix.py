import json
p='out/handoff.json'; j=json.load(open(p))
j[0]['text']="The opening amidships is the stairway down to the Lower Deck (223/101): people enter from the north, the steps go down to the south, and the low side at the south end stands, so its wall is closed there on purpose. Its floor is on the context layer, so compose fades it southwards, down the stairs; a pale patch with a narrow lighter rim shows there until the steps lie on it. Plain deck floor in its place gives a wrong shadow on the deck, as if the opening were raised. Steps and the name of the other map are for the decorator."
json.dump(j,open(p,'w'),indent=1,ensure_ascii=False)
p='out/report.md'; s=open(p).read()
a=s.index('- The stairway down is plain'); b=s.index('- The two side platforms: F-03')
s=s[:a]+"- The stairway down fades southwards, as E-02 has it, but its far end is closed by a low side, so a pale patch with a lighter rim shows inside the walls. Plain floor there was tried: compose then shades the deck round it as if the stairway were raised. The steps the decorator draws should cover most of it.\n"+s[b:]
open(p,'w').write(s)
