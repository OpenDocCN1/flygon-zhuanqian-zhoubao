# RPA批量生产生僻字图，小红书商单变现全流程（附工具包）

大家好，我是大胡子，长期专注于RPA实战与落地，目前已打磨70余款商业化机器人（累计超100个RPA项目）。

这次要拆解的是近期在小红书很火的【生僻字】图片项目。同样的玩法，也完全适用于视频号和抖音。核心思路是用RPA实现批量量产，搭建账号矩阵。下面我把完整步骤拆解给大家：启动RPA机器人后，它会逐行读取Excel，把生僻字自动转成图片并保存到本地文件夹。

本次开发使用的是：**影刀 + cursor**

![](img/7cd8b266de22c30c2eb6a8d793428d82.png)

# 一、生僻字图片怎么制作？

我采用的思路很简单，核心就两点：**带拼音字体 + PPT批量导出图片**。

## 1.1 安装带拼音字体

所谓带拼音字体，就是粘贴汉字后能自动显示拼音，如下图所示：

![](img/87ce48def924a7bd49dda29317e2dd78.png)

我使用的是名为【萌神拼音】的免费商用字体库，[点击下载字体库](https://pan.quark.cn/s/a904d5394369)，安装过程也不复杂。以Windows系统为例，按Ctrl+R打开运行窗口，输入control进入外观与个性化设置，把字体文件拖入字体库区域即可完成安装。

![](img/052589979f1480faace8375055880c94.png)

安装完成后，在PPT里选择对应字体名称就能验证效果。

![](img/87d64b7da7740a149276a787acbf2de2.png)

## 1.2 制作生僻字PPT模板

我参考了小红书上多个博主的封面风格，自行设计了一套模板。

![](img/37288485adffd9439e063401cf401df9.png)

需要注意：模板里的“词语”和“词语解释”这两个区域，文本内容必须预先设置为【词语】和【解释】，这样RPA脚本才能自动识别并替换。模板其他部分你可以随意修改。

考虑到有些朋友时间有限也不想自己做，我把PPT模板直接分享出来：

![](img/079c9db5c88e7b25a625b6ac17987c4d.png)

[模板3-生僻字.pptx](https://internal-api-drive-stream.feishu.cn/space/api/box/stream/download/all/V0NMbO2U5oRADbxeZqUceZfjnQg)

# 二、用AI批量生成生僻字及解释

生僻字素材从哪里来？

最直接的方式就是让AI生产。我最初尝试用Kimi，但发现生成一段之后容易出错，比如会出现重复的生僻字。

后来我切换到了豆包（[点击下载豆包AI电脑版](https://www.doubao.com/pc/desktop-fission/invited?activityId=10002&invitedCode=8OYL63Y)，或直接访问[豆包网页版](https://www.doubao.com/chat/）），使用的提示词如下：

```
帮我列举出200个中国生僻字，出错率比较高的。用表格的形式展示：第一列是生僻字2-4个字（无需写拼音），第二列是该生僻字的解释30-100个字。
```

生成结果如下：

![](img/d618f6c518cd28e45fcd4dad4eba7f9f.png)

把内容复制到Excel表格后，就得到了几百条数据。每个词语对应一条作品，这样就能产出几百条内容了。

![](img/45c06fd976124fb6ffc62e51cf27335a.png)

# 三、用影刀实现生僻字图片批量自动化生产

这一步是整个批量化流程的关键。我们使用影刀工具，让它自动读取Excel，替换PPT中的生僻字，并导出图片。

![](img/964b0b7c9ca74d5f83728b6cfd77883f.png)

关键代码是通过AI生成的，这里一并分享给大家（如果看不懂可以跳过，我也是用Cursor写出来的）：

```
import win32com.client
import os
import datetime

#功能：打开ppt，替换文本，并导出图片
class PowerPointEditor:
    def __init__(self, ppt_path):
        &quot;&quot;&quot;
        初始化 PowerPoint 编辑器。
        
        参数:
            ppt_path (str): PowerPoint 文件路径。
        &quot;&quot;&quot;
        if not os.path.exists(ppt_path):
            raise FileNotFoundError(f&quot;File &#x27;{ppt_path}&#x27; does not exist.&quot;)
        
        self.ppt_path = ppt_path
        self.ppt_app = win32com.client.Dispatch(&quot;PowerPoint.Application&quot;)
        self.ppt_app.Visible = True  # 可见，方便调试
        self.presentation = self.ppt_app.Presentations.Open(ppt_path)

    def replace_text_in_slide(self, slide_index, old_text, new_text):
        &quot;&quot;&quot;
        替换指定幻灯片中的所有文本框中的文本。
        
        参数:
            slide_index (int): 要替换的幻灯片序号（从 1 开始）。
            old_text (str): 要查找的旧文本。
            new_text (str): 要替换的新文本。
        &quot;&quot;&quot;
        if slide_index &lt; 1 or slide_index &gt; len(self.presentation.Slides):
            raise ValueError(f&quot;Slide index {slide_index} is out of range (1-{len(self.presentation.Slides)}).&quot;)
        
        slide = self.presentation.Slides(slide_index)

        for shape in slide.Shapes:
            if shape.HasTextFrame and shape.TextFrame.HasText:
                text_range = shape.TextFrame.TextRange
                if old_text in text_range.Text:
                    text_range.Replace(old_text, new_text)
    def export_slide_as_image(self, slide_index, export_folder, image_format=&quot;PNG&quot;):
        &quot;&quot;&quot;
        将指定幻灯片导出为图片，并返回图片的完整路径。
        
        参数:
            slide_index (int): 要导出的幻灯片序号（从 1 开始）。
            export_folder (str): 图片保存文件夹路径。
            image_format (str): 图片格式，支持 &quot;PNG&quot;, &quot;JPG&quot;, &quot;GIF&quot; 等（默认 PNG）。
        
        返回:
            str: 导出的图片完整路径。
        &quot;&quot;&quot;
        if slide_index &lt; 1 or slide_index &gt; len(self.presentation.Slides):
            raise ValueError(f&quot;Slide index {slide_index} is out of range (1-{len(self.presentation.Slides)}).&quot;)
        
        # 检查文件夹是否存在，不存在则创建
        if not os.path.exists(export_folder):
            os.makedirs(export_folder)

        # 自动生成文件名
        filename = self.gettimestamp()
        file_name = f&quot;{filename}.{image_format.lower()}&quot;
        export_path = os.path.join(export_folder, file_name)

        # 导出幻灯片为图片
        slide = self.presentation.Slides(slide_index)
        slide.Export(export_path, image_format)
        print(f&quot;Slide {slide_index} exported as {image_format} to &#x27;{export_path}&#x27;.&quot;)
        return export_path
    def save(self, save_path=None):
        &quot;&quot;&quot;
        保存 PowerPoint 文件。
        
        参数:
            save_path (str): 保存路径（默认覆盖原文件）。
        &quot;&quot;&quot;
        if save_path is None:
            save_path = self.ppt_path
        
        self.presentation.SaveAs(save_path)
        print(f&quot;Presentation saved as &#x27;{save_path}&#x27;.&quot;)
    def gettimestamp(self):
        # 获取当前时间
        now = datetime.datetime.now()
        # 格式化为 yyyymmddhhMMss
        formatted_time = now.strftime(&#x27;%Y%m%d%H%M%S&#x27;)
        # 获取毫秒部分
        milliseconds = now.microsecond // 1000  # 微秒除以1000得到毫秒
        # 将毫秒部分转换为字符串，并确保是三位数
        milliseconds_str = f&#x27;{milliseconds:03d}&#x27;
        # 拼接时间戳字符串
        timestamp_str = formatted_time + milliseconds_str
        print(timestamp_str)
        return timestamp_str
    def close(self):
        &quot;&quot;&quot;
        关闭 PowerPoint 演示文稿和应用程序。
        &quot;&quot;&quot;
        if self.presentation:
            self.presentation.Close()
            del self.presentation
        if self.ppt_app:
            self.ppt_app.Quit()
            del self.ppt_app


#ppt_path = r&quot;E:\workspace\rpa\影刀\生僻字\temp.pptx&quot;
#output_path = r&quot;E:\workspace\rpa\影刀\生僻字\output_png&quot;
ppt_path = dialog_result.ppt_path
output_path = ppt_path[:ppt_path.rfind(&#x27;\\&#x27;)] + &quot;\\output&quot;
# original_path = dialog_result.ppt_path
# ppt_dir = original_path[:original_path.rfind(&#x27;\\&#x27;)]

title = loop_excel[0]
content = loop_excel[1]
# 初始化编辑器
editor = PowerPointEditor(ppt_path)
try:
    # 多次替换文本
    editor.replace_text_in_slide(1, &quot;词语&quot;, title)
    editor.replace_text_in_slide(1, &quot;解释&quot;, content)
    editor.export_slide_as_image(1,output_path)
    # 保存结果
    #editor.save(save_path)  //注释掉，暂无需保存
    
except Exception as e:
    print(f&quot;Error: {e}&quot;)
finally:
    # 确保关闭 PowerPoint
   if &#x27;editor&#x27; in locals():
        editor.close()

```

这段代码在编写过程中踩过不少坑，好在有Cursor辅助，效率非常高，无论是流程搭建还是Bug修复都非常快。

最终成品效果如下：

![](img/1459eaf1686b2acdb30bad22c33a2746.png)

[0110-1.mp4](https://internal-api-drive-stream.feishu.cn/space/api/box/stream/download/all/WHAubWaclo7sWuxg1jzc3Bmontd)

# 四、工具下载

影刀软件下载：[点击这里](https://www.winrobot360.com/share/activity?inviteUserUuid=e6971e44-2101-4281-85f8-3a1bea004aa4)

影刀工作流（先下载注册，再获取，即可在自己的影刀客户端中查看）：
https://api.winrobot360.com/redirect/robot/share?inviteKey=bad5fc9f3789d710 （密码：dahuzirpa）

另外还需要下载两个文件：

（建议自行修改背景颜色和提示语，避免作品与他人重复）

![](img/2bdc6defb15e08403126cb1e8c5d10ed.png)

[生僻字.pptx](https://internal-api-drive-stream.feishu.cn/space/api/box/stream/download/all/KbH1bN4tLolhLOxOeGPcPB6Knbd)

（Excel表格中已经汇总了500多个生僻字，足够发布500多条作品。如果不够，只需稍微调整PPT模板，再跑一遍AI生产，就能再得到500多个新素材）

![](img/bae67b4292cdde80a54746a992704b0e.png)

[生僻字列表.xlsx](https://internal-api-drive-stream.feishu.cn/space/api/box/stream/download/all/UyS5b1S7WodhomxemWicSWRtnQf)

从发现这个项目、验证可行性，再到开发和落地，整个过程陆续花了大约一周时间。如果这个工具对你有帮助，欢迎在帖子下点个赞~