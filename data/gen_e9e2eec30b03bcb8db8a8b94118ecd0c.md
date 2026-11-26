[PRE0]

---

questions-L1-clarify.md（第一层：澄清问题集）

Markdown

[PRE1]

---

questions-L2-challenge.md（第二层：质疑问题集）

Markdown

[PRE2]

---

questions-L3-deepen.md（第三层：深化问题集）

Markdown

[PRE3]

---

### 技能 3：/clash — 认知碰撞探测

Markdown

[PRE4]

⚡ 捕捉认知冲突

你今日表述：

&quot;{新观点的核心主张}&quot;

然而你在 {日期} 曾写道：

&quot;{过往内容的核心主张}&quot;

来源文件：[[thoughts/xxx.md]]

这两条观点互相冲突。请选择处理方式：

(a) 新观点正确，旧观点应当修订

(b) 旧观点正确，新观点存在问题

(c) 二者皆有道理，只是暂时未理清缘由

[PRE5]

🤔 识别认知张力

你今日提及：

&quot;{新观点}&quot;

你在 {日期} 曾提到：

&quot;{过往内容}&quot;

关联档案：[[thoughts/xxx.md]]

这两条思路之间存在张力。

两者可能同时成立，只是适用情境不同。

你能否阐明各自的边界条件？

[PRE6]

✓ 暂未检测到与既有判断的明显抵触。

[PRE7]yaml

conflicts:

  - file: [[thoughts/xxx.md]]

    resolution: &quot;{用户的处理方式}&quot;

    date: {today}

[PRE8]

📈 这似乎是观点的演进

你在 {旧日期} 表示：&quot;{旧观点}&quot;

今日你表述：&quot;{新观点}&quot;

新观点是否为旧观点的深化？

若是，建议在旧文件中追加：

evolved_to: [[inbox/new-file.md]]

[PRE9]

---

### 技能 4：/crystallize —— 观点凝练

Markdown

[PRE10]

这个概念仍处于萌芽阶段，建议在进行至少一次 /think 追问之后再结晶。

是否现在就开始追问？

[PRE11]

时机尚未成熟，暂不宜结晶。

一个真正清晰的判断，应该能够用单一句子表达清楚。

请继续使用 /think 进行深化。

[PRE12]

该想法尚未接受真正的检验。

请通过 /think 进入 L2 挑战层，由我来提出反驳。

[PRE13]

所有有价值的判断都应有明确边界。

若无法说清边界，该判断要么是公理，要么是偏见。

你的属于哪一类？

[PRE14]

J-{三位数序号}-{一句话标题}.md

[PRE15]markdown

---

id: J-{序号}

statement: &quot;{用户的一句话判断}&quot;

confidence: 待评估

status: 成熟

created: {date}

source_thought: [[thoughts/xxx.md]]

tags: [{从源想法继承tags}]

---

## 核心观点

{用户的一句话，字数不超过30字}

---

## 支持依据

{用户提供的证据，逐条罗列}

- **依据1**：{描述}

- **依据2**：{描述}

- **依据3**（如适用）：{描述}

---

## 已处理的最强质疑

**质疑**：{用户提出的最强质疑}

**回应**：{用户的回应}

---

## 适用边界

**成立条件**：{什么情况下该判断成立}

**不成立条件**：{什么情况下该判断不成立}

---

## 关联判断

{如有相关判断档案，此处列出链接}

---

## 演进记录

- **{date}**：初次结晶

[PRE16]yaml

crystallized: [[judgments/J-{序号}-{标题}.md]]

status: 结晶

crystallized_date: {date}

[PRE17]

✓ 判断已结晶：[[judgments/J-{序号}-{标题}.md]]

这是你的第 {n} 个判断档案。

[PRE18]

- **{date}**：修改了 {哪部分}，理由：{用户说明}

[PRE19]

你确定要删除该判断吗？

建议：与其直接删除，不如在档案中记录「为何我现在认为该判断错误」。

这本身就是宝贵的认知演进记录。

[PRE20]

---