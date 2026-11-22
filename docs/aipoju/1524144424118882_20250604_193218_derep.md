# LLaMA-Factory 微调 Qwen3-4B 全流程指南

本教程将在 AutoDL 云端搭建 LLaMA-Factory 环境，完整演示如何对 Qwen3-4B 大模型进行监督微调。

## 一、搭建运行环境

### 1. 选购云主机并装好基础镜像
挑选 AutoDL 云实例，单卡 3090 显卡足以完成本教程；如果你本地已有 GPU 机器，也可以直接在本机操作。

我在下单 AutoDL 时，镜像选择了 PyTorch。

![](img/8a68d3c597f7fdeb0ba4e2db89f61d7e.png)

### 2. 安装 Anaconda（AutoDL 已预装 miniconda3）
AutoDL 实例内置了 miniconda3，可跳过此步。如需手动安装，请访问 Anaconda 官网：[https://www.anaconda.com/](https://www.anaconda.com)，按自己的操作系统下载对应版本。

![](img/f3fb3df6c937e3a86cf32c471fef0259.png)

安装完成后，打开命令行终端（Linux/macOS 使用终端，Windows 使用 Anaconda Prompt），新建名为 `llama_factory` 的 Python 3.10 虚拟环境并激活：

```bash
conda create -n llama_factory python=3.10
conda activate llama_factory
```

如果在 AutoDL 上激活失败，请尝试：

```bash
source activate llama_factory
```

### 3. 安装 Git（AutoDL 已内置）
AutoDL 已预装 Git，无需重复安装。其他系统可参考：

- Linux：在终端执行 `sudo apt-get install git`
- Windows：下载并安装 Git for Windows
- macOS：在终端执行 `brew install git`（需先安装 Homebrew）

### 4. CUDA 驱动（AutoDL 已预装）
AutoDL 已安装 CUDA，可忽略此项。如需参考安装方法，可查阅阿里云文档：[https://help.aliyun.com/zh/egs/user-guide/install-a-gpu-driver-on-a-gpu-accelerated-compute-optimized-linux-instance](https://help.aliyun.com/zh/egs/user-guide/install-a-gpu-driver-on-a-gpu-accelerated-compute-optimized-linux-instance)

## 二、拉取 LLaMA-Factory 源码

从 GitHub 克隆官方仓库，并进入项目目录：

```bash
git clone https://github.com/hiyouga/LLaMA-Factory.git
cd LLaMA-Factory
```

## 三、安装 Python 依赖

在 LLaMA-Factory 根目录下执行：

```bash
pip install -e .[metrics]
```

若要启用 GPU 加速，请安装与 CUDA 匹配的 PyTorch：

```bash
pip install torch torchvision torchaudio --index-url https://download.pytorch.org/whl/cu118
```

说明：`cu118` 仅作示例，请按实际 CUDA 版本替换，例如 11.7 对应 `cu117`；在 AutoDL 环境下，CUDA 版本通常为 12.x 系列。

## 四、获取 Qwen3-4B 模型权重

通过 ModelScope 魔搭社区下载模型。首先安装 modelscope 工具：

```bash
pip install modelscope
```

创建模型存放目录并下载：

```bash
mkdir -p /models/
modelscope download --model Qwen/Qwen3-4B --local_dir /models/Qwen3-4B
```

## 五、准备 Alpaca 格式数据集

数据集需遵循 Alpaca 格式（具体制作方法可参考前文）。将 JSON 数据文件放入 `LLaMA-Factory/data/` 目录，文名例如 `my_data.json`。

接着修改 `data/dataset_info.json`，注册数据集：

```json
"my_dataset": {
  "file_name": "alpaca_zh_demo.json"
}
```

此处 `alpaca_zh_demo.json` 为 LLaMA-Factory 自带的示例数据集。

![](img/b0d525bc1fb7e43f4f4218cde2f06233.png)

## 六、基模型推理试跑

在正式训练前，可先用原始模型跑通 Web 对话，验证环境是否正常：

```bash
CUDA_VISIBLE_DEVICES=0 llamafactory-cli webchat \
  --model_name_or_path /models/Qwen3-4B \
  --template qwen
```

服务将监听 7860 端口。若在 AutoDL 上使用，还需额外配置自定义服务：

1. 完成平台实名认证。  
   ![](img/0a73a751bba507fad9151a8d8381ace6.png)

2. 进入“控制台 → 容器实例 → 快捷工具”进行设置。  
   ![](img/31d59c4b0296b27e67368ca6c1cc0034.png)  
   ![](img/ddb33e9e76ed3b9b60bb65e0ee802927.png)

## 七、开始模型微调

启动 Web 界面前，请先终止已运行的 `llamafactory-cli` 进程。

执行以下命令打开 WebUI，监听 7860 端口：

```bash
llamafactory-cli webui
```

注意：WebUI 当前仅支持单机单卡，多卡场景请改用命令行训练。

浏览器打开 `http://ip:7860` 即可进入界面（AutoDL 用户同样需配置自定义服务）。

![](img/4d9643f651e36b0b18b69ae9f25175bf.png)  
![](img/627190276f17ae30d22219d8ddc472b8.png)  
![](img/e0ce9bf22929ed14b0292e170e4f7239.png)  
![](img/bb616107bc3de0872a03f45a7f093b6c.png)  
![](img/cfe66b64990d29b74a29791b20b2c604.png)  
![](img/c5e0de4dc184b772e6678e642c6ddfbd.png)

在界面中点击“预览命令”，即可生成终端训练指令，直接复制到命令行执行：

```bash
CUDA_VISIBLE_DEVICES=0 llamafactory-cli train \
  --stage sft \
  --do_train True \
  --model_name_or_path /models/Qwen3-4B \
  --preprocessing_num_workers 16 \
  --finetuning_type lora \
  --template qwen3 \
  --flash_attn auto \
  --dataset_dir data \
  --dataset my_dataset \
  --cutoff_len 2048 \
  --learning_rate 5e-05 \
  --num_train_epochs 5.0 \
  --max_samples 100000 \
  --per_device_train_batch_size 2 \
  --gradient_accumulation_steps 8 \
  --lr_scheduler_type cosine \
  --max_grad_norm 1.0 \
  --logging_steps 5 \
  --save_steps 100 \
  --warmup_steps 0 \
  --packing False \
  --report_to none \
  --output_dir saves/Qwen3-4B-Instruct/lora/my_finetune \
  --bf16 True \
  --plot_loss True \
  --trust_remote_code True \
  --ddp_timeout 180000000 \
  --include_num_input_tokens_seen True \
  --optim adamw_torch \
  --lora_rank 8 \
  --lora_alpha 16 \
  --lora_dropout 0 \
  --val_size 0.1 \
  --lora_target all
```

### 关键参数速查

- **CUDA_VISIBLE_DEVICES=0**：指定使用的 GPU 编号。多卡机器默认编号为 `[0,1,2,3]`，`0` 代表第一张卡。
- **--stage sft**：训练阶段，监督微调填 `sft`。
- **--finetuning_type lora**：采用 LoRA 微调，显存占用更低。
- **--dataset**：使用的数据集名称。
- **--output_dir**：训练权重保存路径。
- **--bf16**：开启 BF16 半精度，显存不足可改用 FP16，但 BF16 效果通常更好。
- **--per_device_train_batch_size**：单设备每次迭代处理的样本数，即批次大小。批次越大，显存消耗越高，显存不足时可能出现 `CUDA out of memory`。
- **--gradient_accumulation_steps**：梯度累积步数。显存紧张时可用它模拟大批次，过大可能拖慢收敛或降低效果，建议按数据集从 4 到 16 逐步调整。
- **--num_train_epochs**：遍历数据集的轮数，常用 1.0~5.0，依据数据量和任务需求调整，可结合损失曲线或验证集优化。
- **--learning_rate**：设为 `5e-05`（即 0.00005），适合对 Qwen3 等大模型做 LoRA SFT。
- **--val_size**：从数据集中切分多少比例做验证集，`0.1` 即 10%。
- **显存不足时**，可降低 `per_device_train_batch_size`（如设为 1）或提高 `gradient_accumulation_steps`（如设为 16）。

## 八、微后模型测试

训练完成后，可用 WebUI 体验微调后的模型：

```bash
CUDA_VISIBLE_DEVICES=0 llamafactory-cli webchat \
  --model_name_or_path /models/Qwen3-4B \
  --adapter_name_or_path saves/Qwen3-4B-Instruct/lora/my_finetune \
  --template qwen
```

浏览器访问 `http://localhost:7860`。

若不想用网页，也可在终端直接对话：

```bash
CUDA_VISIBLE_DEVICES=0 llamafactory-cli chat \
  --model_name_or_path /models/Qwen3-4B \
  --adapter_name_or_path saves/Qwen3-4B-Instruct/lora/my_finetune \
  --template qwen
```

## 九、导出为 Hugging Face 格式

若需分享或部署，可将 LoRA 适配器合并导出为标准 Hugging Face 格式：

```bash
llamafactory-cli export \
  --model_name_or_path /models/Qwen3-4B \
  --adapter_name_or_path saves/Qwen3-4B-Instruct/lora/my_finetune \
  --template qwen \
  --finetuning_type lora \
  --export_dir /models/Qwen3-4B-Aminglinux
```