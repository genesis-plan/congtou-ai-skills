#!/usr/bin/env python3
"""简历优化器 · 体检打分。无第三方依赖。

输入一份 JD 和一份简历，输出 0–100 分和五维明细：
  关键词覆盖 40 / 量化 20 / 动词 15 / 结构 8 / 时间线 10

用法：
    python score.py --jd jd.txt --resume resume.txt

只做诊断，不改简历；改写在 SKILL.md 第 2 步。
"""

import argparse
import re
import sys
from collections import Counter

LEXICON = """
用户增长 拉新 留存 转化率 复购 私域 公域 社群 内容运营 活动策划 选题 爆款 涨粉 投放 ROI GMV
数据复盘 复盘 数据分析 数据看板 埋点 AB测试 竞品分析 用户调研 需求调研 用户画像 漏斗
客户开发 陌拜 大客户 客单价 回款 续约 渠道 招投标 商务谈判 合同 应收账款
招聘 面试 薪酬 核算 员工关系 社保 公积金 考勤 培训 制度 会务 采购 固定资产 后勤
全盘账 报税 汇算清缴 成本核算 应收应付 金蝶 用友 SAP 审计 凭证 发票 预算 财务分析
前端 后端 全栈 Java Python Go SQL MySQL Redis 微服务 分布式 并发 性能优化 接口 重构
CI CD 容器 Docker K8s 运维 监控 故障 日志 代码评审 单元测试 需求评审 PRD 原型
项目管理 排期 里程碑 风险 跨部门 协同 落地 闭环 从0到1 标准化 流程
教师 课标 备课 教案 班级管理 家校沟通 教研 续班率 教师资格证 授课 课堂
护士 执业证 病历 院感 三查七对 急救 临床 患者沟通 科室
客服 工单 首响 解决率 满意度 投诉 话术 售后
Excel Word PPT WPS 企业微信 钉钉 飞书 剪映 Photoshop PS CAD
英语 四级 六级 雅思 托福 普通话 驾驶证 会计证 中级职称 CPA 人力资源管理师
制造 排产 良率 5S 精益 库存周转 设备点检 供应链 仓储 物流 质检
电商 详情页 主图 直播 带货 选品 店铺 退款率
天猫 淘宝 京东 拼多多 抖音电商 旗舰店 直通车 千川 大促 推广 周报 月报 差评 上架 库存
转化 客单价 会员 短视频 达人 种草 预算 数据 报表 方案 优化 团队管理
"""

LEXICON_EN = """
sql python tableau excel r sas spss dashboard kpi roi
stakeholder communication reporting analysis seo sem crm erp salesforce
agile scrum roadmap jira ecommerce retention acquisition churn pricing inventory
recruiting payroll onboarding compliance forecasting budgeting audit
amazon shopify etsy listings ppc advertising copywriting
"""

PHRASES_EN = [
    "a/b testing", "ab testing", "power bi", "data visualization", "pivot table",
    "google analytics", "market research", "project management", "conversion rate",
    "user growth", "stakeholder management", "supply chain", "customer success",
    "cost reduction", "go-to-market",
]

WEAK_VERBS = ["负责", "协助", "参与", "配合", "帮助"]
FRESH_GRAD_HINTS = ["在校", "毕业", "应届", "实习", "校招", "学生会", "课题"]


def build_lexicon():
    words = set()
    for w in (LEXICON + LEXICON_EN).split():
        w = w.strip()
        if w:
            words.add(w.lower() if w.isascii() else w)
    for p in PHRASES_EN:
        words.add(p.lower())
    return sorted(words, key=len, reverse=True)


def count_hits(text_lower, words):
    used = Counter()
    occupied = [False] * len(text_lower)
    for w in words:
        if w.isascii():
            pat = re.compile(r"(?<![a-z0-9+#])" + re.escape(w) + r"(?![a-z0-9+#])")
            for m in pat.finditer(text_lower):
                i, j = m.start(), m.end()
                if not any(occupied[i:j]):
                    used[w] += 1
                    for k in range(i, j):
                        occupied[k] = True
            continue
        start = 0
        while True:
            idx = text_lower.find(w, start)
            if idx == -1:
                break
            if not any(occupied[idx:idx + len(w)]):
                used[w] += 1
                for i in range(idx, idx + len(w)):
                    occupied[i] = True
            start = idx + len(w)
    return used


def read_text(path, label):
    try:
        with open(path, encoding="utf-8") as f:
            return f.read()
    except FileNotFoundError:
        print("找不到" + label + "文件：" + path)
        sys.exit(2)
    except UnicodeDecodeError:
        print(label + "文件不是 UTF-8 编码：" + path + "，另存为 UTF-8 再试。")
        sys.exit(2)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--jd", required=True)
    ap.add_argument("--resume", required=True)
    ap.add_argument("--top", type=int, default=30)
    args = ap.parse_args()

    jd = read_text(args.jd, "JD")
    resume = read_text(args.resume, "简历")
    rl = resume.lower()

    words = build_lexicon()
    jd_lower = jd.lower()
    hits = (count_hits(jd_lower, [w for w in words if w.isascii()])
            + count_hits(jd_lower, [w for w in words if not w.isascii()]))

    if not hits:
        print("JD 里没匹配到词库关键词，手动列 3–5 条核心要求再对照。")
        return

    ordered = [w for w, _ in hits.most_common(args.top)]
    hit = [w for w in ordered if w in rl]
    miss = [w for w in ordered if w not in rl]
    coverage = len(hit) / len(ordered)

    nums = re.findall(r"\d+(?:\.\d+)?\s*[%％万千亿人天月年元倍+]", resume)
    s_quant = min(len(nums), 6) / 6 * 20

    weak = {v: resume.count(v) for v in WEAK_VERBS}
    n_weak = sum(weak.values())
    s_verb = max(0.0, 15 - n_weak * 2.5)

    chars = len(resume.replace("\n", "").replace(" ", ""))
    if 400 <= chars <= 1400:
        s_len = 8
    elif 250 <= chars < 400 or 1400 < chars <= 2000:
        s_len = 5
    else:
        s_len = 2

    years = len(re.findall(r"(?:19|20)\d{2}", resume))
    s_time = 10 if years >= 4 else (7 if years >= 2 else 3)

    s_cov = coverage * 40
    total = s_cov + s_quant + s_verb + s_len + s_time

    print("总分：%.0f/100" % total)
    print("  关键词覆盖 %.0f/40　量化 %.0f/20　动词 %.0f/15　结构 %d/8　时间线 %d/10"
          % (s_cov, s_quant, s_verb, s_len, s_time))
    print("")
    print("关键词：共 %d　覆盖 %d（%.0f%%）" % (len(ordered), len(hit), coverage * 100))
    print("已覆盖：" + ("、".join(hit) if hit else "无"))
    print("缺失：" + ("、".join(miss) if miss else "无"))
    print("")
    line = "量化痕迹 %d 处；弱动词 %d 处" % (len(nums), n_weak)
    if n_weak:
        line += "（" + "、".join("%s%d" % (k, v) for k, v in weak.items() if v) + "）"
    line += "；篇幅约 %d 字；年份 %d 个" % (chars, years)
    print(line)

    is_fresh = any(h in resume for h in FRESH_GRAD_HINTS) and not re.search(
        r"\d+\s*年(以上)?(工作)?经验", resume)

    print("")
    print("—— 结论 ——")
    if is_fresh:
        print("应届 / 在校简历：先别算分。走项目化重构，把课程、实习、社团拆成「背景—动作—结果」，每句塞一个 JD 词。")
    elif total < 50:
        print("50 分以下：命中率很低。先核对缺失词是真没做过还是没写出来，后者改一句就能提 10 分。")
    elif total < 70:
        print("50–70 分：可投，但先补量化再投，能到 75 再说。")
    elif total < 85:
        print("70–85 分：可以投。重点不再是加词，而是把句子改成成果句。")
    else:
        print("85 分以上：别改了，改多了反而假。去准备面试。")


if __name__ == "__main__":
    main()
