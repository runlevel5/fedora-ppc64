Name:           raptor
Version:        0.8.2
Release:        1%{?dist}
Summary:        Source port of Raptor: Call of the Shadows

# Raptor:                                      GPL-2.0-or-later
# include/textscreen, src/i_oplmusic.cpp and
#   src/m_misc.cpp (from Chocolate Doom):      GPL-2.0-or-later
# src/opl3.cpp (Nuked OPL3):                   LGPL-2.1-or-later
# include/TinySoundFont:                       MIT
License:        GPL-2.0-or-later AND LGPL-2.1-or-later AND MIT
URL:            https://github.com/skynettx/raptor
Source0:        %{url}/archive/v%{version}/%{name}-%{version}.tar.gz
# Launcher, running the game in the user's game directory with the GLB
# files of a copy of the game shared in %%{_datadir}/%%{name}
Source1:        %{name}.sh
Source2:        %{name}.desktop

BuildRequires:  cmake
BuildRequires:  desktop-file-utils
BuildRequires:  gcc-c++
BuildRequires:  ninja-build
BuildRequires:  pkgconfig(alsa)
BuildRequires:  pkgconfig(sdl2)

Requires:       hicolor-icon-theme

Provides:       bundled(libtextscreen)
Provides:       bundled(nuked-opl3)
Provides:       bundled(tinysoundfont) = 0.9

BuildSystem:    cmake
BuildOption:    -GNinja
BuildOption:    -DCMAKE_BUILD_TYPE=Release

%description
Raptor is a source port of Raptor: Call of the Shadows, the 1994 vertical
scrolling shoot 'em up by Cygnus Studios, reconstructed from the original
game. It runs with SDL 2, with OPL3 emulation, TinySoundFont or ALSA MIDI
for the music, game controller support and the game's setup built in.

This package contains no game data. Copy the GLB files of the shareware or
full version of the game, 1.2 or later (FILE0000.GLB to FILE0001.GLB or
FILE0004.GLB), to %{_datadir}/%{name}, shared by all users, or to
~/.local/share/Raptor, where the game keeps its configuration and saved
games.

%prep -a
# The SDL 2 development files for Windows are not used
rm -r include/SDL2-devel-*
# Fedora's optimisation flags instead of -O3
sed -i '/-O3/d' CMakeLists.txt
cp -p include/TinySoundFont/LICENSE LICENSE.TinySoundFont
sed -i 's/\r$//' README.md SETUP*.INI

%install -a
# The game looks for its GLB files in its working directory, run from a
# launcher in the user's game directory
install -Dpm 0755 -t %{buildroot}%{_libexecdir}/%{name} \
    %{__cmake_builddir}/bin/%{name}
install -d %{buildroot}%{_bindir}
sed -e "s|@LIBEXECDIR@|%{_libexecdir}/%{name}|g" \
    -e "s|@DATADIR@|%{_datadir}/%{name}|g" \
    %{SOURCE1} > %{buildroot}%{_bindir}/%{name}
chmod 0755 %{buildroot}%{_bindir}/%{name}
install -d %{buildroot}%{_datadir}/%{name}
desktop-file-install --dir %{buildroot}%{_datadir}/applications %{SOURCE2}
install -Dpm 0644 rsrc/%{name}.png \
    %{buildroot}%{_datadir}/icons/hicolor/256x256/apps/%{name}.png

%files
%license LICENSE LICENSE.TinySoundFont
%doc README.md SETUP(ADLIB).INI SETUP(MIDI).INI
%{_bindir}/%{name}
%{_libexecdir}/%{name}
%dir %{_datadir}/%{name}
%{_datadir}/applications/%{name}.desktop
%{_datadir}/icons/hicolor/256x256/apps/%{name}.png

%changelog
* Wed Dec 02 2026 Trung Lê <8@tle.id.au> - 0.8.2-1
- Initial package of Raptor 0.8.2, built with the system SDL 2
