import json
c={
"S1":"wall-27 closes the Fei'Yin gate in one straight, whole line; the hall is gone, only the pale snow behind stays, as in the original (feiyin-behind)",
"S2":"wall-26 closes the way at the rockfall and meets both sides, nothing drawn west of it; northwest tower stands clear of the walls",
"S3":"northwest tower upright, no ring, stairs or grille wall left; the way south to the terrace is open",
"S4":"middle tower upright on whole ground, ring and stairs gone, ledges round it as in the original",
"S5":"north tower upright, ring and stairs gone, ground open on all sides",
"S6":"north and east towers upright, rings and stairs gone, ledges and ramp as before",
"S7":"the sea's name has the type and place of the original; the 0.3 px to wall-6 is only the text box, the letters stand well off the coast",
"S8":"wall-20 closes the way at the rocks and meets both sides; tunnel, dashes and name are gone",
"S9":"southwest tower upright, close to wall-t502a7 but not touching, on the point the remark gives and as in the original; ring gone",
"S10":"south tower upright, ring and stairs gone, ways north and south of it open; the pit in G-10 is brown as it should be",
"S11":"ledges and ramp whole; the south tower's edge is clear of the wall",
"S12":"wall-23 closes the way at the fallen trunk and meets both sides; tunnel, arrow and name south of it are gone",
"whole":"same walls, ledges, pits, towers and sea as the original; only the closed ways, exit names, tower numbers and the Pso'Xja box are gone, as they must be with no exits. Walkable floor shows no other way"}
json.dump({"format":"remapster-review-delta/1",
"summary":"The six towers are upright stencils on whole ground, and nothing of their old plans, stairs or closing walls is left. The three ways through rock and the Fei'Yin gate end at a solid wall with nothing newly unreachable behind. The rest is as the approved original has it. Nothing is open.",
"remarks":{"cartographer:tower-rings-out":"followed","decorator:glacier-tower-stencil":"followed"},
"coverage":c,"new":[],"changes":[]},open("out/review-delta.json","w"),indent=1,ensure_ascii=False)
