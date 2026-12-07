# n8n实战：打造专属名片





你好，我是小石学长。这次我在行动家加强营与AI智能体行动营中担任教练。接触下来，我越来越觉得 n8n 的能力边界比很多人预想得更宽：只要一个需求足够清晰，就可以尝试判断它能不能被自动化流程承接，进而为日常工作和生活减负。

这次想分享一个很实用的玩法：借助 AI 智能体，自动生成属于你的个人名片，而且成品还支持更换主题。

由于截图和代码量都不小，直接放到星球里阅读体验一般，完整内容我整理到了飞书文档：  
https://arhw4sutfj.feishu.cn/docx/NqlfdmQjNoYW35xCvN5cYMH2ntf?from=from_copylink

先看效果。只要把信息交给工作流，AI 智能体就能帮你做出一张有辨识度的个人名片。

![](img/44d16ec4a1998bb8754fbf3212502eee.png)

完成版还支持主题切换，内置了 10 套精选模板。

![](img/eefb1b1484b9fe7e4cd295975ec15e90.png)

使用的时候，只需要在流程表单里填写自己的资料；下面这张图展示的是最终搭建完成后的整体流程。

![](img/360542f55722b331d719a73f6a8c3c80.png)

实现过程中，界面经历了多轮调整，代码部分主要由 ChatGPT5-thinking 模型参与编写和打磨。

![](img/1ad4a6b315c3c39c614bdb659c304b45.png)

---

## 飞书文档摘录

### 四、n8n工作流初体验：定制个人名片

先来看成品效果：通过一个自动化流程，让 AI 智能体帮你生成专属名片。

升级后的版本还能切换主题，一共提供 10 套精选模板。

实际操作时，只要把个人信息填进表单即可。下图展示的是最终搭建完成后的工作流全貌。

不过，想真正把这类想法落地，最好先对 n8n 的常用节点有一定了解。否则，需求很容易停留在概念阶段，难以推进。接下来我会带大家从零开始搭建，先建立直观感受。即使一开始听不太懂也没关系，重点是借助 n8n 智能体做出一个能实际运行的成果。

### 1. 表单节点：先收集基础资料

在 n8n 的工作流页面右侧新建一个 form 表单，然后选择触发器下的对应节点。

这个节点主要负责在流程启动时收集基础信息，相关参数可以作为参考。


如果希望图片真正进入 binary，就必须把这两个字段的 Field Type 指定为 File。否则，图片不会进入 binary。

表单提交后，可以查看节点右侧的 Binary 页签。正常情况下，这里应该能看到两张图片。如果没看到，通常说明字段类型没有设置成文件，或者浏览器没有真正完成上传。

文件命名也建议尽量规范统一。

上传时，可以分别按照以下方式处理：


【🛰️头像保存方式】

### 2. Code 节点：清洗与规范化

在 n8n 工作流页面中搜索 code 节点，然后进入对应节点。

它的作用，是把表单里的原始输入整理成后续流程可以直接使用的标准结构。重点包括：

- 统一中英文键名：把“名称、坐标、标签、我能提供、格言、🛰️号”等字段，转换成 name、location、tags、offers、motto、wechat 等标准字段。
- 生成 slug：用于后续输出文件的命名后缀。

这一步非常关键。因为后面的节点都依赖这里整理出的统一字段。尤其是二进制图片，如果一开始没有归一化，后面很容易出现“图明明在，却取不到”的问题。

代码部分暂时看不懂也没关系。它结合了 AI 编程的思路，后续可以慢慢深入学习。

检查点：

节点输出的 JSON 中，应该包含 name、location、tags、offers、motto、wechat、phone、email、site。

节点输出的 Binary 中，应该包含 avatar 与 qr。如果看不到，通常说明表单字段没有配置成文件，或者字段名没有匹配上。

### 3. Code 节点：为模型准备纯文本输入

这里再次使用 code 节点，目的是给 LLM 或 AI Agent 准备一份干净的文本输入，去掉 binary 和 base64，避免这些内容被误判为图片消息，从而导致报错。

它会兼容中文和英文键名，并对列表长度做限制：标签最多保留 5 个，能力最多保留 6 个。

最终只输出文本字段：name、location、tags、offers、motto。

检查点：

这个节点的输出不应该出现 Binary 页签。

JSON 中应能看到 5 个字段，并且数组长度符合限制。

### 4. AI Agent 节点：生成名片文案

这一节点由 3 个部分组成：Agent 提示词、ChatModel 模型、Parser 结构化输出。

其中，AI Agent 提示词的作用，是把第 3 步整理好的字段交给模型处理。

提示词要求模型只输出严格 JSON，不要 Markdown 代码块，不要注释，也不要多余文字。

输入字段包括：

- 名称：{{ $json.name || '' }}
- 坐标：{{ $json.location || '' }}
- 标签列表，最多 5 个：{{ ($json.tags || []).slice(0,5).join(',') }}
- 我能提供，最多 6 个：{{ ($json.offers || []).slice(0,6).join(',') }}
- 格言，可为空：{{ $json.motto || '' }}

输出 JSON 中必须包含以下字段：

headline：由姓名与坐标组合而成，例如“小石学长｜深圳宝安”。

subtitle：一句话定位，不超过 18 个字。

# 乱数据变网页名片

抓回来的资料常常缺项、格式不一，还夹着图片附件。这条 n8n 流程分三步：先规整输入，再让模型补写展示文案，最后用两段脚本生成可分享的页面。

## 只给模型纯文字


需要约定的字段如下：

- 主标题：姓名与地区组合
- 辅助说明：18字以内
- 关键词：最多5个，每个不超过10字
- 服务项：最多6条，每条不超过20字，动词开头
- 签名：30字以内，可为空

提示模板只保留五个变量：姓名、地区、关键词、服务项、签名。取值时加空值保护，并按上限截取。

结尾要写死：只输出严格 JSON，不要加代码围栏。解析出错多半是这里没说清，或模型多写了内容。

## 2）生成节点

职责：接住指令，产出主标题、辅助说明，以及重写后的关键词、服务项和签名。

分支不用改，确保输入是文字即可。

模型可选 DeepSeek，也可换其他线上或本地模型。线上接口需要在对应平台申请并付费。

密钥入口：https://platform.deepseek.com/api_keys

充值在同一页面完成。10元能用很久；我用了两个月还剩大半。

复制密钥，在 DeepSeek 节点新建凭证并保存。

节点里有 chat 和 reasoner 两个选项，对应普通版与推理版。当前任务简单，普通版更快。

## 3）格式转换

前提：智能体节点需打开“指定输出格式”。

职责：把模型生成的自然语句整理成规范 JSON。

```json
{
  "title": "姓名｜地区",
  "lead": "18字内定位",
  "labels": ["短标签"],
  "skills": ["能力项"],
  "slogan": "30字内签名"
}
```

若报错，多数是输入不是纯 JSON，或模型输出了多余说明。先回智能体节点检查指令。

## 5. 合并脚本

职责：把模型结果与预处理结果按行对齐，做截断与转义，补全联系信息，并把附件带回，供页面脚本使用。

关键点：

- 读取模型返回，与预处理结果同序拼接
- 统一输出：主标题、辅助说明、关键词、服务项、签名、文件名、首字标记、🛰️、电话、邮箱、网址、附件

常见坑：

- 附件没带回，页面会缺图
- 主标题为空时，用姓名｜地区兜底

```javascript
const rows=$input.all()
const clean=$items('预处理结果',0)||[]
const safe=s=>String(s??'').replace(/&/g,'&amp;').replace(/</g,'&lt;').replace(/>/g,'&gt;').replace(/"/g,'&quot;')
const trim=(s,n)=>{s=String(s||'');return s.length>n?s.slice(0,n)+'…':s}

rows.forEach((row,i)=>{
  const ai=row.json.output??row.json??{}
  const old=clean[i]?.json??{}

  const title=safe(trim(ai.title||`${old.name||''}｜${old.location||''}`,32))
  const lead=safe(trim(ai.lead||(old.labels?.[0]||'自我介绍'),36))
  const labels=(ai.labels?.length?ai.labels:old.labels||[]).slice(0,8).map(x=>safe(trim(x,12)))
  const skills=(ai.skills?.length?ai.skills:old.skills||[]).slice(0,8).map(x=>safe(trim(x,22)))
  const slogan=safe(trim(ai.slogan??old.slogan??'',36))

  const head=title.split(/[|｜]/)[0].trim()||'student'
  const key=(old.slug||(head.replace(/\s+/g,'')+'_'+Date.now()))
  const mark=safe(head.slice(0,2))

  const wx=safe(old.wx||'')
  const tel=safe(old.tel||'')
  const mail=safe(old.mail||'')
  const web=safe(old.web||'')

  const faceB64=old.faceB64||''
  const codeB64=old.codeB64||''

  row.binary=clean[i]?.binary||{}
  row.json={title,lead,labels,skills,slogan,key,mark,wx,tel,mail,web,faceB64,codeB64}
})

return rows
```

## 6. 页面脚本


```javascript
const rows=$input.all()
const split=/[，,、;；\n\r\t]+/
const safe=s=>String(s??'').replace(/&/g,'&amp;').replace(/</g,'&lt;').replace(/>/g,'&gt;').replace(/"/g,'&quot;')
const text=v=>String(v??'').trim()
const short=(s,n)=>{s=text(s);return s.length>n?s.slice(0,n)+'…':s}
const list=(v,max,len)=>{let a=Array.isArray(v)?v:text(v).split(split);return a.map(x=>safe(short(x,len))).filter(Boolean).slice(0,max)}
const mark=name=>{name=text(name);if(!name)return '名片';const zh=name.match(/[\u4e00-\u9fff]/g);if(zh?.length)return (zh[0]+(zh[1]||'')).slice(0,2);const p=name.split(/\s+/).filter(Boolean);if(p.length>1)return (p[0][0]+p[1][0]).toUpperCase();return name.slice(0,2).toUpperCase()}
const b64=(m,d)=>'data:'+(m||'image/png')+';base64,'+d
const img=(d,key,alias=[])=>{const ks=[key,...alias];for(const k of ks){const v=d[k];if(typeof v==='string'&&/^https?:/i.test(v))return v;if(typeof v==='string'&&/^data:image\//i.test(v))return v}for(const k of ks){const o=d[k];if(o?.data)return b64(o.mimeType,o.data)}for(const k of ks){const b=d[k+'_base64'];if(b)return b64(d[k+'_mime'],String(b).replace(/^data:image\/[a-z0-9+.\-]+;base64,/i,''))}const bin=d.__binary||{};for(const k of ks){if(bin[k]?.data)return b64(bin[k].mimeType,bin[k].data)}return ''}
const fileKey=name=>text(name).replace(/\s+/g,'').replace(/[\\/:*?"<>|#%&{}$!@`^\[\]]+/g,'')+'_'+new Date().toISOString().replace(/[-:TZ.]/g,'').slice(0,14)

for(const row of rows){
  const d=row.json
  d.__binary=row.binary||{}

  let raw=text(d.title)
  if(!raw){const nm=text(d.name);const lc=text(d.location);raw=nm&&lc?`${nm}｜${lc}`:nm||lc||''}

  const [name,loc]=raw.split(/[|｜]/)
  const titleName=safe(short(name||raw,30))
  const titleLoc=safe(short(loc,22))
  const lead=safe(short(d.lead,36))
  const labels=list(d.labels,8,12)
  const skills=list(d.skills,8,22)
  const slogan=safe(short(d.slogan,36))
  const markText=safe(d.mark?short(d.mark,2):mark(name||raw))

  const face=img(d,'face',['avatar','pic'])
  const code=img(d,'code',['qr','qrcode'])
  const key=fileKey(titleName)

  const chips=a=>(a||[]).map(t=>`<span class="chip">${t}</span>`).join('')
  const lis=a=>(a||[]).map(t=>`
    <li>
```

把个人信息做成一张会发光的数字名片，是这段素材的核心：它先生成带勾选图标的条目，再组装成完整网页，并配上一套偏深夜蓝、青绿与紫罗兰的视觉方案。

页面中央是一块约820像素宽的半透明卡片，窄屏下会自动收窄。背景由深蓝渐变、细网格、角落光晕和微颗粒组成；卡片有圆润边角、模糊玻璃质感、细白描边、投影，以及蓝绿紫渐隐外光。内部再叠两束柔和光束，让信息区更有层次。

顶部头像为58像素圆形，可换图片；旁边放姓名与地点，字号随视口变化，地点用蓝绿渐变文字，下面补一行浅色简介。关键词做成带光点的小胶囊；联系方式是小条块，配16像素图标，可点击。内容分区用浅蓝紫渐变标题和渐隐细线分隔；清单项由绿色对勾与动态文本构成。格言放在左侧带青绿竖线的浅色块中，文字略斜。


女生名片模板：信息清楚，气质在线

这套模板想解决的问题很直接：把零散资料自动整理成一张清爽的电子名片。画面先铺上网格、柔光和细颗粒，再落到卡片主体。头像可以上传图片，也可以由名字生成缩写；标题会把姓名与地点分开，副标题、标签、🛰️、电话、邮箱、网站则根据内容自动出现。页面中部可展示服务清单，也能放一句个人短句。最后配上🛰️码，页脚保留生成工具署名：西羊石AI智能体名片生成器。

布局也考虑到了遮挡问题。桌面端会把🛰️码放在右下区域，并提前给底部说明留出空隙；切到手机等窄屏时，🛰️码改为随内容排列，底部恢复常规间距，看起来更顺。

女生模板还内置了一组常用处理方法：先清理文本、处理特殊符号、限制长度，再把标签和清单整理成可展示格式；姓名可生成头像缩写和唯一文件名；头像与🛰️码兼容网址、内嵌图、base64、二进制等多种来源。相关工具沿用原有思路，方便直接替换。最终每条数据都会生成可预览的HTML、JSON和二进制内容，适合继续编辑、导出或接入流程。

柔粉个人名片模板

这是一套走温柔路线的个人展示页面模板，整体采用浅粉、淡紫与雾蓝交织的柔和背景，搭配白色圆角卡片，看起来轻盈又干净。页面中央是一块带细腻阴影和模糊光带的卡片，背景还加入了轻微颗粒感与小面积装饰光点，让画面更有层次。

卡片顶部用于放置头像，既可以使用图片，也可以用首字母作为临时占位。头像旁边展示姓名、所在城市以及一句简短介绍，文字中加入粉紫渐变效果，突出清爽感。再往下是一排胶囊式标签，用来呈现兴趣、身份或关键词，同时配有简洁的联系方式区域，方便展示电话、邮箱或社交账号等信息。


名片风格，一键切换

过去生成电子名片，常常只能套用一种固定外观，样式单一，用起来不够灵活。为了改变这种局限，这次新增了风格切换能力：同一份资料可以换成不同主题，展示效果不再千篇一律。


生成完成后，会输出完整网页文件；页尾会注明：本页由西羊石AI智能体的名片生成器自动产出。


切换到赛博网格后，画面转为深蓝黑，青绿与紫色成为重点。背景加入径向光，网格和光晕被打开；卡片使用毛玻璃、细边框、投影和内高光，外圈还有柔和渐变光。丝带隐藏，光束出现；标签像发光小胶囊，联系区域半透明，格言带蓝紫渐变，地点文字有轻微辉光。

极光主题同样走深色路线，但光线更像青色与紫色在上下两端晕开。卡片仍然保留模糊和阴影，隐藏丝带并显示光束；标签、联系块、格言都使用低透明渐变，整体更轻盈。

其余八个主题继续用变量维持各自气质：玫瑰偏粉紫柔和，专业偏冷静灰蓝，日落偏暖橙与浅蓝，森林偏自然绿，海洋偏青蓝，纸张偏米白暖调，石板偏灰蓝克制，复古偏黄绿与旧纸感。它们不改动整体结构，只调整文字、强调、标签、卡片和背景。

通用部分统一字体、盒模型和全屏居中布局，页面不出现滚动条；背景由网格与角落炫光组成，暗色主题会增强网格与光晕，亮色主题则保持干净通透。

# 会换肤的个人名片：细节拆解

一张好的个人名片页面，靠的不是花哨堆砌，而是每一层都有明确职责。下面这份实现，把光效、信息、装饰与主题切换拆得清清楚楚。

## 底层氛围：两团柔光

页面最深处铺了两片径向渐变：一团薄荷绿偏在右上角（92% 18% 处，尺寸约 620×380），一团紫色沉在下方中央（50% 90%，约 800×460）。两者透明度都不高，再统一做 26px 高斯模糊，整体浓淡由一个变量控制，切换时以 0.3 秒缓动过渡，不会出现生硬的跳变。

## 卡片的骨架与两层面纱

主体卡片宽度取「预设值」与「视口 92%」中的较小者，内边距 28×32，圆角走变量，底色是从上到下的双段渐变。描边只有 1px，颜色由主题强调色混 20% 透明得到；外阴影 0 20px 60px 用第二强调色混 14%，再叠一道内高光（白色 60%），于是卡片像被光托着，而不是平贴在背景上。相对定位加 overflow:hidden，为内部装饰裁好边界。

卡片里其实藏了两层装饰。第一层叫 ribbon，铺满整卡、不接收鼠标事件，14px 模糊，两团渐变分别用强调色与第二强调色各混 18%。第二层 beam 默认是隐藏的（display:none），只为赛博网格和极光两套主题准备，参数更浓——强调色提到 26%，模糊同样 14px，圆角继承父级。这种"按需点亮"的写法，让浅色主题保持干净，深色主题才有光束感。

## 顶部：头像与姓名

头部用 flex 横排，间距 16，下方留 12。头像直径 60px 圆形，内容居中，带 0 10px 22px 的强调色投影。文字头像的底色是 135° 双色渐变（各混 30% 与 24% 的白），字色深灰 #1f2937，字重 900、字号 18、字距 0.2，外圈 2px 强调色描边；换成图片头像时改为 cover 裁切、白底、2px 较淡描边。

姓名行 line-height 1.25，可换行、基线对齐、间距 10。名字用 clamp(24px, 3.8vw, 30px) 自适应，字重 900；中间的分隔符压到 50% 不透明度；地点部分 clamp(18px, 2.8vw, 22px)、字重 800，文字被裁成强调色到第二强调色的横向渐变，再补一层同色微光。副标题上移 6px，走弱化文字色，15px。

## 标签、联系方式与图标

标签行距 14/8，胶囊形（999px 圆角），左内边距特意留到 18px，为的是给伪元素的小圆点腾位置——那个 6px 圆点用径向渐变画出高光核，外带强调色光晕。标签底色是 chip 变量到白的斜向渐变，1px 描边，内高光加 0 6px 14px 的淡投影，看起来有轻微凸起。

联系方式同样 flex 换行，每项 8×12 内边距、12px 圆角、13.5px 字号，底色白到卡片底色的纵向渐变。赛博网格与极光两套主题下会整体反相：文字转 #e6f0ff，底色换成半透明深蓝（0.55→0.38），描边改为白色 10%。

图标统一 16×16 的行内盒子，颜色取强调色，描边端点与转角都做圆角处理；深色主题下分别改为 #9bd1ff 和 #a5f3fc。链接继承父级颜色且去掉下划线，保证配色不被浏览器默认样式破坏。

## 分区、列表与格言

每个区块上推 16px。小标题 16px、字距 0.3，文字同样是渐变裁切；下方用伪元素画一条 1px 渐隐细线，从强调色 45% 过渡到第二强调色 45%（60% 位置）再到全透明，圆角收头。

列表清掉原生符号，改用网格排列、间距 10；每项 flex 居中，15.5px，深色主题下文字提亮为 #e9eef7，行内 svg 不参与收缩。

格言块上距 18，内边距 14×16，左侧 4px 强调色竖条，底色是两种强调色各 10% 的横向渐变，文字用 80% 正文色加黑、斜体，12px 圆角，再加一道内高光。

## 二维码与页脚


## 换肤开关

切换器固定在右上角（上 14、右 14，层级 10），半透明白底配 8px 毛玻璃，1px 淡描边、胶囊形、6×8 内边距。五个 26px 圆形按钮分别是：赛博网格（薄荷绿—紫的锥形渐变）、玫瑰（粉—淡紫）、专业（黑到白的斜向渐变）、日落（橙—蓝）、森林（两种绿）。全部带指针光标并去掉默认描边。

整套方案的思路很一致：颜色全部走变量，浅色与深色各有一套覆盖规则，装饰层按需开启——换主题只改变量，结构一行不用动。

# 名片页的十套皮肤与手机适配


## 先把二维码调明白

源码收尾处留了三条“药方”，照着调基本不会错：

- `--qr-zoom`：决定裁切有多狠，数字越大，画面里只剩中间那块码区；
- `--qr-focus`：控制焦点位置，配合 zoom 一起用。

如果实际渲染出来码放得太大，别急着改布局，把 `--qr-zoom:1.36` 这个值往下压一点就行。效果可以参考文末那张 image.png。

## 窄屏（≤640px）下的一整套退让

小屏幕上最先被牺牲的应该是留白，而不是内容。媒体查询里做了这些调整：

```css
@media (max-width:640px){
  :root{ --card-w:94vw; --qr-size:136px; --qr-zoom:1.30; --qr-focus:76%; }
  body{
    overflow:auto; align-items:flex-start;
    padding: max(12px, env(safe-area-inset-top)) 0 92px; /* 底部 92px 留给悬浮切换器 */
  }
  .card{ margin:8px auto 0; padding:20px 16px; border-radius:20px; }
  .header{ gap:12px; margin-bottom:10px; }
  .avatar,.avatar-img{ width:52px; height:52px; }
  .title .name{ font-size:clamp(20px,5.6vw,26px); }
  .title .loc{ font-size:clamp(14px,4.6vw,18px); }
  .row{ gap:8px; margin:12px 0 6px; }
  .chip{ padding:6px 10px 6px 16px; font-size:12px; }
  .contacts{ gap:8px; }
  .contact{ padding:8px 10px; font-size:13px; }
  .ico,.ico svg{ width:16px; height:16px; }
  .qr{ position:static; margin-top:14px; justify-content:flex-start; }
  .footer{ padding-right:0; text-align:center; margin-top:14px; }
  .switcher{
    position:fixed; top:auto; right:12px; bottom:12px; z-index:20;
    padding:4px 6px; gap:6px; border-radius:999px;
    background:rgba(14,26,49,.65); backdrop-filter:blur(8px);
    border:1px solid rgba(255,255,255,.12);
    box-shadow:0 8px 18px rgba(0,0,0,.18);
  }
  .switcher .btn{ width:22px; height:22px; }
  .switcher .seg{ display:none; } /* 文字省下来，空间留给按钮 */
}
```


## 十个按钮，十种气质

切换器是一排 `data-t` 按钮，中文名字通过 `title` 和 `aria-label` 双写，读屏也能念对：

| data-t | 名称 | 配色要点 |
| --- | --- | --- |
| cyber-grid | 赛博风 | 默认主题 |
| rose | 粉紫 | — |
| pro | 商务 | — |
| sunset | 橙蓝 | — |
| forest | 森林 | — |
| ocean | 海洋 | 135° 线性渐变，#0ea5e9 → #14b8a6 |
| aurora | 极光 | 0° 锥形渐变，#22d3ee → #8b5cf6 → #22d3ee |
| paper | 纸感 | 135° 线性渐变，#fff7e6 → #fffdfa |
| slate | 冷灰 | 135° 线性渐变，#64748b → #6366f1 |
| retro | 复古 | 135° 线性渐变，#d97706 → #3f6212 |

```css
.btn[data-t="ocean"]  { background:linear-gradient(135deg,#0ea5e9,#14b8a6); }
.btn[data-t="aurora"] { background:conic-gradient(from 0deg,#22d3ee,#8b5cf6,#22d3ee); }
.btn[data-t="paper"]  { background:linear-gradient(135deg,#fff7e6,#fffdfa); }
.btn[data-t="slate"]  { background:linear-gradient(135deg,#64748b,#6366f1); }
.btn[data-t="retro"]  { background:linear-gradient(135deg,#d97706,#3f6212); }

.switcher .seg{
  font-size:12px; color:#374151; padding:4px 8px;
  border-radius:8px; background:#fff; border:1px solid #e5e7eb;
}
```

## 页面骨架

背景铺了网格与角落光晕两层装饰；卡片顶部有缎带和光束；头部优先渲染 `avatarUrl` 图片，没有就退回首字母方块；主标题取 `titleName`，缺失时用转义后的 `rawHeadline`，地点用竖线分隔跟在后面，再往下是副标题。


## 主题状态怎么记

脚本做了一件很朴素但很关键的事：把选择记住。

```js
const CN = {'cyber-grid':'赛博风','rose':'粉紫','pro':'商务','sunset':'橙蓝',
            'forest':'森林','ocean':'海洋','aurora':'极光','paper':'纸感',
            'slate':'冷灰','retro':'复古'};
const preset = 数据里的theme || localStorage.getItem('card_theme') || 'cyber-grid';
function applyTheme(t){
  const chosen = Object.keys(CN).includes(t) ? t : 'cyber-grid'; // 白名单校验，非法值回落
  root.setAttribute('data-theme', chosen);
  localStorage.setItem('card_theme', chosen);
  nameEl.textContent = CN[chosen];
  document.title = 标题 + ' | ' + CN[chosen];
}
```

优先级是：名片数据里指定的主题 > 本地缓存 > 默认赛博风；每次切换都会写回 `data-theme`、更新右下角的文字标签，并把主题名拼进浏览器标签页标题。

## 收尾


# n8n 名片生成：从表单到落盘的实操笔记


检查点（承接上一步）：

- 该节点的 JSON 输出里，slug 与 html 两个字段都得在；
- Binary 里需要有 data，也就是 HTML 文件的内容本体；

7. 保存HTML文件节点（Write Binary File）

作用：把上一步产出的 binary.data 真正写进硬盘。

image.png

image.png

关键设置：

- File name 填 /data/files/1/{{$json.slug}}.html，也可以换成你自定义的路径；
- 提醒一句：/data/files 是之前 docker 部署时容器内的目录，它映射到我们本机的文件夹；
- Binary Property 保持默认 data，对应第 6 步写入的那个键。

检查点：

- 节点跑完后，日志里能看到写入成功的提示；
- 登录服务器进到对应目录，能直接找到 .html 文件。

8. 整条链路的串联顺序（从左往右）

表单 → 数据清洗与规范化 → 整理成纯文本喂给 AI → AI Agent（负责理解、决策、解析） → 解析 AI 输出（加约束、做转义） → 渲染 HTML → 落盘

image.png

9. 常见坑位排查清单

① AI 接口报 422 / 反序列化失败
1）先看“准备AI输入”节点吐出来的是不是纯文本，别夹带别的格式；
2）Agent 的提示词要写死“只输出严格 JSON”；
3）Parser 里的 JSON Schema 必须和提示词保持一致。

1）检查第 2 个节点的输出里，binary.avatar 与 binary.qr 是否真的存在；
2）第 5 个节点有没有把 binary 一起带回来；
3）第 6 个节点的 unifyImageSrc 是否拿到了 data url，不确定就 console.log 打出来看。

回到第 6 步的 CSS，微调这三个变量：
--qr-size 先试 168~184px；
--qr-zoom 在 1.35~1.5 之间调；
--qr-focus 落在 76%~82%。

到这儿，我们算是手把手跑通了一遍。n8n 的开放程度确实高，这张电子名片的想法最初只是我临时起意，随后和 AI 聊了几轮，就在 n8n 里一步步落地了。等大家把课程系统学完，大概率能独立搭出自己的智能体——给自己提效，或者帮别人解决真实痛点。

我跟 AI 对话的完整记录放在这里，感兴趣的可以翻翻：https://chatgpt.com/share/68a4659f-7cac-800f-a8a0-8da67678512d

中间几轮迭代的效果对比。

image.png

还有一点值得说：即便强如 ChatGPT5 thinking，也没办法照着我们这套需求直接产出可运行的工作流，中间还得靠人反复调优。这恰恰说明它是有门槛的，也构成了我们的一道壁垒。

后续小石学长会系统拆解 n8n 里的关键节点，帮大家把地基打牢，以后碰到同类问题能更快找到解法。