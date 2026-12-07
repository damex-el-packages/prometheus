%define autochangelog * %(date -u +"%%a %%b %%d %%Y") Roman Kuzmitskii <el-packages@damex.org> - %{version}-%{release}\
- History: https://github.com/damex-el-packages/prometheus/commits/production
%define debug_package %{nil}

Name: smartctl-exporter
Version: 0.15.0
Release: 1%{?dist}
Summary: prometheus smartctl exporter
License: Apache-2.0
URL: https://github.com/prometheus-community/smartctl_exporter
Source: https://github.com/prometheus-community/smartctl_exporter/archive/refs/tags/v%{version}.tar.gz#/%{name}-%{version}.tar.gz
%{?systemd_requires}
Requires: smartmontools >= 1:7.0
BuildRequires: golang >= 1.27.0, golang < 1.28.0
BuildRequires: go-rpm-macros

%description
Export smartctl statistics to prometheus

%prep
%autosetup -n smartctl_exporter-%{version}

%build
cd %{_builddir}/smartctl_exporter-%{version}
export GOFLAGS=-buildvcs=false
export GO111MODULE=on
go mod download
%gobuild -o $(pwd)/smartctl-exporter .

%install
%{__install} -d %{buildroot}%{_bindir}
%{__install} -d %{buildroot}%{_unitdir}
%{__install} -d %{buildroot}%{_sysconfdir}/default
%{__install} -m 755 smartctl-exporter %{buildroot}%{_bindir}/smartctl-exporter
cat <<EOF > %{buildroot}%{_unitdir}/smartctl-exporter.service
[Unit]
Description=prometheus smartctl exporter
Documentation=%{url}

[Service]
User=root
Group=root
EnvironmentFile=%{_sysconfdir}/default/smartctl-exporter
ExecStart=%{_bindir}/smartctl-exporter \$ARGUMENTS
ExecReload=%{_bindir}/kill -HUP \$MAINPID
SendSIGKILL=no
LimitNOFILE=65535
OOMScoreAdjust=-1000
Restart=always
RestartSec=5s
StartLimitInterval=0
StartLimitBurst=0

[Install]
WantedBy=multi-user.target
EOF
cat <<EOF > %{buildroot}%{_sysconfdir}/default/smartctl-exporter
ARGUMENTS=""
EOF

%post
%systemd_post smartctl-exporter.service

%preun
%systemd_preun smartctl-exporter.service

%postun
%systemd_postun smartctl-exporter.service

%files
%{_bindir}/smartctl-exporter
%{_unitdir}/smartctl-exporter.service
%config(noreplace) %{_sysconfdir}/default/smartctl-exporter

%changelog
%autochangelog
