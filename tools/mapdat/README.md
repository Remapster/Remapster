# mapdat

Puts a picture of yours into a map file of FINAL FANTASY XI, and takes the picture out of one. The game then shows your map in its own map window. It is one program for Linux and Windows and needs no other.

It is part of [Remapster](../../README.md), but knows nothing of it: it works with any PNG.

```
mapdat info ROM/17/24.DAT
mapdat extract ROM/17/24.DAT west-ronfaure.png
mapdat replace ROM/17/24.DAT my-map.png out/ROM/17/24.DAT
```

## Replace a map

1. **Find the file.** [`maps.tsv`](maps.tsv) says which DAT is which map: `100  0  West Ronfaure  ROM/17/24.DAT  palette`. A map with something in the last column is shown from the file of another map.
2. **Draw.** Your PNG has to be a square with the whole map in it. `extract` gives you the game's own at 512 px. Keep every place where it is there, as the game puts the player's marker by the zone's scale and not by the picture. What is transparent in your PNG is transparent in the game.
3. **Make the new file** with `replace`. It reads what it wrote and says how far that is from your PNG: 1 to 2 of 255 on average is usual.
4. **Load it with [XIPivot](https://github.com/HealsCodes/XIPivot),** which gives the game your file in place of its own, in Windower and Ashita. Put it into a folder of its own among XIPivot's packs, as `data/DATs/<a name>/ROM/17/24.DAT` in Windower or `polplugins/DATs/<a name>/ROM/17/24.DAT` in Ashita, and add that name to XIPivot's settings, as [for our DAT pack](../../docs/dat-pack-install.md#install). The game's folder stays as it is.

mapdat never writes over a file that it reads, nor into the game's folder. It does replace a file that it made before, once it has read the new one back and found your picture in it.

| option of `replace` | without it |
|---|---|
| `--size 512`, `1024` or `2048` | the largest that your PNG fills. 2048 is the most a DAT can hold in a power of two. A larger PNG is made smaller |
| `--kind dxt3` or `palette` | `dxt3`, also where the original is a palette one: it has far more colours. `palette` has 256 for the whole map |
| `--brightness full` or `half` | `full`: the game shows the colours of your PNG. `half` is as dark as the game's own maps |
| `--start x,y` | your picture stands where the original stood. Most of the game's maps are drawn from their second row on, so at 2048 px yours starts 4 px down. `0,0` is for maps drawn from the zone's own data |

**Tested in the game** on 2026-12-30, with maps of 2048 px in three zones. The game takes DXT3 also for a map whose own file has a palette, and a palette of ours too. The whole picture shows, the right way up. It reads the file each time somebody opens the map.

**Brightness.** The game shows its own maps at half the brightness of their pictures. That comes from the DAT, not from the map window: the element has a colour for each corner, and the game multiplies the picture by it. Its own maps have 7F of FF there, and mapdat writes FF, so the window shows the colours of your PNG. A map that you did not replace stays at half and looks dark beside yours. `--brightness half` makes yours as dark.

**The player's marker** is up to 6 px of 2048 off the place where the player stands. The game rounds to its own 512 px, and its own maps have the same error.

`info` takes any DAT that is a row of chunks, not only maps. It names each chunk, the unknown ones too, and for a texture its size and kind.

## Build it

With [Rust](https://rustup.rs): `cargo build --release` in this folder. The program is `target/release/mapdat`. It is in Rust because the addon of Remapster is, and because that gives one small file to download.

## The format

Read from all 731 map DATs of the client of 2026-11-27. Numbers are little-endian. Every file is a row of chunks. A chunk has a header of 16 bytes, then its content, filled up with zeros to a multiple of 16:

| bytes | what |
|---|---|
| 0 | four letters, such as `m_10` |
| 4 | u32: the lowest 7 bits are the type, the next 19 the size in steps of 16 bytes, header included |
| 8 | 8 zeros |

A map has four: type 0x01 (32 bytes), the texture (0x20), the element that places it (0x31, 128 bytes) and the end (0x00, 16 bytes).

**The texture**, counted from the start of its content:

| bytes | what |
|---|---|
| 0 | the kind: 0xA1 is DXT3 (522 files), 0xB1 a palette (209 files). No map has another |
| 1 | name, 16 letters: `menumap m_100_00`, with the zone and the map in it |
| 17 | a BITMAPINFOHEADER: 40, width, height, 1 plane, 8 bits (also for DXT3), six numbers that are 0 but for the last, 32 |
| 57 | DXT3: `3TXD`, u32 bytes of the picture, u32 bytes in a row of blocks (4 times the width), then the blocks, **top row first** |
| 57 | palette: u32 10, 256 colours as blue, green, red, alpha, then a byte for each px, **bottom row first** |

There are no smaller copies of the picture (mipmaps). Every map of the game has 512 by 512 px.

**Alpha** counts to 0x80. The palettes have 128 for opaque, 46 of them 255. In DXT3, which has 4 bits, it is 7 or 8. mapdat writes 128 and 8. In the map window an 8 covers all that is behind the map. A palette's 128 does so only with the element's alpha at FF; with the game's 7F it lets about a twentieth through.

**The element**, counted from the start of its content:

| bytes | what |
|---|---|
| 0 | name, as the texture's |
| 16 | u8 1: how many textures. Then the name of it, 16 letters, in capitals in some files |
| 33 | u16 1: how many pictures. u8 1: how many parts it has |
| 36 | the part's four corners on the map, each i16 x and y: top left, top right, bottom left, bottom right |
| 52 | u16 width and height of the piece of the texture that is drawn, **in px of the texture** |
| 56 | u16 x and y where that piece starts. y is 1 in most files |
| 60 | u8 0 |
| 61 | four colours, each red, green, blue, alpha: at the top left, top right, bottom left and bottom right. In between they blend. The game multiplies the picture by them, FF being all of it: 7F gives 50% of the brightness, B0 69%, C0 75%. All sixteen bytes are 7F in the game's own maps and FF in those of mapdat |
| 77 | 01 00 02 02 |
| 81 | the texture's name again |

Two things to know when you write one:

- The size is in three places: the texture's header, the row and picture sizes of DXT3, and bytes 52 to 55 of the element. If the last ones stay at 512, the game shows a quarter of a map of 1024 px.
- The corner is where the world's origin lies: a corner of (-232, -272) says that it is at px (232, 272) of 512. The client has the same numbers in a table of its own. Leave them alone.

What is not known: what the 10 before a palette and the four bytes at 77 stand for. They are the same in every map.

## The code

| file | what it is |
|---|---|
| `src/chunk.rs` | the row of chunks, of any DAT: read it, and put another content into one |
| `src/texture.rs`, `dxt3.rs`, `palette.rs` | the content of a texture's chunk. They know nothing of maps |
| `src/map.rs` | what is special about a map: one texture, and the element that places it |
| `src/picture.rs` | PNGs, making one smaller, and how far two are apart |
| `src/lib.rs` | the parts above as a library, for `main.rs` and the tests |
| `src/main.rs` | the commands, and which files are never written over |

The tests make their own DATs, from the format above. Nothing of the game is in this repository.

## Licence

[Apache License 2.0](../../LICENSE), with the [notice](../../NOTICE) of the project. The licences of the code by others that is built in are in [`LICENCES.txt`](LICENCES.txt). A map that you take out of the game belongs to Square Enix, and a DAT that you make keeps the names and numbers of the original around your picture, 272 bytes in DXT3.

mapdat was written from the files themselves. It has no code of XI Tex Hammer or TexTool by Korith, the Windows programs that did this first.
Not made or approved by Square Enix. FINAL FANTASY XI is a trademark of Square Enix.
