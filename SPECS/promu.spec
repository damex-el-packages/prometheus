%define autochangelog * %(date -u +"%%a %%b %%d %%Y") Roman Kuzmitskii <el-packages@damex.org> - %{version}-%{release}\
- History: https://github.com/damex-el-packages/prometheus/commits/production
%define debug_package %{nil}

Name: promu
Version: 0.21.0
Release: 1%{?dist}
Summary: Prometheus Utility Tool
License: Apache-2.0
URL: https://github.com/prometheus/promu
Source: https://github.com/prometheus/promu/archive/refs/tags/v%{version}.tar.gz#/%{name}-%{version}.tar.gz
BuildRequires: golang >= 1.27.0, golang < 1.28.0
BuildRequires: go-rpm-macros

%description
promu is the utility tool for building and releasing Prometheus projects.

%prep
%autosetup

%build
export GOFLAGS=-buildvcs=false
export GO111MODULE=on
go mod download
%gobuild -o $(pwd)/promu .

%install
%{__install} -d %{buildroot}%{_bindir}
%{__install} -m 755 promu %{buildroot}%{_bindir}/promu

%files
%license LICENSE NOTICE
%{_bindir}/promu

%changelog
%autochangelog
