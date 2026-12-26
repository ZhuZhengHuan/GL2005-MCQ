#!/usr/bin/env python3
"""从「外方课资料.docx」提取 Part 5（模拟 MCQ 题库）→ questions.js

用法：
    python3 extract_part5.py [/path/to/外方课资料.docx]

默认读取 ~/Downloads/外方课资料.docx，输出到脚本同目录的 questions.js。
依赖：python-docx（pip install python-docx）

说明：
- 原资料 Theme 1 题号 1–50、Theme 2 题号误标为 43–112（目录写 Q51–Q120）、
  Theme 3 题号 121–166；本站按目录统一重排为 1–166，原题号保留在 orig 字段。
- 题目正文、选项、答案、解析均按原文提取，不做改写。
"""
import json
import re
import sys
from pathlib import Path

from docx import Document

OUT = Path(__file__).resolve().parent / "questions.js"
DEFAULT_DOCX = Path.home() / "Downloads" / "外方课资料.docx"

THEMES = [
    {"id": 1, "name": "Theme 1 · Dynamic Earth", "short": "Theme 1", "range": [1, 50]},
    {"id": 2, "name": "Theme 2 · Minerals and Rocks", "short": "Theme 2", "range": [51, 120]},
    {"id": 3, "name": "Theme 3 · Earth History, Fossils & Geohazards", "short": "Theme 3", "range": [121, 166]},
]
TOTAL = 166
LETTERS = "ABCD"

RE_Q = re.compile(r"^(\d+)\.\s+(.*)$")
RE_OPT = re.compile(r"^([A-D])\)\s*(.*)$")
RE_ANS = re.compile(r"^Answer:\s*([A-D])\s*[—–-]\s*(.*)$")
RE_THEME = re.compile(r"^Theme\s+\d+")


def extract(docx_path):
    doc = Document(str(docx_path))
    paras = [p.text.strip() for p in doc.paragraphs]

    try:
        start = next(i for i, t in enumerate(paras) if t.startswith("Part 5"))
    except StopIteration:
        raise SystemExit("未找到「Part 5」标题")
    end = next(
        (i for i in range(start + 1, len(paras)) if paras[i].startswith(("Part 6", "GLOSSARY"))),
        len(paras),
    )

    questions = []
    cur = None
    for t in paras[start + 1:end]:
        if not t or RE_THEME.match(t):
            continue
        m = RE_Q.match(t)
        if m:
            if cur is not None and cur["ans"] is None:
                raise SystemExit(f"原题号 {cur['orig']} 缺少答案")
            cur = {"orig": int(m.group(1)), "q": m.group(2).strip(), "opts": {}, "ans": None, "exp": ""}
            questions.append(cur)
            continue
        m = RE_OPT.match(t)
        if m and cur is not None:
            cur["opts"][m.group(1)] = m.group(2).strip()
            continue
        m = RE_ANS.match(t)
        if m and cur is not None:
            cur["ans"] = LETTERS.index(m.group(1))
            cur["exp"] = m.group(2).strip()
            continue
        raise SystemExit(f"无法识别的段落：{t[:80]!r}")

    if len(questions) != TOTAL:
        raise SystemExit(f"题目数量异常：解析到 {len(questions)} 题（应为 {TOTAL}）")

    out = []
    for i, q in enumerate(questions, 1):
        theme = next(t for t in THEMES if t["range"][0] <= i <= t["range"][1])
        opts = [q["opts"].get(k, "") for k in LETTERS]
        if any(not o for o in opts):
            raise SystemExit(f"第 {i} 题（原题号 {q['orig']}）选项不完整")
        if q["ans"] is None or not q["exp"]:
            raise SystemExit(f"第 {i} 题（原题号 {q['orig']}）缺少答案或解析")
        out.append({
            "id": i,
            "orig": q["orig"],
            "theme": theme["id"],
            "q": q["q"],
            "opts": opts,
            "ans": q["ans"],
            "exp": q["exp"],
        })

    return {
        "title": "GL2005 Introduction to Earth Science · Part 5 模拟 MCQ",
        "source": "外方课资料.docx · Part 5 模拟 MCQ 题库（166 题，含答案与解析）",
        "themes": THEMES,
        "count": len(out),
        "questions": out,
    }


def main():
    docx_path = Path(sys.argv[1]) if len(sys.argv) > 1 else DEFAULT_DOCX
    data = extract(docx_path)
    js = (
        "/* 自动生成：python3 extract_part5.py —— 请勿手改。\n"
        "   数据来源：" + data["source"] + " */\n"
        "window.QUIZ_DATA = " + json.dumps(data, ensure_ascii=False, indent=2) + ";\n"
    )
    OUT.write_text(js, encoding="utf-8")
    print(
        f"已生成 {OUT.name}：{data['count']} 题（"
        + "，".join(f"{t['short']} {t['range'][0]}–{t['range'][1]}" for t in data["themes"])
        + "）"
    )


if __name__ == "__main__":
    main()
