# The combined WebRTC and Qt link can exhaust a Copr builder with GCC LTO.
%global _lto_cflags %{nil}
%global app_id com.ayugram.desktop

Name:           ayugram-desktop
Version:        7.6.0
Release:        3%{?dist}
Summary:        Telegram desktop client with additional customization and privacy options

# See LEGAL for the OpenSSL linking exception and the tmath font
# notices for the DoubleStroke and Computer Modern terms.
License:        GPL-3.0-or-later AND Apache-2.0 AND BSD-2-Clause AND BSD-3-Clause AND Knuth-CTAN AND LGPL-2.1-or-later AND LGPL-3.0-only AND MIT AND MPL-2.0 AND OFL-1.1 AND Unicode-3.0 AND LicenseRef-DoubleStroke AND LicenseRef-Fedora-Public-Domain
URL:            https://github.com/AyuGram/AyuGramDesktop
# The SRPM builder verifies the release and dependencies against Source2.
Source0:        AyuGramDesktop-%{version}-full.tar.zst
Source1:        %{name}-%{version}-build-deps.tar.zst
Source2:        sources-%{version}.json

# Keep libyuv and the ICU regex implementation system-provided.
Patch0:         tg-owt-system-libyuv.patch
Patch1:         ayugram-system-icu.patch
# Install and locate the matching helper alongside a separate Telegram RPM.
Patch2:         ayugram-widget-helper.patch
# Avoid GCC 16 vector resize diagnostics in the pinned SFrame sources.
Patch3:         sframe-gcc16-vector-operations.patch
# Abseil before 20260817 requires an lvalue destination for c_fill.
Patch4:         tg-owt-vp9-absl-span.patch

ExclusiveArch:  x86_64
BuildRequires:  binutils
BuildRequires:  boost-devel
BuildRequires:  cargo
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
BuildRequires:  rust >= 1.96.1
BuildRequires:  zstd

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
BuildRequires:  pkgconfig(glibmm-2.68) >= 2.77.0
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
BuildRequires:  pkgconfig(wayland-client)
BuildRequires:  pkgconfig(xcb)
BuildRequires:  pkgconfig(xkbcommon)
BuildRequires:  pkgconfig(xkbcommon-x11)
BuildRequires:  pkgconfig(zlib)

# Fedora's FFmpeg and noopenh264 development packages suffice for WebRTC.
# Use system Abseil and SRTP when they meet the WebRTC minimums.
BuildRequires:  cmake(absl)
BuildRequires:  ffmpeg-free-devel
BuildRequires:  pkgconfig(dav1d)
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
BuildRequires:  pkgconfig(opus) >= 1.5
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

# The release needs one Rust static library shared by all six modules.
Provides:       bundled(cld3)
Provides:       bundled(cppgir) = 2.0.0
Provides:       bundled(libprisma)
Provides:       bundled(nova-safe)
Provides:       bundled(pffft)
Provides:       bundled(sframe) = 0~git6a37f061
Provides:       bundled(tdesktop-rust) = %{version}
Provides:       bundled(tg_owt) = 0~git6ead2b16
Provides:       bundled(tgcalls)
Provides:       bundled(tinyasr) = 0.1.0
Provides:       bundled(tinylid) = 0.1.0
Provides:       bundled(tlottie) = 1.0.6
Provides:       bundled(tmarkdown) = 0.1.0
Provides:       bundled(tmath) = 0.1.0
Provides:       bundled(crate(regress)) = 0.12.0~git7c02c03a
Provides:       bundled(twidget)
Provides:       bundled(wallet-engine) = 0.0.7
Provides:       bundled(widget-sandbox)
Provides:       bundled(zxcvbn-c)

%description
AyuGram Desktop is a third-party Telegram client with customizable
chat appearance, local message history and controls for read receipts
and online status.

%prep
%autosetup -n AyuGramDesktop-%{version}-full -p1 -a 1

# Both WebRTC and tgcalls include libyuv relative to the WebRTC root.
owt=Telegram/ThirdParty/tg_owt
mkdir -p "$owt/src/third_party/libyuv/include"
ln -s "%{_includedir}/libyuv.h" "%{_includedir}/libyuv" "$owt/src/third_party/libyuv/include/"

for component in cmake/external/glib/cppgir Telegram/ThirdParty/{cld3,libprisma,tg_owt,tgcalls,xdg-desktop-portal,zxcvbn}; do
    dest="licenses-third-party/${component##*/}"
    mkdir -p "$dest"
    for notice in "$component"/{LICENSE*,COPYING*,NOTICE*}; do
        if test -f "$notice"; then
            cp -p "$notice" "$dest/"
        fi
    done
done
install -Dm 0644 "$owt/src/third_party/sframe/src/LICENSE" licenses-third-party/sframe/LICENSE
(cd "$owt" && find src -name LICENSE -type f -exec cp --parents -p {} "$OLDPWD/licenses-third-party/tg_owt/" \;)

%build
%constrain_build -m 2800
export CARGO_HOME="$PWD/.cargo"
export CARGO_NET_OFFLINE=true
export CARGO_BUILD_JOBS=%{_smp_build_ncpus}
export CARGO_TARGET_DIR="$PWD/rust-target"
export CARGO_PROFILE_RELEASE_LTO=false

deps="$PWD/deps"
rust="$PWD/tdesktop-rust"

# The Rust modules share one statically linked runtime. UniFFI reads the
# corresponding cdylib at build time to generate the wallet C++ bindings.
cargo rustc --manifest-path "$rust/tdesktop_rust/Cargo.toml" --locked --offline \
    --release --lib --crate-type staticlib --crate-type cdylib
install -Dm 0644 "$CARGO_TARGET_DIR/release/libtdesktop_rust.a" "$deps/lib/libtdesktop_rust.a"
for module in tlottie tinyasr tinylid tmath tmarkdown; do
    install -Dm 0644 "$rust/$module/include/$module.h" "$deps/include/$module/$module.h"
done
cp -a "$rust/tmath/replay/." "$deps/include/tmath/"
install -d "$deps/include/wallet_engine"
(
    cd "$rust/tdesktop_rust"
    cargo run --manifest-path ../wallet-engine/bindgen/cpp/bindgen/Cargo.toml \
        --locked --offline --release -- --library --out-dir "$deps/include/wallet_engine" \
        "$CARGO_TARGET_DIR/release/libtdesktop_rust.so"
)
# The CMake widget target manages its own target directory.
unset CARGO_TARGET_DIR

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
    -DCMAKE_PREFIX_PATH="$deps" \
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

# CMake builds the widget helper in a separate Cargo workspace.
export CARGO_PROFILE_RELEASE_DEBUG=1
%cmake_build

%install
%cmake_install

# Check both ELF files before RPM splits off the debug information.
for binary in "%{buildroot}%{_bindir}/AyuGram" \
              "%{buildroot}%{_libexecdir}/AyuGramDesktop/TelegramWidgetHelper"; do
    if ! readelf -SW "$binary" | awk '
        / \.debug_info / { info = 1 }
        / \.debug_line / { lines = 1 }
        END { exit !(info && lines) }
    '; then
        echo "Missing DWARF information or line tables in $binary" >&2
        exit 1
    fi
done

# With the updater disabled InstallLauncher() already skips per-user
# launchers. Keep the URL handler and Quit action intact.
sed -i 's/^Exec=env DESKTOPINTEGRATION=1 AyuGram /Exec=AyuGram /' \
    "%{buildroot}%{_datadir}/applications/%{app_id}.desktop"
hardlink -t "%{buildroot}%{_datadir}/icons/hicolor"

%check
test -x "%{buildroot}%{_libexecdir}/AyuGramDesktop/TelegramWidgetHelper"
test -x "%{buildroot}%{_bindir}/AyuGram"
desktop="%{buildroot}%{_datadir}/applications/%{app_id}.desktop"
desktop-file-validate "$desktop"
grep -Fx 'Exec=AyuGram -- %%U' "$desktop"
grep -Fx 'Exec=AyuGram -quit' "$desktop"
grep -Fx 'Exec=%{_bindir}/AyuGram' "%{buildroot}%{_datadir}/dbus-1/services/%{app_id}.service"
appstream-util validate-relax --nonet "%{buildroot}%{_metainfodir}/%{app_id}.metainfo.xml"

%files
%doc README.md README-RU.md changelog.txt
%license LICENSE LEGAL licenses-third-party licenses-rust
%{_bindir}/AyuGram
%dir %{_libexecdir}/AyuGramDesktop
%{_libexecdir}/AyuGramDesktop/TelegramWidgetHelper
%{_datadir}/applications/%{app_id}.desktop
%{_datadir}/dbus-1/services/%{app_id}.service
%{_datadir}/icons/hicolor/*/apps/%{app_id}.png
%{_datadir}/icons/hicolor/symbolic/apps/%{app_id}-*.svg
%{_metainfodir}/%{app_id}.metainfo.xml

%changelog
* Fri Jan 01 2027 Codex <codex@openai.com> - 7.6.0-3
- Request Rust debug information for the widget helper and verify DWARF
  sections in both executables before RPM extracts the debug symbols.

* Thu Dec 31 2026 Codex <codex@openai.com> - 7.6.0-2
- Fix VP9 frame buffer initialization with system Abseil 20260526.

* Thu Dec 31 2026 Codex <codex@openai.com> - 7.6.0-1
- Update AyuGram Desktop to 7.6.0 and refresh WebRTC and SFrame.
- Prepare locked Rust sources in the SRPM and build the widget helper offline.
- Install the helper in a private directory to coexist with Telegram Desktop.

* Wed Dec 30 2026 Codex <codex@openai.com> - 7.2.9-2
- Backport the tg_owt certificate expiry fix for OpenSSL 4.

* Tue Dec 29 2026 Codex <codex@openai.com> - 7.2.9-1
- Package AyuGram Desktop for Fedora with system ICU, ada, tde2e and tlottie.
