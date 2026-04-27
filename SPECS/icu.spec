%bcond_with     32bit

Summary:        International Components for Unicode (ICU) libraries and tools
Summary(ru):    Библиотеки и утилиты ICU для поддержки Unicode и локалей
Name:           icu
Version:        77.1
Release:        1%{?dist}
License:        Unicode-DFS-2016 AND BSD-2-Clause AND BSD-3-Clause AND NAIST-2003 AND LicenseRef-Fedora-Public-Domain
URL:            http://www.icu-project.org
Source0:        https://github.com/unicode-org/icu/releases/download/release-77-1/icu4c-77_1-src.tgz

Packager:       NICE SOFT GROUP LLC (ООО "НАЙС СОФТ ГРУПП") 5024245440 <niceos@ncsgp.ru>
Vendor:         NiceSOFT
Distribution:   NiceOS.Core
BugURL:         https://bugs.niceos.ru/
VCS:            https://specs.niceos.ru/rmps/%{name}

Provides:       libicu = %{version}-%{release}

%description
ICU (International Components for Unicode) is a widely used set of C/C++ and
Java libraries that provide Unicode and globalization support. It includes
libraries and command-line tools for character set conversions, collation,
message formatting, locale data, and other internationalization features.

%description -l ru
ICU (International Components for Unicode) — широко используемый набор
библиотек C/C++ и Java для поддержки Unicode и интернационализации. Включает
библиотеки и утилиты командной строки для преобразования кодировок, сортировки,
форматирования сообщений, данных локалей и других функций глобализации.

%package        devel
Summary:        Development files for ICU
Summary(ru):    Файлы для разработки с использованием ICU
Requires:       %{name} = %{version}-%{release}
Provides:       libicu-doc = %{version}-%{release}
Provides:       libicu-devel = %{version}-%{release}

%description -n %{name}-devel
Header files, shared library symlinks, and build metadata (pkg-config) needed
to develop applications using ICU.

%description -l ru -n %{name}-devel
Заголовочные файлы, симлинки на библиотеки и метаданные сборки (pkg-config),
необходимые для разработки приложений, использующих ICU.

%if %{with 32bit}
%package_32bit
%endif

%prep
%autosetup -p1 -n %{name}/source

%build
mkdir -p build64
pushd build64
%configure64
%make_build
popd

%if %{with 32bit}
mkdir -p build32
pushd build32
CC="gcc -m32" CXX="g++ -m32"         \
PKG_CONFIG_PATH=/usr/lib32/pkgconfig \
../configure --prefix=/usr --libdir=/usr/lib32 --host=i686-pc-linux-gnu
%make_build
popd
%endif

%install
%make64_install
%if %{with 32bit}
%make32_install
%endif

%post   -p /sbin/ldconfig
%postun -p /sbin/ldconfig

%files
%defattr(-,root,root)
%{_bindir}/*
%{_sbindir}/*
%{_libdir}/*.so.*
%exclude %dir %{_libdir}/debug
%exclude %{_libdir}/icu
%{_datadir}/man/man1/*

%files devel
%defattr(-,root,root)
%exclude %{_datadir}/man/man1/*
%{_includedir}/*
%{_datadir}/*
%{_libdir}/*.so
%{_libdir}/pkgconfig/*.pc

%if %{with 32bit}
%files_32bit
%endif

%changelog
* Wed Jan 07 2026 NiceOS Team <niceos@ncsgp.ru> - 77.1-1
- Initial build for NiceOS (Первая сборка для НАЙС.ОС)
