#
# Conditional build:
%bcond_without	tests	# unit tests

Summary:	OpenTelemetry Semantic Conventions
Summary(pl.UTF-8):	Konwencje semantyczne OpenTelemetry
Name:		python3-opentelemetry-semantic-conventions
%define	subver	b1
%define	rel	1
Version:	0.60
Release:	0.%{subver}.%{rel}
License:	Apache v2.0
Group:		Libraries/Python
#Source0Download: https://pypi.org/simple/opentelemetry-semantic-conventions/
Source0:	https://files.pythonhosted.org/packages/source/o/opentelemetry-semantic-conventions/opentelemetry_semantic_conventions-%{version}%{subver}.tar.gz
# Source0-md5:	5c8e8be67bdfd066c80ad6fcaad2bde1
URL:		https://pypi.org/project/opentelemetry-semantic-conventions/
BuildRequires:	python3-build
BuildRequires:	python3-hatchling
BuildRequires:	python3-installer
BuildRequires:	python3-modules >= 1:3.9
%if %{with tests}
BuildRequires:	python3-opentelemetry-api = 1.39.1
BuildRequires:	python3-typing_extensions >= 4.5.0
%endif
BuildRequires:	rpm-pythonprov
BuildRequires:	rpmbuild(macros) >= 2.044
Requires:	python3-modules >= 1:3.9
BuildArch:	noarch
BuildRoot:	%{tmpdir}/%{name}-%{version}-root-%(id -u -n)

%description
This library contains generated code for the semantic conventions
defined by the OpenTelemetry specification.

%description -l pl.UTF-8
Ta biblioteka zawiera wygenerowany kod dla konwencji semantycznych
określonych przez specyfikację OpenTelemetry.

%prep
%setup -q -n opentelemetry_semantic_conventions-%{version}%{subver}

%build
%py3_build_pyproject

%if %{with tests}
PYTHONPATH=$(pwd)/src \
%{__python3} -m unittest discover -s tests
%endif

%install
rm -rf $RPM_BUILD_ROOT

%py3_install_pyproject

%clean
rm -rf $RPM_BUILD_ROOT

%files
%defattr(644,root,root,755)
%doc README.rst
%{py3_sitescriptdir}/opentelemetry/semconv
%{py3_sitescriptdir}/opentelemetry_semantic_conventions-%{version}%{subver}.dist-info
