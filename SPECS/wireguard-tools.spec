Name:           wireguard-tools
Version:        1.0.20260223
Release:        1%{?dist}
Summary:        Tools for managing WireGuard VPN tunnels
Summary(ru):    Инструменты для работы с VPN WireGuard
License:        GPL-2.0-only
# RU: Уточнено поле License до SPDX-формата, без изменения состава исходников.
# EN: License tag refined to SPDX format, without changing sources.
URL:            https://www.wireguard.com/

Source0:        https://git.zx2c4.com/wireguard-tools/snapshot/wireguard-tools-%{version}.tar.xz

Packager:       NICE SOFT GROUP LLC (ООО "НАЙС СОФТ ГРУПП") 5024245440 <niceos@ncsgp.ru>
Vendor:         NiceSOFT
Distribution:   NiceOS.Core
BugURL:         https://bugs.niceos.ru/
VCS:            https://git.niceos.ru/niceos/%{name}

BuildRequires:  gcc
BuildRequires:  make
BuildRequires:  systemd-devel

Requires:       systemd

%description
wireguard-tools provides the primary userspace utilities for configuring and
managing WireGuard VPN tunnels, including the wg and wg-quick commands. These
tools make it easy to create, bring up, and maintain secure WireGuard
interfaces on the system.

%description -l ru
wireguard-tools — набор пользовательских утилит для настройки и управления
VPN-туннелями WireGuard, включая команды wg и wg-quick. Эти инструменты
упрощают создание, поднятие и сопровождение защищённых интерфейсов WireGuard
в системе.

%prep
%autosetup -p1
pushd contrib/dns-hatchet
./apply.sh
popd

%build
%make_build RUNSTATEDIR=%{_rundir} -C src

%install
%make_install \
    BINDIR=%{_bindir} \
    RUNSTATEDIR=%{_rundir} \
    WITH_BASHCOMPLETION=yes \
    WITH_WGQUICK=yes \
    WITH_SYSTEMDUNITS=yes \
    -C src

%files
%license COPYING
%doc README.md contrib
%{_bindir}/wg
%{_bindir}/wg-quick
%dir %{_sysconfdir}/wireguard
%{_datadir}/bash-completion/completions/wg
%{_datadir}/bash-completion/completions/wg-quick
%{_unitdir}/wg-quick@.service
%{_unitdir}/wg-quick.target
%{_mandir}/man8/wg.8*
%{_mandir}/man8/wg-quick.8*

%changelog
* Thu Apr 30 2026 NiceOS Team <niceos@ncsgp.ru> - 1.0.20260223-1
- Initial build for NiceOS (Первая сборка для НАЙС.ОС)