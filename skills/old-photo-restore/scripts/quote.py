#!/usr/bin/env python3
"""老照片修复报价计算器：按等级、数量、加项、加急算出报价单并给出一句话话术。"""

import argparse

GRADES = {
    "A": ("轻微", 29, 1),
    "B": ("中度", 49, 1),
    "C": ("重度", 89, 2),
    "D": ("特重", 149, 3),
}

ADDONS = {
    "color": ("黑白上色", 30),
    "upscale": ("4K超分", 20),
    "video": ("复活视频", 49),
    "bg": ("换背景", 40),
    "frame": ("相框排版", 30),
}

RUSH = {
    "none": ("正常", 1.0),
    "24h": ("24小时加急", 1.5),
    "same-day": ("当日出图", 2.0),
}


def batch_rate(count):
    if count >= 10:
        return 0.75
    if count >= 5:
        return 0.80
    return 1.0


def build(args):
    grade_name, unit, base_days = GRADES[args.grade]
    addon_lines = []
    addon_sum = 0
    for key, (label, price) in ADDONS.items():
        if getattr(args, key):
            addon_lines.append(f"  · {label}：+{price} 元/张")
            addon_sum += price

    per_photo = unit + addon_sum
    subtotal = per_photo * args.count
    rate = batch_rate(args.count)
    after_batch = subtotal * rate
    rush_name, rush_rate = RUSH[args.rush]
    total = int(round(after_batch * rush_rate))
    deposit = int(round(total * 0.3))
    balance = total - deposit

    if args.rush == "same-day":
        days = 0
    elif args.rush == "24h":
        days = 1
    else:
        days = base_days + (args.count - 1) // 5

    lines = [
        "【报价单】老照片修复",
        f"等级：{args.grade} {grade_name}（{unit} 元/张）",
        f"数量：{args.count} 张",
    ]
    if addon_lines:
        lines.append("加项：")
        lines.extend(addon_lines)
    lines.append(f"单张小计：{per_photo} 元")
    if rate < 1:
        lines.append(f"批量折扣：{int(round((1 - rate) * 100))}% off")
    if rush_rate > 1:
        lines.append(f"加急：{rush_name}（×{rush_rate}）")
    lines.append(f"合计：{total} 元")
    lines.append(f"定金（30%）：{deposit} 元；尾款：{balance} 元")
    duration = "当日" if days == 0 else f"{days} 天"
    lines.append(f"工期：{duration}（收到合格原图后起算）")
    lines.append("")
    lines.append(
        f"话术：您这张属于 {args.grade} 级（{grade_name}），{args.count} 张合计 {total} 元，"
        f"先付定金 {deposit} 元，{duration}内给带水印预览，满意后再付尾款 {balance} 元发高清原图，免费改两次。"
    )
    return "\n".join(lines)


def main():
    p = argparse.ArgumentParser(description="老照片修复报价计算器")
    p.add_argument("--grade", default="B", choices=list(GRADES), help="损伤等级 A/B/C/D")
    p.add_argument("--count", type=int, default=1, help="张数")
    p.add_argument("--color", action="store_true", help="黑白上色")
    p.add_argument("--upscale", action="store_true", help="4K超分")
    p.add_argument("--video", action="store_true", help="复活视频")
    p.add_argument("--bg", action="store_true", help="换背景")
    p.add_argument("--frame", action="store_true", help="相框排版")
    p.add_argument("--rush", default="none", choices=list(RUSH), help="加急方式")
    args = p.parse_args()
    if args.count < 1:
        p.error("--count 必须大于 0")
    print(build(args))


if __name__ == "__main__":
    main()
