# -*- coding: utf-8 -*-
"""Dry-run processor for */*.md marketing cleanup + author-name anonymization.

Confirmed rules:
  1. Detect the author name from self-intro lines ("我是X") and replace ALL
     mentions of it with "XXX".
  2. Remove marketing sign-off paragraphs:
       - contact solicitation: 加我/我的🛰️+handle, 备注, 扫码/二维码/微信号/报名
       - short platform/community promotion pitches: 特别感谢...平台|社群|圈|赚钱,
         顶峰会, 新媒体变现圈 (only short paragraphs, to spare long body sections)

Safe by design: body paragraphs that merely mention 🛰️/微信/平台/社群 as tools or
in passing are KEPT.

Usage:
  python md_clean.py                      # dry-run (no writes), report + sample diffs
  python md_clean.py --apply --limit 5    # apply to first 5 files (test)
  python md_clean.py --apply              # apply to all files
"""

from __future__ import annotations

import argparse
import difflib
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent

# ---------------------------------------------------------------------------
# Author-name detection
# ---------------------------------------------------------------------------
NAME_RE = re.compile(r"我是([^\s，。,.!！\n]{1,8})")
# captures that are clearly clauses, not names
CLASS_WORDS = set("的在是了过着我你他她它这那个什么怎么谁")
# role / noun phrases that follow "我是" but are NOT personal names
ROLE_WORDS = set("名位老师医生教练作家学生程序员经理主播达人商家作者创始人合伙人老板新手员工博主")
NONNAME_PREFIX = ("一名", "一位", "一个", "这位", "那位", "这个", "那个", "每个", "某个", "真正的",
                  "一名", "一位", "一个")
STOP_WORDS = {
    "XXX", "自己", "我们", "你们", "大家", "朋友", "学员", "达人", "商家", "作者",
    "创业者", "新手", "老板", "程序员",
}
MIN_NAME_LEN = 2


def detect_author_name(text: str, head_lines: int = 60, tail_lines: int = 50) -> str | None:
    """Return the most likely author name, or None."""
    lines = text.split("\n")
    sample = "\n".join(lines[:head_lines] + lines[-tail_lines:])
    counts: dict[str, int] = {}
    for m in NAME_RE.finditer(sample):
        name = m.group(1).strip()
        if len(name) < MIN_NAME_LEN:
            continue
        if name in STOP_WORDS:
            continue
        if CLASS_WORDS & set(name):
            continue
        if ROLE_WORDS & set(name):
            continue
        if name.startswith(NONNAME_PREFIX):
            continue
        counts[name] = counts.get(name, 0) + 1
    if not counts:
        return None
    best = max(counts.items(), key=lambda kv: (kv[1], len(kv[0])))
    return best[0]


# ---------------------------------------------------------------------------
# Author-name substitution (replace ALL mentions)
# ---------------------------------------------------------------------------
INTRO_VERBS = "是叫为乃即"


def replace_author(text: str, name: str):
    """Replace every mention of `name` with XXX.

    - names >= 3 chars: distinctive enough to plain-replace everywhere.
    - 2-char names: only when bounded on the left by start / intro verb /
      punctuation, and on the right by a non-Han char. This avoids mangling
      longer words while still catching "我是小林，".
    """
    if len(name) >= 3:
        return text.replace(name, "XXX"), text.count(name)
    pat = re.compile(
        r"(^|[" + INTRO_VERBS + r"]|[^\w一-鿿])(" + re.escape(name) + r")(?![一-鿿])",
        re.M,
    )
    return pat.subn(lambda m: m.group(1) + "XXX", text)


# ---------------------------------------------------------------------------
# Marketing detection
# ---------------------------------------------------------------------------
# Contact SOLICITATION (asking people to reach the author / sign up) — remove.
# Bare verbs like 加我/加你/联系我/找我 also appear in narrative body text
# ("主动联系我", "加我好友的朋友"), so they only trigger removal in short
# (<=200 char) paragraphs. Unambiguous markers (扫码/二维码/微信号/报名/备注)
# trigger removal regardless of length.
HANDLE = r"[A-Za-z0-9_]{5,20}"
_UNAMBIGUOUS = re.compile(r"扫码|二维码|微信号|报名|备注")
_CONTACT_ANCHOR = re.compile(
    r"(我的|添加我的|加我)(🛰️|微信)|"
    r"(加我|加你)(交流|🛰️|微信)|"
    r"加我好友(?!的)|"
    r"(🛰️|微信)[:：]\s*" + HANDLE + r"|"
    r"联系我们"
)
PLATFORM_WORDS = re.compile(r"平台|社群|圈|人脉|赚钱")
SHORT_LEN_LIMIT = 200  # never remove a body paragraph longer than this


def is_contact_solicitation(para: str) -> bool:
    if len(para) > SHORT_LEN_LIMIT:
        return False
    return bool(_UNAMBIGUOUS.search(para) or _CONTACT_ANCHOR.search(para))


def is_short_platform_pitch(para: str) -> bool:
    if len(para) > SHORT_LEN_LIMIT:
        return False
    if "特别感谢" in para and PLATFORM_WORDS.search(para):
        return True
    if "顶峰会" in para or "新媒体变现圈" in para:
        return True
    return False


def split_paras(text: str):
    parts = re.split(r"(\n\n+)", text)
    out = []
    pos = 0
    for p in parts:
        out.append((p, pos, pos + len(p)))
        pos += len(p)
    return out


def process_text(text: str):
    report = {"name": None, "name_replacements": 0, "paras_removed": 0, "removed_previews": [],
              "changed": False}

    author = detect_author_name(text)
    report["name"] = author

    result = text
    if author:
        result, n = replace_author(result, author)
        report["name_replacements"] = n

    paras = split_paras(result)
    keep_flags = [True] * len(paras)
    removed = 0
    for i, (p, _, _) in enumerate(paras):
        stripped = p.strip()
        if not stripped:
            continue
        if is_contact_solicitation(stripped) or is_short_platform_pitch(stripped):
            keep_flags[i] = False
            removed += 1
            report["removed_previews"].append(stripped[:70])

    new_text = "".join(p for (p, _, _), k in zip(paras, keep_flags) if k)
    new_text = re.sub(r"\n{3,}", "\n\n", new_text).strip() + "\n"

    report["paras_removed"] = removed
    report["changed"] = (new_text != text)
    return new_text, report


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--apply", action="store_true", help="actually write files")
    ap.add_argument("--limit", type=int, default=0, help="max files to process (0 = all)")
    ap.add_argument("--show", type=int, default=6, help="sample diffs to print")
    args = ap.parse_args()

    files = sorted(ROOT.glob("*/*.md"))
    if args.limit:
        files = files[: args.limit]

    changed_files = []
    total_paras = 0
    total_names = 0
    shown = 0

    for fp in files:
        try:
            text = fp.read_text(encoding="utf-8")
        except Exception as ex:
            print(f"SKIP (read error) {fp}: {ex}")
            continue
        new_text, report = process_text(text)
        if report["changed"]:
            changed_files.append(fp)
            total_paras += report["paras_removed"]
            total_names += report["name_replacements"]
            if shown < args.show:
                print(f"\n===== {fp} =====")
                print(f"author={report['name']} name_repl={report['name_replacements']} "
                      f"paras_removed={report['paras_removed']}")
                if report["removed_previews"]:
                    print(" removed:")
                    for prv in report["removed_previews"]:
                        print("   -", prv)
                diff = list(difflib.unified_diff(text.splitlines(), new_text.splitlines(),
                                                 lineterm="", n=1))
                print("\n".join(diff[:70]))
                if len(diff) > 70:
                    print(f"... ({len(diff)-70} more diff lines)")
                shown += 1

    print(f"\n=== SUMMARY ===")
    print(f"files scanned: {len(files)}")
    print(f"files changed: {len(changed_files)}")
    print(f"total name replacements: {total_names}")
    print(f"total paragraphs removed: {total_paras}")
    if args.apply:
        for fp in changed_files:
            text = fp.read_text(encoding="utf-8")
            new_text, _ = process_text(text)
            fp.write_text(new_text, encoding="utf-8")
        print(f"APPLIED to {len(changed_files)} files.")
    else:
        print("Dry-run only (no files written). Re-run with --apply to commit.")


if __name__ == "__main__":
    main()
