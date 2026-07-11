%global tl_name optikz
%global tl_revision 77916

Name:		texlive-%{tl_name}
Epoch:		1
Version:	1.1.0
Release:	%{tl_revision}.1
Summary:	Customizable optical components for drawing laser setups and optical systems ...
Group:		Publishing
URL:		https://www.ctan.org/tex-archive/graphics/pgf/contrib/optikz
License:	lppl1.3c
Source0:	https://mirrors.ctan.org/systems/texlive/tlnet/archive/optikz.r%{tl_revision}.tar.xz
Source1:	https://mirrors.ctan.org/systems/texlive/tlnet/archive/optikz.doc.r%{tl_revision}.tar.xz
BuildArch:	noarch
BuildSystem:	texlive
Provides:	texlive(%{tl_name}) = %{tl_revision}

%description
This package provides a collection of TikZ-based commands for drawing
laser setups and optical systems. It includes components such as lenses,
mirrors, beamsplitters, cameras, spectrometers, detectors and more. Each
element is highly customizable through optional key-value arguments
(e.g. angle, width, thickness, color). Furthermore, rainbow and single
color beams can be drawn to visualize beam size and dispersion in e.g.
stretcher-compressor setups.

