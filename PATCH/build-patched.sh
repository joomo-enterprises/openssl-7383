#!/usr/bin/env bash
# Build OpenSSL 3.5.6 or 4.0.0 with upstream's CVE-2026-7383 fix applied.
#
# This applies the real upstream commit(s), not an OwlMan-authored patch.
# Usage: ./build-patched.sh [3.5.6|4.0.0]
set -euo pipefail

VERSION="${1:-3.5.6}"
ROOT="$(cd "$(dirname "$0")" && pwd)"
WORK="${WORK:-$ROOT/build}"
JOBS="${JOBS:-2}"

case "$VERSION" in
  3.5.6)
    TARBALL_SHA256="deae7c80cba99c4b4f940ecadb3c3338b13cb77418409238e57d7f31f2a3b736"
    PATCH="$ROOT/patches/openssl-cve-2026-7383-3.5.patch"
    EXPECTED_FILE_SHA256="1c39a33bb320f7b8ff6650e37cade7778e2c02fdd92edf93078bffac3f266a9f"
    ;;
  4.0.0)
    TARBALL_SHA256="c32cf49a959c4f345f9606982dd36e7d28f7c58b19c2e25d75624d2b3d2f79ac"
    PATCH="$ROOT/openssl-cve-2026-7383.patch"
    EXPECTED_FILE_SHA256="babfd85da52d1c06e28d992ead545808969a2814bd2a0b2c44c21129a321e3a7"
    ;;
  *)
    echo "usage: $0 [3.5.6|4.0.0]" >&2
    exit 2
    ;;
esac

mkdir -p "$WORK"
cd "$WORK"

if [ ! -f "openssl-$VERSION.tar.gz" ]; then
    curl -fL -o "openssl-$VERSION.tar.gz" \
        "https://github.com/openssl/openssl/releases/download/openssl-$VERSION/openssl-$VERSION.tar.gz"
fi
echo "$TARBALL_SHA256  openssl-$VERSION.tar.gz" | sha256sum -c -

if [ ! -d "openssl-$VERSION" ]; then
    tar xzf "openssl-$VERSION.tar.gz"
fi
cd "openssl-$VERSION"

if grep -q 'nchar > INT_MAX / 4' crypto/asn1/a_mbstr.c; then
    echo "source already carries the fix; skipping patch"
else
    patch -p1 --fuzz=0 -i "$PATCH"
fi

echo "$EXPECTED_FILE_SHA256  crypto/asn1/a_mbstr.c" | sha256sum -c -

./Configure no-shared no-docs --prefix="$WORK/install"
make -j"$JOBS" build_libs
make -j"$JOBS" test/asn1_internal_test
OPENSSL_MODULES="$PWD/providers" ./test/asn1_internal_test

echo
echo "OK: OpenSSL $VERSION + upstream CVE-2026-7383 fix built, asn1_internal tests passed."
echo "Note: on 3.5.6 the patched file differs from the 3.5.7 release file only in"
echo "the independent copyright-year line (3.5.7 hash 339bb749f0f1fab7edd723b09dff7dc7ad468449f7e62d182dfe02cb338dea3f)."