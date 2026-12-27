import json
h=json.load(open('out/handoff.json'))
new=[
{"id":"camp-pits","for":["cartographer","decorator","reviewer"],"text":"The dark patches in the camp floors are sunken pits. In 3D I looked at four places: the central pit (3 yalm deep, box given), the small one at (227,341), the channel at (204,140) and the pool at (363,390). All show dark ground with sloping sides and no water surface, but the 3D view may leave water out. The data flags them as water; the game map colours only the pool at (363,390).","applies_to":{"box":[225,322,238,334]}},
{"id":"stumps","for":["cartographer","reviewer"],"text":"The small white spots in the camp floors of the ground picture, about 1 map unit wide, such as (227,337), (302,317) and (254,435), are no holes and no pits. The one at (227,337) is a low stump whose top has no surface in the data, so it is white untrimmed too; the others have the same shape and size. The floor goes on: draw nothing there."}]
ids={n['id'] for n in new}
h=[x for x in h if x['id'] not in ids]+new
json.dump(h,open('out/handoff.json','w'),indent=1,ensure_ascii=False)
open('out/report.md','w').write("""# Surveyor's report, 145/1 Giddeus, r0 of the regeneration

## Trims
`trim.json` is unchanged from the run of 2026-12-23. I checked it again against the style guide of today and found nothing to change.

- **ground**: the whole map. Removed: palm trees, tunnel ceilings, and the upper parts of the tower huts. Kept whole: the open canyon with its cliffs, and the stone bridge at G-10. 99.4% of its floor shows.
- **under-bridge**: the same without the stone bridge, for the floor under its two ends. 100% of its target shows. The style guide wants the way below a bridge to run on under it, so this trim stays.

The cover passes: 99.5% of all floor people reach shows in a trim, and no patch of 20 map units² or more is missing.

## The ticket
It asks for walls, floors, exits, holes and pits, and labels in the style of today. The drawing is the later roles' work. For holes and pits I added two items to the handoff:

- **camp-pits**: which dark patches are sunken, and what the data and the game map say of them.
- **stumps**: the small white spots in the ground picture are low stumps without a top, not holes.

The other handoff items still hold and are kept.

## Remarks and findings
There were none for me.

## Wall lines
Default settings. I previewed both trims: ground follows the canyon and tunnels. Straight lines at the outer rim of the ground model are strays for the cartographer.

## Unsure
- Whether the pits and channels hold water. The data says water, the 3D view shows dark ground, the game map colours only the pool at (363,390).
- I looked at one white spot in 3D; that the others are stumps too is from their shape and size.
- Whether the two larger huts should be drawn as rooms. They have floor inside, but the game map does not draw them as such.
""")
