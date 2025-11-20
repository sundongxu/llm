# 第四阶段：生产级部署与LLMOps

## 🎯 学习目标

1. 构建完整的评估体系
2. 掌握LLMOps核心技术（监控、追踪、调试）
3. 学会本地模型部署
4. 理解生产环境的性能优化

**预计学习时间**: 7-8周  
**难度**: ⭐⭐⭐⭐⭐

---

## 🤔 为什么需要LLMOps？

### Demo vs Production的鸿沟

```
Demo阶段:
- 跑通了就行 ✅
- 偶尔出错没关系
- 不关心成本
- 自己能用就行

Production阶段:
- 必须稳定可靠 🔒
- 错误率<1%
- 成本可控
- 千人同时使用
- 可观测、可调试、可优化
```

**核心问题**: 你如何知道你的AI应用在生产环境中表现如何？

---

## 📚 核心概念

### 1. LLMOps全景图

```
┌────────────────────────────────────────────┐
│             LLMOps 体系                     │
├────────────────────────────────────────────┤
│                                             │
│  开发阶段                                   │
│  ├── Prompt版本管理                        │
│  ├── 本地测试                              │
│  └── 单元测试                              │
│                                             │
│  评估阶段                                   │
│  ├── 构建测试集（Golden Dataset）         │
│  ├── 自动化评估（Ragas/DeepEval）         │
│  ├── A/B测试                               │
│  └── 人工评审                              │
│                                             │
│  部署阶段                                   │
│  ├── 监控（Latency/Token/Cost）           │
│  ├── 日志（Structured Logging）           │
│  ├── 追踪（Tracing）                      │
│  └── 告警（Alerting）                     │
│                                             │
│  优化阶段                                   │
│  ├── 性能分析                              │
│  ├── 成本优化                              │
│  ├── Prompt迭代                            │
│  └── 模型选择                              │
│                                             │
└────────────────────────────────────────────┘
```

### 2. 评估体系

#### 为什么需要评估？

```
场景：你修改了Prompt

没有评估:
"感觉好像更好了？" 😕

有评估:
- 准确率: 85% → 92% ✅
- 平均延迟: 2.3s → 1.8s ✅
- 幻觉率: 15% → 5% ✅
- 成本: $0.05 → $0.04 ✅
```

#### 评估指标

| 维度 | 指标 | 说明 |
|------|------|------|
| **准确性** | Accuracy | 答案正确率 |
| **相关性** | Relevance | 答案与问题相关程度 |
| **完整性** | Completeness | 是否遗漏关键信息 |
| **真实性** | Faithfulness | 是否忠于检索到的文档 |
| **幻觉** | Hallucination | 是否编造不存在的信息 |
| **性能** | Latency | 响应时间 |
| **成本** | Cost | Token消耗 |

#### RAG特定评估指标

```python
# 使用Ragas评估
from ragas import evaluate
from ragas.metrics import (
    faithfulness,        # 忠实度：答案是否基于上下文
    answer_relevancy,    # 答案相关性
    context_precision,   # 上下文精确度：检索到的内容相关性
    context_recall,      # 上下文召回率：是否检索到所有相关内容
)

results = evaluate(
    dataset,
    metrics=[
        faithfulness,
        answer_relevancy,
        context_precision,
        context_recall,
    ]
)
```

### 3. 监控与追踪

#### 什么需要监控？

```
请求级别:
- 输入（用户问题）
- 输出（模型回答）
- Token数量（输入/输出）
- 延迟（各阶段耗时）
- 成本
- 错误信息

系统级别:
- QPS（每秒请求数）
- P50/P95/P99延迟
- 错误率
- Token消耗速率
- 日成本
```

#### LangSmith示例

```python
import os
os.environ["LANGCHAIN_TRACING_V2"] = "true"
os.environ["LANGCHAIN_API_KEY"] = "your-key"

# 你的代码自动被追踪
result = agent.run("问题")

# 在LangSmith UI查看：
# - 完整的执行流程
# - 每步的输入输出
# - Token消耗
# - 耗时分析
```

### 4. 本地模型部署

#### 为什么部署本地模型？

| 优势 | 劣势 |
|------|------|
| 💰 成本低（无API费用） | 🖥️ 需要GPU硬件 |
| 🔒 数据隐私（本地处理） | 🚀 推理速度较慢 |
| 🌐 无需联网 | 📦 模型体积大 |
| ⚙️ 完全可控 | 🔧 运维复杂度高 |

#### 推荐方案

**方案1: Ollama（最简单）**
```bash
# 安装Ollama
curl -fsSL https://ollama.ai/install.sh | sh

# 下载模型
ollama pull llama3:8b

# 运行
ollama run llama3:8b
```

**方案2: vLLM（最快）**
```python
from vllm import LLM

llm = LLM(model="meta-llama/Llama-3-8b")
outputs = llm.generate("写一首诗")
```

**方案3: LlamaCPP（最轻量）**
```python
from llama_cpp import Llama

llm = Llama(model_path="./models/llama-3-8b.gguf")
output = llm("写一首诗")
```

#### 模型量化

减少模型大小和内存占用：

| 量化格式 | 大小 | 质量 | 适用场景 |
|---------|------|------|----------|
| FP16 | 100% | 100% | GPU推理 |
| INT8 | 50% | 98% | 通用 |
| INT4 | 25% | 95% | 资源受限 |
| GGUF | 20-40% | 90-98% | CPU推理 |

---

## 🚀 实战项目

### 项目10: AI应用监控平台
**文件**: `project10_monitoring_system.py`

**功能**:
- ✅ 集成LangSmith追踪
- ✅ 实时监控Dashboard（Streamlit）
- ✅ 性能指标可视化
- ✅ 成本分析
- ✅ 告警系统

**Dashboard展示**:
- 实时QPS
- 延迟分布（P50/P95/P99）
- Token消耗趋势
- 成本统计
- 错误日志

**核心技能**:
- LangSmith API
- 数据可视化
- 实时监控
- 告警机制

**预计耗时**: 12-15小时

---

### 项目11: 本地模型部署与API封装
**文件**: `project11_local_model_api.py`

**功能**:
- ✅ 部署Ollama本地模型
- ✅ 封装为OpenAI兼容API
- ✅ 批处理优化
- ✅ 缓存机制
- ✅ 负载均衡（多模型）

**技术栈**:
- Ollama / vLLM
- FastAPI
- Redis缓存
- Nginx负载均衡

**性能目标**:
- 延迟 < 2秒
- 支持并发10+请求
- 成本 = 0（无API费用）

**核心技能**:
- 本地模型部署
- API开发
- 性能优化
- 缓存策略

**预计耗时**: 15-18小时

---

### 项目12: 生产级RAG应用
**文件**: `project12_production_rag/`

**这是一个综合项目，整合前面所有学到的技能**

**功能**:
- ✅ 完整的RAG流程
- ✅ 多种文档格式支持
- ✅ 高级检索（混合搜索+重排序）
- ✅ 完整的评估体系
- ✅ 监控与追踪
- ✅ Web界面（Streamlit/Gradio）
- ✅ RESTful API
- ✅ Docker部署

**架构**:
```
┌─────────────────────────────────────┐
│          Web UI (Streamlit)         │
├─────────────────────────────────────┤
│          API Layer (FastAPI)        │
├─────────────────────────────────────┤
│     ┌──────────┬──────────────┐    │
│     │   RAG    │   Monitoring │    │
│     │  Engine  │    System    │    │
│     └──────────┴──────────────┘    │
├─────────────────────────────────────┤
│  ┌──────────────┬────────────────┐ │
│  │ Vector Store │  LLM (API/本地)│ │
│  │  (Chroma)    │                 │ │
│  └──────────────┴────────────────┘ │
└─────────────────────────────────────┘
```

**核心技能**:
- 全栈开发
- 系统架构设计
- 性能优化
- 部署与运维

**预计耗时**: 30-40小时

---

## 📖 进阶技术

### 1. Prompt版本管理

```python
# prompt_registry.py
PROMPTS = {
    "v1.0": "你是一个助手...",
    "v1.1": "你是一个专业的助手...",  # 改进版
    "v2.0": "你是一个专业的、友好的助手...",  # 重大更新
}

def get_prompt(version="latest"):
    if version == "latest":
        version = max(PROMPTS.keys())
    return PROMPTS[version]

# A/B测试
def ab_test_prompts(question, versions=["v1.0", "v2.0"]):
    results = {}
    for v in versions:
        prompt = get_prompt(v)
        result = llm.query(prompt, question)
        results[v] = evaluate(result)
    return results
```

### 2. 缓存策略

```python
import hashlib
import redis

redis_client = redis.Redis()

def cached_llm_call(prompt, model="gpt-3.5-turbo"):
    # 生成缓存键
    cache_key = hashlib.md5(f"{model}:{prompt}".encode()).hexdigest()
    
    # 检查缓存
    cached = redis_client.get(cache_key)
    if cached:
        return json.loads(cached)
    
    # 调用API
    result = openai_call(prompt, model)
    
    # 存入缓存（1小时过期）
    redis_client.setex(cache_key, 3600, json.dumps(result))
    
    return result
```

### 3. 速率限制与重试

```python
from tenacity import retry, wait_exponential, stop_after_attempt
from ratelimit import limits, sleep_and_retry

# 限制：每分钟最多60次调用
@sleep_and_retry
@limits(calls=60, period=60)
@retry(wait=wait_exponential(min=1, max=60), stop=stop_after_attempt(3))
def robust_api_call(prompt):
    try:
        return client.chat.completions.create(...)
    except openai.RateLimitError:
        # 速率限制，等待后重试
        raise
    except openai.APIError as e:
        # API错误，记录日志
        logger.error(f"API Error: {e}")
        raise
```

### 4. 成本优化策略

```python
def cost_optimized_call(prompt, max_cost=0.01):
    # 1. 先用便宜模型
    cheap_result = call_llm(prompt, "gpt-3.5-turbo")
    cheap_cost = calculate_cost(cheap_result)
    
    # 2. 评估质量
    if evaluate_quality(cheap_result) > 0.8:
        return cheap_result  # 质量够好
    
    # 3. 质量不够，检查预算
    if cheap_cost + estimate_cost("gpt-4") > max_cost:
        return cheap_result  # 超预算，返回便宜版本
    
    # 4. 在预算内，用好模型
    return call_llm(prompt, "gpt-4")
```

### 5. 批处理优化

```python
def batch_process(questions, batch_size=10):
    """批量处理，提高吞吐量"""
    results = []
    
    for i in range(0, len(questions), batch_size):
        batch = questions[i:i+batch_size]
        
        # 并行调用
        with ThreadPoolExecutor(max_workers=batch_size) as executor:
            futures = [
                executor.submit(llm_call, q) 
                for q in batch
            ]
            batch_results = [f.result() for f in futures]
        
        results.extend(batch_results)
    
    return results
```

---

## ✅ 学习检查清单

### 理论理解
- [ ] 理解LLMOps的核心概念
- [ ] 知道如何构建评估体系
- [ ] 理解监控的关键指标
- [ ] 了解本地模型部署的优劣
- [ ] 掌握成本优化的策略

### 工具掌握
- [ ] 会使用Ragas评估RAG
- [ ] 会使用LangSmith追踪
- [ ] 会部署Ollama本地模型
- [ ] 会使用Redis做缓存
- [ ] 会用Docker部署应用

### 项目完成
- [ ] 完成项目10：监控系统
- [ ] 完成项目11：本地模型API
- [ ] 完成项目12：生产级RAG

### 实战经验
- [ ] 构建过Golden Dataset
- [ ] 做过A/B测试
- [ ] 优化过API成本
- [ ] 部署过生产环境
- [ ] 处理过性能瓶颈

---

## 🔗 学习资源

### 必读文档
- [LangSmith文档](https://docs.smith.langchain.com/)
- [Ragas文档](https://docs.ragas.io/)
- [Ollama文档](https://ollama.ai/docs)
- [vLLM文档](https://docs.vllm.ai/)

### 推荐阅读
- [LLMOps最佳实践](https://www.databricks.com/glossary/llmops)
- [AI应用监控指南](https://www.langchain.com/langsmith)

### 工具
```bash
# 监控与追踪
pip install langsmith langfuse

# 评估
pip install ragas deepeval

# 本地部署
# Ollama: https://ollama.ai/
pip install vllm llama-cpp-python

# Web框架
pip install fastapi streamlit gradio

# 其他
pip install redis docker
```

---

## 💡 学习建议

### 第1-2周: 评估体系
1. 学习Ragas
2. 构建Golden Dataset
3. 实现自动化评估

### 第3-4周: 监控系统
1. 集成LangSmith
2. 完成项目10
3. 搭建Dashboard

### 第5-6周: 本地部署
1. 部署Ollama
2. 完成项目11
3. 性能对比测试

### 第7-8周: 综合项目
1. 设计架构
2. 完成项目12
3. 部署到生产环境

---

## 🚨 常见问题

### Q: 如何选择监控工具？
A: 
- **LangSmith**: 功能最全，与LangChain集成好（推荐）
- **Langfuse**: 开源免费，可自托管
- **自建**: 灵活，但开发成本高

### Q: 本地模型性能够用吗？
A: 
- **Llama 3 8B**: 接近gpt-3.5-turbo
- **Llama 3 70B**: 接近gpt-4
- 需要：8B用16GB显存，70B用80GB显存

### Q: 如何控制生产环境成本？
A: 
1. 使用缓存（Redis）
2. 优先用便宜模型
3. 限制max_tokens
4. 批处理请求
5. 监控异常高频用户

### Q: Docker部署注意事项？
A: 
```dockerfile
# 注意GPU支持
FROM nvidia/cuda:11.8.0-runtime-ubuntu22.04

# 固定依赖版本
RUN pip install openai==1.3.0

# 健康检查
HEALTHCHECK CMD curl -f http://localhost:8000/health
```

---

## 🏆 阶段性成果

完成第四阶段后，你应该能够：

### 技能成果
- ✅ 独立开发生产级AI应用
- ✅ 构建完整的评估和监控体系
- ✅ 部署和运维AI服务
- ✅ 优化性能和成本

### 项目作品集
- ✅ 3个阶段性项目
- ✅ 1个完整的生产级项目
- ✅ 监控Dashboard截图
- ✅ 性能优化报告

### 职业准备
- ✅ 简历可写："生产级AI应用开发经验"
- ✅ 面试能答：系统设计、性能优化
- ✅ 作品能展示：完整可运行的项目

---

## 🎓 毕业项目建议

选择一个垂直领域，做一个完整的AI应用：

### 推荐方向
1. **企业知识库助手**（文档问答）
2. **代码助手**（代码理解与生成）
3. **客服机器人**（多轮对话+工具调用）
4. **内容创作助手**（研究+写作）
5. **数据分析助手**（SQL+可视化）

### 完整度要求
- 前端界面（Streamlit/Gradio）
- 后端API（FastAPI）
- 数据库（PostgreSQL + pgvector）
- 监控系统（LangSmith）
- Docker部署
- 完整文档

---

**恭喜你完成了整个学习路线！** 🎉

现在你已经是一名**AI应用工程师**了。接下来：
1. 完善你的GitHub项目
2. 写技术博客分享经验
3. 参与开源社区贡献
4. 或者开始找工作/创业！

**学习永无止境，保持好奇心！** 🚀

