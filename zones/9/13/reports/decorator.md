# Pso'Xja, map 9/13, decorator, round r0

For the regeneration ticket: one remark and one finding, both about the leaders of the two Elevator labels.

- elevator-leaders-meet-word, F001: done. Each word is 8 px nearer to its lift and 6 px higher, and the leaders slant more. They end at (926, 825), under the last letters of the west word, and at (1122, 825), under the first letters of the east one. Words and leader ends are above the grid line at y 832, the words are clear of those at x 960 and x 1088, and the dots stay in the middle of the platforms.
- round-halls-smooth is the cartographer's. The walls of both halls are smooth arcs in the preview.
- decor.svg is unchanged and has no shapes: the game map shows no water, landmarks or decorations here.

Unsure of:

- A small space stays between each leader and its word, about 5 px to the word's box and 11 px to the letters. compose sets it; the label file has no setting for it.
- Each leader crosses two lines, the platform's edge and the hall's wall. The leader check reports it. I read N-11 as allowing it: its own shape and one line more.
