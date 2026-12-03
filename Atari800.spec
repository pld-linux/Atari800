Summary:	Atari 800 Emulator
Summary(pl.UTF-8):	Emulator Atari 800
Name:		Atari800
Version:	7.2.1
Release:	0.2
License:	GPL v2+
Group:		Applications/Emulators
#Source0Download: https://github.com/atari800/atari800/releases
Source0:	https://github.com/atari800/atari800/releases/download/ATARI800_7_2_1/atari800-%{version}-src.tgz
# Source0-md5:	3cae877b82ebe6fb6174f36254fbdf18
Patch0:		%{name}-romdir.patch
Patch1:		%{name}-nodisk.patch
Patch2:		%{name}-gcc.patch
URL:		https://atari800.github.io/
BuildRequires:	OpenGL-devel
BuildRequires:	SDL2-devel >= 2.26.0
BuildRequires:	autoconf >= 2.57
BuildRequires:	automake
BuildRequires:	curl-devel
BuildRequires:	gcc >= 5:3.2
BuildRequires:	lame-libs-devel
BuildRequires:	libpng-devel
BuildRequires:	readline-devel
BuildRequires:	zlib-devel
Requires:	SDL2%{?_isa} >= 2.26.0
Obsoletes:	Atari800-SDL < 7.2.1-1
Obsoletes:	Atari800-common < 7.2.1-1
Obsoletes:	Atari800-svga < 2.1.0
Obsoletes:	Atari800-x11 < 6.1.0
BuildRoot:	%{tmpdir}/%{name}-%{version}-root-%(id -u -n)

%define		specflags	-fomit-frame-pointer

%description
This is Atari 800, 800XL, 130XE and 5200 emulator.

%description -l pl.UTF-8
To jest emulator Atari 800, 800XL, 130XE i 5200.

%prep
%setup -q -n atari800-%{version}
%patch -P0 -p1
%patch -P1 -p1
%patch -P2 -p1

%build
%{__aclocal} -I m4
%{__autoconf}
%{__autoheader}
%{__automake}
%configure \
	--target=default \
	--enable-crashmenu \
	--disable-silent-rules \
	--disable-stereosound \
	--with-sound=sdl2 \
	--with-video=sdl2

%{__make}

%install
rm -rf $RPM_BUILD_ROOT
install -d $RPM_BUILD_ROOT{%{_bindir},%{_datadir}/atari800,%{_mandir}/man1}

install -p src/atari800 $RPM_BUILD_ROOT%{_bindir}/atari800
cp -p src/atari800.man $RPM_BUILD_ROOT%{_mandir}/man1/atari800.1

%clean
rm -rf $RPM_BUILD_ROOT

%files
%defattr(644,root,root,755)
%doc DOC/{BUGS,CREDITS,ChangeLog,FAQ,NEWS,README,TODO,USAGE,*.txt} README.TXT
%attr(755,root,root) %{_bindir}/atari800
%dir %{_datadir}/atari800
%{_mandir}/man1/atari800.1*
