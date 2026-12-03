---
title: "The Sixty-Five Percent You Never Inventoried"
slug: openssl-part-02-the-sixty-five-percent
topic: core-infrastructure
part: 2
status: draft
---

# Part 2 — The Sixty-Five Percent You Never Inventoried

![The sixty-five percent](images/part2-userbase.jpg)

*OpenSSL has no customers, only dependants. They arrive in three populations —
packaged, embedded, and forgotten — and only the first one answers a version
query.*

## The measurement

The corpus behind this series records OpenSSL at **65% of web-server
extensions** and roughly **1.39 million measured sites**. Those figures come
from the corpus's scan, not from a measurement repeated for this article, and
they should be read as an order of magnitude. What does not move is the shape:
OpenSSL is the default TLS library of the Linux server estate. Apache httpd's `mod_ssl` links it. nginx links it unless
built against another library. HAProxy links it. Postfix and Dovecot link it
for SMTP and IMAP TLS. OpenVPN links it. The `openssl` CLI ships on almost
every distribution.

## Population one: the packaged estate

On a Linux host, OpenSSL is a package with a version, a changelog and a
security response. That is the good case. Distributions backport fixes into
the package version rather than following upstream release numbers. A host can
report `OpenSSL 3.0.13` and still carry a fix that upstream shipped in 3.0.21,
because the distributor applied the patch to its own build.

This is also the population that produces the most misleading inventories:
configuration management reports the package version, not the patch level.
Two hosts with the same `openssl version` string can differ on whether
CVE-2026-7383 is fixed. The only reliable check is the distributor's advisory
against the exact package build, or a rebuild from a known-fixed source.

## Population two: the embedded estate

The second population has no package manager. It has firmware images:
VPN concentrators, load balancers, NAS boxes, printers, IP cameras, baseboard
management controllers, industrial gateways, medical devices, point-of-sale
terminals. Each image contains a copy compiled by a vendor, often years before
the device shipped and updated — if at all — on a quarterly cadence at best.

This is where the arithmetic of a library bug becomes an estate problem. The
upstream fix is a two-line range check. The appliance fix is a vendor rebuild,
a regression cycle, a certification pass, a staged rollout, and a support
matrix that may exclude the model you own. Many devices will never receive it.
The library was fixed in June 2026; the firmware will not be.

## Population three: the forgotten estate

The third population is the one nobody lists: statically linked binaries,
vendor-supplied daemons with bundled `libssl.so`, container base images built
from an old distribution, and Windows applications shipping `libssl-3-x64.dll`
next to the executable.

Containers deserve their own line. A container image is a frozen filesystem.
Rebuilding the application does not rebuild the base image, and rebuilding the
base image does not rebuild the application's vendor layer. A registry can
hold thousands of images with the same vulnerable library and no label that
says so.

## Why the population is hard to count

Three properties defeat ordinary asset management:

1. **The library is not the product.** You inventory the appliance, not the
   eleven open-source components inside it.
2. **The version string is not the patch level.** Distributors backport, so
   the number on the host under-reports the fix.
3. **The dependency is transitive.** The service you wrote may never call
   OpenSSL; the database driver or SMTP library it loads does.

The result is a familiar asymmetry. The organisation can name every server it
owns and almost none of the OpenSSL copies it runs.

## What the population means for this CVE

CVE-2026-7383 is a Low-severity bug with a narrow trigger: an application must
hand the ASN.1 string converter an input on the order of half a gigabyte. Most
deployments will never do that. But the series is not only about the trigger.
It is about a library whose failure modes are inherited by every dependant,
and a fix that must travel through three populations with three different
clocks. The packaged estate patches in days; the firmware estate takes years;
the forgotten estate may never patch at all.

**Next: Part 3 — every protocol wears the same sleeve: what OpenSSL does
beyond HTTPS, and why certificate parsing sits under all of it.**