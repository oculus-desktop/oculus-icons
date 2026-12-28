
%global debug_package %{nil}
Name:           oculus-icons
Version:        27.0
Release:        %autorelease -b 10
Summary:        Icon and cursor theme of Oculus Desktop
License:        GPL-3.0-or-later
URL:            https://github.com/oculus-desktop/oculus-icons
# This spec lives in the source repository; the archive is "git archive" of the released commit
Source0:        %{name}-%{version}.tar.gz

BuildRequires:  meson
BuildRequires:  gcc
BuildRequires:  vala
BuildRequires:  gettext
BuildRequires:  desktop-file-utils
BuildRequires:  libappstream-glib
BuildRequires:  sassc
BuildRequires:  git
BuildRequires:  librsvg2-tools
BuildRequires:  xcursorgen
BuildRequires:  python3

%description
The icons and mouse cursors of Oculus Desktop.

It originated at elementary OS (https://github.com/elementary/icons) and is now
maintained by Oculus Desktop.

%prep
%autosetup

%build
%meson 
%meson_build

%install
%meson_install

# No %%check: the repository holds artwork and has no tests

%files
%license COPYING
%{_datadir}/gimp/
%{_datadir}/icons/elementary/
%{_datadir}/inkscape/
%{_metainfodir}/io.elementary.icons.metainfo.xml

%changelog
%autochangelog
