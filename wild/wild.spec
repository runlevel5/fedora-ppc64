%bcond check 1

# Wild's ppc64le support is recent: the fixes made since 0.11.0 are needed for
# it to link ordinary programs there, so this is a snapshot of the main branch.
%global commit      7357c348299dbf59a3d4f7a6a2cbb0d04e2ae7fc
%global shortcommit %{sub %{commit} 1 7}
%global commitdate  20261222

Name:           wild
Version:        0.11.0^%{commitdate}git%{shortcommit}
Release:        1%{?dist}
Summary:        A very fast linker for Linux

# wild:            MIT OR Apache-2.0
# vendored crates: see the license summary printed in %%build
# bundled zstd:    BSD-3-Clause OR GPL-2.0-only
SourceLicense:  MIT OR Apache-2.0
License:        %{shrink:
    (MIT OR Apache-2.0) AND
    ((MIT OR Apache-2.0) AND Unicode-3.0) AND
    (0BSD OR MIT OR Apache-2.0) AND
    Apache-2.0 AND
    (Apache-2.0 OR BSL-1.0) AND
    (Apache-2.0 WITH LLVM-exception OR Apache-2.0 OR MIT) AND
    (BSD-2-Clause OR Apache-2.0 OR MIT) AND
    BSD-3-Clause AND
    (BSD-3-Clause AND BSD-2-Clause) AND
    (BSD-3-Clause OR GPL-2.0-only) AND
    (CC0-1.0 OR Apache-2.0 OR Apache-2.0 WITH LLVM-exception) AND
    (CC0-1.0 OR MIT-0 OR Apache-2.0) AND
    ISC AND
    MIT AND
    (MIT OR Apache-2.0 OR LGPL-2.1-or-later) AND
    (MIT OR Zlib OR Apache-2.0) AND
    MPL-2.0 AND
    (Unlicense OR MIT) AND
    Zlib
}
URL:            https://github.com/wild-linker/wild
Source0:        %{url}/archive/%{commit}/%{name}-%{commit}.tar.gz
# The crates pinned by upstream's Cargo.lock; sources.sh creates it when the
# SRPM is built.
Source1:        %{name}-%{shortcommit}-vendor.tar.xz

BuildRequires:  cargo >= 1.99.0
BuildRequires:  cargo-rpm-macros >= 26
BuildRequires:  gcc
%if %{with check}
BuildRequires:  glibc-static
%endif

# The zstd crate builds its own copy of the library
Provides:       bundled(zstd) = 1.6.0

%description
Wild is a linker with the goal of being very fast for iterative development.
It links ELF executables and shared objects for x86-64, AArch64, RISC-V,
LoongArch64 and ppc64le, and can be used in place of GNU ld, for example with
the -fuse-ld=wild option of GCC and Clang.

%prep
%autosetup -n %{name}-%{commit} -p1 -a1
# For rustup: the build uses the distribution's toolchain
rm rust-toolchain.toml
%cargo_prep -v vendor

%build
# Only the linker: the workspace also holds tools for developing it
%cargo_build -- -p wild-linker
%cargo_license_summary
%{cargo_license} > LICENSE.dependencies
%cargo_vendor_manifest

%install
install -Dpm 0755 target/rpm/wild %{buildroot}%{_bindir}/wild
# For -fuse-ld=wild
ln -s wild %{buildroot}%{_bindir}/ld.wild

%if %{with check}
%check
# The unit tests, without those that check the style of the source tree. The
# integration tests compare Wild's output with that of other linkers and need
# them, several compilers and their runtimes.
%cargo_test -- --lib -p libwild -p linker-utils -- --skip tidy_tests
# Link programs with the linker that was built and run them
mkdir smoke
ln -s %{buildroot}%{_bindir}/wild smoke/ld
cat > smoke/hello.c << 'EOF2'
#include <stdio.h>
#include <string.h>
int main(int argc, char **argv) {
  char buf[16];
  snprintf(buf, sizeof(buf), "%d", argc + 41);
  puts(buf);
  return strcmp(buf, "42") != 0;
}
EOF2
for flags in "-pie -fPIE" "-no-pie -fno-pie" "-static -fno-pie"; do
  gcc -B smoke $flags smoke/hello.c -o smoke/hello
  readelf -p .comment smoke/hello | grep -q Wild
  smoke/hello
done
%endif

%files
%license LICENSE-APACHE LICENSE-MIT LICENSE.dependencies cargo-vendor.txt
%doc README.md USAGE.md CHANGELOG.md
%{_bindir}/wild
%{_bindir}/ld.wild

%changelog
* Wed Dec 23 2026 Trung Le <8@tle.id.au> - 0.11.0^20261222git7357c34-1
- Initial package
