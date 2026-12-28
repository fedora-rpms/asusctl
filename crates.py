"""Fetch Cargo.lock fallbacks and combine them with Fedora's crate sources."""

from concurrent.futures import ThreadPoolExecutor
from hashlib import sha256
import json
from pathlib import Path
import shutil
import subprocess
import sys
import tarfile
import tomllib

VENDOR = Path("vendor")
CRATES = Path("crates")


def locked():
    with Path("Cargo.lock").open("rb") as stream:
        return {f"{p['name']}-{p['version']}": p for p in tomllib.load(stream)["package"]
                if p.get("source") == "registry+https://github.com/rust-lang/crates.io-index"}


def verify(archive, package):
    if sha256(archive.read_bytes()).hexdigest() != package["checksum"]:
        raise ValueError(f"{archive} does not match upstream Cargo.lock")


def fetch(manifest):
    packages = locked()
    CRATES.mkdir()

    def download(key):
        package = packages[key]
        path = CRATES / f"{key}.crate"
        url = f"https://static.crates.io/crates/{package['name']}/{path.name}"
        subprocess.run(["curl", "-fsSL", "--retry", "4", "--connect-timeout", "20",
                        "--max-time", "180", "-o", path, url], check=True)
        verify(path, package)

    with ThreadPoolExecutor(max_workers=8) as pool:
        list(pool.map(download, manifest.read_text().split()))


# Cargo resolves dependencies for all platforms even in a Linux-only build.
# Only remove known foreign targets. Keep mixed Linux predicates intact.
FOREIGN = {
    'cfg(windows)', 'cfg(target_os="windows")', 'cfg(target_family="windows")',
    'cfg(target_arch="wasm32")', 'cfg(target_arch="wasm64")', 'cfg(target_family="wasm")',
    'cfg(target_os="macos")', 'cfg(target_os="ios")', 'cfg(target_vendor="apple")',
    'cfg(target_os="android")', 'cfg(target_os="redox")', 'aarch64-apple-ios-sim',
    'wasm32-unknown-unknown', 'cfg(any(target_os="macos",target_family="windows"))',
    'cfg(any(target_os="macos",target_os="ios"))',
    'cfg(all(target_vendor="apple",not(target_os="macos")))',
}


def linux_manifest(path):
    import tomlkit

    doc = tomlkit.parse(path.read_text())
    targets = doc.get("target", {})
    removed = set()
    for target in list(targets):
        if target.replace(" ", "") in FOREIGN:
            removed.update(targets.pop(target).get("dependencies", {}))
    # Cargo locks optional backends referenced by weak feature edges.
    # This package uses Winit with FemtoVG on both Wayland and X11.
    unused = {"i-slint-backend-linuxkms", "i-slint-renderer-skia",
              "i-slint-renderer-software", "softbuffer", "grid"}
    for table in (doc, *targets.values()):
        deps = table.get("dependencies", {})
        for name in unused.intersection(deps):
            if deps[name].get("optional"):
                del deps[name]
                removed.add(name)
    if not removed:
        return
    for table in (doc, *targets.values()):
        removed.difference_update(table.get("dependencies", {}))
    for feature, items in doc.get("features", {}).items():
        # Fedora's chrono has no WebAssembly bindings.
        doc["features"][feature] = [
            item for item in items if item != "chrono/wasmbind"
            and item.removeprefix("dep:").split("/")[0].rstrip("?") not in removed
        ]
    # Slint's selector requests this feature even on Linux.
    if doc["package"]["name"] == "i-slint-backend-winit":
        doc["features"]["muda"] = []
    path.write_text(tomlkit.dumps(doc))


def symlink(src, dest):
    Path(dest).symlink_to(src)


def system_crate(crate):
    dest = VENDOR / crate.name
    if dest.exists():
        raise ValueError(f"Remove redundant fallback {crate.name} from .copr/crates.list")
    # Minimal buildroots can omit README files used only for Rust API docs.
    lib = crate / "src/lib.rs"
    missing = [name for name in ("README.md", "readme.md")
               if not (crate / name).exists() and lib.is_file() and name in lib.read_text()]
    fix_glyph = crate.name == "ab_glyph-0.2.32"
    if not missing and not fix_glyph:
        dest.symlink_to(crate, target_is_directory=True)
        return
    shutil.copytree(crate, dest, copy_function=symlink)
    for name in missing:
        (dest / name).touch()
    if fix_glyph:
        # Backport ab_glyph 0.2.33's accessors for owned_ttf_parser 0.25.3.
        # Replace the local symlink without changing the installed crate.
        path = dest / "src/ttfp.rs"
        code = path.read_text().replace("self.0.face.as_slice()", "self.0.face().as_slice()")
        code = code.replace("self.0.face.into_vec()", "self.0.into_face().into_vec()")
        path.unlink()
        path.write_text(code)


def prepare(registry):
    packages = locked()
    VENDOR.mkdir()
    downloaded = []
    for archive in sorted(CRATES.glob("*.crate")):
        key = archive.stem
        package = packages[key]
        verify(archive, package)
        downloaded.append(f"{package['name']} v{package['version']}\n")
        with tarfile.open(archive) as source:
            if any(Path(m.name).parts[0] != key for m in source):
                raise ValueError(f"Unexpected archive layout in {archive}")
            source.extractall(VENDOR, filter="data")
        crate = VENDOR / key
        linux_manifest(crate / "Cargo.toml")
        (crate / ".cargo-checksum.json").write_text(json.dumps({
            "files": {}, "package": package["checksum"],
        }))
    Path("downloaded.txt").write_text("".join(downloaded))
    for crate in registry.iterdir():
        if (crate / "Cargo.toml").is_file():
            system_crate(crate)


if __name__ == "__main__":
    action, arg = sys.argv[1:]
    {"fetch": fetch, "prepare": prepare}[action](Path(arg))
