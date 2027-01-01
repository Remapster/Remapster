# The DAT pack

All finished maps that the game has a file for, in one zip, for the game's own map window. Players load it with [XIPivot](https://github.com/HealsCodes/XIPivot), in Windower 4 or Ashita v4. How a map becomes a DAT is in [mapgen's SPEC, section 59](mapgen/SPEC.md), how the pack is made and checked in section 60. What players read is [`dat-pack-install.md`](dat-pack-install.md), and in the zip [`assets/datpack/README.txt`](../assets/datpack/README.txt).

The zip and the DATs never go into git: each DAT has 272 bytes of the game's file.

## Make it

It needs the installed game, which it only reads, a clean checkout, 2.5 GB of room in the folder after `--out`, and `mapdat`: `cargo build --release` in `tools/mapdat`.

```sh
nice systemd-run --user --scope -p MemoryMax=6G -p MemorySwapMax=0 -p CPUQuota=600% ./mg datpack --out FOLDER
```

It takes about 20 minutes with six maps at once on a PC that is busy with other work (2026-12-31, 616 maps, 981 MB). `--jobs` changes that. A few maps to try it: `./mg datpack 230 61`; "part" is then in the name of the zip.

There is no zip unless every finished map that the game has a file for is in it and right. The end of what it prints has the size, the finished maps that the game has no file for, and the maps that stay the game's own. Read that list: a map that says "not finished yet" is one that players will see dark beside ours.

After an update of the game it may stop and say that the game has other map files. Then run `./mgpy -m tools.mapgen.datfiles`, look at what changed in `tools/mapdat/maps.tsv`, and commit it first.

## Release it

An editor decides that a release goes out. These steps make nothing public before the last one.

1. Check out the commit on master that the release is made from, the same as for the addon. `zones/version.txt` has the number of this set of maps, the fourth of the addon's version. Whoever publishes a new set raises it first. The pack has it, as "map data 1", and the commit in its name and in its README.
2. Make the pack as above. Keep what it prints.
3. Look at it in the game, in both launchers, installed by its own README: a town, a field, a dungeon with several maps, a [S] zone, an Abyssea zone, a ship.
4. The pack is a second download beside the addon on [the releases page](https://github.com/Remapster/Remapster/releases). Put it into the draft that the addon's release already has, and its line into `SHA256SUMS` there:
   `sha256sum remapster-maps-*.zip`, then `gh release upload TAG remapster-maps-*.zip SHA256SUMS --clobber -R Remapster/Remapster`
   A file of a GitHub release can have up to 2 GB.
5. Download the zip from the draft and compare the checksum.
6. An editor publishes it.
