---
title: "The Patch Is Public; the Fleet Is Not"
slug: openssl-part-10-the-patch-is-public-the-fleet-is-not
topic: core-infrastructure
part: 10
status: draft
---

# Part 10 — The Patch Is Public; the Fleet Is Not

![The patch is public; the fleet is not](images/part10-fix.jpg)

*The fix is three comparisons in one file, public since June 2026. Remediation
is getting it into every copy you own — including the ones you cannot name.*

## The ladder

**1. Find out what you run.** On hosts:

```
openssl version -a
ldd /usr/sbin/nginx | grep ssl
dpkg-query -W openssl        # Debian/Ubuntu
rpm -q openssl               # RHEL/SUSE
```

Then go beyond hosts: container images, static binaries, appliances, firmware.
If the answer is "we do not know", that is the finding.

**2. Upgrade to a fixed release.** The advisory's matrix:

| Line | Fixed release |
|---|---|
| 4.0 | 4.0.1 |
| 3.6 | 3.6.3 |
| 3.5 | 3.5.7 |
| 3.4 | 3.4.6 |
| 3.0 | 3.0.21 |
| 1.1.1 | 1.1.1zh (premium support) |
| 1.0.2 | 1.0.2zq (premium support) |

Nothing older is analysed; 3.1–3.3 are out of support — unknown, not safe.

**3. Check the distributor, not the version string.** Distributions backport
fixes into older package versions, so a host reporting 3.0.x may already be
fixed. Read the distributor's advisory for CVE-2026-7383 and match the exact
package build; if it has not shipped, build the fixed release or apply the
commit.

**4. Bound the caller.** If you maintain an application that calls
`ASN1_mbstring_copy()` or `ASN1_mbstring_ncopy()`, reject inputs above a few
megabytes before the call. If you register string types with
`ASN1_STRING_TABLE_add()`, audit the size limits attached to them. Defence in
depth, not a substitute: after the fix the library rejects the input itself.

**5. Rebuild the embedded estate.** For appliances the question is "which
firmware, and when". Track vendor advisories, ask for the OpenSSL version and
CVE status in writing, prefer vendors who publish an SBOM. Where the vendor
will not patch, the control is a network boundary: do not expose the
management plane, and cap accepted input.

**6. Detect what the version check misses.** A heap corruption crash in a
process that parses large ASN.1 is the signal. Enable core dumps, run critical
parsers under ASan in test, and correlate crashes with input size. A
successful, well-groomed exploit produces no log line and no crash — the
process keeps serving with the attacker's code in it. Detection is a safety
net, not a control.

## The patch artefact

For teams staying on 3.5.6 or 4.0.0, the fix is small enough to carry. The set
ships `PATCH/openssl-cve-2026-7383.patch` — the real commit
`d32350ae8ef7426718f5aa9e383d4b51398ee254`, not a reconstruction.

Verified in the build used for this series:

- applies cleanly to the exact pre-fix releases (3.0.20, 3.4.5, 3.5.6, 3.6.2,
  4.0.0) with `patch -p1 --fuzz=0`;
- the patched `a_mbstr.c` is byte-identical to the fixed 4.0.1 file; on other
  lines the only difference is the independent copyright-year update in the
  fixed tarball;
- OpenSSL 3.5.6 plus the patch configures and builds, and
  `test/asn1_internal` passes 9/9, including `test_mbstring_ncopy`;
- the patch is rejected on the fixed trees, as it should be.

The recipe, SHAs, hashes and full verification record are in `PATCH/BUILD.md`.
The commit is upstream's fix; OwlMan did not write it.

## What not to do

- **Do not rely on a WAF or IPS.** The vulnerable path is inside the
  application, and the trigger is a length field, not a signature; a WAF
  cannot see inside TLS or bound an ASN.1 string it does not parse.
- **Do not treat "latest version" as "fixed".** 3.5.6 and 4.0.0 were the
  latest releases for nine and eight weeks, and both were vulnerable.
- **Do not assume the FIPS module is affected.** It is not; the rest of the
  library is.

## Residual risk

On a fixed host the risk is negligible: the trigger needs half a gigabyte of
attacker-controlled ASN.1, and the library now rejects it.

Across an estate, the risk is not the bug but the copies: firmware, containers,
static binaries, the vendor DLL next to someone's executable. The patch has
been public since 9 June 2026. Whether it reaches them is a supply-chain
question, and no CVE score answers it.

**Next: the series ends here. The library is fixed; the inventory is the
remaining work.**