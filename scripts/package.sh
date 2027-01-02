#!/bin/sh
# Make the Linux release package.
# Usage: scripts/package.sh CORE ARCH OUTPUT_FOLDER   (ARCH: arm64, x86_64)
set -eu
[ "$#" -eq 3 ] || { echo "Usage: package.sh CORE ARCH OUTPUT_FOLDER" >&2; exit 2; }
REPO=$(CDPATH= cd -- "$(dirname -- "$0")/.." && pwd -P)
NAME=as3k-1.0-linux-$2
OUT=$3/$NAME
[ -s "$1" ] || { echo "Missing core: $1" >&2; exit 2; }
[ ! -e "$OUT" ] || { echo "Already exists: $OUT" >&2; exit 2; }
mkdir -p "$OUT/as3k/scripts" "$OUT/as3k/src/frontend"
install -m 0755 "$1" "$OUT/as3k/alphasma3k"
install -m 0644 "$REPO"/src/frontend/*.py "$REPO"/src/frontend/*.lua "$OUT/as3k/src/frontend/"
for s in as3k-stable as3k-diag as3k-ui as3k-rom-builder as3k-applet-test as3k_print_to_host.py; do
    install -m 0755 "$REPO/scripts/$s" "$OUT/as3k/scripts/$s"
done
install -m 0755 "$REPO/scripts/install.sh" "$OUT/install.sh"
install -m 0644 "$REPO/LICENSE" "$REPO/docs/mame-license.txt" "$REPO/docs/INSTALL.md" "$OUT/"
cd "$3"
tar --owner=0 --group=0 -czf "$NAME.tar.gz" "$NAME"
sha256sum "$NAME.tar.gz" > "$NAME.tar.gz.sha256"
echo "Package: $3/$NAME.tar.gz"
