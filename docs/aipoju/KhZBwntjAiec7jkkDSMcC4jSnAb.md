# DeepSeek+Qt 实战：医疗器械管理系统

> 来源：[https://vcntuz6hzpjm.feishu.cn/docx/AYaedVJjlochRkxkHvTcKjuan1f](https://vcntuz6hzpjm.feishu.cn/docx/AYaedVJjlochRkxkHvTcKjuan1f)

医学出身的我，主动的接手导师的一个外包项目：独立负责开发一套用于某医院的医疗器械管理系统（ Qt 应用）。

然而，医院方面提供的需求文档却极为简略，仅涵盖了核心业务流程和主要功能的大致框架，缺乏详细信息。

在 DeepSeek 的协助下，我仅用 2 周便高效完成了核心功能的最小可行产品（ MVP ），也拿到导师小一千的奖学金。

### 一 、项目背景和需求

> **背景：**某省级医院需要的医疗器械管理软件。

> **需求：**

1.  工程管理核心功能：

+   新建/编辑/删除医疗工程项目

+   管理工程 ID、名称、描述、修改时间等基础信息

+   工程图片管理（路径、分辨率、缩略图）

+   版本信息管理

1.  数据展示方式：

+   表格视图（详细模式）

+   缩略图视图（小/中/大三种尺寸，带不同的信息）

+   支持视图动态切换

1.  数据导入导出：

+   Excel 表格导入工程数据（特定格式）

+   Excel 表格导出工程数据

+   本地图片目录管理

1.  数据库集成：

+   MySQL 数据库连接

+   工程数据同步存储

+   图片二进制数据存储

1.  界面功能：

+   主界面视图切换

+   新建/编辑工程对话框

+   工程属性编辑界面

### 二 、传统开发流程 VS AI 编程流程（一人团队）

## 传统开发

+   关键痛点：​ 需求、分析、设计、编码、调试各环节需要不同技能与思维模式。

+   结果：​ 沟通成本高、迭代慢、对开发者综合能力/团队规模要求高（0-1 门槛高）。

### 三 、和 AI 商讨技术框架

当将企业的需求文档提供给 AI 以获取技术方案时，由于 AI 的强大能力，往往会生成许多高级的技术方案。

在这种情况下，我们需要对这些方案进行筛选和把关。

关键是要将实现难度控制在自己熟悉和了解的知识范围内。

否则，如果后期出现错误或需要调试，可能会面临超出自身能力范围的困难。

如果自己已经有了一定的思路，那么最好将这个思路明确地告知 AI，并与 AI 一起进行讨论。

提示词如下：

```
你是一个拥有10年qt开发经验的程序员，现在拿到这个需求文档：
需求文档内容：XXXXXXXXXXXXXXXXXXXXXXXXXXXXXX
思考几个可行的技术框架。
我的想法为：“首先采用MVC架构来搭建整个项目的框架，利用Qt的View组件来实现同一数据的多种展示方式”
要求
- 使用Qt框架开发，C++语言实现
- 支持Windows 7及以上系统
- 完全离线运行，禁止接入任何云服务
- 界面使用QSS样式定制，禁止第三方UI库
```

![](img/a2a0aa3d008528283a2c3bf9c80f1caf.png)

AI 会回答几个版本的技术框架，里面会多出一些格外的功能，以及超出自己能力的技术，选择剔除反馈 AI 重新生成后，得到如下技术方案。

### 四 、制定实现路线

把上面用到的技术框架再给 AI ，生成分阶段实现项目的详细步骤建议。

提示词：

```
基于&quot;技术框架&quot;(粘贴进去）来实现这个项目，应该按照怎样的步骤逐步推进呢？
在项目的每个阶段，又分别需要完成哪些具体的工作呢？
```

下面是 deepseek 生成的实现路径：

![](img/18a77dc2df9dbe343fa4122262fd572e.png)

#### 第一阶段：搭建基础框架（1-2 周）

1.  创建 Qt 项目

1.  设计基础界面

1.  实现核心模型

#### 第二阶段：核心功能开发（3-4 周）

1.  Excel 数据处理（使用 QXlsx 库）

1.  数据库模块开发

1.  多视图切换实现

### 五 、环境配置

#### Qt 5.9.6

通过网盘分享的文件：qt5.9.6.exe

链接： https://pan.baidu.com/s/11h-2ImyM8TAVWsQIMaqgnA?pwd=wspv 提取码： wspv

关闭网络，打开安装包，直接跳过登录账号。选中 msvc2017，其他默认。

![](img/3ca73326c45b1eee7ff8cba7b32f2b5e.png)

![](img/65e817b159186447b0014bd86632dbef.png)

#### msvc2017

官网下载 vs2022 https://visualstudio.microsoft.com/zh-hans/vs/

在默认选择的基础上，多勾选上 MSVC2017

![](img/a479ea49a8d7e92419d966efac787fe1.png)

![](img/11c106a0bd2c635e20413ada5f0f1bdf.png)

#### Qt VS Tools for Visual Studio

![](img/4c06c799da2bff318b3b030006a770f8.png)

![](img/0c9a2dfcb70dc55c4b93590797abe9c4.png)

打开 vs2022 的扩展，搜索 qt，安装 qt visual studio tools，重启 vs2022 配置这个插件。

![](img/07b06dd23ae051c258fefe2014c59bfb.png)

![](img/0804c54efcac1e3772ea9844029f2560.png)

选择 import 选择 刚刚安装 qt 的目录中，选择 msvc2017

#### Git

https://gitee.com/ gitee注册账号，建立自己的仓库

https://git-scm.com/downloads 下载git最新版本，默认安装

Gitee 创建一个仓库。

![](img/5ef639ccf28bd2c8504cfe176941cab0.png)

#### 在 vs2022 中配置 git

在远程 URL 处粘贴远程仓库的地址。

![](img/a0ef978e2d90176b5669877b3e9ce379.png)

![](img/66efa58379506b22b2cef5029e8a80bb.png)

提交代码到仓库。

![](img/1541982f52200a56e46932857d34c518.png)

### 六 、从实现路线细化到文件

把上面的行动路径细化到要实现哪些模块。

```
在Visual Studio 2022中，根据既定的“规划”（粘贴进去），在每个阶段分别需要创建哪些文件，这些文件各自应实现哪些功能？
```

###

+   核心文件：

+   main.cpp：程序入口，初始化QApplication，加载主窗口。

+   medicalSytem.h/cpp：主窗口类声明与实现。

+   medicalSytem.ui：主窗口的 UI 设计文件（Qt Designer）。

+   medicalSytem.qrc：资源文件，注册images/中的图片资源。

+   newProject.h/cpp：新建工程声明与实现。

+   newProject.ui：新建工程的 UI 设计文件（Qt Designer）。

+   ProjectItem.h/cpp：项目数据项类，定义单个项目的属性（ID、名称、路径、分辨率等）。

+   projectModel.h/cpp：项目数据模型类，继承QAbstractTableModel。

>

### 七 、项目实战

#### 新建项目

![](img/0013b43079aa3b4e5d671ddeabe48aa4.png)

#### 根据需求文档的图绘制原始 UI 界面

创建主窗口的类，以及根据需求图绘制 UI

![](img/66897eb955b99b2076cd35638975e720.png)

创建新建工程窗口的类，按照需求绘制 UI。

![](img/c52cfe566f3620bfc51060ba083b4f0f.png)

####

#### 生成定义和实现文件

+   把规划好的文件名+应该实现的功能提供给 deepseek。粘贴到对应的文件中，进行调试。

```
如何定义头文件和实现功能？  newProject.h/cpp：新建工程声明与实现；
```

![](img/b4a943d8751391d36ff80b3c49d59922.png)

+   补充知识点：槽函数机制（Qt 的核心）

> Qt 信号-槽机制

> 在 Qt 框架中，槽函数是类中的成员函数，用于响应信号（signal）。信号和槽机制是 Qt 实现组件之间通信的核心机制之一。当某个事件发生（如按钮被点击、窗口关闭等），会触发相应的信号，而槽函数则定义了对这些信号的处理逻辑。

eg：触发新建动作，就执行连接的槽函数，弹出新建项目窗口。

```
    connect(ui-&gt;actionNewProje**ct**, &amp;QAction::triggered, this, &amp;MedicalSystem::createNewProject);
    //actionNewProject动作被触发的时候，会执行createNewProject函数
```

```
void medicalSytem::createNewProject()
{
        _newProjectDialog-&gt;show();
}
```

#### 实现核心数据类

> 公式：项目数据需求+自己的判断+提问 AI 如何设计

```
我目前在项目中遇到一个需求，需要使用同一组数据（包含工程id、工程名称、图片路径、分辨率、版本、修改日期、描述等字段），但要以多种不同的表现形式展示出来。具体来说，有以下几种展示模式：
详细表格模式：展示全部6个字段（工程id、工程名称、图片路径、分辨率、版本、修改日期、描述）。
简略表格模式：只展示工程id、工程名称、路径、描述这4个字段。
缩略图显示模式，又分为：
大尺寸缩略图：展示图片、工程名称、时间。
小尺寸缩略图：展示图片、工程名称、时间。
超大尺寸缩略图：展示图片、logo、云上实验室、描述、分辨率。
目前我考虑的实现方案是使用QListView来实现缩略图和列表模式，然后在QListView的每个item项中通过自定义一个widget来实现上述几种不同显示模式的切换。我想知道这个方案是否可行，如果可行，具体该如何实现呢？如果不可行，你有没有更好的想法呢？
```

![](img/89d766634019f3e9cc724a6f89ed3fed.png)

将 AI 生成的代码按声明（。h）和实现（。cpp）分离并粘贴到对应文件中。

projectModel.h/cpp ProjectItem.h/cpp

同时要添加主窗口（medicalSytem.h/cpp）的视图切换函数，实现切换视图的效果。

![](img/dade5d11d10f463388ddcc838f9da43e.png)

#### 生成测试数据

生成测试数据，用于测试和迭代。

```
帮我生成5条不同的测试数据。（附上数据类.cpp 和.h)
```

![](img/0eb7c56e141384b0183a0bdb6366a689.png)

#### 使用第三方库 QXlsx 库，实现导入导出功能

当要用到第三方库来实现我们的功能的时候，提示词如下。

```
现在我要用第三方库QXlsx实现：Excel导入导出功能。从库的克隆开始，引导我一步一步实现功能。
```

![](img/29df853881f7e063753fa21f2fb64424.png)

1.  在 git 命令行中克隆库

```
git clone https://github.com/QtExcel/QXlsx.git
cd QXlsx
```

1.  集成 QXlsx 到 Qt 项目

拷贝 QXlsx 的头文件和实现文件到项目目录。

1.  包含 QXlsx 头文件

1.  实现 Excel 导入功能

在 medicalSytem.cpp 中完善 on_actionInput_triggered 方法，粘贴进去

1.  实现 Excel 导出功能

在 medicalSytem.cpp 中完善 on_actionOutput_triggered 方法，粘贴进去

1.  编译时报错，反馈给 AI 。

```
在vs2022中，使用 QXlsx 编译报错，无法打开 源 文件 &quot;private/qzipwriter_p.h&quot; ，如何解决。
```

尝试 AI 的解决方案。最后修改 QXlsx 对应源码解决。

![](img/ee81148dda67d8d031971e636ca7c34a.png)

![](img/2d3e3dbacf3e1d4cc8eb902f721cea87.png)

#### 实现了核心功能的初始版本

![](img/27054b7f46b706418730a9efc6349218.png)

![](img/d93b018e8abe32d2e95f63d5cff6811b.png)

### 八 、用 AI debug 和 debug AI

#### 用 AI debug

+   传入报错信息，尝试 AI 方案，并且反馈给 AI 。

```
报错信息+自己的判断
```

![](img/25d961d9be0d9649384d0395eecd1a27.png)

![](img/c9dab5eff0caa47c0c2875fc2dda71ac.png)

+   AI 过于自由，幻觉过多？

```
现成的代码样本（最好是官方的）+ 帮我模仿写xxx类。
```

![](img/4fb571742788ba4ab603ac4105d4bd57.png)

+   没法精准定位的 bug？

利用 AI 解析整个数据流动的流程，先理解，再定位 bug。

```
帮我梳理双击修改数据（出现bug的环节）的流程？ 梳理信号传递流程的过程。
```

![](img/7f2a958c6c141f065f7414fb907df532.png)

#### Debug AI

+   会 AI 会漏函数，发现编译器爆红，让 AI 重写生成即可。

![](img/df4de0e9f09236e35a71c097c88d5a0a.png)

+   看不懂 AI 生成的代码？反问 AI ！

```
把这个函数整理成可读性高的形式，内容不变，加上适当的注释。
```

![](img/f913258b4e882ebc14f478fad1f4e753.png)

### 九 、结尾

在引入 AI 参与编程后，我明显感受到自身角色的转变。

从前我专注于单一技术领域的深度探索，如今则更像是一个统筹全局的管理者。

在这个过程中，我负责给 AI 分配任务，明确其工作方向；对 AI 产出的内容进行严格把控，确保其质量和准确性；依据项目的实际情况，及时对 AI 的输出进行调整和优化；并且将实践中得到的反馈信息不断提供给 AI，促使其更深度地参与到项目中来。

这种转变不仅拓宽了我的技术视野，还让我在项目管理方面获得了全新的体验和成长。