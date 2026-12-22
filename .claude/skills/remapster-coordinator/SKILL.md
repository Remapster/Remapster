---
name: remapster-coordinator
description: How to take a map through mapgen, from its data to an open pull request, with `mg run` and `mg wait`. Use when asked to generate, run, rerun, review again or restart a map or a whole zone (a key such as 246, 9/3 or 9), to answer a stopped run, or to open a map's pull request. Not for the roles that draw or review a map.
---

# Coordinator

You run mapgen on one map. mg starts the role sessions, checks what they leave, commits it and goes on by itself. You start it, answer its stops and open the pull request. You do not draw, review, or message a role. Use the terms of the skill `remapster-terminology`, also with the editors.

Run `./mg` from the repository root (`mg.cmd` on Windows). A map's key is the zone where it has one map, `246`, and `<zone>/<map>` in any zone: `246/0`, `9/3` (`zones/<zone>/zone.json` lists them). `151_2` is a Remapster number: the commands say which map that is.

## The roles

Don't read the role skills: this is all you need of them. In running order:

| role | what it does | makes | findings and feedback that are its |
|---|---|---|---|
| surveyor | removes the 3D geometry that hides walkable floor from above; the height and texture maps and the traced wall lines come from its trim | `trim.json` | hidden floor, a roof left standing, a ship's deck or a cart taken for floor |
| cartographer | draws the floorplan from them | `drawing.svg` | walls, ledges, floors, bridges, rooms, openings at doors, the way past an exit |
| decorator | adds what makes it read as a real place | `decor.svg`, `labels.json` | water, landmarks, decorations, one-way lines, labels and their leaders, exit labels |
| *compose* | a step of mg, not a role: shading, grid, the finished map | `map.svg` | none: the editors' |
| reviewer | compares the finished map with the data and the game map, and changes nothing | `findings.json` | a spot to check |

After a review with a medium or worse finding for a role, the earliest role with an open finding runs again, then every role after it, compose and the reviewer. Nobody draws stairs or door symbols.

## Run a map

1. `git fetch`, then a branch of its own from `origin/master`: `mapgen/<zone>-<id>-<n>` (`mapgen/9-3-1`). One map per branch, but a zone run has one for the zone. The feedback the editors have for this run goes in now (below).
2. `./mg doctor`. Put right every `missing` line. `warning` lines do not stop a run.
3. `./mg run <map>`. It runs setup (the data the roles draw from) and starts the surveyor.
4. `./mg wait <map>`, in the background. It goes on until the run ends (exit 0) or stops and needs you (exit 1). A full run takes hours; you are free meanwhile.
5. Then see to the end of the run and open the pull request (both below).

At most `maxAgents` sessions work at once on this PC, over all runs. A run over that waits for a slot and goes on by itself; `./mg config` shows who has the slots. `./mg run` can then take long to return: run it in the background when many maps are at work.

A session that crashes is retried by itself, up to `agentRetries` times and ahead of the runs that wait, as long as `./mg wait` runs: after a reboot start it again. To stop a run on purpose, use `./mg stop <map>`; a killed session counts as crashed.

At a usage limit all runs of the account wait and go on by themselves after the reset; `./mg wait` and `./mg config` say when. Leave `./mg wait` running. To go on sooner, for example after a change of the account, use `./mg run <map>`.

Both commands can be stopped and run again at any time. Never wrap them in the machine's heavy lock: they take it themselves.

**Sessions started by hand** (Windows, Codex, no `claude` on PATH): `./mg run <map> --launcher agent-tool` prints a message. Start the agent `remapster-<role>` with exactly that message, in a session you can resume. Record the reviewer's id, `./mg run note <map> --role reviewer --agent-id ID`: mg reads its transcript to count the cells it looked at. Where there is no such transcript (Codex), the run stops after each review for your `accept`. When a session has finished: `./mg advance <map> --done <role>`, which prints the next one.

## Run a zone with several maps

1. A branch for the zone, `mapgen/<zone>-<n>` (`mapgen/9-1`), and the editors' feedback, as for a map. `./mg doctor`.
2. `./mg run 9`, in the background. It cuts the zone, runs every map that needs drawing side by side, then the zone review, and returns when all is done (exit 0) or something needs you (exit 1). Finished maps are not drawn again.
3. `./mg next 9` says how each map stands and why one failed. A failed map holds up no other. Put it right as below, with its own key (`9/3`), then `./mg run 9/3` while the zone runs, or `./mg run 9` after it has ended: it goes on with what is left.
4. `./mg stop 9` stops the zone, `./mg stop 9/3` one map. `./mg run 9` goes on.
5. The end of the run, then one pull request for the zone, both below. The text is `$(./mg workdir)/runs/9/zone/pr/body.md`, the title `Map generation: <zone name> (9)`. It shows the maps that changed and names those that are not finished; their files on the branch are drafts. Ask an editor whether to open it with a map missing.

The zone reviewer looks at all finished maps together and can send some back, for one round of fixes and one review each, at most 8 times. A low finding goes back once, and only when a worse one sends maps back anyway. Its findings are in `zones/9/review.json`: `./mg findings list 9 --open`, and `./mg findings reply 9 F003 --by WHO --text T` for an editor's word. What stays open is in the pull request and does not hold it up.

## The end of a run

mg does this by itself after the last review (for a zone, after the zone review), in this order:

1. **The picture**: `zones/<zone>/<id>/renders/map.webp`, the map as the pull request shows it. In a zone each map gets it at its own end.
2. **The debrief**: mg asks a copy of every role's session what it did and what got in its way. It takes about a minute, or longer while other sessions have all slots, changes nothing on the map, and holds nothing up. The issues, with those mg saw itself (crashes, waits, refused outputs), go into `zones/<zone>/debrief.json`; what each role did goes into its `<role>.history.json`, for the roles of the next run. A run that failed has its debrief when it stops.
3. **The text**, `pr/body.md` in the run folder: the pictures of the maps that changed, the open findings, what you let through or decided, the issues (the worst first), the role history (a sentence per role), the time and the cost.

mg commits the picture and the debrief's files. You then:

- **Read what mg printed.** For each `CRITICAL` line, tell an editor and ask whether to open a GitHub issue. The text is ready in the file it names; its first line is the title. Open no issue by yourself: mg opens none either.
- A session that could not be asked (one you started by hand, another account's, a usage limit) has an entry from its report, and the text says so. There is nothing to repeat.
- `picture failed`: `./mg picture <map>` and commit the picture. The text does not get it any more: after the push put `![<name>](../blob/<commit>/zones/<zone>/<id>/renders/map.webp?raw=true)` in the body yourself.

What to know of it:

- Set `editor` (and `bot`, your own name) in `local.settings.json`, or the role history says null for who ran it. No email address.
- After its debrief a run that ended is over: nothing goes on in its sessions. `./mg run` on the map later, for new feedback, a review or changes asked for, archives its folder and begins a new run: setup, new sessions, a full first review.
- A run that failed stays open, and your answers below go on in the same sessions. If it will not go on, `./mg debrief <map>` (or the zone) closes it.
- When the output says that the debrief failed or was not committed, `./mg debrief <map>` (or the zone) does it again with the answers it has, and writes `pr/body.md` again. Do it before you open the pull request. A new run tries a failed one again by itself.
- A merge conflict in `debrief.json` or a `<role>.history.json`: keep both lines (SPEC 34).

## When it stops

`wait` prints why, the errors, and the commands that go on. `./mg next <map>` says it again.

| stop | do |
|---|---|
| a session failed (a login, or its last retry) | fix the cause, then `./mg run <map>`: the session goes on |
| setup failed | read the error; often a missing install or too little memory (`./mg doctor`). Then `./mg run <map>` |
| no editor to commit as, or git refuses the commit | fix git or `local.settings.json`, then `./mg run <map>` |
| a role or step used its 3 extra rounds, or a review was sent too often | you decide: send the role back for more rounds (`./mg reruns <map> --cap N --by YOU`; N is the new total per role or step and review loop, not an addition: 3 at first, so 5 allows two more), or accept the surveyor's trims as they are, with your reason (`./mg accept <map> surveyor --by YOU --why W`). The pull request says which, and that it was you |
| the reviewer did not look at enough of the map, or left no transcript | mg has sent it back once already. Send it back once more (`./mg review <map> --again --by YOU`), or take the review as it is, with your reason (`./mg accept <map> reviewer --by YOU --why W`) |
| a crash in mg itself | stop the run. Fix the tool in its own pull request from `master`, then start the map over (below) on a branch that has the fix. Going on with the same run is an editor's choice |

Then `./mg wait <map>` again.

For the editors: findings for `data` and `compose`, findings still open at the end (`./mg next <map>` lists the medium ones and worse: nobody reviewed the last fixes), and anything that changes what the map should show. Give them in the pull request; they do not stop the run.

## Say something about the map

- **An editor's feedback for a role**, one remark a time: `./mg feedback add <map> --role R --by WHO --id ID --kind K --text T --why W [--box U0 V0 U1 V1] [--finding F012]`. Only what an editor asked for, in their words. The box is in map units (px / 4).
- **An editor's word on a finding**: `./mg findings reply <map> F012 --by WHO --text T [--status accepted]`. It settles the finding. To have a low finding fixed, add `--severity medium`, or add a remark: on its own, an open low finding sends nobody back.
- **What you saw or decided yourself**: `./mg decide <map> --what W --why Y --by WHO`. It goes in the pull request's text and reaches no role. Run it on the map's branch: it writes the text from the findings of the checkout it runs in. After the run has ended it writes the map's `pr/body.md` again, and `./mg run 9` does so for a zone that is done: update the pull request from it.
- **Read the findings**: `./mg findings list <map> --open`.

**A run that is going is never changed.** Feedback and replies go in before it starts. Once it runs, add one only when an editor says to apply it to this run; otherwise it waits for the next one.

**How maps look** is in the style guide (skill `remapster-style-guide`). A remark holds for its map; only an editor makes a rule. A map's type stands in `zones/<zone>/zone.json` (`./mg zones 85 --type dungeon`, when an editor says so); a map that is drawn takes it with `./mg fresh`.

## Commits

mg commits the map's files after every role, compose and review, and the map's picture and the debrief's files at the end. It takes your changes in the map's folder with the next step. Commit by hand only feedback or replies added after the run ended, when you do not run it again; the `git` line of `./mg doctor` says who such a commit is by.

Never commit anything from the work root: renders are Square Enix data. Tool fixes never go on a map's branch.

## The pull request

1. Push the branch first: the text shows the picture of each changed map from the pushed commit. `gh pr create --title "Map generation: <zone name> (<map key>)" --body-file <run>/pr/body.md`, with your signature added to the body. `<run>` is `$(./mg workdir)/runs/<zone>/<id>`.
2. `./mg feedback <map>` must be clean. It lists the outputs that are not on `origin/master` as pending.
3. Leave the run folder until the merge: the sweep needs it to see that the run has merged.

Only an editor approves, and merging the pull request is the approval. There is nothing to record. `feedback approve` is the editors' command; do not run it.

**Changes asked for on the pull request**: add them as feedback (or finding replies), `./mg review <map> --by WHO`, then `run` and `wait`: a new run, whose roles know the last one from its files, the feedback, the handoffs and the role history. Push, and replace the body with the new `pr/body.md`. Its issues, history, times and cost are the new run's; the last run's are in `debrief.json` and the history files.

**After the merge**: `git fetch`, then `./mg archive --sweep`. It packs every ended run whose map is on `origin/master`.

## Start over

Ask an editor first when the map is already on `master`.

1. Branch first, as in step 1 above. When the last run's pull request has not merged, branch from its branch instead and merge `origin/master` in: the feedback and the findings are there.
2. Add the feedback the editors have for the new run and commit it: `fresh` refuses while the map has uncommitted changes.
3. `./mg fresh <map> --by WHO` archives the run and commits, on this branch, the removal of everything its runs made. The feedback, hand work in `map.svg` and the findings stay, the open ones withdrawn. The old files stay in git, but no role gets what is in it from before.
4. Go on from step 2 of "Run a map".
5. When the last run's pull request has not merged, close it once the new one is open, with a comment that names the new one.

`fresh` and `archive` refuse while a session may be at work. Add `--force` only when you know that session is dead.

## Other commands

| command | what it does |
|---|---|
| `./mg timings <map>` | time and cost per role and step |
| `./mg stale <map>` | roles whose inputs changed since they ran, and what waits for an editor's merge |
| `./mg setup <map>` | setup alone, by hand |
| `./mg archive <map>` | archive one run by hand |
| `./mg new-terms` | files in the words of before 2026-12-22, such as `<role>.notes.json` on an old branch, in the new ones (`--go` does it) |
| `./mg check <map>` | the measured comparison with the game map, only when someone asks for it |
| `./mg picture <map>` | the map's picture again |

How a run works inside: `docs/mapgen/SPEC.md`, sections 27, 29 and 34.
