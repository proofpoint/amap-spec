#!/usr/bin/env python3
"""22-site-check.py: the mechanical part of step 22's acceptance.

Run from the repository root:

    python3 revision/steps/22-site-check.py [BASE]

BASE is the git ref the step started from (default: rev-01). The script reads
site/src/*.html as they are in the working tree and checks:

  C1  every "§ Name" citation names a section of the core draft or of the
      companion, and a citation of a section only the companion has sits on a
      line that says "companion";
  C2  no stale term remains (attestation's form values, the frozen file's
      section numbers, demoted mechanism, the SemVer MINOR/MAJOR rule, the
      claim that AMMP adds nothing to the wire, the old header-field names);
  C3  every line that mentions "attestation" also mentions the stamp, and every
      line that gives "2" as a contract_version value also names the -00 or
      the pre-IETF history;
  C4  a line that names the -01 or the companion and says posted, submitted or
      adopted also says it is not posted (or in preparation);
  C5  the terms the brief requires are present on the pages it names;
  C6  every line of BASE's site/src that names AMAP (the deliberate "formerly
      AMAP" notes) is still present, verbatim, in the same page;
  C7  no host path and no e-mail address other than the existing security
      contact.

It proves only what a grep can. Whether each sentence agrees with the draft
is the verifier's reading, against the citations in the plan.
"""
import glob
import html
import os
import re
import subprocess
import sys

ROOT = os.getcwd()
BASE = sys.argv[1] if len(sys.argv) > 1 else "rev-01"
PAGES = sorted(glob.glob(os.path.join(ROOT, "site", "src", "*.html")))
fails = []


def fail(msg):
    fails.append(msg)


def section_names(path):
    t = open(os.path.join(ROOT, path), encoding="utf-8").read()
    out = []
    for m in re.findall(r"<section\b[^>]*>\s*<name>(.*?)</name>", t, re.S):
        out.append(re.sub(r"\s+", " ", re.sub(r"<[^>]+>", "", m)).strip())
    return out


core = section_names("draft/draft-amap.xml")
comp = section_names("draft/peer/draft-ammp-peer.xml")

lines = {}
for p in PAGES:
    lines[os.path.basename(p)] = open(p, encoding="utf-8").read().split("\n")

# C1
for page, ls in lines.items():
    for i, line in enumerate(ls, 1):
        for m in re.finditer(r"§ ([A-Z][^)<.;,\"]*)", line):
            c = html.unescape(m.group(1)).strip()
            in_core = any(c in n for n in core)
            in_comp = any(c in n for n in comp)
            if not (in_core or in_comp):
                fail(f"C1 {page}:{i}: § {c!r} is no section name in either draft")
            elif in_comp and not in_core and "companion" not in line.lower():
                fail(f"C1 {page}:{i}: § {c!r} is a companion section, and the line does not say companion")

# C2
STALE = [
    (r"self-stamp", "attestation's old form value"),
    (r"<code>verifiable</code>", "attestation's old form value"),
    (r"peer-origin §", "a frozen file's section number"),
    (r"section of the Internet-Draft", "the profile is now the companion draft"),
    (r"O_EXCL|pinned parent|non-blocking open", "mechanism the -01 demoted"),
    (r"\bMINOR\b|\bMAJOR\b", "the SemVer rule the -01 does not state"),
    (r"since v3\.0\.0", "a contract version the -01 body no longer carries"),
    (r"adds nothing to the (wire|mail)", "the -01's stamp leaves the host"),
    (r"AI-authored", "the sentence the stamp made false"),
    (r"AMAP-Peer", "the old header-field names"),
    (r"(currently|is) <code>\"2\"", "\"2\" as the current wire version"),
]
for page, ls in lines.items():
    for i, line in enumerate(ls, 1):
        for pat, why in STALE:
            if re.search(pat, line):
                fail(f"C2 {page}:{i}: /{pat}/ ({why})")

# C3
for page, ls in lines.items():
    for i, line in enumerate(ls, 1):
        if re.search(r"attestation", line, re.I) and not re.search(r"stamp", line, re.I):
            fail(f"C3 {page}:{i}: names attestation without the stamp")
        if re.search(r'(?<![=\w])"2"', line) and not re.search(r"-00|2\.0\.0|3\.0\.0", line):
            fail(f"C3 {page}:{i}: gives \"2\" without naming the -00 or the history")

# C4
for page, ls in lines.items():
    for i, line in enumerate(ls, 1):
        if re.search(r"ammp-01|ammp-peer|\bcompanion\b|the -01\b", line, re.I) and \
                re.search(r"\b(posted|submitted|adopted)\b", line, re.I) and \
                not re.search(r"not posted|neither is posted|not yet posted|in preparation", line, re.I):
            fail(f"C4 {page}:{i}: names the -01 or the companion with posted/submitted/adopted, and not 'not posted'")

# C5
REQUIRED = {
    "glossary.html": [r'id="stamp"', r"possibly_sent", r'<code>"1"</code>', r"companion"],
    "identity.html": [r"Agent-of", r"AMMP-Mediated-By", r"DKIM", r"next step"],
    "implementers.html": [r"possibly_sent", r'<code>"1"</code>', r"draft-rapp-ammp-peer-00", r"IMPLEMENTING\.md", r"64"],
    "changelog.html": [r'<code>"1"</code>', r"draft-rapp-ammp-01", r"draft-rapp-ammp-peer-00", r"JWS",
                       r"AMMP-Peer-Statement", r"Permanent", r"64", r"possibly_sent", r"<code>stamp</code>"],
    "status.html": [r"draft-rapp-ammp-01", r"draft-rapp-ammp-peer-00", r"changelog\.html"],
    "ietf.html": [r"draft-rapp-ammp-peer-00", r"JWS", r"AMMP-Peer-", r"Permanent", r"possibly_sent", r"stamp", r"#25"],
    "validator.html": [r'"1"', r"JWS"],
}
for page, pats in REQUIRED.items():
    text = "\n".join(lines.get(page, []))
    for pat in pats:
        if not re.search(pat, text):
            fail(f"C5 {page}: /{pat}/ not found")

# C6
for p in PAGES:
    name = os.path.basename(p)
    try:
        base = subprocess.run(["git", "show", f"{BASE}:site/src/{name}"], capture_output=True,
                              text=True, check=True).stdout.split("\n")
    except subprocess.CalledProcessError:
        continue
    for bl in base:
        if re.search(r"\bAMAP\b", bl) and bl not in lines[name]:
            fail(f"C6 {name}: a 'formerly AMAP' line changed: {bl.strip()[:90]}...")

# C7
for page, ls in lines.items():
    for i, line in enumerate(ls, 1):
        if re.search(r"/home/|/Users/|[A-Za-z]:\\\\", line):
            fail(f"C7 {page}:{i}: host path")
        for addr in re.findall(r"[\w.+-]+@[\w-]+\.[\w.-]+", line):
            if addr != "resero-labs@proofpoint.com":
                fail(f"C7 {page}:{i}: e-mail address {addr}")

for f in fails:
    print("FAIL", f)
print(f"22-site-check: {len(PAGES)} pages, {len(fails)} failures")
sys.exit(1 if fails else 0)
