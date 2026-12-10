%global commit 57e76ffc7894519b54bf3202a1a7d817a084e553
%global shortcommit %(c=%{commit}; echo ${c:0:7})
%global commitdate 20261201
# Version of the base package built from the git tree: after the release's
# (0.56.2), so that the engine loads it, and before the next one
%global basepak_version 0.56.2.%{commitdate}

# Submodules of the game and of the Dæmon engine at that commit
%global daemon_commit b2d42bca1b9e15395e49d35dbc19e9d6a37806f3
%global crunch_commit 4449e30c4b4273f0d25fbb7438c9d81b82d399c7
%global freetype_commit 42608f77f20749dd6ddc9e0536788eaad70ea4b5
%global glm_commit cc98465e3508535ba8c7f6208df934c156a018dc
%global lua_commit 1ab3208a1fceb12fca8f24ba57d6e13c5bff15e3
%global recast_commit 32e5f94b111d40c2a1063cabeff9873c0d95c7ba
%global rmlui_commit 20732e4765a725d9557f7dbbae6f84899955e18b

# The NaCl sandbox: Dæmon's Native Client fork, and the sources of the SDK
# its build_sdk.sh would otherwise download
%global nacl_commit 035801034a51793d43290721b1c1d60b3c96cb3e
%global llvm_version 23.1.5
%global saigo_commit 9c7f0369cfdd591e580c5ccfc1f00fedee58029f
%global nacl_newlib_commit 74e90df35c103a89cda36a2029cad7994190c212
%global newlib_version 4.5.0
%global newlib_snapshot 20241231
%global breakpad_version 2024.02.16

# Names of the sandbox architecture: Dæmon's, Native Client's, and those of
# the SDK's build script and install directory
%ifarch ppc64le
%global nacl_arch ppc64el
%global nacl_platform ppc64le
%global nacl_sdk ppc64le
%endif
%ifarch aarch64
%global nacl_arch arm64
%global nacl_platform arm64
%global nacl_sdk arm64
%endif
%ifarch x86_64
%global nacl_arch amd64
%global nacl_platform x86-64
%global nacl_sdk x86_64
%endif
%ifarch x86_64
%global nacl_sdk_dir linux_x86
%else
%global nacl_sdk_dir linux_%{nacl_platform}
%endif
%global binutils_commit 1d8592cc9f02cc9aeaef992c296376a8fd4c8761

Name:           unvanquished
Version:        0.56.2^%{commitdate}git%{shortcommit}
Release:        1%{?dist}
Summary:        Team-based first-person shooter and strategy game, aliens vs. humans

# Unvanquished code:                              GPL-3.0-or-later
# Unvanquished base package (pkg/):                CC-BY-SA-2.5
# DejaVu font in it:                               Bitstream-Vera AND LicenseRef-Fedora-Public-Domain
# Unifont in it:                                   GPL-2.0-or-later WITH Font-exception-2.0
# Dæmon engine:                                    BSD-3-Clause
# Dæmon engine, code from ET-XreaL:                GPL-3.0-or-later
# daemon/libs/minizip:                             Zlib
# daemon/libs/crunch:                              Zlib
# daemon/libs/freetype (in the game modules):      FTL OR GPL-2.0-or-later
# libs/lua, libs/RmlUi, libs/glm:                  MIT
# libs/recastnavigation:                           Zlib
# Native Client (loader, IRT, SDK runtime):        BSD-3-Clause
# newlib (C library in the game modules):          BSD-2-Clause AND BSD-3-Clause AND ISC AND MIT
# compiler-rt, libunwind, libc++ (game modules):   Apache-2.0 WITH LLVM-exception
License:        GPL-3.0-or-later AND CC-BY-SA-2.5 AND Bitstream-Vera AND LicenseRef-Fedora-Public-Domain AND GPL-2.0-or-later WITH Font-exception-2.0 AND BSD-3-Clause AND Zlib AND (FTL OR GPL-2.0-or-later) AND MIT AND BSD-2-Clause AND ISC AND Apache-2.0 WITH LLVM-exception
URL:            https://unvanquished.net/
Source0:        https://github.com/Unvanquished/Unvanquished/archive/%{commit}/Unvanquished-%{shortcommit}.tar.gz
Source1:        https://github.com/DaemonEngine/Daemon/archive/%{daemon_commit}/Daemon-%{daemon_commit}.tar.gz
Source2:        https://github.com/DaemonEngine/crunch/archive/%{crunch_commit}/crunch-%{crunch_commit}.tar.gz
Source3:        https://github.com/DaemonEngine/freetype/archive/%{freetype_commit}/freetype-%{freetype_commit}.tar.gz
Source4:        https://github.com/Unvanquished/glm/archive/%{glm_commit}/glm-%{glm_commit}.tar.gz
Source5:        https://github.com/Unvanquished/lua/archive/%{lua_commit}/lua-%{lua_commit}.tar.gz
Source6:        https://github.com/Unvanquished/recastnavigation/archive/%{recast_commit}/recastnavigation-%{recast_commit}.tar.gz
Source7:        https://github.com/Unvanquished/RmlUi/archive/%{rmlui_commit}/RmlUi-%{rmlui_commit}.tar.gz

Source10:       https://github.com/DaemonEngine/native_client/archive/%{nacl_commit}/native_client-%{nacl_commit}.tar.gz
Source11:       https://github.com/llvm/llvm-project/releases/download/llvmorg-%{llvm_version}/llvm-project-%{llvm_version}.src.tar.xz
# The Saigo LLVM fork, for libc++ and libc++abi
%global saigo_url https://chromium.googlesource.com/native_client/nacl-llvm-project-v10/+archive/%{saigo_commit}
Source12:       %{saigo_url}/libcxx.tar.gz#/saigo-libcxx-%{saigo_commit}.tar.gz
Source13:       %{saigo_url}/libcxxabi.tar.gz#/saigo-libcxxabi-%{saigo_commit}.tar.gz
Source14:       %{saigo_url}/libunwind.tar.gz#/saigo-libunwind-%{saigo_commit}.tar.gz
Source15:       %{saigo_url}/cmake.tar.gz#/saigo-cmake-%{saigo_commit}.tar.gz
Source16:       %{saigo_url}/runtimes.tar.gz#/saigo-runtimes-%{saigo_commit}.tar.gz
Source17:       %{saigo_url}/llvm/cmake.tar.gz#/saigo-llvm-cmake-%{saigo_commit}.tar.gz
Source18:       %{saigo_url}/llvm/utils/llvm-lit.tar.gz#/saigo-llvm-lit-%{saigo_commit}.tar.gz
Source19:       %{saigo_url}/libc.tar.gz#/saigo-libc-%{saigo_commit}.tar.gz
Source20:       https://chromium.googlesource.com/native_client/nacl-newlib/+archive/%{nacl_newlib_commit}.tar.gz#/nacl-newlib-%{nacl_newlib_commit}.tar.gz
# A current newlib, for the long double math functions of the arm64 SDK
Source21:       https://sourceware.org/pub/newlib/newlib-%{newlib_version}.%{newlib_snapshot}.tar.gz
# For the minidump format, so that the game modules can write crash dumps
Source22:       https://github.com/google/breakpad/archive/refs/tags/v%{breakpad_version}.tar.gz#/breakpad-%{breakpad_version}.tar.gz
# The x86-64 SDK: the Saigo compiler (Clang with the NaCl targets) and the
# NaCl binutils, for the linker
Source23:       %{saigo_url}/llvm.tar.gz#/saigo-llvm-%{saigo_commit}.tar.gz
Source24:       %{saigo_url}/clang.tar.gz#/saigo-clang-%{saigo_commit}.tar.gz
Source25:       %{saigo_url}/third-party.tar.gz#/saigo-third-party-%{saigo_commit}.tar.gz
Source26:       https://chromium.googlesource.com/native_client/nacl-binutils/+archive/%{binutils_commit}.tar.gz#/nacl-binutils-%{binutils_commit}.tar.gz

# Native sandboxes for arm64 and ppc64el: the engine runs game modules built
# for the host architecture in its own NaCl sandbox, with the SDK below
Patch0:         unvanquished-daemon-native-nacl.patch
# The launcher runs this script first; on an account without a profile it
# recursed until bash crashed, so the game could not start
Patch1:         unvanquished-migrate-profile-recursion.patch

# The native NaCl sandboxes for ppc64le and arm64: the loader (sel_ldr), its
# validator, the IRT and the SDK (compiler wrapper, linker script and
# build_sdk.sh for the target libraries). The two change the same files, so
# only the one for the architecture being built applies.
Patch10:        native_client-ppc64le-sandbox.patch
Patch11:        native_client-arm64-sandbox.patch
# Let build_sdk.sh use nacl-newlib unpacked from an archive instead of a git
# clone, since the build has no network
Patch12:        native_client-ppc64le-sdk-offline.patch
Patch13:        native_client-arm64-sdk-offline.patch
# x86-64 has Native Client's own sandbox; this adds a build_sdk.sh that
# builds its SDK from source, instead of the prebuilt one Google published,
# lets the minidump test be built when Breakpad's tools are missing, and
# gives libunwind an empty .eh_frame_hdr index, which nexes do not have
Patch14:        native_client-x86_64-sdk.patch

ExclusiveArch:  aarch64 ppc64le x86_64

# Native Client builds its loader with Clang, linking libstdc++ statically
BuildRequires:  clang
BuildRequires:  libstdc++-static
BuildRequires:  cmake
BuildRequires:  desktop-file-utils
BuildRequires:  gcc
BuildRequires:  gcc-c++
BuildRequires:  make
BuildRequires:  ninja-build
BuildRequires:  patch
BuildRequires:  python3
BuildRequires:  python3-jinja2
BuildRequires:  python3-pyyaml
BuildRequires:  python3-scons
BuildRequires:  zip
BuildRequires:  cmake(SDL3)
BuildRequires:  pkgconfig(freetype2)
BuildRequires:  pkgconfig(gl)
BuildRequires:  pkgconfig(glew)
BuildRequires:  pkgconfig(gmp)
BuildRequires:  pkgconfig(libcurl)
BuildRequires:  pkgconfig(libjpeg)
BuildRequires:  pkgconfig(libpng)
BuildRequires:  pkgconfig(libwebp)
BuildRequires:  pkgconfig(ncursesw)
BuildRequires:  pkgconfig(nettle)
BuildRequires:  pkgconfig(ogg)
BuildRequires:  pkgconfig(openal)
BuildRequires:  pkgconfig(opus)
BuildRequires:  pkgconfig(opusfile)
BuildRequires:  pkgconfig(vorbis)
BuildRequires:  pkgconfig(vorbisfile)
BuildRequires:  pkgconfig(zlib)
%ifarch ppc64le
# The SDK wraps the system GCC and binutils
BuildRequires:  binutils
%endif
%ifarch aarch64
# The SDK wraps the system Clang, whose aarch64_lfi target does the
# sandboxing, and uses the LLVM binutils
BuildRequires:  clang >= 22
BuildRequires:  lld
BuildRequires:  llvm
%endif
%ifarch x86_64
# For the NaCl binutils
BuildRequires:  bison
BuildRequires:  flex
%endif

Requires:       hicolor-icon-theme
# The textures, models, sounds and maps
Recommends:     unvanquished-data
# For unvanquished-download-paks
Requires:       curl

# Linked into the game modules, which run in the sandbox
Provides:       bundled(freetype)
Provides:       bundled(glm)
Provides:       bundled(lua)
Provides:       bundled(recastnavigation)
Provides:       bundled(rmlui)
Provides:       bundled(newlib)
Provides:       bundled(libc++)
Provides:       bundled(libunwind)
# In the engine
Provides:       bundled(crunch)
Provides:       bundled(minizip)

%description
Unvanquished is a team-based first-person shooter with real-time strategy
elements: aliens and humans fight to destroy each other's base, building it
and evolving or buying weapons as they go.

This package is built from git and contains the Dæmon engine (unvanquished,
unvanquished-server and unvanquished-tty), the game logic and the base
package (menus, configuration, translations). The game logic runs in a
Native Client sandbox for this architecture (amd64, ppc64el or arm64), built
from source with its SDK.

The rest of the game data (textures, models, sounds, maps), about 500 MB,
is in the unvanquished-data package. unvanquished-download-paks fetches the
same files into ~/.local/share/unvanquished/pkg instead.

%prep
%setup -q -n Unvanquished-%{commit}

unpack() {
    mkdir -p "$2"
    tar -xf "$1" --strip-components=1 -C "$2"
}
unpack %{SOURCE1} daemon
unpack %{SOURCE2} daemon/libs/crunch
unpack %{SOURCE3} daemon/libs/freetype
unpack %{SOURCE4} libs/glm
unpack %{SOURCE5} libs/lua
unpack %{SOURCE6} libs/recastnavigation
unpack %{SOURCE7} libs/RmlUi
%patch -P0 -p1 -d daemon
%patch -P1 -p1
# The engine's license files, apart from the game's of the same name
cp -p daemon/COPYING.txt COPYING-daemon.txt
cp -p daemon/LICENSE.txt LICENSE-daemon.txt

unpack %{SOURCE10} native_client
%ifarch ppc64le
%patch -P10 -p1 -d native_client
%patch -P12 -p1 -d native_client
%endif
%ifarch aarch64
%patch -P11 -p1 -d native_client
%patch -P13 -p1 -d native_client
%endif
%ifarch x86_64
%patch -P14 -p1 -d native_client
%endif

# The sources of the SDK, where build_sdk.sh looks for them before
# downloading anything
work=nacl-sdk-work
mkdir -p $work
tar -xf %{SOURCE11} -C $work llvm-project-%{llvm_version}.src/{cmake,runtimes,compiler-rt,libcxx,libcxxabi,libunwind,libc,llvm/cmake,llvm/utils/llvm-lit}
# The arm64 SDK names another LLVM 23 release; only the runtime library
# sources are taken from it, which build with any
llvm_wanted=$(sed -n 's/^LLVM_VERSION=//p' native_client/tools/%{nacl_sdk}_sdk/build_sdk.sh)
if [ "$llvm_wanted" != %{llvm_version} ]; then
    ln -s llvm-project-%{llvm_version}.src $work/llvm-project-$llvm_wanted.src
fi
saigo() {
    mkdir -p $work/saigo-llvm/$2
    tar -xzf "$1" -C $work/saigo-llvm/$2
}
saigo %{SOURCE12} libcxx
saigo %{SOURCE13} libcxxabi
saigo %{SOURCE14} libunwind
saigo %{SOURCE15} cmake
saigo %{SOURCE16} runtimes
saigo %{SOURCE17} llvm/cmake
saigo %{SOURCE18} llvm/utils/llvm-lit
saigo %{SOURCE19} libc
mkdir -p $work/nacl-newlib
tar -xzf %{SOURCE20} -C $work/nacl-newlib
%ifarch aarch64
unpack %{SOURCE21} $work/newlib-%{newlib_version}
%endif
%ifarch x86_64
saigo %{SOURCE23} llvm
saigo %{SOURCE24} clang
saigo %{SOURCE25} third-party
mkdir -p $work/nacl-binutils
tar -xzf %{SOURCE26} -C $work/nacl-binutils
%endif
unpack %{SOURCE22} $work/breakpad-%{breakpad_version}

%build
# The SDK, the loader, the IRT and the game modules are not built with the
# flags for Fedora's binaries: LTO and the hardening specs do not work in
# the sandbox. The game modules get the engine's build type (Release).
# build_sdk.sh sets CC and CXX to the SDK's compilers, which configure
# scripts must not take for the build machine's.
nacl_env="env -u CFLAGS -u CXXFLAGS -u LDFLAGS -u FFLAGS -u FCFLAGS -u VALAFLAGS -u RUSTFLAGS -u LT_SYS_LIBRARY_PATH -u CC -u CXX"

# The SDK goes in native_client/toolchain, where SCons looks for it
JOBS=%{_smp_build_ncpus} $nacl_env \
    native_client/tools/%{nacl_sdk}_sdk/build_sdk.sh nacl-sdk-work || {
    tail -n 50 nacl-sdk-work/build-*.log
    exit 1
}
(
    cd native_client
    $nacl_env scons --mode=opt-host,nacl saigo=1 platform=%{nacl_platform} \
        werror=0 sysinfo=0 -j%{_smp_build_ncpus} sel_ldr irt_core
)

# CMake checks for the SDK when configuring
# The engine's libraries are internal, linked statically (%%cmake makes
# them shared by default)
%cmake \
    -DCMAKE_BUILD_TYPE=Release \
    -DBUILD_SHARED_LIBS=OFF \
    -DUSE_EXTERNAL_DEPS=OFF \
    -DPREFER_EXTERNAL_LIBS=ON \
    -DBUILD_CLIENT=ON \
    -DBUILD_SERVER=ON \
    -DBUILD_TTY_CLIENT=ON \
    -DUSE_CURSES_NCURSES=ON \
    -DUSE_BREAKPAD=OFF \
    -DUSE_WERROR=OFF \
    -DBUILD_GAME_NATIVE_DLL=OFF \
    -DBUILD_GAME_NATIVE_EXE=OFF \
    -DBUILD_GAME_NACL=ON \
    -DBUILD_GAME_NACL_TARGETS=native \
    -DUSE_NACL_SAIGO=ON \
    -DSAIGOSDK_DIR=$PWD/native_client/toolchain/%{nacl_sdk_dir}/saigo_newlib_raw
# The game modules are configured while building, so the build itself runs
# without the flags. Not %%cmake_build, which sets them again.
$nacl_env %{__cmake} --build %{__cmake_builddir} %{?_smp_mflags} --verbose

# The base package (menus, configuration, translations), packed as Urcheon
# does: without its own files, the editor sources and what it is told to
# ignore. Servers need a packed one: clients only take packages with a
# checksum from them, and a directory has none.
(
    cd pkg/unvanquished_src.dpkdir
    find . -type f ! -path './.*' ! -name '*.xcf' ! -name '*.vorbiscomment' \
        -printf '%%P\n' | sort > ../files
    sed -n 's/^ignore //p' .urcheon/action/build.txt | sort > ../ignored
    ignored_names=$(sed 's/\./\\./g' .urcheon/ignore.txt | paste -sd '|')
    comm -23 ../files ../ignored | grep -Ev "(^|/)($ignored_names)\$" |
        zip -q -X -D ../unvanquished_%{basepak_version}.dpk -@
)
%ifarch x86_64
# The engine loads amd64 game modules from the base package, as in the
# releases, which is also where clients of a server get them from
for module in cgame sgame; do
    cp -p %{__cmake_builddir}/$module-%{nacl_arch}-stripped.nexe $module-%{nacl_arch}.nexe
    zip -q -X pkg/unvanquished_%{basepak_version}.dpk $module-%{nacl_arch}.nexe
done
%endif

%install
libdir=%{buildroot}%{_libdir}/%{name}
install -d $libdir
install -pm 0755 %{__cmake_builddir}/daemon \
    %{__cmake_builddir}/daemonded \
    %{__cmake_builddir}/daemon-tty \
    $libdir/
install -pm 0755 native_client/scons-out/opt-linux-%{nacl_platform}/staging/sel_ldr \
    $libdir/nacl_loader-%{nacl_arch}
# The nexe are read by the loader, not executed by the system. They are
# not made executable, which keeps the stripping and debuginfo extraction
# of Fedora's binaries away from them: they are already stripped.
install -pm 0644 native_client/scons-out/nacl_irt-%{nacl_platform}/staging/irt_core.nexe \
    $libdir/irt_core-%{nacl_arch}.nexe
%ifnarch x86_64
# The paks have no game modules for these architectures, so the engine
# takes them from here
for module in cgame sgame; do
    install -pm 0644 %{__cmake_builddir}/$module-%{nacl_arch}-stripped.nexe \
        $libdir/$module-%{nacl_arch}.nexe
done
%endif

# The launcher, which passes the paths below to the engine. It is run as
# unvanquished, unvanquished-server or unvanquished-tty.
install -pm 0755 dist/scripts/unvanquished dist/scripts/unvanquished-migrate-profile $libdir/
install -d %{buildroot}%{_sysconfdir}/%{name}
cat > %{buildroot}%{_sysconfdir}/%{name}/paths.conf << EOF
system_libpath='%{_libdir}/%{name}'
system_pakpath='%{_datadir}/%{name}/pkg'
system_homepath='%{_sharedstatedir}/%{name}-server'
EOF
install -d %{buildroot}%{_bindir}
for program in unvanquished unvanquished-server unvanquished-tty; do
    ln -s ../%{_lib}/%{name}/unvanquished %{buildroot}%{_bindir}/$program
done
install -pm 0755 download-paks %{buildroot}%{_bindir}/unvanquished-download-paks

# The base package of this commit, which the engine loads rather than
# the release's unvanquished_0.56.2.dpk (in unvanquished-data, or fetched by
# download-paks)
install -Dpm 0644 pkg/unvanquished_%{basepak_version}.dpk \
    %{buildroot}%{_datadir}/%{name}/pkg/unvanquished_%{basepak_version}.dpk

desktop-file-install --dir %{buildroot}%{_datadir}/applications \
    debian/net.unvanquished.Unvanquished.desktop \
    debian/net.unvanquished.UnvanquishedProtocolHandler.desktop
for size in 32 64 128 256 512; do
    install -Dpm 0644 dist/icons/${size}x${size}/unvanquished.png \
        %{buildroot}%{_datadir}/icons/hicolor/${size}x${size}/apps/unvanquished.png
done

%files
%license COPYING.txt GPL.txt COPYING-daemon.txt LICENSE-daemon.txt
%license native_client/LICENSE
%doc README.md
%{_bindir}/unvanquished
%{_bindir}/unvanquished-download-paks
%{_bindir}/unvanquished-server
%{_bindir}/unvanquished-tty
%dir %{_sysconfdir}/%{name}
%config(noreplace) %{_sysconfdir}/%{name}/paths.conf
%{_libdir}/%{name}/
%{_datadir}/%{name}/
%{_datadir}/applications/net.unvanquished.Unvanquished.desktop
%{_datadir}/applications/net.unvanquished.UnvanquishedProtocolHandler.desktop
%{_datadir}/icons/hicolor/*/apps/unvanquished.png

%changelog
* Sat Dec 05 2026 Trung Lê <8@tle.id.au> - 0.56.2^20261201git57e76ff-1
- Initial package of Unvanquished from git (57e76ff), with the Dæmon engine
  (b2d42bc) built against the system libraries
- Run the game logic in the native NaCl sandbox of ppc64le or aarch64,
  built from Dæmon's Native Client fork with the native sandbox changes,
  with game modules built by the SDK of that sandbox
- On x86_64, use Native Client's own sandbox, with the Saigo SDK built from
  source
