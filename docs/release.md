# A release

A release is a page under [Releases](https://github.com/Remapster/Remapster/releases) with the addon for both launchers and the maps as packs. GitHub builds all but the DAT pack, which needs the game. Everything goes into a draft first, which only people who can write here see. An editor publishes it by hand.

| what | when | where the zips go |
|---|---|---|
| the addon's two zips, [`addon-packages`](../.github/workflows/addon-packages.yml) | when the addon's code changes on `master`, or by hand | the run's page, for 14 days |
| a draft with the addon's zips, the PNG pack and the SVG pack, [`release-draft`](../.github/workflows/release-draft.yml) | by hand | the draft |
| the DAT pack, `./mg pack dat` ([dat-pack.md](dat-pack.md)) | by hand, on a PC with the game | the draft, by `tools/addon/release.py` |

On a public repository everybody who is signed in to GitHub can take the zips from the page of a run.

## Step by step

1. **Numbers.** Raise them as [the addon's README](../addons/remapster/README.md#packages) says, and write into [`release-notes.md`](release-notes.md) what is new. Merge that.
2. **Build.** On GitHub: Actions, `release-draft`, "Run workflow". Or `gh workflow run release-draft.yml`, with `-f commit=…` for an older commit of `master`. At the end there is a draft. When an earlier release has the same number of the maps, only the addon is built: the packs of that number are out already, so say in the notes which release has them. Step 3 then falls away.
3. **DAT pack.** On the PC with the game, check out the same commit and build the pack. Then go back to the newest `master`, where the newest notes are, and add it:
   ```sh
   git checkout COMMIT && ./mg pack dat --out FOLDER
   git checkout master && git pull
   python3 -m tools.addon.release draft FOLDER
   ```
   It stops when the commit, the version or a checksum does not fit, or when a number is released already. `check` in place of `draft` only looks. It writes the notes into the draft again, so a change of them belongs into the file.
4. **Look.** On a Linux PC with Ashita's SDK run `addons/remapster/tools/build.sh standin`: GitHub does not have the stand-in game. Then load both zips of the addon in the game.
5. **Publish.** Type the command that the script printed: `gh release edit v0.7.1.2 -R Remapster/Remapster --target COMMIT --draft=false`. GitHub then makes the tag on that commit. The button on the page can put the tag on another one, as a draft made by the workflow does not always know its commit.

To try it all: `gh workflow run release-draft.yml -f maps="230/0 61/0"` builds packs of these maps only, and the draft is called TEST. Delete it afterwards with the command that the run prints.

If something is badly wrong after step 5, `gh release edit v0.7.1.2 -R Remapster/Remapster --draft=true` takes the zips off the page. The repaired version gets a new number.
