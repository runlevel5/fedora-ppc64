#!/bin/bash
# Run by .copr/Makefile after the remote sources are downloaded, with the spec
# as $1: generates the sources of bun.spec that are not plain downloads, so
# the RPM builds offline.
#
#   Source1  the JavaScriptCore part of oven-sh/WebKit at the commit bun pins
#   Source2  bun's build cache: its vendored C/C++ dependencies and the
#            Node.js headers, as bun's own fetch step stores them
#   Source3  the crates of Cargo.lock and of the Rust standard library (bun
#            builds std itself) as a `cargo vendor` directory, with the
#            cargo configuration that selects it (config.toml, where
#            @VENDOR@ stands for the directory)
#   Source4  an npm cache holding what the build scripts `npm ci`
#   Source5  the output of the code generators that need bun's bundler,
#            for linux-ppc64le (see ppc64-002-build-prebuilt-codegen.patch)
#
# Needs network access. Source5 needs a bun that runs on this machine: $BUN,
# or `bun` in PATH, or (x86_64 and aarch64) the official release, which is
# downloaded and checked against the release's SHASUMS256.txt.
set -euo pipefail

spec=$(readlink -f "$1")
specdir=$(dirname "$spec")
version=$(rpmspec -q --srpm --qf '%{version}' "$spec")
src() { rpmspec -P "$spec" | sed -n "s|^Source$1:[[:space:]]*||p" | sed 's|.*/||'; }
macro() { sed -n "s|^%global[[:space:]]*$1[[:space:]]*||p" "$spec"; }
webkit_commit=$(macro webkit_commit)
rust_nightly=$(macro rust_nightly)

webkit_tar=$specdir/$(src 1)
cache_tar=$specdir/$(src 2)
cargo_tar=$specdir/$(src 3)
npm_tar=$specdir/$(src 4)
codegen_tar=$specdir/$(src 5)

missing=0
for f in "$webkit_tar" "$cache_tar" "$cargo_tar" "$npm_tar" "$codegen_tar"; do
    [ -f "$f" ] || missing=1
done
[ $missing = 0 ] && exit 0

if [ "$(id -u)" = 0 ] && command -v dnf >/dev/null; then
    dnf -y install git-core patch xz unzip cargo nodejs26 nodejs26-npm
fi
node=$(command -v node-26 || command -v node)
npm=$(command -v npm-26 || command -v npm)

work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
pack() { # pack <tarball> <directory containing the top-level entry> <entry>
    tar -cJf "$1" --owner=0 --group=0 --sort=name -C "$2" "$3"
}

# The patched bun tree: every step below reads its lock files and build scripts.
mkdir "$work/bun"
tar -xf "$specdir/$(src 0)" -C "$work/bun" --strip-components=1
for p in "$specdir"/ppc64-0*.patch; do
    patch -d "$work/bun" -p1 -s --fuzz=0 < "$p"
done

# Source1: JavaScriptCore, WTF and bmalloc, and what their CMake pulls in.
if [ ! -f "$webkit_tar" ]; then
    name=$(basename "$webkit_tar" .tar.xz)
    git -C "$work" init -q "$name"
    (
        cd "$work/$name"
        git sparse-checkout set --no-cone '/*' '!/*/' /Source/ '!/Source/*/' \
            /Source/bmalloc/ /Source/WTF/ /Source/JavaScriptCore/ /Source/cmake/ \
            /Source/ThirdParty/capstone/ /Source/ThirdParty/unifdef/ \
            /Source/ThirdParty/gtest/ /Source/ThirdParty/gmock/ /Tools/
        git fetch -q --depth 1 --filter=blob:none https://github.com/oven-sh/WebKit.git "$webkit_commit"
        git checkout -q FETCH_HEAD
        rm -rf .git
    )
    pack "$webkit_tar" "$work" "$name"
fi

# Source2: run bun's own fetch for each dependency, into an empty cache. The
# tarballs are named after the commit and the patches bun applies, so the
# build finds them only if it is the same patched tree.
if [ ! -f "$cache_tar" ]; then
    name=$(basename "$cache_tar" .tar.xz)
    mkdir -p "$work/$name"
    cat > "$work/bun/scripts/build/prefetch.ts" <<'EOF'
// Fills a cache directory with what a linux-ppc64le build fetches.
import { spawnSync } from "node:child_process";
import { mkdtempSync } from "node:fs";
import { tmpdir } from "node:os";
import { join, resolve } from "node:path";
import { allDeps } from "./deps/index.ts";
import { NODEJS_VERSION } from "./deps/nodejs-headers.ts";

const cacheDir = resolve(process.argv[2]!);
const repoRoot = resolve(import.meta.dirname, "..", "..");
const scratch = mkdtempSync(join(tmpdir(), "bun-prefetch-"));
const cfg: any = {
  cacheDir, cwd: repoRoot, os: "linux", arch: "ppc64le", abi: "gnu",
  linux: true, unix: true, ppc64: true, x64: false, arm64: false,
  darwin: false, windows: false, freebsd: false,
  release: true, debug: false, asan: false, lto: false, tinycc: false,
  webkit: "local", nodejsVersion: NODEJS_VERSION, host: { os: "linux", arch: "ppc64le" },
};
const fetchCli = join(import.meta.dirname, "fetch-cli.ts");
const run = (args: string[]) => {
  const result = spawnSync(process.execPath, [...process.execArgv, fetchCli, ...args], { stdio: "inherit" });
  if (result.status !== 0) throw new Error(`fetch-cli ${args.slice(0, 2).join(" ")} failed`);
};
for (const dep of allDeps) {
  if (dep.name === "WebKit" || dep.name === "tinycc") continue;
  if (dep.enabled !== undefined && !dep.enabled(cfg)) continue;
  const source = dep.source(cfg);
  if (source.kind === "github-archive") {
    const patches = dep.patches === undefined ? [] : typeof dep.patches === "function" ? dep.patches(cfg) : dep.patches;
    run(["dep", dep.name, source.repo, source.commit, join(scratch, dep.name), join(cacheDir, "tarballs"), ...patches.map(p => resolve(repoRoot, p))]);
  } else if (source.kind === "prebuilt") {
    run(["prebuilt", dep.name, source.url, source.destDir, source.identity, ...(source.rmAfterExtract ?? [])]);
  }
}
EOF
    "$node" --experimental-strip-types --disable-warning=MODULE_TYPELESS_PACKAGE_JSON \
        "$work/bun/scripts/build/prefetch.ts" "$work/$name"
    rm "$work/bun/scripts/build/prefetch.ts"
    pack "$cache_tar" "$work" "$name"
fi

# Source3: lolhtml and rust-argon2 are path dependencies of the workspace that
# live in bun's vendor/ (from the cache above). The standard library has its
# own lock file, in the rust-src of the pinned nightly: with crates.io
# replaced by the vendor directory, cargo looks for its crates there too.
if [ ! -f "$cargo_tar" ]; then
    name=$(basename "$cargo_tar" .tar.xz)
    mkdir -p "$work/cache" && tar -xf "$cache_tar" -C "$work/cache" --strip-components=1
    for dep in lolhtml rust-argon2; do
        mkdir -p "$work/bun/vendor/$dep"
        tar -xf "$work"/cache/tarballs/$dep-*.tar.gz -C "$work/bun/vendor/$dep" --strip-components=1
    done
    mkdir "$work/rust-src"
    curl -sSLf "https://static.rust-lang.org/dist/${rust_nightly#nightly-}/rust-src-nightly.tar.xz" |
        tar -xJ -C "$work/rust-src" --strip-components=1
    std=$work/rust-src/rust-src/lib/rustlib/src/rust/library
    (cd "$work/bun" && RUSTC_BOOTSTRAP=1 cargo vendor --locked --versioned-dirs --sync "$std/Cargo.toml" "$work/$name" \
        > "$work/cargo-config.toml" 2> "$work/cargo-vendor.log" || { cat "$work/cargo-vendor.log" >&2; exit 1; })
    test -s "$work/cargo-config.toml"
    sed "s|$work/$name|@VENDOR@|g" "$work/cargo-config.toml" > "$work/$name/config.toml"
    pack "$cargo_tar" "$work" "$name"
fi

# Source4: `npm ci` in the three directories the build installs, as the build
# does it (scripts/build/npm-ci.ts writes the package-lock.json from bun.lock),
# for the target's optional dependencies: esbuild's binary is one.
if [ ! -f "$npm_tar" ]; then
    name=$(basename "$npm_tar" .tar.xz)
    for dir in . packages/bun-error src/node-fallbacks; do
        npm_config_cache=$work/$name npm_config_cpu=ppc64 npm_config_os=linux npm_config_libc=glibc \
            "$node" --experimental-strip-types --disable-warning=MODULE_TYPELESS_PACKAGE_JSON \
            "$work/bun/scripts/build/npm-ci.ts" "$npm" "$work/bun/$dir"
    done
    rm -rf "$work/$name/_logs"
    pack "$npm_tar" "$work" "$name"
fi

# Source5: the code generators that need bun's bundler.
if [ ! -f "$codegen_tar" ]; then
    name=$(basename "$codegen_tar" .tar.xz)
    bun=${BUN:-$(command -v bun || true)}
    if [ -z "$bun" ]; then
        case $(uname -m) in
            x86_64) asset=bun-linux-x64-baseline ;;
            aarch64) asset=bun-linux-aarch64 ;;
            *) echo "sources.sh: set BUN to a bun $version that runs on $(uname -m)" >&2; exit 1 ;;
        esac
        url=https://github.com/oven-sh/bun/releases/download/bun-v$version
        curl -sSLf -o "$work/$asset.zip" "$url/$asset.zip"
        curl -sSLf -o "$work/SHASUMS256.txt" "$url/SHASUMS256.txt"
        (cd "$work" && grep " $asset.zip\$" SHASUMS256.txt | sha256sum -c --quiet -)
        unzip -q -d "$work" "$work/$asset.zip"
        bun=$work/$asset/bun
    fi
    (cd "$work/bun" && GIT_SHA=$(macro bun_commit) "$bun" scripts/build.ts --profile=release --mode=codegen \
        --os=linux --arch=ppc64le --abi=gnu --canary=off)
    mkdir -p "$work/$name/release-codegen" "$work/$name/source/src/runtime/bake"
    cp -a "$work/bun/build/release-codegen/codegen" "$work/bun/build/release-codegen/js" "$work/$name/release-codegen/"
    cp -a "$work/bun/build/types" "$work/$name/"
    cp -a "$work/bun/src/runtime/bake/generated.ts" "$work/$name/source/src/runtime/bake/"
    pack "$codegen_tar" "$work" "$name"
fi
