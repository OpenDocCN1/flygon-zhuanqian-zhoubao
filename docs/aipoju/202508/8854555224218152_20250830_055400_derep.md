# 📕爆款笔记采集新方法：飞书多维表格自动化工作流，无需 RPA 也能搞定

我是 XXX，专攻 RPA、AI 智能体和 AI 编程等效率提升方向，现任 RPA 讲师兼 AI 智能体教练。

如果你是📕的资深用户，想快速锁定爆款笔记，平时是怎么操作的？是不是要一条条去查看点赞数、收藏数和评论数？即便你会用 RPA，大概率也是靠它逐条抓取。今天要分享的是一种更顺滑的办法，操作简单，体验丝滑。

废话不多说，直接进入飞书端。

---

【飞书文档内容】

# 📕爆款笔记采集工作流：飞书多维表格自动化方案

我是 XXX，RPA 讲师兼 AI 智能体教练，长期致力于用 RPA、AI 智能体、AI 编程等技术提升效率。

适用场景

作为📕的重度玩家，当你想快速抓取爆款内容时，通常依靠什么方式？

是不是要一个个查看点赞量、收藏量、评论量？

如果已经掌握了 RPA，或许也在用它逐条采集？

今天给大家展示一种更丝滑的玩法，同样轻松省力。

运行演示

📕关键词爆款.mov

搭建全貌

工作流整体图

image.png

第一步：建立多维表格

在动手搭建工作流之前，先在云盘里新建一个多维表格。

image.png

第二步：设置表格字段

image.png

image.png

需要重点处理多维表格中的特殊字段，例如超链接字段和“笔记类型2”字段，这两项需要单独处理。其余字段直接设为文本类型即可。另外，tags 标签和图片组这两个字段，数据需要做转换处理。

image.png

image.png

image.png

第三步：梳理工作流节点

请严格按以下顺序操作。节点说明格式为：节点名称 - 节点详情 - 节点重命名。

入口节点

image.png

📕搜索笔记节点

image.png

循环批量写入数据节点

image.png

文本转数字节点

image.png

否则节点，用于继续循环

image.png

image.png

image.png

筛选逻辑代码节点

# 本节点可通过 'args' 读取输入参数，通过 'ret' 返回结果
# 'args' 已注入运行环境
# 示例：先获取全部入参 params，再取出名为 'input' 的字段：
# params = args.params;
# input = params['input'];
# 示例：返回一个包含多种数据类型的 'ret' 对象：
# ret: Output = { "name": '小明', "hobbies": ["看书", "旅游"] };

import json

from typing import Dict, Any

def build_filter_rule(note_id: str) -> Dict[str, Any]:

    """构建符合扣子平台规范的飞书多维表筛选条件"""

    return {

        "conjunction": "and",

        "conditions": [

            {

                "field_name": "ID",

                "operator": "is",

                "value": [note_id]

            }

        ]

    }

async def main(args: Args) -> Output:

    params = args.params

    note_id = params['id']

    # 组装筛选条件

    filter_rule = build_filter_rule(note_id)

    # 组织返回结构

    return {

        "records": json.dumps(filter_rule)

    }

image.png

image.png

接下来添加节点：多维表格 > search_record

查询飞书多维表格

image.png

数据去重

image.png

image.png

依据笔记链接，采集笔记详情

image.png

筛选器：状态判断，状态为 0 时提取内容

image.png

image.png

数据写入代码节点

# 本节点可通过 'args' 获取输入变量，并通过 'ret' 输出结果
# 'args' 已正确注入环境
# 示例：先取出全部输入参数 params，再提取名为 'input' 的值：
# params = args.params;
# input = params['input'];
# 示例：输出一个包含多种数据类型的 'ret' 对象：
# ret: Output = { "name": '小明', "hobbies": ["看书", "旅游"] };

# 字段对照：note_id 为 ID，auther_nick_name 为用户名，note_card_type 为笔记类型，note_create_time 为发布时间，note_display_title 为标题，note_desc 为文案内容，comment_count 为评论数，collected_count 为收藏数，note_liked_count 为点赞数，share_count 为分享数，note_tags 为 tags 标签，note_image_list 为图片组，video_h265_url 为视频链接，note_url 为笔记链接

async def main(args: Args) -> Output:

    params = args.params

    input_data = params['input']

    keyword = params['keyword']

    # 从输入数据中提取笔记信息

    note_data = input_data.get("note", {})

    note_tags = note_data.get("note_tags", [])

    image_list = note_data.get("note_image_list", [])

    link_obj = {'link': note_data.get("note_url"), 'text': note_data.get("note_display_title")}

    # 根据业务逻辑设置单选按钮值

    option_value = ""

    note_type = note_data.get("note_card_type", "")

    if "normal" in note_type:

        option_value = "图文"

    elif "video" in note_type:

        option_value = "视频"

    elif "image" in note_type:

        option_value = "图文"

    else:

        option_value = "图文"

    # 构建附件数组

    attachments = []

    for img_url in image_list[:5]:

        if img_url and img_url.strip():

            attachments.append({

                "file_token": img_url,

                "name": f"image_{len(attachments) + 1}",

                "type": "image"

            })

    # 按键值映射构建 records 列表

    records = [{

        "fields": {

            "搜索关键词": keyword,

            "ID": note_data.get("note_id"),

            "用户名": note_data.get("auther_nick_name"),

            "笔记类型": note_data.get("note_card_type"),

            "笔记类型2": option_value,

            "发布时间": note_data.get("note_create_time"),

            "标题": note_data.get("note_display_title"),

            "文案内容": note_data.get("note_desc"),

            "评论数": note_data.get("comment_count"),

            "收藏数": note_data.get("collected_count"),

            "点赞数": note_data.get("note_liked_count"),

            "分享数": note_data.get("share_count"),

            "tags标签": '#' + ' #'.join([tag for tag in note_tags if tag and tag.strip()][:2]),

            "图片组": ' '.join([img for img in image_list if img and img.strip()][:2]),

            "视频链接": note_data.get("video_h265_url"),

            "笔记链接": note_data.get("note_url"),

            "超链接": link_obj,

           # "图片附件": attachments

        }

    }]

    # 整理输出对象

    ret: Output = {

        "records": records

    }

    return ret

image.png

image.png

把数据写回飞书多维表

app_token：飞书多维表格的链接地址

records：即上一步代码返回的字典集合

image.png

反爬提示

📕反爬机制较为严格，建议不要过于频繁地采集，间隔 3 秒，慢慢抓取即可。

image.png

循环 - 批量插入数据，输出节点

image.png

结束节点

image.png

工作流搭建完毕，接下来进行测试。

获取登录 Cookie

登录📕后，需要获取 Cookie。下面以谷歌浏览器为例演示：

登录📕后

打开谷歌浏览器

点击浏览器右上角的菜单

选择“更多”

点击“开发者工具”

image.png

刷新当前页面

第 2 步：点击 Network 面板

第 3 步：点击任意一条请求数据

第 4 步：找到 Cookie 字段

第 5 步：复制红框标记的内容

此时已经获取到 Cookie。

image.png

整个工作流搭建完成。

运行测试

点击“试运行”，输入刚才复制的 Cookie

image.png

数据写入完美

image.png

这就是全部流程，赶紧动手实操一下吧。