# The map editor

Change the labels, stencils and shapes of a finished map by hand, in your browser, and write remarks on it for the agents that draw the maps. Everything runs on your own computer. Nothing reaches the others until you send it.

You need about 3 GB of free disk space, and a GitHub account to send what you changed. You do not need the game or Claude.

**Sending is for those who may write to this repository.** Anybody can try the editor, but **Send** and the lines under "Send it by hand" push a branch here, which GitHub refuses from everybody else. Is a map wrong and you cannot send it? [Report it](https://github.com/Remapster/Remapster/issues). Or, if you know git, make a fork and open a pull request from it, as in [CONTRIBUTING](../CONTRIBUTING.md). You cannot set the label `mapgen-pr` yourself: ask for it there.

**The editor knows two names, Akaden and Spalose.** You are neither? Press `Esc` when it asks who you are, and do not choose one of them. You can still change, save and compose maps. Remarks, and the filters **Changed by me**, **Only saved** and **Composed**, work only with one of the two names.

- [Set up on Windows](#set-up-on-windows), once
- [Set up on Linux](#set-up-on-linux), once
- [Work on maps](#work-on-maps), every time
- [Remarks](#remarks), for what you cannot change by hand
- [When something goes wrong](#when-something-goes-wrong)

## Set up on Windows

Open **PowerShell** from the Start menu. Type or paste one line at a time, and press Enter after each. When a line prints nothing, it worked.

**1. The programs.**

```
winget install --id Git.Git -e --source winget
winget install --id GitHub.cli -e --source winget
winget install --id astral-sh.uv -e --source winget
```

If it asks whether you agree to the terms, type `Y`. Windows asks whether Git and GitHub CLI may change your computer: say yes. Each ends with `Successfully installed`. If one says `already installed`, that is fine too.

**Now close PowerShell and open it again.** The old window does not find the new programs.

**2. Sign in to GitHub.**

```
gh auth login --hostname github.com --git-protocol https --web
gh auth setup-git
```

It shows a code and opens your browser. Type the code there. Back in PowerShell it says `Logged in as` and your name.

Then tell git who you are. These two lines take your GitHub name and GitHub's own no-reply address, so that your real address stays private. Skip them if you use git already.

```
git config --global user.name "$(gh api user --jq .login)"
git config --global user.email "$(gh api user --jq .id)+$(gh api user --jq .login)@users.noreply.github.com"
```

**3. The maps.** This makes the folder `Remapster` in your user folder. It downloads about 600 MB and takes 2 GB on the disk.

```
cd ~
git clone --filter=blob:none https://github.com/Remapster/Remapster.git
cd Remapster
```

*You have a folder from before 2026-12-27?* The repository has moved, and the old folder cannot be updated. Rename it, for example to `Remapster-old`, and make a new one with the lines above. Then copy three things from the old folder to the same place in the new one: `local.settings.json`, the folder `build/edit/drafts` with the changes you have not saved yet, and, if it is there, `build/edit/work.json`, by which the editor knows the maps you changed. If `local.settings.json` has a line `editorEmail`, it must be your no-reply address from step 2. Maps that you saved but did not send are not in the drafts: ask Akaden before you delete the old folder.

**4. Start.** Open the folder:

```
explorer .
```

Double click **Map editor** (`Map editor.cmd`). The first time it downloads Python and the drawing program and installs the fonts, which takes a few minutes. Then the editor opens in your browser. Keep the black window open while you work. Closing it ends the editor.

For next time: right click `Map editor`, `Show more options`, `Send to`, `Desktop (create shortcut)`.

## Set up on Linux

Install git, the GitHub CLI and uv:

| | |
|---|---|
| Arch | `sudo pacman -S git github-cli uv` |
| Fedora | `sudo dnf install git gh uv` |
| Debian, Ubuntu | `sudo apt-get install git gh`, then `curl -LsSf https://astral.sh/uv/install.sh \| sh` and a new terminal |

Then steps 2 and 3 as on Windows. Start it in the folder `Remapster`:

```
./mg install fonts rsvg
./mg edit
```

The first line is needed only once. It installs the fonts and the drawing program for you alone, without `sudo`. `./mg edit 246` opens Port Jeuno at once. End the editor with Ctrl+C.

## Work on maps

The lines below are typed in PowerShell or a terminal, in the folder: `cd ~\Remapster` on Windows, `cd ~/Remapster` on Linux.

**1. Get the newest maps,** before you begin:

```
git switch master
git pull
```

It says `Already up to date` or lists what came in.

**2. Edit.** Choose a map, move things, and look at the keys behind the button `?`. The editor keeps your changes as a draft every few seconds, so a crash costs nothing. A draft is only on your computer.

**Find your maps.** `+` beside the tabs, or `Ctrl+O`, opens the list of maps. **Changed by me** shows only the maps you changed. **Only saved** shows those of them that still have to be composed, **Composed** those that are done. If you save a map again after composing it, it is back under Only saved. A map where you only wrote remarks or moved markers is under Changed by me alone, since that needs no composing. The small mark on a map says the same: *only saved*, *composed*, *remarks* or *only markers*. The list keeps your choice until you change it.

The editor asks who you are when you save for the first time, and the list shows whose maps it looks for: **I am Spalose**. Click that to change the name. It knows what you save on this computer from now on.

*You worked with an older version of the editor?* The first person who says who they are gets the maps that are saved in this folder and not committed yet. If somebody else worked in the folder too, because the editor already knows another name or finds a new remark by somebody else, it leaves these maps out. Work that you committed or sent before stays unknown, because neither the files nor git say who changed a label.

**Several maps at once.** Tick them in the list, with a click on the box, `Ctrl`+click or `Shift+Enter`, then **Open 3 maps**. Each gets a tab, and its number is in front: *(1_1) Phanauet Channel*. You can go from tab to tab without saving. A dot marks a tab with unsaved changes.

**One map after the other.** The button beside Save and compose names the next map of the list, as you last filtered it. It opens that map in place of this one, and so does `G`. With unsaved changes it asks first. A map that is still being composed keeps its tab. After the last map it says *End of the list*.

**Shapes** are the trees, towers, ponds, woods and all else that lies on the land. **Shapes** at the top, or `M`, goes there and back. Click one, then drag it to move it; one more click at the same place chooses what lies under it. Handles turn and size it. Only stencils, such as trees and towers, can be mirrored. Circles, rectangles and straight lines have handles for their size but cannot be turned, and a group only moves. A double click shows the nodes of a pond, a river or a wood. The tools at the left add a stencil or a new shape. The ships (Airship, Ferry, Manaclipper) are stencils too: put one where it docks in the game, and turn it so that it lies as it does there. The addon shows ships by itself, so its map leaves yours out. Most shapes have a width, a road or a river too, so draw all the way round them. What you remove is in the list **Removed** and can be brought back. A nation's banner shows under **Labels** too, so that you see when a name lands on it. It lies over the names, as on the finished map, and you move it under **Shapes**.

**Glow** is in the panel of a label, a red arrow, a tree and most other stencils. Set how wide, soft and strong it is, and its colour, with the slider or by typing a number. **Only this one** changes the one you chose, **All of its kind** every one of that kind on this map. The red arrows, the key, the item sack and the flame spout are one kind. One that has a glow of its own keeps it when you change all of its kind. **Usual** takes back one value, **Usual look** all four. Round a tree or a tower the glow is bare paper: you see it on water and dark ground, hardly on light ground. The glow of a label is as light as the paper too, so on plain paper choose a colour to see it. For an arrow over busy ground try a small width with a high strength. A wall or ledge that a red arrow crosses fades in the arrow's glow, as far as the glow reaches. How strong the glow is does not matter for that, but with a strength or a width of 0 the arrow has no glow, and the wall stays whole. A colour you choose also covers the lines under it, but for the red arrows, and stays the same on [S] and other maps with their own colours. The map in the game has the glow of arrows and stencils, but none round labels.

**Signs.** Where many ways of a map lead into the same zone, each has a sign, a small bracket with a number, and one box names the zone. Drag a sign to move it, and its number goes along. The box moves too. The arrow keys work as for labels. **Automatic again** puts one back where the tools had it. Signs cannot be added or removed here, and the names that they stand for are not shown. On a map whose own doors are the signs, such as Batallia Downs, only the numbers move. **The names at vortices and Cavernous Maws** are labels: move them and change their text like any other.

**Markers** are the pictures of shops and of what takes you somewhere, such as the auction house or a home point. They are as large as on the maps for the game's own map window. Drag one to move it, or choose it and use the arrow keys. **Back to its saved place** at the right takes back what you did since the last save. `K`, or the button with the shop at the left, hides and shows all of them. To choose several, hold `Shift` and click; a frame takes only names. A marker has one place for everything, so it moves in the addon too. Where a second map has the same marker at the same place, the panel names that map, and the marker moves there as well. Markers cannot be added, removed or sized here, those of ways to other maps, such as ferry docks, do not move, and kinds that the maps in the game window leave out, such as inns, are not shown. **Save** is enough: markers are not in the picture that Save and compose makes.

Walls and floors cannot be changed here: write a [remark](#remarks). Water lies under the floor, so a pond that you draw where people can walk does not show on the finished map. Write a remark for that as well. While you edit, shapes look plainer than on the finished map, and Save and compose shows them as they will be: narrow water away from walls gets faint, and a wood gets its trees where floors, lines and names leave room.

**Compare.** `D`, or the button with the two halves at the left, puts our map beside another picture of it. Choose the picture at the right: the game map, the hand-drawn map, the texture map or the height map. One that is grey is not on your computer, and the line below it says why. With several levels you choose one of them. There are three ways to look:

- **Side by side**: ours on the left, the other on the right. Moving or zooming one moves the other, and a cross shows where your mouse is on the other one.
- **Wiper**: a line that you drag, ours on its left.
- **Peek**: ours fills the view. Hold the left mouse button to see the other picture in a circle round the mouse. To move the map, hold the space bar and drag, or drag with the middle button.

The picture and the way stay as they are when you go to another map. Nothing can be changed while you compare: `D` or `Esc` goes back. The height map comes with the maps. The others need lines in `local.settings.json`, a file in the folder of the repository that git leaves alone. Leave out what you do not have:

```json
{
  "ffxi_dir": "C:/Program Files (x86)/PlayOnline/SquareEnix/FINAL FANTASY XI",
  "handDrawnMaps": "D:/hand-drawn-maps",
  "workDir": "D:/remapster-work"
}
```

`ffxi_dir` is the game, for the game map. `handDrawnMaps` is the folder with the hand-drawn maps. `workDir` is the work folder of mapgen, which has the texture maps of the maps that were drawn on this computer. None of these pictures is ever saved or sent with a map.

**3. Save and compose.** This writes the files of the map and draws it anew, with a picture before and after. The first time for a large outdoor map can take a minute or two. Do this for every map you want to send. A map that was only saved still has its old picture.

If other things on the map look a little different afterwards, such as the colour of a wall, the map was older than the current style. That is meant to happen.

**4. Send it.** **Send** at the top lists the maps that you saved and did not commit. Tick those that should go, and press **Send 3 maps**. They become one pull request, whatever branch you are on, and all else stays on your computer as it is: other maps, drafts, your branch.

- The first time it asks for your name on GitHub, the one in `github.com/<name>`. The pull request gets that name and GitHub's no-reply address, never your real one.
- Your browser then opens GitHub's page for the new pull request, already filled in, with the label `mapgen-pr`. Look at your maps further down, then click **Create pull request**. That click is the only thing left to do.
- *Not composed* means that the picture of the map is still the old one: open it and press Save and compose. A map with remarks or moved markers alone needs none.
- A map that somebody else changed on GitHub since you last got the newest maps is not sent, so that nobody's work is lost. The message names it.
- Something went wrong? Press Send again. The same maps are always the same pull request, never two.
- Changed a map again after you sent it? Send it again. If the first pull request is not merged yet, this makes a second one: write in the first that it can be closed.

**5. Afterwards.** When your pull request is merged, `git add zones`, then `git pull`. Git needs the first line because the files that come in are in your folder already. Maps you have not sent yet stay as they are.

### Send it by hand

The same with git. Choose a new name for the branch each time, without spaces, here `labels-jeuno`:

```
git switch -c labels-jeuno
git add zones
git status
```

`git status` lists in green what will be sent. For each map that is `map.svg`, `renders/map.webp` and what you changed, such as `labels.json`, `signs.json` for signs, `markers.json` in the folder of the zone for markers, `decor.svg` for shapes, or `alternate.patch` for the shapes of an [S] map. All of it lies in `zones/`. A file that ends in `.feedback.json` holds your [remarks](#remarks). A map you did not touch? See below, before you go on.

```
git commit -m "Labels of Port Jeuno and Lower Jeuno moved by hand"
git push -u origin labels-jeuno
gh pr create --fill --label mapgen-pr
```

The last line prints the address of the pull request. Open it and look at your maps under `Files changed`.

**The label `mapgen-pr` matters.** Without it, GitHub opens a ticket for each of your maps when the pull request is merged, and an agent then goes over them again. With it, only a map with a new remark gets one. Forgotten? Before the merge: `gh pr edit --add-label mapgen-pr`.

Afterwards `git switch master`, and begin again at 1. To add something to a pull request that is not merged yet:

```
git switch labels-jeuno
```

Edit, save and compose, then `git add zones`, `git commit -m "More labels"` and `git push`.

## Remarks

Walls and floors cannot be changed in the editor. A remark tells the agent that draws the map what is wrong there. It is never part of the picture.

**1. Write it.** Press `R` and click where it belongs. Type what should be different, and choose whom it is for. "Walls and floors" is the usual one for what you cannot move yourself. If the editor does not know yet who you are, it asks. Only Akaden and Spalose can write remarks.

**2. Show it.** With the remark chosen, draw on the map: `C` a circle, `A` an arrow, `B` a rectangle, `F` a line by hand. `H` hides all remarks and shows them again. The remarks that others wrote are in the same list.

**3. Save.** Remarks need no composing.

**4. Send them** together with your labels, in the same pull request, as above. When it is merged, GitHub opens a ticket for each map with a new remark, and an agent takes it from there. The labels you placed stay where they are.

## When something goes wrong

| what you see | what to do |
|---|---|
| `git`, `gh` or `uv` `is not recognized` | Close PowerShell and open it again. Still there: do step 1 of the setup for that program |
| `mg.cmd` `is not recognized`, or `not a git repository` | You are in another folder. `cd ~\Remapster` |
| The black window says that something is missing | It names the line to type. Then double click `Map editor` again |
| The browser does not open | Copy the address that begins with `http://127.0.0.1` from the black window into the browser |
| The page says `The editor is not running any more` | Double click `Map editor` again. Your tabs and drafts come back |
| uv finds no Python 3.13 | It is too old: `winget upgrade --id astral-sh.uv -e` |
| Letters on the map look wrong | `.\mg.cmd install fonts --force`, on Linux `./mg install fonts --force`, then start the editor again |
| Send says that GitHub did not let git in | `git push --dry-run` in the folder asks you to sign in. The account has to be one that can write to this repository. Then send again |
| Send says that a map was changed on GitHub since your copy | Somebody else worked on it too. Ask Akaden before you do anything with that map. The others can go: take the tick off this one |
| `git pull` says that your changes `would be overwritten` | Was your pull request just merged? `git add zones`, then `git pull` again. If it still says so, you changed a map again after you sent it: send that one too, and pull after its merge. Otherwise somebody else changed a map that you saved: ask Akaden |
| The pull request says `This branch has conflicts` | The same map changed on both sides. Write that in the pull request and leave it to Akaden. Your work is safe there |
| You want to drop what you saved for a map | `git restore --staged --worktree zones/246/0` (zone 246, map 0) brings back the files as they were last committed. **This cannot be undone.** A new remark file stays: `git status` shows it in red, and you can delete it. Moved markers are in `zones/246/markers.json`, one file for all maps of the zone, and the same line with that name takes them all back |

Your drafts are in `build/edit` in the folder, and so is the list of the maps you changed. Do not delete `build` while you have drafts.

Stuck? Send Akaden the last lines of the black window.
