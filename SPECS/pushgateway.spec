%define autochangelog * %(date -u +"%%a %%b %%d %%Y") Roman Kuzmitskii <el-packages@damex.org> - %{version}-%{release}\
- History: https://github.com/damex-el-packages/prometheus/commits/production
%define debug_package %{nil}

Name: pushgateway
Version: 1.11.4
Release: 1%{?dist}
Summary: Push acceptor for ephemeral and batch jobs
License: Apache-2.0
URL: https://github.com/prometheus/pushgateway
Source: https://github.com/prometheus/pushgateway/archive/refs/tags/v%{version}.tar.gz#/%{name}-%{version}.tar.gz
%{?systemd_requires}
Requires(pre): shadow-utils
BuildRequires: golang >= 1.27.0, golang < 1.28.0
BuildRequires: go-rpm-macros

%description
The Prometheus Pushgateway exists to allow ephemeral and batch jobs to
expose their metrics to Prometheus. Since these kinds of jobs may not
exist long enough to be scraped, they can instead push their metrics
to a Pushgateway. The Pushgateway then exposes these metrics to
Prometheus.

%prep
%autosetup

%build
export GOFLAGS=-buildvcs=false
export GO111MODULE=on
go mod download
%gobuild -o $(pwd)/pushgateway .

%install
%{__install} -d %{buildroot}%{_bindir}
%{__install} -d %{buildroot}%{_unitdir}
%{__install} -d %{buildroot}%{_sysconfdir}/default
%{__install} -d %{buildroot}%{_sharedstatedir}/pushgateway
%{__install} -m 755 pushgateway %{buildroot}%{_bindir}/pushgateway
%{__cat} <<'EOF' > %{buildroot}%{_unitdir}/pushgateway.service
[Unit]
Description=Prometheus Pushgateway
Documentation=%{url}

[Service]
User=prometheus
Group=prometheus
EnvironmentFile=%{_sysconfdir}/default/pushgateway
ExecStart=%{_bindir}/pushgateway $ARGUMENTS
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
%{__cat} <<'EOF' > %{buildroot}%{_sysconfdir}/default/pushgateway
ARGUMENTS="--persistence.file=%{_sharedstatedir}/pushgateway/metrics"
EOF
%{__install} -d %{buildroot}%{_sysusersdir}
%{__cat} <<'EOF' > %{buildroot}%{_sysusersdir}/%{name}.conf
u prometheus - "Prometheus daemon" %{_sharedstatedir}/prometheus /sbin/nologin
EOF

%pre
%sysusers_create_compat %{_sysusersdir}/%{name}.conf

%post
%systemd_post pushgateway.service

%preun
%systemd_preun pushgateway.service

%postun
%systemd_postun pushgateway.service

%files
%license LICENSE NOTICE
%{_bindir}/pushgateway
%{_unitdir}/pushgateway.service
%config(noreplace) %{_sysconfdir}/default/pushgateway
%{_sysusersdir}/%{name}.conf
%dir %attr(755, prometheus, prometheus) %{_sharedstatedir}/pushgateway

%changelog
%autochangelog
