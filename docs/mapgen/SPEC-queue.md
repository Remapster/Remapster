# Map generation pipeline, phase 2: the queue

Status: draft, 2026-12-15, updated 2026-12-16 for the process changes of PR #21 (SPEC section 22) and 2026-12-17 for the reviewer's loop (SPEC section 27, 6.2). Nothing in it is built. [SPEC.md](SPEC.md) has the pipeline for one map: the roles, the review loop (section 27) and the run (section 29). This spec adds the queue that runs it on many maps, started by hand. Phase 3 (scheduled runs, priority) is out of scope; section 10 says where it would plug in.

## 1. What phase 2 adds

Today a coordinator runs one map at a time (`mg run`, `mg wait`). Phase 2 lets Akaden or Spalose tell their agent (Claude Code or Codex) "pick 5 more maps for the pipeline", and the agent runs every stale role on those maps with no human in between. The one human check is the pull request at the end. Merging it is the approval.

Phase 2 adds four things:

- **An Action** that opens or updates one issue per zone when someone pushes a change to a zone's notes on `master` (section 4).
- **An orchestrator skill**, `.claude/skills/remapster-pipeline/`, that any main agent in the repo can load (section 3).
- **The run flow**: claim an issue, run its maps, open one PR per map, or give up with a comment (sections 5 to 7).
- **Setup notes** for a second runner, Spalose (section 8).

The default branch of this repo is `master`. The owner's decisions say "main"; this spec means `master` wherever they say main.

**What does not change.** The roles, their sandboxes, the review loop and the run stay as SPEC.md has them. Phase 2 changes no file under `tools/mapgen/`, except for the requests in section 11 that PR #8 does not cover. A fix to the tools found during a run goes in its own PR (6.6).

**Never, by rule:**

- requeue maps because a role's skill or instructions changed;
- a script that reruns many maps at once;
- priority. Pickup is oldest issue first, or lowest zone id first for new maps, with no skip list. A zone whose data stages fail goes to `needs-human` (section 7).

### 1.1 What phase 2 relies on from phase 1

| Command or file | Phase 2 uses it to |
|---|---|
| `zones/<zone>/map<N>/<role>.notes.json` | know what people asked for. Only people edit notes. A change on `master` triggers the Action. |
| `zones/<zone>/map<N>/<role>.status.json`, with the real input blobs of each run (notes and upstream files) | let `stale` decide what to run, and record each run's approval |
| `python -m tools.mapgen stale <map>` | list the roles to run on a map: every role with an input blob that differs from HEAD, and every role after it. Skill edits never count. A role with no status file counts as stale (section 11). |
| `python -m tools.mapgen notes <map>` | check the format and leak rule of starter notes, and of the status files once the approvals are recorded (6.4). Mid-run it reports the approvals the run is replacing. |
| `.claude/skills/remapster-surveyor`, `-cartographer`, `-decorator` (SKILL.md and detail files) | give each role its instructions. `agent-in` pins a copy in the sandbox, and the role agent reads that copy. |
| `.claude/agents/remapster-<role>.md` (SPEC 22.5) | define each role agent: tools `Bash, Read, Write, Edit`, Opus at medium effort, and a short body that points at the pinned skill |
| `run <map>`, `wait <map>` (SPEC 29) | run the map: the data stages, the roles, the review loop, the commits, the review sheets and the PR's text. `wait` goes on until the run ends or stops |
| `next <map>`, `accept`, `reruns`, `review`, `decide` (SPEC 27, 29) | say why a run stopped; let it go on; open a new review loop after a change request; log a decision |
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
                                       │           then the reviewer, until no medium finding is open (`mg run`, `mg wait`)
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
| `SKILL.md` | When to load it ("pipeline", "new maps", "pick N maps", "continue PR #m"). The two modes and the rule to ask when the person names neither. The run loop in ten lines. The hard rules: roles never touch notes, and the orchestrator writes one only for a PR change request; never pass art or a description of the zone's art to a role, no mass rerun, no priority. Signing (section 6.4). Links to the files below. |
| `queue.md` | Pickup in both modes, claiming, counting maps toward N, starter notes for new maps, and the exact `gh` commands. |
| `run.md` | One map: `stale`, `mg run` and `mg wait`, checking the issue between roles, and what to do at a stop. The rest is the skill `remapster-coordinator`. |
| `review.md` | Change requests on the PR (6.5) and the give-up comment. |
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

How one map runs, and what a stop means, is the skill `remapster-coordinator` and SPEC 27 and 29; this section has only what the queue adds. `mg` is `./mg` at the repository root.

For each claimed issue, with zone `z`:

1. `git switch master` and `git pull`. Note HEAD as the base.
2. Read the zone's maps from the marker and `metadata/zones/<z>.json`, never from the issue's prose.
3. `mg stale <map>` for each map.
   - **Nothing stale on every map**: comment "Nothing is stale at `<base>`; closing.", unassign, and close the issue.
   - A map with nothing stale gets no PR, and the zone's PRs say so.
4. For each map with stale roles, on branch `pipeline/<map key>-<n>` from the base: `mg run <map>`, then `mg wait <map>`, until the run ends. mg decides what runs: the roles whose inputs changed and every later one, or, on a finished map where only notes changed, a review loop. It also makes the commits and the review sheets. Meanwhile the orchestrator:
   - reads the issue's state now and then, and stops if it was closed (6.3);
   - answers a stop (6.2).
5. When every map has run, open the zone's PRs (6.4), one per map that finished.
6. If every map has a PR or nothing stale, remove the `pipeline` label from the issue. A later notes change then opens a new issue, which waits in step 5.1.2 until these PRs are merged or closed. The issue stays assigned and open until a PR closes it.

### 6.1 Branches, commits and the notes rule

- One branch and one PR per map: `pipeline/<map key>-<issue n>` (`pipeline/245-12`, `pipeline/151_2-31`). The issue number keeps the name new even when an old branch from a merged or abandoned run still exists.
- mg commits as the runner's `ownerName` and `ownerEmail`, with `commitTrailer`.
- **No notes from roles.** Roles answer findings and hand facts on in their own files (SPEC 29), never as notes. The orchestrator writes a note on a pipeline branch only to record a person's change request (6.5). What it sees or decides itself goes to `mg decide`.

### 6.2 Review and stops

The reviewer reviews (SPEC 27). It answers every note that is new since the map's last loop, so the orchestrator checks nothing against the notes itself, and sends no role back.

When a stage has used its extra runs, only the owner raises the cap (SPEC 22.7). The orchestrator may let a surveyor's trim through (`mg accept <map> surveyor --by runner --why '...'`); the PR lists it. On any other stop it cannot clear itself, it gives up on the map (section 7).

### 6.3 Issue closed meanwhile

If the issue is closed before a role starts or before the PRs open, the orchestrator stops. It pushes the branches as they are, comments on the closed issue with the branch names and the roles it finished, and unassigns itself. It opens no PR.

### 6.4 The PRs

Once every map of the zone has run, for each map that finished, the orchestrator pushes its branch, opens the PR, then records the approvals: `mg notes approve <map> --role R --by runner --pr <PR URL>` for each role that ran. The approval takes effect when the PR merges. `mg notes <map>` must be clean. It commits as `Map generation: <zone name> approvals point at <PR URL>`, then pushes again.

Title: `Map generation: <zone name> (<map key>), pipeline run for #<n>`. Body: the run's `pr/body.md`, with this before it and the signature after it:

```
Closes #<n>

Pipeline run for <zone name> (<zone>), map `<map key>`, from master at <base>.

Merging approves every role run here. To ask for changes, comment on this PR: <runner> goes on with this run
(`<run>` on their machine), records your request as a note and pushes the fixes here.

Review sheets: docs/mapgen/sheets/<zone>/map<N>/
```

**Multi-map zones.** The PRs open only after every map of the zone has run (step 5), so the orchestrator knows the outcome when it writes them. If every map finished, each PR says `Closes #<n>`. The first merge closes the issue; the other PRs stand on their own and still block pickup of their maps (5.1.2). If it gave up on any map, the PRs say `Refs #<n>`, the issue stays open with `needs-human`, and the resumed run's PR says `Closes #<n>`.

**Signing.** Issue comments and PR bodies follow the runner's own attribution rules. When Akaden's bot runs the queue, that is the github-attribution skill: the "via Remy" line ends every issue comment and PR body. Other runners sign as themselves. The skill states the rule and does not hard-code Remy.

**On merge.** GitHub closes the issue through `Closes #<n>`. The approvals on `master` now name the merged PR, so `stale` reports nothing for the roles run. If the PR changed notes (6.5), the Action drops them as approved and files nothing. Nothing else runs.

### 6.5 Change requests on the PR

A reviewer who wants changes comments on the PR. The runner goes on with the same run on the same branch. On another machine, or with the run archived, any runner may start a new orchestrator on the branch with "continue PR #<m>"; the roles then start new sessions from what is in `zones/`.

The orchestrator:
1. **Records the request as a note** for each role it is about: `mg notes add <map> --role R --by <who asked>` (never `reviewer`: that is the role), with `--why "review of PR #<m>"` and the request in the reviewer's words, within the notes' leak rule. A request about one finding is `mg findings reply`.
2. **Runs a new review loop**: `mg review <map> --by runner`, then `mg run` and `mg wait`. The reviewer checks the map against the new notes first.
3. **Updates the PR**: pushes to the same branch, records the approvals again with the same PR URL, replaces the body with the new `pr/body.md`, and replies on the PR with what changed.

If the loop ends without meeting the request, it replies on the PR with the open findings and leaves the PR open for the reviewer. A request that is a question, not a change, gets a reply and no note.

A zone PR goes through as many rounds of change requests as it needs. It merges only once the reviewer finds the map good.

When the PR merges, its notes and its approvals arrive together. The approval holds the new notes blob, so `stale` reports nothing and the Action's step 2 drops the notes change: no issue is filed or kept.

### 6.6 Fixes to the tools

A run may find a bug in the tools, a check or a skill. The fix never goes on a zone branch. It goes in its own PR from `master`, and that PR merges first. While the fix PR waits for a human to merge it, the run gives up on the map (section 7) with `needs-human`, and the comment links the fix PR. Once it has merged, the resumed run rebases each open zone branch onto `master`, pushes with `--force-with-lease`, and goes on.

## 7. Giving up

The orchestrator gives up on a map when a stop stays after 6.2, when something outside the roles fails (the data stages, `gh`, a push), or when the map needs a tool fix whose PR is not merged yet (6.6). Before it releases the claim, it:

1. pushes the branch as it is;
2. keeps the run folder: the sandboxes and sessions in it are what a resumed run goes on from;
3. comments on the issue with the map, what `mg next <map>` says, what needs a human (a decision, a note to change, or a tool-fix PR to merge, with its link), the branch, and whose machine the run is on;
4. adds `needs-human` and removes itself as assignee.

The other maps of the zone go on, and get PRs as in 6.4.

**Resuming.** When a human has answered on the issue, the runner removes `needs-human`, assigns itself again, carries out the answer (a higher cap, an accept, a note) and runs `mg run <map>`. If the answer is a notes change on `master`, the Action comments on this issue, and the branch takes the notes from `master` first.

Pickup never takes a `needs-human` issue (5.1.1).

## 8. Setup notes for a new runner (outline)

`setup.md` in the skill, for Spalose and anyone after him:

1. **Repo and tools.** Clone with write access, including direct push to `master` for starter notes. Install Python with `uv`, and the tools in `tools/mapgen/README.md`.
2. **GitHub.** `gh auth login` as yourself, with the `repo` scope. Check with `gh issue list --label pipeline`.
3. **Role agents.** Claude Code finds `.claude/agents/` in the checkout, so it needs no setup. Codex needs nothing beyond the link below: each role runs as its own `codex exec`, started by hand (SPEC 22.5, 29), and reads its pinned skill in the sandbox.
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
- Each role's check accepts an upstream `pending` output with a warning, also when the upstream role has no approval at all.
- Under the queue, the role skills say that roles write findings to their status file, never to a notes file. This narrows SPEC 18's "any role may write notes for a later one" to people only. `agent-in` or the brief then gives each role the upstream roles' findings, leak-checked, since today the brief never reads status files.
- The leak check skips the `by` field of notes and status entries, so a runner named Spalose can sign them. Until then the queue writes `runner`.
- The tools write `pending` and approvals through a command (`notes pending`, `notes approve --pr <url>`), so the orchestrator never edits status JSON by hand.

**Settled by PR #21 (SPEC 22).** Phase 2 builds on these and repeats none of the old rules:
- Tracing is allowed when it speeds the work up. `measure.py` sits in the cartographer's and decorator's sandboxes beside `view.py`. A scratch script still may not import the pipeline's code.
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
| Q4 | May a new run discard a sandbox kept from an earlier give-up? | Yes (`mg archive <map>` first keeps it). |
| Q5 | What does a run do while a tool-fix PR waits for a human merge? | It gives up on the map with `needs-human`, and the comment links the fix PR (6.6, 7). |

Akaden's direction of 2026-12-16, with PR #21:
- Tracing is allowed when it speeds things up (section 11).
- Every role agent runs on Opus at medium effort until results are consistent (6, step 4.2.3).
- Tool fixes go in their own PRs and merge first, then zone branches rebase (6.6).
- Each zone PR iterates until its map is good, and only then merges (6.5).
