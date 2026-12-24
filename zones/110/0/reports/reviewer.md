# Report, review r1 of map 110/0 (Rolanberry Fields)

All 55 cells of this review were looked at. No new findings. F001 and F002 are fixed. F003 (low, compose) stays open and goes to the editors.

## What I am unsure of

- **The gap at `ledge-tf6445` (F001).** It lies where the bank is gentlest in the height map, about 45 degrees. I did not test in the game that people climb it there.
- **The `reach` check.** In r0 it said OK while this way was shut. It says OK now too, so I relied on my own flood of the drawn floor. The editors may want to look at why the check missed it.
- **Two trees of the game map are left out**, `cypress-14` and `cypress-24`, for want of room beside the road. I accepted that.
- **The ruined walls south of the gate (I-6, J-6, J-7).** About 14 are left out under W-08, some about 30 px long. The rule can be read either way. I raised no finding.
- **Brutus's Field and Dietmund's Field** stand away from where the game map prints them, as ledges and walls run there. I accepted that.
- **The height tone (F003).** The edges are faint, and I judged them by eye.

## Lines of the checks that are no findings

The loose ends, labels, leaders and drops are those of r0, with one new loose end: the start of `ledge-tf6445`, which is meant. I did not go through all the drop lines one by one.
