#!/usr/bin/env python3
"""Build the mongosh ingest payload for the OpenSSL CVE-2026-7383 series."""
import json
import re
import os
import sys

import markdown

SRC = "/mnt/d/k/internetworking/owlman/OpenSSL"
PRODUCT = "openssl"
TOPIC_ID = "6b05f6dcdb3012c767d50e70"   # core-infrastructure (NOT routing ...6f)
USER_ID = "20662f7bd5163d58b8a8cc15"

FIG1 = ('<figure class="article-fig" style="margin-top:1rem">'
        '<img src="https://owlman.info/assets/img/%s/%s" alt=""></figure>')
FIG2 = ('<figure class="article-fig">'
        '<img src="/assets/img/%s/v1/%s" alt="" loading="lazy"></figure>')

HERO = {
    1: "part1-hero.jpg", 2: "part2-userbase.jpg", 3: "part3-uses.jpg",
    4: "part4-alternatives.jpg", 5: "part5-internals.jpg",
    6: "part6-failures.jpg", 7: "part7-overflow.jpg",
    8: "part8-versions.jpg", 9: "part9-chain.jpg", 10: "part10-fix.jpg",
}

HOMETEXT = {
    1: "OpenSSL is the cryptography library inside almost everything — two libraries, a CLI, and a dependency inherited by every product that links it. This series is about a signed size calculation in its ASN.1 string converter, and a fix that arrived two months after the \"current\" release.",
    2: "OpenSSL has no customers, only dependants: packaged distros, appliance firmware and the static copies nobody inventories. The fix is three comparisons; reaching every copy is the hard part.",
    3: "HTTPS is the visible use. The same library also terminates mail, VPNs and management planes — and every one of them hands it ASN.1.",
    4: "BoringSSL, LibreSSL, wolfSSL and mbedTLS each win something. None replaces OpenSSL's integration, certification and default-position moat.",
    5: "Tag, length, value: how ASN.1 becomes C structures, how the mbstring conversion sizes its output, and where big-number and TLS hazards sit.",
    6: "The same module, four boundaries: a PKCS#7 use-after-free, a CMS over-read, a 32-bit hex overflow and a four-gigabyte re-encoding bug.",
    7: "CVE-2026-7383 in full: nchar << 2 wraps at 2^30, malloc(1), four gigabytes of write — Low severity, no protocol path, and a correction to the corpus.",
    8: "3.5.6 and 4.0.0 shipped in April 2026 and were vulnerable. The fix is in 3.5.7/4.0.1, released 9 June. \"Latest\" was not \"fixed\".",
    9: "Seven steps from an application call to a corrupted heap, and the reason the first step is the hardest: half a gigabyte of input the application must actually accept.",
    10: "Upgrade, check the distro, rebuild the embedded estate, bound the caller, detect the crash. The patch is public; the fleet is the remaining work.",
}


def build_story(part_no: int) -> dict:
    path = os.path.join(SRC, f"part-{part_no:02d}.md")
    with open(path, encoding="utf-8") as fh:
        text = fh.read()

    fm = re.match(r"^---\n(.*?)\n---\n", text, re.S)
    meta = dict(re.findall(r'^(\w+):\s*"?(.*?)"?\s*$', fm.group(1), re.M))
    body = text[fm.end():]

    body = re.sub(r"^# .*$\n", "", body, count=1, flags=re.M)
    body = re.sub(r"!\[[^\]]*\]\(images/[^)]+\)\n?", "", body, count=1)

    html = markdown.markdown(body, extensions=["tables", "fenced_code", "sane_lists", "nl2br"])

    fig1 = FIG1 % (PRODUCT, HERO[part_no])
    fig2 = FIG2 % (PRODUCT, f"part{part_no}.jpg")
    mnext = re.search(r"<p><strong>Next:", html)
    if mnext:
        html = html[:mnext.start()] + fig2 + "\n" + html[mnext.start():]
    else:
        html = html + "\n" + fig2

    bodytext = (fig1 + "\n" + html).strip()
    hometext = " ".join(HOMETEXT[part_no].split())

    print(f"part-{part_no:02d}: slug={meta['slug']} bodychars={len(bodytext)}")

    return {
        "title": meta["title"],
        "slug": meta["slug"],
        "hometext": hometext,
        "bodytext": bodytext,
        "status": "published",
        "comments_enabled": 1,
        "counter": 0,
        "rating_sum": 0,
        "rating_count": 0,
        "language": "en",
        "category_id": 413,
        "legacy_id": None,
        "author_name": "Site Admin",
    }


stories = [build_story(n) for n in range(1, 11)]

if len(sys.argv) >= 3 and sys.argv[1] == "--update":
    n = int(sys.argv[2])
    one = build_story(n)
    js = """const s = %s;
const r = db.stories.updateOne({slug: s.slug}, {$set: {
  bodytext: s.bodytext, hometext: s.hometext, title: s.title,
  updated_at: new Date()
}});
print("matched=" + r.matchedCount + " modified=" + r.modifiedCount);
""" % json.dumps(one, indent=1)
    out = "/home/sardius/.hermes/cache/scratch/openssl-update-part%02d.js" % n
    with open(out, "w", encoding="utf-8") as fh:
        fh.write(js)
    print("Wrote", out)
    raise SystemExit(0)

js = """const now = new Date();
const topic = ObjectId("%s");
const user = ObjectId("%s");
const stories = %s;
let inserted = 0, updated = 0;
for (const s of stories) {
  s.topic_id = topic; s.user_id = user; delete s._id;
  s.published_at = new Date(now); s.created_at = new Date(); s.updated_at = new Date();
  const r = db.stories.updateOne({slug: s.slug}, {$set: s}, {upsert: true});
  if (r.upsertedCount) inserted++; else if (r.modifiedCount) updated++;
}
print("inserted=" + inserted + " modified=" + updated);
""" % (TOPIC_ID, USER_ID, json.dumps(stories, indent=1))

out = "/home/sardius/.hermes/cache/scratch/openssl-ingest.js"
with open(out, "w", encoding="utf-8") as fh:
    fh.write(js)
print("Wrote", out, "(", len(js), "bytes )")