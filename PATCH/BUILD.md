# CVE-2026-7383 — upstream OpenSSL patch and build record

**This is upstream's fix, not an OwlMan-authored patch.**

The fix is OpenSSL commit `d32350ae8ef7426718f5aa9e383d4b51398ee255`
("Reject oversized inputs in ASN1_mbstring_ncopy()", Viktor Dukhovni,
29 April 2026), cherry-picked to every supported release line. It was merged
on 8 June 2026 and shipped in the 9 June 2026 security releases.

## Provenance

| Line | Commit | Parent | Fixed release |
|---|---|---|---|
| 4.0 | `d32350ae8ef7426718f5aa9e383d4b51398ee255` | `786cebff8c536e460e8b6c59c92584615070f993` | 4.0.1 |
| 3.6 | `c332adaced43bcbb85f97410597e951c11ec3083` | `222c74b3861177546b8e30de4eb26edbfc5bd29a` | 3.6.3 |
| 3.5 | `80c15faaf78042bbb8654a0e234c50c381732f74` | `0f4a54d79a0cb3cd74d23b31b1786298aec126af` | 3.5.7 |
| 3.4 | `4f8d2bddaa2c8e06f9c33390ee1717059a6e4be6` | `019befe4bbcb9341367131f87f309b53a5c836f9` | 3.4.6 |
| 3.0 | `bd17511070fb39a67bfa19682affb765e706a974` | `51ab23015d5634016d9f9ec0677781fa365ce3da` | 3.0.21 |

References:

- Advisory: https://openssl-library.org/news/secadv/20260609.txt
- Vulnerability page: https://openssl-library.org/news/vulnerabilities/#CVE-2026-7383
- NVD: https://nvd.nist.gov/vuln/detail/CVE-2026-7383
- Commit (4.0): https://github.com/openssl/openssl/commit/d32350ae8ef7426718f5aa9e383d4b51398ee255
- Repository: https://github.com/openssl/openssl

The canonical patch in this folder (`openssl-cve-2026-7383.patch`) is the 4.0
commit. The branch-specific patches under `patches/` are the cherry-picks; they
differ only in hunk offsets on 3.6/4.0 and not at all between 3.4 and 3.5.

## What the commit fixes

`ASN1_mbstring_ncopy()` sizes the destination buffer for Unicode output with a
signed left shift:

```
outlen = nchar << 1;   /* BMPSTRING      */
outlen = nchar << 2;   /* UNIVERSALSTRING */
```

For a character count near 2^30 the shift is not representable in `int`. In the
worst case (`nchar == 0x40000000`) `nchar << 2` wraps to zero,
`OPENSSL_malloc(1)` is called, and `traverse_string()` writes `4 * nchar` bytes
into the one-byte allocation. The UTF-8 path accumulates the same kind of sum
in `out_utf8()` and overflows the same way.

The commit adds:

- `nchar > INT_MAX / 2` before the BMP shift;
- `nchar > INT_MAX / 4` before the Universal shift;
- `*outlen > INT_MAX - len` inside `out_utf8()`;

and fixes the UTF-8 error path's cleanup and error code. Diffstat: one file,
**28 insertions, 3 deletions**.

OpenSSL rates the issue **Low** (CWE-787). Its advisory states that X.509
processing goes through `ASN1_STRING_set_by_NID()`, whose `DIRSTRING_TYPE` mask
excludes UNIVERSALSTRING and whose per-NID limits cap the input, and that no
network protocol or certificate-handling path in OpenSSL exercises the
overflow. Triggering it needs an application that calls the conversion API
directly (or registers a custom type with `ASN1_STRING_TABLE_add()`) with an
input on the order of half a gigabyte. FIPS modules are not affected.

## Affected and fixed

| Line | Vulnerable | Fixed |
|---|---|---|
| 4.0 | 4.0.0 | 4.0.1 |
| 3.6 | 3.6.0 – 3.6.2 | 3.6.3 |
| 3.5 | 3.5.0 – 3.5.6 | 3.5.7 |
| 3.4 | 3.4.0 – 3.4.5 | 3.4.6 |
| 3.0 | 3.0.0 – 3.0.20 | 3.0.21 |
| 1.1.1 | through 1.1.1zg | 1.1.1zh (premium) |
| 1.0.2 | through 1.0.2zp | 1.0.2zq (premium) |

The commonly repeated claim that the fix shipped in 3.5.6/4.0.0 is wrong:
those are the **last vulnerable** releases (7 and 14 April 2026). The fix is
in 3.5.7/4.0.1, released 9 June 2026.

## Source tarballs used

SHA-256 values were checked against the `.sha256` files published on the
GitHub release pages.

| Tarball | SHA-256 |
|---|---|
| openssl-3.0.20.tar.gz | `c80a01dfc70ece4dc21168932c37739042d404d46ccc81a5986dd75314ecda6f` |
| openssl-3.0.21.tar.gz | `617e29af8e421f46649484a4937e48c685e47f46488167c982f88bc4ec1d522f` |
| openssl-3.4.5.tar.gz | `c5a6929234db941eca709b79db71d3fbc9819ee91324cdeabf898436c20dcddc` |
| openssl-3.4.6.tar.gz | `a57b8a1f09b502c904352c8a5386987675f2d6c52bc155f9a2f416faea1c0473` |
| openssl-3.5.6.tar.gz | `deae7c80cba99c4b4f940ecadb3c3338b13cb77418409238e57d7f31f2a3b736` |
| openssl-3.5.7.tar.gz | `a8c0d28a529ca480f9f36cf5792e2cd21984552a3c8e4aa11a24aa31aeac98e8` |
| openssl-3.6.2.tar.gz | `aaf51a1fe064384f811daeaeb4ec4dce7340ec8bd893027eee676af31e83a04f` |
| openssl-3.6.3.tar.gz | `243a86649cf6f23eeb6a2ff2456e09e5d77dd9018a54d3d96b0c6bdd6ba6c7f1` |
| openssl-4.0.0.tar.gz | `c32cf49a959c4f345f9606982dd36e7d28f7c58b19c2e25d75624d2b3d2f79ac` |
| openssl-4.0.1.tar.gz | `2db3f3a0d6ea4b59e1f094ace2c8cd536dffb87cdc39084c5afa1e6f7f37dd09` |

## Apply

For 4.0.0 (canonical patch):

```sh
curl -fLO https://github.com/openssl/openssl/releases/download/openssl-4.0.0/openssl-4.0.0.tar.gz
tar xzf openssl-4.0.0.tar.gz
cd openssl-4.0.0
patch -p1 --fuzz=0 -i ../PATCH/openssl-cve-2026-7383.patch
```

For another line, use the matching branch patch:

```sh
patch -p1 --fuzz=0 -i ../PATCH/patches/openssl-cve-2026-7383-3.5.patch
```

## Verification performed

Every branch patch was applied to the exact last-vulnerable release tarball
with `patch -p1 --fuzz=0`:

| Line | Applied to | Clean | Patched file vs fixed release |
|---|---|---|---|
| 3.0 | 3.0.20 | yes | identical except copyright-year line |
| 3.4 | 3.4.5 | yes | identical except copyright-year line |
| 3.5 | 3.5.6 | yes | identical except copyright-year line |
| 3.6 | 3.6.2 | yes | identical except copyright-year line |
| 4.0 | 4.0.0 | yes | **byte-identical** (SHA-256 `babfd85d…`) |

The single delta on the non-4.0 lines is the release branch's independent
copyright-year update (`1999-2021` → `1999-2026` on 3.4/3.5, etc.), which is
present in the fixed tarball but is not part of the CVE commit. The CVE hunks
themselves are byte-identical to the fixed release files.

Other checks:

- `git apply --check` succeeds on each pre-fix release tree and fails on the
  fixed tree at the expected hunk (`patch does not apply`), for 4.0.0 vs
  4.0.1 and 3.5.6 vs 3.5.7.
- Applying the commit to its own parent reproduces the commit's
  `crypto/asn1/a_mbstr.c` blob exactly on every branch.
- All ten tarball hashes match OpenSSL's published `.sha256` files.

### Build

OpenSSL 3.5.6 plus `patches/openssl-cve-2026-7383-3.5.patch` was configured and
built on the test host:

```sh
./Configure no-shared no-docs --prefix=$PWD/install
make -j3 build_libs
make -j3 test/asn1_internal_test
OPENSSL_MODULES=$PWD/providers ./test/asn1_internal_test
```

Result: build completed; `test/asn1_internal` **9/9 pass**, including
`test_mbstring_ncopy`. The patched file's SHA-256 is
`1c39a33bb320f7b8ff6650e37cade7778e2c02fdd92edf93078bffac3f266a9f`.

## Limits of this verification

- **No runtime PoC was executed.** Triggering the overflow requires an input on
  the order of half a gigabyte (2^30 UniversalString characters is 4 GiB of
  input), which exceeds the memory available on the build host. The upstream
  commit also ships **no regression test** — its diffstat is one source file.
  This package proves the patch is the real upstream change and that it
  compiles and passes the ASN.1 test suite; it does not prove exploitability.
- **1.1.1zh and 1.0.2zq were not verified.** Those are premium-support
  branches; their source is not distributed through the public GitHub release
  assets used here.
- The 3.0/3.4/3.5/3.6 patched files are byte-identical to the fixed release
  except for the copyright line described above. That line is not part of the
  fix and was not added by this package.

## Files

- `openssl-cve-2026-7383.patch` — canonical 4.0 commit, with commit header.
- `patches/openssl-cve-2026-7383-3.{0,4,5,6}.patch` — the cherry-picks.
- `build-patched.sh` — download, verify hash, apply, build, run the ASN.1 test.
- `SHA256SUMS` — hashes of the files in this folder.