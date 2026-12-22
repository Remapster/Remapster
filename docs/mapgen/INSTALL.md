# Installing mapgen

What you need to run `tools/mapgen` (mapgen) and the sessions of its roles on Windows, Linux or macOS. The commands and mapgen itself are described in [`tools/mapgen/README.md`](../../tools/mapgen/README.md).

Only Linux is tested. Steps marked **(not verified)** come from the tools' own documentation and have not been run on that system yet. If you run them, fix this page with what actually worked.

## What needs what

| Tool | Needed for |
|---|---|
| uv, with Python 3.12 or newer | everything |
| The Python packages below | everything; `ximap.py` in a role's sandbox needs only numpy and Pillow |
| `rsvg-convert` (librsvg) | `compose`, `picture`, the vector map types of `ximap`, the style previews |
| A C++ compiler (g++ or clang++) | `build-recast`, once per checkout |
| A headless OpenGL context (moderngl) | `texture` and `extract`, the texture and height maps; their tests skip without one |
| The FFXI client | every step that reads the game's data |
| gh | opening pull requests for a finished map |
| The fonts Crimson Pro and Uncial Antiqua | labels in composed maps and style previews look right |

Node is not needed. Nothing in the repository runs JavaScript.

## 1. uv and Python

uv runs mapgen with its packages in a cached environment, so nothing is installed into your system Python. It fetches a Python if you don't have one.

| OS | Install |
|---|---|
| Linux | `curl -LsSf https://astral.sh/uv/install.sh \| sh`, or your distribution's package (`pacman -S uv`, ...) |
| macOS | `brew install uv`, or the same curl installer **(not verified)** |
| Windows | `winget install --id astral-sh.uv -e` in PowerShell **(not verified)** |

The packages are the `--with` list every command in the README uses:

```
uv run --with numpy,shapely,scipy,pillow,pyyaml,jsonschema,lxml,moderngl python -m tools.mapgen --help
```

Run that once from the repository root; uv downloads the packages and later runs start at once. The tests use the same list:

```
uv run --with numpy,shapely,scipy,pillow,pyyaml,jsonschema,lxml,moderngl python -m unittest discover -s tools/mapgen/tests -t .
```

There is no lock file, so uv takes the newest release of each package. `build-recast` unpacks with `tarfile`'s `filter='data'`, so use Python 3.12 or newer (`uv python install 3.13` if uv picks an older one).

## 2. rsvg-convert

| OS | Install |
|---|---|
| Debian, Ubuntu | `sudo apt-get install librsvg2-bin` |
| Fedora | `sudo dnf install librsvg2-tools` |
| Arch | `sudo pacman -S librsvg` |
| macOS | `brew install librsvg` **(not verified)** |
| Windows | MSYS2 **(not verified)**: install it from msys2.org, then in its UCRT64 shell run `pacman -S --needed mingw-w64-ucrt-x86_64-librsvg`, and add `C:\msys64\ucrt64\bin` to your `PATH` |

Check with `rsvg-convert --version`. On Windows the DLLs it needs sit beside it in `ucrt64\bin`, so keep that whole folder on `PATH`, not a copy of the exe.

## ximap on Windows

`ximap` (SPEC 26) runs the same commands in PowerShell, cmd and bash. **(not verified on Windows; checked with PowerShell 7.7 on Linux)**

- **Commas.** PowerShell 7 passes `1200,640`, `--maps texture,gamemap` and uv's `--with numpy,pillow` as one word each. If an older Windows PowerShell 5.1 splits them, ximap still reads `1200 640` as one corner and `--maps texture gamemap` as two types. uv's `--with` can also be written `--with numpy --with pillow`.
- **Paths.** `--out` takes `C:\...` and `build/...` alike. Don't end a quoted path with a backslash (`"C:\x\views\"`): leave it off.
- **Drives.** A sandbox only ever reads its own folder. The repository and the work root may sit on different drives.
- **Long paths.** A picture's name is up to about 100 characters. Keep the work root short (`C:\work`), or turn on Windows' long paths, so a run folder's `views\` stays under 260 characters.
- **Console.** A console in cp1252 or cp437 shows the characters it lacks as `\u...` escapes; nothing fails. `$env:PYTHONUTF8 = '1'` prints them as they are, in a terminal that shows UTF-8.
- **Line ends.** A checkout with CRLF line ends (git's `text=auto` with `core.autocrlf`) still counts as the drawing `compose` saw.

## 3. A C++ compiler, and Recast

`build-recast` downloads Recast v1.6.0 into `build/third_party/`, checks it against a pinned SHA-256, and compiles `tools/mapgen/recast/bake.cpp` with it. It runs `$CXX` if set, else `g++`, else `clang++`, with GCC-style flags (`-O2 -std=c++14`). There is no CMake step. Recast is fetched at build time and never committed (`tools/mapgen/THIRD_PARTY.md`).

| OS | Compiler |
|---|---|
| Debian, Ubuntu | `sudo apt-get install build-essential` |
| Fedora | `sudo dnf install gcc-c++` |
| Arch | `sudo pacman -S gcc` |
| macOS | `xcode-select --install` gives `clang++` **(not verified)** |
| Windows | MSYS2's MinGW g++ **(not verified)**: `pacman -S --needed mingw-w64-ucrt-x86_64-gcc` in the UCRT64 shell, with `ucrt64\bin` on `PATH` as above. Visual Studio's `cl.exe` takes other flags and does not work; an LLVM `clang++` should |

Then, from the repository root:

```
uv run --with numpy,shapely,scipy,pillow,pyyaml,jsonschema,lxml,moderngl python -m tools.mapgen build-recast
```

`$CXX` must be the compiler's path alone, without flags.

## 4. A headless OpenGL context

The texture render (`texture.py`) asks moderngl for a standalone context: EGL on Linux, the platform's own (WGL on Windows, CGL on macOS) elsewhere.

- Linux: an EGL driver, which every Mesa or NVIDIA install has. On Debian and Ubuntu, `sudo apt-get install libegl1 libgl1` if it is missing.
- macOS and Windows: the system's OpenGL **(not verified)**. moderngl ships wheels for both.

Check with `uv run --with moderngl python -c "import moderngl; print(moderngl.create_standalone_context().info['GL_RENDERER'])"` (on Linux add `backend='egl'` inside the call).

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

`editor` is the name under which this computer's runs go into the roles' history in git, and `bot`, optional, the agent that runs mapgen for you. Names only, no email address. `mapgen doctor` says when `editor` is missing, and names a key of before 2026-12-22 that is still there.

`python -m tools.mapgen workdir` prints the work root. Renders and decoded images are Square Enix data, so they stay there and are never committed.

## 6. Fonts

Composed maps and the style previews use Crimson Pro and Uncial Antiqua, both free from Google Fonts. Install them as your system installs fonts (on Linux into `~/.local/share/fonts`, then `fc-cache -f`). Without them `rsvg-convert` falls back to another serif and the labels change size. See `docs/style/README.md`.

## 7. The role skills for Codex

The role skills live in `.claude/skills/`, which Claude Code reads. Codex reads `.agents/skills/`. The repository has no such link, so make one in your checkout:

- Linux, macOS: `mkdir -p .agents && ln -s ../.claude/skills .agents/skills`
- Windows, in cmd: `mkdir .agents` then `mklink /J .agents\skills .claude\skills` (a junction needs no administrator rights) **(not verified)**

git does not ignore `.agents/`; add it to `.git/info/exclude` so it is never committed. `agent-in` copies a role's skill into the sandbox from `.claude/skills/` either way.

## 8. gh

The GitHub CLI opens the pull request for a finished map.

| OS | Install |
|---|---|
| Debian, Ubuntu | GitHub's apt repository, see cli.github.com |
| Fedora | `sudo dnf install gh` |
| Arch | `sudo pacman -S github-cli` |
| macOS | `brew install gh` **(not verified)** |
| Windows | `winget install --id GitHub.cli -e` **(not verified)** |

Then `gh auth login`.

## Checking the install

From the repository root:

```
uv --version
rsvg-convert --version
g++ --version            # or clang++ --version, or "$CXX" --version
gh --version
uv run --with numpy,shapely,scipy,pillow,pyyaml,jsonschema,lxml,moderngl python -m unittest discover -s tools/mapgen/tests -t .
```

Tests that need OpenGL or `rsvg-convert` skip without them. The Lower Jeuno texture tests (`test_texture.LowerJeunoTextureMapTests`) run whenever OpenGL works, and need the client and a built 245: run `build-recast` and `setup 245` first, or expect those three to fail in a fresh checkout.
