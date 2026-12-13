Summary:	Command-line client for controlling CDEmu daemon
Name:		cdemu-client
Version:	3.3.1
Release:	2
Group:		Emulators
License:	GPLv2+
Url:		https://github.com/cdemu/cdemu
Source0:	http://downloads.sourceforge.net/cdemu/%{name}-%{version}.tar.xz
BuildRequires:	cmake
BuildRequires:	intltool
BuildRequires:	glib-gettextize
BuildRequires:	python
BuildRequires:	pkgconfig(bash-completion)
BuildRequires:	make
Requires:	python-dbus
Requires:	cdemu-daemon >= %{version}
BuildArch:	noarch

%description
This is cdemu-client, a simple command-line client for controlling
CDEmu daemon. It is part of the userspace-cdemu suite, a free, GPL
CD/DVD-ROM device emulator for linux.

It provides a way to perform the key tasks related to controlling
the CDEmu daemon, such as loading and unloading devices, displaying
devices' status and retrieving/setting devices' debug masks.

%files -f cdemu.lang
%doc README AUTHORS COPYING NEWS ChangeLog
%{_datadir}/bash-completion/completions/cdemu
%{_bindir}/cdemu
%{_datadir}/applications/%{name}.desktop
%{_datadir}/pixmaps/cdemu-client.svg
%{_mandir}/man1/cdemu.1*

#----------------------------------------------------------------------------

%prep
%autosetup -p1

%build
%cmake -DPOST_INSTALL_HOOKS:BOOL=OFF
%make_build

%install
%make_install -C build

%find_lang cdemu
