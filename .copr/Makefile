outdir ?= $(CURDIR)
package_dir := $(abspath $(dir $(lastword $(MAKEFILE_LIST)))/..)

.PHONY: srpm
srpm:
	@set -eu; \
	for tool in rpmbuild rpmspec curl sha256sum; do \
	    if ! command -v "$$tool" >/dev/null; then \
	        dnf -y install rpm-build /usr/bin/curl /usr/bin/sha256sum; \
	        break; \
	    fi; \
	done
# An empty Spec File field can also arrive as the checkout directory.
	@set -eu; \
	spec_file="$(strip $(spec))"; \
	if [ -z "$$spec_file" ] || [ -d "$$spec_file" ]; then \
	    spec_file="$(package_dir)/ayugram-desktop.spec"; \
	fi; \
	mkdir -p "$(outdir)"; \
	topdir=$$(mktemp -d "$$(realpath -- "$(outdir)")/.ayugram-srpm.XXXXXX"); \
	trap 'rm -rf -- "$$topdir"' EXIT; \
	mkdir "$$topdir/SOURCES"; \
	cp -- "$(package_dir)"/*.patch "$(package_dir)/upstream-sources.sha256" "$$topdir/SOURCES/"; \
	rpmspec -P "$$spec_file" > "$$topdir/expanded.spec"; \
	sed -nE 's|^Source[0-9]+:[[:space:]]+(https://[^[:space:]]+).*|\1|p' \
	    "$$topdir/expanded.spec" > "$$topdir/urls"; \
	while read -r url; do \
	    curl --fail --location --show-error --silent --retry 4 --connect-timeout 30 \
	        --proto '=https' -o "$$topdir/SOURCES/$${url##*/}" "$$url"; \
	done < "$$topdir/urls"; \
	(cd "$$topdir/SOURCES" && sha256sum --strict --check upstream-sources.sha256); \
	rpmbuild -bs --nodeps --define "_topdir $$topdir" "$$spec_file"; \
	mv -- "$$topdir"/SRPMS/*.src.rpm "$(outdir)/"
