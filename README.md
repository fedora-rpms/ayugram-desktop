# AyuGram Desktop for Fedora

RPM packaging for [AyuGram Desktop 7.6.0](https://github.com/AyuGram/AyuGramDesktop/releases/tag/v7.6.0).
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
sudo dnf install make rpm-build python3 /usr/bin/curl cargo rust patch tar zstd
make -f .copr/Makefile srpm spec=ayugram-desktop.spec outdir="$PWD/srpm"
```

## Source preparation

The Makefile reads the version from the spec and runs `download-sources.py`.
The [manifest](sources-7.6.0.json) pins the full AyuGram release, WebRTC,
SFrame, Rust sources and the upstream wallet patch by SHA-256. The script
removes unused libraries and binaries, then creates two archives for the
SRPM. Do not commit generated archives or a Cargo vendor directory.

The build uses system Qt 6 (including Qt XML), ICU, libyuv, dav1d, ada and
tde2e. WebRTC checks for Abseil >= 20260107 and libSRTP >= 2.8.0 and uses
its pinned sources when the installed versions are older.
The build links tlottie, wallet-engine, TinyASR, TinyLID, tmath and tmarkdown
as one static library so that the client has a single Rust runtime.
The matching widget helper lives under `%{_libexecdir}/AyuGramDesktop/`
to allow installation alongside Telegram Desktop.

When updating, compare [the upstream build recipe](https://github.com/AyuGram/AyuGramDesktop/blob/v7.6.0/Telegram/build/prepare/prepare.py)
with the source manifest and the two Fedora lockfiles. The widget lockfile
ships in the full release. The source preparation step checks all three
dependency graphs with an empty offline Cargo cache before packaging.
