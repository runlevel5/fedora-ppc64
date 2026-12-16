Name:           wake-on-monitor-return
Version:        1.0
Release:        1%{?dist}
Summary:        Wake a blanked GNOME session when a KVM monitor switches back

License:        MIT
URL:            https://github.com/runlevel5/fedora-ppc64
# No upstream: the sources are the files next to this spec.
Source0:        %{name}
Source1:        %{name}.service
Source2:        README.md
Source3:        LICENSE

BuildArch:      noarch
BuildRequires:  systemd-rpm-macros
# to listen for display hotplug events
Requires:       /usr/bin/udevadm
# to talk to the session's screen saver
Requires:       /usr/bin/gdbus
Requires:       gnome-shell

%description
A monitor with a built-in KVM switch hands its USB hub, and so the keyboard
and mouse, to the computer it is showing. Once GNOME has blanked the screen
there is no signal, so after the monitor has shown another computer it does
not come back to this one, and no key press can reach it to end the blanking.

This is a systemd user service that listens for the display hotplug event the
monitor sends when it turns back to an input, and ends the blanking. Enable
it for your session with:

    systemctl --user enable --now wake-on-monitor-return.service

%prep
cp -p %{SOURCE2} %{SOURCE3} .

%build
# nothing to build

%install
install -Dpm0755 %{SOURCE0} %{buildroot}%{_libexecdir}/%{name}
install -Dpm0644 %{SOURCE1} %{buildroot}%{_userunitdir}/%{name}.service

%post
%systemd_user_post %{name}.service

%preun
%systemd_user_preun %{name}.service

%postun
%systemd_user_postun_with_restart %{name}.service

%files
%license LICENSE
%doc README.md
%{_libexecdir}/%{name}
%{_userunitdir}/%{name}.service

%changelog
* Thu Dec 17 2026 Trung Lê <8@tle.id.au> - 1.0-1
- Initial package
