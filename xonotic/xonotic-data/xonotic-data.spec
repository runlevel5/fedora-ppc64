# Xonotic has had no release since 0.8.6 (2023), so this is one of upstream's
# autobuilds of the master branches, which are named after their date. They
# are removed from the server after some weeks: Source0 then has to be bumped
# to a newer one to build this again.
%global datadate 20261223

Summary: Game data for the Xonotic first person shooter
Name: xonotic-data
Version: 0.8.6^%{datadate}
Release: 1%{?dist}
License: GPL-2.0-or-later
URL: http://www.xonotic.org/
# The whole autobuild, of which only the game data, the server key and the
# documentation are used. Checksums: Xonotic-%%{datadate}.sha512, same place.
Source0: https://beta.xonotic.org/autobuild/Xonotic-%{datadate}.zip
BuildArch: noarch
BuildRequires: unzip

%description
Xonotic is a fast-paced, chaotic, and intense multiplayer first person shooter, 
focused on providing basic, old style deathmatches.

Data (textures, maps, sounds and models) required to play xonotic.

%prep
%setup -q -c -T
unzip -q %{SOURCE0} 'Xonotic/data/*.pk3' Xonotic/key_0.d0pk \
    'Xonotic/GPL-*' Xonotic/COPYING 'Xonotic/Docs/*'
rm Xonotic/Docs/.gitattributes

%build
# Nothing to build

%install
mkdir -p %{buildroot}%{_datadir}/xonotic/data/
install -pm 0644 Xonotic/data/*.pk3 %{buildroot}%{_datadir}/xonotic/data/
install -pm 0644 Xonotic/key_0.d0pk %{buildroot}%{_datadir}/xonotic/

%files
%license Xonotic/GPL-2 Xonotic/GPL-3 Xonotic/COPYING
%doc Xonotic/Docs/*
%{_datadir}/xonotic/

%changelog
* Fri Dec 25 2026 Trung Lê <8@tle.id.au> - 0.8.6^20261223-1
- Update to upstream's autobuild of 2026-12-23, as Source0 in place of a
  tarball made from it
- Add the xoncompat data, new since 0.8.6

* Fri Jul 17 2026 Fedora Release Engineering <releng@fedoraproject.org> - 0.8.6-8
- Rebuilt for https://fedoraproject.org/wiki/Fedora_45_Mass_Rebuild

* Sat Jan 17 2026 Fedora Release Engineering <releng@fedoraproject.org> - 0.8.6-7
- Rebuilt for https://fedoraproject.org/wiki/Fedora_44_Mass_Rebuild

* Fri Jul 25 2025 Fedora Release Engineering <releng@fedoraproject.org> - 0.8.6-6
- Rebuilt for https://fedoraproject.org/wiki/Fedora_43_Mass_Rebuild

* Sun Jan 19 2025 Fedora Release Engineering <releng@fedoraproject.org> - 0.8.6-5
- Rebuilt for https://fedoraproject.org/wiki/Fedora_42_Mass_Rebuild

* Sat Jul 20 2024 Fedora Release Engineering <releng@fedoraproject.org> - 0.8.6-4
- Rebuilt for https://fedoraproject.org/wiki/Fedora_41_Mass_Rebuild

* Sat Jan 27 2024 Fedora Release Engineering <releng@fedoraproject.org> - 0.8.6-3
- Rebuilt for https://fedoraproject.org/wiki/Fedora_40_Mass_Rebuild

* Sat Jul 22 2023 Fedora Release Engineering <releng@fedoraproject.org> - 0.8.6-2
- Rebuilt for https://fedoraproject.org/wiki/Fedora_39_Mass_Rebuild

* Tue Jun 20 2023 Gwyn Ciesla <gwync@protonmail.com> - 0.8.6-1
- 0.8.6

* Wed Mar 01 2023 Gwyn Ciesla <gwync@protonmail.com> - 0.8.5-3
- migrated to SPDX license

* Sat Jan 21 2023 Fedora Release Engineering <releng@fedoraproject.org> - 0.8.5-2
- Rebuilt for https://fedoraproject.org/wiki/Fedora_38_Mass_Rebuild

* Fri Jul 29 2022 Gwyn Ciesla <gwync@protonmail.com> - 0.8.5-1
- 0.8.5

* Sat Jul 23 2022 Fedora Release Engineering <releng@fedoraproject.org> - 0.8.2-13
- Rebuilt for https://fedoraproject.org/wiki/Fedora_37_Mass_Rebuild

* Sat Jan 22 2022 Fedora Release Engineering <releng@fedoraproject.org> - 0.8.2-12
- Rebuilt for https://fedoraproject.org/wiki/Fedora_36_Mass_Rebuild

* Fri Jul 23 2021 Fedora Release Engineering <releng@fedoraproject.org> - 0.8.2-11
- Rebuilt for https://fedoraproject.org/wiki/Fedora_35_Mass_Rebuild

* Thu Jan 28 2021 Fedora Release Engineering <releng@fedoraproject.org> - 0.8.2-10
- Rebuilt for https://fedoraproject.org/wiki/Fedora_34_Mass_Rebuild

* Wed Jul 29 2020 Fedora Release Engineering <releng@fedoraproject.org> - 0.8.2-9
- Rebuilt for https://fedoraproject.org/wiki/Fedora_33_Mass_Rebuild

* Fri Jan 31 2020 Fedora Release Engineering <releng@fedoraproject.org> - 0.8.2-8
- Rebuilt for https://fedoraproject.org/wiki/Fedora_32_Mass_Rebuild

* Sat Jul 27 2019 Fedora Release Engineering <releng@fedoraproject.org> - 0.8.2-7
- Rebuilt for https://fedoraproject.org/wiki/Fedora_31_Mass_Rebuild

* Wed Mar 20 2019 Gwyn Ciesla <gwync@protonmail.com> - 0.8.2-6
- Install font pk3.

* Sun Feb 03 2019 Fedora Release Engineering <releng@fedoraproject.org> - 0.8.2-5
- Rebuilt for https://fedoraproject.org/wiki/Fedora_30_Mass_Rebuild

* Sat Jul 14 2018 Fedora Release Engineering <releng@fedoraproject.org> - 0.8.2-4
- Rebuilt for https://fedoraproject.org/wiki/Fedora_29_Mass_Rebuild

* Fri Feb 09 2018 Fedora Release Engineering <releng@fedoraproject.org> - 0.8.2-3
- Rebuilt for https://fedoraproject.org/wiki/Fedora_28_Mass_Rebuild

* Thu Jul 27 2017 Fedora Release Engineering <releng@fedoraproject.org> - 0.8.2-2
- Rebuilt for https://fedoraproject.org/wiki/Fedora_27_Mass_Rebuild

* Tue Apr 04 2017 Kalev Lember <klember@redhat.com> - 0.8.2-1
- Update to 0.8.2

* Sat Feb 11 2017 Fedora Release Engineering <releng@fedoraproject.org> - 0.8.1-3
- Rebuilt for https://fedoraproject.org/wiki/Fedora_26_Mass_Rebuild

* Fri Feb 05 2016 Fedora Release Engineering <releng@fedoraproject.org> - 0.8.1-2
- Rebuilt for https://fedoraproject.org/wiki/Fedora_24_Mass_Rebuild

* Fri Sep 04 2015 Kalev Lember <klember@redhat.com> - 0.8.1-1
- Update to 0.8.1

* Fri Jun 19 2015 Fedora Release Engineering <rel-eng@lists.fedoraproject.org> - 0.8.0-2
- Rebuilt for https://fedoraproject.org/wiki/Fedora_23_Mass_Rebuild

* Sat Jan 17 2015 Igor Gnatenko <ignatenkobrain@fedoraproject.org> - 0.8.0-1
- 0.8.0 (RHBZ #1183203)

* Sun Jun 08 2014 Fedora Release Engineering <rel-eng@lists.fedoraproject.org> - 0.7.0-5
- Rebuilt for https://fedoraproject.org/wiki/Fedora_21_Mass_Rebuild

* Sun Aug 04 2013 Fedora Release Engineering <rel-eng@lists.fedoraproject.org> - 0.7.0-4
- Rebuilt for https://fedoraproject.org/wiki/Fedora_20_Mass_Rebuild

* Wed Jun 26 2013 Igor Gnatenko <i.gnatenko.brain@gmail.com> - 0.7.0-3
- Fix incorrect url in spec (rhbz #978022)

* Wed Jun 19 2013 Igor Gnatenko <i.gnatenko.brain@gmail.com> - 0.7.0-2
- update spec: in custom build info use version macros instead of specific version

* Thu Jun 13 2013 Jon Ciesla <limburgher@gmail.com> - 0.7.0-1
- 0.7.0, BZ 974029.

* Fri Feb 22 2013 Jon Ciesla <limburgher@gmail.com> - 0.6.0-4
- Fixed Obsoletes.

* Wed Feb 20 2013 Jon Ciesla <limburgher@gmail.com> - 0.6.0-3
- Fixed Provides.

* Fri Feb 08 2013 Jon Ciesla <limburgher@gmail.com> - 0.6.0-2
- Changed define to global.
- De-macroized many commands.

* Mon Mar 12 2012 Jon Ciesla <limburgher@gmail.com> - 0.6.0-1
- New upstream.

* Thu Jan 26 2012 Jon Ciesla <limburgher@gmail.com> - 0.5.0-1
- Initial version, based on nexuiz-data 2.5.2 package.
