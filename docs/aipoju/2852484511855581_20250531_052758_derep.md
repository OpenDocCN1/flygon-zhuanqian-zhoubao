# 攻略3小时白费？高德MCP 3分钟出行程

出行前最怕什么？不是没机票，而是攻略做了一下午，到了现场全靠运气。

有位朋友请假带另一半去重庆寻味，结果完全凭感觉乱逛。找了五六家网红店，每处都在长龙排队。肚子咕咕叫，只能在景区边随便找个摊点凑合，又贵又难吃，两人吃得眉头紧锁。

午餐时，女友翻到一堆餐厅差评（男友事先完全没看过），当场炸毛：“你连半小时攻略都不肯写吗？”男友辩解：“随便吃不行吗？非要死磕攻略？”于是当场大吵，差点闹到分手。

这个场景太真实了——谁没为写攻略烦过脑汁？

这份委屈，很多人都体验过。在📕上刷景点、在携程上比酒店、在地图上查路线，反复在几个应用间切换，收藏夹塞得满满当当，可花上三小时，信息依然乱七八糟，到头来说不定还踩雷。

好在有了高德地图MCP，三小时的攻略噩梦能缩短到三分钟完成。它能把景点、交通、天气、预算整合在一起，直接生成可以点击导航、支持分享的专业行程单，让无效攻略彻底成为过去。

# 三分钟出炉专业攻略：高德MCP使用指南

## 1\. 把高德MCP接入Cursor

打开 **File → Preferences → Cursor Settings → MCP → add new global MCP server**，把下面这段配置粘贴进去（注意把 `YOU_KEY` 换成你自己的密钥）：

textjavascripttypescriptcsshtmlbashjsonmarkdownpythonjavaccpprubygorustphpsqlyaml Copy 

```

```

那个 `YOU_KEY` 从哪里弄？登录 [高德开放平台](https://lbs.amap.com/) 注册开发者账号，新建应用即可获取。

## 2\. 准备核心指令词（简约风格 + 实用功能）

**核心要求：** 生成一页简洁像苹果官网的网页，攻略里**每个地点都可点击跳转高德地图导航**，页面**顶部放个明显的“保存图片”按钮**，方便一键分享。

基础提示词示例：

textjavascripttypescriptcsshtmlbashjsonmarkdownpythonjavaccpprubygorustphpsqlyaml Copy 

```

```

升级优化版提示词：

textjavascripttypescriptcsshtmlbashjsonmarkdownpythonjavaccpprubygorustphpsqlyaml Copy 

```

```

## 3\. 把你的旅行计划发给AI，等着攻略生成

输入类似下面这样的指令：

textjavascripttypescriptcsshtmlbashjsonmarkdownpythonjavaccpprubygorustphpsqlyaml Copy 

```

```

Cursor会借助MCP去检索重庆景点、交通线路、实时天气，自动算好预算，最后生成一个**精美、专业、内容齐全**的HTML攻略页面。

![图片.png](img/0204bc49d279582bb413f2ddb1e30092.png)

相中哪个景点或餐厅？**点一下名称**，立刻跳转高德地图导航，不用再复制粘贴地址了，对路痴简直是福音。

![图片.png](img/da7652ea958270327d89d9962999e23b.png)

点击页面顶部的 **“保存图片”** 按钮，整份攻略秒变高清长图，直接发给旅伴，在🛰️群或朋友圈里分享都很方便。

![图片.png](img/5cfd5ad52c27b25b8517505c0826095f.png)

# 结语

想看效果？戳这里：https://ffpff.github.io/holiday-project/

不要再让攻略毁了假期！只要三分钟，用高德MCP就能生成一份**专业、可靠、支持导航、方便分享**的行程单，把时间留给真正的美食和美景。