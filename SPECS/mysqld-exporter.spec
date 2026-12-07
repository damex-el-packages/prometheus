%define autochangelog * %(date -u +"%%a %%b %%d %%Y") Roman Kuzmitskii <el-packages@damex.org> - %{version}-%{release}\
- History: https://github.com/damex-el-packages/prometheus/commits/production
%define debug_package %{nil}

Name: mysqld-exporter
Version: 0.21.0
Release: 1%{?dist}
Summary: Prometheus MySQL Server Exporter
License: Apache-2.0
URL: https://github.com/prometheus/mysqld_exporter
Source: https://github.com/prometheus/mysqld_exporter/archive/refs/tags/v%{version}.tar.gz#/%{name}-%{version}.tar.gz
%{?systemd_requires}
Requires(pre): shadow-utils
BuildRequires: golang >= 1.27.0, golang < 1.28.0
BuildRequires: go-rpm-macros

%description
Prometheus exporter for MySQL server metrics.

%prep
%autosetup -n mysqld_exporter-%{version}

%build
export GOFLAGS=-buildvcs=false
export GO111MODULE=on
go mod download
%gobuild -o $(pwd)/mysqld-exporter .

%install
%{__install} -d %{buildroot}%{_bindir}
%{__install} -d %{buildroot}%{_unitdir}
%{__install} -d %{buildroot}%{_sysconfdir}/default
%{__install} -d %{buildroot}%{_sysconfdir}/mysqld-exporter
%{__install} -m 755 mysqld-exporter %{buildroot}%{_bindir}/mysqld-exporter
%{__cat} <<'EOF' > %{buildroot}%{_unitdir}/mysqld-exporter.service
[Unit]
Description=Prometheus MySQL Server Exporter
Documentation=%{url}

[Service]
User=prometheus
Group=prometheus
EnvironmentFile=%{_sysconfdir}/default/mysqld-exporter
ExecStart=%{_bindir}/mysqld-exporter $ARGUMENTS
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
%{__cat} <<'EOF' > %{buildroot}%{_sysconfdir}/default/mysqld-exporter
ARGUMENTS="--config.my-cnf=%{_sysconfdir}/mysqld-exporter/my.cnf --mysqld.address=127.0.0.1:3306"
EOF
%{__cat} <<'EOF' > %{buildroot}%{_sysconfdir}/mysqld-exporter/my.cnf
[client]
EOF
%{__install} -d %{buildroot}%{_sysusersdir}
%{__cat} <<'EOF' > %{buildroot}%{_sysusersdir}/%{name}.conf
u prometheus - "Prometheus daemon" %{_sharedstatedir}/prometheus /sbin/nologin
EOF

%pre
%sysusers_create_compat %{_sysusersdir}/%{name}.conf

%post
%systemd_post mysqld-exporter.service

%preun
%systemd_preun mysqld-exporter.service

%postun
%systemd_postun mysqld-exporter.service

%files
%license LICENSE NOTICE
%{_bindir}/mysqld-exporter
%{_unitdir}/mysqld-exporter.service
%config(noreplace) %{_sysconfdir}/default/mysqld-exporter
%dir %{_sysconfdir}/mysqld-exporter
%config(noreplace) %attr(640, root, prometheus) %{_sysconfdir}/mysqld-exporter/my.cnf
%{_sysusersdir}/%{name}.conf

%changelog
%autochangelog
