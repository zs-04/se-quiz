# -*- coding: utf-8 -*-
"""把 question-bank.json 同步进 index.html 的内置题库（刷题器 2.1 单文件版）。

用法：python tools/build.py
需要 Python 3，无第三方依赖。若内置题库定义未找到则报错退出，不会写入半成品。
"""
import io, json, os, sys

sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8")

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BANK_PATH = os.path.join(BASE, "question-bank.json")
HTML_PATH = os.path.join(BASE, "index.html")

bank = json.load(open(BANK_PATH, encoding="utf-8"))
questions = bank["questions"] if isinstance(bank, dict) else bank
data = json.dumps(questions, ensure_ascii=False).replace("</", "<\\/")
new_def = 'const BUILTIN = {id:"__builtin__", name:"软件工程题库（内置）", questions:' + data + "};"

html = open(HTML_PATH, encoding="utf-8").read()
marker = 'const BUILTIN = {id:"__builtin__", name:"'
i = html.find(marker)
j = html.find("questions:[", i) if i >= 0 else -1
k = html.find("]};", j) if j >= 0 else -1
if i < 0 or j < 0 or k < 0:
    raise SystemExit("未找到 BUILTIN 定义（index.html 可能不是刷题器 2.1 版本），未写入")
html2 = html[:i] + new_def + html[k + 3:]
open(HTML_PATH, "w", encoding="utf-8", newline="\n").write(html2)
print("OK: 已同步 %d 道题到 index.html" % len(questions))
