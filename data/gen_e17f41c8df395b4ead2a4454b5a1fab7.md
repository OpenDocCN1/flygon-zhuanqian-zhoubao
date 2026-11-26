# AI 辅助原型设计实测指南

现在来聊聊用 AI 生成原型页面的实操。以墨刀 AI 为例，它一次只能产出一个页面，最终效果高度取决于我们输入的描述内容。下面分别看客户列表页和客户动态详情页的表现。

## 1、用墨刀 AI 生成客户列表页

如果只对墨刀 AI 下这样一句指令：“设计一个 crm 系统的客户列表页面”，它很可能只给你一个只有头像的空白页，因为目前它还不会自动补充额外内容。因此，我们需要喂给它更完整的信息。我先用的基础 prompt 是：

设计一个 crm 系统的客户列表页面，以列表形式展示客户的基本信息

在此基础上，我又加入了不同的补充提示，分别生成了两个版本的原型：

左图补充提示：需要包括销售阶段、姓名、公司、联系方式、客户标签  
右图补充提示：需要包括客户最新动态

从生成的原型图可以看出，墨刀 AI 基本上照单全收，严格按照我们的输入来生成。

但问题也正在于此：我们期望 AI 既能节省制图时间，又能提供更多参考灵感，而在“提供灵感”这一点上，墨刀 AI 的贡献并不高，联想性和扩展性不足。另外，墨刀本身主打原型设计，出图视觉效果不如即时 AI 那么花哨。

## 2、用墨刀 AI 生成客户动态详情页

起初，我直接套用了之前给即时 AI 的 prompt，墨刀 AI 生成的页面略逊一筹，没有理解“信息统计图表”的含义，填充不了的内容就拿图片顶替了一下。

第一个 prompt：设计一个给销售人员使用的 crm 系统的客户行为详情页，包含客户介绍模块、客户行为信息详情模块、客户行为信息统计图表和趋势图表模块、个性化推荐模块

看来墨刀 AI 需要更详细的内容输入，于是我们尝试一个更细致的版本。不过，即使如此，墨刀 AI 给出的结果仍然只能勉强参考布局，不如即时 AI 能自动填充一些细节内容，为我们提供初步的创意灵感。

第二个 prompt：设计一个客户的动态详情页，包括 1、客户实时行为展示：以时间线的形式展示客户在公司官网上的浏览记录、文章互动记录，包括观看的页面、停留时间等。2、统计图表：统计用户的总阅读时长、互动次数。3、个性化推荐：基于客户的行为记录和兴趣，展示个性化推荐的产品或文章。

---

## 三、Midjourney

产品网址：https://www.Midjourney.com

使用 Midjourney 可以生成平面设计图，我们可以参照即时 AI 的 prompt 写法：主题描述 + 页面主要功能。我的 prompt 结构是：

UI Design of 产品类型 + 页面 + 页面主要功能 + 设计界面（APP/WEB）+ Figma/Behance + 1～3 种设计风格（可以引用设计师）+ 色彩风格 + 魔法词汇（High Resolution，4K）

注释：Figma 是国外的一款在线设计工具，Behance 是一个创意设计展示工具，这两个提示词可以帮助 Midjourney 更好地理解我们想要的信息。我们想参考的设计师可以在 Behance 上查询。

### 1、生成客户列表页

直接上 prompt：

UI Design of crm , customer list page,showing the basic information of customers in the form of a list, Mobile App,Figma,clean UI,by Nguyen Le, High Resolution,4K --v 5.2

一开始 Midjourney 似乎把它理解成了客户详情页（可以留作下个页面的参考，hhh），不过视觉效果还不错。刷新多次之后，终于生成出我们想要的列表页效果。

### 2、生成客户动态详情页

直接上 prompt：

UI Design of crm,Customer behavior details page, including customer basic information, customer behavior timeline, customer behavior information statistics chart, and personalized recommendation module,Mobile App,Figma,clean UI,by Nguyen Le, High Resolution,4K

根据详情页的 prompt，加上刚才做列表页时偶然获得的图，我们可以得到如下结果。每一张的视觉风格还真不错👏，可以给板式设计提供极大的参考价值，但具体每个模块怎么布局、具体放哪些细节内容，还得产品经理来动手动脑思考。

### 3、利用“垫图”功能优化原稿

Midjourney 生成的 UI 图可太好看了，但是缺乏细节，需要我们自己思考板式怎么借鉴。那有没有一种可能，我们把设计好的初稿喂给 Midjourney 优化呢？于是我利用即时 AI 生成的稿子和 Midjourney 的垫图功能，进行了尝试。效果还不赖😃。

页面  
原页面稿件 | Midjourney 优化后稿件  
客户列表页 | image.png | image.png  
客户动态详情页 | 企业微信20230717-001156@2x.png | image.png | image.png  

---

## 四、几点体会

以上，AI 工具可以为产品经理提供极大的辅助和支持，但在使用 AI 工具的演示过程中，我简化了很多流程，真实的产品设计工作也比本文所描述的复杂得多，产品也不能完全依赖 AI。

例如，在需求分析阶段，我们最好和用户聊一聊，和业务聊一聊，通过用户研究和调研来深入理解用户需求和行为，以便设计出更符合用户期望、符合业务诉求的产品。最终得到的需求分析结论和功能设计，会综合、平衡各方的诉求。

总得来说，AI 工具可以帮助我们在一个确定的指令下产出确定的答案，但实际工作中，很多时候我们都得在未知的领域探索。谁说产品经理就是坐在椅子上点点鼠标？我们可是全能战士！要有战略规划能力，要有深刻的用户洞察，还得要和各路人马进行高效沟通协调，这可是 AI 工具所不能替代的哦！

让我们以持之以恒的精神，不断提升自己的产品能力。同时，跟上这个时代，成为熟练应用 AI 工具的 super 产品经理～

---

## 五、附录：本文所用工具网址整理

| 产品 | 网址 |
|------|------|
| ChatGPT | https://chat.openai.com/ |
| NewBing | https://www.bing.com/new?icid=mscom_marcom_H1a_BingAI |
| Monica 插件 | https://monica.im/?c=GVTVN5FW |
| 即时 AI | https://js.design/ai |
| 墨刀 AI | https://modao.cc/feature/ai |
| Midjourney | https://www.Midjourney.com |

——全文完——

希望本文能帮助到你，或者给你也带来启发，欢迎交流。

友情提示：以上产品为小鲤的虚拟项目。

各位友友在应用 AI 工具时需要注意公司信息安全嗷～