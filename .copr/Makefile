SHELL := /bin/bash
.SHELLFLAGS := -eu -o pipefail -c
.ONESHELL:

root := $(abspath $(dir $(lastword $(MAKEFILE_LIST)))/..)
outdir ?= $(CURDIR)

.PHONY: srpm
srpm:
	specfile="$(or $(strip $(spec)),$(root)/asusctl.spec)"
	if [[ -d "$$specfile" ]]; then specfile="$$specfile/asusctl.spec"; fi
	specfile=$$(realpath -e -- "$$specfile")
	mkdir -p -- "$(outdir)"
	output=$$(realpath -e -- "$(outdir)")
	for tool in rpmbuild rpmspec curl python3 tar gzip; do
	    if ! command -v "$$tool" >/dev/null; then
	        dnf -y install rpm-build /usr/bin/curl python3 tar gzip
	        break
	    fi
	done

	work=$$(mktemp -d)
	trap 'rm -rf -- "$$work"' EXIT
	cd "$$work"
	rpmspec -P "$$specfile" > expanded.spec
	url=$$(awk '/^Source0:/ {print $$2}' expanded.spec)
	src=$${url##*#/}
	curl -fsSL --retry 4 -o "$$src" "$${url%%#*}"
	sha256sum --strict -c "$(root)/.copr/sources.sha256"
	tar -xOzf "$$src" --wildcards --no-wildcards-match-slash 'asusctl-*/Cargo.lock' > Cargo.lock
	cp "$(root)/crates.py" .
	python3 crates.py fetch "$(root)/.copr/crates.list"
	tar --sort=name --mtime=@0 --owner=0 --group=0 --numeric-owner \
	    --mode='u+rwX,go+rX,go-w' -cf - crates | gzip -n -1 > asusctl-crates.tar.gz
	rpmbuild -bs --nodeps --define "_topdir $$work" --define "_sourcedir $$work" \
	    --define "_srcrpmdir $$work/SRPMS" "$$specfile"
	mv -- SRPMS/*.src.rpm "$$output/"
