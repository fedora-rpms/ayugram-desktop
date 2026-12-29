# AyuGram Desktop for Fedora

RPM packaging for [AyuGram Desktop 7.2.9](https://github.com/AyuGram/AyuGramDesktop/releases/tag/v7.2.9).
Targets Fedora 44, Fedora 45 and Rawhide on x86_64 with Fedora updates enabled.

## Copr SCM settings

| Field | Value |
| --- | --- |
| Type | Git |
| Clone URL | `https://github.com/fedora-rpms/ayugram-desktop.git` |
| Committish | `main` |
| Subdirectory | Leave empty |
| Spec File | `ayugram-desktop.spec` |
| SRPM build method | `make srpm` |

Only the [SRPM preparation step](https://docs.copr.fedorainfracloud.org/user_documentation.html#make-srpm)
needs network access. Keep network access disabled for the binary RPM build.
The client installs as `/usr/bin/AyuGram` with the desktop and D-Bus ID
`com.ayugram.desktop`. Updates are handled by the package manager.

## Build the source RPM locally on Fedora

```bash
sudo dnf install make rpm-build /usr/bin/curl /usr/bin/sha256sum
make -f .copr/Makefile srpm spec=ayugram-desktop.spec outdir="$PWD/srpm"
```

The Makefile reads the expanded source URLs from the spec. It downloads the
full release archive with submodules and the exact `desktop-app/tg_owt`
revision used by AyuGram. Both archives are checked against
`upstream-sources.sha256` before SRPM creation and again during RPM preparation.

## Dependencies and updates

Fedora supplies Qt 6, KF6, FFmpeg Free, ICU, ada, tde2e, tlottie, libdispatch,
Abseil, libyuv, libSRTP and CRC32C. In particular, `tlottie-devel` comes from
the updates repository on Fedora 44 and 45. The system library provides the
BGRA renderer required by this release. No Cargo downloads are needed.

The build uses a private static WebRTC library. Its CMake targets are read
directly from the build directory. The release includes the patched cmark-gfm
parser, the MicroTeX renderer and fonts, and other client-specific sources
listed under `Provides: bundled(...)` in the spec.

When updating, check the [upstream build recipe](https://github.com/AyuGram/AyuGramDesktop/blob/v7.2.9/Telegram/build/prepare/prepare.py),
refresh the archive checksums and recheck the system library APIs. Drop the
[GCC 16 fix](https://github.com/desktop-app/tg_owt/commit/9826d0e27894a575a63d4b15b2acf8e749e3da67)
once the pinned WebRTC revision includes it. The GSL and libyuv changes and
desktop integration are based on the [Tumbleweed package](https://src.opensuse.org/Vertigo.Red/ayugram-desktop).
