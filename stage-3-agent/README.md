# 第三阶段：Agent开发（智能体）

## 🎯 学习目标

1. 理解Agent的核心概念和架构
2. 掌握工具调用（Tool Use）机制
3. 学会使用LangChain/LangGraph编排Agent
4. 实现多Agent协作系统

**预计学习时间**: 5-6周  
**难度**: ⭐⭐⭐⭐☆

---

## 🤔 什么是Agent？

### 从对话到行动的进化

```
传统LLM:
用户: "北京明天天气怎么样？"
模型: "抱歉，我无法获取实时天气信息"（只能说话）

Agent:
用户: "北京明天天气怎么样？"
Agent:
  1. [思考] 需要查询天气
  2. [行动] 调用天气API
  3. [观察] 获取结果："晴，15-25℃"
  4. [回答] "北京明天天气晴朗，温度15-25度"
```

**核心区别**: Agent能"干活"，不只是"说话"。

---

## 📚 核心概念

### 1. Agent的组成

```
┌─────────────────────────────────┐
│          Agent 架构              │
├─────────────────────────────────┤
│  1. 大脑 (LLM)                  │
│     - 推理与决策                │
│     - 理解任务目标              │
│                                  │
│  2. 工具 (Tools)                │
│     - 搜索引擎                  │
│     - 计算器                    │
│     - 数据库查询                │
│     - API调用                   │
│                                  │
│  3. 记忆 (Memory)               │
│     - 短期记忆（对话历史）      │
│     - 长期记忆（向量数据库）    │
│                                  │
│  4. 规划 (Planning)             │
│     - 任务分解                  │
│     - 步骤规划                  │
│     - 错误恢复                  │
└─────────────────────────────────┘
```

### 2. ReAct模式（推理-行动循环）

```python
while not task_completed:
    # Reasoning (推理)
    thought = llm.think("当前状态：... 我应该...")
    
    # Action (行动)
    action = llm.decide_action()  # 选择工具
    observation = execute_tool(action)
    
    # Observation (观察)
    result = process_observation(observation)
    
    # 更新状态
    update_state(thought, action, observation)
```

**示例对话**:
```
User: 计算 (25 * 4) + 180 的平方根是多少？

Agent:
Thought: 需要先计算括号内的乘法
Action: calculator("25 * 4")
Observation: 100

Thought: 然后加180
Action: calculator("100 + 180")
Observation: 280

Thought: 最后求平方根
Action: calculator("sqrt(280)")
Observation: 16.73

Answer: 约为16.73
```

### 3. 工具（Tool）定义

```python
from langchain.tools import Tool

def search_web(query: str) -> str:
    """搜索网络获取信息"""
    # 实际调用搜索API
    return f"搜索结果: {query}"

search_tool = Tool(
    name="Search",
    func=search_web,
    description="当需要搜索最新信息或不确定的事实时使用。输入应该是搜索查询。"
)
```

**关键点**:
- `name`: 工具名称（Agent用来选择）
- `func`: 实际执行的函数
- `description`: 描述何时使用（非常重要！）

### 4. Agent类型

| 类型 | 特点 | 适用场景 |
|------|------|----------|
| **Zero-shot ReAct** | 无需示例，自主推理 | 通用任务 |
| **Conversational** | 保持对话上下文 | 聊天助手 |
| **Plan-and-Execute** | 先规划再执行 | 复杂多步任务 |
| **OpenAI Functions** | 基于Function Calling | OpenAI模型 |
| **Structured Chat** | 处理多输入工具 | 复杂工具调用 |

### 5. 多Agent协作模式

#### 串行模式（Sequential）
```
Agent1 (研究) → Agent2 (写作) → Agent3 (审核)
```

#### 并行模式（Parallel）
```
        ┌→ Agent1 (搜索A)
任务 → ├→ Agent2 (搜索B) → 汇总
        └→ Agent3 (搜索C)
```

#### 分层模式（Hierarchical）
```
        Manager Agent
        ↓    ↓    ↓
      工人1 工人2 工人3
```

---

## 🚀 实战项目

### 项目7: 数据分析Agent
**文件**: `project7_data_analyst_agent.py`

**功能**:
- ✅ 自动生成SQL查询
- ✅ 执行查询并分析结果
- ✅ 生成可视化图表
- ✅ 撰写分析报告

**工具集**:
- SQL执行器
- 数据统计工具
- 绘图工具
- 报告生成器

**核心技能**:
- 工具设计与实现
- ReAct循环
- 结果验证

**预计耗时**: 10-12小时

---

### 项目8: 研究助手Agent
**文件**: `project8_research_assistant.py`

**功能**:
- ✅ 联网搜索（Google/Bing）
- ✅ 爬取网页内容
- ✅ 提取关键信息
- ✅ 生成结构化报告
- ✅ 引用来源

**流程**:
```
用户问题
   ↓
生成搜索查询（可能多个）
   ↓
并行搜索多个来源
   ↓
爬取Top-N网页
   ↓
提取和总结关键信息
   ↓
生成带引用的报告
```

**核心技能**:
- 网络搜索API集成
- 网页爬取与解析
- 信息提取与总结
- 工作流编排

**预计耗时**: 12-15小时

---

### 项目9: 多Agent代码审查系统
**文件**: `project9_code_review_agents.py`

**Agent角色**:
1. **分析Agent**: 理解代码意图
2. **安全Agent**: 检查安全漏洞
3. **性能Agent**: 分析性能问题
4. **风格Agent**: 检查代码风格
5. **协调Agent**: 汇总建议

**协作流程**:
```
代码输入
   ↓
协调Agent分配任务
   ↓
各专家Agent并行分析
   ↓
协调Agent汇总报告
   ↓
生成改进建议
```

**核心技能**:
- 多Agent协作
- 并行与串行结合
- 结果聚合
- LangGraph状态管理

**预计耗时**: 15-18小时

---

## 📖 LangChain与LangGraph

### LangChain基础

#### 创建简单Agent
```python
from langchain.agents import initialize_agent, AgentType
from langchain.chat_models import ChatOpenAI
from langchain.tools import Tool

# 定义工具
tools = [
    Tool(
        name="Calculator",
        func=lambda x: eval(x),
        description="用于数学计算"
    )
]

# 初始化LLM
llm = ChatOpenAI(temperature=0)

# 创建Agent
agent = initialize_agent(
    tools=tools,
    llm=llm,
    agent=AgentType.ZERO_SHOT_REACT_DESCRIPTION,
    verbose=True
)

# 运行
result = agent.run("25乘以4是多少？")
```

### LangGraph进阶

#### 为什么需要LangGraph？

**LangChain的限制**:
- 线性流程，难以处理循环
- 难以实现条件分支
- 复杂状态管理困难

**LangGraph的优势**:
- 用图（Graph）表示工作流
- 支持循环和分支
- 精细的状态控制

#### LangGraph基础示例

```python
from langgraph.graph import StateGraph, END
from typing import TypedDict

# 定义状态
class AgentState(TypedDict):
    messages: list
    next_action: str

# 定义节点
def research_node(state: AgentState):
    # 执行研究
    return {"messages": state["messages"] + ["研究完成"]}

def write_node(state: AgentState):
    # 执行写作
    return {"messages": state["messages"] + ["写作完成"]}

def should_continue(state: AgentState):
    # 决定下一步
    if len(state["messages"]) > 5:
        return "end"
    return "continue"

# 构建图
workflow = StateGraph(AgentState)
workflow.add_node("research", research_node)
workflow.add_node("write", write_node)

workflow.set_entry_point("research")
workflow.add_conditional_edges(
    "research",
    should_continue,
    {
        "continue": "write",
        "end": END
    }
)
workflow.add_edge("write", END)

app = workflow.compile()
```

---

## 📖 进阶技术

### 1. 反思（Reflection）

Agent能自我评估和改进：

```python
def agent_with_reflection(task):
    # 第一次尝试
    attempt1 = agent.run(task)
    
    # 自我评估
    evaluation = llm.evaluate(attempt1)
    
    if evaluation.quality < 0.8:
        # 反思并改进
        reflection = llm.reflect(attempt1, evaluation)
        attempt2 = agent.run(task, reflection)
        return attempt2
    
    return attempt1
```

### 2. 人类在环（Human-in-the-Loop）

关键决策需要人类确认：

```python
def agent_with_human_approval(task):
    plan = agent.create_plan(task)
    
    # 等待人类批准
    approved = human_approve(plan)
    
    if approved:
        return agent.execute(plan)
    else:
        return agent_with_human_approval(task)  # 重新规划
```

### 3. 记忆管理

#### 短期记忆（对话历史）
```python
from langchain.memory import ConversationBufferMemory

memory = ConversationBufferMemory()
```

#### 长期记忆（向量数据库）
```python
from langchain.memory import VectorStoreRetrieverMemory

memory = VectorStoreRetrieverMemory(
    retriever=vector_store.as_retriever()
)
```

### 4. 错误处理与重试

```python
from tenacity import retry, stop_after_attempt

@retry(stop=stop_after_attempt(3))
def robust_agent_call(input):
    try:
        return agent.run(input)
    except Exception as e:
        # 记录错误
        logger.error(f"Agent failed: {e}")
        # 尝试简化任务
        simplified_input = simplify(input)
        return agent.run(simplified_input)
```

---

## ✅ 学习检查清单

### 理论理解
- [ ] 能解释Agent与普通LLM应用的区别
- [ ] 理解ReAct循环的原理
- [ ] 知道如何设计好的工具描述
- [ ] 理解多Agent协作的不同模式
- [ ] 了解LangGraph的优势

### 编码能力
- [ ] 能实现自定义工具（Tool）
- [ ] 能创建基础的ReAct Agent
- [ ] 能使用LangChain创建Agent
- [ ] 能使用LangGraph编排复杂流程
- [ ] 能实现多Agent协作

### 项目完成
- [ ] 完成项目7：数据分析Agent
- [ ] 完成项目8：研究助手Agent
- [ ] 完成项目9：多Agent代码审查

### 实战经验
- [ ] 优化过Agent的推理效率
- [ ] 处理过工具调用失败的情况
- [ ] 设计过复杂的多Agent系统
- [ ] 实现过人类在环的机制

---

## 🔗 学习资源

### 必读文档
- [LangChain Agents](https://python.langchain.com/docs/modules/agents/)
- [LangGraph Tutorial](https://langchain-ai.github.io/langgraph/)
- [OpenAI Function Calling](https://platform.openai.com/docs/guides/function-calling)

### 推荐视频
- [DeepLearning.AI - AI Agents in LangGraph](https://www.deeplearning.ai/short-courses/ai-agents-in-langgraph/)
- [LangChain官方教程](https://www.youtube.com/@LangChain)

### 推荐阅读
- [ReAct论文](https://arxiv.org/abs/2210.03629)
- [LangGraph概念指南](https://langchain-ai.github.io/langgraph/concepts/)

---

## 💡 学习建议

### 第1周: ReAct与工具
1. 理解ReAct原理
2. 手写简单的ReAct循环
3. 实现3-5个自定义工具

### 第2周: LangChain Agent
1. 学习LangChain基础
2. 使用内置Agent类型
3. 完成项目7

### 第3周: 复杂Agent
1. 实现联网搜索
2. 处理多步任务
3. 完成项目8

### 第4-5周: LangGraph与多Agent
1. 学习LangGraph
2. 实现状态图
3. 完成项目9

---

## 🚨 常见问题

### Q: Agent经常出错怎么办？
A: 
1. 优化工具的`description`（最重要）
2. 降低temperature（提高稳定性）
3. 添加示例（Few-shot）
4. 使用更强的模型（gpt-4）

### Q: 如何控制Agent成本？
A: 
1. 限制最大迭代次数
2. 缓存常见工具调用结果
3. 使用轻量模型做规划，强模型做执行
4. 及早停止（Early stopping）

### Q: 多Agent如何通信？
A: 
1. **共享状态**: 使用LangGraph的State
2. **消息传递**: Agent之间发送消息
3. **中央协调**: Manager Agent协调

### Q: Agent vs RAG如何选择？
A: 
- **RAG**: 已知信息，快速检索
- **Agent**: 需要动态决策，工具调用
- **结合**: Agent + RAG（Agent可以调用RAG作为工具）

---

## 📈 进度追踪

在 `progress/week-7.md` 到 `progress/week-10.md` 中记录：
- Agent的推理过程
- 工具调用的成功率
- 优化前后的对比
- 复杂系统的设计图

---

**下一步**: 完成所有项目后，进入 `stage-4-production/` 学习工程化部署

