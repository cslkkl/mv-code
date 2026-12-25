#!/usr/bin/env python3
"""最小 Markdown 相对链接校验（零第三方依赖）。

用法: python scripts/check_markdown_links.py
退出码: 0 = 全部可解析；1 = 有断链。
"""

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
LINK_RE = re.compile(r"!?\[[^\]]*\]\(([^)\s]+)(?:\s+\"[^\"]*\")?\)")


def main() -> int:
    errors = 0
    checked = 0
    for md in sorted(ROOT.rglob("*.md")):
        if ".git" in md.parts:
            continue
        # assets/templates 是用户模板，示例里有 [标题](链接) 这种占位，不是真链接。
        if md.is_relative_to(ROOT / "assets" / "templates"):
            continue
        text = md.read_text(encoding="utf-8")
        for m in LINK_RE.finditer(text):
            target = m.group(1).strip()
            if target.startswith(("http://", "https://", "mailto:", "#")):
                continue
            target = target.split("#", 1)[0].strip("<>")
            if not target:
                continue
            checked += 1
            p = (md.parent / target).resolve()
            if not p.exists():
                errors += 1
                print(f"{md.relative_to(ROOT)}: broken link -> {target}")
    print(f"checked {checked} links, {errors} errors")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
