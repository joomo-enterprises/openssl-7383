#!/usr/bin/env python3
"""Labeled heroes for the 10-part OpenSSL CVE-2026-7383 disclosure."""
import os
import math
from PIL import Image, ImageDraw, ImageFont

DIR = "/mnt/d/k/internetworking/owlman/OpenSSL/images"
os.makedirs(DIR, exist_ok=True)
W, H = 1200, 675
BG = (13, 15, 20); PANEL = (24, 28, 40); PANEL2 = (32, 37, 54); GRID = (28, 33, 47)
BLUE = (96, 165, 250); CYAN = (80, 200, 230); RED = (240, 72, 62)
AMBER = (245, 184, 61); GREEN = (74, 222, 128); VIOLET = (139, 124, 246)
WHITE = (240, 242, 248); GREY = (150, 158, 178); DARKGREY = (100, 108, 130)
FDIR = "/usr/share/fonts/truetype/dejavu/"


def F(s, b=True):
    p = FDIR + ("DejaVuSans-Bold.ttf" if b else "DejaVuSans.ttf")
    if not os.path.exists(p):
        p = FDIR + "DejaVuSans.ttf"
    return ImageFont.truetype(p, s)


def new():
    img = Image.new("RGB", (W, H), BG); d = ImageDraw.Draw(img)
    for x in range(0, W, 60): d.line([(x, 0), (x, H)], fill=GRID, width=1)
    for y in range(0, H, 60): d.line([(0, y), (W, y)], fill=GRID, width=1)
    d.rectangle([0, 0, W, 10], fill=(20, 22, 30)); d.rectangle([0, H - 10, W, H], fill=(20, 22, 30))
    return img, d


def wrap(d, t, f, mw):
    out, cur = [], ""
    for w in t.split():
        x = (cur + " " + w).strip()
        if d.textlength(x, font=f) <= mw: cur = x
        else: out.append(cur); cur = w
    if cur: out.append(cur)
    return out


def header(d, t, s, c=BLUE):
    y = 24; f = F(33)
    for ln in wrap(d, t, f, 1080):
        d.text((60, y), ln, font=f, fill=c); y += 40
    d.text((60, y + 2), s, font=F(16, False), fill=GREY)
    return y + 28


def panel(d, x, y, w, h, fill=PANEL, outline=(52, 60, 84), width=2, radius=14):
    d.rounded_rectangle([x, y, x + w, y + h], radius=radius, fill=fill, outline=outline, width=width)


def center(d, cx, y, t, s, c, b=True):
    f = F(s, b); d.text((cx - d.textlength(t, font=f) / 2, y), t, font=f, fill=c)


def arrow(d, x1, y1, x2, y2, col=BLUE, w=3, size=10):
    d.line([(x1, y1), (x2, y2)], fill=col, width=w)
    a = math.atan2(y2 - y1, x2 - x1)
    p1 = (x2 - size * math.cos(a - math.pi / 6), y2 - size * math.sin(a - math.pi / 6))
    p2 = (x2 - size * math.cos(a + math.pi / 6), y2 - size * math.sin(a + math.pi / 6))
    d.polygon([p1, (x2, y2), p2], fill=col)


def box(d, x, y, w, h, t, s=None, c=BLUE, ts=18, ss=13):
    panel(d, x, y, w, h, outline=c, width=2)
    d.text((x + 16, y + 12), t, font=F(ts), fill=c)
    if s:
        yy = y + 12 + ts + 8
        for ln in wrap(d, s, F(ss, False), w - 32):
            d.text((x + 16, yy), ln, font=F(ss, False), fill=GREY); yy += ss + 6


def save(img, n): img.save(os.path.join(DIR, n), quality=92)


# cover
img, d = new()
d.text((70, 120), "OpenSSL", font=F(66), fill=CYAN)
d.text((70, 210), "The size that wraps to one byte", font=F(38), fill=WHITE)
d.text((70, 275), "OwlMan disclosure series — CVE-2026-7383", font=F(20, False), fill=GREY)
d.text((70, 318), "Ten parts: the library inside every lock, the ASN.1 string converter, and the June patch.", font=F(16, False), fill=DARKGREY)
for i in range(10):
    x = 70 + i * 52
    d.rounded_rectangle([x, 440, x + 38, 448], radius=4, fill=RED if i in (6, 7) else BLUE)
d.text((70, 472), "CWE-787 · OpenSSL Low · CISA-ADP 8.1 · fixed 3.5.7 / 4.0.1, 9 June 2026", font=F(16, False), fill=AMBER)
d.text((70, 512), "Last vulnerable: 3.5.6 (7 Apr 2026) and 4.0.0 (14 Apr 2026)", font=F(15, False), fill=GREY)
# faint padlock motif, right
d.arc([880, 180, 1090, 380], 180, 360, fill=(40, 70, 90), width=10)
d.rectangle([880, 260, 898, 330], fill=(40, 70, 90)); d.rectangle([1072, 260, 1090, 330], fill=(40, 70, 90))
d.rounded_rectangle([840, 300, 1130, 520], radius=18, outline=(45, 80, 100), width=4)
for i in range(3):
    d.rounded_rectangle([870, 335 + i * 55, 1100, 375 + i * 55], radius=6, outline=(45, 80, 100), width=2)
save(img, "cover-banner.jpg")

# p1 — library inside the lock
img, d = new()
header(d, "The library inside the lock",
       "libcrypto, libssl and a CLI — the component inside everybody else's door")
panel(d, 60, 150, 500, 380)
d.arc([200, 190, 420, 360], 180, 360, fill=CYAN, width=12)
d.rectangle([200, 250, 220, 330], fill=CYAN); d.rectangle([400, 250, 420, 330], fill=CYAN)
d.rounded_rectangle([150, 300, 470, 490], radius=18, fill=PANEL2, outline=CYAN, width=4)
for i, (t, c) in enumerate([("libssl", GREEN), ("libcrypto", BLUE), ("providers", VIOLET)]):
    d.rounded_rectangle([180, 330 + i * 48, 440, 368 + i * 48], radius=6, outline=c, width=2, fill=PANEL)
    d.text((200, 340 + i * 48), t, font=F(16), fill=c)
for i, (t, s, c) in enumerate([
        ("Every HTTPS handshake", "certificate parsing, key exchange, records", GREEN),
        ("Every X.509 name", "BMPString, UniversalString, UTF8String", BLUE),
        ("Every firmware image", "the copy nobody can patch", RED)]):
    box(d, 600, 160 + i * 120, 540, 100, t, s, c)
d.text((60, 555), "One dependency; the exposure is a population.", font=F(16, False), fill=AMBER)
save(img, "part1-hero.jpg")

# p2 — userbase
img, d = new()
header(d, "The sixty-five percent",
       "Three populations, three clocks, one library")
panel(d, 60, 150, 380, 380)
d.text((90, 180), "65%", font=F(72), fill=CYAN)
d.text((90, 275), "of web-server extensions", font=F(16), fill=WHITE)
d.text((90, 330), "1.39M", font=F(46), fill=BLUE)
d.text((90, 390), "measured sites (corpus figure)", font=F(14, False), fill=GREY)
d.text((90, 455), "One library, three estates.", font=F(14, False), fill=DARKGREY)
for i, (t, s, c) in enumerate([
        ("Packaged estate", "distro packages, backports, days to patch", GREEN),
        ("Embedded estate", "appliances, firmware, quarters to years", AMBER),
        ("Forgotten estate", "static binaries, containers, vendor DLLs", RED)]):
    box(d, 480, 160 + i * 120, 660, 100, t, s, c, ts=20, ss=14)
d.text((60, 555), "The fix travels at the speed of the slowest copy.", font=F(16, False), fill=WHITE)
save(img, "part2-userbase.jpg")

# p3 — uses
img, d = new()
header(d, "Every protocol wears the same sleeve",
       "HTTPS, mail, VPNs and QUIC all hand their bytes to the same ASN.1 layer")
panel(d, 60, 150, 1080, 380)
d.ellipse([500, 255, 700, 415], outline=AMBER, width=4, fill=PANEL2)
center(d, 600, 300, "ASN.1", 26, AMBER)
center(d, 600, 338, "X.509 · CMS · PKCS#12", 12, GREY, False)
corners = [(70, 175, "HTTPS / TLS", GREEN), (880, 175, "SMTP / S-MIME", BLUE),
           (70, 420, "VPN / IPsec", VIOLET), (880, 420, "QUIC / HTTP3", CYAN)]
for x, y, t, c in corners:
    d.rounded_rectangle([x, y, x + 250, y + 70], radius=10, outline=c, width=3, fill=PANEL)
    d.text((x + 18, y + 24), t, font=F(17), fill=c)
d.line([(320, 245), (520, 300)], fill=GREY, width=2)
d.line([(880, 245), (680, 300)], fill=GREY, width=2)
d.line([(320, 455), (520, 370)], fill=GREY, width=2)
d.line([(880, 455), (680, 370)], fill=GREY, width=2)
d.text((60, 552), "New transport, same parser. The string conversion sits under all of it.", font=F(15, False), fill=AMBER)
save(img, "part3-uses.jpg")

# p4 — alternatives
img, d = new()
header(d, "Four forks and one FIPS certificate",
       "What BoringSSL, LibreSSL, wolfSSL and mbedTLS win — and what they cost")
cards = [
    ("OpenSSL", ["distro default", "widest API", "FIPS provider", "support contracts"], GREEN),
    ("BoringSSL", ["Google scale", "no stable API", "no releases", "Chrome / Android"], BLUE),
    ("LibreSSL", ["OpenBSD clean", "smaller surface", "no FIPS", "narrow ecosystem"], CYAN),
    ("wolfSSL", ["embedded size", "FIPS module", "commercial licence", "small community"], AMBER),
    ("mbedTLS", ["Apache 2.0", "readable code", "no FIPS", "fewer protocols"], VIOLET),
]
for i, (name, lines, c) in enumerate(cards):
    x = 60 + i * 216
    panel(d, x, 150, 196, 350, outline=c, width=2)
    d.text((x + 14, 166), name, font=F(17), fill=c)
    for j, ln in enumerate(lines):
        d.text((x + 14, 215 + j * 52), "· " + ln, font=F(12, False), fill=WHITE)
d.text((60, 525), "OpenSSL wins on integration and certification, not on code elegance.", font=F(15, False), fill=WHITE)
d.text((60, 558), "None of the alternatives removes the C parser's arithmetic.", font=F(15, False), fill=AMBER)
save(img, "part4-alternatives.jpg")

# p5 — internals
img, d = new()
header(d, "A type system built from length fields",
       "Tag, length, value — and a conversion that must size its output in advance")
panel(d, 60, 150, 520, 380)
d.text((80, 166), "DER value", font=F(16), fill=CYAN)
rows = [("30", "SEQUENCE", BLUE), ("06", "OID", VIOLET), ("0C", "UTF8String", GREEN), ("30", "SET", BLUE)]
for i, (tag, name, c) in enumerate(rows):
    y = 205 + i * 62
    d.rounded_rectangle([90, y, 550, y + 46], radius=5, outline=c, width=2, fill=PANEL2)
    d.text((102, y + 12), tag, font=F(15), fill=c)
    d.text((150, y + 12), "len", font=F(15), fill=GREY)
    d.text((210, y + 12), name, font=F(15), fill=WHITE)
d.text((90, 470), "nested · definite lengths · four string encodings", font=F(12, False), fill=DARKGREY)
panel(d, 620, 150, 520, 380)
d.text((640, 166), "ASN1_mbstring_ncopy()", font=F(16), fill=CYAN)
steps = ["count characters", "check size limits", "pick output type", "size destination", "allocate + copy"]
for i, s in enumerate(steps):
    y = 205 + i * 60
    d.rounded_rectangle([640, y, 1120, y + 44], radius=5, outline=GREY if i < 3 else RED, width=2, fill=PANEL2)
    d.text((656, y + 11), "%d. %s" % (i + 1, s), font=F(14), fill=WHITE if i < 3 else RED)
d.text((640, 505), "outlen = nchar << 2", font=F(15), fill=AMBER)
d.text((60, 556), "The size is computed before the copy, in a signed int.", font=F(15, False), fill=AMBER)
save(img, "part5-internals.jpg")

# p6 — smaller failures
img, d = new()
header(d, "The same bug, four different doors",
       "Lifetime, selection, width, expansion — four boundaries, four CVEs")
doors = [
    ("CVE-2026-45447", "Lifetime", "empty PKCS#7 set frees a caller-owned BIO", "High", "3.5.7 / 4.0.1", RED),
    ("CVE-2026-9076", "Selection", "attacker-chosen cipher over-reads the KEK", "Low", "3.5.7 / 4.0.1", AMBER),
    ("CVE-2026-31789", "Width", "32-bit hex conversion overflows its size", "Low", "3.5.6 / 3.6.2", AMBER),
    ("CVE-2026-120667", "Expansion", "cached DER over INT_MAX re-encodes short", "Moderate", "4.0.4 / 4.1.1", RED),
]
for i, (cve, name, desc, sev, fix, c) in enumerate(doors):
    x = 60 + i * 276
    panel(d, x, 150, 256, 340, outline=c, width=2)
    d.text((x + 14, 164), name, font=F(22), fill=c)
    d.text((x + 14, 202), cve, font=F(13), fill=WHITE)
    for j, ln in enumerate(wrap(d, desc, F(13, False), 220)):
        d.text((x + 14, 245 + j * 20), ln, font=F(13, False), fill=GREY)
    d.text((x + 14, 330), "fixed: " + fix, font=F(12, False), fill=DARKGREY)
    d.text((x + 14, 430), "severity: " + sev, font=F(13), fill=c)
d.text((60, 525), "Each fix is local. The class is structural: ASN.1 gives the attacker all four at once.", font=F(15, False), fill=WHITE)
save(img, "part6-failures.jpg")

# p7 — fundamental flaw
img, d = new()
header(d, "The size that wraps to one byte",
       "CVE-2026-7383 — nchar << 2 overflows, malloc(1), then four gigabytes")
panel(d, 60, 150, 1080, 200)
d.text((85, 168), "UniversalString path", font=F(15), fill=CYAN)
d.text((85, 202), "nchar  = len >> 2", font=F(22), fill=WHITE)
d.text((85, 242), "outlen = nchar << 2", font=F(22), fill=WHITE)
d.text((85, 282), "nchar = 0x40000000  →  outlen = 0", font=F(20), fill=RED)
d.text((700, 202), "OPENSSL_malloc(1)", font=F(20), fill=AMBER)
d.text((700, 242), "write 4 × nchar bytes", font=F(20), fill=RED)
d.text((700, 282), "= 4 GiB past the block", font=F(20), fill=RED)
for i, (t, c) in enumerate([("count", BLUE), ("shift", AMBER), ("malloc", AMBER), ("copy", RED)]):
    x = 100 + i * 265
    panel(d, x, 390, 220, 70, outline=c, width=2)
    center(d, x + 110, 410, t, 18, c)
    if i < 3: arrow(d, x + 224, 425, x + 260, 425, col=GREY, w=2, size=7)
d.text((60, 500), "Advisory: no network protocol or certificate path reaches it.", font=F(15, False), fill=WHITE)
d.text((60, 535), "OpenSSL Low · CISA-ADP 8.1 · CWE-787 · needs a direct caller with ~0.5 GB input", font=F(14, False), fill=AMBER)
save(img, "part7-overflow.jpg")

# p8 — versions
img, d = new()
header(d, "The upgrade you already did was not the fix",
       "3.5.6 and 4.0.0 shipped in April 2026 — both vulnerable until 9 June")
d.line([(90, 280), (1110, 280)], fill=GREY, width=4)
nodes = [(170, "3.5.6", "7 Apr", RED), (390, "4.0.0", "14 Apr", RED),
         (610, "fix commit", "29 Apr", AMBER), (830, "3.5.7 / 4.0.1", "9 Jun", GREEN),
         (1050, "3.6.3 · 3.4.6", "9 Jun", GREEN)]
for x, t, dt, c in nodes:
    d.ellipse([x - 13, 267, x + 13, 293], fill=c)
    center(d, x, 225, t, 18, c)
    center(d, x, 305, dt, 13, GREY, False)
panel(d, 60, 370, 1080, 150)
d.text((85, 390), "Affected: 3.0.0–3.0.20 · 3.4.0–3.4.5 · 3.5.0–3.5.6 · 3.6.0–3.6.2 · 4.0.0", font=F(14), fill=WHITE)
d.text((85, 425), "Fixed: 3.0.21 · 3.4.6 · 3.5.7 · 3.6.3 · 4.0.1  (plus 1.1.1zh / 1.0.2zq, premium)", font=F(14), fill=GREEN)
d.text((85, 460), "3.1, 3.2, 3.3: out of support, not analysed — unknown, not safe", font=F(14), fill=AMBER)
d.text((60, 555), "The newest release is not the same thing as the fixed release.", font=F(16, False), fill=WHITE)
save(img, "part8-versions.jpg")

# p9 — chain
img, d = new()
header(d, "Half a gigabyte before the first write",
       "Seven steps from an application call to a corrupted heap")
chain = ["direct API call", "~0.5 GB input", "outlen wraps", "malloc(1)",
         "4 GiB copy", "heap corruption", "crash or control"]
for i, t in enumerate(chain):
    x = 60 + (i % 4) * 280
    y = 170 if i < 4 else 370
    if i >= 4: x = 900 - (i - 4) * 276
    c = RED if i >= 2 else BLUE
    panel(d, x, y, 240, 90, outline=c, width=2)
    for j, ln in enumerate(wrap(d, t, F(15, False), 200)):
        d.text((x + 18, y + 28 + j * 22), ln, font=F(15, False), fill=WHITE)
    if i == 3: arrow(d, x + 120, y + 94, 1020, 366, col=GREY, w=2, size=7)
    elif i < 3: arrow(d, x + 244, y + 45, x + 272, y + 45, col=GREY, w=2, size=7)
    elif i >= 5: arrow(d, x + 272, y + 45, x + 244, y + 45, col=GREY, w=2, size=7)
d.text((60, 500), "The crash is common. The controlled case is heap grooming — hard, not impossible.", font=F(14, False), fill=AMBER)
d.text((60, 535), "Delivery is the filter: request caps, mail limits and TLS handshakes cannot carry the input.", font=F(14, False), fill=GREY)
save(img, "part9-chain.jpg")

# p10 — remediation
img, d = new()
header(d, "The patch is public; the fleet is not",
       "Upgrade, backport, rebuild, bound the caller, inventory the copies")
rungs = [
    ("1", "Upgrade", "4.0.1 · 3.6.3 · 3.5.7 · 3.4.6 · 3.0.21", GREEN),
    ("2", "Check the distro", "advisory + exact package build", GREEN),
    ("3", "Rebuild embedded", "firmware, static binaries, containers", AMBER),
    ("4", "Bound the caller", "cap ASN.1 input before the conversion", AMBER),
    ("5", "Detect", "heap crash + large ASN.1 correlation", BLUE),
]
for i, (n, t, s, c) in enumerate(rungs):
    y = 150 + i * 76
    panel(d, 60, y, 760, 64, outline=c, width=2)
    d.text((82, y + 14), n, font=F(24), fill=c)
    d.text((130, y + 12), t, font=F(18), fill=WHITE)
    d.text((360, y + 18), s, font=F(13, False), fill=GREY)
d.polygon([(980, 170), (1090, 205), (1090, 300), (980, 350), (870, 300), (870, 205)], fill=PANEL2, outline=GREEN, width=4)
d.line([(935, 250), (965, 285), (1025, 212)], fill=GREEN, width=8)
d.text((870, 380), "fixed library", font=F(14), fill=GREEN)
d.text((870, 405), "is not fixed fleet", font=F(14), fill=AMBER)
d.text((60, 555), "The upstream repair is three comparisons. The downstream repair is a supply chain.", font=F(15, False), fill=WHITE)
save(img, "part10-fix.jpg")

print("wrote", len([f for f in os.listdir(DIR) if f.endswith('.jpg')]), "heroes")