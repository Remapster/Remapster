---
name: remapster-style-guide
description: The style guide of the Remapster maps - how walls, floor, rooms, exits, water, landmarks, labels and shading look on a City, World, Dungeon or Battlefield map. Use when you draw, review or change a map, when you need to know whether something on a map looks right, or when an editor makes or changes a rule about how maps look.
---

# Style guide

How a finished map looks. The rules are HTML pages in this folder, to read as they are or to open in a browser from [`index.html`](index.html). How a role works, its tools and its files are in its role guide.

## What to read

Two pages, `common.html` and the one of the map's type: `city.html`, `world.html`, `dungeon.html` or `battlefield.html`. For a battlefield, also the page of its `look`. `index.html` says what each type is and how a map gets it (T-01).

The drawings are on the picture sheets in `sheets/`, each under its criterion's id: right and wrong side by side. `data-sheet` at a section of a page names its sheet. Your role guide says which you need. A role finds all this for its map in its sandbox, in `style-guide/`.

`classes.html` lists every class: what it is for, its values, an example to copy.

## Which rule goes first

1. A remark on this map.
2. The style guide.
3. The role guide.

A remark holds for its own map. It becomes a rule here only when an editor says so.

## Who changes the guide

The editors, Akaden and Spalose, decide the rules. The top of `common.html` says how to read the marks behind a rule. A new or unclear one is `(proposed, <date>)`; once an editor confirms it, it gets their name and the date.

Each criterion has an id, such as W-05, that stays with it. A new one takes the next free number of its letter, and a number is never used again. Each rule stands in one place: in `common.html` if it holds for more than one type, else on the page of its type.

**How a criterion is written.** So that nobody has to ask what it means: a drawing where there is something to see; what is to be seen, in plain words; an example from a concrete place, where neither says it by itself; special words explained where they stand; and the check, a question that a look at the map answers with yes or no. (Spalose, 2026-12-23)

```html
<article id="W-05">
<img src="pics/ledge.svg" alt="">
<p>The rule. <i>(Akaden, 2026-12-17)</i></p>
<p class="eg">An example.</p>
<p class="how">Values and how to draw it: <code>rm-s-detail</code> (<code>#7e522e</code>, 1.5 px).</p>
<p class="check">The question?</p>
</article>
```

A drawing is one SVG in `pics/`, made of the classes, with a few words under each part; no game pictures. Colours, widths and sizes are in `assets/style/tokens.json`; the guide names the class and repeats its values in brackets.

After every change here, in the tokens or in the stencils: `./mgpy tools/style/guide.py`. It says what is wrong (a value that is not the token's, a dead link) and makes the sheets again. Look at the sheets it names. A test fails while something is out of date. `--one <file>` makes one file of the whole guide, to send to an editor.
