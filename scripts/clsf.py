# -*- coding: utf-8 -*-
"""
Classify .md files in a directory into 4 categories and MOVE them into
subdirectories named by category under that same directory.

Usage:
  python _classify_derep.py <dir>            # dry run: distribution + audit TSV only
  python _classify_derep.py <dir> --apply    # actually move files
  python _classify_derep.py <dir> --recursive # also process md files in subdirs
  python _classify_derep.py <dir> --limit N  # only first N (for sampling)

Target layout:
  <dir>/<category>/<slugified-title>.md
"""
import glob, re, os, sys, hashlib, shutil, argparse
from collections import Counter, defaultdict

CATS = ['技术教程', '观点评论', '总结复盘', '其它']
TITLE_W = {'技术教程': 3.0, '观点评论': 5.0, '总结复盘': 3.0, '其它': 1.0}

# ---- weighted keyword tables (title weight 3, body weight 1) ----
# Each list: (keyword, weight). Weight is multiplied by field factor.
TITLE = {
 '技术教程': ['教程','指南','手册','宝典','心流法','保姆级','喂饭','实操','实战','搭建','接入','配置','部署',
   '安装','从零到上手','从0到上手','零基础','零代码','入门','上手','速通','手把手','教学','训练营','全流程',
   '工作流','自动化','提示词','指令','prompt','咒语','调教','拆解','玩法','制作','生成','一键','神器','工具',
   '软件','插件','本地部署','服务器','网站','小程序','应用','搭建','变现','命令','代码','编程','开发'],
 '观点评论': ['观点','评论','如何看待','怎么看','为什么','本质','趋势','思考','认知','思维','决策','战略',
   '规划','建议','避坑','血淋淋','科普','理解','是什么','意味着','未来','往哪走','灯塔','随笔','感悟','洞察',
   '真相','误区','反思','聊聊','浅谈','解读','分析','判断','逻辑','原理','底层','第一性','长期主义','认知差',
   '信息差','深度','万字','启示','忠告','提醒','警惕','意义','价值','争议','风口','红利','周期','规律',
   '凭什么','共同点','崛起','错过','失败','成功','分水岭','拐点','信号','本质'],
 '总结复盘': ['复盘','回顾','从0到1','从0到','0到1','0-1','数据分享','月入','涨粉','成交','营收',
   '流水','踩坑','经验分享','我如何','我是如何','全过程','亲历','跑通','冷启动','起号','第一单','首单',
   '千粉','裸辞','重启','逆袭','账号','小红书','视频号','抖音','油管','youtube','公众号','跨境','独立站',
   '电商','带货','直播','副业','第一笔','入账','净赚','毛利','复盘'],
 '其它': [],
}
BODY = {
 '技术教程': ['步骤','第一步','第二步','第三步','打开','点击','输入','安装','运行','代码','命令','参数',
   '配置','部署','教程','工具','插件','模型','接口','api','提示词','prompt','工作流','自动化','生成','导出',
   '设置','保存','复制','粘贴','注册','登录','下载','上传','文件夹','终端','命令行','参数','返回值'],
 '观点评论': ['我认为','我觉得','在我看来','本质','其实','值得','应该','趋势','未来','观点','思考','认知',
   '逻辑','原理','底层','长期','问题','因为','所以','但是','然而','首先','其次','最后','综上','换句话说'],
 '总结复盘': ['复盘','结果','数据','收入','成交','粉丝','第一','然后','最终','总结','经验','教训','开始',
   '后来','一个月','两个月','三个月','半年','一年','当天','第二天','第一周','第一个月','金额','元','万','粉',
   '流水','营收','利润','成本','投入','产出'],
 '其它': [],
}

def slug(title):
    return ''.join(c if c.isalnum() else '-' for c in title)

def score(text_title, body, cat):
    s = 0.0
    tl = text_title.lower()
    tw = TITLE_W.get(cat, 3.0)
    for kw in TITLE[cat]:
        if kw.lower() in tl:
            s += tw
    bl = body.lower()
    for kw in BODY[cat]:
        c = bl.count(kw.lower())
        if c:
            s += min(c, 4) * 1.0
    return s

def classify(title, body):
    st = {c: score(title, body, c) for c in CATS}
    # 其它 = low total signal
    ranked = sorted(st.items(), key=lambda x: -x[1])
    top, second = ranked[0], ranked[1]
    total = sum(st.values())
    if top[1] < 3.0 or (top[1] - second[1]) < 1.0 and top[1] < 6.0:
        return '其它', st, 0.0
    conf = (top[1] - second[1]) / top[1] if top[1] else 0.0
    return top[0], st, conf

def collect_md(root, recursive=False):
    if recursive:
        pat = os.path.join(root, '**', '*.md')
        files = glob.glob(pat, recursive=True)
        # exclude files that are already inside a category subdir
        out = []
        for f in files:
            rel = os.path.relpath(f, root)
            parts = rel.split(os.sep)
            if len(parts) > 1 and parts[0] in CATS:
                continue
            out.append(f)
        return sorted(out)
    return sorted(glob.glob(os.path.join(root, '*.md')))

def main():
    ap = argparse.ArgumentParser(description='Classify and move .md files into category subdirs.')
    ap.add_argument('dir', nargs='?', default='.', help='directory to process (default: current dir)')
    ap.add_argument('-a', '--apply', action='store_true', help='actually move files (default: dry run)')
    ap.add_argument('-r', '--recursive', action='store_true', help='also process md files in subdirectories')
    ap.add_argument('-l', '--limit', type=int, default=None, help='only process first N files')
    args = ap.parse_args()

    root = os.path.abspath(args.dir)
    if not os.path.isdir(root):
        sys.exit(f'error: not a directory: {args.dir}')

    files = collect_md(root, args.recursive)
    if args.limit:
        files = files[:args.limit]

    # existing target basenames (avoid clobbering)
    used = set()
    for cat in CATS:
        for p in glob.glob(os.path.join(root, cat, '*.md')):
            used.add(os.path.basename(p))

    rows = []
    dist = Counter()
    conf_by_cat = defaultdict(list)
    for f in files:
        t = open(f, encoding='utf-8', errors='replace').read()
        m = re.search(r'^#\s+(.*)', t, re.M)
        title = m.group(1).strip() if m else os.path.basename(f)
        body = t
        cat, st, conf = classify(title, body)
        dist[cat] += 1
        conf_by_cat[cat].append(conf)
        s = slug(title) or 'untitled'
        s = s[:120].strip('-') or 'untitled'
        if s == 'untitled':
            s = os.path.splitext(os.path.basename(f))[0]
        name = s
        if name in used:
            h = hashlib.md5(f.encode('utf-8')).hexdigest()[:8]
            name = f'{s}__{h}'
        used.add(name)
        rows.append((f, cat, name, round(conf,2), title))
        if args.apply:
            dst_dir = os.path.join(root, cat)
            os.makedirs(dst_dir, exist_ok=True)
            dst = os.path.join(dst_dir, name + '.md')
            if os.path.abspath(dst) == os.path.abspath(f):
                # already in place
                pass
            elif os.path.exists(dst):
                sys.exit(f'error: destination already exists, aborting: {dst}')
            else:
                shutil.move(f, dst)

    # report
    print('=== APPLY' if args.apply else '=== DRY RUN', '| root:', root, '| files:', len(files))
    for c in CATS:
        cs = conf_by_cat[c]
        avg = sum(cs)/len(cs) if cs else 0
        low = sum(1 for x in cs if x < 0.34)
        print(f'  {c}: {dist[c]}  (avg conf {avg:.2f}, low-conf {low})')

    # audit TSV (written to root so it sits next to the files being organized)
    audit = os.path.join(root, '_classify_audit.tsv')
    with open(audit, 'w', encoding='utf-8') as fh:
        fh.write('category\tconf\tsource\ttitle\taction\n')
        for f, cat, name, conf, title in rows:
            action = f'move -> {os.path.join(cat, name + ".md")}' if args.apply else f'dry: {os.path.join(cat, name + ".md")}'
            fh.write(f'{cat}\t{conf}\t{f}\t{title}\t{action}\n')
    print('audit ->', audit)

if __name__ == '__main__':
    main()
