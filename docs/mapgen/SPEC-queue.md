# Map generation pipeline, phase 2: the queue

Status: draft, 2026-12-15, updated 2026-12-16 for the process changes of PR #21 (SPEC section 22) and 2026-12-17 for the reviewer's loop (SPEC section 27, 6.2). Nothing in it is built. Phase 1 is [SPEC.md](SPEC.md) on branch `remapster-mapgen` (PR #8): the surveyor, cartographer and decorator, their sandboxes, notes and status files (sections 16 to 20). This spec adds the queue that runs those three roles on many maps, started by hand. Phase 3 (scheduled runs, priority) is out of scope; section 10 says where it would plug in.

## 1. What phase 2 adds

Today a person runs each role on one map and approves each step. Phase 2 lets Akaden or Spalose tell their agent (Claude Code or Codex) "pick 5 more maps for the pipeline", and the agent runs every stale role on those maps with no human in between. The one human check is the pull request at the end. Merging it is the approval.

Phase 2 adds four things:

- **An Action** that opens or updates one issue per zone when someone pushes a change to a zone's notes on `master` (section 4).
- **An orchestrator skill**, `.claude/skills/remapster-pipeline/`, that any main agent in the repo can load (section 3).
- **The run flow**: claim an issue, run the stale roles as fresh role agents, review their output against the notes, open one PR per map, or give up with a comment (sections 5 to 7).
- **Setup notes** for a second runner, Spalose (section 8).

The default branch of this repo is `master`. The owner's decisions say "main"; this spec means `master` wherever they say main.

**What does not change.** The roles, their sandboxes, their checks and their 3 rounds stay as phase 1 has them, with the changes of SPEC section 22. Phase 2 changes no file under `tools/mapgen/`, except for the requests in section 11 that PR #8 does not cover. A fix to the tools found during a run goes in its own PR (6.6).

**Never, by rule:**

- requeue maps because a role's skill or instructions changed;
- a script that reruns many maps at once;
- priority. Pickup is oldest issue first, or lowest zone id first for new maps, with no skip list. A zone whose data stages fail goes to `needs-human` (section 7).

### 1.1 What phase 2 relies on from phase 1

| Command or file | Phase 2 uses it to |
|---|---|
| `zones/<zone>/map<N>/<role>.notes.json` | know what people asked for. Only people edit notes. A change on `master` triggers the Action. The orchestrator reviews against the notes diff. |
| `zones/<zone>/map<N>/<role>.status.json`, with the real input blobs of each run (notes and upstream files) | let `stale` decide what to run, and record each run's approval |
| `python -m tools.mapgen stale <map>` | list the roles to run on a map: every role with an input blob that differs from HEAD, and every role after it. Skill edits never count. A role with no status file counts as stale (section 11). |
| `python -m tools.mapgen notes <map>` | check the format and leak rule of starter notes, and of the status files once the approvals are recorded (6.4). Mid-run it reports the approvals the run is replacing, so the orchestrator doesn't use it as a gate there. |
| the data stages (`python -m tools.mapgen all <map>`, then `brief`) | fill `build/mapgen/<map>/`, which `agent-in` and the checks read and git ignores. Every runner builds it, for every role. |
| `.claude/skills/remapster-surveyor`, `-cartographer`, `-decorator` (SKILL.md and detail files) | give each role its instructions. `agent-in` pins a copy in the sandbox, and the role agent reads that copy. |
| `.claude/agents/remapster-<role>.md` (SPEC 22.5) | define each role agent: tools `Bash, Read, Write, Edit`, Opus at medium effort, and a short body that points at the pinned skill |
| `agent-in <map> --role <role> [--force \| --from-failed]` | build the role's sandbox, which is the role agent's working folder. `--force` discards the old sandbox. `--from-failed` starts the new one from the attempt `agent-out` refused (SPEC 22.3). |
| `next <map>`, `review <map> --by WHO`, `agent-in`/`agent-out --role reviewer` (SPEC 27) | name the next step of a map's run, review loop included; open a new review loop on a finished map; run the reviewer |
| `agent-out <map> --role <role>` | gate the role's output into `zones/`. The orchestrator runs it after the role agent returns; the role agent never does. If it refuses, that attempt has failed. |
| `pending` in a status file (SPEC 20) | let a later role build on an earlier role's output before any human has approved it |
| an approval that records a merged PR URL | record that merging the map's PR approves every role run in it |
| the sheets command, writing `docs/mapgen/sheets/<zone>/map<N>/` | give the PR its review sheets |
| the surveyor's local settings (FFXI install path, Recast fetch) | let the surveyor run on each runner's machine (section 8) |
| `metadata/zones/<zone>.json` | find a zone's name (the comment on its first line, `{ // Lower Jeuno`) and its number of maps |
| `bundle.zone_dir` map keys (`245`, `151_2`) | name maps in issues, branches and PRs |

## 2. Pieces and who does what

```
 person pushes notes to master ──► Action ──► issue "Pipeline: Lower Jeuno (245)"   (a pointer only)
                                                     │
 person: "pick 5 maps, pipeline" ──► orchestrator (main agent + remapster-pipeline skill)
                                       │  claims issues (assigns itself)
                                       │  per map: stale ──► surveyor? ──► cartographer? ──► decorator?
                                       │           each a fresh role agent in its sandbox, reviewed against the notes diff
                                       ▼
                                     one PR per map: Closes #n, review sheets, notes table
                                       │
 person merges ──► status files hold the PR URL as the approval, issue closes
```

- **The Action** knows only which notes changed. It never runs a role.
- **The issue** points a zone into the queue. The orchestrator never reads instructions from its text. What to run comes from `stale`, what was asked comes from the notes.
- **The orchestrator** is the main agent the person is talking to, once it loads `remapster-pipeline`. It claims, runs, reviews, opens the PRs and gives up when it must.
- **Role agents** are fresh subagents of type `remapster-<role>`, one per role attempt. Each reads its role skill from its sandbox. They see only their sandbox and the feedback text the orchestrator writes. They never see Spalose's art for the zone.
- **The person** starts a run, answers a `needs-human` issue, and reviews and merges the PRs.

## 3. The orchestrator skill

`.claude/skills/remapster-pipeline/`:

| File | Holds |
|---|---|
| `SKILL.md` | When to load it ("pipeline", "new maps", "pick N maps", "continue PR #m"). The two modes and the rule to ask when the person names neither. The run loop in ten lines. The hard rules: roles never touch notes, and the orchestrator writes one only for a PR change request; never pass art or a description of the zone's art to a role, no mass rerun, no priority, at most 2 send-backs per role. Signing (section 6.4). Links to the files below. |
| `queue.md` | Pickup in both modes, claiming, counting maps toward N, starter notes for new maps, and the exact `gh` commands. |
| `run.md` | One map: `stale`, building a sandbox (`--force` or `--from-failed`), starting a role agent (Claude Code and Codex), what its prompt holds, recording `pending`, checking the issue between roles. |
| `review.md` | Reviewing a role against the notes diff, what counts as handled, writing feedback, send-backs, and the give-up comment. |
| `pr.md` | Branch name, commits, sheets, recording the approval, the PR body template, the issue's labels after the PR, and change requests on the PR (6.5). |
| `setup.md` | A new runner's setup (section 8). |

The skill uses only `git`, `gh`, and `python -m tools.mapgen`. It uses no shell pipes, no shell globs and no shell-specific variables, so it runs the same on Windows, Linux and macOS. It filters `gh` output with `--json` and `--jq`. It writes comment and PR bodies to files under `build/pipeline/` and passes them with `--body-file`.

## 4. The Action

### 4.1 Workflow

`.github/workflows/pipeline-issues.yml`:

```yaml
name: Pipeline issues
on:
  push:
    branches: [master]
    paths: ['zones/**/*.notes.json']
permissions:
  contents: read
  issues: write
jobs:
  file:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
        with:
          fetch-depth: 0
      - run: python .github/scripts/pipeline_issues.py
        env:
          GH_TOKEN: ${{ github.token }}
          BEFORE: ${{ github.event.before }}
          AFTER: ${{ github.sha }}
          PUSHER: ${{ github.event.pusher.name }}
```

It uses `GITHUB_TOKEN` only. It sets no `concurrency` group, because GitHub keeps one pending run per group and drops the others, which would lose a push. Two pushes close together may both open an issue for one zone; the script's last step closes the newer one (4.2).

### 4.2 Script

`.github/scripts/pipeline_issues.py` uses the standard library and the `gh` CLI that the runner already has. In order:

1. **Changed notes.** `git diff --name-only BEFORE AFTER -- zones/*/map*/*.notes.json`, deleted files included. If `BEFORE` is all zeros or not in the checkout (`git cat-file -e` fails, as after a force push), it diffs against `AFTER`'s first parent.
2. **Skip approved notes.** It drops a changed notes file whose blob at `AFTER` (`git rev-parse AFTER:<path>`) equals the notes blob in the inputs of its role's last approval in `<role>.status.json` at `AFTER`. That change came in with its own approval, from a merged pipeline PR (6.5), so there is nothing to queue. A deleted notes file is never dropped. A zone with no files left gets no issue and no comment.
3. **Group by zone.** Each path `zones/<z>/map<N>/<role>.notes.json` gives the zone, the map key (`<z>` when `metadata/zones/<z>.json` lists one map, else `<z>_<N>`) and the role.
4. **Labels.** If `gh label list` lacks `pipeline` or `needs-human`, it creates them:
   - `pipeline`: "Notes changed; the map pipeline queue picks this zone up".
   - `needs-human`: "The pipeline gave up; read the last comment".
5. **Per zone.** It lists open issues labelled `pipeline` (`gh issue list --label pipeline --state open --limit 1000 --json number,body,createdAt`) and matches the marker `<!-- pipeline-zone: <z> -->` in the body.
   - **Found**: it comments on the oldest match (4.4).
   - **None**: it opens a new issue (4.3), labelled `pipeline`.
6. **Duplicates.** After opening an issue, it lists again. If the zone now has two open matches, it closes the newer with "Duplicate of #<older>" and adds its change line to the older as a comment.

Every `gh issue list` in this spec and the skill passes `--limit 1000`; the default is 30.

It never edits issue text, assignees or other labels. It reads the zone name from the first-line comment of `metadata/zones/<z>.json`, and falls back to `zone <z>`.

Its pure parts (path parsing, the approved-notes test, the marker, the bodies) get unit tests beside it. They run with `python -m unittest` on any OS.

**It cannot loop.** Notes are human instructions only. Roles never write them (6.1). The one way a pipeline PR changes a notes file is a reviewer's change request (6.5), and that PR also records an approval with the new notes blob, so step 2 drops it when the PR merges. Issues and comments made with `GITHUB_TOKEN` start no workflow either.

### 4.3 Issue

Title: `Pipeline: Lower Jeuno (245)`. Body:

```
<!-- pipeline-zone: 245 -->
Notes changed for Lower Jeuno (245). This issue puts the zone in the map pipeline queue. An agent with the
remapster-pipeline skill picks it up and decides what to run from `python -m tools.mapgen stale <map>`,
never from this text.

Maps: `245` (zones/245/map1)

### Changes
- abc1234, pushed by Akaden: `245` cartographer, decorator. Diff: <compare link>
```

The marker is `<!-- pipeline-zone: <zone id> -->`, alone on the first line. Zone ids are plain integers.

**Multi-map zones.** There is one issue per zone. "Maps" lists every `zones/<z>/map<N>/` folder at `AFTER`, by map key (`151_1` (zones/151/map1), `151_2` (zones/151/map2)). Each change line names the maps whose notes changed and the roles for each.

### 4.4 Comment

```
Notes changed in abc1234, pushed by Akaden.

- `151_1`: cartographer
- `151_2`: surveyor, decorator

Diff: https://github.com/<owner>/<repo>/compare/<BEFORE>...<AFTER>
```

The roles listed are those whose notes file changed. `stale` adds the later roles at run time. The pusher is written without `@`, so the comment notifies nobody.

## 5. Pickup

The person tells their agent one of:

- **"pipeline"** (or "pick N maps for the pipeline"): take open `pipeline` issues.
- **"new maps"**: start zones that have never run.

If the request names neither, the orchestrator asks which one before doing anything. If no N is given, it asks for that too.

### 5.1 Pipeline mode

1. List open issues labelled `pipeline`, without `needs-human`, with no assignee, oldest first. If the person named zones, keep only those.
2. Skip a zone if any of its maps has an open PR from a `pipeline/<map key>-` branch (6.1): `gh pr list --state open --json headRefName` and a `startswith` test in `--jq`. That map's earlier run is still under review.
3. **Claim**: `gh issue edit <n> --add-assignee @me`. Read the issue again. If anyone else is now assigned too, unassign yourself and skip it. Two runners racing for one issue both skip it, and the next pickup gets it. Two sessions on one GitHub account can't tell each other apart this way, so run one queue session per account at a time.
4. Count the zone's maps toward N. Stop claiming when the count reaches N. The last zone may take the count past N, because a zone is claimed whole.
5. Run each claimed issue in turn (section 6), one map at a time.

### 5.2 New-maps mode

1. A zone is new when `metadata/zones/<z>.json` lists at least one map, and the repo has no `zones/<z>/map*/*.status.json` and no open `pipeline` issue for it. Take the new zones with the lowest ids, or the zones the person named, until their maps reach N. There is no skip list.
2. **Starter notes.** For each map, write `zones/<z>/map<N>/surveyor.notes.json` with one note:
   ```json
   {"id": "first-run", "by": "runner", "at": "<date>", "kind": "note",
    "applies_to": {"name": "map"}, "text": "First pipeline run of this map.", "why": "new maps pick"}
   ```
   Run `python -m tools.mapgen notes <map>` on each map. Commit them in one commit, `Map generation: start <zone names> in the pipeline`, and push straight to `master`; the runner needs push rights there (section 8).
3. Wait for the Action to open the issues. Poll `gh issue list --label pipeline` every 30 s, for up to 10 minutes. If an issue doesn't appear, stop and tell the person. The notes are on `master`, so the issues can be picked up later in pipeline mode.
4. Claim and run those issues as in 5.1, steps 3 and 5.

The starter note is written by the person's agent on the person's word. It is a human instruction like any other note. Its `by` is `runner`, not a name: the leak check (`sandbox.TRACES`) matches "Spalose" anywhere in a notes or status file, `by` included (section 11).

## 6. Running one issue

**Removed 2026-12-19** (tooling plan, P2): `drawcheck` and `decorcheck` are gone, so the cartographer's and decorator's `agent-out` copies after `verify`; the surveyor's cover check and `compose` are the stages that can fail. `check` is a report and no step of the review loop. A loop has up to 8 reviews. Struck text is kept for the record; this section is rewritten with the loop and session work (the agent launch, `--force`, `--from-failed`).

For each claimed issue, with zone `z`:

1. `git switch master` and `git pull`. Note HEAD as the base.
2. Read the zone's maps from the marker and `metadata/zones/<z>.json`, never from the issue's prose.
3. For each map, run `python -m tools.mapgen stale <map>`.
   - **Nothing stale on every map**: comment "Nothing is stale at `<base>`; closing.", unassign, and close the issue.
   - A map with nothing stale gets no PR, and the zone's PRs say so.
4. For each map with stale roles, on branch `pipeline/<map key>-<n>` from the base:
   1. **Data.** Run the data stages for the map (1.1). If they fail, give up on the map (section 7).
   2. For each stale role, in pipeline order (surveyor, cartographer, decorator):
      1. **Issue check.** Read the issue state. If it was closed meanwhile, stop (6.3).
      2. Build the sandbox with `agent-in <map> --role <role>`:
         - first attempt: `--force`, since `agent-out` leaves `out/` in place and an earlier run's sandbox would block a plain `agent-in`. This discards any sandbox kept from an earlier give-up; its comment keeps the evidence. The one exception is the same session resumed after a give-up whose role failed `agent-out` (section 7), which uses `--from-failed`;
         - send-back after an `agent-out` failure: `--from-failed`. If the attempt left no main output in `out/`, `--from-failed` refuses, and the send-back uses `--force`;
         - send-back after a review failure: `--force`. `agent-out` already put the rejected attempt in `zones/`, so `agent-in` places it as the previous output.
      3. Start the role agent. Its prompt holds the map key, the sandbox path, and on a send-back the feedback text (6.2). Nothing else.
         - Claude Code: the Agent tool with `subagent_type: remapster-<role>`. Don't override the model or effort. The agent definition pins Opus at medium effort.
         - Codex: one `codex exec` per attempt, as in SPEC 22.5, with the body of `.claude/agents/remapster-<role>.md` as `developer_instructions`. Not `spawn_agent`, which gives the child the parent's tools. The orchestrator reads the role's reply from the `-o` file.
      4. When it returns, run `agent-out <map> --role <role>`. ~~If its check fails, `agent-out` records the failure and the orchestrator decides, rerun or accept (6.2, SPEC 22.7). If it passes, or the orchestrator accepts the attempt, commit~~ the outputs as they are: `Map generation: <zone name> <role>, attempt <k>, pipeline run for #<n>`.
      5. Review the output (6.2). On a pass, record it under `pending` in the role's status file (who: `runner`, why: "queue run, awaiting PR"), so the next role can build on it, and commit that.
   3. **Review loop** (SPEC 27). After the decorator: `compose`, ~~`check`,~~ then the reviewer, and the loop of 6.2 until it ends as completed. `python -m tools.mapgen next <map>` names each step and its commands; follow it until it says `done`. Commit after each step as in 4.2.4.
   4. Run the sheets command for the map and commit `docs/mapgen/sheets/<z>/map<N>/`. Then check the `review` notes against the sheets (6.2).
5. When every map has run, open the zone's PRs (6.4), one per map that finished.
6. If every map has a PR or nothing stale, remove the `pipeline` label from the issue. A later notes change then opens a new issue, which waits in step 5.1.2 until these PRs are merged or closed. The issue stays assigned and open until a PR closes it.

### 6.1 Branches, commits and the notes rule

- One branch and one PR per map: `pipeline/<map key>-<issue n>` (`pipeline/245-12`, `pipeline/151_2-31`). The issue number keeps the name new even when an old branch from a merged or abandoned run still exists.
- Commit messages follow the house style (`Map generation: ...`) and the runner's own trailer rules.
- **No notes from roles.** A role output that changes a `*.notes.json` fails review. Under the queue, roles hand facts forward in their status files, never as notes (section 11). The orchestrator writes a note on a pipeline branch only to record a reviewer's change request (6.5). The one exception is the reviewer role: its `agent-out` writes its findings as `fix` notes (SPEC 27, 6.2).

### 6.2 Review

After each role, the orchestrator checks the output against the notes diff, the notes for that role that changed since its last approval. The approval records the notes file's blob, so the diff is `git diff <approved blob> <blob at base>`: two blobs, no commit needed, which still works after a squash merge. For a role with no approval, every note counts. For each note in the diff it finds evidence that the role handled it:

- a decision or finding in the role's status file that names the note's id;
- for `draw` notes, the output where the note asks, judged by eye on the sheets or with `ximap`: a note is an instruction the role follows with judgement, with exact px ranges, none, or a direction in words (SPEC 18, amended 2026-12-17). Nothing in the output carries the note's id;
- for `exclude` and `floor` notes, the check's own row for them;
- for `review` notes, the spot's crop in the sheets. The sheets are built after the last role, so these are checked then. A missing crop sends back the last role that ran.

A note the role declined, with a reason in its status file, counts as handled. The PR table shows it as declined.

**Failures: the orchestrator decides** (SPEC 22.7, the owner's decision of 2026-12-17). When a stage fails (`agent-out` of a role, `compose`~~, the final `check`~~), the failure is recorded and `mapgen next <map>` shows the errors and two choices with their commands: rerun the stage (for a role `agent-in --from-failed`~~; for a failed check, a rerun of the role its errors point at, then compose and check~~), or `mapgen accept <map> <stage> --by runner --why '...'`, which takes the result as it is. The orchestrator picks, and for a rerun how many more runs to try, up to the cap: at most 3 extra runs per stage per review loop, unless the owner raises it (`mapgen reruns <map> --cap N --by OWNER`). After the cap only an accept goes on. An accept is recorded in the role's status file ~~(for check, `reviewer.status.json`)~~ with who, when, why and the errors let through, and the check report and `mapgen stale <map>` list it; the PR body lists every accept (6.4). ~~A failing final check comes before the review: the reviewer reviews only a map whose check passed or was accepted.~~

**Send-back.** If a note lacks evidence, or the orchestrator reruns a role whose `agent-out` failed, the role is sent back: a fresh role agent with a new sandbox (step 4.2.2) and feedback text. The text names each unhandled note by id and says what is missing, in words. For an `agent-out` failure it quotes the check's errors and can point at the stretches and pieces the check report lists, which the new sandbox holds in `previous/`. It adds no measurements beyond what that report prints. It follows the notes' leak rule: no Spalose art, no description of his map of the zone, and none of the words in `sandbox.TRACES`.

What the new sandbox starts from:
- after a review failure, the rejected attempt, which step 4.2.4 committed and `agent-in --force` places as the previous output;
- after an `agent-out` failure, the failed attempt. `agent-in --from-failed` puts its outputs where the previous ones go, and its notes, findings and~~, for the cartographer and decorator, last check report~~ in `previous/` (SPEC 22.3). ~~The attempt gets fresh rounds.~~

Before 2026-12-17 a role could be sent back at most 2 times, and a failed third attempt gave up on the map. Now a stage gets its first run and at most 3 extra runs after failures per review loop (the cap above)~~; each attempt has its own 3 check rounds, so the two limits don't share a count~~. When the cap is used, the orchestrator accepts the result with its reason; no stage failure gives up on the map.

**The review loop** (SPEC 27). After the decorator, `compose` ~~and `check`~~, the reviewer role reviews the composed map. Its `agent-out` decides, by the owner's rule:
- any finding of medium severity or worse: every finding of the review, low ones included, becomes a `fix` note in the notes of the role it names. The earliest role named runs next (a send-back with `agent-in --force`, its feedback naming the note ids), then every later role, `compose`, `check` and the reviewer again. Each role's run is reviewed against its notes as above, so it must name each `fix` note's id in a finding;
- only low findings, or none: the loop ends as completed, and the low findings go in the PR body for the owner.

~~A loop has at most 3 reviews. After the fixes for the 3rd, the loop ends as completed without a 4th review~~, never as a give-up. `mapgen next <map>` names every step of the loop, and `reviewer.status.json` records each review, its findings and the role each went to. The PR body adds a "Review loop" table: per review its findings by severity and the roles they went to, and the low findings left for the owner.

**Reviewing again before the PR is published.** When Akaden or Spalose see a problem in a finished run, they add notes (`notes add <map> --role R ...`, or `--role reviewer` for something only to look at) and run `mapgen review <map> --by WHO`. That opens a new loop of up to 3 reviews, which checks the map against the new notes first. Earlier loops stay on record.

### 6.3 Issue closed meanwhile

If the issue is closed before a role starts or before the PRs open, the orchestrator stops. It pushes the branches as they are, comments on the closed issue with the branch names and the roles it finished, and unassigns itself. It opens no PR.

### 6.4 The PRs

Once every map of the zone has run, for each map that finished, the orchestrator pushes its branch, opens the PR, then records the approvals. For each role run, it adds an approval to the role's status file with the PR URL and the input blobs on the branch (phase 1's format). The approval takes effect when the PR merges. Until then it exists only on the branch. Now `python -m tools.mapgen notes <map>` must be clean. It commits as `Map generation: <zone name> approvals point at <PR URL>`, then pushes again.

Title: `Map generation: <zone name> (<map key>), pipeline run for #<n>`. Body:

```
Closes #<n>

Pipeline run for Lower Jeuno (245), map `245`, from master at <base>.

### Roles run
| role | stale because | attempts | result |
|---|---|---|---|
| cartographer | cartographer.notes.json changed | 2 | agent-out passed after 2 check rounds; review passed |
| decorator | follows the cartographer | 1 | agent-out passed after 1 check round; review passed |

### Notes
| note | role | asked | how it was handled | evidence |
|---|---|---|---|---|
| tenshodo-hall | cartographer | draw the Tenshodo HQ hall | drawn as room 456 with doors _6tc, _6tf | finding tenshodo-hall; sheet room-456.webp |

### Failures the orchestrator accepted
(only when there are any: each accept from `mapgen stale <map>`, with the stage, the loop, who, when, why and every error let through; SPEC 22.7)

### Review sheets
docs/mapgen/sheets/245/map1/ (links to each image)

### Merging
Merging approves every role run here. The status files record this PR's URL as the approval.
To ask for changes, comment on this PR. <runner> resumes this run, which records your request as a note and pushes the fixes here.
Resume: <agent> session `<session id>`, `<resume command>` in `<folder>` on <runner>'s machine.

<signature>
```

**Multi-map zones.** The PRs open only after every map of the zone has run (step 5), so the orchestrator knows the outcome when it writes them. If every map finished, each PR says `Closes #<n>`. The first merge closes the issue; the other PRs stand on their own and still block pickup of their maps (5.1.2). If it gave up on any map, the PRs say `Refs #<n>`, the issue stays open with `needs-human`, and the resumed run's PR says `Closes #<n>`.

**Signing.** Issue comments and PR bodies follow the runner's own attribution rules. When Akaden's bot runs the queue, that is the github-attribution skill: the "via Remy" line ends every issue comment and PR body. Other runners sign as themselves. The skill states the rule and does not hard-code Remy.

**On merge.** GitHub closes the issue through `Closes #<n>`. The approvals on `master` now name the merged PR, so `stale` reports nothing for the roles run. If the PR changed notes (6.5), the Action drops them as approved and files nothing. Nothing else runs.

### 6.5 Change requests on the PR

The PR body records how to resume the run: the agent (Claude Code or Codex), its session id, the command (`claude --resume <id>` or `codex resume <id>`), the folder, and the runner. A reviewer who wants changes comments on the PR. The runner resumes that session on the same branch. If the session is gone, any runner may start a fresh orchestrator on the branch with "continue PR #<m>"; it reads the PR and its comments and does the same.

The resumed orchestrator:
1. **Records the request as a note.** It adds a note for each role the request is about to that role's `<role>.notes.json` on the PR branch: `by` is `reviewer` (or `owner` for Akaden), `why` is "review of PR #<m>", and the text says what the reviewer asked, in the notes' leak rule. The instruction stays on record, so a later rerun of the map does the same. It runs `notes <map>` and commits the notes alone.
2. **Runs what is stale.** The new notes blob differs from the approval the PR recorded, so `stale <map>` lists that role and every later one. It runs them as in step 4.2 of section 6, with review against the new notes. A change request resets the send-back count.
3. **Updates the PR.** It rebuilds the sheets, replaces the approvals with new ones holding the new input blobs and the same PR URL, pushes to the same branch, edits the PR body's tables, and replies on the PR with what changed.

If the run can't meet the request in 3 attempts, it replies on the PR with the evidence, as in section 7, and leaves the PR open for the reviewer. A request that is a question, not a change, gets a reply and no note.

A zone PR goes through as many rounds of change requests as it needs. It merges only once the reviewer finds the map good.

When the PR merges, its notes and its approvals arrive together. The approval holds the new notes blob, so `stale` reports nothing and the Action's step 2 drops the notes change: no issue is filed or kept.

### 6.6 Fixes to the tools

A run may find a bug in the tools, a check or a skill. The fix never goes on a zone branch. It goes in its own PR from `master`, and that PR merges first. While the fix PR waits for a human to merge it, the run gives up on the map (section 7) with `needs-human`, and the comment links the fix PR. Once it has merged, the resumed run rebases each open zone branch onto `master`, pushes with `--force-with-lease`, and goes on.

## 7. Giving up

The orchestrator gives up on a map when something outside the roles fails (the surveyor's data stages, `gh`, a push), or when the map needs a tool fix whose PR is not merged yet (6.6). Before it releases the claim, it:

1. pushes the branch as it is;
2. keeps the failed role's sandbox. It never runs `agent-in --force` on it, so the resumed session can start from the failed attempt. A new run on the map starts each role with `--force` and discards it (step 4.2.2); the comment keeps the evidence;
3. comments on the issue with:
   - the map and role, and each attempt's result: agent-out's errors, or the notes the review found unhandled, with the feedback it sent;
   - what needs a human: an approval, a decision, a note to change, or a tool-fix PR to merge, with its link;
   - how to resume: the agent (Claude Code or Codex), its session id, the command (`claude --resume <id>` or `codex resume <id>`), the folder to run it in, and whose machine it is on. After an `agent-out` failure it also says that `agent-in <map> --role <role> --from-failed` starts from the kept sandbox;
   - the branch name;
4. adds `needs-human` and removes itself as assignee.

The other maps of the zone go on, and get PRs as in 6.4.

**Resuming.** When a human answers on the issue, the runner resumes that session. The orchestrator reads the answer, removes `needs-human`, assigns itself again, and goes on from the failed role. If that role failed `agent-out`, its next attempt starts with `agent-in --from-failed`. The answer may grant one more attempt or approve the output as it stands. A human answer resets the send-back count for that role. If the answer is a notes change on `master`, the Action comments on this issue, and the resumed run takes the new notes from `stale`.

Pickup never takes a `needs-human` issue (5.1.1).

## 8. Setup notes for a new runner (outline)

`setup.md` in the skill, for Spalose and anyone after him:

1. **Repo and tools.** Clone with write access, including direct push to `master` for starter notes. Install Python with `uv`, and the tools in `tools/mapgen/README.md`.
2. **GitHub.** `gh auth login` as yourself, with the `repo` scope. Check with `gh issue list --label pipeline`.
3. **Role agents.** Claude Code finds `.claude/agents/` in the checkout, so it needs no setup. Codex needs nothing beyond the link below: each role runs as its own `codex exec` and reads its pinned skill in the sandbox.
   - Role agents still load the runner's global CLAUDE.md files and auto-memory (SPEC 22.5). Keep them free of anything that conflicts with the role, or run where there are none.
4. **Codex only.** Codex reads `.agents/skills`, not `.claude/skills` (tested with Codex 0.177.4). Make the link once from the repo root (create the `.agents` folder first), then keep it out of git with a line `.agents/skills` in `.git/info/exclude`:
   - Linux and macOS: `mkdir .agents` then `ln -s ../.claude/skills .agents/skills`
   - Windows: `md .agents` then `mklink /D .agents\skills ..\.claude\skills` in `cmd`, with Developer Mode on.
5. **FFXI and Recast.** Every role needs the data stages, so every runner needs an FFXI install and the Recast fetch, set up as the surveyor skill's local settings say.
6. **Signing.** Your issue comments and PRs carry your own name. You need no Remy line.
7. **Check.** Ask the agent "pick 1 map for the pipeline" on a zone Akaden names, and watch it reach a PR.

## 9. Done when

Preconditions: PR #8 is merged, so `zones/` is on `master`, and 245's approvals are recorded again in the new input format, with the notes blobs.

- The Action, on a push that changes 245's notes, opens one issue with the marker, and a second push comments on it. The script's tests pass.
- One run on 245 goes from "pick 1 map for the pipeline" to a PR with no human step, and its merge leaves `stale 245` empty.
- A change request on that PR, resumed from the PR body's command, adds a note, pushes to the same branch, and its merge files no issue.
- A forced failure (a role told to fail) ends with a `needs-human` comment that a person can resume from.
- Spalose completes one run with Codex on his own machine.

## 10. Where phase 3 plugs in

A scheduler would start the orchestrator with "pick N maps for the pipeline" and no person present, using the same skill. Priority would only change the sort order in 5.1.1 and 5.2.1. Nothing in this spec has to change for either.

## 11. Who changes what

**The phase 1 worker (PR #8)**, already planned:
- the role skills `remapster-surveyor`, `-cartographer`, `-decorator`;
- real input blobs in status files;
- `stale <map>`;
- approvals that record a merged PR URL;
- the sheets command and `docs/mapgen/sheets/`;
- the surveyor's local settings.

**Asked of PR #8 by this spec.** If PR #8 lands without them, the phase 2 implementation adds them:
- `stale` counts a role with no status file as stale, so a new map runs every role.
- Each role's check accepts an upstream `pending` output with a warning, also when the upstream role has no approval at all. ~~Today `decorcheck` fails `floorplan` on a map whose drawing was never approved, before it looks at `pending`. The cartographer's approval or `pending` entry must still carry the `drawing.svg` blob for `decorcheck` to compare.~~
- Under the queue, the role skills say that roles write findings to their status file, never to a notes file. This narrows SPEC 18's "any role may write notes for a later one" to people only. `agent-in` or the brief then gives each role the upstream roles' findings, leak-checked, since today the brief never reads status files.
- The leak check skips the `by` field of notes and status entries, so a runner named Spalose can sign them. Until then the queue writes `runner`.
- The tools write `pending` and approvals through a command (`notes pending`, `notes approve --pr <url>`), so the orchestrator never edits status JSON by hand.

**Settled by PR #21 (SPEC 22).** Phase 2 builds on these and repeats none of the old rules:
- Tracing is allowed when it speeds the work up. `measure.py` sits in the cartographer's and decorator's sandboxes beside `view.py`. A scratch script still may not import the pipeline's code.
- `agent-in --from-failed`, and short check reports that list every problem.
- The role agents in `.claude/agents/`, on Opus at medium effort until results are consistent.

**The phase 2 implementation:**
- `.claude/skills/remapster-pipeline/` (SKILL.md, queue.md, run.md, review.md, pr.md, setup.md);
- `.github/workflows/pipeline-issues.yml`, `.github/scripts/pipeline_issues.py` and its tests;
- a line in `tools/mapgen/README.md` and SPEC.md section 18 pointing here;
- confirming how Claude Code and Codex each read their own session id for the resume command. How Codex runs a role is settled in SPEC 22.5.

## 12. Answered questions

Akaden answered Q1 to Q3 on 2026-12-15 and Q4 and Q5 on 2026-12-16. The text above follows the answers.

| # | Question | Answer |
|---|---|---|
| Q1 | Can starter notes go straight to `master`? | Yes, direct push (5.2). |
| Q2 | How does a PR reviewer ask for changes? | Comment on the PR; the runner resumes the run, which records the request as a note and pushes fixes to the same branch (6.5). |
| Q3 | Should new-maps mode skip some zones? | No skip list. Lowest zone id first (5.2). |
| Q4 | May a new run discard a sandbox kept from an earlier give-up? | Yes. A new run starts each role with `agent-in --force`; the give-up comment keeps the evidence (6, step 4.2.2; 7). |
| Q5 | What does a run do while a tool-fix PR waits for a human merge? | It gives up on the map with `needs-human`, and the comment links the fix PR (6.6, 7). |

Akaden's direction of 2026-12-16, with PR #21:
- Tracing is allowed when it speeds things up (section 11).
- Every role agent runs on Opus at medium effort until results are consistent (6, step 4.2.3).
- Tool fixes go in their own PRs and merge first, then zone branches rebase (6.6).
- Each zone PR iterates until its map is good, and only then merges (6.5).
