# Installing mapgen

What you need to run `tools/mapgen` (mapgen) and the sessions of its roles on Windows, Linux or macOS. The commands and mapgen itself are described in [`tools/mapgen/README.md`](../../tools/mapgen/README.md).

**On a new computer, let Claude do it: [NEW-COMPUTER.md](NEW-COMPUTER.md).** It leads to the skill [`remapster-install`](../../.claude/skills/remapster-install/SKILL.md), which goes through this page for you and asks what it cannot find out. This page is the reference: for the skill, and for an install by hand.

Linux is tested: everything here runs there. On Windows, Bev tried most of it on a Windows 11 VM with PowerShell 5.1 on 2026-12-22, as a user with administrator rights, and this page says what, each time. Steps marked **(not verified)** or **(not tried)** come from the tools' own documentation and have not been run on that system yet. If you run them, fix this page with what actually worked.

On Windows that is so far:

- tried, and works:
  - winget for uv and gh; winget for Git, which asks for an administrator; claude's native installer.
  - The first `mg` call: 76 seconds, to fetch Python 3.13.18 and the packages.
  - `mg install`: 240 seconds the first time, 1.9 seconds the second. That covers rsvg-convert, Recast and the fonts. `--force` works too, except that once in four tries a font that another program held for a moment could not be replaced (the font there went on working; run it again).
  - `bake.exe`, built by `mg install` with `-mcpu=baseline` and `-ffp-contract=off`, bakes the same bytes as on Linux on four made-up terrains, up to 950,000 spans. No real map was tried, because no game files may be on that VM.
  - rsvg-convert draws 48/0, 231/0 and 246/0 at 2048 px into the same PNG files as on Linux, with `PANGOCAIRO_BACKEND=fc`.
  - A whole run, on another test computer: Rabao (247/0) on 2026-12-23, 20 minutes ([HISTORY.md](HISTORY.md)).
  - The doctor's checks of Git Bash beside `git.exe`, of a `claude.exe` in `.local\bin` but not on `PATH`, of the `claude.cmd` of npm, of the memory, and of a work root longer than 60 characters, on a network share, or on a drive that is not there.
- tried on GitHub's Windows runner (2026-12-27), and works: a clone of the old repository, and `compose` and `picture` without the game, claude or Recast. The `renders/map.webp` of 16 maps of all kinds have the same bytes as on Linux. In five of the `map.svg` some corners of the shading lie up to 0.15 map units elsewhere, and in a sixth one path begins at another corner. The picture does not show it.
- **not tried**:
  - a user without administrator rights;
  - the skill `remapster-install`, with NEW-COMPUTER.md;
  - a work root in a temporary folder.

## The short way

First Git, gh and the repository (step 0), then uv (step 1). From the repository root, two commands then do the rest that needs no administrator.

Linux, macOS:

```
./mg install
./mg doctor
```

Windows, in PowerShell (240 seconds the first time on Bev's VM, most of it the first Recast build):

```
.\mg.cmd install
.\mg.cmd doctor
```

`install` installs the fonts, downloads rsvg-convert and the compiler for Recast, checks every file against a SHA-256 pinned in the repository, and builds Recast. `install fonts`, `install rsvg` or `install recast` does one of them. `--force` downloads, unpacks and builds again what is there already. `doctor` then checks everything else this page names, and says for each fault how to mend it on your system. It writes nothing. The steps below say what both do, and what to install by hand.

## What needs what

| Tool | Needed for |
|---|---|
| uv | everything |
| The Python packages below | everything; `ximap.py` in a role's sandbox needs only numpy and Pillow |
| `rsvg-convert` (librsvg) | `compose`, `picture`, the vector map types of `ximap`, the style previews. `mg install rsvg` downloads it on Linux and Windows |
| Recast | `bake`, in `setup`. `mg install recast` builds it, with a compiler uv downloads |
| A headless OpenGL context (moderngl) | `texture` and `extract`, the texture and height maps; their tests skip without one |
| The FFXI client | every step that reads the game's data |
| gh | opening pull requests for a finished map |
| The fonts Crimson Pro and Uncial Antiqua | labels in composed maps and style previews look right. `mg install fonts` installs them |
| Git, and on Windows Git Bash | the repository itself; Claude Code on Windows runs its commands in Git Bash |
| claude | starting the sessions of the roles |

Node is not needed. The only JavaScript runs in your browser, in the map editor and the page that shows the runs.

## 0. Git, gh and the repository

Everything else runs from a checkout, so this comes first. Anybody can clone it. Only who may write to it can push a branch here; everybody else makes a fork and opens a pull request from that ([CONTRIBUTING](../../CONTRIBUTING.md)).

| OS | Git |
|---|---|
| Debian, Ubuntu | `sudo apt-get update && sudo apt-get install -y git` |
| Fedora | `sudo dnf install git` |
| Arch | `sudo pacman -S git` |
| macOS | `xcode-select --install` **(not verified)** |
| Windows | `winget install --id Git.Git -e`, which brings Git Bash. It asks for an administrator, even with `--scope user` (Bev's Windows 11 VM, 2026-12-22) |

The GitHub CLI signs git in to GitHub, and later opens the pull request for a finished map:

| OS | gh |
|---|---|
| Debian, Ubuntu | GitHub's apt repository, see cli.github.com |
| Fedora | `sudo dnf install gh` |
| Arch | `sudo pacman -S github-cli` |
| any Linux, without an administrator (it is not updated with the system) | the archive `gh_<version>_linux_amd64.tar.gz` from github.com/cli/cli/releases, checked against `gh_<version>_checksums.txt` there, its `bin/gh` into `~/.local/bin` |
| macOS | `brew install gh` **(not verified)** |
| Windows | `winget install --id GitHub.cli -e` (Bev's Windows 11 VM, 2026-12-22) |

On Windows, open a new PowerShell window after winget installs Git or gh: one opened before it does not find them. The same holds for uv (step 1).

Sign in, and let git use that sign-in for github.com:

```
gh auth login
gh auth setup-git
```

Without it, git asks for a password over https when it pushes, and GitHub does not take one. Git for Windows has its own sign-in window, which may do instead **(not tried)**.

Then clone the repository: about 600 MB to download, 2 GB on the disk. `--filter=blob:none` leaves out the old versions of the files; git fetches one from GitHub when something asks for it:

```
git clone --filter=blob:none https://github.com/Remapster/Remapster.git
cd Remapster
```

**Without the right to push here,** make a fork once, from that folder:

```
gh repo fork --remote --remote-name fork
```

The remote `origin` stays this repository, which mapgen compares with. Push a branch with `git push -u fork HEAD`, also where a text says `git push -u origin HEAD`.

**A clone from before 2026-12-27** belongs to the old repository, `AkadenTK/Remapster`. Make a new clone; never pull into the old one or push from it, as the two histories have nothing in common. Copy over `local.settings.json` (its `editorEmail`, if it is there, has to be your GitHub no-reply address) and the unsaved drafts of the map editor, the folder `build/edit/drafts`.

Every later command runs from this folder, the repository root.

## 1. uv and Python

uv runs mapgen with its packages in a cached environment, so nothing is installed into your system Python. It fetches a Python if you don't have one.

| OS | Install |
|---|---|
| Linux | `curl -LsSf https://astral.sh/uv/install.sh \| sh`, or your distribution's package (`pacman -S uv`, ...) |
| macOS | `brew install uv`, or the same curl installer **(not verified)** |
| Windows | `winget install --id astral-sh.uv -e` in PowerShell (Bev's Windows 11 VM, 2026-12-22), then a new window |

On Linux the installer puts uv into `~/.local/bin` and, unless `UV_NO_MODIFY_PATH=1` is set, adds that folder to `PATH` in the shell's startup files.

Use uv 0.13.17 or newer. 0.13.0 cannot fetch the pinned Python (3.13.18); 0.13.17 can. `uv self update` updates a uv from the installer; a package manager's uv updates with the package manager. `mg doctor` warns about an older one.

The versions of Python and of the packages are pinned, so that every computer draws the same: [`tools/mapgen/python-version`](../../tools/mapgen/python-version) and [`tools/mapgen/requirements.txt`](../../tools/mapgen/requirements.txt), which `mg` and `mgpy` read:

```
./mg --help
```

Run that once from the repository root; uv downloads that Python and the packages, and later runs start at once. In PowerShell it is `.\mg.cmd --help`, and `mgpy` is `.\mgpy.cmd`. It took 76 seconds on Bev's Windows VM. The tests use the same versions:

```
./mgpy -m unittest discover -s tools/mapgen/tests -t .
```

`build-recast` unpacks with `tarfile`'s `filter='data'`, which needs Python 3.12 or newer. `requirements.txt` says how to take newer versions.

## 2. rsvg-convert

`mg install rsvg` downloads librsvg 2.62.4 from conda-forge, with the libraries it needs, into `build/third_party/librsvg/` (about 45 MB of packages, 150 MB unpacked). `tools/mapgen/librsvg.lock.json` names every package and its SHA-256, for Linux (x86-64) and Windows (x64); mg checks each download against it and installs nothing else. Of the programs in those packages it keeps only `rsvg-convert`. The download goes in the checkout, so do it in each checkout or worktree that runs mapgen.

On Windows `mg install rsvg` works (Bev's Windows 11 VM, 2026-12-22).

When it is there, every `mg` command (on Windows also `mgpy` and `xi`) puts its folder first on `PATH`, for itself and the sessions it starts. Without it, mg uses the system's `rsvg-convert`, as before. `mg doctor` says which one draws. It uses the fonts the system has; conda's own fonts are left out.

On Linux the downloaded and the system's rsvg-convert draw the same maps: on three finished maps, only 83 to 176 of 4.2 million pixels differ, all on the edges of label glyphs, by at most 8 of 255. No label moves or changes width.

On Windows the download draws the same pictures as on Linux, byte for byte, with `PANGOCAIRO_BACKEND=fc` set: 48/0, 231/0 and 246/0 at 2048 px gave the same PNG files. With it, pango lays out text with fontconfig, as on Linux. Without it, pango uses Windows' own font backend, and every label shifts. `mg`, `mgpy` and `xi` set it on Windows, unless it is set already, and find the downloaded `rsvg-convert` themselves. Only when you run `rsvg-convert` by itself, set it first: `$env:PANGOCAIRO_BACKEND = 'fc'` in PowerShell. The DLLs of the download all sit beside `rsvg-convert.exe` in `Library\bin`, and its fontconfig reads the system's and the user's font folders (Bev's Windows 11 VM, 2026-12-22).

To use the system's instead, install it and delete `build/third_party/librsvg/`:

| OS | Install |
|---|---|
| Debian, Ubuntu | `sudo apt-get install librsvg2-bin` |
| Fedora | `sudo dnf install librsvg2-tools` |
| Arch | `sudo pacman -S librsvg` |
| macOS | `brew install librsvg` **(not verified)**. There is no download for macOS |
| Windows | MSYS2 **(not verified)**: install it from msys2.org, then in its UCRT64 shell run `pacman -S --needed mingw-w64-ucrt-x86_64-librsvg`, and add `C:\msys64\ucrt64\bin` to your `PATH` |

Check with `rsvg-convert --version`. On Windows the DLLs it needs sit beside it in `ucrt64\bin`, so keep that whole folder on `PATH`, not a copy of the exe.

To pin another librsvg, change `RSVG` in `tools/mapgen/downloads.py` and run `./mgpy -m tools.mapgen.downloads lock` (it solves the packages with py-rattler), then `mg install rsvg`.

## ximap on Windows

`ximap` (SPEC 26) runs the same commands in PowerShell, cmd and bash. **(not verified on Windows; checked with PowerShell 7.7 on Linux)**

- **Commas.** PowerShell 7 passes `1200,640`, `--maps texture,gamemap` and uv's `--with numpy,pillow` as one word each. If an older Windows PowerShell 5.1 splits them, ximap still reads `1200 640` as one corner and `--maps texture gamemap` as two types. uv's `--with` can also be written `--with numpy --with pillow`.
- **Paths.** `--out` takes `C:\...` and `build/...` alike. Don't end a quoted path with a backslash (`"C:\x\views\"`): leave it off.
- **Drives.** A sandbox only ever reads its own folder. The repository and the work root may sit on different drives.
- **Long paths.** A picture's name is up to about 100 characters. Keep the work root short (`C:\work`), or turn on Windows' long paths, so a run folder's `views\` stays under 260 characters.
- **Console.** A console in cp1252 or cp437 shows the characters it lacks as `\u...` escapes; nothing fails. `$env:PYTHONUTF8 = '1'` prints them as they are, in a terminal that shows UTF-8.
- **Line ends.** A checkout with CRLF line ends (git's `text=auto` with `core.autocrlf`) still counts as the drawing `compose` saw.

## 3. Recast

`mg install recast` (or `mg build-recast`) downloads Recast v1.6.0 into `build/third_party/`, checks it against a pinned SHA-256, and compiles `tools/mapgen/recast/bake.cpp` with it. There is no CMake step. Recast is fetched at build time and never committed (`tools/mapgen/THIRD_PARTY.md`).

No compiler needs installing. mg compiles with `zig c++` from the PyPI package `ziglang`. Its version is in `tools/mapgen/downloads.py`, and the SHA-256 of every file of that release in `tools/mapgen/pins/ziglang.txt`. The first time, uv installs it into `build/third_party/pypi/` (about 400 MB unpacked) and checks every file against those hashes; a file with another hash stops the install. The build takes about 20 seconds on Linux, and 2 to 4 minutes the first time on Bev's Windows VM. zig keeps a cache of about 160 MB, in `%LOCALAPPDATA%\zig` on Windows. It builds for any x86-64 processor and without fused multiply-add, so every computer bakes the same spans: on Linux the zig build and a g++ build bake identical spans for 18 maps (232/0, 111/0 and the 16 maps of 9).

`$CXX`, when set, wins: mg compiles with it instead, with GCC-style flags (`-O2 -std=c++14 -ffp-contract=off`). `$CXX` must be the compiler's path alone, without flags. Visual Studio's `cl.exe` takes other flags and does not work.

On Windows, the `bake.exe` of `mg install recast` bakes the same bytes as Linux on four made-up terrains, up to 950,000 spans (Bev's Windows 11 VM, 2026-12-22). No real map was tried there, because no game files may be on that VM.

Two more PyPI packages are pinned the same way, in `tools/mapgen/pins/`: zstandard, which unpacks the librsvg packages on a Python older than 3.14, and py-rattler, which only `downloads lock` uses. `./mgpy -m tools.mapgen.downloads lock` writes all three pin files again from PyPI, for the versions in `downloads.py`.

## 4. A headless OpenGL context

The texture render (`texture.py`) asks moderngl for a standalone context: EGL on Linux, the platform's own (WGL on Windows, CGL on macOS) elsewhere.

- Linux: an EGL driver, which every Mesa or NVIDIA install has. On Debian and Ubuntu, `sudo apt-get install libegl1 libgl1` if it is missing.
- macOS and Windows: the system's OpenGL **(not verified)**. moderngl ships wheels for both.

Check with `./mgpy -c "import moderngl; print(moderngl.create_standalone_context().info['GL_RENDERER'])"` (on Linux add `backend='egl'` inside the call).

## 5. The FFXI client

mapgen reads the game's files and never writes them. The client's folder is a machine setting and is never committed. Give it one of three ways:

- the `FFXI_DIR` environment variable:
  - bash, zsh: `export FFXI_DIR='/path/to/FINAL FANTASY XI'`
  - PowerShell: `$env:FFXI_DIR = 'C:\Program Files (x86)\PlayOnline\SquareEnix\FINAL FANTASY XI'`
- `local.settings.json` at the repository root (git ignores it):
  ```json
  {"ffxi_dir": "C:/Program Files (x86)/PlayOnline/SquareEnix/FINAL FANTASY XI"}
  ```
- `--client <folder>` on a single command.

On Linux and macOS the client usually lives in a Wine prefix, for example `~/.wine/drive_c/Program Files (x86)/PlayOnline/SquareEnix/FINAL FANTASY XI`.

Everything mapgen writes outside git (the runs, the caches rebuilt from the DATs, archived runs) goes to one folder, the work root. Set it with `workDir` in the same `local.settings.json`; without it the work root is `build/` in the repository, which git ignores. A relative path is taken from the repository, and `~` is expanded. `workDirCapacity` (a number, in GB) is optional: when the work root is at 90% of it or more, `archive --sweep` deletes the oldest archived runs until it is at 50%. Without it the same rule applies to the disk that holds the work root.

```json
{"ffxi_dir": "C:/Program Files (x86)/PlayOnline/SquareEnix/FINAL FANTASY XI",
 "workDir": "D:/remapster-work",
 "workDirCapacity": 75,
 "editor": "Akaden",
 "bot": "Bev"}
```

`editor` is the name under which this computer's runs go into the roles' history in git, and `bot`, optional, the agent that runs mapgen for you. Names only, no email address. `mg doctor` says when `editor` is missing, and names a key of before 2026-12-22 that is still there.

mapgen commits under the name and email address that git has, and stops when there is none. Set them in this repository with `git config user.name "..."` and `git config user.email "..."`. They are public in every commit, so take your GitHub no-reply address. `editorName` and `editorEmail` in `local.settings.json` go first.

`"muteTickets": true`, optional, keeps GitHub from notifying you about the regeneration tickets that `mg q` opens, comments on, claims or releases as your account. Without it nothing is muted.

`./mg workdir` prints the work root. Renders and decoded images are Square Enix data, so they stay there and are never committed.

## 6. Fonts

Composed maps and the style previews use Crimson Pro (upright and italic) and Uncial Antiqua, both free from Google Fonts. Without them `rsvg-convert` falls back to another serif and the labels change size. See `docs/style/README.md`.

`mg install fonts` takes them from `addons/remapster/themes/paper/paper/fonts/`, checks each file's SHA-256, and installs them for the current user. A file that is missing there, or is another version, comes from a pinned commit of github.com/google/fonts. No administrator is needed.

- Linux: into `~/.local/share/fonts/remapster/` (`$XDG_DATA_HOME/fonts/remapster/`), then `fc-cache`.
- Windows: into `%LOCALAPPDATA%\Microsoft\Windows\Fonts\`, each named in the user's font list in the registry (`HKEY_CURRENT_USER\Software\Microsoft\Windows NT\CurrentVersion\Fonts`), as Windows' own "Install" does. `mg install fonts` works there (Bev's Windows 11 VM, 2026-12-22). A user without administrator rights is **not tried**.
- macOS **(not tried)**: into `~/Library/Fonts/`.

A download goes into `build/third_party/downloads/fonts/` first. Only a checked file goes into the font folder, in place of a file of the same name and another content. On Windows a font that another program has open cannot be replaced: then the one there stays, and `install fonts` says so. Run it again.

## 7. The role skills for Codex

The role skills live in `.claude/skills/`, which Claude Code reads. Codex reads `.agents/skills/`. The repository has no such link, so make one in your checkout:

- Linux, macOS: `mkdir -p .agents && ln -s ../.claude/skills .agents/skills`
- Windows, in cmd: `mkdir .agents` then `mklink /J .agents\skills .claude\skills` (a junction needs no administrator rights) **(not verified)**

git does not ignore `.agents/`; add it to `.git/info/exclude` so it is never committed. `agent-in` copies a role's skill into the sandbox from `.claude/skills/` either way.

## 8. gh

The GitHub CLI opens the pull request for a finished map. It is installed and signed in in step 0.

## 9. claude

Claude Code on Windows runs its commands in Git Bash (step 0). It finds `bash.exe` beside `git.exe`, or where `$CLAUDE_CODE_GIT_BASH_PATH` says.

claude, the native install:

- Linux, macOS: `curl -fsSL https://claude.ai/install.sh | bash`
- Windows, in PowerShell: `irm https://claude.ai/install.ps1 | iex`. It puts `claude.exe` in `%USERPROFILE%\.local\bin` and does not add that folder to `PATH` (Bev's Windows 11 VM, 2026-12-22). Add it for the user, then open a new terminal:
  ```
  [Environment]::SetEnvironmentVariable('Path', [Environment]::GetEnvironmentVariable('Path', 'User') + ";$env:USERPROFILE\.local\bin", 'User')
  ```
  mg starts sessions only with a real `claude.exe`, not the `claude.cmd` of an npm install.

Then sign in: run `claude` once.

## Checking the install

From the repository root, `./mg doctor` (`.\mg.cmd doctor` in PowerShell). Each line is `ok`, `warning` or `missing`, and a fault says how to mend it on your system. Only a `missing` line stops a run, and makes the doctor end with exit code 1. The checks added on 2026-12-22 only warn, even when one cannot run; one of the checks of before that cannot run (no `git` on `PATH`, a file it may not read) is `missing`. It checks:

- the settings, the limits of `mg config`, the FFXI install, who commits, whose name goes into the roles' history, and the git user (as before);
- git, and on Windows Git Bash, which Claude Code needs (`$CLAUDE_CODE_GIT_BASH_PATH`, else beside `git.exe`; a `$CLAUDE_CODE_GIT_BASH_PATH` that names no file is a warning). Step 0;
- gh, and whether it is signed in to github.com;
- claude and its version. On Windows it must be a real `claude.exe`, as the native installer puts it: mg cannot start the `claude.cmd` of an npm install. When claude is not on `PATH` but `%USERPROFILE%\.local\bin\claude.exe` is there, it says to add that folder (step 9);
- uv 0.13.17 or newer (step 1), and Python 3.12 or newer;
- the fonts;
- rsvg-convert, the downloaded one or the system's;
- Recast;
- OpenGL: it opens the context the texture render uses, in a process of its own;
- the memory, all and free: under 8 GB free is a warning. A large outdoor map may need that much; 4 GB are enough for a city or a dungeon;
- the free disk space for the work root: under 20 GB is a warning;
- the work root's place: a warning for a temporary folder, a network share, or a folder in the repository that git does not ignore. The settings line already warns about a folder a sync program copies (OneDrive, Dropbox, ...) and, on Windows, a work root longer than 60 characters: a run's deepest files are about 140 characters below it, and Windows stops at 260. On Windows a temporary folder is **not tried**;
- and it suggests `maxAgents`, `maxHeavyJobs` and `maxLightJobs` for the computer's memory and processors, next to what is set. It changes none of them: put the ones you want in `local.settings.json`. The table below shows what it suggests.

| memory, processors | Linux: sessions, heavy, light | Windows: sessions, heavy, light |
|---|---|---|
| 8 GB, 4 | 1, 1, 1, cities and dungeons only | the same, with other programs closed |
| 12 GB, 4 | 1, 1, 1 | 1, 1, 1 |
| 16 GB, 8 | 2, 1, 2 | 1, 1, 2 |
| 20 GB, 6 | 6, 1, 2 | 4, 1, 2 |
| 32 GB, 12 | 8, 2, 2 | 8, 2, 2 |
| 64 GB, 16 | 8, 2, 2 | 8, 2, 2 |

**Measured** (2026-12-23, one Linux computer with 6 processors and 20 GB): 4 sessions, 1 heavy step and 2 light ones ran well, and so did 8, 2 and 3. **Worked out from that**: every row of the table, so none of the Windows values has been tried.

- A session mostly waits, so several fit on a small computer. Whoever draws one map at a time needs only one: more bring nothing. More sessions also reach the account's usage limit sooner.
- A heavy step (setup, cut, texture) takes 2 to 3 GB for a city or a dungeon and up to 7 GB for a large outdoor map. Where 8 GB hardly fit beside the system, as on 12 GB with Windows, the line is a warning, and other programs are best closed while one runs.
- How long a map takes: [NEW-COMPUTER.md](NEW-COMPUTER.md).

`./mg doctor --smoke` also asks claude for one short answer.

Then the tests:

```
./mgpy -m unittest discover -s tools/mapgen/tests -t .
```

Tests that need OpenGL or `rsvg-convert` skip without them. Those that read the game's files skip without the client, and a few of these also without Recast. On Linux the tests do not find the `rsvg-convert` of `mg install` by themselves. Without one of the system, put it on `PATH`: `PATH="$PWD/build/third_party/librsvg/bin:$PATH" ./mgpy -m unittest discover -s tools/mapgen/tests -t .` Without the fonts of step 6 some tests of finished pictures fail: run `mg install` first.
