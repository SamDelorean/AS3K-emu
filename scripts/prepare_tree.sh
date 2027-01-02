#!/bin/sh
# Prepare a MAME 0.289 source tree that contains the AS3K machine.
# Usage: scripts/prepare_tree.sh DESTINATION
set -eu
[ "$#" -eq 1 ] || { echo "Usage: prepare_tree.sh DESTINATION" >&2; exit 2; }
REPO=$(CDPATH= cd -- "$(dirname -- "$0")/.." && pwd -P)
DEST=$1
MAME_TAG=mame0289
MAME_COMMIT=f34f02505e32c1993c6a782b6814232cbfc74e36

if [ ! -d "$DEST/.git" ]; then
    [ ! -e "$DEST" ] || { echo "Not a MAME checkout: $DEST" >&2; exit 2; }
    git clone -q --depth 1 --branch "$MAME_TAG" https://github.com/mamedev/mame.git "$DEST"
fi
[ "$(git -C "$DEST" rev-parse HEAD)" = "$MAME_COMMIT" ] || {
    echo "$DEST is not MAME 0.289 ($MAME_COMMIT)" >&2; exit 2; }

# Copy only what changed, so that a repeated build stays incremental.
put() { cmp -s "$1" "$2" || cp "$1" "$2"; }
for f in "$REPO"/src/core/*; do
    put "$f" "$DEST/src/devices/machine/$(basename "$f")"
done
for f in "$REPO"/src/driver/*; do
    put "$f" "$DEST/src/mame/skeleton/$(basename "$f")"
done

# Register the machines of the driver; MAME 0.289 only lists asma3k.
LIST=$DEST/src/mame/mame.lst
if ! grep -qx asma3ksw "$LIST"; then
    sed '/^asma3k$/a\
asma3kdi\
asma3kdv\
asma3kdvl\
asma3ksb\
asma3ksw' "$LIST" > "$LIST.new"
    mv "$LIST.new" "$LIST"
fi
for m in asma3k asma3kdi asma3kdv asma3kdvl asma3ksb asma3ksw; do
    grep -qx "$m" "$LIST"
done
echo "AS3K source tree ready: $DEST"
