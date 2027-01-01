# Contributing

## Something is wrong

Report it at [Remapster/downloads](https://github.com/Remapster/downloads/issues), whether it is a wrong map or the addon. For a map, say which zone, which map of it and where on it, such as H-8, and what is there in the game. A screenshot helps.

Most of the issues here in the source repository are regeneration tickets, which mapgen opens, reads and closes by itself. It reads only those of the project's members.

## A change of yours

The project takes changes only as pull requests, for the code and the art alike. Make a fork, and open the pull request from it against `master`. For anything large, and for how a map should look, ask in an issue first: Akaden and Spalose decide that.

- **The addon:** `cargo fmt --all`, `cargo clippy --locked --workspace --all-targets` and `cargo test --locked --workspace` in `addons/remapster`.
- **mapgen:** `./mg install`, then `./mgpy -m unittest discover -s tools/mapgen/tests -t .` ([INSTALL](docs/mapgen/INSTALL.md)). Tests that need the game skip without it.
- **Nothing of the game's own data** goes into git: no textures, no game maps, no pictures rendered from them, no decoded files. The same goes for data from server projects such as LandSandBoat.

The jobs for a pull request from outside start after one of us has looked at it.

## Licences

Whoever opens a pull request allows the project to use what is in it under the project's licences: code under the [Apache License 2.0](LICENSE), art under [the licence of the art](ART-LICENCE.md). The pull request and the history on GitHub are the credit, there is no separate list.
