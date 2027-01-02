#!/bin/sh
# Install AS3K from an unpacked release package.
# Usage: ./install.sh [PREFIX]   (default /usr/local; ~/.local installs for one user)
set -eu
HERE=$(CDPATH= cd -- "$(dirname -- "$0")" && pwd -P)
PREFIX=${1:-/usr/local}
[ -x "$HERE/as3k/alphasma3k" ] || { echo "Run this from the unpacked release package" >&2; exit 2; }
case "$PREFIX" in /*) ;; *) echo "PREFIX must be an absolute path" >&2; exit 2;; esac
SUDO=
if ! mkdir -p "$PREFIX/libexec" 2>/dev/null || [ ! -w "$PREFIX/libexec" ]; then SUDO=sudo; fi
LIB=$PREFIX/libexec/as3k
TMP=$(mktemp -d)
trap 'rm -rf "$TMP"' EXIT
entry() { # command, script, title, categories
    printf '#!/bin/sh\nexec python3 -B "%s/scripts/%s" "$@"\n' "$LIB" "$2" > "$TMP/$1"
    printf '[Desktop Entry]\nType=Application\nName=%s\nExec="%s/bin/%s"\nIcon=input-keyboard\nTerminal=false\nCategories=%s\n' \
        "$3" "$PREFIX" "$1" "$4" > "$TMP/$1.desktop"
}
entry as3k as3k-stable "AS3K Emulator" "Education;Utility;"
entry as3k-rom-builder as3k-rom-builder "AS3K ROM Builder" "Development;Utility;"
entry as3k-applet-test as3k-applet-test "AS3K Applet Test" "Development;Utility;"
$SUDO mkdir -p "$LIB" "$PREFIX/bin" "$PREFIX/share/applications"
$SUDO cp -R "$HERE/as3k/." "$LIB/"
for c in as3k as3k-rom-builder as3k-applet-test; do
    $SUDO install -m 0755 "$TMP/$c" "$PREFIX/bin/$c"
    $SUDO install -m 0644 "$TMP/$c.desktop" "$PREFIX/share/applications/$c.desktop"
done
echo "Installed: $PREFIX/bin/as3k"
echo "Place your own ROM files in ~/.config/as3k/roms (see INSTALL.md)."
