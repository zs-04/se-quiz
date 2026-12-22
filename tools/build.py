# -*- coding: utf-8 -*-
"""通用刷题器生成脚本：把题库 JSON 作为内置默认试卷，引擎对所有题库通用。
在 se-quiz 仓库内运行：从仓库根目录的 question-bank.json 生成 index.html。"""
import re, json, io, sys, os
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__))) + os.sep

# 读取题库 JSON 作为内置默认试卷
bank = json.load(open(BASE + "question-bank.json", encoding="utf-8"))
data_json = json.dumps(bank["questions"], ensure_ascii=False).replace("</", "<\\/")




TPL = r'''<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>通用刷题器 · 多试卷自测练习</title>
<style>
:root{
  --bg:#f5f6f8;--panel:#fff;--ink:#1f2430;--sub:#6b7280;--line:#e4e7ec;
  --brand:#3b5bdb;--brand-soft:#eef2ff;
  --wrong:#e03131;--wrong-bg:#fff0f0;--wrong-line:#ffc9c9;
  --unsure:#e8590c;--unsure-bg:#fff4e6;--unsure-line:#ffd8a8;
  --key:#f08c00;--key-bg:#fff9db;--key-line:#ffe066;
  --ok:#2b8a3e;--ok-bg:#ebfbee;
  --answer-bg:#f4f8f4;--answer-line:#d3e6d3;
}
*{box-sizing:border-box}
body{margin:0;background:var(--bg);color:var(--ink);
  font-family:"Microsoft YaHei","PingFang SC",system-ui,sans-serif;font-size:15px;line-height:1.7;}
.wrap{max-width:980px;margin:0 auto;padding:0 16px 90px;}
header{padding:24px 0 10px;}
h1{font-size:23px;margin:0 0 6px;}
.desc{color:var(--sub);font-size:13px;margin:0;}
.toolbar{position:sticky;top:0;z-index:20;background:rgba(245,246,248,.97);
  backdrop-filter:blur(6px);padding:11px 0 9px;border-bottom:1px solid var(--line);margin-bottom:14px;}
.foldbar{display:flex;align-items:center;gap:8px;margin-bottom:8px;}
.foldbar .fold-btn{margin-left:auto;font-size:12px;padding:4px 11px;}
.fold-mini{display:none;align-items:center;gap:10px;font-size:12px;color:var(--sub);}
.fold-mini .fm-name{font-weight:700;color:var(--brand);}
.fold-mini .fm-stat{color:var(--sub);}
.toolbar.folded{padding:6px 0;}
.toolbar.folded .foldbar{margin-bottom:0;}
.toolbar.folded .bankbar,.toolbar.folded .switchers,.toolbar.folded .stats,
.toolbar.folded .row,.toolbar.folded .tip{display:none;}
.toolbar.folded .fold-mini{display:flex;}
.toolbar.folded .timer-bar.show{display:flex;margin-top:8px;margin-bottom:0;}
.bankbar{display:flex;flex-wrap:wrap;align-items:center;gap:8px;margin-bottom:10px;padding:9px 12px;
  background:linear-gradient(90deg,#eef2ff,#f8f9fc);border:1px solid #dbe4ff;border-radius:10px;}
.bankbar .bl{font-size:12px;color:var(--brand);font-weight:700;}
.bankbar select{font-size:14px;font-weight:700;padding:5px 10px;border:1px solid #c4d0f5;border-radius:7px;background:#fff;color:var(--brand);max-width:320px;}
.bankbar .cnt{font-size:12px;color:var(--sub);}
.bankbar .bacts{margin-left:auto;display:flex;flex-wrap:wrap;gap:6px;}
.bankbar button{font-size:12px;padding:5px 10px;}
.switchers{display:flex;flex-wrap:wrap;gap:16px 20px;margin-bottom:10px;}
.seg{display:flex;align-items:center;gap:6px;flex-wrap:wrap;}
.seg-label{font-size:12px;color:var(--sub);font-weight:700;margin-right:2px;}
.seg button{font-size:12px;padding:5px 11px;border-radius:7px;border:1px solid var(--line);background:#fff;}
.seg button.on{background:var(--brand);color:#fff;border-color:var(--brand);font-weight:700;}
.seg select{font-size:12px;padding:5px 9px;border:1px solid var(--line);border-radius:7px;background:#fff;max-width:230px;}
.stats{display:flex;flex-wrap:wrap;gap:7px;margin-bottom:9px;}
.chip{font-size:12px;padding:4px 10px;border-radius:999px;background:var(--panel);
  border:1px solid var(--line);color:var(--sub);}
.chip b{color:var(--ink);font-size:13px;}
.chip.wrong b{color:var(--wrong)}.chip.unsure b{color:var(--unsure)}.chip.key b{color:var(--key)}
.row{display:flex;flex-wrap:wrap;gap:8px;align-items:center;}
button{font-family:inherit;cursor:pointer;border:1px solid var(--line);background:var(--panel);
  color:var(--ink);padding:6px 12px;border-radius:8px;font-size:13px;transition:.12s;}
button:hover{border-color:#c4cad4}
button.on{background:var(--brand);color:#fff;border-color:var(--brand);}
.filters{display:flex;flex-wrap:wrap;gap:6px;}
.acts{display:flex;flex-wrap:wrap;gap:6px;margin-left:auto;}
.grade-btn{background:var(--brand);color:#fff;border-color:var(--brand);font-weight:700;}
.grade-btn:hover{background:#2f4bc4;}
.sec-title{font-size:13px;color:var(--brand);font-weight:700;margin:22px 0 10px;padding-left:10px;border-left:3px solid var(--brand);}
.card{background:var(--panel);border:1px solid var(--line);border-radius:12px;padding:14px 16px;margin-bottom:12px;}
.card.hidden{display:none;}
.card-head{display:flex;flex-wrap:wrap;gap:8px;align-items:center;margin-bottom:8px;}
.badge{font-size:11px;font-weight:700;padding:2px 8px;border-radius:6px;background:#eef2ff;color:var(--brand);}
.no{font-weight:700;font-size:14px;background:var(--brand-soft);color:var(--brand);padding:2px 9px;border-radius:6px;}
.type{font-size:11px;color:var(--sub);border:1px solid var(--line);padding:1px 7px;border-radius:5px;}
.group{font-size:11px;color:var(--sub);margin-left:2px;}
.hot-tag{font-size:10px;color:#b45309;background:#fef3c7;border:1px solid #fcd34d;padding:1px 6px;border-radius:5px;white-space:nowrap;}
body.test-mode .hot-tag{opacity:.35;}
.marks{display:flex;gap:6px;margin-left:auto;}
.mark{font-size:12px;padding:4px 9px;border-radius:7px;border:1px solid var(--line);background:#fff;white-space:nowrap;}
.mark.wrong.on{background:var(--wrong-bg);color:var(--wrong);border-color:var(--wrong-line);font-weight:700;}
.mark.unsure.on{background:var(--unsure-bg);color:var(--unsure);border-color:var(--unsure-line);font-weight:700;}
.mark.key.on{background:var(--key-bg);color:var(--key);border-color:var(--key-line);font-weight:700;}
.stem strong,.answer strong{font-weight:700;}
code{background:#f1f3f5;padding:1px 5px;border-radius:4px;font-size:12px;font-family:Consolas,monospace;color:#c92a2a;}
.blank{color:#94a3b8;letter-spacing:1px;}
.answer{margin-top:10px;padding:10px 12px;background:var(--answer-bg);border:1px solid var(--answer-line);border-radius:8px;font-size:14px;}
.answer-label{font-size:11px;font-weight:700;color:var(--ok);margin-bottom:3px;}
.exp{margin-top:7px;padding-top:7px;border-top:1px dashed var(--answer-line);font-size:13px;line-height:1.65;color:var(--sub);}
.exp strong{color:var(--brand);}
body.test-mode .answer{display:none}
body.test-mode .card.revealed .answer{display:block}
.reveal{margin-top:8px;font-size:12px;color:var(--brand);border:1px dashed var(--brand);background:var(--brand-soft);display:none;}
body.test-mode .reveal{display:inline-block}
.quiz{margin-top:11px;padding-top:10px;border-top:1px dashed var(--line);}
.quiz-title{font-size:12px;color:var(--sub);margin-bottom:7px;}
.opts{display:flex;flex-wrap:wrap;gap:7px;}
.opt{display:flex;align-items:center;gap:7px;border:1px solid var(--line);border-radius:8px;
  padding:6px 11px;cursor:pointer;font-size:13px;background:#fff;transition:.12s;}
.opt:hover{border-color:var(--brand)}
.opt.sel{background:var(--brand-soft);border-color:var(--brand);color:var(--brand);font-weight:600;}
.opt .k{font-weight:700;}
.judge .opt{min-width:96px;justify-content:center;}
.fill-in{width:100%;max-width:420px;padding:7px 11px;border:1px solid var(--line);border-radius:8px;font-family:inherit;font-size:14px;}
.fill-in:focus{outline:none;border-color:var(--brand);}
.verdict{margin-top:8px;padding:6px 10px;border-radius:7px;font-size:13px;display:none;}
.verdict.right{display:block;background:var(--ok-bg);color:var(--ok);}
.verdict.wrong{display:block;background:var(--wrong-bg);color:var(--wrong);}
body:not(.test-mode) .quiz{display:none}
.timer-bar{display:none;align-items:center;gap:10px;margin:8px 0;padding:9px 14px;border-radius:9px;
  background:#1f2430;color:#fff;font-size:14px;}
.timer-bar.show{display:flex;}
.timer-bar .clock{font-size:20px;font-weight:800;font-variant-numeric:tabular-nums;letter-spacing:1px;}
.timer-bar .tlabel{color:#adb5bd;font-size:12px;}
.timer-bar .tacts{margin-left:auto;display:flex;gap:6px;}
.timer-bar button{padding:4px 11px;font-size:12px;}
.timer-bar.urgent{background:#c92a2a;}
#modal,#bankModal{display:none;position:fixed;inset:0;background:rgba(16,24,40,.5);z-index:70;align-items:center;justify-content:center;padding:20px;}
#modal.show,#bankModal.show{display:flex;}
.modal-box{background:#fff;border-radius:16px;max-width:600px;width:100%;padding:22px 24px;box-shadow:0 20px 60px rgba(0,0,0,.25);max-height:88vh;overflow:auto;}
.modal-box h2{margin:0 0 4px;font-size:20px;}
.modal-box .sub{font-size:12px;color:var(--sub);margin-bottom:14px;}
.modal-sec{border:1px solid var(--line);border-radius:10px;padding:12px 14px;margin-bottom:12px;}
.modal-sec h3{margin:0 0 8px;font-size:14px;}
.modal-sec p{margin:0 0 10px;font-size:12px;color:var(--sub);}
.modal-sec .btns{display:flex;flex-wrap:wrap;gap:8px;}
.modal-close{text-align:right;margin-top:6px;}
.bank-item{display:flex;align-items:center;gap:10px;padding:9px 11px;border:1px solid var(--line);border-radius:9px;margin-bottom:8px;}
.bank-item.cur{border-color:var(--brand);background:var(--brand-soft);}
.bank-item .bn{font-weight:700;font-size:14px;}
.bank-item .bm{font-size:12px;color:var(--sub);}
.bank-item .bops{margin-left:auto;display:flex;gap:6px;}
.bank-item button{font-size:12px;padding:4px 9px;}
#scorePanel{display:none;position:fixed;inset:0;background:rgba(16,24,40,.45);z-index:60;
  align-items:center;justify-content:center;padding:20px;}
#scorePanel.show{display:flex;}
.score-box{background:#fff;border-radius:16px;max-width:600px;width:100%;padding:24px 26px;box-shadow:0 20px 60px rgba(0,0,0,.2);max-height:90vh;overflow:auto;}
.score-box h2{margin:0 0 4px;font-size:21px;}
.score-total{font-size:40px;font-weight:800;color:var(--brand);margin:10px 0 2px;}
.score-total small{font-size:16px;color:var(--sub);font-weight:500;}
.score-rate{color:var(--sub);font-size:13px;margin-bottom:16px;}
.score-subtitle{font-size:13px;font-weight:700;color:var(--ink);margin:14px 0 6px;}
.score-table{width:100%;border-collapse:collapse;font-size:14px;}
.score-table th,.score-table td{padding:8px 6px;border-bottom:1px solid var(--line);text-align:left;}
.score-table th{color:var(--sub);font-size:12px;font-weight:600;}
.score-table td.num{text-align:right;font-variant-numeric:tabular-nums;}
.score-note{font-size:12px;color:var(--sub);background:var(--bg);padding:10px 12px;border-radius:8px;margin-top:14px;line-height:1.6;}
.score-actions{display:flex;gap:8px;justify-content:flex-end;margin-top:18px;}
.trend-row{display:flex;align-items:center;gap:8px;font-size:12px;padding:3px 0;flex-wrap:wrap;}
.trend-row .tbar{height:12px;border-radius:3px;background:var(--brand);min-width:2px;}
.trend-row .tmeta{color:var(--sub);white-space:nowrap;}
.trend-row .tscore{font-variant-numeric:tabular-nums;font-weight:700;}
.empty{text-align:center;color:var(--sub);padding:20px 0;font-size:13px;}
#toast{position:fixed;bottom:28px;left:50%;transform:translateX(-50%);background:#1f2430;color:#fff;
  padding:9px 18px;border-radius:8px;font-size:13px;opacity:0;pointer-events:none;transition:.2s;z-index:80;}
#toast.show{opacity:1}
.tip{font-size:12px;color:var(--sub);background:#eef2f7;border:1px solid var(--line);padding:8px 11px;border-radius:8px;margin:8px 0 0;line-height:1.6;}
/* ===== 手机端适配 ===== */
@media (max-width:640px){
  body{font-size:14px;-webkit-text-size-adjust:100%;}
  .wrap{padding:0 10px calc(40px + env(safe-area-inset-bottom));}
  header{padding:14px 0 8px;}
  h1{font-size:19px;line-height:1.4;}
  .desc{font-size:12px;}
  .toolbar{position:static;padding:8px 0;margin-bottom:10px;}
  .foldbar{margin-bottom:8px;}
  .foldbar .fold-btn{min-height:38px;padding:8px 12px;font-size:12px;}
  .fold-mini{flex-wrap:wrap;gap:4px 10px;font-size:11px;}
  .toolbar.folded{padding:6px 0;position:sticky;top:0;position:-webkit-sticky;background:rgba(245,246,248,.97);backdrop-filter:blur(6px);}
  .bankbar{padding:8px 10px;gap:6px;margin-bottom:8px;}
  .bankbar select{font-size:13px;max-width:100%;flex:1 1 150px;min-width:0;}
  .bankbar .cnt{display:none;}
  .bankbar .bacts{margin-left:0;width:100%;}
  .bankbar button{flex:1 1 auto;padding:7px 8px;font-size:12px;min-height:38px;}
  .switchers{gap:8px 12px;margin-bottom:8px;}
  .seg{gap:5px;}
  .seg-label{width:100%;font-size:11px;margin:0;}
  .seg button{font-size:12px;padding:6px 10px;min-height:36px;}
  .seg select{font-size:12px;padding:6px 8px;max-width:100%;}
  .stats{gap:5px;margin-bottom:8px;}
  .chip{font-size:11px;padding:3px 8px;}
  .chip b{font-size:12px;}
  .row{gap:6px;}
  .filters,.acts{gap:5px;}
  .acts{margin-left:0;width:100%;}
  .acts button{flex:1 1 auto;padding:8px 6px;font-size:12px;min-height:40px;}
  .tip{font-size:11px;padding:7px 9px;}
  .sec-title{font-size:12px;margin:16px 0 8px;}
  .card{padding:12px;margin-bottom:10px;border-radius:10px;}
  .card-head{gap:6px;}
  .marks{margin-left:0;width:100%;}
  .mark{flex:1 1 auto;text-align:center;padding:7px 4px;font-size:12px;}
  .opt{padding:9px 12px;font-size:14px;min-height:44px;}
  .judge .opt{min-width:0;flex:1 1 44%;}
  .fill-in{max-width:100%;font-size:16px;padding:10px 12px;}
  .answer{padding:9px 10px;font-size:13px;}
  .verdict{font-size:12px;}
  .timer-bar{gap:6px;padding:8px 10px;font-size:12px;flex-wrap:wrap;}
  .timer-bar .clock{font-size:18px;}
  .timer-bar .tacts{margin-left:0;width:100%;}
  .timer-bar button{flex:1 1 auto;padding:7px 6px;}
  #modal,#bankModal,#scorePanel{padding:10px;}
  .modal-box,.score-box{padding:16px;border-radius:12px;max-height:92vh;}
  .modal-box h2,.score-box h2{font-size:18px;}
  .score-total{font-size:32px;}
  .score-total small{font-size:14px;}
  .score-table{font-size:12px;}
  .score-table th,.score-table td{padding:6px 4px;}
  .score-actions{flex-wrap:wrap;}
  .score-actions button{flex:1 1 auto;}
  #toast{bottom:calc(16px + env(safe-area-inset-bottom));font-size:12px;max-width:90vw;text-align:center;}
  .trend-row{font-size:11px;}
}
@media (max-width:380px){
  h1{font-size:17px;}
  .seg button,.acts button{padding:6px 8px;font-size:11px;}
  .chip{font-size:10px;padding:3px 6px;}
  .score-table{font-size:11px;}
}
</style>
</head>
<body>
<div class="wrap">
<header>
  <h1>通用刷题器 · 多试卷自测练习</h1>
  <p class="desc">一套通用引擎，可加载任意题库。支持多试卷切换、即时解析、计时考试、错题本、成绩分析与知识点专项。<span id="verTag" style="margin-left:8px;font-size:11px;color:var(--brand);font-weight:700;">v2.2 · 2026-12-22</span></p>
</header>
<div class="toolbar" id="toolbar">
  <div class="foldbar">
    <span class="fold-mini" id="foldMini">
      <span class="fm-name" id="fmName"></span>
      <span class="fm-stat" id="fmStat"></span>
    </span>
    <button class="fold-btn" id="foldBtn" title="收起/展开工具栏">▲ 收起工具栏</button>
  </div>
  <div class="bankbar">
    <span class="bl">当前试卷</span>
    <select id="bankSel"></select>
    <span class="cnt" id="bankCnt"></span>
    <span class="bacts">
      <button id="bankManageBtn">📚 试卷管理</button>
      <button id="bankImportBtn">＋ 导入试卷</button>
    </span>
  </div>
  <div class="switchers">
    <div class="seg" id="paperSeg"></div>
    <div class="seg" id="kindSeg"></div>
    <div class="seg" id="typeSeg"></div>
    <div class="seg"><span class="seg-label">知识点</span><select id="groupSel"><option value="all">全部知识点</option></select></div>
  </div>
  <div class="stats" id="stats"></div>
  <div class="row">
    <div class="filters" id="filters"></div>
    <div class="acts">
      <button id="testBtn">🧪 自测模式</button>
      <button id="revealBtn" title="作答后自动显示答案解析">⚡ 即时解析：开</button>
      <button id="shuffleBtn">🔀 重新洗牌</button>
      <button class="grade-btn" id="gradeBtn">📊 交卷评分</button>
      <button id="timerBtn">⏱ 计时考试</button>
      <button id="historyBtn">📈 成绩分析</button>
      <button id="exportBtn">📤 标记清单</button>
      <button id="clearBtn">🗑 清空</button>
    </div>
  </div>
  <div class="timer-bar" id="timerBar">
    <span class="tlabel">剩余时间</span><span class="clock" id="clock">00:00</span>
    <span class="tlabel" id="timerScope"></span>
    <span class="tacts"><button id="timerPause">暂停</button><button class="grade-btn" id="timerSubmit">交卷</button><button id="timerCancel">取消</button></span>
  </div>
  <p class="tip">「自测模式」随机打乱题目与选项，开启「即时解析」时点选后立刻显示正误与答案解析；「计时考试」设定时长后倒计时、到时自动交卷（期间不即时解析）。每套试卷的作答、标记、成绩独立保存于本机，互不干扰。</p>
</div>
<div id="list"></div>
</div>

<div id="scorePanel"><div class="score-box">
  <h2>📊 自测成绩 · <span id="scBankName"></span></h2>
  <div class="score-total"><span id="scTotal">0</span><small> / <span id="scFull">0</span> 分</small></div>
  <div class="score-rate" id="scRate"></div>
  <div class="score-subtitle">按题型</div>
  <table class="score-table"><thead><tr><th>题型</th><th>得分</th><th>满分</th><th>正确率</th></tr></thead><tbody id="scBody"></tbody></table>
  <div class="score-subtitle" id="scPaperTitle">按分组</div>
  <table class="score-table"><thead><tr><th>分组</th><th>得分</th><th>满分</th><th>正确率</th></tr></thead><tbody id="scPaperBody"></tbody></table>
  <div class="score-note">仅对当前筛选范围内的客观题（单选/判断/多选/填空）自动判分；简答与设计题请对照答案自评。答错的题已自动加入「错题」筛选。</div>
  <div class="score-actions">
    <button id="scClose">关闭</button>
    <button class="grade-btn" id="scAgain">重新作答</button>
  </div>
</div></div>

<div id="historyPanel" class="modal-box" style="display:none;position:fixed;inset:0;z-index:70;background:#fff;margin:auto;max-width:600px;max-height:88vh;overflow:auto;">
  <h2>📈 成绩分析 · <span id="histBankName"></span></h2>
  <p class="sub">每次交卷自动记录，取最近 12 次。正确率按当次已作答客观题计算。</p>
  <div id="historyBody"></div>
  <div class="modal-close"><button id="historyClose">关闭</button> <button id="historyClear">清空历史</button></div>
</div>

<div id="bankModal"><div class="modal-box">
  <h2>📚 试卷管理</h2>
  <p class="sub">导入的试卷会保存在本机浏览器，可随时切换。内置试卷不可删除。</p>
  <div id="bankList"></div>
  <div class="modal-sec" style="margin-top:12px">
    <h3>题库格式</h3>
    <p>JSON 格式：{"type":"se-question-bank","name":"试卷名","questions":[…]}。题目字段：id/type(单选|多选|判断|填空|简答|设计题)/stem/choices/answerKey/acceptable/score/answer，可选 group/paper/kind/hot。</p>
    <div class="btns">
      <button id="bankExp">导出当前试卷题库</button>
      <button id="bankImpBtn">导入试卷 JSON</button>
      <button id="bankTemplate">下载空白模板</button>
    </div>
    <input type="file" id="bankImpFile" accept=".json,application/json" style="display:none">
  </div>
  <div class="modal-close"><button id="bankModalClose">关闭</button></div>
</div></div>

<div id="modal"><div class="modal-box">
  <h2>💾 导入导出进度</h2>
  <p class="sub">备份/恢复当前试卷的作答、标记与成绩历史。</p>
  <div class="modal-sec">
    <h3>导出 / 导入进度</h3>
    <div class="btns">
      <button id="expProgress">导出进度 JSON</button>
      <button id="impProgBtn">导入进度 JSON</button>
    </div>
    <input type="file" id="impProgFile" accept=".json,application/json" style="display:none">
  </div>
  <div class="modal-close"><button id="modalClose">关闭</button></div>
</div></div>

<div id="toast"></div>

<script>
/* ===== 内置默认试卷（软件工程 ABC 三卷） ===== */
const BUILTIN = {id:"__builtin__", name:"软件工程题库（内置）", questions:__DATA__};
// 旧导入快照若缺解析，渲染时自动用内置题库同 id 题的解析补齐（不动本地标记与作答）
const BUILTIN_ANS={};BUILTIN.questions.forEach(q=>{if(q.answer&&q.answer.includes("解析："))BUILTIN_ANS[q.id]=q.answer});

/* ===== 存储键：按试卷隔离 ===== */
const IDX_KEY="se_uni_banks_v1";
function sk(suffix){return curBank==="__builtin__" ? ("se_abc_"+suffix+"_v1") : ("se_uni_"+curBank+"_"+suffix)}
function loadJSON(k,def){try{return JSON.parse(localStorage.getItem(k)||def)}catch(e){return def}}
function saveJSON(k,v){localStorage.setItem(k,JSON.stringify(v))}

let bankList=loadJSON(IDX_KEY,[{id:"__builtin__",name:BUILTIN.name,builtin:true}]);
// 确保内置项存在
if(!bankList.some(b=>b.id==="__builtin__"))bankList.unshift({id:"__builtin__",name:BUILTIN.name,builtin:true});
let curBank="__builtin__";
let allBanks={"__builtin__":BUILTIN};
bankList.forEach(b=>{if(!b.builtin)allBanks[b.id]=loadJSON("se_uni_bank_"+b.id,null)});
function getBank(id){return allBanks[id]||BUILTIN}

let BANK=getBank(curBank).questions.slice();
let marks={},answers={},history=[],settings={};
function loadStore(){
  marks=loadJSON(sk("marks"),{});answers=loadJSON(sk("answers"),{});
  history=loadJSON(sk("history"),[]);settings=loadJSON(sk("settings"),{});
}
function saveMarks(){saveJSON(sk("marks"),marks)}
function saveAnswers(){saveJSON(sk("answers"),answers)}
function saveHistory(){saveJSON(sk("history"),history)}
function saveSettings(){saveJSON(sk("settings"),{autoReveal,folded:toolbarFolded})}

let filter="all",curPaper="all",curKind="all",curType="all",curGroup="all";
let autoReveal=true,toolbarFolded=false;
let PAPERS=[],KINDS=[],TYPES=[],FILTERS=[["all","全部"],["hot","🔥 考点重点"],["wrong","❌ 错题"],["unsure","❓ 不会"],["key","⭐ 重点"],["marked","已标记"]];

loadStore();
autoReveal=settings.autoReveal!==false;
toolbarFolded=settings.folded===true;

function baseData(){return BANK.filter(q=>(curPaper==="all"||q.paper===curPaper)&&(curKind==="all"||q.kind===curKind)&&(curType==="all"||q.type===curType)&&(curGroup==="all"||(q.topic||q.group||"")===curGroup))}
let VIEW=baseData();
function shuffleArr(a){const r=a.slice();for(let i=r.length-1;i>0;i--){const j=Math.floor(Math.random()*(i+1));[r[i],r[j]]=[r[j],r[i]]}return r}
function makeView(){
  const arr=shuffleArr(baseData());
  return arr.map(q=>{
    if(!q.choices||q.choices.length<2||!q.objective)return {...q};
    const n=q.choices.length,letters="ABCDE".slice(0,n).split(""),oldL=letters.slice();
    const idxs=shuffleArr(oldL.map((_,i)=>i));
    const newChoices=idxs.map((oi,np)=>({k:letters[np],t:q.choices[oi].t}));
    const map={};idxs.forEach((oi,np)=>{map[oldL[oi]]=letters[np]});
    let newKey=q.answerKey;
    if(q.type==="单选"||q.type==="判断")newKey=map[q.answerKey]||q.answerKey;
    else if(q.type==="多选")newKey=[...q.answerKey].map(c=>map[c]||c).sort().join("");
    const qtext=q.stem.split("\n").filter(l=>!/^\s*[A-E][.．、]/.test(l)).join("\n").trim();
    const newStem=qtext+"\n"+newChoices.map(c=>c.k+". "+escHtml(c.t)).join("　");
    const newAnswer=(q.answer||"").replace(/(答案[:：]\s*)([A-E]+)/g,(mm,p1,p2)=>p1+[...p2].map(c=>map[c]||c).sort().join(""));
    return {...q,stem:newStem,choices:newChoices,answerKey:newKey,answer:newAnswer};
  });
}
function reshuffle(){VIEW=makeView();answers={};saveAnswers();build();toast("已重新随机题目与选项，作答已重置")}

function m(id){return marks[id]||(marks[id]={wrong:false,unsure:false,key:false})}
function ans(id){return answers[id]||(answers[id]={})}
function isMarked(q){const x=marks[q.id];return x&&(x.wrong||x.unsure||x.key)}
function counts(){let c={wrong:0,unsure:0,key:0,marked:0};baseData().forEach(q=>{const x=marks[q.id];if(!x)return;
  if(x.wrong)c.wrong++;if(x.unsure)c.unsure++;if(x.key)c.key++;if(x.wrong||x.unsure||x.key)c.marked++;});return c}
function toast(msg){const t=document.getElementById("toast");t.textContent=msg;t.classList.add("show");
  clearTimeout(t._t);t._t=setTimeout(()=>t.classList.remove("show"),2000)}
function norm(s){return (s||"").replace(/[\s（）()【】\[\]，,。.、；;：:／\/"'"`＿_－-]/g,"").toLowerCase()}
function isCorrect(q){
  const a=ans(q.id);
  if(q.type==="单选"||q.type==="判断")return (a.single||"")===q.answerKey;
  if(q.type==="多选"){const sel=[...(a.multi||[])].sort().join(""),key=[...q.answerKey].sort().join("");return sel.length>0&&sel===key}
  if(q.type==="填空"){const v=norm(a.text||"");if(!v)return false;
    return (q.acceptable||[]).some(k=>{const nk=norm(k);return nk&&(v===nk||(nk.length>=2&&v.includes(nk))||(v.length>=2&&nk.includes(v)))})}
  return false;
}
function answered(q){const a=ans(q.id);
  if(q.type==="单选"||q.type==="判断")return !!a.single;
  if(q.type==="多选")return a.multi&&a.multi.length>0;
  if(q.type==="填空")return !!(a.text&&a.text.trim());
  return false}

function renderBankSel(){
  const sel=document.getElementById("bankSel");
  sel.innerHTML=bankList.map(b=>`<option value="${b.id}" ${b.id===curBank?'selected':''}>${b.name}</option>`).join("");
  document.getElementById("bankCnt").textContent=`共 ${BANK.length} 题`;
  sel.onchange=()=>switchBank(sel.value);
}
function switchBank(id){
  if(id===curBank)return;
  cancelExam(true);
  curBank=id;const bk=getBank(id);BANK=bk.questions.slice();
  curPaper="all";curKind="all";curType="all";curGroup="all";filter="all";
  loadStore();autoReveal=settings.autoReveal!==false;
  document.body.classList.remove("test-mode");
  document.getElementById("testBtn").classList.remove("on");
  VIEW=baseData();
  renderBankSel();rebuildSwitchers();buildGroupSel();build();renderStats();renderFilters();
  toast("已切换试卷："+bk.name);
}
const OBJ_TYPES=["单选","多选","判断"],SUB_TYPES=["填空","简答","设计题","论述题","计算题","编程题","操作题"];
function kindsOfType(t){return OBJ_TYPES.includes(t)?"obj":"sub"}
function typeRank(t){const all=[...OBJ_TYPES,...SUB_TYPES];const i=all.indexOf(t);return i<0?99:i}
function rebuildSwitchers(){
  const papers=[...new Set(BANK.map(q=>q.paper).filter(Boolean))].sort((a,b)=>String(a).localeCompare(String(b),"zh"));
  PAPERS=[["all","全部卷"],...papers.map(p=>[p,p+""])];
  KINDS=[["all","全部题型"],["obj","客观题"],["sub","主观题"]];
  TYPES=[["all","全部题型"],...[...new Set(BANK.map(q=>q.type).filter(Boolean))].sort((a,b)=>typeRank(a)-typeRank(b)).map(t=>[t,t])];
  renderSwitchers();
}
function visibleTypes(){
  // 依主客观联动：客观只显示客观类题型，主观只显示主观类题型，全部则显示全部
  if(curKind==="all")return TYPES;
  return TYPES.filter(([t])=>t==="all"||kindsOfType(t)===curKind);
}
function renderSwitchers(){
  document.getElementById("paperSeg").innerHTML='<span class="seg-label">试卷分组</span>'+PAPERS.map(([k,l])=>`<button class="${curPaper===k?'on':''}" data-p="${k}">${l}</button>`).join("");
  document.getElementById("kindSeg").innerHTML='<span class="seg-label">主客观</span>'+KINDS.map(([k,l])=>`<button class="${curKind===k?'on':''}" data-k="${k}">${l}</button>`).join("");
  const vt=visibleTypes();
  // 若当前题型不在主客观范围内，回退到全部题型，避免出现空结果
  if(curType!=="all"&&!vt.some(([t])=>t===curType))curType="all";
  document.getElementById("typeSeg").innerHTML='<span class="seg-label">具体题型</span>'+vt.map(([t,l])=>`<button class="${curType===t?'on':''}" data-t="${escAttr(t)}">${l}</button>`).join("");
  document.querySelectorAll("#paperSeg button").forEach(b=>b.onclick=()=>{curPaper=b.dataset.p;onSwitch()});
  document.querySelectorAll("#kindSeg button").forEach(b=>b.onclick=()=>{curKind=b.dataset.k;onSwitch()});
  document.querySelectorAll("#typeSeg button").forEach(b=>b.onclick=()=>{curType=b.dataset.t;onSwitch()});
}
function buildGroupSel(){
  const sel=document.getElementById("groupSel");
  const groups=[...new Set(BANK.map(q=>q.topic||q.group).filter(Boolean))].sort((a,b)=>String(a).localeCompare(String(b),"zh"));
  sel.innerHTML='<option value="all">全部知识点</option>'+groups.map(g=>`<option value="${escAttr(g)}" ${curGroup===g?'selected':''}>${g}</option>`).join("");
  sel.onchange=()=>{curGroup=sel.value;onSwitch()};
}
function escAttr(s){return String(s).replace(/"/g,"&quot;").replace(/</g,"&lt;")}
function onSwitch(){
  // 先依主客观校正题型，避免用旧题型算出空结果
  const vt=curKind==="all"?TYPES:TYPES.filter(([t])=>t==="all"||kindsOfType(t)===curKind);
  if(curType!=="all"&&!vt.some(([t])=>t===curType))curType="all";
  answers={};saveAnswers();
  VIEW=document.body.classList.contains("test-mode")?makeView():baseData();
  build();renderStats();renderSwitchers();applyFilter();
  toast("已切换筛选范围");
}
function renderStats(){const c=counts(),list=baseData();const full=list.reduce((s,q)=>s+(q.score||0),0);
  document.getElementById("stats").innerHTML=
   `<span class="chip">当前题数 <b>${list.length}</b></span>`+
   `<span class="chip">卷面分 <b>${full}</b></span>`+
   `<span class="chip">已标记 <b>${c.marked}</b></span>`+
   `<span class="chip wrong">错题 <b>${c.wrong}</b></span>`+
   `<span class="chip unsure">不会 <b>${c.unsure}</b></span>`+
   `<span class="chip key">重点 <b>${c.key}</b></span>`;
  document.getElementById("fmName").textContent=curBankName();
  document.getElementById("fmStat").innerHTML=`共 <b>${list.length}</b> 题 · 已标记 ${c.marked} · 错题 <b>${c.wrong}</b>`;
}
function renderFilters(){
  document.getElementById("filters").innerHTML=FILTERS.map(([k,l])=>`<button class="${filter===k?'on':''}" data-f="${k}">${l}</button>`).join("");
  document.querySelectorAll("#filters button").forEach(b=>b.onclick=()=>{filter=b.dataset.f;renderFilters();applyFilter()})}
function match(q){if(filter==="all")return true;if(filter==="hot")return !!q.hot;if(filter==="marked")return isMarked(q);
  const x=marks[q.id];return x&&x[filter]}
function applyFilter(){
  document.querySelectorAll(".card").forEach(el=>el.classList.toggle("hidden",!match(VIEW[+el.dataset.i])));
  document.querySelectorAll(".sec-title").forEach(t=>{let n=t.nextElementSibling,any=false;
    while(n&&!n.classList.contains("sec-title")){if(n.classList.contains("card")&&!n.classList.contains("hidden")){any=true;break}n=n.nextElementSibling}
    t.style.display=any?"":"none"})}

// 转义 UML 构造型 <<include>> 等尖括号，避免被浏览器当作 HTML 标签吞掉
function escHtml(s){return String(s||"").replace(/&/g,"&amp;").replace(/</g,"&lt;").replace(/>/g,"&gt;")}
function safeUml(s){return String(s||"").replace(/<<([^<>]*)>>/g,"&lt;&lt;$1&gt;&gt;")}
// 题干若未包含选项文字（导入试卷常见：选项只在 choices 里），渲染时补上，保证普通/自测模式都能看到完整选项
function stemHasChoices(q){
  if(!q.choices||!q.choices.length)return true;
  const s=String(q.stem||"");
  return q.choices.every(c=>{const t=escHtml(c.t);return !t||s.includes(t.slice(0,Math.min(8,t.length)))});
}
function displayStem(q){
  const s=safeUml(q.stem||"");
  if(stemHasChoices(q))return s;
  return s+"\n"+q.choices.map(c=>c.k+". "+escHtml(c.t)).join("　");
}

function quizHTML(q){
  if(!q.objective)return `<div class="quiz"><div class="quiz-title">主观题 · 请对照下方答案自评</div></div>`;
  const a=ans(q.id);let h='<div class="quiz"><div class="quiz-title">作答区 · '+q.score+' 分</div>';
  if(q.type==="单选")h+='<div class="opts">'+q.choices.map(c=>`<button class="opt ${a.single===c.k?'sel':''}" data-sel="${c.k}"><span class="k">${c.k}</span></button>`).join("")+'</div>';
  else if(q.type==="判断")h+='<div class="opts judge">'+["√","×"].map(k=>`<button class="opt ${a.single===k?'sel':''}" data-sel="${k}">${k==='√'?'√ 正确':'× 错误'}</button>`).join("")+'</div>';
  else if(q.type==="多选")h+='<div class="opts">'+q.choices.map(c=>`<button class="opt ${(a.multi||[]).includes(c.k)?'sel':''}" data-multi="${c.k}"><span class="k">${c.k}</span></button>`).join("")+'</div>';
  else if(q.type==="填空")h+=`<input class="fill-in" type="text" placeholder="在此输入答案" value="${(a.text||"").replace(/"/g,'&quot;')}" />`;
  h+='<div class="verdict"></div></div>';return h}

function build(){
  const list=document.getElementById("list");let html="",lastSec="";
  if(!VIEW.length){list.innerHTML='<div class="empty">当前筛选条件下没有题目</div>';return}
  VIEW.forEach((q,i)=>{
    if(q.section!==lastSec){lastSec=q.section;html+=`<div class="sec-title">${q.section}</div>`}
    const x=m(q.id);
    html+=`<div class="card" data-i="${i}"><div class="card-head">
      ${q.paper?`<span class="badge">${q.paper}</span>`:""}
      <span class="no">${q.no||(i+1)}</span><span class="type">${q.type}${q.score?' · '+q.score+'分':''}</span>
      <span class="group">${q.group||""}</span>
      ${q.hot?`<span class="hot-tag" title="${q.hotLabel||""}">🔥 ${q.hotLabel||"考点重点"}</span>`:""}
      <span class="marks">
        <button class="mark wrong ${x.wrong?'on':''}" data-k="wrong">❌ 错题</button>
        <button class="mark unsure ${x.unsure?'on':''}" data-k="unsure">❓ 不会</button>
        <button class="mark key ${x.key?'on':''}" data-k="key">⭐ 重点</button>
      </span></div>
      <div class="stem">${displayStem(q)}</div>
      ${quizHTML(q)}
      <div class="answer"><div class="answer-label">答案</div>${safeUml((q.answer&&q.answer.includes("解析："))?q.answer:(BUILTIN_ANS[q.id]||q.answer||""))}</div>
      <button class="reveal">👁 显示答案</button></div>`});
  list.innerHTML=html;
  document.querySelectorAll(".card").forEach(card=>{
    const q=VIEW[+card.dataset.i];
    card.querySelectorAll(".mark").forEach(btn=>btn.onclick=()=>{const k=btn.dataset.k,v=m(q.id);
      v[k]=!v[k];saveMarks();btn.classList.toggle("on",v[k]);renderStats();applyFilter()});
    const rev=card.querySelector(".reveal");
    rev.onclick=()=>{const on=card.classList.toggle("revealed");rev.textContent=on?"🙈 隐藏答案":"👁 显示答案"};
    card.querySelectorAll("[data-sel]").forEach(b=>b.onclick=()=>{
      const v=b.dataset.sel,a=ans(q.id);a.single=v;saveAnswers();
      card.querySelectorAll("[data-sel]").forEach(x=>x.classList.toggle("sel",x===b));instantCheck(card,q)});
    card.querySelectorAll("[data-multi]").forEach(b=>b.onclick=()=>{
      const k=b.dataset.multi,a=ans(q.id);a.multi=a.multi||[];
      const idx=a.multi.indexOf(k);if(idx>=0)a.multi.splice(idx,1);else a.multi.push(k);
      saveAnswers();b.classList.toggle("sel",a.multi.includes(k));instantCheck(card,q)});
    const fi=card.querySelector(".fill-in");
    if(fi)fi.oninput=()=>{ans(q.id).text=fi.value;saveAnswers();clearVerdict(card)};
    if(fi)fi.onblur=()=>{if(answered(q))instantCheck(card,q)};
  });
  applyFilter();
}
function clearVerdict(card){const v=card.querySelector(".verdict");if(v){v.className="verdict";v.textContent=""}}
function instantCheck(card,q){
  if(!document.body.classList.contains("test-mode"))return;
  if(typeof timer!=="undefined"&&timer.running)return;
  if(!autoReveal)return;
  if(!answered(q)){clearVerdict(card);return}
  const ok=isCorrect(q),v=card.querySelector(".verdict");
  if(v){v.className="verdict "+(ok?"right":"wrong");
    v.textContent=ok?`✅ 回答正确（+${q.score}分）`:`❌ 回答错误 · 正确答案：${q.answerKey||(q.acceptable||[]).join("/")}（见下方解析）`}
  card.classList.add("revealed");const rev=card.querySelector(".reveal");if(rev)rev.textContent="🙈 隐藏答案";
  if(!ok)m(q.id).wrong=true;saveMarks();renderStats();
}

function grade(opts){
  opts=opts||{};const obj=VIEW.filter(q=>q.objective);
  if(!obj.some(answered)){if(!opts.silent)toast("还没有作答任何客观题");return null}
  const types=["单选","多选","判断","填空"];let total=0,full=0;const rows=[],groupRows={};
  types.forEach(t=>{
    const qs=obj.filter(q=>q.type===t);if(!qs.length)return;
    let got=0,fl=0,right=0,done=0;
    qs.forEach(q=>{fl+=q.score;if(answered(q)){done++;if(isCorrect(q)){got+=q.score;right++}}});
    total+=got;full+=fl;rows.push([t,got,fl,done,right]);
    qs.forEach(q=>{const card=document.querySelector(`.card[data-i="${VIEW.indexOf(q)}"]`);if(!card)return;
      const v=card.querySelector(".verdict");if(!v)return;
      if(!answered(q)){v.className="verdict";v.textContent="";return}
      const ok=isCorrect(q);v.className="verdict "+(ok?"right":"wrong");
      v.textContent=ok?`✅ 答对（+${q.score}分）`:`❌ 答错 · 正确答案：${q.answerKey||(q.acceptable||[]).join("/")}`;
      card.classList.add("revealed");const rev=card.querySelector(".reveal");if(rev)rev.textContent="🙈 隐藏答案";
      if(!ok)m(q.id).wrong=true;});
  });
  // 按 paper 分组（若无 paper 则按 topic）
  const gkey=curPaper!=="all"||PAPERS.length>2?"paper":"topic";
  obj.forEach(q=>{const g=(gkey==="paper"?(q.paper||"未分组"):(q.topic||q.group||"未分组"));
    if(!groupRows[g])groupRows[g]=[0,0,0,0];
    groupRows[g][1]+=q.score;if(answered(q)){groupRows[g][2]++;if(isCorrect(q)){groupRows[g][0]+=q.score;groupRows[g][3]++}}});
  saveMarks();renderStats();applyFilter();
  const attempted=rows.reduce((s,r)=>s+r[3],0),correct=rows.reduce((s,r)=>s+r[4],0);
  const rec={time:Date.now(),total,full,attempted,correct,scope:`${curBankName()} · ${curPaper==="all"?"全部":curPaper} · ${curKind==="all"?"全部":curKind} · ${curType==="all"?"全部题型":curType}`,
    rate:attempted?Math.round(correct/attempted*100):0};
  history.unshift(rec);history=history.slice(0,50);saveHistory();
  document.getElementById("scBankName").textContent=curBankName();
  document.getElementById("scPaperTitle").textContent=gkey==="paper"?"按试卷分组":"按知识点分组";
  document.getElementById("scTotal").textContent=total;
  document.getElementById("scFull").textContent=full;
  document.getElementById("scRate").textContent=`已答 ${attempted} 题，答对 ${correct} 题 · 正确率 ${attempted?Math.round(correct/attempted*100):0}%`;
  document.getElementById("scBody").innerHTML=rows.map(r=>`<tr><td>${r[0]}</td><td class="num">${r[1]}</td><td class="num">${r[2]}</td><td class="num">${r[4]}/${r[3]}</td></tr>`).join("")+
    `<tr><td><b>客观题合计</b></td><td class="num"><b>${total}</b></td><td class="num"><b>${full}</b></td><td class="num"><b>${correct}/${attempted}</b></td></tr>`;
  document.getElementById("scPaperBody").innerHTML=Object.keys(groupRows).map(g=>{const r=groupRows[g];
    return `<tr><td>${g}</td><td class="num">${r[0]}</td><td class="num">${r[1]}</td><td class="num">${r[3]}/${r[2]} · ${r[2]?Math.round(r[3]/r[2]*100):0}%</td></tr>`}).join("")||'<tr><td colspan="4" class="empty">本次范围无客观题</td></tr>';
  if(!opts.silent)document.getElementById("scorePanel").classList.add("show");
  return {total,full,attempted,correct};
}
function curBankName(){const b=bankList.find(x=>x.id===curBank);return b?b.name:"当前试卷"}
function resetAnswers(){
  if(!confirm("确定清空当前试卷的所有作答并重新开始吗？（标记会保留）"))return;
  answers={};saveAnswers();build();renderStats();document.querySelectorAll(".card").forEach(c=>clearVerdict(c));
  document.getElementById("scorePanel").classList.remove("show");toast("已重置作答")}

let timer={id:null,left:0,paused:false,running:false};
function fmt(sec){sec=Math.max(0,sec);const m=Math.floor(sec/60),s=sec%60;return String(m).padStart(2,"0")+":"+String(s).padStart(2,"0")}
function startExam(mins){
  if(!document.body.classList.contains("test-mode")){document.body.classList.add("test-mode");document.getElementById("testBtn").classList.add("on")}
  answers={};saveAnswers();VIEW=makeView();build();
  timer.left=Math.round(mins*60);timer.paused=false;timer.running=true;
  document.getElementById("timerScope").textContent=curBankName();
  document.getElementById("timerBar").classList.add("show");document.getElementById("timerPause").textContent="暂停";tickTimer();
  clearInterval(timer.id);timer.id=setInterval(()=>{if(timer.paused)return;timer.left--;tickTimer();if(timer.left<=0)finishExam(true)},1000);
  toast(`计时考试开始：${mins} 分钟，${VIEW.length} 题`);
}
function tickTimer(){document.getElementById("clock").textContent=fmt(timer.left);document.getElementById("timerBar").classList.toggle("urgent",timer.left<=60&&timer.left>0)}
function finishExam(auto){
  clearInterval(timer.id);timer.id=null;timer.running=false;
  document.getElementById("timerBar").classList.remove("show");document.getElementById("timerBar").classList.remove("urgent");
  const r=grade({silent:true});if(r){document.getElementById("scorePanel").classList.add("show");toast(auto?"时间到，已自动交卷":"已交卷")}
  else toast("未作答任何客观题，成绩未记录");
}
function cancelExam(silent){clearInterval(timer.id);timer.id=null;timer.running=false;
  document.getElementById("timerBar").classList.remove("show");document.getElementById("timerBar").classList.remove("urgent");
  if(!silent)toast("已取消计时考试")}

function renderHistory(){
  document.getElementById("histBankName").textContent=curBankName();
  const body=document.getElementById("historyBody");
  if(!history.length){body.innerHTML='<div class="empty">暂无成绩记录，交卷后自动记录</div>';return}
  const max=Math.max(...history.map(h=>h.rate),1);
  body.innerHTML=history.slice(0,12).map(h=>{const d=new Date(h.time);
    const ts=`${d.getMonth()+1}/${d.getDate()} ${String(d.getHours()).padStart(2,"0")}:${String(d.getMinutes()).padStart(2,"0")}`;
    return `<div class="trend-row"><span class="tmeta" style="width:96px">${ts}</span>`+
      `<span class="tbar" style="width:${Math.round(h.rate/max*200)}px"></span>`+
      `<span class="tscore">${h.total}/${h.full}分</span><span class="tmeta">${h.rate}% · ${h.scope}</span></div>`}).join("");
}
function download(name,text,type){type=type||"application/json;charset=utf-8";const blob=new Blob([text],{type});const a=document.createElement("a");
  a.href=URL.createObjectURL(blob);a.download=name;a.click();URL.revokeObjectURL(a.href)}
function readFile(input,cb){input.onchange=()=>{const f=input.files[0];if(!f)return;const r=new FileReader();
  r.onload=()=>{try{cb(JSON.parse(r.result))}catch(e){toast("JSON 解析失败")}};r.readAsText(f,"utf-8");input.value=""}}
function normalizeQ(q){
  const nq=Object.assign({},q);
  nq.objective=q.objective!==undefined?q.objective:(["单选","多选","判断","填空"].includes(q.type));
  nq.kind=q.kind||(["单选","多选","判断"].includes(q.type)?"obj":"sub");
  nq.paper=q.paper||"";nq.score=Number(q.score)||1;nq.acceptable=q.acceptable||[];nq.choices=q.choices||[];
  nq.hot=!!q.hot;nq.hotLabel=q.hotLabel||"考点重点";nq.section=q.section||"导入题目";nq.group=q.group||"导入题目";
  nq.topic=q.topic||nq.group;  // 导入试卷保留原始 group 作为知识点分组
  nq.answer=q.answer||("答案："+(q.answerKey||(q.acceptable||[]).join("/")));
  nq.stemText=q.stemText||String(q.stem||"").replace(/<[^>]+>/g,"");
  nq.answerText=q.answerText||String(q.answer||"").replace(/<[^>]+>/g,"");
  if(!nq.id)nq.id="imp_"+Date.now()+"_"+Math.random().toString(36).slice(2,7);
  return nq;
}
function renderBankList(){
  const box=document.getElementById("bankList");
  box.innerHTML=bankList.map(b=>{
    const qs=(b.builtin?BUILTIN:getBank(b.id)).questions||[];
    return `<div class="bank-item ${b.id===curBank?'cur':''}"><div><div class="bn">${b.name}</div><div class="bm">${qs.length} 题${b.builtin?' · 内置':''}</div></div>`+
      `<div class="bops">${b.id===curBank?'<span class="bm">当前</span>':`<button data-use="${b.id}">切换</button>`}`+
      `${b.builtin?'':`<button data-del="${b.id}">删除</button>`}</div></div>`}).join("");
  box.querySelectorAll("[data-use]").forEach(b=>b.onclick=()=>{switchBank(b.dataset.use);renderBankList()});
  box.querySelectorAll("[data-del]").forEach(b=>b.onclick=()=>{
    if(!confirm("确定删除该试卷及其所有作答/标记/成绩？"))return;
    const id=b.dataset.del;
    ["marks","answers","history","settings"].forEach(s=>localStorage.removeItem(sk(s)));
    localStorage.removeItem("se_uni_bank_"+id);
    bankList=bankList.filter(x=>x.id!==id);saveJSON(IDX_KEY,bankList);
    delete allBanks[id];
    if(curBank===id)switchBank("__builtin__");
    renderBankSel();renderBankList();toast("试卷已删除")});
}
function importBank(obj){
  const arr=obj.questions||(Array.isArray(obj)?obj:null);
  if(!arr||!arr.length){toast("题库为空或格式不正确");return}
  const id="b_"+Date.now();
  const name=obj.name||("导入试卷 "+(bankList.length));
  const questions=arr.map(normalizeQ);
  allBanks[id]={id,name,questions};
  saveJSON("se_uni_bank_"+id,{id,name,questions});
  bankList.push({id,name,builtin:false});saveJSON(IDX_KEY,bankList);
  renderBankSel();renderBankList();switchBank(id);
  toast(`已导入试卷「${name}」共 ${questions.length} 题`);
}

/* ===== 事件绑定 ===== */
function applyFold(){
  const tb=document.getElementById("toolbar");
  tb.classList.toggle("folded",toolbarFolded);
  const btn=document.getElementById("foldBtn");
  btn.textContent=toolbarFolded?"▼ 展开工具栏":"▲ 收起工具栏";
  btn.classList.toggle("on",toolbarFolded);
  btn.title=toolbarFolded?"展开全部切换器与按钮":"做题时收起顶部工具栏";
}
document.getElementById("foldBtn").onclick=function(){toolbarFolded=!toolbarFolded;applyFold();saveSettings()};
applyFold();
document.getElementById("testBtn").onclick=function(){
  const on=document.body.classList.toggle("test-mode");this.classList.toggle("on",on);
  if(on){answers={};saveAnswers();VIEW=makeView();build();toast("自测模式：题目与选项已随机重排，答案已隐藏")}
  else{VIEW=baseData();build();toast("已显示答案，恢复原顺序")}};
document.getElementById("revealBtn").onclick=function(){
  autoReveal=!autoReveal;saveSettings();this.textContent="⚡ 即时解析："+(autoReveal?"开":"关");
  this.classList.toggle("on",autoReveal);toast(autoReveal?"已开启即时解析":"已关闭即时解析");};
document.getElementById("shuffleBtn").onclick=function(){if(!document.body.classList.contains("test-mode")){toast("请先进入自测模式");return}reshuffle()};
document.getElementById("gradeBtn").onclick=()=>grade();
document.getElementById("scClose").onclick=()=>document.getElementById("scorePanel").classList.remove("show");
document.getElementById("scAgain").onclick=resetAnswers;
document.getElementById("timerBtn").onclick=function(){const mins=prompt("请输入考试时长（分钟），1-180：","30");if(mins===null)return;const n=Number(mins);
  if(!Number.isFinite(n)||n<1||n>180){toast("时长需为 1-180 分钟");return}startExam(n)};
document.getElementById("timerPause").onclick=function(){timer.paused=!timer.paused;this.textContent=timer.paused?"继续":"暂停";toast(timer.paused?"计时已暂停":"计时继续")};
document.getElementById("timerSubmit").onclick=()=>finishExam(false);
document.getElementById("timerCancel").onclick=()=>cancelExam();
document.getElementById("historyBtn").onclick=function(){renderHistory();document.getElementById("historyPanel").style.display="block"};
document.getElementById("historyClose").onclick=function(){document.getElementById("historyPanel").style.display="none"};
document.getElementById("historyClear").onclick=function(){if(!confirm("确定清空本试卷成绩历史？"))return;history=[];saveHistory();renderHistory();toast("已清空成绩历史")};
document.getElementById("dataBtn")&&(document.getElementById("dataBtn").onclick=()=>document.getElementById("modal").classList.add("show"));
document.getElementById("modalClose").onclick=()=>document.getElementById("modal").classList.remove("show");
document.getElementById("modal").onclick=function(e){if(e.target===this)this.classList.remove("show")};
document.getElementById("bankManageBtn").onclick=function(){renderBankList();document.getElementById("bankModal").classList.add("show")};
document.getElementById("bankModalClose").onclick=()=>document.getElementById("bankModal").classList.remove("show");
document.getElementById("bankModal").onclick=function(e){if(e.target===this)this.classList.remove("show")};
document.getElementById("bankImportBtn").onclick=()=>document.getElementById("bankImpFile").click();
document.getElementById("bankImpBtn").onclick=()=>document.getElementById("bankImpFile").click();
readFile(document.getElementById("bankImpFile"),importBank);
document.getElementById("bankExp").onclick=()=>download((getBank(curBank).name||"题库")+".json",JSON.stringify({type:"se-question-bank",version:1,name:curBankName(),questions:BANK},null,2));
document.getElementById("bankTemplate").onclick=()=>download("题库模板.json",JSON.stringify({type:"se-question-bank",version:1,name:"我的试卷",questions:[
  {id:"q1",type:"单选",stem:"示例题干？",choices:[{k:"A",t:"选项A"},{k:"B",t:"选项B"}],answerKey:"A",answer:"答案：A。解析示例。",score:1,group:"示例知识点"}
]},null,2));
document.getElementById("expProgress").onclick=()=>download("进度-"+curBankName()+".json",JSON.stringify({type:"se-progress",version:1,bank:curBank,marks,answers,history},null,2));
document.getElementById("impProgBtn").onclick=()=>document.getElementById("impProgFile").click();
readFile(document.getElementById("impProgFile"),obj=>{
  if(obj.type!=="se-progress"&&!obj.marks){toast("进度格式不正确");return}
  marks=obj.marks||{};answers=obj.answers||{};history=obj.history||[];
  saveMarks();saveAnswers();saveHistory();build();renderStats();toast("已恢复进度");});
document.getElementById("clearBtn").onclick=function(){
  if(!confirm("确定清空本试卷所有标记和作答吗？此操作不可恢复。"))return;
  marks={};answers={};saveMarks();saveAnswers();build();renderStats();applyFilter();toast("已清空标记与作答")};
document.getElementById("exportBtn").onclick=function(){
  const c=counts();if(!c.marked){toast("当前范围还没有标记任何题目");return}
  let out="【"+curBankName()+"】标记题目清单\n生成时间："+new Date().toLocaleString()+"\n\n";
  [["wrong","❌ 错题"],["unsure","❓ 不会"],["key","⭐ 重点"]].forEach(([k,l])=>{
    const qs=baseData().filter(q=>marks[q.id]&&marks[q.id][k]);
    out+=`===== ${l}（${qs.length}）=====\n`;qs.forEach(q=>{out+=`[${q.no||q.id}] ${q.stemText||q.stem}\n    答案：${q.answerText||q.answer}\n\n`});out+="\n"});
  const blob=new Blob([out],{type:"text/plain;charset=utf-8"});const a=document.createElement("a");
  a.href=URL.createObjectURL(blob);a.download="标记清单.txt";a.click();URL.revokeObjectURL(a.href);toast("已导出标记清单 TXT")};

document.getElementById("revealBtn").classList.toggle("on",autoReveal);
document.getElementById("revealBtn").textContent="⚡ 即时解析："+(autoReveal?"开":"关");
renderBankSel();rebuildSwitchers();buildGroupSel();build();renderStats();renderFilters();
</script>
</body>
</html>
'''

html = TPL.replace("__DATA__", data_json)
out = BASE + "index.html"
open(out, "w", encoding="utf-8").write(html)
print("written:", out, len(html), "chars")
