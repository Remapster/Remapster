# Decorator, map 54/2, r1

## Findings and remarks

- **F004**: fixed. The north-west coast ends at (742, 560) and the north-east coast at (1412, 598). Both fade out, and the sea with them.
- **F005**: partly. The assumed coast between the headland of 54/3 and the reef is gone, and the tunnels of 54/3 and 54/9 no longer lie in the sea. The north side of the headland fades out at about x 400, not east of x 440 as the finding has it: farther east the edge of the sea would run into the tunnel of 54/3.
- **assumed-coast**: done, now on all sides. Coast that no data shows is left only as the short last piece of each line, which fades out.

The sea is now two waters: one round the reef, one at the headland and cove of 54/3, with paper between them. The landmarks, timber, planks and the exit label Talacca Cove have not changed.

## Checked

The preview of the whole map, and the north and the south-west close up. `decor-check` and `labels` report nothing. The boxes of the tunnels named in the findings do not touch the sea.

## Unsure

- The water at the headland and cove belongs to map 54/3 and stands apart from the reef. It is kept because the finding asks for the headland, cove and south point to stay; it could go if this map should show the reef alone.
- Where the edge of the sea has no line, its run is a choice; no data shows it.
- The finished maps 54/1, 54/3, 54/10 and 54/11 are not in the sandbox, so the fade is not compared with theirs.
- The stacks, timber and planks are not on the game map. They can go if the map should stay closer to it.
