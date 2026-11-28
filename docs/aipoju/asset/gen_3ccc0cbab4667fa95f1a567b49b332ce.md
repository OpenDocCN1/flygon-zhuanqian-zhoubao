# AI 排版名片：从一堆乱数据到一张网页

采集回来的资料常常是一团乱麻——字段缺斤少两、格式五花八门、还夹着图片和二进制文件。下面这套 n8n 流程要解决的正是这件事：先把数据洗干净，再让大模型补上标题、标签、能力清单和格言，最后由两个 Code 节点把一切拼成一张能直接分享的网页名片。

## 1）提示词：只喂纯文本

Agent 节点里最关键的一条规矩是——只给模型纯文本。头像、二维码这类二进制内容一概不要往里塞，否则模型容易被无关信息带偏。

字段约定如下（写进提示词里）：

```
"headline": "字符串，姓名与坐标组合，例：小石学长｜深圳宝安",
"subtitle": "一句话定位，不超过18字",
"tags": ["不超过5个短标签，每个不超过10字"],
"offers": ["不超过6条服务/能力要点，每条<=20字，动词开头"],
"motto": "不超过30字，可为空"
```

模板里能取到的就五个值：

```
名称：{{ $json.name || '' }}
坐标：{{ $json.location || '' }}
标签：{{ ($json.tags || []).slice(0,5).join('，') }}
我能提供：{{ ($json.offers || []).slice(0,6).join('，') }}
格言：{{ $json.motto || '' }}
```

提示词末尾还要补一句硬要求：只输出严格 JSON，不要用 markdown 包裹。解析失败十有八九都是栽在这里——要么提示词没把话说死，要么模型自己多写了一段废话。

## 2）ChatModel（真正干活的“大脑”）

作用：接住 Agent 递来的提示，生成文案草稿，也就是标题、副标题，以及重新加工过的 tags、offers、motto。

要点：路由不用动，只要把住一点——喂进去的必须是纯文本。

这里我选的是 DeepSeek。国内外的模型都行，本地部署可以，买线上 API 也可以，后者需要到对应平台花钱申请。

DeepseekAPIKey 的获取地址：https://platform.deepseek.com/api_keys

充值在同一个页面完成，10 块钱能用挺久。我这号用了两个月，余额还剩一大半。

把页面上的 API 复制下来，回到 DeepSeek 节点里新增一条凭证，粘贴进去保存即可。

接着会看到 chat 和 reasoner 两个选项，分别对应网页端的普通模型和推理模型。咱们这活儿属于简单任务，普通的 chat 模型完全够用，而且响应更快。

## 3）Parser（输出解析器）

前提：AI Agent 节点里要勾上“需要特定输出格式”。

作用：把模型写出来的自然语言，转成规规矩矩的 JSON：

```
{
  "headline": "字符串，姓名与坐标组合，例：小石学长｜深圳宝安",
  "subtitle": "一句话定位，不超过18字",
  "tags": ["不超过5个短标签，每个不超过10字"],
  "offers": ["不超过6条服务/能力要点，每条<=20字，动词开头"],
  "motto": "不超过30字，可为空"
}
```

要点：万一解析报错，九成是提示词没要求纯 JSON，或者模型多输出了内容。这时候别急着改解析器，回 Agent 节点查提示词就行。

## 5. Code 节点：解析AI输出（约束+转义）

作用

把解析器吐出的 JSON，和第 2 节那份“清洗结果”按同样顺序合并，顺手做安全裁切与转义，补上联系方式，再把图片从清洗节点带回来，好让下一步的 HTML 节点有图可用。

关键点

- 读 AI Agent 的输出（headline/subtitle/tags/offers/motto），与“清洗与规范化”同序合并
- 把 baseList[i].binary 原样放回当前 item，后面才能拿到 binary.avatar / binary.qr
- 统一输出：headline / subtitle / tags[] / offers[] / motto / initials / wechat / phone / email / site / (binary)

常见坑

- 忘了把 binary 带回去，HTML 节点就取不到图
- headline 为空：回退成 name｜location，保证不空

```javascript
const items = $input.all();

function esc(s){ return String(s??'').replace(/&/g,'&amp;').replace(/</g,'&lt;').replace(/>/g,'&gt;').replace(/"/g,'&quot;'); }

function cut(s,n){ s=String(s||''); return s.length>n ? s.slice(0,n)+'…' : s; }

const baseList = $items('清洗与规范化', 0) || [];

for (let i=0;i<items.length;i++){

  const it   = items[i];

  const ai   = it.json.output ?? it.json ?? {};

  const base = (baseList[i] && baseList[i].json) ? baseList[i].json : {};

  const headline = esc(cut(ai.headline || `${base.name||''}｜${base.location||''}`, 32));

  const subtitle = esc(cut(ai.subtitle || (Array.isArray(base.tags)&&base.tags[0] || '自我介绍'), 36));

  const tags = (Array.isArray(ai.tags)&&ai.tags.length ? ai.tags : base.tags || [])

                .slice(0,8).map(t=>esc(cut(t,12)));

  const offers = (Array.isArray(ai.offers)&&ai.offers.length ? ai.offers : base.offers || [])

                  .slice(0,8).map(t=>esc(cut(t,22)));

  const motto = esc(cut((ai.motto ?? base.motto ?? ''), 36));

  const namePart = (headline||'student').split(/\||｜|·|，|,/)[0].trim();

  const baseName = namePart.replace(/\s+/g,'');

  const ts   = new Date().toISOString().replace(/[-:TZ.]/g,'').slice(0,14);

  const slug = (base.slug || (baseName||'student')+'_'+ts);

  const initials = (namePart || '名片').slice(0,2);

  // 联系方式继承清洗后的

  const wechat = esc(base.wechat || '');

  const phone  = esc(base.phone  || '');

  const email  = esc(base.email  || '');

  const site   = esc(base.site   || '');

  // ——关键：把 binary 和 *_base64 一起带回去——

  const fromClean = baseList[i] || {};

  it.binary = fromClean.binary || {};         // 给 HTML 节点 attachBinaryToJson 使用

  const avatar_base64 = base.avatar_base64 || '';

  const qr_base64     = base.qr_base64     || '';

  it.json = { headline, subtitle, tags, offers, motto, slug, initials, wechat, phone, email, site, avatar_base64, qr_base64 };

}

return items;
```

## 6. Code 节点：生成HTML

作用

把所有字段渲染成最终的名片网页：头像圆形显示，取 binary.avatar（兼容多种别名、url、base64）；二维码裁切放大，只露出中间那段码，别压住右下角；标题、副标题、标签、能力、联系方式、格言、页脚都是语义化组件。最后产出 html 字符串，写进 binary.data 当文件内容。

代码（科幻风格模板）：

```javascript
const items = $input.all();

/* ---------- 工具函数 ---------- */

const SEP = /[，,、;；\n\r\t]+/;

function esc(s) {
  return String(s ?? '')
    .replace(/&/g, '&amp;')
    .replace(/</g, '&lt;')
    .replace(/>/g, '&gt;')
    .replace(/"/g, '&quot;');
}

function toStr(v) { return String(v ?? '').trim(); }

function limit(s, n) { s = toStr(s); return s.length > n ? s.slice(0, n) + '…' : s; }

function ensureList(v, maxN, maxLen) {
  let arr = Array.isArray(v) ? v : toStr(v).split(SEP);
  return arr.map(x => esc(limit(x, maxLen))).filter(Boolean).slice(0, maxN);
}

function initialsFrom(name) {
  name = toStr(name);
  if (!name) return '名片';
  const zh = name.match(/[\u4e00-\u9fff]/g);
  if (zh && zh.length) return (zh[0] + (zh[1] || '')).slice(0, 2);        // 中文前2字
  const parts = name.split(/\s+/).filter(Boolean);
  if (parts.length >= 2) return (parts[0][0] + parts[1][0]).toUpperCase(); // 英文首字母
  return name.slice(0, 2).toUpperCase();
}

function safeSlug(name) {
  const base = toStr(name).replace(/\s+/g, '').replace(/[\\/:*?"<>|#%&{}$!@`^\[\]]+/g, '');
  const ts = new Date().toISOString().replace(/[-:TZ.]/g, '').slice(0, 14);
  return (base || 'student') + '_' + ts;
}

// 统一取图：兼容 URL / dataURL / json文件对象 / *_base64 / binary，多别名

function unifyImageSrc(d, key, aliases = [], fallbackMime = 'image/png') {
  const keys = [key, ...aliases];

  // 1) 直接字符串（URL / dataURL）
  for (const k of keys) {
    const v = d[k];
    if (typeof v === 'string' && /^https?:/i.test(v))      return v;
    if (typeof v === 'string' && /^data:image\//i.test(v)) return v;
  }

  // 2) JSON 文件对象 { data, mimeType }
  for (const k of keys) {
    const o = d[k];
    if (o && typeof o === 'object' && o.data) {
      return `data:${o.mimeType || fallbackMime};base64,${o.data}`;
    }
  }

  // 3) 纯 base64 镜像字段  xxx_base64 / 中文别名_base64
  const b64Keys = [ `${key}_base64`, ...aliases.map(a => `${a}_base64`) ];
  for (const bk of b64Keys) {
    const b64 = d[bk];
    if (b64) {
      const mime = d[`${key}_mime`] || d[`${aliases[0]}_mime`] || fallbackMime;
      const clean = String(b64).replace(/^data:image\/[a-z0-9+.\-]+;base64,/i,'');
      return `data:${mime};base64,${clean}`;
    }
  }

  // 4) Binary（优先按 keys/aliases，其次任意第一张 image/*）
  if (d.__binary) {
    // 先按标准 key 和别名试
    for (const k of keys) {
      const bin = d.__binary[k];
      if (bin?.data) return `data:${bin.mimeType || fallbackMime};base64,${bin.data}`;
    }
    // 兜底：拿到第一张 image/*
    for (const [k, bin] of Object.entries(d.__binary)) {
      if (bin?.data && /^image\//i.test(bin.mimeType || '')) {
        return `data:${bin.mimeType};base64,${bin.data}`;
      }
    }
  }

  return '';
}

/* 把当前 item 的 binary 打到 json.__binary 下，方便统一读取 */

function attachBinaryToJson(it) {
  const bin = {};
  if (it.binary) {
    for (const k of Object.keys(it.binary)) bin[k] = it.binary[k];
  }
  it.json.__binary = bin;
}

/* ---------------- 主逻辑 ---------------- */

for (const it of items) {
  attachBinaryToJson(it);
  const d = it.json;

  // 兼容：若没传 headline，则由 name + location 组装
  let rawHeadline = toStr(d.headline);
  if (!rawHeadline) {
    const nm = toStr(d.name);
    const lc = toStr(d.location);
    rawHeadline = nm && lc ? `${nm}｜${lc}` : (nm || lc || '');
  }

  const parts = rawHeadline.split(/｜|\|/);
  const name = toStr(parts[0]);
  const loc  = toStr(parts[1]);

  // 规范化字段
  const titleName = esc(limit(name || rawHeadline, 30));
  const titleLoc  = esc(limit(loc, 22));
  const subtitle  = esc(limit(d.subtitle || '', 36));
  const tags      = ensureList(d.tags,   8, 12);
  const offers    = ensureList(d.offers, 8, 22);
  const motto     = esc(limit(d.motto || '', 36));
  const initials  = esc((d.initials && limit(d.initials, 2)) || initialsFrom(name || rawHeadline));

  // 统一头像/二维码来源（支持 URL、dataURL、base64、binary）
  const avatarUrl = unifyImageSrc(d, 'avatar', ['头像','微信头像']);
  const qrUrl     = unifyImageSrc(d, 'qr', ['微信二维码','二维码','qrcode']);

  // 生成 slug（可给写文件用）
  const slug = safeSlug(titleName);

  /* 组件函数（生成 chips / 列表行） */

  const chips = (list) => (list || []).map(t =>
    `<span class="chip">${t}</span>`).join('');

  const lis = (list) => (list || []).map(t => `
    <li>