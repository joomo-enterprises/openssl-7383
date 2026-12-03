# OpenSSL — CVE-2026-7383: the size that wraps to one byte

Ten-part OwlMan disclosure series.

- **Corpus score:** 7.05 — rank 8 of 26; product coverage C=1; uncovered 4.70;
  category SEC.
- **Defect:** a signed integer overflow when sizing the destination buffer for
  Unicode output in `ASN1_mbstring_ncopy()` (`crypto/asn1/a_mbstr.c`). At
  `nchar` near 2^30 the `nchar << 2` size wraps to zero, `OPENSSL_malloc(1)`
  is called, and the conversion writes gigabytes past it — CWE-787, heap
  buffer overflow, crash or possible code execution.
- **Vendor rating:** **Low**. OpenSSL's advisory states that no network
  protocol or certificate-handling path exercises the overflow; it needs an
  application calling the conversion API directly (or a custom type via
  `ASN1_STRING_TABLE_add()`) with ~0.5 GB of attacker-controlled input. FIPS
  modules are not affected. NVD has no NIST base score; CISA-ADP carries
  CVSS 3.1 **8.1** (`AV:N/AC:H/PR:N/UI:N/S:U/C:H/I:H/A:H`).
- **Correction to the corpus:** the corpus says "fixed in 3.5.6 and 4.0.0
  (February 2026)". The primary record says the last vulnerable releases are
  **3.5.6 (7 April 2026)** and **4.0.0 (14 April 2026)**; the fix shipped on
  **9 June 2026** in **3.5.7** and **4.0.1**, with 3.6.3, 3.4.6 and 3.0.21 the
  same day. February 2026 is the report date (27 February, Zehua Qiao and
  Jinwen He). The corpus's inferred pre-auth reachability is also contradicted
  by the advisory.
- **Verified 2026-12-04:** NVD CVE-2026-7383 (published 2026-06-09, modified
  2026-07-23), OpenSSL advisory 20260609, CHANGES/NEWS for 3.5.7, tags
  openssl-3.5.6/3.5.7/4.0.0/4.0.1/3.0.21/3.4.6/3.6.3, and the five fix commits.

Series prefix **`openssl-part-`**. core-infrastructure currently also hosts
php2shell; the download item must carry the prefix so the article-foot module
shows only this series.

## The series

| Part | Headline | Slug |
|---|---|---|
| 1 | The library inside the lock | `openssl-part-01-the-library-inside-the-lock` |
| 2 | The sixty-five percent you never inventoried | `openssl-part-02-the-sixty-five-percent` |
| 3 | Every protocol wears the same sleeve | `openssl-part-03-every-protocol-wears-the-same-sleeve` |
| 4 | Four forks and one FIPS certificate | `openssl-part-04-four-forks-one-certificate` |
| 5 | A type system built from length fields | `openssl-part-05-a-type-system-of-length-fields` |
| 6 | The same bug, four different doors | `openssl-part-06-the-same-bug-four-doors` |
| 7 | The size that wraps to one byte | `openssl-part-07-the-first-and-most-fundamental-flaw` |
| 8 | The upgrade you already did was not the fix | `openssl-part-08-the-upgrade-that-was-not-the-fix` |
| 9 | Half a gigabyte before the first write | `openssl-part-09-half-a-gigabyte-before-the-first-write` |
| 10 | The patch is public; the fleet is not | `openssl-part-10-the-patch-is-public-the-fleet-is-not` |

## Images

- Labeled heroes: `images/part1-hero.jpg`, `part2-userbase.jpg`,
  `part3-uses.jpg`, `part4-alternatives.jpg`, `part5-internals.jpg`,
  `part6-failures.jpg`, `part7-overflow.jpg`, `part8-versions.jpg`,
  `part9-chain.jpg`, `part10-fix.jpg`, plus `cover-banner.jpg`.
- Pure-graphics companions: `other_images/part1..10.jpg` (no writing).
- Generators: `make-images.py`, `make-other-images.py`.

## Patch artefact

`PATCH/` carries **upstream's real fix, not an OwlMan patch**:

- canonical 4.0 commit `d32350ae8ef7426718f5aa9e383d4b51398ee255`
  ("Reject oversized inputs in ASN1_mbstring_ncopy()", Viktor Dukhovni,
  29 April 2026, merged 8 June 2026);
- cherry-picks `c332adac` (3.6), `80c15faa` (3.5), `4f8d2bdd` (3.4),
  `bd175110` (3.0);
- verified clean-apply on 3.0.20, 3.4.5, 3.5.6, 3.6.2 and 4.0.0, and
  byte-identical to the fixed release file on 4.0.1; on the other lines the
  only delta is the independent copyright-year line in the fixed tarball;
- rejected on the fixed trees;
- OpenSSL 3.5.6 + patch builds, `test/asn1_internal` 9/9.

No runtime PoC was run: it needs ~0.5 GB of input and the upstream commit
ships no regression test. That limit is stated in `PATCH/BUILD.md`.

## Publication notes

- Topic: `core-infrastructure` — Mongo `_id`
  **`6b05f6dcdb3012c767d50e70`**. (The routing-protocols id `...6f` is a
  different topic; using it would publish the series in the wrong section.)
- Category `413`; author `Site Admin`; user
  `20662f7bd5163d58b8a8cc15`; 10 stories.
- Ingest: `build-ingest.py` emits the mongosh payload; two figures per article
  (labeled hero top, unlabeled companion before the closing Next).
- GitHub: `github.com/joomo-enterprises/openssl-7383`, release `v1.0.0` with
  `openssl-cve-2026-7383-docs.zip` (`zip -r`).
- Download item: `openssl-cve-2026-7383-documentation-set`, kind `download`,
  Mongo `_id` **`6b11dd3815a88308a19fb4a6`**, `topic_slug: core-infrastructure`,
  `series: openssl-part-`, v1.0.0, `author: Site Admin`. Published live
  2026-12-04: 10 articles 200, 20 figures 200, one module per article, zero
  donation markers, zero `/mnt/` paths.

## Per-part hometext

1. OpenSSL is the cryptography library inside almost everything — two
   libraries, a CLI, and a dependency inherited by every product that links
   it. This series is about a signed size calculation in its ASN.1 string
   converter, and a fix that arrived two months after the "current" release.
2. OpenSSL has no customers, only dependants: packaged distros, appliance
   firmware and the static copies nobody inventories. The fix is three
   comparisons; reaching every copy is the hard part.
3. HTTPS is the visible use. The same library also terminates mail, VPNs and
   management planes — and every one of them hands it ASN.1.
4. BoringSSL, LibreSSL, wolfSSL and mbedTLS each win something. None replaces
   OpenSSL's integration, certification and default-position moat.
5. Tag, length, value: how ASN.1 becomes C structures, how the mbstring
   conversion sizes its output, and where big-number and TLS hazards sit.
6. The same module, four boundaries: a PKCS#7 use-after-free, a CMS over-read,
   a 32-bit hex overflow and a four-gigabyte re-encoding bug.
7. CVE-2026-7383 in full: `nchar << 2` wraps at 2^30, `malloc(1)`, four
   gigabytes of write — Low severity, no protocol path, and a correction to
   the corpus.
8. 3.5.6 and 4.0.0 shipped in April 2026 and were vulnerable. The fix is in
   3.5.7/4.0.1, released 9 June. "Latest" was not "fixed".
9. Seven steps from an application call to a corrupted heap, and the reason
   the first step is the hardest: half a gigabyte of input the application
   must actually accept.
10. Upgrade, check the distro, rebuild the embedded estate, bound the caller,
    detect the crash. The patch is public; the fleet is the remaining work.