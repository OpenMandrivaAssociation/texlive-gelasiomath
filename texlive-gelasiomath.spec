%global tl_name gelasiomath
%global tl_revision 77682
%global tl_version 1.01

Name:		texlive-%{tl_name}
Epoch:		1
Version:	%{tl_version}
Release:	%{tl_revision}.1
Summary:	Math and small cap additions to Gelasio fonts
Group:		Publishing
URL:		https://www.ctan.org/tex-archive/fonts/gelasiomath
License:	ofl lppl1.3
Source0:	https://mirrors.ctan.org/systems/texlive/tlnet/archive/gelasiomath.r%{tl_revision}.tar.xz
Source1:	https://mirrors.ctan.org/systems/texlive/tlnet/archive/gelasiomath.doc.r%{tl_revision}.tar.xz
BuildArch:	noarch
BuildSystem:	texlive
Requires:	texlive-tlpkg
Provides:	texlive(%{tl_name}) = %{version}

%description
The package offers math support for the gelasio package, using symbols
from newtxmath, Roman math letters from Gelasio and Greek math letters
based on XCharter Greek. Also added small caps based on XCharter small
caps and other minor features to Gelasio.


%install -a
mkdir -p %{buildroot}%{_texmf_updmap_d}
cat > %{buildroot}%{_texmf_updmap_d}/%{tl_name} <<'TL_DROPIN_EOF'
# from gelasiomath:
Map GelasioMath.map
TL_DROPIN_EOF
