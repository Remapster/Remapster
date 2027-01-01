# The DAT pack

All finished maps that the game has a file for, in one zip, for the game's own map window. Players load it with [XIPivot](https://github.com/HealsCodes/XIPivot), in Windower 4 or Ashita v4. How a map becomes a DAT is in [mapgen's SPEC, section 59](mapgen/SPEC.md), how the pack is made and checked in section 60. What players read is [`dat-pack-install.md`](dat-pack-install.md), and in the zip [`assets/datpack/README.txt`](../assets/datpack/README.txt).

The zip and the DATs never go into git: each DAT has 272 bytes of the game's file.

## Make it

It needs the installed game, which it only reads, a clean checkout, 2.5 GB of room in the folder after `--out`, and `mapdat`: `cargo build --release` in `tools/mapdat`.

```sh
nice systemd-run --user --scope -p MemoryMax=6G -p MemorySwapMax=0 -p CPUQuota=600% ./mg pack dat --out FOLDER
```

It takes about 20 minutes with six maps at once on a PC that is busy with other work (2026-12-31, 616 maps, 981 MB). `--jobs` changes that. A few maps to try it: `./mg pack dat 230 61 --out FOLDER`; "trial" is then in the name of the zip.

There is no zip unless every finished map that the game has a file for is in it and right. The end of what it prints has the size, the finished maps that the game has no file for, and the maps that stay the game's own. Read that list: a map that says "not finished yet" is one that players will see dark beside ours.

After an update of the game it may stop and say that the game has other map files. Then run `./mgpy -m tools.mapgen.datfiles`, look at what changed in `tools/mapdat/maps.tsv`, and commit it first.

## Release it

It goes into the same draft as the addon and the other packs, which an editor publishes: [release.md](release.md), step 3. Before that, look at it in the game, in both launchers, installed by its own README: a town, a field, a dungeon with several maps, a [S] zone, an Abyssea zone, a ship.
