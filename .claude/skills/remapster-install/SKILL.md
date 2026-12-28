---
name: remapster-install
description: Installs mapgen on a computer, Windows or Linux, from nothing but Claude Code to `mg doctor` without a missing line and a small test, or repairs and updates an install. Use when asked to install, repair, update or check mapgen on this computer, or when `mg doctor` says that something is missing. To draw a map, use remapster-coordinator.
---

# Install

You prepare a person's own computer for mapgen. They may be no programmer: do the work yourself, say in plain words what happens, and ask little. Afterwards they say "draw Rabao" and it works.

`docs/mapgen/INSTALL.md` has the commands for each system; this skill has the order, the questions and the traps. Before there is a checkout, read it with
`gh api -H "Accept: application/vnd.github.raw" repos/Remapster/Remapster/contents/docs/mapgen/INSTALL.md`.

## Always

- **Look before you do or ask.** Each part below starts with what to look at. What is there already is done: skip it. So the skill can be run again at any time and goes on where it stopped.
- **Say it first, and wait for a yes,** before anything that needs an administrator, changes `PATH`, or changes another setting of the system or of git for the whole user. One sentence: what, why, and what the person will see ("Windows asks whether Git may be installed; say yes"). Ask once for things that go together. What goes only into the person's own folders (gh and uv on Linux, `mg install`) needs no yes: say it and do it.
- **Never ask for a password or a token,** never read one out of a file, never write one down. The person signs in in the browser and types a password only into the system's own window or their own terminal.
- **Write each answer down at once** (part 5), so that nothing is asked twice.
- **`sudo` on Linux:** try `sudo -n true`. When it wants a password, you cannot type it: give the person the one line to run in a terminal of their own, and go on when they say it is done.
- When a step fails, read the error, look at that step in INSTALL.md, try once more. If it still fails, say what is missing and what they can do, and go on with whatever does not depend on it.

On Windows, `./mg` is `.\mg.cmd` in PowerShell, and PowerShell commands below run from Git Bash as `powershell.exe -NoProfile -Command '...'`.

**To repair or update,** in a checkout: part 2's update, then `./mg doctor`. Mend what it names, ask only about what is not set, and end with parts 7 and 8. Skills that an update changed hold from the next window on.

## 1. Programs and the sign-in

Look: `git --version`, `gh --version`, `uv --version`, `claude --version`, `gh auth status`, and the free disk space (`df -h`, `Get-Volume`): when no disk has 25 GB free (20 for the work folder, the rest for the tools), say so now and go on. A program that is installed may only be missing on this window's `PATH` (below).

- **git, gh, uv**: INSTALL.md, steps 0 and 1. Name in one message all that will be installed, then install them in one go. With winget add `--source winget --accept-source-agreements --accept-package-agreements`, since nobody can answer its questions, and run a first `install` that fails once more. Git asks for an administrator; uv may, for the Visual C++ runtime. On Linux only git needs one; take gh's archive when `sudo` wants a password. uv's installer changes the shell's startup files: set `UV_NO_MODIFY_PATH=1` when a new terminal has `~/.local/bin` on `PATH` already (`bash -lic 'echo $PATH'`), otherwise ask first.
- **claude** must start in a new window, since mg starts its sessions with it. On Windows its installer leaves it off `PATH`: INSTALL.md, step 9.
- **GitHub**: when `gh auth status` says nobody is signed in, run `gh auth login --hostname github.com --git-protocol https --web` in the background, read the code and the address from its output, and give the person both. They sign in with the account that can see the repository. It is done when `gh auth status` says so; if the command ended before that, start it again for a new code.
- **git's sign-in**, once git is there: `gh auth setup-git`, so that git uses GitHub's sign-in. It changes git's settings for the whole user. The text of NEW-COMPUTER.md allows it; if the person did not paste that, ask for it together with the programs.

**A window opened before an install does not find the new programs,** and neither do you. Until part 2 opens a new one, start a PowerShell command with
`$env:Path = [Environment]::GetEnvironmentVariable('Path','Machine') + ';' + [Environment]::GetEnvironmentVariable('Path','User');`
and on Linux put `$HOME/.local/bin` first on `PATH`.

## 2. The repository

Look: are you in a checkout of it (`mg` and `tools/mapgen` are there)? Then don't clone, unless `git remote get-url origin` still names `AkadenTK/Remapster`, the repository of before 2026-12-27: that one gets a new clone beside it, with its `local.settings.json` and `build/edit/drafts` copied over (INSTALL.md, step 0). Bring any other up to date with `git pull --ff-only`, but only on `master`, without changes (`git status`) and without a session at work (`./mg config`); otherwise leave it as it is and say so.

- Clone it as INSTALL.md, step 0 says, into the home folder: `~/Remapster`, `%USERPROFILE%\Remapster` on Windows. It is about 1.1 GB.
- A checkout the person has for other things, such as the addon's in Windower's folder, stays untouched: mapgen gets its own. If the name is taken by something else, take `Remapster-mapgen`.

**Then a new window.** The skills, the roles and the new programs are only found by a Claude that starts in the repository. Tell the person, with the real path:

> The programs are there. Please close this window, open a new one (PowerShell from the Start menu, or a terminal), and type:
> `cd ~/Remapster`
> `claude`
> If it asks whether you trust the folder, say yes. Then say "install mapgen" again. I go on where we stopped.

Stop there. If you were started in the repository and nothing was installed in part 1, no new window is needed. The same words serve whenever a later part installs a program.

## 3. Look at the computer

Run `./mg doctor`. The first call takes a minute or two: it fetches Python and the packages. `missing` lines are normal now. It gives:

- memory, processors, and what it would set for `maxAgents`, `maxHeavyJobs` and `maxLightJobs` (`suggested`). Take its numbers, do not work out your own;
- the graphics card (`OpenGL`). `llvmpipe` or another software driver works, only slower. No context at all: say so, a driver is missing;
- the free disk space for the work root. For the other disks, `df -h`, or `Get-Volume` in PowerShell.

**The game** (`FFXI` line). When it is not named yet, look for a folder `FINAL FANTASY XI`, and see that `FTABLE.DAT` is in it:

- Windows: the values `0001` under `InstallFolder` in `HKLM:\SOFTWARE\WOW6432Node\PlayOnlineUS`, `...\PlayOnlineEU` and `...\PlayOnline`; then `PlayOnline\SquareEnix\` in `C:\Program Files (x86)`; then Steam's folders, `steamapps\common\FFXINA\SquareEnix\` and `FFXIEU`; the same on the other disks.
- Linux: `drive_c/Program Files (x86)/PlayOnline/SquareEnix/` in `~/.wine` and other Wine prefixes (`~/Games/*`, `~/.local/share/*`, Steam's `compatdata/*/pfx`); then `find ~ /mnt /media /opt -name 'FINAL FANTASY XI' 2>/dev/null`.

One found: use it and say which; if its path names a private server, say that too and ask whether there is another. Several: ask which one they play with. None: ask where it is. Not installed: mapgen cannot draw without it. It takes about 15 GB and comes from PlayOnline; the person installs and updates it. Do everything else meanwhile.

**A place for the work folder**: where mapgen keeps its working files. It needs 20 GB to begin with and grows with each map: by 0.2 to 0.8 GB for a city or a dungeon, and by up to 3 GB for a large outdoor map, until the run is archived. If no `workDir` is set but an earlier work folder is there (mapgen's `README.md` and `cache/` are in it), take it again and say so. Otherwise suggest a new, empty folder of its own on the local disk with the most room: `C:\rw` or `D:\rw` on Windows (long paths break there), `~/remapster-work` on Linux. Not in OneDrive or another synced folder, on a network drive or a USB stick. When the disk is over 80% full, say that too: once the disk is 90% full, mapgen deletes the archived working files of its oldest runs, never a finished map (`workDirCapacity`, INSTALL.md, step 5, sets a limit on the work folder instead; set it only when they want one).

## 4. Ask

Ask in one go what is still open, each with your suggestion first; Claude Code's question tool takes four at a time. Leave out what is already set.

1. **Name.** Suggest what git or the GitHub account says. The runs on this computer go into the maps' history under this name. A name, no email address.
2. **Commits.** The name and email that git writes into each change, which everybody with access to the repository can see. If git has them (`git config user.name`, `user.email`), don't ask, say which. Otherwise suggest the name above and GitHub's own no-reply address, which keeps the real one private: `gh api user --jq '"\(.id)+\(.login)@users.noreply.github.com"'`.
3. **Work folder.** Your suggestion, and the free space there.
4. **How much at once.** The doctor's three numbers, with the reason in a sentence, such as: "With 32 GB and 12 processors, 8 sessions, 2 heavy and 2 light steps should fit at once; a heavy step can take 7 GB on a large outdoor map." The numbers are worked out from one Linux computer; on Windows say that nobody has tried them yet. Say too that they only matter for several maps at once: one map is drawn by one session at a time, so more bring it nothing. Offer fewer (2, 1 and 1) for somebody who wants to play or work on the computer meanwhile; a heavy step still takes 2 to 7 GB for up to 5 minutes. More than suggested may use up the memory; it is their choice.
5. **Virus scanner**, only on Windows, and only when the work folder is not set yet. The default is to change nothing: offer that answer first, and recommend neither. Say what it means: "Windows checks every file mapgen writes, thousands of small ones, and that slows it down a lot. I can tell Windows to leave out the work folder, and only that. It is faster then, but whatever lands in that folder is no longer checked for viruses. It needs an administrator, and can be undone at any time." No clear yes means no.

## 5. Write it down

- `local.settings.json` in the repository's root. Keep the keys that are there. Full paths, with `/` on Windows too. Make the work folder:
  ```json
  {"ffxi_dir": "C:/Program Files (x86)/PlayOnline/SquareEnix/FINAL FANTASY XI",
   "workDir": "D:/rw",
   "editor": "Spalose",
   "maxAgents": 4, "maxHeavyJobs": 1, "maxLightJobs": 2}
  ```
- The name and email for commits, in this repository only: `git config user.name "..."` and `git config user.email "..."`. No email address goes into the settings.
- The virus scanner, after a yes: in PowerShell, with the real path (Windows asks for an administrator):
  `Start-Process powershell -Verb RunAs -Wait -ArgumentList '-NoProfile','-Command','Add-MpPreference -ExclusionPath "D:\rw"'`
  Exactly that folder, never a whole disk, the repository or the game. Undo: the same with `Remove-MpPreference`. Another virus scanner than Windows' own has its own settings: tell the person where, and change nothing.

## 6. Install and check

1. `./mg install`: the fonts, the picture tool and Recast, for this user, without an administrator. A minute on Linux, about four on Windows the first time. If a part fails, run it again.
2. `./mg doctor`. Each line that is not `ok` says how to mend it. Mend every `missing` line, and the warnings that can be mended. Tell the person the ones that stay, in a sentence. Little free memory, say: a city or a dungeon needs 4 GB free, a large outdoor map 8, so close other programs before one.

Go on when no line is `missing`.

## 7. A small test

1. `./mg doctor --smoke`: the `claude` line says `a session answers`. If not, the person signs in: `claude` in a terminal, then `/login`.
2. A picture of Port Jeuno from the game's own files:
   `./mg view 246 --at H-8 --yaw 0 --height 5 --out "<work folder>/install-test.png"`
   Look at it: a brick wall with arches and windows above a paved street. Black, empty or an error: the game folder or the graphics driver is wrong. Tell the person where it is, as the proof that it works. They may delete it, and `install-test.json` beside it.

This starts no run and changes nothing in the repository.

## 8. The end

Say in a few lines: what is installed, where the work folder is, how much runs at once, what is still open. Then: "Say *draw Rabao*, or any other map. For that, always start `claude` in this folder. To repair or update, say *install mapgen* again."

Start no map by yourself.
