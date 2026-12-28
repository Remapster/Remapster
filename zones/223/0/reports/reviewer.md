# Review r0, 223/0

All 71 cells looked at. Two findings, both low: the stern deck's edge (cartographer) and the floor of the way down (compose).

Unsure of:
- The edge at the stern is 12 to 23 px (0.5 to 0.9 yalm) too far out. I kept it low, because no player goes wrong by it.
- The title says AIRSHIP, while the zone is San d'Oria-Jeuno Airship. title.json changed on master, but this folder has no copy of it or of settings.json, so I could not check that either change arrived. An editor should compare them.
- The low railings at both stairways end at full width, not in a point. I took them as the two sides of an opening (W-10). lint names the two at the stern stairs as loose ends.
- There is no game map, so shapes were judged by the texture and height maps alone.
- The three drops measure.py lists are inside the engine, behind its railing, and need no line.
