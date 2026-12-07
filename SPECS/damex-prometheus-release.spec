%define autochangelog * %(date -u +"%%a %%b %%d %%Y") Roman Kuzmitskii <el-packages@damex.org> - %{version}-%{release}\
- History: https://github.com/damex-el-packages/prometheus/commits/production
%define debug_package %{nil}
%define disttype %{expand:%%(/usr/lib/rpm/redhat/dist.sh --disttype)}
%define distnum %{expand:%%(/usr/lib/rpm/redhat/dist.sh --distnum)}

Name: damex-prometheus-release
Version: 0.3.0
Release: 1%{?dist}
Summary: damex prometheus repository configuration
License: MIT
URL: https://yum-repositories.damex.org

%description

%prep

%build

%install
%{__install} -d %{buildroot}%{_sysconfdir}/yum.repos.d
cat <<EOF > %{buildroot}%{_sysconfdir}/yum.repos.d/damex-prometheus.repo
[damex-prometheus]
name = damex-prometheus
baseurl = https://yum-repositories.damex.org/prometheus/%{disttype}/%{distnum}/%{_arch}
gpgcheck = 1
repo_gpgcheck = 1
gpgkey = https://yum-repositories.damex.org/prometheus/prometheus-2036-09-25.asc
EOF

%files
%config %{_sysconfdir}/yum.repos.d/damex-prometheus.repo

%changelog
%autochangelog
