#!/bin/sh
# Build the AS3K core natively on Linux.
# Usage: scripts/build.sh MAME_TREE
# JOBS sets the parallel jobs (default 1, suitable for small machines).
# Extra make options can be given in MAKE_OPTIONS.
set -eu
[ "$#" -eq 1 ] || { echo "Usage: build.sh MAME_TREE" >&2; exit 2; }
HERE=$(CDPATH= cd -- "$(dirname -- "$0")" && pwd -P)
"$HERE/prepare_tree.sh" "$1"
cd "$1"
# shellcheck disable=SC2086
make -j"${JOBS:-1}" SUBTARGET=alphasma3k SOURCES=src/mame/skeleton/alphasma3k.cpp \
    REGENIE=1 NOWERROR=1 PRECOMPILE=0 NO_OPENGL=1 USE_QTDEBUG=0 \
    NO_USE_PORTAUDIO=1 NO_USE_PULSEAUDIO=1 NO_USE_PIPEWIRE=1 NO_USE_MIDI=1 \
    USE_TAPTUN=0 USE_PCAP=0 TOOLS=0 TESTS=0 BENCHMARKS=0 \
    SYMBOLS=0 STRIP_SYMBOLS=1 OPTIMIZE=2 ${MAKE_OPTIONS:-}
./alphasma3k -validate
./alphasma3k -listfull | grep '^asma3ksw'
echo "Built: $(pwd)/alphasma3k"
