"""Run this after every UFO export from FontCreator, before building.

FontCreator is the master design file. This script puts back the settings
Google Fonts needs that a FontCreator export does not carry (or may reset),
and warns about anything it cannot fix on its own.

Usage (from the sources folder):
    python prepare_ufo.py
    gftools builder config.yaml
"""
import sys
import ufoLib2

UFO = "CSUAvvaShenouda-Regular.ufo"
REPO = "https://github.com/Tasgeel-MediaWorks/csu-avva-shenouda"

changes, warnings = [], []

# Win descent must be a positive number. A negative value (-644) makes the UFO
# unreadable and turns into 64892 in a .ttf, so fix it before opening.
import plistlib
_info_path = f"{UFO}/fontinfo.plist"
with open(_info_path, "rb") as f:
    _raw = plistlib.load(f)
if _raw.get("openTypeOS2WinDescent", 0) < 0:
    warnings.append(f"Win descent is {_raw['openTypeOS2WinDescent']} in FontCreator. It must be positive ({abs(_raw['openTypeOS2WinDescent'])}).")
    _raw["openTypeOS2WinDescent"] = abs(_raw["openTypeOS2WinDescent"])
    with open(_info_path, "wb") as f:
        plistlib.dump(_raw, f)

font = ufoLib2.Font.open(UFO)
info = font.info


def _norm(v):
    if isinstance(v, list):
        return [_norm(x) for x in v]
    if hasattr(v, "rangeMaxPPEM"):   # gasp record object
        return {"rangeMaxPPEM": v.rangeMaxPPEM, "rangeGaspBehavior": [int(b) for b in v.rangeGaspBehavior]}
    return v


def setinfo(attr, value):
    if _norm(getattr(info, attr)) != _norm(value):
        changes.append(f"{attr}: {getattr(info, attr)!r} -> {value!r}")
        setattr(info, attr, value)


# Names, licensing, version
setinfo("familyName", "CSU Avva Shenouda")
setinfo("copyright", f"Copyright 2026 The CSU Avva Shenouda Project Authors ({REPO})")
setinfo("openTypeOS2VendorID", "TSGL")
setinfo("openTypeNameLicense", "This Font Software is licensed under the SIL Open Font License, Version 1.1.")
setinfo("openTypeNameLicenseURL", "https://openfontlicense.org")
setinfo("trademark", None)
setinfo("versionMajor", 1)             # font version 1.231 (FontCreator exports 1.15139)
setinfo("versionMinor", 231)
setinfo("openTypeNameVersion", None)   # the build writes "Version x.yyy"
setinfo("openTypeNameUniqueID", None)

# Vertical metrics (Google Fonts schema: hhea == typo, line gap 0,
# win values cover the tallest/deepest glyph)
setinfo("openTypeHheaAscender", 1966)
setinfo("openTypeHheaDescender", -644)
setinfo("openTypeHheaLineGap", 0)
setinfo("openTypeOS2TypoAscender", 1966)
setinfo("openTypeOS2TypoDescender", -644)
setinfo("openTypeOS2TypoLineGap", 0)
setinfo("openTypeOS2WinAscent", 1966)
setinfo("openTypeOS2WinDescent", 644)
setinfo("openTypeOS2Selection", [7])   # USE_TYPO_METRICS
setinfo("openTypeGaspRangeRecords", [{"rangeMaxPPEM": 65535, "rangeGaspBehavior": [0, 1, 2, 3]}])

# Build settings FontCreator has no place for
font.lib["com.github.googlei18n.ufo2ft.useProductionNames"] = True
font.lib["com.github.googlei18n.ufo2ft.featureWriters"] = []   # features.fea is complete
font.lib["public.openTypeMeta"] = {"dlng": ["Copt"], "slng": ["Copt", "Grek", "Latn"]}

# Digits all share one width (tabular), so they must not kern against each other
DIGITS = {"zero", "one", "two", "three", "four", "five", "six", "seven", "eight", "nine"}
def _members(n):
    return set(font.groups.get(n, [n]))
for (l, r) in list(font.kerning.keys()):
    if _members(l) & DIGITS and _members(r) & DIGITS:
        changes.append(f"removed digit kerning {l} {r} {font.kerning[(l, r)]}")
        del font.kerning[(l, r)]
import re as _re
_fea = font.features.text
_new = _re.sub(r"^[ \t]*pos (?:zero|one|two|three|four|five|six|seven|eight|nine) (?:zero|one|two|three|four|five|six|seven|eight|nine) -?\d+;[ \t]*\n", "", _fea, flags=_re.M)
if _new != _fea:
    changes.append("removed digit kerning from features.fea")
    font.features.text = _new

# Encoding clean-up: no Private Use Area codes, no soft hyphen
for g in font:
    keep = [c for c in g.unicodes if not (0xE000 <= c <= 0xF8FF) and c != 0x00AD]
    if keep != g.unicodes:
        changes.append(f"removed PUA/soft-hyphen code(s) from {g.name}")
        g.unicodes = keep

# .notdef: the FontCreator UFO export leaves it blank, so draw the standard box
nd = font[".notdef"] if ".notdef" in font else font.newGlyph(".notdef")
if not (nd.contours or nd.components):
    nd.width = 1345
    pen = nd.getPen()
    for pts in ([(100, 0), (100, 1341), (1245, 1341), (1245, 0)],        # outer, clockwise
                [(200, 100), (1145, 100), (1145, 1241), (200, 1241)]):   # inner, counter-clockwise
        pen.moveTo(pts[0])
        for p in pts[1:]:
            pen.lineTo(p)
        pen.closePath()
    changes.append("drew the .notdef box")

# Dotted circle: let cedilla and horn attach to it
fea = font.features.text
for mark, anchor in (("cedilla", "600 0"), ("horn", "1000 900")):
    if f"pos base dottedcircle <anchor {anchor}> mark @{mark};" in fea:
        continue
    lines = fea.splitlines(keepends=True)
    last = max((i for i, l in enumerate(lines)
                if l.strip().startswith("pos base") and f"mark @{mark};" in l), default=None)
    if last is None:
        warnings.append(f"No @{mark} mark positioning found in features.fea; dotted circle not updated.")
        continue
    lines.insert(last + 1, f"    pos base dottedcircle <anchor {anchor}> mark @{mark};\n")
    fea = "".join(lines)
    changes.append(f"added {mark} position to dottedcircle")
font.features.text = fea   # saved with the font below

# Empty leftover glyphs that only existed as PUA slots
for g in list(font):
    if (g.name.startswith(("uniE", "uniF")) and not g.unicodes
            and not g.contours and not g.components and g.name not in fea):
        changes.append(f"deleted empty glyph {g.name}")
        del font[g.name]

# Things to fix in FontCreator itself
for g in font:
    seen = set()
    for c in g.components:
        key = (c.baseGlyph, tuple(c.transformation))
        if key in seen:
            warnings.append(f"{g.name} uses {c.baseGlyph} twice in the same spot. Delete the extra copy.")
        seen.add(key)
for mark in ("cedilla", "horn"):
    if f"pos base dottedcircle" not in fea or not any(
            "dottedcircle" in line and f"@{mark};" in line for line in fea.splitlines()):
        warnings.append(f"dottedcircle has no {mark} anchor in the mark positioning, so that mark can't attach to it.")
bounds = [font[g.name].getBounds(font) for g in font]
bounds = [b for b in bounds if b]
ymax, ymin = max(b.yMax for b in bounds), min(b.yMin for b in bounds)
if ymax > 1966 or ymin < -644:
    warnings.append(f"Glyphs now reach {ymax:.0f} / {ymin:.0f}. Raise the metrics in this script to match, or the tallest/deepest glyphs may clip.")
nd = font[".notdef"] if ".notdef" in font else None
if nd is None or not (nd.contours or nd.components):
    warnings.append(".notdef is empty in this export. Draw a box in it in FontCreator, or Font Bakery will FAIL.")
for name in ("Cross", "Equal_Sides_Cross", "God_Name"):
    if name in font and not font[name].unicodes:
        warnings.append(f"{name} has no codepoint and no feature uses it, so nobody can type it.")

font.save(overwrite=True)

print(f"{len(changes)} setting(s) applied.")
for c in changes:
    print("  -", c)
if warnings:
    print("\nCheck in FontCreator:")
    for w in warnings:
        print("  !", w)
print("\nNext: gftools builder config.yaml")
sys.exit(0)
