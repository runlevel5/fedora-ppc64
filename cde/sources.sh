#!/bin/sh
# Run by .copr/Makefile, with the spec as $1: makes Source0, a tarball of the
# cde/ directory of upstream's git repository at the spec's %{commit}.
# SourceForge has no stable snapshot tarballs to download instead.
set -eu

spec=$1
specdir=$(cd "$(dirname "$spec")" && pwd)
commit=$(sed -n 's|^%global[[:space:]]\{1,\}commit[[:space:]]\{1,\}||p' "$spec")
source0=$(rpmspec -P "$spec" | sed -n 's|^Source0:[[:space:]]*||p')
[ -f "$specdir/$source0" ] && exit 0

if [ "$(id -u)" = 0 ] && command -v dnf >/dev/null; then
    dnf -y install git-core xz
fi

work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
git -C "$work" init -q cde
cd "$work/cde"
git fetch -q --depth 1 https://git.code.sf.net/p/cdesktopenv/code "$commit"
git archive --format=tar --prefix="${source0%.tar.xz}/" \
    --mtime="$(git log -1 --format=%cI FETCH_HEAD)" FETCH_HEAD:cde |
    xz -9 -T0 > "$specdir/$source0.tmp"
mv "$specdir/$source0.tmp" "$specdir/$source0"
