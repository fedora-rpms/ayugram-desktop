# The combined WebRTC and Qt link can exhaust a Copr builder with GCC LTO.
%global _lto_cflags %{nil}
%global owt_commit 89df288dd6ba5b2ec95b3c5eaf1e7e0c3a870fc4
%global app_id com.ayugram.desktop

Name:           ayugram-desktop
Version:        7.2.9
Release:        2%{?dist}
Summary:        Telegram desktop client with additional customization and privacy options

# See LEGAL for the OpenSSL linking exception and the MicroTeX font
# notices for the DoubleStroke and Computer Modern terms.
License:        GPL-3.0-or-later AND Apache-2.0 AND BSD-2-Clause AND BSD-3-Clause AND Knuth-CTAN AND LGPL-2.1-or-later AND LGPL-3.0-only AND MIT AND OFL-1.1 AND LicenseRef-DoubleStroke AND LicenseRef-Fedora-Public-Domain
URL:            https://github.com/AyuGram/AyuGramDesktop
Source0:        https://github.com/AyuGram/AyuGramDesktop/releases/download/v%{version}/AyuGramDesktop-%{version}-full.tar.gz
# Revision pinned in Telegram/build/prepare/prepare.py at the release tag.
Source1:        https://github.com/desktop-app/tg_owt/archive/%{owt_commit}/tg_owt-%{owt_commit}.tar.gz
Source2:        upstream-sources.sha256

# Adapted from https://src.opensuse.org/Vertigo.Red/ayugram-desktop
# Accept GSL 5 on Rawhide while retaining the upstream minimum of 4.1.
Patch0:         ayugram-system-gsl.patch
# Export the system libyuv target to tg_owt consumers.
Patch1:         tg-owt-system-libyuv.patch
# https://github.com/desktop-app/tg_owt/commit/9826d0e27894a575a63d4b15b2acf8e749e3da67
Patch2:         tg-owt-gcc16.patch
# Downstream: use the public ICU APIs for AyuGram regex filters.
Patch3:         ayugram-system-icu.patch
# OpenSSL 4 makes ASN1_TIME opaque. These accessors also work with OpenSSL 3.
# https://github.com/desktop-app/tg_owt/commit/19d51d3c19632a63fdbe17c62f10332d978cb940
Patch4:         tg-owt-openssl4.patch

ExclusiveArch:  x86_64
BuildRequires:  boost-devel
BuildRequires:  cmake >= 3.25
BuildRequires:  desktop-file-utils
BuildRequires:  gcc-c++
BuildRequires:  hardlink
BuildRequires:  libappstream-glib
BuildRequires:  libdispatch-devel
BuildRequires:  ninja-build
BuildRequires:  pkgconf-pkg-config
BuildRequires:  python3
BuildRequires:  redhat-rpm-config

# Qt private headers and the shader compiler must match Fedora's Qt.
BuildRequires:  cmake(KF6CoreAddons)
BuildRequires:  cmake(Qt6Core)
BuildRequires:  cmake(Qt6DBus)
BuildRequires:  cmake(Qt6GuiPrivate)
BuildRequires:  cmake(Qt6Network)
BuildRequires:  cmake(Qt6OpenGLWidgets)
BuildRequires:  cmake(Qt6QuickWidgets)
BuildRequires:  cmake(Qt6Svg)
BuildRequires:  cmake(Qt6WaylandClientPrivate)
BuildRequires:  cmake(Qt6WaylandCompositor)
BuildRequires:  cmake(Qt6WidgetsPrivate)
BuildRequires:  cmake(Qt6Xml)
BuildRequires:  qt6-qtbase-static
BuildRequires:  qt6-qtshadertools

BuildRequires:  cmake(Microsoft.GSL) >= 4.1.0
BuildRequires:  cmake(OpenAL)
BuildRequires:  cmake(ada)
BuildRequires:  cmake(range-v3)
BuildRequires:  cmake(tde2e)
BuildRequires:  cmake(tl-expected)
# Fedora ships libtde2e.a and libtdutils.a in tde2e-devel.
BuildRequires:  tde2e-static
BuildRequires:  pkgconfig(fmt)
BuildRequires:  pkgconfig(gio-unix-2.0)
BuildRequires:  pkgconfig(glib-2.0)
BuildRequires:  pkgconfig(gobject-introspection-1.0)
BuildRequires:  pkgconfig(hunspell)
BuildRequires:  pkgconfig(icu-i18n)
BuildRequires:  pkgconfig(icu-uc)
BuildRequires:  pkgconfig(libfido2)
BuildRequires:  pkgconfig(liblz4)
BuildRequires:  pkgconfig(liblzma)
BuildRequires:  pkgconfig(libpulse)
BuildRequires:  pkgconfig(libxxhash)
BuildRequires:  pkgconfig(minizip)
BuildRequires:  pkgconfig(pangocairo)
BuildRequires:  pkgconfig(pangoft2)
BuildRequires:  pkgconfig(qrcodegencpp)
BuildRequires:  pkgconfig(rnnoise)
BuildRequires:  pkgconfig(tlottie) >= 1.0.6
BuildRequires:  pkgconfig(wayland-client)
BuildRequires:  pkgconfig(xcb)
BuildRequires:  pkgconfig(xkbcommon)
BuildRequires:  pkgconfig(xkbcommon-x11)
BuildRequires:  pkgconfig(zlib)

# Fedora's FFmpeg and noopenh264 development packages suffice for WebRTC.
BuildRequires:  cmake(Crc32c)
BuildRequires:  cmake(absl)
BuildRequires:  ffmpeg-free-devel
BuildRequires:  pkgconfig(egl)
BuildRequires:  pkgconfig(gbm)
BuildRequires:  pkgconfig(gl)
BuildRequires:  pkgconfig(libdrm)
BuildRequires:  pkgconfig(libjpeg)
BuildRequires:  pkgconfig(libpipewire-0.3)
BuildRequires:  pkgconfig(libsrtp2)
BuildRequires:  pkgconfig(libyuv)
BuildRequires:  pkgconfig(openh264)
BuildRequires:  pkgconfig(openssl) >= 3.0
BuildRequires:  pkgconfig(opus)
BuildRequires:  pkgconfig(vpx) >= 1.10.0
BuildRequires:  pkgconfig(x11)
BuildRequires:  pkgconfig(xcomposite)
BuildRequires:  pkgconfig(xdamage)
BuildRequires:  pkgconfig(xext)
BuildRequires:  pkgconfig(xfixes)
BuildRequires:  pkgconfig(xrandr)
BuildRequires:  pkgconfig(xrender)
BuildRequires:  pkgconfig(xtst)

Requires:       hicolor-icon-theme >= 0.18
Requires:       open-sans-fonts
Requires:       qt6-qtimageformats%{?_isa}
# These backends are discovered via D-Bus, Qt plugins or dlopen.
Recommends:     kf6-kimageformats%{?_isa}
Recommends:     libxcb%{?_isa}
Recommends:     pulseaudio-libs%{?_isa}
Recommends:     vazirmatn-fonts
Recommends:     webkitgtk6.0%{?_isa}
Recommends:     xcb-util-keysyms%{?_isa}
Recommends:     xdg-desktop-portal
Provides:       ayugram = %{version}-%{release}

# Release-specific code, including the Qt MicroTeX renderer and the
# cmark-gfm fork with cmark_parser_set_allocation_abort_flag.
Provides:       bundled(MicroTeX)
Provides:       bundled(cld3)
Provides:       bundled(cmark-gfm) = 0.29.0.gfm.13
Provides:       bundled(cppgir) = 2.0.0
Provides:       bundled(libprisma)
Provides:       bundled(pffft)
Provides:       bundled(tg_owt) = 0~git89df288d
Provides:       bundled(tgcalls)

%description
AyuGram Desktop is a third-party Telegram client with customizable
chat appearance, local message history and controls for read receipts
and online status.

%prep
(cd "%{_sourcedir}" && sha256sum --strict --check "%{SOURCE2}")
%autosetup -N -n AyuGramDesktop-%{version}-full -a 1
mv tg_owt-%{owt_commit} Telegram/ThirdParty/tg_owt
%patch -P 0 -p1
%patch -P 1 -p1
%patch -P 2 -p1 -d Telegram/ThirdParty/tg_owt
%patch -P 3 -p1
%patch -P 4 -p1 -d Telegram/ThirdParty/tg_owt

# Use system libraries, including libdispatch for the crl backend.
rm -rf Telegram/ThirdParty/{GSL,QR,TooManyCooks,expected,fcitx5-qt,hime,hunspell,kcoreaddons,kimageformats,libcbor,libfido2,lz4,nimf,range-v3,xxHash}
rm -rf Telegram/lib_icu cmake/win_directx_helper/modules
rm -f Telegram/lib_ui/fonts/*.ttf

# Both WebRTC and tgcalls include libyuv relative to the WebRTC root.
owt=Telegram/ThirdParty/tg_owt
mkdir -p "$owt/src/third_party/libyuv/include"
ln -s "%{_includedir}/libyuv.h" "%{_includedir}/libyuv" "$owt/src/third_party/libyuv/include/"

for component in cmake/external/glib/cppgir Telegram/ThirdParty/{MicroTeX,cld3,cmark-gfm,libprisma,tg_owt,tgcalls,xdg-desktop-portal}; do
    dest="licenses-third-party/${component##*/}"
    mkdir -p "$dest"
    for notice in "$component"/{LICENSE*,COPYING*,NOTICE*}; do
        if test -f "$notice"; then
            cp -p "$notice" "$dest/"
        fi
    done
done
cp -a Telegram/ThirdParty/MicroTeX/res/fonts/licences licenses-third-party/MicroTeX/fonts
(cd "$owt" && find src -name LICENSE -type f -exec cp --parents -p {} "$OLDPWD/licenses-third-party/tg_owt/" \;)

%build
%constrain_build -m 2800
export CFLAGS="$CFLAGS -g1"
export CXXFLAGS="$CXXFLAGS -g1"

# The build tree exports tg_owtConfig.cmake and the original include
# directory. No private WebRTC headers or libraries need installing.
cmake -S Telegram/ThirdParty/tg_owt -B build-owt -G Ninja \
    -DCMAKE_BUILD_TYPE=Release \
    -DCMAKE_C_FLAGS_RELEASE=-DNDEBUG \
    -DCMAKE_CXX_FLAGS_RELEASE=-DNDEBUG \
    -DCMAKE_POSITION_INDEPENDENT_CODE=ON \
    -DBUILD_SHARED_LIBS=OFF \
    -DTG_OWT_PACKAGED_BUILD=ON
cmake --build build-owt --parallel %{_smp_build_ncpus}

# Use the public build parameters documented in docs/building-linux.md.
%cmake \
    -DCMAKE_BUILD_TYPE=Release \
    -Dtg_owt_DIR="$PWD/build-owt" \
    -DQSB_EXECUTABLE=%{_bindir}/qsb-qt6 \
    -DTDESKTOP_API_ID=2040 \
    -DTDESKTOP_API_HASH=b18441a1ff607e10a989891a5462e627 \
    -DDESKTOP_APP_USE_PACKAGED=ON \
    -DDESKTOP_APP_USE_PACKAGED_FONTS=ON \
    -DDESKTOP_APP_USE_PANGO=ON \
    -DDESKTOP_APP_DISABLE_AUTOUPDATE=ON \
    -DDESKTOP_APP_DISABLE_CRASH_REPORTS=ON \
    -DDESKTOP_APP_DISABLE_QT_PLUGINS=ON
%cmake_build

%install
%cmake_install
# With the updater disabled InstallLauncher() already skips per-user
# launchers. Keep the URL handler and Quit action intact.
sed -i 's/^Exec=env DESKTOPINTEGRATION=1 AyuGram /Exec=AyuGram /' \
    "%{buildroot}%{_datadir}/applications/%{app_id}.desktop"
hardlink -t "%{buildroot}%{_datadir}/icons/hicolor"

%check
test -x "%{buildroot}%{_bindir}/AyuGram"
desktop="%{buildroot}%{_datadir}/applications/%{app_id}.desktop"
desktop-file-validate "$desktop"
grep -Fx 'Exec=AyuGram -- %%U' "$desktop"
grep -Fx 'Exec=AyuGram -quit' "$desktop"
grep -Fx 'Exec=%{_bindir}/AyuGram' "%{buildroot}%{_datadir}/dbus-1/services/%{app_id}.service"
appstream-util validate-relax --nonet "%{buildroot}%{_metainfodir}/%{app_id}.metainfo.xml"

%files
%doc README.md README-RU.md changelog.txt
%license LICENSE LEGAL licenses-third-party
%{_bindir}/AyuGram
%{_datadir}/applications/%{app_id}.desktop
%{_datadir}/dbus-1/services/%{app_id}.service
%{_datadir}/icons/hicolor/*/apps/%{app_id}.png
%{_datadir}/icons/hicolor/symbolic/apps/%{app_id}-*.svg
%{_metainfodir}/%{app_id}.metainfo.xml

%changelog
* Wed Dec 30 2026 Codex <codex@openai.com> - 7.2.9-2
- Backport the tg_owt certificate expiry fix for OpenSSL 4.

* Tue Dec 29 2026 Codex <codex@openai.com> - 7.2.9-1
- Package AyuGram Desktop for Fedora with system ICU, ada, tde2e and tlottie.
