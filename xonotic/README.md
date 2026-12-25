# xonotic

Xonotic has had no release since 0.8.6 (2023) and Fedora packages that one.
These two packages are a snapshot of its development instead, and go
together: with the 0.8.6 data, the current engine warns about hundreds of
unknown commands in its settings.

- `xonotic/`: the DarkPlaces engine, from
  [upstream's git](https://github.com/DarkPlacesEngine/DarkPlaces) with
  pending pull requests for ppc64le (see the spec), as `darkplaces` and, for
  Xonotic, `xonotic` and `xonotic-server`. Xonotic no longer has changes of
  its own to the engine: its `darkplaces` branch is upstream's, some commits
  behind. Built in COPR.
- `xonotic-data/`: the game data of one of upstream's
  [autobuilds](https://beta.xonotic.org/autobuild/) of the master branches,
  installed in `/usr/share/xonotic`. Built in COPR (about 1.2 GB). Upstream
  removes the autobuilds after some weeks, so to build it again later,
  `datadate` has to be bumped to a newer one, in both specs.

The game code is that of the master branch, not of 0.8.6: expect servers of
the 0.8.6 release not to accept it (not tested).
