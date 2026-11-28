# 开源拼装：AI对口型数字人全流程







## 先说结论

以前做数字人，往往要定制开发，流程重、花费高。换成AI对口型这条路，门槛低了不少，排期也更自由。下面这套组合全部由开源项目拼成，输入一段文字，输出一条数字人口播视频，中间不需要人工插手。

## 技术架构

### 1. 文本转语音（TTS）

**项目链接：** [https://github.com/FunAudioLLM/CosyVoice](https://github.com/FunAudioLLM/CosyVoice)

- **干什么用：** 把写好的文案读出来，语调整体比较自然，听感不生硬
- **谁做的**：阿里巴巴

### 2. 让嘴跟着声音动

**项目链接：** [https://github.com/TMElyralab/MuseTalk](https://github.com/TMElyralab/MuseTalk)

- **干什么用：** 拿到音频后，把对应的唇形画出来
- **背后的思路：** 拿一段不动的人脸画面配上语音，二者对齐之后，就得到了像是在正常讲话的动画
- **谁做的**：腾讯

### 3. 听写加打时间轴

**项目链接：** [https://github.com/modelscope/FunASR](https://github.com/modelscope/FunASR)

- **干什么用：** 把声音还原成文字，同时给出精准的时间标记
- **用在哪：** 字幕要跟得上口型，靠的就是每个字几时几刻出现这份数据
- **谁做的**：以阿里巴巴为主

### 4. 把字幕压进画面

**技术方案：**

- **MoviePy：** 想要一个字一个字往画面上贴，它更合适，能调的地方也多
- **FFmpeg：** 追求那种电影字幕的质感就选它，跑起来也更快
- **谁做的**：Claude Code

成品效果可以直接点开看：

[https://files.cloud.edu.kg/1757085474\_bccb7a6e.mp4](https://files.cloud.edu.kg/1757085474_bccb7a6e.mp4)

没处理过的素材在这里：

[https://files.cloud.edu.kg/VID20250905181813.mp4](https://files.cloud.edu.kg/VID20250905181813.mp4)

原始素材是随手拍的，画面晃得很明显。跑完之后，脸部区域的改动幅度其实相当可观。

部署环境：我放在一张3090上跑。

补充两点。第一步到第三步都提供了API，去阿里云、腾讯云上搜一下就能找到。另外，阿里云那边的AI开口类模型，效果都比不上腾讯开源的这一版。