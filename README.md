# asusctl for Fedora

RPM packaging for [OpenGamingCollective/asusctl 6.5.0](https://github.com/OpenGamingCollective/asusctl/releases/tag/6.5.0) on Fedora 44, Fedora 45 and Rawhide (x86_64).

| Package | Contents |
| --- | --- |
| `asusctl` | Command-line tools, asusd, the shutdown helper, systemd units, D-Bus policy and udev rules |
| `asusctl-rog-gui` | ROG Control Center for Wayland and X11, tray integration and translations |

Installing the GUI pulls in the matching version of the base package. On supported ASUS laptops, the upstream udev rule starts the services when the asus-nb-wmi driver appears.

## Building from Git

Use Copr's **SCM** source type with the **make srpm** method, branch `main`, repository root and spec file `asusctl.spec`. The intended project is [vertigo-red/packages](https://copr.fedorainfracloud.org/coprs/vertigo-red/packages/).

On a Fedora host with Mock and the source preparation tools installed, run the following from the repository root.

```sh
make -f .copr/Makefile srpm outdir="$PWD/srpms"
for release in 44 45 rawhide; do
    mock -r "fedora-$release-x86_64" --rebuild srpms/asusctl-*.src.rpm
done
```

Only source preparation needs network access. The Makefile checks the upstream archive against `.copr/sources.sha256`. It downloads the crates listed in `.copr/crates.list` and verifies each archive against the upstream lockfile. No archives are stored in Git.

The binary build uses Fedora's Rust toolchain, native libraries and packaged crate sources. It combines the system registry with the verified fallbacks in a private build directory. Cargo resolves the Fedora-patched dependencies offline, then builds and tests with the resulting lockfile frozen.

## Updating

Check the release commit and source checksum together. Review the system crate requirements and the fallback list against all three Fedora branches. Check the compatibility edits in `crates.py` and the installed translation paths whenever Cargo or Slint changes.
