# 三个AI工程师协同排障

> 原作者：伟贤  
> 时间：2025-02-19 16:19:00  
> 链接：https://wx.zsxq.com/dweb2/index/topic_detail/5121851525228524

这次分享一个用 AutoGen 搭建多智能体协作的小尝试：把三个不同定位的 SRE 角色放进同一个会话中，让它们围绕同一个运维问题互相交流，各自给出不同思路，最后再做汇总。整个思路不算复杂，也欢迎一起交流。

## 一、角色怎么分工

![](img/1dc6b1400c9b4da028b15a03817e5371.png)

这套演示里，三个智能体分别承担不同任务：

1. sre_engineer_01：现场诊断员。先看告警和现象，给出初步判断、排查动作，以及能马上使用的临时处置。

2. sre_engineer_02：自动化落地员。接手前面的临时方案，将其改写成 Python 脚本，并考虑如何接入监控体系。

3. sre_reflection：复盘优化员。站在更高视角审视整套方案，从可靠性、容量、性能、维护性等角度提出改进建议。

## 二、怎么落地

### 1. 技术底座

实现基础选用微软的 AutoGen。它适合做多智能体编排，可以让不同角色之间传递消息，也能控制下一轮由谁发言。三个关键构件如下：

![](img/99859781cabc472688311e0ad9d269ab.png)

- UserProxyAgent：入口角色，负责把用户问题引入会话。
- AssistantAgent：真正执行任务的智能体，可以结合大模型完成分析、生成代码或给出建议。
- GroupChat：协作调度中心，管理消息流转、发言顺序和角色切换规则。

### 2. 代码骨架

下面这段保留了主要逻辑：配置 DeepSeek 模型参数、创建四个智能体、限定发言路径，并启动一次协作会话。

```python
import argparse
import os
import autogen

os.environ.setdefault("AUTOGEN_USE_DOCKER", "False")

llm_config_deepseek = {
    "model": "deepseek-v3",
    "api_key": os.getenv("DASHSCOPE_API_KEY"),
    "base_url": "https://dashscope.aliyuncs.com/compatible-mode/v1",
    "temperature": 0.5,
    "stream": False,
}

initializer = autogen.UserProxyAgent(
    name="initializer",
    system_message="你是调度员，负责把问题交给合适的 SRE 智能体，并推动流程继续。",
)

sre_engineer_01 = autogen.AssistantAgent(
    name="sre_engineer_01",
    llm_config=llm_config_deepseek,
    system_message="你是擅长现场排障的 SRE。熟悉 Linux、容器、Kubernetes、分布式系统、监控日志链路，以及网络、存储、数据库等基础设施。请先定位症状，给出清晰的排查步骤、命令或代码，并避免冗余表达。",
)

sre_engineer_02 = autogen.AssistantAgent(
    name="sre_engineer_02",
    llm_config=llm_config_deepseek,
    system_message="你是擅长自动化落地的 SRE。熟悉脚本开发、监控告警接入、CI/CD 流水线。请把临时方案转成可维护、可扩展的自动化实现。",
)

sre_reflection = autogen.AssistantAgent(
    name="sre_reflection",
    llm_config=llm_config_deepseek,
    system_message="你是擅长复盘的 SRE。关注系统可靠性、容量规划、性能优化、故障恢复和应急响应。请从多个角度评估现有方案，并提出改进建议。",
)

graph_dict = {
    initializer: [sre_engineer_01],
    sre_engineer_01: [sre_engineer_02],
    sre_engineer_02: [sre_reflection],
    sre_reflection: [],
}

agents = [
    initializer,
    sre_engineer_01,
    sre_engineer_02,
    sre_reflection,
]

group_chat = autogen.GroupChat(
    agents=agents,
    messages=[],
    max_round=10,
    allowed_or_disallowed_speaker_transitions=graph_dict,
    speaker_transitions_type="allowed",
)

manager = autogen.GroupChatManager(
    groupchat=group_chat,
    llm_config=llm_config_deepseek,
)

def main():
    parser = argparse.ArgumentParser(description="启动一次多智能体排障会话")
    parser.add_argument(
        "--message",
        type=str,
        default="磁盘空间被占满，但机器上找不到对应文件，该怎么排查？",
        help="初始问题",
    )
    args = parser.parse_args()
    initializer.initiate_chat(
        manager,
        message=args.message,
        clear_history=False,
    )

if __name__ == "__main__":
    main()
```

### 3. 流转路径

graph_dict 相当于一张接力图：initializer 第一棒交给 sre_engineer_01；sre_engineer_01 完成后交给 sre_engineer_02；sre_engineer_02 再交给 sre_reflection；sre_reflection 后面没有节点，意味着这轮协作结束。

![](img/c23f524dc1bd20f51d041f5f79f6a506.png)

## 三、实际跑起来什么样

用“磁盘空间被占满，但机器上找不到对应文件，该怎么排查？”来测试，流程会这样走：

1. 用户把问题交给 initializer，由它开启会话。
2. sre_engineer_01 先判断现象，给出初步排查方向和临时方案。
3. sre_engineer_02 把方案转成脚本，并考虑接入监控告警。
4. sre_reflection 再从可靠性、可维护性等角度复盘，给出优化建议。

![](img/d7eba919fd386406a566b3af3c0b8420.png)

## 四、小结

这次只是一个轻量尝试，重点是把 AutoGen 的多智能体协作流程跑通。还有很多细节没有打磨，例如没有处理流式返回，所以当前演示并不是边生成边展示。