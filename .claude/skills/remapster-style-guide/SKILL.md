---
name: remapster-style-guide
description: The style guide of the Remapster maps - how walls, floor, rooms, exits, water, landmarks, labels and shading look on a City, World, Dungeon or Battlefield map. Use when you draw, review or change a map, when you need to know whether something on a map looks right, or when an editor makes or changes a rule about how maps look.
---

# Style guide

How a finished map looks. The rules are HTML pages in this folder, to read as they are or to open in a browser from [`index.html`](index.html). How a role works, its tools and its files are in its role guide.

## What to read

`index.html` first: the words, how to read who decided a rule, the aim. Then the pages on your subject and the one of the map's type (`city.html`, `world.html`, `dungeon.html`, `battlefield.html`; for a battlefield also the page of its look):

| page | holds | for |
|---|---|---|
| `walls.html` | walls, edges, shores | cartographer |
| `floor.html` | floor, height, shading | surveyor, cartographer |
| `exits.html` | rooms, exits, passages, covered ways, several maps of one zone | surveyor, cartographer, decorator, zone reviewer |
| `water.html` | water, landmarks, decorations, roads | decorator |
| `labels.html` | names, leaders, exit labels; what is planned and not built yet | decorator, zone reviewer |

The reviewer reads all. The picture of the same name in `sheets/` shows a page's drawings, each under its criterion's id, right and wrong side by side. A role finds its pages and sheets in its sandbox, in `style-guide/`. `classes.html` lists every class: what it is for, its values, an example to copy.

A map's type stands in `zones/<zone>/zone.json`. An editor changes it with `./mg zones 85 --type dungeon` or `./mg zones 71/2 --type battlefield --look dungeon`; `--wade on` or `off` says whether its water can be walked through. A change shows once the map is drawn again from the start. Where the type is missing, mapgen takes `dungeon` and says so.

## Which rule goes first

1. A remark on this map.
2. The style guide.
3. The role guide.

A remark holds for its own map. It becomes a rule here only when an editor says so.

## Who changes the guide

The editors, Akaden and Spalose, decide the rules. `index.html` says how to read the marks behind a rule. A new or unclear one is `(proposed, <date>)`; once an editor confirms it, it gets their name and the date.

Each criterion has an id, such as W-05, that stays with it. A new one takes the next free number of its letter, and a number is never used again. Each rule stands in one place: on the page of its subject, or of its type if it holds for that type only. A rule with a part for two roles is split, each part on its role's page (S-04).

**How a criterion is written.** So that nobody has to ask what it means: a drawing where there is something to see, and what is to be seen, in plain words, with special words explained. (Spalose, 2026-12-23) Every role reads this each time, so keep it short: an example in words (`eg`) only where the drawing does not show it, a yes/no check (`check`) only where it says something the rule does not. (Akaden, 2026-12-23)

```html
<article id="W-05">
<img src="pics/ledge.svg" alt>
<p>The rule. <i>(Akaden, 2026-12-17)</i>
<p class="how">Values and how to draw it: <code>rm-s-detail: #7e522e, 1.5 px</code>.
</article>
```

A drawing is one SVG in `pics/`, made of the classes, with a few words under each part; no game pictures. Colours, widths and sizes are in `assets/style/tokens.json`; the guide names the class and repeats its values behind it.

After every change here, in the tokens or in the stencils: `./mgpy tools/style/guide.py`. It says what is wrong (a value that is not the token's, a dead link) and makes the sheets again. Look at the sheets it names. A test fails while something is out of date. `--one <file>` makes one file of the whole guide, to send to an editor.
