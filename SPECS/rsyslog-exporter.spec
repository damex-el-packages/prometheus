%define autochangelog * %(date -u +"%%a %%b %%d %%Y") Roman Kuzmitskii <el-packages@damex.org> - %{version}-%{release}\
- History: https://github.com/damex-el-packages/prometheus/commits/production
%define debug_package %{nil}

Name: rsyslog-exporter
Version: 1.2.0
Release: 1%{?dist}
Summary: Prometheus Rsyslog Exporter
License: Apache-2.0
URL: https://github.com/prometheus-community/rsyslog_exporter
Source: https://github.com/prometheus-community/rsyslog_exporter/archive/refs/tags/v%{version}.tar.gz#/%{name}-%{version}.tar.gz
BuildRequires: golang >= 1.27.0, golang < 1.28.0
BuildRequires: go-rpm-macros

%description
Prometheus exporter for rsyslog server metrics.

%prep
%autosetup -n rsyslog_exporter-%{version}

%build
cd %{_builddir}/rsyslog_exporter-%{version}
export GOFLAGS=-buildvcs=false
export GO111MODULE=on
go mod download
%gobuild -o $(pwd)/rsyslog-exporter .

%install
%{__install} -d %{buildroot}%{_bindir}
%{__install} -m 755 rsyslog-exporter %{buildroot}%{_bindir}/rsyslog-exporter

%files
%{_bindir}/rsyslog-exporter

%changelog
%autochangelog
