# The database of what players send

Players send files of [remapster_capture](https://github.com/Remapster/remapster_capture) as [issues with the label `data`](https://github.com/Remapster/remapster_capture/issues?q=label%3Adata). This tool collects them in a database on your computer, and hands over only the positions that several players agree on. You run it by hand. It changes nothing on GitHub, and no zone file, marker or ticket here.

## Running

From the repo root, with Python 3.10 or newer, `gh` signed in, and the game installed:

```sh
python3 -m tools.capturedb fetch                  # takes the new files from GitHub
python3 -m tools.capturedb report                 # what they say
python3 -m tools.capturedb export accepted.txt    # the accepted positions, for tools/gatherers
python3 -m tools.gatherers --captures accepted.txt --dry-run
```

Say where the database is with `"captureData": "/some/folder"` in `local.settings.json`, or with `--data`. The folder must be outside every git checkout, as the files are the players'. It holds `captures.sqlite`, and in `files/` each file as it came, named by its hash. The game is found as in [tools/gatherers](../gatherers/README.md#running). `-h` lists the other options.

`fetch` takes the `.txt` and `.zip` files of an issue whose terms are ticked. A file that is too large, is not in the format or came before is refused, and the report says why. A damaged line is left out and the others count.

## What "accepted" means

**At least 2 GitHub accounts have the thing within 1 yalm of the same position** (`--accounts`, `--within`), that position is on floor we know, and the thing's id and name are in the game's own list. An account is one source, however many files it sends. The position handed over is one that a player recorded, no average.

- **Several places.** Chests, coffers, gathering points and `???` can have several accepted spots. The list is `SEVERAL` in [`agree.py`](agree.py). Anything else stands in one place. If accounts have it in different places, the report calls that a conflict. One accepted place stays accepted against a lone other one. Of two that are both agreed on, neither is accepted.
- **Monsters** roam, so they get an area: the same rule with 20 yalms (`--monsters-within`). What lies farther away from everybody else's positions is an outlier and is left out.
- **Doubtful** is a place more than 3 yalms from any floor in `zones/<zone>/`. It stays in the report. `export --doubtful` also hands over those that enough accounts agree on. Where we do not have all maps of a zone, no place in it is doubtful.
- **Ids shift with game updates.** If the name is in the zone once, at another id, the position counts for that one, with a note. If it is there several times, nobody can tell which it was, and it does not count. A shift between two things of the same name cannot be seen.
- **Copies.** All files are public. A position that is the same to the second as one from an earlier issue of another account does not count. Two friends who play side by side lose a few positions by this. Somebody who changes the times gets around it, and so does somebody with two accounts. So look at who agreed before you use the data. `--without ACCOUNT` leaves one out of the report and the export.
- **Marks** are the players' own words. The report lists them and nothing else uses them.

From one account, at most 50 positions of one thing count.

"NEW" in the report is what the last fetch made accepted. "Who sent what" is for the credits.

## Code

[`rcap.py`](rcap.py) reads the files and has the limits, [`store.py`](store.py) is the database and the fetching, [`game.py`](game.py) checks names and floor, [`agree.py`](agree.py) decides, [`__main__.py`](__main__.py) has the commands, the report and the export. Only the standard library is used. The tests need neither the game nor GitHub: `./mgpy -m unittest discover -s tools/capturedb/tests -t .`
