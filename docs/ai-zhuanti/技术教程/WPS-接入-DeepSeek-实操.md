# WPS 接入 DeepSeek 实操







DS 的新玩法不断冒出来，萝卜哥最近在想：能不能把它搬进日常办公？自己常跟表格打交道，如果它能分担重复活，空出的时间自然更充裕。于是动手实测，整理出两条可落地路线。

# 先拿到访问凭证

到 DS 官方网站完成注册。

[https://www.deepseek.com/](https://www.deepseek.com)

![](img/0a2325d4fbd472067d644c4cf4e5bc64.png)

接着生成访问密钥

![](img/8450903c7f0f3cf698818d7ab9afad3e.png)

![](img/156d4de96268188f2f7049a2d800cdbf.png)

这串密钥务必保存；一旦丢失，无法再次找回

![](img/e0b6f052011b974fcd06600423cf7185.png)

# 用 OfficeAI 扩展接入

WPS 默认没有 OfficeAI，需要手动补齐。

获取方式：

入口: [https://pan.baidu.com/s/10EiSTxcFf1tRDOykc9c7Qw?pwd=9xnx](https://pan.baidu.com/s/10EiSTxcFf1tRDOykc9c7Qw?pwd=9xnx) 访问码: 9xnx

![](img/c7d517f1015f408161e2b094bd6f34bd.png)

按提示完成安装

![](img/70b9fdab5aa8deb725e60baa5f9b5640.png)

![](img/661503838a024e44243197c5abcf744b.png)

额外组件下载可能较慢，请稍等；成功后顶部会多出 OfficeAI 入口

![](img/539ea74f96cf20a3e9386b237ba6d70d.png)


![](img/f57b097b67215d0cdff718ff7bcb69eb.png)

再次进入设置，启用内置模型选项。插件预置了豆包、文心等，这里填入 DS 的访问密钥

![](img/2027d2d3712984ab0f93e37aed4aea86.png)

官方接口偶尔波动，可切到 SiliconFlow

记得核对模型名称

![](img/0c0a1c44bc3f2bbdf215425d6d5dda0d.png)

PS：SiliconFlow 新注册可领 2000 万 token，从下方入口注册即可，我已拿到两千多万额度

[https://cloud.siliconflow.cn/](https://cloud.siliconflow.cn/i/D1TsLVHr)

![](img/b7b7d370eb46638c9c7dd127a69195e6.png)

界面会提示补充本地组件，确认安装

![](img/bdcf02fe3d7a45fff2cf464561f56d77.png)

完成后，即可与 DS 对话助手聊天

![](img/2a15fe11cd1191f8ed2674b4f8462fb9.png)

# 用 VBA 宏接入

## 获取并安装 VBA 扩展

获取方式：

入口: [https://pan.baidu.com/s/1xliJ6RLikAeLPzWdrm_I3A?pwd=7jsk](https://pan.baidu.com/s/1xliJ6RLikAeLPzWdrm_I3A?pwd=7jsk) 访问码: 7jsk

下载后双击完成安装

![](img/f69c2ad17ddc2540450a5f44bd5ce006.png)

## 调整 WPS 环境

新建 WPS 文件

![](img/b67624802a0487ce8d1a3e11b3181ecf.png)

让工具栏出现

依次打开“文件”“选项”“自定义功能区”，确认工具栏已勾选

![](img/7d3f4c0254daad452ba4cd65a3b7cdbb.png)

再调整宏权限：进入“文件”“选项”“安全中心”“宏权限”，选择“低”

![](img/fd25f12612dd457aafd8a334050f2735.png)

把下面两项一起勾上

![](img/652d150e990b0d33b76b2655f4c8651e.png)

点“开发者选项”

![](img/62b92843b69f9ac1cd43fa34fcff9ded.png)

打开 Basic 编辑窗口

![](img/12fefbd8bdf7064085241d58cc116d22.png)

右击 Normal

![](img/c5868ed9059ad85ee611c463c8d31476.png)

选择“插入”“模块”

![](img/fd5d7ff8d0ac9181be3158ca8f42bc79.png)

粘贴 DeepSeek R1 代码

```vb
Function CallDeepSeekAPI(api_key As String, inputText As String) As String

Dim API As String

Dim SendTxt As String

Dim Http As Object

Dim status_code As Integer

Dim response As String

API = "https://api.deepseek.com/chat/completions"

SendTxt = "{""model"": ""deepseek-reasoner"", ""messages"": \[{""role"":""system"", ""content"":""你是一名严谨的助理，请围绕用户输入给出细致答复。""}, {""role"":""user"", ""content"":""" & inputText & """}\], ""stream"": false}"

Set Http = CreateObject("MSXML2.XMLHTTP")

With Http

.Open "POST", API, False

.setRequestHeader "Content-Type", "application/json"

.setRequestHeader "Authorization", "Bearer " & api_key

.send SendTxt

status_code = .Status

response = .responseText

End With

' 可选调试：弹窗查看返回结果

' MsgBox "API Response: " & response, vbInformation, "Debug Info"

If status_code = 200 Then

CallDeepSeekAPI = response

Else

CallDeepSeekAPI = "Error: " & status_code & " - " & response

End If

Set Http = Nothing

End Function

Sub DeepSeekR1()

Dim api_key As String

Dim inputText As String

Dim response As String

Dim regex As Object

Dim reasoningRegex As Object

Dim contentRegex As Object

Dim matches As Object

Dim reasoningMatches As Object

Dim originalSelection As Object

Dim reasoningContent As String

Dim finalContent As String

api_key = "此处填写访问密钥"

If api_key = "" Then

MsgBox "请先填写访问密钥"

Exit Sub

ElseIf Selection.Type <> wdSelectionNormal Then

MsgBox "请先选中文字"

Exit Sub

End If

' 记录用户选中的范围

Set originalSelection = Selection.Range.Duplicate

inputText = Replace(Replace(Replace(Replace(Replace(Selection.text, "\\", "\\\\"), vbCrLf, ""), vbCr, ""), vbLf, ""), Chr(34), "\\""")

response = CallDeepSeekAPI(api_key, inputText)

If Left(response, 5) <> "Error" Then

' 建立两个匹配规则，用于拆分思考内容与正式答复

Set reasoningRegex = CreateObject("VBScript.RegExp")

With reasoningRegex

.Global = True

.MultiLine = True

.IgnoreCase = False

.Pattern = """reasoning_content"":""(.*?)"""

End With

Set contentRegex = CreateObject("VBScript.RegExp")

With contentRegex

.Global = True

.MultiLine = True

.IgnoreCase = False

.Pattern = """content"":""(.*?)"""

End With

' 取出思考内容

Set reasoningMatches = reasoningRegex.Execute(response)

If reasoningMatches.Count > 0 Then

reasoningContent = reasoningMatches(0).SubMatches(0)

reasoningContent = Replace(reasoningContent, "\\n\\n", vbNewLine)

reasoningContent = Replace(reasoningContent, "\\n", vbNewLine)

reasoningContent = Replace(Replace(reasoningContent, """", Chr(34)), """", Chr(34))

End If

' 取出正式答复

Set matches = contentRegex.Execute(response)

If matches.Count > 0 Then

finalContent = matches(0).SubMatches(0)

finalContent = Replace(finalContent, "\\n\\n", vbNewLine)

finalContent = Replace(finalContent, "\\n", vbNewLine)

finalContent = Replace(Replace(finalContent, """", Chr(34)), """", Chr(34))

' 收起原选区

Selection.Collapse Direction:=wdCollapseEnd

' 若有思考内容则写入

If Len(reasoningContent) > 0 Then

Selection.TypeParagraph

Selection.TypeText "思考摘要："

Selection.TypeParagraph

Selection.TypeText reasoningContent

Selection.TypeParagraph

Selection.TypeText "正式答复："

Selection.TypeParagraph

End If

' 写入正式答复

Selection.TypeText finalContent

' 光标回到原选区末尾

originalSelection.Select

Else

MsgBox "返回内容解析失败", vbExclamation

End If

Else

MsgBox response, vbCritical

End If

End Sub
```

记得把密钥替换成自己的

![](img/f19b758ff41ac2b4f9755d94a41d2f83.png)

关闭编辑窗口，回到 WPS

在工具栏里建一个智能助手

![](img/a15b389b5b9ca312bbad3dec30d8a1b5.png)

选中工具后，点下方“新建组”，名称自定

![](img/60a30d09bb59d55e04020c44e9067278.png)

接着绑定宏：左侧选“宏”，找到 DeepSeek R1，加入自定义助手

![](img/3d9dda31ece7ec56773a2246d55b1bae.png)

![](img/f1c7bb8d61cc8ca6a1f19708ba2d4e4a.png)

![](img/a693ee01539852f359ac5a1742e01e85.png)

![](img/3415f5deaaf7887b666dc860b6198f3a.png)

确认后，工具栏会显示该宏

![](img/239e1766849372718aae20167c03cc41.png)

## 试用效果

输入若干文字，点智能助手，即可调用 DS

![](img/d74c8a9b569911fac618d366ab0c76eb.png)

省事不少，能用来查错、扩写、翻译等，文字产出效率明显提升

## 保存为模板

若想每次打开 WPS 都能直接调用智能助手，需要把含宏文件保存成模板，并放进 WPS 启动文件夹

先完成保存：在保存时选择“启用宏的模板”格式

![](img/59f243f12b6db3a241e74a4a53ce1471.png)

文件放到这个路径：C:\Users\用户名\AppData\Roaming\kingsoft\wps\startup

![](img/bca1e0cca617fef791f1f34a47b63afa.png)

之后新建 WPS 文件，宏会一并带上

两种方式各有取舍：OfficeAI 路线安装项较多，配置更直观；VBA 路线额外负担小，但设置稍繁琐，还涉及脚本。按自己的习惯选即可。