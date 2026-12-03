#!/usr/bin/env bash
# ฟอนต์ซับ Kanit / Sarabun (thai + latin) → /home/claude/fonts ตามที่ code/render.py ใช้
set -e
mkdir -p /tmp/fnt /home/claude/fonts && cd /tmp/fnt
npm i -s @fontsource/kanit@5 @fontsource/sarabun@5 >/dev/null
pip install -q --break-system-packages fonttools brotli
python3 - <<'PY'
from fontTools.ttLib import TTFont
from fontTools.merge import Merger
for fam, out in (("kanit", "kanit-600-full.ttf"), ("sarabun", "sarabun-600-full.ttf")):
    parts = []
    for sub in ("thai", "latin"):
        f = TTFont(f"node_modules/@fontsource/{fam}/files/{fam}-{sub}-600-normal.woff2"); f.flavor = None
        p = f"/tmp/fnt/{fam}-{sub}.ttf"; f.save(p); parts.append(p)
    Merger().merge(parts).save(f"/home/claude/fonts/{out}")
PY
echo "fonts ready"
