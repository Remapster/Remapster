import json
h=json.load(open('out/handoff.json'))
h=[e for e in h if e['id']!='shut-gates']
h.append({"id":"shut-gates","for":["reviewer"],"applies_to":{"box":[675,590,1445,1180]},"text":"By the remark ticket-2026-12-31 (R-03) each of the eleven gates _2c0 to _2ca has two thin lines across its gap, 2.5 px apart, as every way here is narrower than 12 px. In mg view each is shut from wall to wall, with open ground on both sides: grilles at _2c3 to _2c7, wooden double doors at the others. At _2c1 and _2c2 the lines stand at the outer face of the thick wall, where the door is. All are plain: the files here do not say whether any needs a key or an item, or never opens. In the sandbox's preview the leader of z2ca runs over the gate _2c4; the finished map does not show it (remark necropolis-hills)."})
json.dump(h,open('out/handoff.json','w'),indent=2,ensure_ascii=False)
open('out/report.md','w').write('''# Decorator, 84/0 Batallia Downs [S], round r0 (regeneration)

## Remarks

- **ticket-2026-12-31, done (new):** it holds for all eleven gates. Each was looked at in mg view from both sides: a shut gate fills the gap from wall to wall, and open ground lies on both sides. _2c3, _2c4, _2c5, _2c6 and _2c7 are grilles; _2c0, _2c1, _2c2, _2c8, _2c9 and _2ca are wooden double doors. None belongs to a house or an exit. Each now has two thin ink lines from wall to wall, 1.5 px thick and 2.5 px apart, as every way is narrower than 12 px (R-03). The burrow doors _2cb to _2ch have no mark.
- **plateau-drop-arrows, already done:** the three arrows are as the last run left them. The one at (749,751) has K 0.32, to clear the ruin wall.
- **necropolis-hills, already done:** hills and doors are untouched in this round.
- **trees-bare, already done:** the trees are untouched in this round.
- **z2ci-leader-slanted, not done:** the editors' remark necropolis-hills wants no leader and no name at the mounds, and goes before it.

Nothing else was changed: the labels are as they came.

## Unsure of

- Whether all eleven gates open when a player examines them. The pictures show them shut, but the files here do not say how they open. They are drawn plain, as the remark has it. One that needs a key or an item would be golden yellow between the lines; one that never opens would be a wall line.
- The gates are small, 5 to 7 px wide between the walls. At the size of the whole map each mark reads as a small box in the wall; enlarged, the two lines are clear.
- The preview here draws no signs: it still shows the necropolis names and leaders, one of them across the gate _2c4. The signs have to be looked at in the finished map.
- In the preview the maw's name Batallia Downs overlaps the necropolis name of z2ce, which the finished map does not show, so it was left there.
''')
