# 只有8M参数的OCR模型，CPU读PDF表格居然全对？

8M参数的小模型，竟能让CPU读取PDF表格，中文扫描件仅误认两个字——官方称426毫秒每页，可我的i5家用电脑并未跑出这个速度。

先说明本次测试对象。LlamaIndex在11月23日发布的OCRia-nano-1，包含七个小模型，总参数量8.1M，采用ONNX格式，完全在CPU上运行，并作为LiteParse的OCR后端。模型权重在60到75MB之间，可在魔搭社区下载，无需显卡。我于今天上午在楼上的i5-9400F、16GB内存机器上实际操作，使用的LiteParse版本为2.23.1。

实测结果如下：

英文数字正文加表格，耗时2.06秒，25项内容全部正确；英文发票，耗时0.69秒，15项全部正确，跨列合并的表头「Q3 Sales Summary」也被还原正确；英文扫描件，耗时1.68秒，25项全对。中文扫描件耗时2.30秒，19项中错2项：表头「销量」被识别为「明量」，「24.50元」被读成「24,50元」，小数点变成了逗号。正文三段中文全部正确，数字如12,480、8.3%等一项无误。

需要注意三个坑。第一，速度不要轻信官方数据。官方宣称单页426毫秒，我实际测得扫描页整页约1.7到2.3秒，数字页稳定在0.7秒左右——官方数值是在16核容器上测得，家用6核i5大约慢4倍。处理一百页扫描件大约需要3到4分钟，仍然可用，但切勿按426毫秒来计算成本。第二，表格输出为空格对齐的纯文本，而非Markdown表格，粘贴到文档后需要手动转换。第三，授权协议并非Apache或MIT，而是改版的OpenRAIL-M，商业使用仅限年收入和总融资均低于200万美元的组织。

另外两句实话：官方宣称的ParseBench-2 59.2分我未自行验证，不作为结论；docling在同一机器上未能完成对比测试，安装中途停止，本文不包含任何对比结论。

操作步骤：第一步在魔搭社区搜索 llamaindex/OCRia-nano-1 下载权重，在LiteParse 2.23.1中通过 models.pull 安装，CPU即可运行。

官方博客：<e type="web" href="https%3A%2F%2Fllamaindex.ai%2Fblog%2Fintroducing-ocria-nano-1" title="Introducing%20OCRia-nano-1%20%E2%80%93%20LlamaIndex" />

模型权重：<e type="web" href="https%3A%2F%2Fhuggingface.co%2Fllamaindex%2FOCRia-nano" title="https%3A%2F%2Fhuggingface.co%2Fllamaindex%2FOCRia-nano" />#AI风向标#