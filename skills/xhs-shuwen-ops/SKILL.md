---
name: xhs-shuwen-ops
description: 小红书"薯味"文案写作与合规审查技能。当用户需要写小红书笔记、把通用文案改成有薯味（口语化、Emoji排版、平台黑话、真实体验感）的爆款风格、或发布前检查文案是否会被限流封号时使用。覆盖：薯味风格改写、AI腔清洗、极限词/引流/硬广合规检查、爆款标题与正文结构模板。不做的事：不自动发布、不做矩阵群控、不代操作账号。
agent_created: true
---

# 小红书薯味文案与合规运营

## Overview

帮助用户把任何产品/主题写成有"薯味"的小红书笔记，并在发布前做合规体检。解决两个真实痛点：(1) AI生成的文案一眼假，满篇"此外/值得一提/在当今时代"，用户一眼识破、跳出率高；(2) 不小心踩极限词、硬广、引流微信，被限流甚至封号。

## 核心用法

### 场景1：从零写一篇薯味笔记
输入：产品/主题、目标人群、想突出的卖点、**这篇笔记的目标（要曝光/要卖货/要涨粉）**。
输出：标题（2-3个候选）+ 正文 + 标签 + 结尾转化动作。
先按 `references/marketing-conversion-guide.md` 定人群和卖点，再套薯味结构。

### 场景2：把已有文案改成薯味
输入：一段现成文案（可能是AI写的或用户写的）。
输出：薯味改写版 + 标注改了哪些地方（为什么改）。
先按 `references/ai-flavor-blacklist.md` 清洗AI腔，再按风格指南加薯味。

### 场景3：发布前合规体检
输入：准备发布的笔记全文。
输出：逐条列出风险点（极限词、引流话术、硬广、虚假承诺），并给出可直接替换的合规写法。
依据 `references/compliance-checklist.md`。

## 落笔前：先判断值不值得写（准入）

写之前先过三道关，不过就不该硬写：
1. **有没有真实体验？** 用户没用过的产品，不编体验。可以写"开箱第一印象"，不能写"用了一个月的效果"。
2. **有没有差异化？** 全网都在写的雷同卖点（"平价大碗""国货之光"），没有自己的观察点就别发，发了也是淹没。
3. **会不会违规？** 功效承诺、敏感品类、引流微信——先看 `references/compliance-checklist.md`，踩线的不写。

**再定转化方向**：这篇要曝光/卖货/涨粉，写法不同——先看 `references/marketing-conversion-guide.md`。

判断结论要明说：可以写 / 建议只写某一角 / 别写（说明原因）。

## 关键原则（必须遵守）

1. **真实感优先于华丽**：薯味的核心是"像一个真人在分享体验"，不是堆Emoji。宁可朴素真实，不可华丽虚假。
2. **合规是底线**：宁可流量平庸，不可违规封号。任何极限词、诱导引流、虚假承诺必须改掉。
3. **不编造数据**：不写"销量第一""10万人在用"这类无依据的表述。
4. **保留用户的真实信息**：改写时用户提到的真实体验、具体细节要保留并强化，这是薯味的灵魂。

## 执行顺序

- 写新笔记：先按 `references/marketing-conversion-guide.md` 定人群/卖点/目标 → 套用 `assets/note-template.md` → 按 `references/shuwen-style-guide.md` 填内容 → 用 `references/compliance-checklist.md` 自检。
- 改写文案：先用 `references/ai-flavor-blacklist.md` 清洗AI腔 → 再按风格指南加薯味 → 补转化链路（marketing-conversion-guide）→ 最后合规自检。

## 资源索引

- `references/marketing-psychology-theory.md` — 营销理论与消费心理学：AISAS种搜购晒闭环、社会认同/损失厌恶/FOMO/禀赋效应/心理账户/信任转移、情绪价值逻辑
- `references/real-viral-cases.md` — 真实爆款案例库（2026实测）：道歉体、减法体、翻车复盘体、信任话术、收藏型内容、反转标题句式
- `references/marketing-conversion-guide.md` — 营销转化指南：人群卖点匹配、缺点反转成卖点、转化链路、不同目标写法
- `references/shuwen-style-guide.md` — 薯味风格指南：标题公式、正文五段式、Emoji用法、平台口语、爆款情感套路
- `references/ai-flavor-blacklist.md` — AI腔黑名单词表：要删掉/替换的典型AI表达及替换方案
- `references/compliance-checklist.md` — 合规检查清单：极限词、引流话术、硬广红线、功效承诺、反不正当竞争、报备规则
- `assets/note-template.md` — 薯味笔记模板（填空式，五段式），写新笔记时直接套用
