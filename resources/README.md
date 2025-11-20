# AI应用工程师学习路线图

> 适合工程背景程序员的AI应用开发实战指南

## 🎯 学习理念

**核心原则**：从底层到框架，从手动到自动，从理解到应用

- ✅ 先手写原生API，理解本质
- ✅ 再使用框架，提升效率
- ✅ 不追求算法理论，专注工程落地
- ✅ 每个阶段都有可运行的项目

---

## 📊 学习路线总览

```
入门期（1-2周）     进阶期（3-4周）      高级期（5-8周）
    ↓                  ↓                   ↓
  API基础          RAG开发            Agent开发
    ↓                  ↓                   ↓
 提示词工程        向量数据库          工具调用
    ↓                  ↓                   ↓
 结构化输出        检索增强          LLMOps工程化
```

---

## 🚀 第一阶段：基础建设（1-2周）

### 目标
理解LLM的输入输出机制，学会用代码控制模型行为

### 核心知识点
1. **OpenAI API 基础**
   - Message角色系统（system/user/assistant）
   - 参数调优（temperature/top_p/max_tokens）
   - 流式输出（Streaming）
   - Token计算与成本控制

2. **提示词工程（Prompt Engineering）**
   - Zero-shot vs Few-shot
   - 思维链（Chain of Thought）
   - 角色设定与约束
   - 防注入攻击

3. **结构化输出**
   - JSON Mode
   - Function Calling
   - 数据验证（Pydantic）

### 实战项目
- **项目1**: 命令行聊天机器人（支持上下文记忆）
- **项目2**: 文本信息提取器（非结构化→JSON）
- **项目3**: 多角色对话系统（模拟客服场景）

### 学习资源
- 📖 [OpenAI官方文档](https://platform.openai.com/docs/api-reference)
- 📖 [Prompt Engineering Guide](https://www.promptingguide.ai/)
- 🎥 DeepLearning.AI - ChatGPT Prompt Engineering

### 评估标准
- [ ] 能用Python原生代码调用API
- [ ] 理解temperature等参数对输出的影响
- [ ] 能设计Prompt让模型输出标准JSON
- [ ] 能手动维护对话历史实现多轮对话

---

## 🔥 第二阶段：RAG开发（3-4周）

### 目标
解决模型幻觉和知识过时问题，构建基于私有知识库的问答系统

### 核心知识点
1. **向量与Embeddings**
   - 文本向量化原理
   - 余弦相似度计算
   - Embedding模型选择（OpenAI/开源）

2. **向量数据库**
   - Chroma（本地开发）
   - Pinecone（云端生产）
   - pgvector（PostgreSQL扩展）

3. **RAG流程**
   - 文档分块（Chunking Strategy）
   - 检索（Retrieval）
   - 重排序（Re-ranking）
   - 上下文组装（Context Assembly）

4. **高级技术**
   - 混合检索（Hybrid Search）
   - 父文档检索（Parent Document Retrieval）
   - 查询改写（Query Rewriting）

### 实战项目
- **项目4**: 个人知识库助手（导入Markdown笔记）
- **项目5**: 企业文档问答系统（支持PDF/Word）
- **项目6**: 代码库助手（理解你的代码仓库）

### 学习资源
- 📖 [Pinecone Learning Center](https://www.pinecone.io/learn/)
- 📖 [LlamaIndex文档](https://docs.llamaindex.ai/)
- 🎥 DeepLearning.AI - Building RAG Applications

### 评估标准
- [ ] 理解Embedding的数学本质
- [ ] 能手动实现完整RAG流程（不依赖框架）
- [ ] 知道如何优化检索效果（分块策略/检索参数）
- [ ] 能评估RAG系统的效果（准确率/召回率）

---

## 💡 第三阶段：Agent开发（5-6周）

### 目标
让AI从"回答问题"进化到"执行任务"

### 核心知识点
1. **工具调用（Tool Use）**
   - Function Calling机制
   - 工具描述与Schema设计
   - 错误处理与重试

2. **Agent架构**
   - ReAct模式（Reasoning + Acting）
   - 计划与执行（Plan-and-Execute）
   - 反思与自我纠错（Reflection）

3. **多Agent协作**
   - 角色分工（Researcher/Coder/Reviewer）
   - 消息传递机制
   - 状态管理

4. **框架使用**
   - LangChain基础
   - LangGraph（状态图编排）
   - AutoGen（多Agent框架）

### 实战项目
- **项目7**: 数据分析Agent（自动生成SQL/可视化）
- **项目8**: 研究助手Agent（联网搜索+总结报告）
- **项目9**: 代码审查Agent（多Agent协作）

### 学习资源
- 📖 [LangChain文档](https://python.langchain.com/)
- 📖 [LangGraph教程](https://langchain-ai.github.io/langgraph/)
- 🎥 DeepLearning.AI - AI Agents in LangGraph

### 评估标准
- [ ] 能实现自定义工具供Agent调用
- [ ] 理解ReAct循环的执行逻辑
- [ ] 能用LangGraph编排复杂的Agent流程
- [ ] 能设计多Agent协作完成复杂任务

---

## 🏗️ 第四阶段：工程化与部署（7-8周）

### 目标
从Demo到Production，构建可维护、可监控的AI应用

### 核心知识点
1. **LLMOps**
   - Prompt版本管理
   - A/B测试
   - 性能监控（延迟/Token消耗）
   - 日志与Tracing（LangSmith/Langfuse）

2. **评估体系**
   - 构建测试集（Golden Dataset）
   - 自动化评估（Ragas/DeepEval）
   - 人工评估流程

3. **本地模型部署**
   - Ollama使用
   - vLLM推理加速
   - 模型量化（GGUF/AWQ）

4. **生产环境考虑**
   - 速率限制与重试
   - 缓存策略
   - 成本优化
   - 安全与合规

### 实战项目
- **项目10**: AI应用监控平台（集成LangSmith）
- **项目11**: 本地模型部署（Ollama + API服务）
- **项目12**: 完整的生产级RAG应用

### 学习资源
- 📖 [LangSmith文档](https://docs.smith.langchain.com/)
- 📖 [Ollama文档](https://ollama.ai/)
- 📖 [vLLM文档](https://docs.vllm.ai/)

### 评估标准
- [ ] 能搭建完整的评估体系
- [ ] 能部署本地开源模型
- [ ] 理解生产环境的性能优化策略
- [ ] 能监控和诊断AI应用问题

---

## 🎓 第五阶段：进阶主题（选修）

### 微调（Fine-tuning）
- 何时需要微调 vs RAG
- LoRA原理与实践
- 数据集构建

### 多模态应用
- 图像理解（Vision）
- 语音识别与合成（Whisper/TTS）
- 视频处理

### 特定领域
- 代码生成与辅助
- 自动化运维
- 金融/法律等垂直领域

---

## 📋 学习建议

### 时间分配
- 每天2-3小时，周末4-6小时
- 理论学习30% + 动手实践70%
- 每周至少完成1个项目

### 学习方法
1. **不要跳步**：先理解底层再用框架
2. **必须动手**：看100遍不如写1遍
3. **记录总结**：每个项目写技术博客
4. **加入社区**：GitHub/Discord/Reddit

### 避免的坑
- ❌ 一上来就用LangChain（会变成API调用工程师）
- ❌ 只看不练（AI开发是实践驱动的）
- ❌ 追求完美（先跑通，再优化）
- ❌ 孤军奋战（加入AI开发者社区）

---

## 📦 环境准备

### 必需工具
```bash
# Python环境（推荐3.10+）
python --version

# 包管理
pip install openai langchain chromadb

# API密钥
export OPENAI_API_KEY="your-key-here"
```

### 推荐工具
- IDE: Cursor / VS Code + Copilot
- API测试: Postman / HTTPie
- 向量数据库: Chroma（开发）/ Pinecone（生产）
- 监控: LangSmith / Langfuse

---

## 🎯 学习路径选择

### 快速就业路线（2个月）
第一阶段 → 第二阶段 → 找工作（RAG工程师岗位）

### 全栈AI工程师（3-4个月）
第一阶段 → 第二阶段 → 第三阶段 → 第四阶段

### 深度专家路线（6个月+）
完整学习 + 第五阶段选修 + 开源贡献

---

## 📈 学习进度追踪

在 `progress/` 目录下记录你的学习进度：
- `week-1.md` - 第一周学习笔记
- `week-2.md` - 第二周学习笔记
- ...

---

## 🤝 获取帮助

- **GitHub Issues**: 提问题/分享经验
- **Discord社区**: [LangChain Discord](https://discord.gg/langchain)
- **技术博客**: 关注AI Engineering相关博客

---

## 📚 推荐书籍

1. **《Build a Large Language Model (From Scratch)》** - Sebastian Raschka
2. **《Designing Large Language Model Applications》** - O'Reilly
3. **《Prompt Engineering for Generative AI》** - O'Reilly

---

**记住**：AI应用工程的本质还是软件工程。Prompt是新的SQL，Embedding是新的索引，Agent是新的微服务编排。你的工程背景是你最大的优势！

现在就开始第一个项目吧 → `stage-1-basics/`

