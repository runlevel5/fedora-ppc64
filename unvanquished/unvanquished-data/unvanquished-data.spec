%global cdn https://cdn.unvanquished.net/unvanquished_%{version}/pkg

Name:           unvanquished-data
Version:        0.56.2
Release:        1%{?dist}
Summary:        Game data for Unvanquished

# The packages built by upstream from https://github.com/UnvanquishedAssets
# (the maps need q3map2 and hours of light compiling, the other assets
# Urcheon and its tools): the files unvanquished-download-paks fetches,
# except map-chasm (below). The README.md and about/*.txt files of each
# package, installed as documentation, give the licenses of its assets:
# most packages:                          CC-BY-SA-3.0
# unvanquished (base package):            CC-BY-SA-2.5
# map-parpax, tex-ex, tex-exm:            CC-BY-SA-4.0
# tex-pk01, tex-pk02, assets of maps:     CC-BY-3.0
# tex-common, res-leveleditor, others:    CC0-1.0
# tex-trak5:                              MIT
# tex-space, tex-vega:                    CC-BY-SA-3.0 OR GPL-2.0-only
# skybox of map-perseus:                  WTFPL
# assets of map-spacetracks, station15:   LicenseRef-Fedora-Public-Domain
# DejaVu font (base package):             Bitstream-Vera AND LicenseRef-Fedora-Public-Domain
# Unifont (base package):                 GPL-2.0-or-later WITH Font-exception-2.0
License:        CC-BY-SA-3.0 AND CC-BY-SA-2.5 AND CC-BY-SA-4.0 AND CC-BY-3.0 AND CC0-1.0 AND MIT AND (CC-BY-SA-3.0 OR GPL-2.0-only) AND WTFPL AND LicenseRef-Fedora-Public-Domain AND Bitstream-Vera AND GPL-2.0-or-later WITH Font-exception-2.0
URL:            https://github.com/UnvanquishedAssets/UnvanquishedAssets
Source0:        %{cdn}/md5sums#/unvanquished-%{version}-md5sums
Source1:        %{cdn}/map-antares_1.1.dpk
# Not map-chasm_1.3.dpk: its ambient sound is CC BY-NC (non-commercial),
# which is not free. unvanquished-download-paks fetches it.
Source3:        %{cdn}/map-forlorn_0.16.dpk
Source4:        %{cdn}/map-parpax_2.8.dpk
Source5:        %{cdn}/map-perseus_1.1.dpk
Source6:        %{cdn}/map-plat23_1.14.dpk
Source7:        %{cdn}/map-spacetracks_1.2.dpk
Source8:        %{cdn}/map-station15_1.2.dpk
Source9:        %{cdn}/map-thunder_1.4.dpk
Source10:       %{cdn}/map-vega_1.5.dpk
Source11:       %{cdn}/map-yocto_1.1.dpk
Source12:       %{cdn}/res-ambient_0.55.dpk
Source13:       %{cdn}/res-buildables_0.56.dpk
Source14:       %{cdn}/res-legacy_0.55.dpk
Source15:       %{cdn}/res-leveleditor_0.54.dpk
Source16:       %{cdn}/res-players_0.56.dpk
Source17:       %{cdn}/res-players_0.56.2.dpk
Source18:       %{cdn}/res-soundtrack_0.54.dpk
Source19:       %{cdn}/res-voices_0.56.dpk
Source20:       %{cdn}/res-weapons_0.56.dpk
Source21:       %{cdn}/res-weapons_0.56.2.dpk
Source22:       %{cdn}/tex-all_2.3.dpk
Source23:       %{cdn}/tex-common_2.5.dpk
Source24:       %{cdn}/tex-ej01_1.3.1.dpk
Source25:       %{cdn}/tex-ex_1.3.1.dpk
Source26:       %{cdn}/tex-exm_1.3.3.dpk
Source27:       %{cdn}/tex-pk01_1.3.1.dpk
Source28:       %{cdn}/tex-pk02_1.3.2.dpk
Source29:       %{cdn}/tex-space_1.3.dpk
Source30:       %{cdn}/tex-tech_1.3.1.dpk
Source31:       %{cdn}/tex-trak5_1.3.2.dpk
Source32:       %{cdn}/tex-vega_1.5.dpk
# The base package of the release. The unvanquished package has its own,
# from git, which the engine prefers; this one is for 0.56.2 servers.
Source33:       %{cdn}/unvanquished_%{version}.dpk

BuildArch:      noarch
BuildRequires:  unzip
Enhances:       unvanquished

%description
The game data of Unvanquished %{version}: textures, models, sounds, music
and the maps, as built by upstream from the UnvanquishedAssets sources.
These are the files unvanquished-download-paks would fetch, installed in
%{_datadir}/unvanquished/pkg where the engine looks for them.

The Chasm map is not included, because one of its sounds may not be used
commercially. unvanquished-download-paks fetches it.

%prep
%setup -q -c -T
# Every package of the release but map-chasm, with upstream's checksums
grep -v ' \*map-chasm_' %{SOURCE0} > md5sums
sed 's/^[0-9a-f]* \*//' md5sums | sort > listed
for source in %{sources}; do
    case "$source" in *.dpk) basename "$source" ;; esac
done | sort > packaged
diff -u listed packaged
(cd %{_sourcedir} && md5sum --check --quiet "$OLDPWD/md5sums")

# The READMEs and credits of the packages
for source in %{sources}; do
    case "$source" in *.dpk) ;; *) continue ;; esac
    pak=$(basename "$source" .dpk)
    mkdir -p about/$pak
    unzip -q -o "$source" 'README.md' 'about/*' -d about/$pak 2>/dev/null || :
done
find about -type d -empty -delete

%install
install -d %{buildroot}%{_datadir}/unvanquished/pkg
for source in %{sources}; do
    case "$source" in *.dpk) ;; *) continue ;; esac
    install -pm 0644 "$source" %{buildroot}%{_datadir}/unvanquished/pkg/
done

%files
%doc about
%dir %{_datadir}/unvanquished
%dir %{_datadir}/unvanquished/pkg
%{_datadir}/unvanquished/pkg/*.dpk

%changelog
* Sat Dec 05 2026 Trung Lê <8@tle.id.au> - 0.56.2-1
- Initial package of the Unvanquished 0.56.2 game data, without the Chasm
  map (one of its sounds is CC BY-NC)
