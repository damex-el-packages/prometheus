%define autochangelog * %(date -u +"%%a %%b %%d %%Y") Roman Kuzmitskii <el-packages@damex.org> - %{version}-%{release}\
- History: https://github.com/damex-el-packages/prometheus/commits/production
%define debug_package %{nil}

Name: postgresql-exporter
Version: 0.21.1
Release: 1%{?dist}
Summary: Prometheus PostgreSQL Metrics Exporter
License: Apache-2.0
URL: https://github.com/prometheus-community/postgres_exporter
Source: https://github.com/prometheus-community/postgres_exporter/archive/refs/tags/v%{version}.tar.gz#/%{name}-%{version}.tar.gz
%{?systemd_requires}
Requires(pre): shadow-utils
BuildRequires: golang >= 1.27.0, golang < 1.28.0
BuildRequires: go-rpm-macros

%description
Prometheus exporter for PostgreSQL server metrics.

%prep
%autosetup -n postgres_exporter-%{version}

%build
cd %{_builddir}/postgres_exporter-%{version}
export GOFLAGS=-buildvcs=false
export GO111MODULE=on
go mod download
%gobuild -o $(pwd)/postgresql-exporter ./cmd/postgres_exporter

%install
%{__install} -d %{buildroot}%{_bindir}
%{__install} -d %{buildroot}%{_unitdir}
%{__install} -d %{buildroot}%{_sysconfdir}/default
%{__install} -d %{buildroot}%{_sharedstatedir}/prometheus
%{__install} -m 755 postgresql-exporter %{buildroot}%{_bindir}/postgresql-exporter
cat <<EOF > %{buildroot}%{_unitdir}/postgresql-exporter.service
[Unit]
Description=Prometheus PostgreSQL Metrics Exporter
Documentation=%{url}

[Service]
User=prometheus
Group=prometheus
EnvironmentFile=%{_sysconfdir}/default/postgresql-exporter
ExecStart=%{_bindir}/postgresql-exporter \$ARGUMENTS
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
cat <<EOF > %{buildroot}%{_sysconfdir}/default/postgresql-exporter
DATA_SOURCE_NAME="user=postgres host=/var/run/postgresql sslmode=disable"
ARGUMENTS="--extend.query-path=%{_sharedstatedir}/prometheus/postgresql-exporter-queries.yml"
EOF
cat <<EOF > %{buildroot}%{_sharedstatedir}/prometheus/postgresql-exporter-queries.yml
---
EOF
%{__install} -d %{buildroot}%{_sysusersdir}
cat <<EOF > %{buildroot}%{_sysusersdir}/%{name}.conf
u prometheus - "Prometheus daemon" %{_sharedstatedir}/prometheus /sbin/nologin
EOF

%pre
%sysusers_create_compat %{_sysusersdir}/%{name}.conf

%post
%systemd_post postgresql-exporter.service

%preun
%systemd_preun postgresql-exporter.service

%postun
%systemd_postun postgresql-exporter.service

%files
%{_bindir}/postgresql-exporter
%{_unitdir}/postgresql-exporter.service
%config(noreplace) %{_sysconfdir}/default/postgresql-exporter
%{_sysusersdir}/%{name}.conf
%config(noreplace) %{_sharedstatedir}/prometheus/postgresql-exporter-queries.yml
%dir %attr(755, prometheus, prometheus)%{_sharedstatedir}/prometheus

%changelog
%autochangelog
