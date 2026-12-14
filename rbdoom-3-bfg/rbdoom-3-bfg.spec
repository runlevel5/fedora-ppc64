# Upstream master: the pull requests below are against it, and v1.6.0 is far
# behind.
%global commit ea29c006e84fedcc0e7c173c383a087ce0a8c0d5
%global shortcommit %(c=%{commit}; echo ${c:0:7})
%global commitdate 20260807

# Submodules at that commit.
%global nvrhi_commit dafbd407f6fb8b91078da72ca1712dbbd6ac2496
%global shadermake_commit 13867771f6142f35690a5e2103c1e1efdd90cb0e

# Upstream's hardcoded Linux base path (DEFAULT_BASEPATH in
# neo/framework/Licensee.h): the engine finds its data there without a wrapper.
%global gamedir %{_datadir}/games/doom3bfg

Name:           rbdoom-3-bfg
Version:        1.6.0^%{commitdate}git%{shortcommit}
Release:        1%{?dist}
Summary:        Robert Beckebans' Doom 3 BFG Edition engine
# RBDOOM-3-BFG: GPL-3.0-or-later, with the additional terms in
#   LICENSE_EXCEPTIONS.md
# Bundled: MIT (nvrhi, ShaderMake, imgui, ImGuizmo, imtui, Mesa's
#   format_r11g11b10f.h), Zlib (irrXML, mikktspace, minizip), GPL-2.0-or-later
#   (TiMidity), LGPL-2.1-or-later (libbinkdec)
License:        GPL-3.0-or-later AND MIT AND Zlib AND GPL-2.0-or-later AND LGPL-2.1-or-later
URL:            https://github.com/RobertBeckebans/RBDOOM-3-BFG
Source0:        %{url}/archive/%{commit}/RBDOOM-3-BFG-%{shortcommit}.tar.gz
Source1:        https://github.com/RobertBeckebans/nvrhi/archive/%{nvrhi_commit}/nvrhi-%{nvrhi_commit}.tar.gz
Source2:        https://github.com/RobertBeckebans/ShaderMake/archive/%{shadermake_commit}/ShaderMake-%{shadermake_commit}.tar.gz
Source3:        README.fedora

# Open upstream pull requests, as of their state on 2026-12-14.
# https://github.com/RobertBeckebans/RBDOOM-3-BFG/pull/1071
Patch0:         rbdoom-3-bfg-pr1071-cmake-stale-build-dir.patch
# https://github.com/RobertBeckebans/RBDOOM-3-BFG/pull/1073
Patch1:         rbdoom-3-bfg-pr1073-ppc64le-clang-intrinsics.patch
# https://github.com/RobertBeckebans/RBDOOM-3-BFG/pull/1077
Patch2:         rbdoom-3-bfg-pr1077-gcc14-stringop-overflow.patch
# https://github.com/RobertBeckebans/RBDOOM-3-BFG/pull/1081
Patch3:         rbdoom-3-bfg-pr1081-vk-present-semaphores.patch
# https://github.com/RobertBeckebans/RBDOOM-3-BFG/pull/1098
Patch4:         rbdoom-3-bfg-pr1098-savepath-fallback.patch
# https://github.com/RobertBeckebans/RBDOOM-3-BFG/pull/1104
Patch5:         rbdoom-3-bfg-pr1104-sdl2-vk-fullscreen.patch
# https://github.com/RobertBeckebans/RBDOOM-3-BFG/pull/1107
Patch6:         rbdoom-3-bfg-pr1107-pch-path-spaces.patch
# https://github.com/RobertBeckebans/RBDOOM-3-BFG/pull/1108
Patch7:         rbdoom-3-bfg-pr1108-rbdmap-link.patch
# https://github.com/RobertBeckebans/RBDOOM-3-BFG/pull/1109
Patch8:         rbdoom-3-bfg-pr1109-bindingcache-layout.patch
# Use Fedora's stb_image, stb_image_write, tinyexr, libvorbis and
# VulkanMemoryAllocator instead of the copies in neo/libs.
Patch100:       rbdoom-3-bfg-system-libs.patch

BuildRequires:  cmake
BuildRequires:  ninja-build
BuildRequires:  gcc-c++
# Compiles the HLSL shaders to SPIR-V at build time.
BuildRequires:  /usr/bin/dxc
# ispc_texcomp, built where there are SSE or NEON intrinsics.
%ifarch x86_64 aarch64
BuildRequires:  ispc
%endif
BuildRequires:  pkgconfig(sdl2)
BuildRequires:  pkgconfig(openal)
BuildRequires:  pkgconfig(vulkan)
BuildRequires:  vulkan-headers
BuildRequires:  pkgconfig(zlib)
BuildRequires:  pkgconfig(vorbisfile)
BuildRequires:  pkgconfig(ncurses)
BuildRequires:  rapidjson-devel
BuildRequires:  tinyexr-devel
# tinyexr's CMake target links miniz, which tinyexr-devel does not require.
BuildRequires:  miniz-devel
BuildRequires:  VulkanMemoryAllocator-devel
BuildRequires:  stb_image-devel
BuildRequires:  stb_image_write-devel

Requires:       %{name}-data = %{version}-%{release}
Requires:       vulkan-loader%{?_isa}

# Statically linked. imgui is 1.81 with ImGuizmo; imtui (used by rbdmap) has
# its own imgui 1.89.9. TiMidity and libbinkdec are modified for the engine.
Provides:       bundled(nvrhi) = 0^git%(c=%{nvrhi_commit}; echo ${c:0:7})
Provides:       bundled(shadermake) = 0^git%(c=%{shadermake_commit}; echo ${c:0:7})
Provides:       bundled(imgui) = 1.81
Provides:       bundled(imguizmo)
Provides:       bundled(imtui)
Provides:       bundled(irrxml)
Provides:       bundled(mikktspace)
Provides:       bundled(minizip) = 1.2.7
Provides:       bundled(timidity) = 0.2i
Provides:       bundled(libbinkdec)

%description
RBDOOM-3-BFG is a modernized Doom 3 BFG Edition engine: Vulkan rendering
through NVRHI, physically based rendering, baked global illumination, soft
shadows, TrenchBroom map editing support and the classic Doom and Doom II.

The game data is not included: copy the base directory of a Doom 3 BFG
Edition installation into ~/.local/share/rbdoom3bfg or into
%{gamedir}; see README.fedora.

%package data
Summary:        Engine data for %{name}
BuildArch:      noarch

%description data
The compiled shaders, materials, definitions, scripts and editor files that
RBDOOM-3-BFG adds to the Doom 3 BFG Edition game data.

%package -n rbdmap
Summary:        Map compiler for %{name}
Requires:       %{name}-data = %{version}-%{release}

%description -n rbdmap
rbdmap compiles Doom 3 BFG maps, such as those made with TrenchBroom, for
RBDOOM-3-BFG.


%prep
%autosetup -n RBDOOM-3-BFG-%{commit} -p1

tar -xzf %{SOURCE1} --strip-components=1 -C neo/extern/nvrhi
tar -xzf %{SOURCE2} --strip-components=1 -C neo/extern/ShaderMake
cp -p %{SOURCE3} .

# Use the system copies; any reference left to these fails the build.
rm -r neo/libs/{oggvorbis,rapidjson,stb,tinyexr,vma}
rm neo/libs/zlib/*.[ch]
# Windows only. (optick.h is always included, its macros are no-ops with
# OPTICK=OFF.)
rm -r neo/libs/{ffmpeg-win64,mingw-hacks,openal-soft}


%build
# The engine and rbdmap link idlib statically: there is no stable library to
# ship in %%{_libdir}. The precompiled headers are built without the build
# flags, so GCC rejects them anyway.
%cmake -S neo -G Ninja \
    -DCMAKE_BUILD_TYPE=Release \
    -DBUILD_SHARED_LIBS=OFF \
    -DUSE_PRECOMPILED_HEADERS=OFF \
    -DRETAIL=ON \
    -DREPRODUCIBLE_BUILD=ON \
    -DUSE_SYSTEM_ZLIB=ON \
    -DUSE_SYSTEM_RAPIDJSON=ON \
    -DUSE_VMA=ON \
    -DBINKDEC=ON \
    -DFFMPEG=OFF \
    -DOPTICK=OFF
%cmake_build


%install
install -Dpm 0755 %{_vpath_builddir}/RBDoom3BFG %{buildroot}%{_bindir}/RBDoom3BFG
install -Dpm 0755 %{_vpath_builddir}/tools/compilers/rbdmap %{buildroot}%{_bindir}/rbdmap

# The engine's additions to the game's base directory, with the shaders built
# into base/renderprogs2.
install -d %{buildroot}%{gamedir}
cp -a base %{buildroot}%{gamedir}/
find %{buildroot}%{gamedir}/base \( -name '*.bat' -o -name '*.xcf' \) -delete


%files
%license LICENSE.md LICENSE_EXCEPTIONS.md
%doc README.md RELEASE-NOTES.md README.fedora
%{_bindir}/RBDoom3BFG

%files data
%license LICENSE.md LICENSE_EXCEPTIONS.md
%dir %{_datadir}/games
%{gamedir}/

%files -n rbdmap
%{_bindir}/rbdmap


%changelog
* Mon Dec 14 2026 Trung Lê <trung.le@ruby-journal.com> - 1.6.0^20260807gitea29c00-1
- Initial package, from upstream master with pull requests 1071, 1073,
  1077, 1081, 1098, 1104, 1107, 1108 and 1109.
- Use Fedora's stb_image, stb_image_write, tinyexr, libvorbis,
  VulkanMemoryAllocator, rapidjson, zlib, OpenAL and SDL2.
