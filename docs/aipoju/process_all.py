#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
遍历 4017 个 _derep.md 文件，做两件事：
1. 正文自我介绍中的作者名 → XXX
   - 我是<作者名> → 我是XXX
   - 我叫<作者名> → 我叫XXX
   - 大家好，我是<作者名> → 大家好，我是XXX
   - 排除：职业/身份/地域描述（我是做茶叶的、我是老师、我是程序员、我是宝妈...）
2. 删除广告营销信息
   - 引流联系方式、扫码/二维码、报名入口、社群/训练营/直播推广、关注点赞引导、商务合作、纯话题标签行等
   - 保留：正文内容、产品功能描述（扫码登录/授权/支付）、元数据行、人物案例场景
"""
import re, glob, os, sys, io

root = r"D:\docs\scys\flygon-zhuanqian-zhoubao\docs\aipoju"
files = sorted(glob.glob(os.path.join(root, "*_derep.md")))

# ---------- 读取原作者名单 ----------
author_names = []
with open(os.path.join(root, "_author_names.txt"), encoding="utf-8") as f:
    for line in f:
        n = line.strip()
        if len(n) >= 2 and not re.fullmatch(r'[\x00-\x7f]+', n):
            author_names.append(n)
# 长名优先，防止「阿木木」覆盖「一只阿木木」
author_names = sorted(set(author_names), key=len, reverse=True)

# 编译正文作者名替换正则：我是/我叫 + 作者名（后面紧跟 标点/空格/换行/括号/逗号/句号/的/，/。/！/？/、/；/：/）/结尾
alt = "|".join(re.escape(n) for n in author_names)
body_author_pat = re.compile(r'(我是|我叫)(' + alt + r')(?=[，。！？、；：、 \t\r\n（\(\)）]|$)')

# 广告删除正则（逐行判断 + 少量多行模式）
AD_LINE_PATTERNS = [
    # 联系方式/引流
    r'微信号\s*[:：]\s*\S+',
    r'加\s*微信\s*[:：]?\s*\S*',
    r'加\s*V\s*[:：]?\s*\S*',
    r'私聊\s*我\s*[:：]?\s*\S*',
    r'扫码\s*(?:报名|预约|登录|授权|支付|进入|查看|即可|就能)?\s*[,，。\.]?',
    r'二维码\s*(?:查看|进入|即可|报名|预约)?\s*[,，。\.]?',
    r'长按\s*(?:识别|图片|二维码)',
    # 活动/课程/社群售卖
    r'报名\s*(?:入口|链接|方式|从速|截止|名额)',
    r'训练营\s*(?:招募|开班|报名|火热|进行中)',
    r'(?:社群|知识星球|星球)\s*(?:招募|加入|入群|招新|火热)',
    r'直播\s*(?:预告|预约|开播|通知|入口)',
    r'名额\s*(?:有限|不多|所剩|紧张)',
    r'限时\s*(?:优惠|免费|特价|折扣)',
    r'福利\s*(?:领取|拿|送|放送)',
    r'拼团|秒杀|下单\s*(?:链接|地址)?',
    # 账号推广
    r'(?:关注|点赞|在看|转发|收藏)\s*(?:我|一下|有奖|送书|领取)',
    r'公众号\s*(?:ID|名称|搜索|后台|回复)\s*[:：]?\s*\S+',
    r'商务合作\s*[:：]?\s*\S+',
    r'投稿\s*[:：]?\s*\S+',
    r'转载\s*(?:请|需|须)?\s*(?:联系|授权|注明)',
    r'赞助\s*[:：]?\s*\S+',
    r'广告位\s*(?:招租|出租|合作)',
    # 纯话题标签行：整行只有 #tag# #tag2# ...
    r'^\s*(?:#[^#\n]+#\s*)+\s*$',
]
ad_line_re = [re.compile(p, re.IGNORECASE) for p in AD_LINE_PATTERNS]

# 多行广告块：连续的广告行（允许中间夹 1 个空行）
# 先按行标记，再合并连续块删除

# 元数据行前缀（保留）
META_PREFIX = re.compile(r'^\s*(?:>?\s*(?:作者|发布时间|来源|出处|原文|链接|标题)\s*[：:]|#+\s)')

# 功能性扫码（保留）
FUNC_SCAN = re.compile(r'扫码\s*(?:登录|授权|支付|绑定|验证)')

# 场景设定行（保留）
SCENE_LINE = re.compile(r'^>\s*\*\*[^*]+场景\*\*')

# 统计
stats = {"files": 0, "body_author_replaced": 0, "ad_lines_removed": 0, "ad_blocks_removed": 0}

def process_file(fp):
    with open(fp, "rb") as f:
        raw = f.read()
    try:
        text = raw.decode("utf-8")
    except UnicodeDecodeError:
        return False

    original = text
    lines = text.split("\n")

    # ---------- 任务一：正文作者名替换 ----------
    new_lines = []
    for ln in lines:
        # 只在非元数据行、非场景行做替换
        if not META_PREFIX.match(ln) and not SCENE_LINE.match(ln):
            def repl(m):
                stats["body_author_replaced"] += 1
                return m.group(1) + "XXX"
            ln = body_author_pat.sub(repl, ln)
        new_lines.append(ln)

    # ---------- 任务二：删除广告行 ----------
    # 先标记每行是否为广告
    is_ad = [False] * len(new_lines)
    for i, ln in enumerate(new_lines):
        if META_PREFIX.match(ln) or SCENE_LINE.match(ln) or FUNC_SCAN.search(ln):
            continue
        for pat in ad_line_re:
            if pat.search(ln):
                is_ad[i] = True
                break

    # 合并连续广告块（允许中间 1 个空行）
    i = 0
    cleaned = []
    while i < len(new_lines):
        if is_ad[i]:
            # 找块结束
            j = i
            while j < len(new_lines) and (is_ad[j] or (j+1 < len(new_lines) and new_lines[j].strip() == "" and is_ad[j+1])):
                if is_ad[j]:
                    stats["ad_lines_removed"] += 1
                j += 1
            stats["ad_blocks_removed"] += 1
            # 保留块前后各最多 1 个空行，避免产生 3+ 连续空行
            # 这里直接跳过整块，后面统一压缩空行
            i = j
        else:
            cleaned.append(new_lines[i])
            i += 1

    # 压缩连续空行：最多保留 2 个
    final_lines = []
    blank = 0
    for ln in cleaned:
        if ln.strip() == "":
            blank += 1
            if blank <= 2:
                final_lines.append(ln)
        else:
            blank = 0
            final_lines.append(ln)

    new_text = "\n".join(final_lines)
    if new_text != original:
        with open(fp, "wb") as f:
            f.write(new_text.encode("utf-8"))
        return True
    return False

# ---------- 主循环 ----------
for idx, fp in enumerate(files, 1):
    if process_file(fp):
        stats["files"] += 1
    if idx % 500 == 0:
        print(f"  进度: {idx}/{len(files)} ...", flush=True)

print("=== 完成 ===")
print(f"修改文件数: {stats['files']}")
print(f"任务一(正文作者名→XXX): {stats['body_author_replaced']} 处")
print(f"任务二(广告行删除): {stats['ad_lines_removed']} 行, {stats['ad_blocks_removed']} 块")