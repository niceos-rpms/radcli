Summary:        RADIUS client library
Summary(ru):    Клиентская библиотека протокола RADIUS
Name:           radcli
Epoch:          1
Version:        1.4.0
Release:        1%{?dist}
License:        BSD-2-Clause AND UMich-Merit AND HPND-Fenneberg-Livingston
URL:            http://radcli.github.io/radcli/
Source0:        https://github.com/radcli/radcli/releases/download/%{version}/radcli-%{version}.tar.gz

# RU: Разбор лицензий (по файлам из исходного spec сохранён без изменений).
# EN: License breakdown (as in the original spec, preserved verbatim).
# RU: Под лицензией MIT:
# EN: Under MIT license:
# lib/avpair.c, lib/buildreq.c, lib/clientid.c, lib/config.c, lib/dict.c,
# lib/env.c, lib/ip_util.c, lib/log.c, lib/sendserver.c, lib/util.c,
# src/local.c, src/radacct.c, src/radexample.c, src/radius.c, src/radlogin.c,
# src/radstatus.c, include/messages.h, include/pathnames.h, lib/options.h
# RU: Под лицензиями BSD/UMich/HPND:
# EN: Under BSD/UMich/HPND licenses:
# lib/util.c, src/radiusclient.c, lib/rc-md5.c, lib/tls.c, lib/tls.h

Packager:       NICE SOFT GROUP LLC (ООО "НАЙС СОФТ ГРУПП") 5024245440 <niceos@ncsgp.ru>
Vendor:         NiceSOFT
Distribution:   NiceOS.Core
BugURL:         https://bugs.niceos.ru/
VCS:            https://specs.niceos.ru/rmps/%{name}

%{expand:%(echo "%%global myversion %{version}" | sed 's/\\./_/g')}

BuildRequires:  autoconf
BuildRequires:  automake
BuildRequires:  gcc
BuildRequires:  gnutls-devel
BuildRequires:  libtool
BuildRequires:  make
BuildRequires:  nettle-devel >= 2.7.1
# BuildRequires:  gettext-devel

%description
radcli is a library for writing RADIUS clients. Its goal is to make it possible to
create RADIUS-enabled applications in a very small amount of C code. It is originally
based on freeradius-client and remains source-compatible with it.

%description -l ru
Библиотека **radcli** предназначена для написания RADIUS-клиентов. Цель библиотеки —
позволить создавать приложения с поддержкой RADIUS менее чем из 50 строк C-кода.
Изначально основана на freeradius-client и совместима с ним на уровне исходников.

%package        devel
Summary:        Development files for radcli
Summary(ru):    Файлы разработки для radcli
Requires:       %{name}%{?_isa} = %{epoch}:%{version}-%{release}

%description -n %{name}-devel
The %{name}-devel package contains the header files and linker files needed to build
applications using %{name}.

%description -l ru -n %{name}-devel
Пакет содержит библиотеки и заголовочные файлы для разработки приложений, использующих
%{name}.

%package        compat-devel
Summary:        Compatibility development files for radiusclient-ng and freeradius-client
Summary(ru):    Совместимые файлы разработки для radiusclient-ng и freeradius-client
Requires:       %{name}-devel = %{epoch}:%{version}-%{release}
Conflicts:      freeradius-client-devel, radiusclient-ng-devel

%description -n %{name}-compat-devel
This subpackage provides compatibility headers and libraries for freeradius-client
and radiusclient-ng to ease porting code to radcli.

%description -l ru -n %{name}-compat-devel
Пакет содержит заголовки и совместимые библиотеки для freeradius-client и
radiusclient-ng, упрощающие перенос кода на radcli.

%prep
%autosetup -p1
rm -f lib/md5.c

# RU: Добавляем %{_libdir} в пути поиска dl при конфигурировании.
# EN: Add %{_libdir} to the dl search paths during configure.
sed -i -e 's|sys_lib_dlsearch_path_spec="[^"]\\+|& %{_libdir}|g' configure

%build
autoreconf -fvi
%configure \
    --disable-static \
    --disable-rpath \
    --with-nettle \
    --with-tls \
    --enable-legacy-compat
make %{?_smp_mflags}

%check
make %{?_smp_mflags} check

%install
make DESTDIR=%{buildroot} install
rm -f %{buildroot}%{_libdir}/*.la

# RU: Временная мера: до появления utils-подпакета копируем словарь в /etc (сохраняем исходную семантику).
# EN: Temporary measure: until a utils subpackage exists, copy the dictionary into /etc (keep original semantics).
install -d %{buildroot}%{_datadir}/%{name}
install -d %{buildroot}%{_sysconfdir}/%{name}
cp -p %{buildroot}%{_datadir}/%{name}/dictionary \
      %{buildroot}%{_sysconfdir}/%{name}/dictionary

%post -p /sbin/ldconfig
%postun -p /sbin/ldconfig

%files
%license COPYRIGHT
%doc README.md NEWS
%dir %{_sysconfdir}/%{name}
%config(noreplace) %{_sysconfdir}/%{name}/radiusclient.conf
%config(noreplace) %{_sysconfdir}/%{name}/radiusclient-tls.conf
%config(noreplace) %{_sysconfdir}/%{name}/servers
%config(noreplace) %{_sysconfdir}/%{name}/servers-tls
%config(noreplace) %{_sysconfdir}/%{name}/dictionary
%{_libdir}/libradcli.so.*
%dir %{_datadir}/%{name}
%{_datadir}/%{name}/dictionary
%{_datadir}/%{name}/dictionary.roaringpenguin
%{_datadir}/%{name}/dictionary.microsoft
%{_datadir}/%{name}/dictionary.ascend
%{_datadir}/%{name}/dictionary.compat
%{_datadir}/%{name}/dictionary.merit
%{_datadir}/%{name}/dictionary.sip

%files devel
%dir %{_includedir}/%{name}
%{_includedir}/%{name}/radcli.h
%{_includedir}/%{name}/version.h
%{_libdir}/libradcli.so
%{_libdir}/pkgconfig/*.pc
%{_mandir}/man3/*

%files compat-devel
%{_includedir}/freeradius-client.h
%{_includedir}/radiusclient-ng.h
%{_libdir}/libfreeradius-client.so
%{_libdir}/libradiusclient-ng.so

%changelog
* Mon Jan 12 2026 NiceOS Team <niceos@ncsgp.ru> - 1:1.4.0-1
- Initial build for NiceOS (Первая сборка для НАЙС.ОС)
