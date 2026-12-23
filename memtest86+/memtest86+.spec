# Prevent stripping
%global __spec_install_post /usr/lib/rpm/brp-compress
# Turn off debuginfo package
%global debug_package %{nil}
%global common_description %{expand:
Memtest86+ is a thorough stand-alone memory test for x86, x86-64, loongarch64,
aarch64 and ppc64le architecture computers. BIOS based memory tests are only a
quick check and often miss many of the failures that are detected by
Memtest86+.
}
%global mt_isa x64
%ifarch loongarch64
%global mt_isa la64
%endif
%ifarch aarch64
%global mt_isa aa64
%endif
%ifarch ppc64le
%global mt_isa ppc64le
%endif

Name:          memtest86+
Version:       9.20
Release:       2%{?dist}
Summary:       Stand-alone memory tester for x86-64 computers
License:       GPL-2.0-only
URL:           https://www.memtest.org/
Source0:       https://github.com/memtest86plus/memtest86plus/archive/v%{version}/memtest86-plus-%{version}.tar.gz
Source1:       memtest86+.kernel-install-plugin

# Upstream's fixes since 9.20, which the ppc64le port is made on top of
Patch0:        memtest86+-9.20-upstream-fixes.patch
# ppc64le support for OpenPOWER (OPAL) machines, from the ppc64le-port branch
# of https://github.com/runlevel5/memtest86plus; not upstream yet
Patch1:        memtest86+-9.20-ppc64le.patch

BuildRequires: gcc, make, xorriso, dosfstools, mtools
Requires(pre): systemd-udev >= 252
ExclusiveArch: x86_64 loongarch64 aarch64 ppc64le

%description
%wordwrap -v common_description


%prep
%autosetup -n memtest86plus-%{version} -p1


%build
pushd build/%{_arch}
make
make iso
popd


%install
mkdir -p %{buildroot}%{_libdir}/%{name}
mkdir -p %{buildroot}%{_datarootdir}/%{name}

pushd build/%{_arch}
%ifnarch ppc64le
install -m 0644 mt86plus %{buildroot}%{_libdir}/%{name}/memtest86+%{mt_isa}.efi
%endif
install -m 0644 mt86plus %{buildroot}%{_libdir}/%{name}/memtest86+%{mt_isa}.bin
install -m 0644 memtest.iso %{buildroot}%{_datarootdir}/%{name}/memtest86+%{mt_isa}.iso
install -m 0755 %{SOURCE1} %{buildroot}%{_libdir}/%{name}/memtest86+.kernel-install-plugin
popd


%files
%license LICENSE
%doc README.md
%{_libdir}/%{name}/memtest86+%{mt_isa}.*
%{_libdir}/%{name}/memtest86+.kernel-install-plugin
%{_datarootdir}/%{name}/memtest86+%{mt_isa}.iso


%posttrans
MEMTEST_IMAGE="memtest86+%{mt_isa}.bin"
if [ -d /sys/firmware/efi/ ]; then
MEMTEST_IMAGE="memtest86+%{mt_isa}.efi"
fi
KERNEL_INSTALL_PLUGINS=%{_libdir}/%{name}/memtest86+.kernel-install-plugin \
kernel-install add %{version} %{_libdir}/%{name}/${MEMTEST_IMAGE}
%ifarch ppc64le
# On OPAL machines the boot loader is Petitboot, and an old one reads menu
# entries from grub.cfg only, not the boot loader entries. Write grub.cfg
# again, as grub2's kernel-install plugin does there after adding a kernel.
if [ -d /sys/firmware/opal ]; then
grub2-mkconfig --no-grubenv-update -o /boot/grub2/grub.cfg >/dev/null 2>&1
fi
%endif
exit 0


%preun
if [ $1 -eq 0 ]; then
KERNEL_INSTALL_PLUGINS=%{_libdir}/%{name}/memtest86+.kernel-install-plugin \
kernel-install remove %{version}
%ifarch ppc64le
if [ -d /sys/firmware/opal ]; then
grub2-mkconfig --no-grubenv-update -o /boot/grub2/grub.cfg >/dev/null 2>&1
fi
%endif
fi
exit 0


%changelog
* Wed Dec 23 2026 Trung Le <8@tle.id.au> - 9.20-2
- Update the ppc64le support to commit 7bbe585
- Ask the firmware to reboot only once: leaving with Esc could end in a
  system checkstop on a machine with a BMC
- Read the fault address only from instructions known to access memory
- Close a reset PCI-PCI bridge's prefetchable window

* Tue Dec 22 2026 Trung Le <8@tle.id.au> - 9.20-1
- Add ppc64le support for OpenPOWER (OPAL) machines, from runlevel5/memtest86plus
- Add upstream's fixes since 9.20
- On OPAL machines, write grub.cfg again for Petitboot to show the entry

* Sat Dec 19 2026 Jonathan Steffan <jsteffan@fedoraproject.org> - 9.20-1
- Update to 9.20 (fedora#2600574).

* Sat Dec 05 2026 Jonathan Steffan <jsteffan@fedoraproject.org> - 9.10-1
- Update to 9.10 (fedora#2590410).

* Fri Oct 16 2026 Marcin Juszkiewicz <marcin@juszkiewicz.com.pl> - 9.00-2
- enable AArch64 support

* Fri Oct 16 2026 Jonathan Steffan <jsteffan@fedoraproject.org> - 9.00-1
- Update to 9.00 (fedora#2553773).

* Thu Jul 16 2026 Fedora Release Engineering <releng@fedoraproject.org> - 8.10-3
- Rebuilt for https://fedoraproject.org/wiki/Fedora_45_Mass_Rebuild

* Wed Jul 01 2026 Sun Haiyong <sunhaiyong@zdbr.net> - 8.10-2
- Add loongarch64 support.

* Sun May 17 2026 Jonathan Steffan <jsteffan@fedoraproject.org> - 8.10-1
- Update to 8.10 (fedora#2478199).
