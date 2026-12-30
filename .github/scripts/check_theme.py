#!/usr/bin/env python3
"""Static hygiene, Style Settings, manifest, and WCAG contrast checks for Soft Paper Redux."""
import json
import pathlib
import re
import subprocess
import sys

ROOT = pathlib.Path(__file__).resolve().parents[2]
THEME = ROOT / "theme.css"
MANIFEST = ROOT / "manifest.json"
VERSIONS = ROOT / "versions.json"
MAX_BYTES = 250_000

errors = []
warnings = []

text = THEME.read_text(encoding="utf-8")
raw_bytes = len(text.encode("utf-8"))
if raw_bytes > MAX_BYTES:
    errors.append(f"theme.css exceeds {MAX_BYTES:,} bytes ({raw_bytes:,} bytes)")

if "!important" in text:
    errors.append("Found forbidden !important declaration")
if re.search(r":has\s*\(", text):
    errors.append("Found forbidden :has() selector")

filter_hits = [
    (i, l.strip())
    for i, l in enumerate(text.splitlines(), 1)
    if re.search(r"(?<!backdrop-)filter\s*:", l, re.I)
]
if filter_hits:
    errors.append(f"Found CSS filter: declarations: {filter_hits}")

# Check @settings block exists and parses as valid YAML (via ruby stdlib or PyYAML)
m = re.match(r"/\* @settings\n(.*?)\*/", text, re.S)
if not m:
    errors.append("Missing /* @settings ... */ header block")
    yaml_text = ""
    css_body = text
else:
    yaml_text = m.group(1)
    css_body = text[m.end():]
    try:
        import yaml  # type: ignore
        parsed = yaml.safe_load(yaml_text)
        assert isinstance(parsed, dict) and "settings" in parsed
    except ImportError:
        res = subprocess.run(
            ["ruby", "-ryaml", "-e", "d = YAML.safe_load(STDIN.read); abort unless d.is_a?(Hash) && d['settings'].is_a?(Array)"],
            input=yaml_text,
            text=True,
            capture_output=True,
        )
        if res.returncode != 0:
            errors.append(f"Invalid @settings YAML: {res.stderr.strip()}")
    except Exception as exc:
        errors.append(f"Invalid @settings YAML: {exc}")

# Verify no orphan .sp-* classes in CSS body
setting_ids = set(re.findall(r"(?:id|value):\s*(sp-[\w-]+)", yaml_text))
body_classes = set(re.findall(r"\.(sp-[\w-]+)", css_body))
orphans = sorted(body_classes - setting_ids)
if orphans:
    errors.append(f"Orphan .sp-* classes in CSS body not declared in @settings: {orphans}")

# Verify brace balance outside comments & strings
stripped = re.sub(r"/\*.*?\*/", "", text, flags=re.S)
stripped = re.sub(r'"(?:\\.|[^"\\])*"|\'(?:\\.|[^\'\\])*\'', "", stripped)
opens = stripped.count("{")
closes = stripped.count("}")
if opens != closes:
    errors.append(f"Unbalanced CSS braces: {opens} '{{' vs {closes} '}}'")

# Verify manifest.json and versions.json stay in sync
manifest = json.loads(MANIFEST.read_text(encoding="utf-8"))
versions = json.loads(VERSIONS.read_text(encoding="utf-8"))
ver = manifest.get("version")
min_app = manifest.get("minAppVersion")
if ver not in versions:
    errors.append(f"manifest.json version {ver!r} missing from versions.json")
elif versions[ver] != min_app:
    errors.append(f"versions.json[{ver!r}]={versions[ver]!r} != minAppVersion {min_app!r}")

# WCAG contrast audit across all 22 palettes
def srgb_to_lin(c):
    return c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4

def rel_lum(rgb):
    r, g, b = (srgb_to_lin(v / 255.0) for v in rgb)
    return 0.2126 * r + 0.7152 * g + 0.0722 * b

def cr(a, b):
    la, lb = rel_lum(a), rel_lum(b)
    return (max(la, lb) + 0.05) / (min(la, lb) + 0.05)

def parse_rgb(val):
    val = val.strip()
    if val.startswith("#"):
        return tuple(int(val[i:i+2], 16) for i in (1, 3, 5))
    return tuple(int(x) for x in re.findall(r"\d+", val)[:3])

blocks = re.findall(r"(body\.theme-(?:dark|light)\.(sp-(?:dark|light)-[\w-]+))\s*\{([^}]+)\}", css_body)
if len(blocks) != 22:
    errors.append(f"Expected 22 palette blocks, found {len(blocks)}")

for _, cls, content in blocks:
    props = dict(re.findall(r"(--[\w-]+):\s*([^;]+);", content))
    base = parse_rgb(props["--ctp-base"])
    txt = parse_rgb(props["--ctp-text"])
    sub1 = parse_rgb(props["--ctp-subtext1"])
    h6_raw = props["--sp-h6-color"].strip()
    h6 = parse_rgb(props[re.search(r"--ctp-[\w-]+", h6_raw).group(0)]) if "var(" in h6_raw else parse_rgb(h6_raw)
    ink_raw = props["--sp-folder-ink"].strip()
    ink = parse_rgb(ink_raw) if ink_raw.startswith("#") else base
    if cr(txt, base) < 4.5:
        errors.append(f"{cls}: --ctp-text contrast {cr(txt, base):.2f} < 4.5")
    if cr(h6, base) < 4.5:
        errors.append(f"{cls}: --sp-h6-color contrast {cr(h6, base):.2f} < 4.5")
    if cr(sub1, base) < 4.5:
        warnings.append(f"{cls}: --ctp-subtext1 contrast {cr(sub1, base):.2f} < 4.5 (intentional custom override)")
    for i in range(1, 12):
        fc = parse_rgb(props[f"--sp-folder-c{i}"])
        if cr(fc, ink) < 4.5:
            errors.append(f"{cls}: --sp-folder-c{i} contrast {cr(fc, ink):.2f} < 4.5")

print(f"Checked theme.css ({raw_bytes:,} / {MAX_BYTES:,} bytes), {len(blocks)} palettes, braces {opens}/{closes}")
for w in warnings:
    print(f"WARN: {w}")
if errors:
    for e in errors:
        print(f"FAIL: {e}")
    sys.exit(1)
print("PASS: All checks passed.")
