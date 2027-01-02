# Building from source

AS3K is MAME 0.289 reduced to a single driver. This repository holds every
file that differs from the official MAME source:

- `src/driver/` goes to `src/mame/skeleton/`.
- `src/core/` goes to `src/devices/machine/`: the MC68EZ328 processor with its
  UART and bootstrap mode, and the Intel 28F008B3 Flash memory.
- `scripts/prepare_tree.sh` also adds the machines of the driver to `mame.lst`.

## Requirements

A C++17 compiler, GNU make, Python 3, git, the SDL2, SDL2_ttf and Fontconfig
development files, and about 4 GB of free disk space.

## Steps

```sh
scripts/build.sh ../mame-as3k-build        # JOBS=4 to use four processors
scripts/package.sh ../mame-as3k-build/alphasma3k arm64 dist
```

`build.sh` downloads the MAME 0.289 source the first time, copies the AS3K
files over it, builds `alphasma3k` and validates it. Run it again after a
change to rebuild only what is needed.

See [INSTALL.md](INSTALL.md) to install the package.
