# tdct-314.spec -- production's TDCT 2.17.5, for EPICS 3.14 IOC builds
#
# TDCT turns the .sch schematics into .db files at build time. The "tdct" RPM
# (2.18.6, under /gem_base) is the EPICS 7 tool. From the same schematics it
# writes DIFFERENT databases than the 2.17.5 the 3.14 IOCs were built with in
# production: it keeps pproc PP on links to hwin/hwout ports where 2.17.5
# drops it (10 links in PCS's m1.db), and its library/epics/aos.sym shadows
# PCS's aos sub-sheet (17 records lost). For critical 3.14 IOCs the database
# must be what production runs, so this repackages production's tdct as is.
#
# Source0 is a tar of /gem_sw/epics/R3.14.12.8/extensions/src/{tdct,tdct-2.17.5}
# from the production NFS tree (tdct is a symlink to tdct-2.17.5), taken
# 2026-12-15. Installed at that same path, which is where production's
# RULES.Gem ($(EPICS)/extensions/src/tdct/tdct.jar) and CONFIG.Gem
# ($(EPICS)/extensions/src/tdct/sym) look, with EPICS=/gem_sw/epics/R3.14.12.8.
# No conflict with "tdct": different path, both can be installed.
#
# Proven: PCS 3-8-2 built with this tdct gives databases identical to
# production's except the build-date comment on line 2.

%global _enable_debug_package 0
%global debug_package %{nil}
%global __os_install_post %{nil}

%define tdct_ver  2.17.5
%define srcdir    /gem_sw/epics/R3.14.12.8/extensions/src

Name:           tdct-314
Version:        %{tdct_ver}
Release:        0.gem20190703%{?dist}
Summary:        TDCT %{tdct_ver} schematic-to-database tool, as used by Gemini EPICS 3.14 builds
License:        Gemini Observatory
Source0:        tdct-2.17.5-prod.tgz
BuildArch:      noarch
BuildRequires:  tar gzip coreutils
# Java 8 is what production runs it with (openjdk 1.8.0_412 on hbfrtdev-lv2).
Requires:       java-1.8.0-openjdk-headless
AutoReqProv:    no

%description
Production's TDCT %{tdct_ver} (jar, lib/, sym/, library/, help/), installed at
its original path %{srcdir}/tdct so the unmodified Gemini 3.14 build rules
find it. For EPICS 3.14 IOCs only; EPICS 7 builds use the "tdct" package.

%prep
%setup -q -c -n tdct-314

%build
:

%install
rm -rf $RPM_BUILD_ROOT
mkdir -p $RPM_BUILD_ROOT%{srcdir}
cp -a tdct-%{tdct_ver} $RPM_BUILD_ROOT%{srcdir}/
ln -s tdct-%{tdct_ver} $RPM_BUILD_ROOT%{srcdir}/tdct
# Must be production's jar and full symbol set.
echo "586683e87476e7e733fed5f73c3480fb  $RPM_BUILD_ROOT%{srcdir}/tdct-%{tdct_ver}/tdct.jar" \
    | md5sum -c --quiet - || { echo "ERROR: tdct.jar is not production's 2.17.5" >&2; exit 1; }
n=$(ls $RPM_BUILD_ROOT%{srcdir}/tdct-%{tdct_ver}/sym | wc -l)
[ "$n" -eq 136 ] || { echo "ERROR: sym/ has $n entries, production has 136" >&2; exit 1; }

%files
%defattr(-,root,root,-)
%{srcdir}/tdct-%{tdct_ver}
%{srcdir}/tdct

%changelog
* Tue Dec 15 2026 Hawi Stecher - 2.17.5-0.gem20190703
- Initial repackage of production's /gem_sw/epics/R3.14.12.8/extensions/src
  tdct 2.17.5 for the EPICS 3.14 IOC builds (REL-5084).
