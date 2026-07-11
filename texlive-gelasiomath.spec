%global tl_name gelasiomath
%global tl_revision 77682

Name:		texlive-%{tl_name}
Epoch:		1
Version:	1.01
Release:	%{tl_revision}.1
Summary:	Math and small cap additions to Gelasio fonts
Group:		Publishing
URL:		https://www.ctan.org/tex-archive/fonts/gelasiomath
License:	ofl lppl1.3
Source0:	https://mirrors.ctan.org/systems/texlive/tlnet/archive/gelasiomath.r%{tl_revision}.tar.xz
Source1:	https://mirrors.ctan.org/systems/texlive/tlnet/archive/gelasiomath.doc.r%{tl_revision}.tar.xz
BuildArch:	noarch
BuildSystem:	texlive
Provides:	texlive(%{tl_name}) = %{tl_revision}

%description
The package offers math support for the gelasio package, using symbols
from newtxmath, Roman math letters from Gelasio and Greek math letters
based on XCharter Greek. Also added small caps based on XCharter small
caps and other minor features to Gelasio.

