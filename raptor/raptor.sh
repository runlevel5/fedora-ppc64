#!/bin/sh
# Runs Raptor in the user's game directory, ${XDG_DATA_HOME:-~/.local/share}/Raptor,
# where the game looks for its GLB files and keeps its configuration
# (SETUP.INI) and saved games. The GLB files of a copy of the game in
# @DATADIR@, shared by all users, are linked there; files already in the game
# directory are kept, so a copy of the game can also be installed there.
datadir=@DATADIR@
gamedir=${XDG_DATA_HOME:-$HOME/.local/share}/Raptor

mkdir -p "$gamedir" || exit 1
# Links to shared files that are gone, e.g. after the data was removed
find "$gamedir" -maxdepth 1 -xtype l -lname "$datadir/*" -delete
for f in "$datadir"/*; do
    [ -f "$f" ] || continue
    # The game reads FILE0000.GLB or file0000.glb
    ls "$gamedir" | grep -qix "$(basename "$f")" || ln -s "$f" "$gamedir/"
done

if ! ls "$gamedir" | grep -qix file0000.glb; then
    echo "raptor: no Raptor game data in $gamedir: copy the GLB files" \
        "(FILE0000.GLB to FILE0001.GLB of the shareware version, or to" \
        "FILE0004.GLB of the full version, 1.2 or later) there or to $datadir" >&2
    exit 1
fi

cd "$gamedir" && exec @LIBEXECDIR@/raptor "$@"
