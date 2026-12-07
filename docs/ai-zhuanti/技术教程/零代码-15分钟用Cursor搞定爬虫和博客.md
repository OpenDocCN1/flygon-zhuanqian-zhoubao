# 零代码！15分钟用Cursor搞定爬虫和博客







各位朋友大家好，我是XXX，最近在钻研AI辅助编程。今天只用了15分钟，通过Cursor完成了一个爬虫小程序，抓取了某网站的古龙武侠小说全集，同时还让Cursor把整个过程整理成了一篇技术博客。从头到尾，我一行代码都没亲手敲过。

只要稍微打磨一下提示词，这个方法完全可以迁移到零基础编程教程的制作上，产出效率非常惊人。

## 效果展示

### 成品博客预览

以下是 Cursor 为我生成的技术博客文章内容（原始未修改版本）：

textjavascripttypescriptcsshtmlbashjsonmarkdownpythonjavaccpprubygorustphpsqlyaml Copy 

```

```

### Cursor输出的代码

以下是 Cursor 生成的代码（没有任何手工修改）：

textjavascripttypescriptcsshtmlbashjsonmarkdownpythonjavaccpprubygorustphpsqlyaml Copy 

```

```

### 程序运行画面

![图片.png](img/2e2d2f95127212a101ae7db143710229.png)  

# 交互过程

第一步，新建一个文件夹，用Cursor打开，在里面添加一个名为spider.py的空文件。

### 首先抓取首页图书目录

在Cursor对话框里发送提示词：

textjavascripttypescriptcsshtmlbashjsonmarkdownpythonjavaccpprubygorustphpsqlyaml Copy 

```

```

Cursor随即生成了crawl_index函数的代码。直接运行后发现中文显示成乱码。我把乱码问题反馈给Cursor，它自动修复了代码。再次运行，顺利完成。

### 接下来抓取各书籍的章节目录

我让Cursor编写爬取书籍的函数，使用的提示词是：

textjavascripttypescriptcsshtmlbashjsonmarkdownpythonjavaccpprubygorustphpsqlyaml Copy 

```

```

Cursor非常聪明，猜测我需要抓取章节列表，于是搭建出了相应的代码框架。不过此时它还不清楚章节页面的具体结构，只能按通用逻辑推测。我把网页的实际结构（直接从源网页复制）发送给它：

textjavascripttypescriptcsshtmlbashjsonmarkdownpythonjavaccpprubygorustphpsqlyaml Copy 

```

```

收到后，Cursor对代码进行了调整，修改后的版本可以直接运行，完全没有报错。

### 最后把章节正文保存到本地文件

接着，我要求Cursor依次抓取每个章节的内容，并保存成文本文件：

textjavascripttypescriptcsshtmlbashjsonmarkdownpythonjavaccpprubygorustphpsqlyaml Copy 

```

```

同样，我把目标网页的结构信息提供给它：

textjavascripttypescriptcsshtmlbashjsonmarkdownpythonjavaccpprubygorustphpsqlyaml Copy 

```

```

到此，程序基本搭好了。只不过生成的代码还需要我手动输入书籍编号，一本本下载。于是我再次给Cursor下指令：直接批量下载，不要弹出提示让我输入。

textjavascripttypescriptcsshtmlbashjsonmarkdownpythonjavaccpprubygorustphpsqlyaml Copy 

```

```

最终，程序可以直接运行，全程无误。

### 顺便生成技术博客

我请Cursor根据刚才的对话过程，撰写一篇技术博客：

textjavascripttypescriptcsshtmlbashjsonmarkdownpythonjavaccpprubygorustphpsqlyaml Copy 

```

```

Cursor输出了一篇带有实现步骤和代码片段的文章，内容算是比较详尽，但跟我的预期还有差距。于是我告诉它：“请忠于我们最初的对话内容来生成博文。”按照这个要求，它最终生成了上面那篇博客。

# 结语

这篇文章用最直白的方式展示了如何用Cursor快速落地一个程序，同时配套撰写技术说明，充分体现了Cursor的强大之处。

为了保持示例的简单，文中没有对提示词做任何优化，尤其是生成博客的部分。看完上面的效果，不难想象：只要稍微优化一下提示词，让Cursor产出一篇及格甚至更好的技术文章，应该也不算难。感兴趣的朋友不妨亲手试一下。

我是XXX，目前从事计算机类AI代写相关工作，日常主要借助AI工具来辅助开发。