%global commit ec09e7629da3e4081d9c342e7f323e30158cccfd
%global appid org.opengamingcollective.rog-control-center
%global units asusd.service asus-shutdown.service
# Bound peak memory for Slint's generated Rust and retain line tables.
%global rustflags_debuginfo 1
%global rustflags_codegen_units 16

Name:           asusctl
Version:        6.5.0
Release:        1%{?dist}
Summary:        ASUS notebook control daemon and command-line tools
# MPL-2.0 for asusctl, plus statically linked Rust dependencies.
License:        MPL-2.0 AND MIT AND BSD-3-Clause AND ISC AND Unicode-3.0 AND Zlib
URL:            https://github.com/OpenGamingCollective/asusctl
Source0:        %{url}/archive/%{commit}.tar.gz#/%{name}-%{version}.tar.gz
# Unmodified crates selected in .copr/crates.list, verified against Cargo.lock.
Source1:        asusctl-crates.tar.gz
Source2:        crates.py
ExclusiveArch:  x86_64

BuildRequires:  cargo-rpm-macros >= 25
BuildRequires:  cargo
BuildRequires:  rust >= 1.93
BuildRequires:  gcc
BuildRequires:  make
BuildRequires:  python3-tomlkit
BuildRequires:  desktop-file-utils
BuildRequires:  gettext
BuildRequires:  systemd-rpm-macros
BuildRequires:  pkgconfig(fontconfig)
BuildRequires:  pkgconfig(libudev)
BuildRequires:  pkgconfig(libusb-1.0)
BuildRequires:  pkgconfig(wayland-client)
BuildRequires:  pkgconfig(xkbcommon)
BuildRequires:  pkgconfig(xkbcommon-x11)
BuildRequires:  pkgconfig(x11)
BuildRequires:  pkgconfig(xcb)
BuildRequires:  pkgconfig(egl)
BuildRequires:  pkgconfig(gl)
BuildRequires:  abattis-cantarell-fonts

# System crates at the boundary of the workspace and the external sources.
# Include optional dependencies enabled by Slint's Winit and FemtoVG backends.
BuildRequires:  (crate(ab_glyph) >= 0.2.32 with crate(ab_glyph) < 0.3.0~)
BuildRequires:  (crate(ahash) >= 0.8.12 with crate(ahash) < 0.9.0~)
BuildRequires:  (crate(annotate-snippets) >= 0.12.16 with crate(annotate-snippets) < 0.13.0~)
BuildRequires:  (crate(anstream) >= 1.0.0 with crate(anstream) < 2.0.0~)
BuildRequires:  (crate(anstyle-query) >= 1.1.5 with crate(anstyle-query) < 2.0.0~)
BuildRequires:  (crate(arrayref) >= 0.3.9 with crate(arrayref) < 0.4.0~)
BuildRequires:  (crate(arrayvec) >= 0.7.8 with crate(arrayvec) < 0.8.0~)
BuildRequires:  (crate(as-raw-xcb-connection) >= 1.0.1 with crate(as-raw-xcb-connection) < 2.0.0~)
BuildRequires:  (crate(ashpd) >= 0.13.13 with crate(ashpd) < 0.14.0~)
BuildRequires:  (crate(async-executor) >= 1.14.0 with crate(async-executor) < 2.0.0~)
BuildRequires:  (crate(async-io) >= 2.6.0 with crate(async-io) < 3.0.0~)
BuildRequires:  (crate(async-lock) >= 3.4.2 with crate(async-lock) < 4.0.0~)
BuildRequires:  (crate(async-process) >= 2.5.0 with crate(async-process) < 3.0.0~)
BuildRequires:  (crate(auto_enums) >= 0.8.10 with crate(auto_enums) < 0.9.0~)
BuildRequires:  (crate(base64) >= 0.22.1 with crate(base64) < 0.23.0~)
BuildRequires:  (crate(bincode) >= 2.0.1 with crate(bincode) < 3.0.0~)
BuildRequires:  (crate(bitflags) >= 2.13.1 with crate(bitflags) < 3.0.0~)
BuildRequires:  (crate(blocking) >= 1.6.2 with crate(blocking) < 2.0.0~)
BuildRequires:  (crate(bytemuck/derive) >= 1.25.2 with crate(bytemuck/derive) < 2.0.0~)
BuildRequires:  (crate(bytes) >= 1.12.1 with crate(bytes) < 2.0.0~)
BuildRequires:  (crate(calloop) >= 0.13.0 with crate(calloop) < 0.14.0~)
BuildRequires:  (crate(cc) >= 1.4.4 with crate(cc) < 2.0.0~)
BuildRequires:  (crate(cfg-if) >= 1.0.4 with crate(cfg-if) < 2.0.0~)
BuildRequires:  (crate(cfg_aliases) >= 0.2.2 with crate(cfg_aliases) < 0.3.0~)
BuildRequires:  (crate(chrono) >= 0.4.45 with crate(chrono) < 0.5.0~)
BuildRequires:  (crate(clru) >= 0.6.3 with crate(clru) < 0.7.0~)
BuildRequires:  (crate(color_quant) >= 1.1.0 with crate(color_quant) < 2.0.0~)
BuildRequires:  (crate(convert_case) >= 0.10.0 with crate(convert_case) < 0.11.0~)
BuildRequires:  (crate(copypasta) >= 0.10.2 with crate(copypasta) < 0.11.0~)
BuildRequires:  (crate(core_maths) >= 0.1.1 with crate(core_maths) < 0.2.0~)
BuildRequires:  (crate(countme) >= 3.0.1 with crate(countme) < 4.0.0~)
BuildRequires:  (crate(critical-section) >= 1.2.0 with crate(critical-section) < 2.0.0~)
BuildRequires:  (crate(darling) >= 0.20.11 with crate(darling) < 0.21.0~)
BuildRequires:  (crate(data-url) >= 0.3.2 with crate(data-url) < 0.4.0~)
BuildRequires:  (crate(derive_more) >= 2.1.1 with crate(derive_more) < 3.0.0~)
BuildRequires:  (crate(dirs) >= 6.0.0 with crate(dirs) < 7.0.0~)
BuildRequires:  (crate(dpi) >= 0.1.2 with crate(dpi) < 0.2.0~)
BuildRequires:  (crate(env_logger) >= 0.11.11 with crate(env_logger) < 0.12.0~)
BuildRequires:  (crate(euclid) >= 0.22.14 with crate(euclid) < 0.23.0~)
BuildRequires:  (crate(exr) >= 1.74.0 with crate(exr) < 2.0.0~)
BuildRequires:  (crate(fastrand) >= 2.5.0 with crate(fastrand) < 3.0.0~)
BuildRequires:  (crate(fax) >= 0.2.7 with crate(fax) < 0.3.0~)
BuildRequires:  (crate(field-offset) >= 0.3.6 with crate(field-offset) < 0.4.0~)
BuildRequires:  (crate(flate2) >= 1.1.9 with crate(flate2) < 2.0.0~)
BuildRequires:  (crate(float-cmp) >= 0.9.0 with crate(float-cmp) < 0.10.0~)
BuildRequires:  (crate(fnv) >= 1.0.7 with crate(fnv) < 2.0.0~)
BuildRequires:  (crate(futures) >= 0.3.34 with crate(futures) < 0.4.0~)
BuildRequires:  (crate(futures-channel) >= 0.3.34 with crate(futures-channel) < 0.4.0~)
BuildRequires:  (crate(futures-executor) >= 0.3.34 with crate(futures-executor) < 0.4.0~)
BuildRequires:  (crate(futures-lite) >= 2.6.1 with crate(futures-lite) < 3.0.0~)
BuildRequires:  (crate(futures-util) >= 0.3.34 with crate(futures-util) < 0.4.0~)
BuildRequires:  (crate(getopts) >= 0.2.24 with crate(getopts) < 0.3.0~)
BuildRequires:  (crate(getrandom) >= 0.3.4 with crate(getrandom) < 0.4.0~)
BuildRequires:  (crate(getrandom) >= 0.4.3 with crate(getrandom) < 0.5.0~)
BuildRequires:  (crate(gettext-rs) >= 0.7.7 with crate(gettext-rs) < 0.8.0~)
BuildRequires:  (crate(gif) >= 0.14.2 with crate(gif) < 0.15.0~)
BuildRequires:  (crate(glutin) >= 0.32.3 with crate(glutin) < 0.33.0~)
BuildRequires:  (crate(glutin_egl_sys) >= 0.7.1 with crate(glutin_egl_sys) < 0.8.0~)
BuildRequires:  (crate(glutin_glx_sys) >= 0.6.1 with crate(glutin_glx_sys) < 0.7.0~)
BuildRequires:  (crate(hashbrown) >= 0.14.5 with crate(hashbrown) < 0.15.0~)
BuildRequires:  (crate(hashbrown) >= 0.16.1 with crate(hashbrown) < 0.17.0~)
BuildRequires:  (crate(hashbrown) >= 0.17.1 with crate(hashbrown) < 0.18.0~)
BuildRequires:  (crate(heck) >= 0.5.0 with crate(heck) < 0.6.0~)
BuildRequires:  (crate(iana-time-zone) >= 0.1.65 with crate(iana-time-zone) < 0.2.0~)
BuildRequires:  (crate(icu_decimal) >= 2.3.0 with crate(icu_decimal) < 3.0.0~)
BuildRequires:  (crate(icu_decimal_data) >= 2.3.0 with crate(icu_decimal_data) < 3.0.0~)
BuildRequires:  (crate(icu_locale_core) >= 2.3.0 with crate(icu_locale_core) < 3.0.0~)
BuildRequires:  (crate(icu_locale_fallback) >= 2.3.0 with crate(icu_locale_fallback) < 3.0.0~)
BuildRequires:  (crate(icu_locale_fallback_data) >= 2.3.0 with crate(icu_locale_fallback_data) < 3.0.0~)
BuildRequires:  (crate(icu_normalizer) >= 2.3.0 with crate(icu_normalizer) < 3.0.0~)
BuildRequires:  (crate(icu_plurals) >= 2.3.0 with crate(icu_plurals) < 3.0.0~)
BuildRequires:  (crate(icu_plurals_data) >= 2.3.0 with crate(icu_plurals_data) < 3.0.0~)
BuildRequires:  (crate(icu_properties) >= 2.3.0 with crate(icu_properties) < 3.0.0~)
BuildRequires:  (crate(icu_provider) >= 2.3.1 with crate(icu_provider) < 3.0.0~)
BuildRequires:  (crate(icu_segmenter) >= 2.3.0 with crate(icu_segmenter) < 3.0.0~)
BuildRequires:  (crate(icu_segmenter_data) >= 2.3.0 with crate(icu_segmenter_data) < 3.0.0~)
BuildRequires:  (crate(image) >= 0.25.10 with crate(image) < 0.26.0~)
BuildRequires:  (crate(image-webp) >= 0.2.4 with crate(image-webp) < 0.3.0~)
BuildRequires:  (crate(imgref) >= 1.12.2 with crate(imgref) < 2.0.0~)
BuildRequires:  (crate(indexmap) >= 2.14.0 with crate(indexmap) < 3.0.0~)
BuildRequires:  (crate(inotify-sys) >= 0.1.8 with crate(inotify-sys) < 0.2.0~)
BuildRequires:  (crate(itertools) >= 0.14.0 with crate(itertools) < 0.15.0~)
BuildRequires:  (crate(lazy_static) >= 1.5.0 with crate(lazy_static) < 2.0.0~)
BuildRequires:  (crate(libc) >= 0.2.189 with crate(libc) < 0.3.0~)
BuildRequires:  (crate(libloading) >= 0.8.9 with crate(libloading) < 0.9.0~)
BuildRequires:  (crate(linked-hash-map) >= 0.5.6 with crate(linked-hash-map) < 0.6.0~)
BuildRequires:  (crate(log) >= 0.4.34 with crate(log) < 0.5.0~)
BuildRequires:  (crate(memchr) >= 2.8.3 with crate(memchr) < 3.0.0~)
BuildRequires:  (crate(memmap2) >= 0.9.11 with crate(memmap2) < 0.10.0~)
BuildRequires:  (crate(miniz_oxide) >= 0.9.1 with crate(miniz_oxide) < 0.10.0~)
BuildRequires:  (crate(mio) >= 1.2.3 with crate(mio) < 2.0.0~)
BuildRequires:  (crate(natord) >= 1.0.9 with crate(natord) < 2.0.0~)
BuildRequires:  (crate(nom) >= 8.0.0 with crate(nom) < 9.0.0~)
BuildRequires:  (crate(num-traits) >= 0.2.19 with crate(num-traits) < 0.3.0~)
BuildRequires:  (crate(num_enum) >= 0.7.6 with crate(num_enum) < 0.8.0~)
BuildRequires:  (crate(once_cell) >= 1.21.4 with crate(once_cell) < 2.0.0~)
BuildRequires:  (crate(owned_ttf_parser) >= 0.25.3 with crate(owned_ttf_parser) < 0.26.0~)
BuildRequires:  (crate(pastey) >= 0.2.3 with crate(pastey) < 0.3.0~)
BuildRequires:  (crate(pico-args) >= 0.5.0 with crate(pico-args) < 0.6.0~)
BuildRequires:  (crate(pin-project) >= 1.1.13 with crate(pin-project) < 2.0.0~)
BuildRequires:  (crate(pin-project-lite) >= 0.2.17 with crate(pin-project-lite) < 0.3.0~)
BuildRequires:  (crate(pkg-config) >= 0.3.34 with crate(pkg-config) < 0.4.0~)
BuildRequires:  (crate(png) >= 0.18.1 with crate(png) < 0.19.0~)
BuildRequires:  (crate(portable-atomic) >= 1.15.0 with crate(portable-atomic) < 2.0.0~)
BuildRequires:  (crate(proc-macro2) >= 1.0.107 with crate(proc-macro2) < 2.0.0~)
BuildRequires:  (crate(pulldown-cmark) >= 0.13.4 with crate(pulldown-cmark) < 0.14.0~)
BuildRequires:  (crate(pulldown-cmark-escape) >= 0.11.0 with crate(pulldown-cmark-escape) < 0.12.0~)
BuildRequires:  (crate(qoi) >= 0.4.1 with crate(qoi) < 0.5.0~)
BuildRequires:  (crate(quote) >= 1.0.47 with crate(quote) < 2.0.0~)
BuildRequires:  (crate(ravif) >= 0.13.0 with crate(ravif) < 0.14.0~)
BuildRequires:  (crate(raw-window-handle) >= 0.6.2 with crate(raw-window-handle) < 0.7.0~)
BuildRequires:  (crate(rayon) >= 1.12.0 with crate(rayon) < 2.0.0~)
BuildRequires:  (crate(regex) >= 1.13.1 with crate(regex) < 2.0.0~)
BuildRequires:  (crate(rgb) >= 0.8.53 with crate(rgb) < 0.9.0~)
BuildRequires:  (crate(ron) >= 0.12.2 with crate(ron) < 0.13.0~)
BuildRequires:  (crate(roxmltree) >= 0.21.1 with crate(roxmltree) < 0.22.0~)
BuildRequires:  (crate(rusb) >= 0.9.4 with crate(rusb) < 0.10.0~)
BuildRequires:  (crate(rustc-hash) >= 1.1.0 with crate(rustc-hash) < 2.0.0~)
BuildRequires:  (crate(rustix) >= 1.1.4 with crate(rustix) < 2.0.0~)
BuildRequires:  (crate(rustversion) >= 1.0.23 with crate(rustversion) < 2.0.0~)
BuildRequires:  (crate(scopeguard) >= 1.2.0 with crate(scopeguard) < 2.0.0~)
BuildRequires:  (crate(sctk-adwaita/ab_glyph) >= 0.10.1 with crate(sctk-adwaita/ab_glyph) < 0.11.0~)
BuildRequires:  (crate(serde) >= 1.0.229 with crate(serde) < 2.0.0~)
BuildRequires:  (crate(serde_core) >= 1.0.229 with crate(serde_core) < 2.0.0~)
BuildRequires:  (crate(serde_json) >= 1.0.151 with crate(serde_json) < 2.0.0~)
BuildRequires:  (crate(simd-adler32) >= 0.3.10 with crate(simd-adler32) < 0.4.0~)
BuildRequires:  (crate(siphasher) >= 1.0.3 with crate(siphasher) < 2.0.0~)
BuildRequires:  (crate(slab) >= 0.4.12 with crate(slab) < 0.5.0~)
BuildRequires:  (crate(slotmap) >= 1.1.1 with crate(slotmap) < 2.0.0~)
BuildRequires:  (crate(smallvec) >= 1.15.2 with crate(smallvec) < 2.0.0~)
BuildRequires:  (crate(smithay-clipboard) >= 0.7.2 with crate(smithay-clipboard) < 0.8.0~)
BuildRequires:  (crate(smol_str) >= 0.2.2 with crate(smol_str) < 0.3.0~)
BuildRequires:  (crate(smol_str) >= 0.3.6 with crate(smol_str) < 0.4.0~)
BuildRequires:  (crate(snafu) >= 0.8.9 with crate(snafu) < 0.9.0~)
BuildRequires:  (crate(socket2) >= 0.6.5 with crate(socket2) < 0.7.0~)
BuildRequires:  (crate(spin_on) >= 0.1.1 with crate(spin_on) < 0.2.0~)
BuildRequires:  (crate(stable_deref_trait) >= 1.2.1 with crate(stable_deref_trait) < 2.0.0~)
BuildRequires:  (crate(static_assertions) >= 1.1.0 with crate(static_assertions) < 2.0.0~)
BuildRequires:  (crate(strict-num) >= 0.1.1 with crate(strict-num) < 0.2.0~)
BuildRequires:  (crate(strsim) >= 0.11.1 with crate(strsim) < 0.12.0~)
BuildRequires:  (crate(strum) >= 0.28.0 with crate(strum) < 0.29.0~)
BuildRequires:  (crate(strum_macros) >= 0.28.0 with crate(strum_macros) < 0.29.0~)
BuildRequires:  (crate(syn) >= 2.0.119 with crate(syn) < 3.0.0~)
BuildRequires:  (crate(syn) >= 3.0.3 with crate(syn) < 4.0.0~)
BuildRequires:  (crate(sys-locale) >= 0.3.2 with crate(sys-locale) < 0.4.0~)
BuildRequires:  (crate(thiserror) >= 1.0.69 with crate(thiserror) < 2.0.0~)
BuildRequires:  (crate(thiserror) >= 2.0.20 with crate(thiserror) < 3.0.0~)
BuildRequires:  (crate(thiserror-impl) >= 1.0.69 with crate(thiserror-impl) < 2.0.0~)
BuildRequires:  (crate(thiserror-impl) >= 2.0.20 with crate(thiserror-impl) < 3.0.0~)
BuildRequires:  (crate(tiff) >= 0.11.3 with crate(tiff) < 0.12.0~)
BuildRequires:  (crate(tinyvec) >= 1.11.0 with crate(tinyvec) < 2.0.0~)
BuildRequires:  (crate(tinyvec_macros) >= 0.1.1 with crate(tinyvec_macros) < 0.2.0~)
BuildRequires:  (crate(tokio) >= 1.53.1 with crate(tokio) < 2.0.0~)
BuildRequires:  (crate(tokio-macros) >= 2.7.2 with crate(tokio-macros) < 3.0.0~)
BuildRequires:  (crate(toml_edit) >= 0.25.13 with crate(toml_edit) < 0.26.0~)
BuildRequires:  (crate(toml_writer) >= 1.1.2 with crate(toml_writer) < 2.0.0~)
BuildRequires:  (crate(tracing) >= 0.1.44 with crate(tracing) < 0.2.0~)
BuildRequires:  (crate(ttf-parser) >= 0.25.1 with crate(ttf-parser) < 0.26.0~)
BuildRequires:  (crate(udev) >= 0.9.3 with crate(udev) < 0.10.0~)
BuildRequires:  (crate(unicode-bidi) >= 0.3.18 with crate(unicode-bidi) < 0.4.0~)
BuildRequires:  (crate(unicode-ident) >= 1.0.24 with crate(unicode-ident) < 2.0.0~)
BuildRequires:  (crate(unicode-linebreak) >= 0.1.5 with crate(unicode-linebreak) < 0.2.0~)
BuildRequires:  (crate(unicode-properties) >= 0.1.4 with crate(unicode-properties) < 0.2.0~)
BuildRequires:  (crate(unicode-segmentation) >= 1.13.3 with crate(unicode-segmentation) < 2.0.0~)
BuildRequires:  (crate(unicode-width) >= 0.2.2 with crate(unicode-width) < 0.3.0~)
BuildRequires:  (crate(unicode-xid) >= 0.2.6 with crate(unicode-xid) < 0.3.0~)
BuildRequires:  (crate(url) >= 2.5.8 with crate(url) < 3.0.0~)
BuildRequires:  (crate(uuid) >= 1.24.1 with crate(uuid) < 2.0.0~)
BuildRequires:  (crate(wayland-backend) >= 0.3.17 with crate(wayland-backend) < 0.4.0~)
BuildRequires:  (crate(wayland-client) >= 0.31.15 with crate(wayland-client) < 0.32.0~)
BuildRequires:  (crate(wayland-protocols-plasma) >= 0.3.12 with crate(wayland-protocols-plasma) < 0.4.0~)
BuildRequires:  (crate(wayland-sys) >= 0.31.11 with crate(wayland-sys) < 0.32.0~)
BuildRequires:  (crate(webbrowser) >= 1.2.4 with crate(webbrowser) < 2.0.0~)
BuildRequires:  (crate(winit) >= 0.30.13 with crate(winit) < 0.31.0~)
BuildRequires:  (crate(x11-clipboard) >= 0.9.3 with crate(x11-clipboard) < 0.10.0~)
BuildRequires:  (crate(x11rb) >= 0.13.2 with crate(x11rb) < 0.14.0~)
BuildRequires:  (crate(xkeysym) >= 0.2.1 with crate(xkeysym) < 0.3.0~)
BuildRequires:  (crate(xmlwriter) >= 0.1.0 with crate(xmlwriter) < 0.2.0~)
BuildRequires:  (crate(yeslogic-fontconfig-sys) >= 6.0.1 with crate(yeslogic-fontconfig-sys) < 7.0.0~)
BuildRequires:  (crate(zbus) >= 5.19.0 with crate(zbus) < 6.0.0~)
BuildRequires:  (crate(zune-jpeg) >= 0.5.15 with crate(zune-jpeg) < 0.6.0~)

# asus-shutdown.service requires dbus.service. On Fedora the dbus metapackage
# pulls in the system bus provider when systemd is installed.
Requires:       dbus
Requires:       kmod
Requires:       systemd
Requires:       systemd-udev

%description
asusctl provides a system daemon, a D-Bus interface and tools for
controlling battery charge limits, keyboard lighting, fan curves, platform
profiles and AniMe Matrix displays on supported ASUS notebooks.

%package rog-gui
Summary:        ROG Control Center for ASUS notebooks
# Select Slint's GPL option. The embedded Cantarell fallback font is OFL.
License:        MPL-2.0 AND GPL-3.0-only AND MIT AND Apache-2.0 AND BSD-2-Clause AND BSD-3-Clause AND ISC AND LicenseRef-BSD-2-Clause-WITH-AdditionRef-AOMPL-1.0 AND OFL-1.1 AND Unicode-3.0 AND Unicode-DFS-2016 AND Unlicense AND Zlib
Requires:       %{name}%{?_isa} = %{version}-%{release}
Requires:       fontconfig
Requires:       hicolor-icon-theme
# Winit and glutin load these dynamically, outside ELF dependency generation.
Requires:       libEGL.so.1()(64bit)
Requires:       libGL.so.1()(64bit)
Requires:       libGLX.so.0()(64bit)
Requires:       libX11.so.6()(64bit)
Requires:       libX11-xcb.so.1()(64bit)
Requires:       libXcursor.so.1()(64bit)
Requires:       libXi.so.6()(64bit)
Requires:       libXrandr.so.2()(64bit)
Requires:       libwayland-client.so.0()(64bit)
Requires:       libwayland-cursor.so.0()(64bit)
Requires:       libwayland-egl.so.1()(64bit)
Requires:       libxcb.so.1()(64bit)
Requires:       libxkbcommon.so.0()(64bit)
Requires:       libxkbcommon-x11.so.0()(64bit)
Provides:       rog-control-center = %{version}-%{release}
Provides:       rog-gui = %{version}-%{release}

%description rog-gui
ROG Control Center controls ASUS notebook settings and provides a tray icon
and desktop notifications. It supports both Wayland and X11 sessions.

%prep
%autosetup -n %{name}-%{commit} -a 1
# The simulator and optional Tokio console are not part of the installed tools.
# Fedora's Tokio intentionally omits the unstable tracing feature.
sed -i '/^  "simulators",/d; /^console-subscriber =/d; /^sdl2 =/d; /^uhid-virt =/d' Cargo.toml
# cargo-husky only installs Git hooks for developers.
sed -i '/^cargo-husky.workspace = true/d' asusd/Cargo.toml
sed -i '/^console-subscriber =/d; /^tokio-debug =/d' rog-control-center/Cargo.toml
sed -i '/^    #\[cfg(feature = "tokio-debug")\]$/,+1d' rog-control-center/src/main.rs
rm rust-toolchain.toml
python3 %{SOURCE2} prepare %{cargo_registry}
%cargo_prep -v vendor
# Fedora patches dependency bounds and drops non-Linux targets. Re-resolve
# once against just the local sources, then freeze this buildroot's lock.
export CARGO_HOME="$PWD/.cargo"
cargo generate-lockfile --offline
cp vendor/slint-[0-9]*/LICENSES/GPL-3.0-only.txt GPL-3.0-only.txt
cp %{_defaultlicensedir}/abattis-cantarell-fonts/COPYING Cantarell-OFL.txt

%build
%constrain_build -m 1500
export CARGO_HOME="$PWD/.cargo" GETTEXT_SYSTEM=1 CARGO_PROFILE_RPM_LTO=off
pkg-config --exists libusb-1.0 libudev fontconfig
%{__cargo} build --profile rpm --frozen %{?_smp_mflags} --features rog-control-center/x11

# Keep system RPMs out of bundled(crate(...)) and separate the binary sets.
%cargo_vendor_manifest
mkdir -p cli gui
for part in cli gui; do
    if [ "$part" = gui ]; then
        set -- -p rog-control-center --features rog-control-center/x11
    else
        set -- -p asusctl -p asusd -p asusd-user -p asus-shutdown
    fi
    cargo tree --frozen "$@" --prefix none --edges normal,build --format '{p}' \
        | cut -d' ' -f1,2 | LC_ALL=C sort -u > "$part/used.txt"
    grep -Fxf downloaded.txt cargo-vendor.txt | grep -Fxf "$part/used.txt" > "$part/cargo-vendor.txt"
    cargo tree --frozen "$@" --prefix none --edges no-build,no-dev,no-proc-macro \
        --format '{p}  {l}' | grep -vF '(/' | sed -e 's/ (\*)$//' -e '/^$/d' \
        | LC_ALL=C sort -u > "$part/LICENSE.dependencies"
done

%install
export CARGO_HOME="$PWD/.cargo" CARGO_NET_OFFLINE=true
# Install only the binaries built with Fedora's rpm profile. Upstream's SRC
# includes every Rust file, so an unrelated timestamp can trigger a rebuild.
%make_install TARGET=rpm SRC= FROZEN=1 X11=1 STRIP_BINARIES=0
install -d -m0755 %{buildroot}%{_sysconfdir}/asusd
# Use the installed icon instead of the upstream GitHub HTML page.
sed -i 's|<icon type="remote">.*</icon>|<icon type="stock">rog-control-center</icon>|' \
    %{buildroot}%{_metainfodir}/%{appid}.metainfo.xml
desktop-file-edit --set-key=Comment --set-value="Configure your ASUS notebook" \
    --set-key=Categories --set-value="Settings;HardwareSettings;" \
    %{buildroot}%{_datadir}/applications/%{appid}.desktop
# Cargo 1.100 places the hash under the crate name. Upstream's Makefile
# only looks for the older name-hash directory. Install all catalogs.
for po in rog-control-center/translations/*/rog-control-center.po; do
    lang=$(basename "$(dirname "$po")")
    [ "$lang" != en ] || continue
    dest=%{buildroot}%{_datadir}/locale/$lang/LC_MESSAGES/rog-control-center.mo
    if [ ! -s "$dest" ]; then
        install -Dpm0644 target/rpm/build/rog-control-center/*/out/translations/"$lang"/LC_MESSAGES/rog-control-center.mo "$dest"
    fi
done
rm %{buildroot}%{_datadir}/asusctl/LICENSE
rmdir %{buildroot}%{_datadir}/asusctl
%find_lang rog-control-center

%check
%constrain_build -m 1500
desktop-file-validate %{buildroot}%{_datadir}/applications/%{appid}.desktop
test -s rog-control-center.lang
%{buildroot}%{_bindir}/asusctl --help >/dev/null
export CARGO_HOME="$PWD/.cargo" GETTEXT_SYSTEM=1 CARGO_PROFILE_RPM_LTO=off
%{__cargo} test --profile rpm --frozen %{?_smp_mflags} --lib -p rog_aura -p rog_anime -p rog_profiles

%post
%systemd_post %{units}

%preun
%systemd_preun %{units}

%postun
%systemd_postun_with_restart %{units}

%files
%license LICENSE cli/LICENSE.dependencies cli/cargo-vendor.txt
%doc README.md CHANGELOG.md
%dir %{_sysconfdir}/asusd
%{_bindir}/asusctl
%{_bindir}/asusd
%{_bindir}/asusd-user
%{_bindir}/asus-shutdown
%{_unitdir}/asusd.service
%{_unitdir}/asus-shutdown.service
%{_udevrulesdir}/99-asusd.rules
%{_datadir}/dbus-1/system.d/asusd.conf
%{_datadir}/asusd/

%files rog-gui -f rog-control-center.lang
%license LICENSE GPL-3.0-only.txt Cantarell-OFL.txt
%license gui/LICENSE.dependencies gui/cargo-vendor.txt
%{_bindir}/rog-control-center
%{_datadir}/applications/%{appid}.desktop
%{_metainfodir}/%{appid}.metainfo.xml
%{_datadir}/icons/hicolor/512x512/apps/rog-control-center.png
%{_datadir}/icons/hicolor/512x512/apps/asus_notif_*.png
%{_datadir}/icons/hicolor/scalable/status/gpu-*.svg
%{_datadir}/icons/hicolor/scalable/status/notification-reboot.svg
%{_datadir}/rog-gui/

%changelog
* Mon Dec 28 2026 Dmitry Kobelev <43450651+vertigo-red@users.noreply.github.com> - 6.5.0-1
- Package asusctl and ROG Control Center for Fedora with offline Cargo builds
