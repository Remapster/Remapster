# Decorator, map 114/0, regeneration run, rounds r0 and r1

Remark ticket-2026-12-31 asks for two small things. One is done, one is not.

## Changed
- I-5, the north exit to Western Altepa Desert: its arrow no longer crosses the cliff line. It now starts at 1149,677, just outside the cliff and in line with the tunnel, and points straight up. The name did not move.

- F009, H-8, the middle court: a red arrow at its east end shows that people can only drop out to the desert.
- The same court: a small red arrow at each of its two tunnel mouths, on the cartographer's new ledges, shows the drop into the court.
- The leaders of the middle Quicksand Caves and of Cloister of Tremors start a few px further on, inside the court, to make room for these arrows. The names did not move.

## Not changed
- F006, H-8, the leader of the middle Quicksand Caves: it still ends at 991,998. The reviewer has passed this on as a finding for compose. The label format has no way to end it under the Q. A leader always runs on to the edge of the box round the whole label, and 1022,1008 is inside that box. With a bend there, the line goes on across the court and the tunnel. A higher end, beside the middle of the Q, looked worse.

Everything else is as it was.

## Unsure of
- The two arrows at the tunnel mouths are as small as the style guide allows, and still fill the narrow court. The back of each head lies on the ledge line.
- The north arrow leaves a gap of about 55 px to the end of the dashed tunnel, with the cliff line between them. The game map has its arrow about 50 px further east. I tried that place too, but there the arrow stands apart from its tunnel.
- F006 could be drawn as a plain line in decor.svg. I did not do that: the label would then have no leader of its own, and the line would not move with it. Whether that is good enough is for the editors.

## From before
- The leader of the south Quicksand Caves is long, about 155 px, and starts at the corner of the tunnel's mouth.
- `svgq.py labels` and `svgq.py leaders` still report the middle Quicksand Caves. They measure one box round all its lines; the letters are clear.
- The small rocks near 1140 720 and the fallen stones at the middle court are left out: the game map does not show them.
