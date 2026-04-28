Name:           wireguard-tools
Packager:       ООО "НАЙС СОФТ ГРУПП" 5024245440 <niceos@ncsgp.ru>
Group:          Системные утилиты
Vendor:         NiceSOFT
Distribution:   NiceOS.Core
BugURL:         https://niceos.ru/package/%{name}
Release:        1%{?dist}
Version:        1.0.20260223
URL:            https://www.wireguard.com/
Summary:        Инструменты для работы с VPN WireGuard / Tools for working with WireGuard VPN
License:        GPLv2

Source0:        https://git.zx2c4.com/wireguard-tools/snapshot/wireguard-tools-%{version}.tar.xz

BuildRequires:  make
BuildRequires:  systemd-devel
BuildRequires:  gcc

Requires:       systemd
%description
----
WireGuard-tools - это набор утилит для управления VPN-соединениями, основанными на протоколе WireGuard. Включает в себя инструменты wg и wg-quick для настройки и управления туннелями WireGuard. WireGuard предоставляет простой, быстрый и безопасный способ создания VPN-соединений.
----

%prep
%autosetup -p1
pushd contrib/dns-hatchet
./apply.sh
popd

%build
%make_build RUNSTATEDIR=%{_rundir} -C src

%install
%make_install BINDIR=%{_bindir} RUNSTATEDIR=%{_rundir} \
WITH_BASHCOMPLETION=yes WITH_WGQUICK=yes WITH_SYSTEMDUNITS=yes -C src

%files
%doc README.md contrib
%license COPYING
%{_bindir}/wg
%{_bindir}/wg-quick
%{_sysconfdir}/wireguard/
%{_datadir}/bash-completion/completions/wg
%{_datadir}/bash-completion/completions/wg-quick
%{_unitdir}/wg-quick@.service
%{_unitdir}/wg-quick.target
%{_mandir}/man8/wg.8*
%{_mandir}/man8/wg-quick.8*


%changelog
* Mon Mar 31 2025 Stanislav Belikov <sbelikov@ncsgp.ru> - 1.0.20260223-1
- Первая сборка для wireguard-tools