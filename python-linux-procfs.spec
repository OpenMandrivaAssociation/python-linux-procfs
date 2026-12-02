Name:		python-linux-procfs
Version:	0.7.4
Release:	4
License:	GPLv2
Summary:	Linux /proc abstraction classes
Group:		Development/Python
Source0:	https://cdn.kernel.org/pub/software/libs/python/%{name}/%{name}-%{version}.tar.xz
URL:		https://git.kernel.org/pub/scm/libs/python/python-linux-procfs/python-linux-procfs.git/
BuildArch:	noarch
BuildRequires:	pkgconfig(python3)
BuildRequires:	python%{pyver}dist(setuptools)
BuildRequires:  python%{pyver}dist(pip)
Requires:	python%{pyver}dist(six)
BuildSystem: python

%description
Abstractions to extract information from the Linux kernel /proc files.

%files
%{_bindir}/pflags
%{python3_sitelib}/procfs/
%{python3_sitelib}/python_linux_procfs-%{version}.dist-info
