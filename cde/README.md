# cde

Fedora packaging for the Common Desktop Environment, moved here from
[runlevel5/cde-rpm](https://github.com/runlevel5/cde-rpm). It builds a
snapshot of upstream master
([cdesktopenv](https://sourceforge.net/projects/cdesktopenv/)), named by
`%{commit}` in `cde.spec`.

SourceForge has no stable snapshot tarballs, so `sources.sh` makes Source0:
it fetches `%{commit}` from upstream's git repository and archives its `cde/`
directory as `cde-<version>-<short commit>.tar.xz`. To update, change
`%{commit}` and `%{commitdate}` in the spec and remove the old tarball.

## Subpackages

    cde                  session, dtlogin, dtwm, all dt* programs
    cde-libs             shared libraries (DtSvc, DtWidget, DtHelp, DtPrint,
                         DtTerm, DtMrm, DtMmdb, DtSearch, DtXinerama,
                         ToolTalk, CSA)
    cde-devel            headers and static libraries
    cde-doc              dtinfo infolib (not noarch: ships dtinfo_start)
    cde-langpack-{de,fr,es,it,ja}
                         per-locale data (noarch)

The filesystem layout follows FHS, with CDE's own data in `/usr/share/cde`,
`/etc/cde` and `/var/lib/cde`; see `README.Fedora`, which is installed with
the package.

## Starting a CDE session

ToolTalk and the calendar daemon need rpcbind:

    sudo systemctl enable --now rpcbind.service
    sudo systemctl enable --now rpc.cmsd.service   # only if you use dtcm

From a text console with `startx`:

    cat > ~/.xinitrc <<'EOF'
    #!/bin/sh
    exec /etc/cde/Xsession
    EOF
    chmod +x ~/.xinitrc
    cp /usr/share/cde/config/sys.dtprofile ~/.dtprofile   # if you have none
    startx

Or with dtlogin as the display manager (`dtlogin.service` is a
`display-manager.service` alias, so disable the current one first):

    sudo systemctl disable gdm.service
    sudo systemctl enable dtlogin.service
    sudo reboot

Errors go to `~/.xsession-errors` and `/var/lib/cde/`.

## Patches

The FHS migration once carried here is upstream. Two patches remain:

- `0013-appmgr-make-action-files-executable.patch`: Application Manager
  entries (`Desktop_Apps/Dtcalc` etc.) are installed executable, which dtfile
  needs to treat them as actions; with a `#!/bin/sh` line, so that
  `brp-mangle-shebangs` keeps the execute bit.
- `0015-dtprintinfo-install-app-defaults.patch`: builds and installs Print
  Manager's app-defaults, so that it includes the shared `Dt` resources and
  its help pane is white like the other help viewers (SourceForge ticket
  #197).
