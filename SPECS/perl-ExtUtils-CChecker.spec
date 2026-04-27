Name:           perl-ExtUtils-CChecker
Version:        0.12
Release:        1%{?dist}
Summary:        Configure-time C feature checks for Perl modules
Summary(ru):    Проверка C-заголовков и возможностей ОС при сборке Perl-модулей
License:        GPL-1.0-or-later OR Artistic-1.0-Perl
URL:            https://metacpan.org/release/ExtUtils-CChecker
Source0:        https://cpan.metacpan.org/modules/by-module/ExtUtils/ExtUtils-CChecker-%{version}.tar.gz

Packager:       NICE SOFT GROUP LLC (ООО "НАЙС СОФТ ГРУПП") 5024245440 <niceos@ncsgp.ru>
Vendor:         NiceSOFT
Distribution:   NiceOS.Core
BugURL:         https://bugs.niceos.ru/
VCS:            https://specs.niceos.ru/rmps/%{name}

BuildArch:      noarch

BuildRequires:  perl
BuildRequires:  perl(ExtUtils::CBuilder)
BuildRequires:  perl(Module::Build)
BuildRequires:  perl(Test2::V0)
BuildRequires:  perl(Test::Pod) >= 1.00

Requires:       perl(Module::Build)

%{?perl_default_filter}

%description
This module provides configure-time checks for the availability of C headers,
libraries, and OS features, intended for use from Build.PL or Makefile.PL.

%description -l ru
Этот модуль предоставляет проверки на этапе конфигурации: наличие C-заголовков,
библиотек и возможностей ОС, предназначенные для использования в Build.PL или
Makefile.PL.

%prep
%autosetup -n ExtUtils-CChecker-%{version}

%build
%{__perl} Build.PL --installdirs=vendor
./Build

%install
./Build install --destdir=%{buildroot} --create_packlist=0

%perl_process_packlist
find %{buildroot} -type f -name '*.bs' -size 0 -delete
%perl_gen_filelist

%{_fixperms} -c %{buildroot}

%check
./Build test

%files -f %{name}.files
%license LICENSE
%doc Changes README

%changelog
* Tue Jan 20 2026 NiceOS Team <niceos@ncsgp.ru> - 0.12-1
- Initial build for NiceOS (Первая сборка для НАЙС.ОС)
