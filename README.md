# ZhuZhengHuan · GL2005 模拟 MCQ 刷题

在线刷题：<https://ZhuZhengHuan.github.io/GL2005-MCQ/>

GL2005 Introduction to Earth Science（UCC 外方课）期末复习 Part 5 模拟 MCQ 题库，共 166 题（全英文四选一，含答案与解析），提取自《外方课资料.docx》Part 5。

## 用法

- 选择答案 → 点「确定」→ 显示对错、正确答案与解析 → 点「下一题」继续
- 收藏：题目右上角点「☆ 收藏」或按 `F` 加入收藏夹；顶部「★ 收藏」筛选集中查看 / 重做，答题卡上以 ★ 标出（清除答题记录时保留收藏）
- 范围筛选：全部 / Theme 1（Q1–Q50）/ Theme 2（Q51–Q120）/ Theme 3（Q121–Q166）/ 收藏 / 错题
- 答题卡：题号按状态着色（当前 / 答对 / 答错 / 未答），★ 标记已收藏，点击可跳转
- 键盘：`A`–`D` 或 `1`–`4` 选择，`Enter` 确定 / 下一题，`F` 收藏本题
- 进度与收藏自动保存在浏览器 localStorage，关闭后再打开可继续
- 支持深色模式

## 文件结构

- `index.html` — 刷题页面（纯静态，无外部依赖）
- `questions.js` — 题库数据（`window.QUIZ_DATA`）
- `extract_part5.py` — 从 docx 重新生成 `questions.js` 的脚本

## 重新生成题库

```bash
python3 extract_part5.py /path/to/外方课资料.docx
```

依赖 `python-docx`。脚本只取 Part 5，按「题号. 题干 / A)–D) / Answer: X — 解析」的固定格式解析，并校验共 166 题、每题 4 个选项、答案与解析齐全。

## 题号说明

原资料中 Theme 1 为 1–50、Theme 3 为 121–166，但 Theme 2 的题号误标为 43–112（目录写的是 Q51–Q120）。本站按目录顺序统一重排为 1–166，题目内容、选项、答案、解析均未改动；原题号保留在 `questions.js` 的 `orig` 字段中。
