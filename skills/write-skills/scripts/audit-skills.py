#!/usr/bin/env python3
"""库级审计：批量检查 skill 的 PDCA 合规度、模板覆盖与交叉引用。

用法：
    python3 audit-skills.py                 # 审计当前目录下所有 skill
    python3 audit-skills.py --root ~/.codebuddy/skills
    python3 audit-skills.py --only test-design,write-skills
    python3 audit-skills.py --json          # 机器可读输出

退出码：0 全部合规；1 存在不合规；2 参数或路径错误。

判定口径：
- 任务型 skill：SKILL.md 含 PDCA 六列表或声明按 PDCA 运行。
- 模板阶段：优先按 SKILL.md「Templates 与交付物审查」表的阶段列判定，
  无该表时退化为文件名前缀 p-/d-/c-/a-/f-。
- 交叉引用：引用路径在本 skill 内不存在时，若同一行提到其他已存在 skill 名，
  视为跨 skill 引用，不算悬空。
"""
import argparse
import json
import os
import re
import sys

SIX_COL = re.compile(r"阶段\s*\|\s*目标\s*\|\s*关键动作\s*\|\s*交付物\s*\|\s*模板\s*\|\s*完成判定")
PDCA_ROW = re.compile(r"\|\s*\*\*\s*([PDCA])[^*]*\*\*\s*\|")
REF = re.compile(r"(?:references|templates|scripts)/[A-Za-z0-9_.\-]+\.(?:md|py)")
TMPL_ROW = re.compile(r"\|\s*`?(?:templates/)?([A-Za-z0-9_.\-]+\.md)`?\s*\|\s*([^|]+?)\s*\|")


def read(path):
    with open(path, encoding="utf-8", errors="ignore") as f:
        return f.read()


def audit_skill(root, name):
    d = os.path.join(root, name)
    skill_md = os.path.join(d, "SKILL.md")
    if not os.path.isfile(skill_md):
        return None
    text = read(skill_md)

    fm = text.lstrip().startswith("---")
    has_name = re.search(r"^name:\s*\S+", text, re.M) is not None
    has_dn = re.search(r"^display_name:", text, re.M) is not None
    has_desc = re.search(r"^description:\s*\S+", text, re.M) is not None

    six = SIX_COL.search(text.replace("｜", "|")) is not None
    stages = set(m.group(1) for m in PDCA_ROW.finditer(text))
    task_type = six or "PDCA" in text[:1500]

    checklist = os.path.isfile(os.path.join(d, "references", "check-checklist.md"))
    final_rev = os.path.isfile(os.path.join(d, "templates", "f-final-review.md"))

    # 模板阶段覆盖：先解析模板表，再退化到前缀
    tmpl_dir = os.path.join(d, "templates")
    tmpls = sorted(os.listdir(tmpl_dir)) if os.path.isdir(tmpl_dir) else []
    stage_of = {}
    for m in TMPL_ROW.finditer(text):
        fname, stage = m.group(1), m.group(2).strip().upper()
        if fname in tmpls and stage and stage[0] in "PDCA" and len(stage) <= 4:
            stage_of.setdefault(fname, stage[0])
    for t in tmpls:
        low = t.lower()
        for s in "PDCA":
            if low.startswith(s + "-"):
                stage_of.setdefault(t, s)
    covered = set(stage_of.values())

    # 交叉引用（跨 skill 引用不算悬空）
    others = [o for o in os.listdir(root)
              if o != name and os.path.isdir(os.path.join(root, o))]
    missing = []
    for f in sorted(set(REF.findall(text))):
        if os.path.isfile(os.path.join(d, f)):
            continue
        line = next((ln for ln in text.splitlines() if f in ln), "")
        if any(o in line for o in others):
            continue
        missing.append(f)

    problems = []
    if task_type:
        if not fm:
            problems.append("frontmatter 缺失")
        if not has_name:
            problems.append("name 缺失")
        if not has_dn:
            problems.append("display_name 缺失")
        if not has_desc:
            problems.append("description 缺失")
        if not six:
            problems.append("PDCA 六列表缺失")
        for s in "PDCA":
            if s not in stages:
                problems.append(f"PDCA 缺 {s} 行")
        if not checklist:
            problems.append("check-checklist.md 缺失")
        if not final_rev:
            problems.append("f-final-review.md 缺失")
        for s in "PDCA":
            if s not in covered:
                problems.append(f"缺 {s} 阶段模板")
    if missing:
        problems.append("悬空引用 " + ",".join(missing))

    return {
        "skill": name,
        "type": "任务型" if task_type else "工具/知识型",
        "frontmatter": all([fm, has_name, has_dn, has_desc]),
        "six_col": six,
        "pdca_rows": "".join(s for s in "PDCA" if s in stages),
        "checklist": checklist,
        "final_review": final_rev,
        "template_stages": "".join(s for s in "PDCA" if s in covered),
        "refs": len(os.listdir(os.path.join(d, "references")))
        if os.path.isdir(os.path.join(d, "references")) else 0,
        "templates": len(tmpls),
        "missing_refs": missing,
        "ok": not problems,
        "problems": problems,
    }


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--root", default=os.getcwd())
    ap.add_argument("--only", default="")
    ap.add_argument("--json", action="store_true")
    ap.add_argument("--include-tools", action="store_true",
                    help="同时列出工具/知识型 skill（默认只审任务型）")
    args = ap.parse_args()

    root = os.path.expanduser(args.root)
    if not os.path.isdir(root):
        print(f"路径不存在: {root}", file=sys.stderr)
        return 2

    names = sorted(args.only.split(",")) if args.only else sorted(
        n for n in os.listdir(root) if os.path.isdir(os.path.join(root, n)))

    rows = [r for r in (audit_skill(root, n) for n in names) if r]
    if not args.include_tools:
        rows = [r for r in rows if r["type"] == "任务型"]
    if args.json:
        print(json.dumps(rows, ensure_ascii=False, indent=2))
    else:
        hdr = (f"{'skill':32}{'类型':10}{'fm':>4}{'6列':>5}{'行':>5}"
               f"{'ck':>4}{'fr':>4}{'模板':>6}{'ref':>4}{'tpl':>4}{'悬空':>5}  结论")
        print(hdr)
        print("-" * (len(hdr) + 6))
        for r in rows:
            print(f"{r['skill']:32}{r['type']:10}{int(r['frontmatter']):>4}"
                  f"{int(r['six_col']):>5}{r['pdca_rows']:>5}{int(r['checklist']):>4}"
                  f"{int(r['final_review']):>4}{r['template_stages']:>6}"
                  f"{r['refs']:>4}{r['templates']:>4}{len(r['missing_refs']):>5}"
                  f"  {'OK' if r['ok'] else 'FAIL: ' + '; '.join(r['problems'])}")
        bad_n = sum(1 for r in rows if not r["ok"])
        print()
        print(f"合计 {len(rows)} 个 skill，合规 {len(rows) - bad_n}，不合规 {bad_n}")

    bad = [r for r in rows if not r["ok"]]
    return 0 if not bad else 1


if __name__ == "__main__":
    sys.exit(main())
