# 葱头 AI 技能仓库

> **English** — A set of practical, Chinese-first AI agent skills: a resume optimizer that scores a resume against a job description and then rewrites it, an old-photo restoration order assistant, and a Xiaohongshu (RED) copywriting + compliance checker. Each folder is a drop-in agent skill (`SKILL.md` at its root). MIT licensed, free to use.

普通人（尤其零基础、中老年）能直接装上就用的中文 AI 技能。每个技能都是一个 `SKILL.md` 加配套的 references / scripts，放进任何支持 Agent Skills 的客户端即可使用。

作者：会思考的葱头（抖音 55726640404）· 599 粉的普通创作者，不是技术大牛，做的都是自己每天真在用的东西。

## 技能清单

### 1. 简历优化器 `resume-optimizer`

先给简历打分，再按目标岗位改写，最后配 10 道面试题。

- 输入：一份岗位 JD + 一份现有简历
- 输出：0–100 分五维体检（关键词覆盖 40 / 量化 20 / 动词 15 / 结构 8 / 时间线 10）、关键词对照表、改写全文、修改说明、10 道面试题与答题骨架、待补数字清单
- 特点：不编造经历和数字，缺什么数据就列成待补清单让本人填；不靠"我觉得"，靠脚本算分

```bash
python scripts/score.py --jd jd.txt --resume resume.txt
```

实测：一份电商运营简历改前 26 分（关键词覆盖 43%、量化 0 处、弱动词 6 处），改后 69 分（覆盖 71%、量化 10 处）。

### 2. 老照片修复接单助手 `old-photo-restore`

客户发来一张老照片，判断损伤等级（A/B/C/D）、算报价、给修复与上色提示词、出前后对比图、备好接单话术与返修边界。

适合在闲鱼、小红书、本地社群接"老照片修复、黑白上色、破损补全"这类单子的人。

### 3. 小红书薯味文案与合规助手 `xhs-shuwen-ops`

写小红书笔记、把文案改出"薯味"、发布前查一遍极限词与硬广风险。

- 选题与标题、正文结构、口语化改写
- AI 味黑名单：哪些词一看就是机器写的
- 合规清单：极限词、医疗功效、引流话术的踩线点

## 安装

把对应目录整个拷到你的 Agent 技能目录，例如：

- Windows：`%LOCALAPPDATA%\Doubao\User Data\Default\.doubao\agent_mode\workspace\.user_skills\`
- macOS / Linux：`~/.doubao/agent_mode/workspace/.user_skills/`

目录第一层必须是 `SKILL.md`。拷完重启客户端，或在新会话里直接说技能名调用。

## 这些技能在哪儿能拿到

| 平台 | 说明 |
| --- | --- |
| 本仓库 | 完全免费，随便用，MIT 协议 |
| SkillPay（支付宝） | 订阅 ¥2.99/月，含免费试用，装不上可以由 Agent 一键代装 |
| 虾评 xiaping | 免费众测版，可直接下载 |

收费的意义只有一个：让做技能这件事能持续下去。免费版和付费版内容一致，不藏东西。

## 反馈

用得不对劲、想要什么新技能，去抖音「会思考的葱头」留言，或者开 issue。我不会写代码，但你说的场景我听懂了就能把它做成技能。

## License

MIT
