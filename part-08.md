---
title: "The Upgrade You Already Did Was Not the Fix"
slug: openssl-part-08-the-upgrade-that-was-not-the-fix
topic: core-infrastructure
part: 8
status: draft
---

# Part 8 — The Upgrade You Already Did Was Not the Fix

![The upgrade that was not the fix](images/part8-versions.jpg)

*Two releases shipped in April 2026 carrying CVE-2026-7383. The fix arrived in
June. If your patch window closed in between, your version string says
"current" and your library says "vulnerable".*

## The affected matrix

OpenSSL supports several release lines at once, and the fix had to be
backported to each. The advisory lists seven lines:

| Line | Vulnerable | Fixed | Notes |
|---|---|---|---|
| 1.0.2 | through 1.0.2zp | **1.0.2zq** | premium support only |
| 1.1.1 | through 1.1.1zg | **1.1.1zh** | premium support only |
| 3.0 | 3.0.0 – 3.0.20 | **3.0.21** | LTS line |
| 3.4 | 3.4.0 – 3.4.5 | **3.4.6** | |
| 3.5 | 3.5.0 – 3.5.6 | **3.5.7** | |
| 3.6 | 3.6.0 – 3.6.2 | **3.6.3** | |
| 4.0 | 4.0.0 | **4.0.1** | |

OpenSSL 3.1, 3.2 and 3.3 are out of support and were **not analysed**:
unknown and unsupported, not unaffected.

## The timeline that matters

- **27 February 2026** — the issue is reported by Zehua Qiao and Jinwen He.
- **7 April 2026** — OpenSSL **3.5.6** is released. It contains the vulnerable
  code. Its release notes do not mention this CVE, because the fix does not
  exist yet.
- **14 April 2026** — OpenSSL **4.0.0** is released, the new major line. Also
  vulnerable.
- **29 April 2026** — Viktor Dukhovni commits the fix.
- **8 June 2026** — the fix is merged.
- **9 June 2026** — OpenSSL **3.5.7**, **4.0.1**, **3.6.3**, **3.4.6** and
  **3.0.21** ship together with the advisory.

The gap between 3.5.6 and 3.5.7 is nine weeks. The gap between 4.0.0 and 4.0.1
is eight weeks. An organisation that upgraded in April and waited for the next
quarterly cycle ran a vulnerable library for that window, with no reason to
know.

This is the normal shape of coordinated disclosure, not a failure — and why
"latest version" is not a security control. The question is which
vulnerabilities your exact build contains, answerable only against an advisory.

## The distributor's version is not the upstream version

Linux distributions do not ship upstream release numbers. They ship a package
version and backport selected fixes into it. A Red Hat or Debian host may
report `OpenSSL 3.0.x` and still contain the three range checks, because the
distributor applied the commit to its own branch.

The inverse is also true: a package built before the distributor's update can
look newer than the fixed release and still miss the patch.

The reliable check is the distributor's security advisory, matched to the
exact package build (`rpm -q openssl`, `dpkg-query -W openssl`), not
`openssl version` alone. Where the distributor has not backported yet, the
upstream fixed release is the reference.

## The sprawl beyond the package manager

The matrix covers systems with a package manager. The larger population has
none:

- **Appliance firmware.** A vendor builds OpenSSL into an image and owns the
  update path; the fixed release exists, the firmware containing it does not.
- **Statically linked binaries.** The library is inside the executable; no
  package database lists it, and rebuilding needs the source and build
  environment.
- **Container base images.** A frozen filesystem with a frozen library: every
  image built from it inherits the version, and rebuilding only the
  application layer leaves it there.
- **Vendor DLLs on Windows.** Applications that ship `libssl-3-x64.dll` beside
  the executable bypass the operating system's update mechanism entirely.

Each has a different clock: days for the package manager, weeks for the
container, years for firmware, never for the abandoned device.

## What the version sprawl means

The OpenSSL project did its job: it fixed the bug on every supported line, on
one day, with a public advisory and public commits. The sprawl is not in the
fix. It is in the distribution.

That is the recurring asymmetry of infrastructure software. The upstream
repair is a three-comparison patch. The downstream repair is a supply chain.

**Next: Part 9 — half a gigabyte before the first write: the exploitation
chain, its preconditions, and the point where it stops being practical.**