# Installing AS3K on Linux

AS3K needs Python 3, PyGObject with GTK 3 (`python3-gi` and `gir1.2-gtk-3.0`
on Debian) and SDL2.

1. Unpack the package and open a terminal in its folder.
2. Run `./install.sh` to install it for everybody (it uses `sudo` if needed),
   or `./install.sh ~/.local` to install it only for you.
3. Place your own ROM files as shown below.
4. Run `as3k`, or open **AS3K Emulator** in the applications menu.

## ROM files

They are not included. Keep these names and folders:

```
~/.config/as3k/roms/asma3ksw/os3k_min_writer.bin
~/.config/as3k/roms/ks0066.zip        (contains ks0066_f05.bin)
```

`AS3K_ROMPATH` can point to another folder. The checksums are in
`docs/provenance.md` of the source repository.
