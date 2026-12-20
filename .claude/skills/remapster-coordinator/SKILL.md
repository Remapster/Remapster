---
name: remapster-coordinator
description: How to take a map through the Remapster map pipeline, from its data to an open pull request, with `mg run` and `mg wait`. Use when asked to generate, run, rerun, review again or restart a map (a zone key such as 246 or 151_2), to answer a stopped run, or to open a map's pull request. Not for the agents that draw or review a map; they have their own skills.
---

# Coordinator

You run the pipeline on one map. mg starts the role sessions, checks what they leave, commits it and goes on by itself. You start it, answer its stops and open the pull request. You do not draw, review, or message a role.

Run `./mg` from the repository root (`mg.cmd` on Windows). A map key is the zone, with `_<n>` on a zone of several maps: `246`, `151_2`.

## Run a map

1. `git fetch`, then a branch of its own from `origin/master`: `pipeline/<map key>-<n>`. One map per branch.
2. `./mg doctor`. Put right every `missing` line. `warning` lines do not stop a run.
3. `./mg run <map>`. It runs the data stages and starts the surveyor.
4. `./mg wait <map>`, in the background. It goes on until the run ends (exit 0) or stops for the owner (exit 1). A full run takes hours; you are free meanwhile.
5. When it has ended, open the pull request (below).

Both commands can be stopped and run again at any time. Never wrap them in the machine's heavy lock: they take it themselves.

**Agents started by hand** (Windows, Codex, no `claude` on PATH): `./mg run <map> --launcher agent-tool` prints a message. Start the agent `remapster-<role>` with exactly that message, in a session you can resume. When it has finished: `./mg advance <map> --done <role>`, which prints the next one.

## When it stops

`wait` prints why, the errors, and the commands that go on. `./mg next <map>` says it again.

| stop | do |
|---|---|
| a session failed (usage limit, API error, reboot) | fix the cause or wait, then `./mg run <map>`: the session goes on |
| the data stages failed | read the error; often a missing install or too little memory (`./mg doctor`). Then `./mg run <map>` |
| no owner to commit as, or git refuses the commit | fix git or `local.settings.json`, then `./mg run <map>` |
| a stage used its 3 extra runs, or a review was sent too often | **ask the owner**: more runs (`./mg reruns <map> --cap N --by OWNER`), or let a surveyor's trim through (`./mg accept <map> surveyor --by WHO --why W`) |
| a crash in mg itself | fix the tool in its own pull request from `master`, then go on |

Then `./mg wait <map>` again.

Also the owner's: findings for `data` and `compose`, findings still open at the end (`./mg next <map>` lists the medium ones and worse: nobody reviewed the last fixes), and anything that changes what the map should show. Give them in the pull request; they do not stop the run.

## Say something about the map

- **A person's wish for a role**: `./mg notes add <map> --role R --by WHO --id ID --kind K --text T --why W [--box U0 V0 U1 V1] [--finding F012]`. Only what a person asked for, in their words. The box is in map units (px / 4).
- **A person's word on a finding**: `./mg findings reply <map> F012 --by WHO --text T [--status accepted]`. It settles the finding.
- **What you saw or decided yourself**: `./mg decide <map> --what W --why Y --by WHO`. It goes in the pull request and reaches no role.
- **Read the findings**: `./mg findings list <map> --open`.

Notes may be added while a run is going; the next role or review gets them.

## Commits

mg commits the map's files after every role, compose and review, and the review sheets at the end. It takes your changes in the map's folder with the next step. Commit by hand only:

- notes or replies added after the run ended, when you do not run it again;
- approvals (below).

Never commit anything from the work root: renders are Square Enix data. Tool fixes never go on a map's branch.

## The pull request

1. Push the branch. `gh pr create --title "Map generation: <zone name> (<map key>)" --body-file <run>/pr/body.md`, with your signature added to the body. `<run>` is `$(./mg workdir)/runs/<zone>/map<N>`.
2. For each role that ran: `./mg notes approve <map> --role R --by WHO --pr <URL>`. Commit the status files and push. The owner's merge is the approval; until then the outputs count as pending. `./mg notes <map>` must be clean.
3. Leave the run folder: changes asked for in the review go on in the same sessions.

**Changes asked for on the pull request**: add them as notes (or finding replies), `./mg review <map> --by WHO`, then `run` and `wait`. Push, and replace the body with the new `pr/body.md`.

**After the merge**: `git fetch`, then `./mg archive --sweep`. It packs every ended run whose map is on `origin/master`.

## Start over

`./mg fresh <map> --by WHO` archives the run and commits the removal of everything its runs made. People's notes, hand work in `map.svg` and the findings stay, the open ones withdrawn. Then run the map as above. Ask the owner first when the map is already on `master`.

## Other commands

| command | what it does |
|---|---|
| `./mg timings <map>` | time and cost per role and step |
| `./mg stale <map>` | roles whose approval no longer stands, and why |
| `./mg archive <map>` | archive one run by hand |
| `./mg check <map>`, `./mg sheets <map>` | the report and the review sheets again |

How a run works inside: `docs/mapgen/SPEC.md`, sections 27 and 29.
