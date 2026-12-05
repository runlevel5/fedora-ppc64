# unvanquished

- `unvanquished/`: the game from git: the Dæmon engine, the game logic and
  the base package. The game logic runs in a Native Client sandbox:
  - on ppc64le and aarch64, one native to the architecture, built from
    Dæmon's Native Client fork with the sandbox for that architecture
    (`native_client-*-sandbox.patch`);
  - on x86_64, Native Client's own sandbox. Its SDK (the Saigo compiler, the
    NaCl binutils and the target libraries) is built from source by
    `tools/x86_64_sdk/build_sdk.sh`, added by
    `native_client-x86_64-sdk.patch`, instead of being Google's prebuilt one.

  Built in COPR.
- `unvanquished-data/`: the textures, models, sounds and maps of the
  Unvanquished release, as built by upstream from
  [UnvanquishedAssets](https://github.com/UnvanquishedAssets/UnvanquishedAssets),
  installed in `/usr/share/unvanquished/pkg`. Built in COPR (about 500 MB).
  The Chasm map is left out: one of its sounds is CC BY-NC.
  `unvanquished-download-paks` fetches it into the home directory.

The engine loads the base package of `unvanquished`
(`unvanquished_0.56.2.<date>.dpk`, packed from git) rather than the
release's, and takes the other packages from `unvanquished-data`. On x86_64
that base package holds the game modules, as upstream's do. Servers of the
release send the release's base package; its game logic has no ppc64el or
arm64 module, so on those the engine runs the one installed with it, built
from git, which may not match.
