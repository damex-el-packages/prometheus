%define autochangelog * %(date -u +"%%a %%b %%d %%Y") Roman Kuzmitskii <el-packages@damex.org> - %{version}-%{release}\
- History: https://github.com/damex-el-packages/prometheus/commits/production
%define debug_package %{nil}

Name: prom2json
Version: 1.5.0
Release: 1%{?dist}
Summary: Dump Prometheus client metrics as JSON
License: Apache-2.0
URL: https://github.com/prometheus/prom2json
Source: https://github.com/prometheus/prom2json/archive/refs/tags/v%{version}.tar.gz#/%{name}-%{version}.tar.gz
BuildRequires: golang >= 1.27.0, golang < 1.28.0
BuildRequires: go-rpm-macros

%description
A tool to scrape a Prometheus client and dump the result as JSON.

%prep
%autosetup

%build
export GOFLAGS=-buildvcs=false
export GO111MODULE=on
go mod download
%gobuild -o $(pwd)/prom2json ./cmd/prom2json

%install
%{__install} -d %{buildroot}%{_bindir}
%{__install} -m 755 prom2json %{buildroot}%{_bindir}/prom2json

%files
%license LICENSE NOTICE
%{_bindir}/prom2json

%changelog
%autochangelog
