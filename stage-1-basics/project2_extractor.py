"""
项目2: 智能信息提取器
功能:
- 从非结构化文本提取结构化信息
- 输出标准JSON格式
- 支持批量处理
- 数据验证

使用方法:
1. 设置环境变量: export OPENAI_API_KEY="your-key-here"
2. 运行: python project2_extractor.py
"""

from openai import OpenAI
import os
import json
from typing import Dict, List, Optional
from pydantic import BaseModel, Field, ValidationError
import sys


# 初始化OpenAI客户端
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))


# ============ 方法1: JSON Mode ============

def extract_with_json_mode(text: str) -> Optional[Dict]:
    """使用JSON Mode提取信息"""
    
    system_prompt = """你是一个专业的信息提取助手。
从用户提供的新闻文本中提取以下信息，并以JSON格式输出：

{
    "date": "事件日期 (YYYY-MM-DD格式)",
    "company": "公司名称",
    "person": "相关人物",
    "position": "人物职位",
    "location": "地点",
    "event": "事件描述",
    "product": "产品名称（如果有）",
    "price": "价格数字（如果有）",
    "currency": "货币单位（如果有）"
}

规则:
- 如果某个字段无法从文本中提取，设置为null
- 日期必须转换为YYYY-MM-DD格式
- 价格只保留数字，不含货币符号
- 所有字段名必须与上述Schema完全一致
"""
    
    try:
        response = client.chat.completions.create(
            model="gpt-3.5-turbo-1106",  # 支持JSON Mode的模型
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": text}
            ],
            response_format={"type": "json_object"},  # 启用JSON Mode
            temperature=0  # 使用0以获得最一致的输出
        )
        
        result = json.loads(response.choices[0].message.content)
        return result
        
    except Exception as e:
        print(f"❌ JSON Mode提取失败: {e}")
        return None


# ============ 方法2: Function Calling ============

def extract_with_function_calling(text: str) -> Optional[Dict]:
    """使用Function Calling提取信息"""
    
    # 定义函数Schema
    tools = [{
        "type": "function",
        "function": {
            "name": "extract_news_info",
            "description": "从新闻文本中提取结构化信息",
            "parameters": {
                "type": "object",
                "properties": {
                    "date": {
                        "type": "string",
                        "description": "事件日期，格式为YYYY-MM-DD"
                    },
                    "company": {
                        "type": "string",
                        "description": "公司名称"
                    },
                    "person": {
                        "type": "string",
                        "description": "相关人物姓名"
                    },
                    "position": {
                        "type": "string",
                        "description": "人物职位"
                    },
                    "location": {
                        "type": "string",
                        "description": "事件发生地点"
                    },
                    "event": {
                        "type": "string",
                        "description": "事件描述"
                    },
                    "product": {
                        "type": "string",
                        "description": "产品名称"
                    },
                    "price": {
                        "type": "number",
                        "description": "价格（数字）"
                    },
                    "currency": {
                        "type": "string",
                        "description": "货币单位"
                    }
                },
                "required": ["date", "event"]  # 必需字段
            }
        }
    }]
    
    try:
        response = client.chat.completions.create(
            model="gpt-3.5-turbo",
            messages=[
                {"role": "system", "content": "你是一个信息提取助手"},
                {"role": "user", "content": f"请从以下文本中提取信息：\n\n{text}"}
            ],
            tools=tools,
            tool_choice={"type": "function", "function": {"name": "extract_news_info"}}
        )
        
        # 获取函数调用结果
        tool_call = response.choices[0].message.tool_calls[0]
        result = json.loads(tool_call.function.arguments)
        return result
        
    except Exception as e:
        print(f"❌ Function Calling提取失败: {e}")
        return None


# ============ 方法3: Pydantic + Structured Output ============

class NewsInfo(BaseModel):
    """新闻信息的数据模型"""
    date: Optional[str] = Field(None, description="事件日期，格式YYYY-MM-DD")
    company: Optional[str] = Field(None, description="公司名称")
    person: Optional[str] = Field(None, description="相关人物")
    position: Optional[str] = Field(None, description="人物职位")
    location: Optional[str] = Field(None, description="地点")
    event: str = Field(..., description="事件描述")
    product: Optional[str] = Field(None, description="产品名称")
    price: Optional[float] = Field(None, description="价格")
    currency: Optional[str] = Field(None, description="货币单位")


def extract_with_pydantic(text: str) -> Optional[NewsInfo]:
    """使用Pydantic进行提取和验证"""
    
    # 先用JSON Mode提取
    raw_data = extract_with_json_mode(text)
    
    if not raw_data:
        return None
    
    # 用Pydantic验证和清洗数据
    try:
        validated_data = NewsInfo(**raw_data)
        return validated_data
    except ValidationError as e:
        print(f"❌ 数据验证失败: {e}")
        return None


# ============ 批量处理 ============

def batch_extract(texts: List[str], method: str = "json_mode") -> List[Dict]:
    """批量提取信息"""
    results = []
    
    for i, text in enumerate(texts, 1):
        print(f"\n{'='*60}")
        print(f"正在处理第 {i}/{len(texts)} 条...")
        print(f"{'='*60}")
        print(f"原文: {text[:100]}...")
        
        if method == "json_mode":
            result = extract_with_json_mode(text)
        elif method == "function_calling":
            result = extract_with_function_calling(text)
        elif method == "pydantic":
            result = extract_with_pydantic(text)
            if result:
                result = result.model_dump()
        else:
            print(f"❌ 未知方法: {method}")
            continue
        
        if result:
            print(f"\n✅ 提取结果:")
            print(json.dumps(result, indent=2, ensure_ascii=False))
            results.append(result)
        else:
            print(f"❌ 提取失败")
        
    return results


# ============ 测试数据 ============

TEST_TEXTS = [
    """
    2024年3月15日，苹果公司CEO蒂姆·库克在加州库比蒂诺举行的春季发布会上宣布，
    新款iPad Pro将于下月上市，起售价为999美元。
    """,
    
    """
    北京时间2024年2月1日，特斯拉宣布其CEO埃隆·马斯克将在上海超级工厂
    举行Model 3降价促销活动，新价格为23.99万元人民币。
    """,
    
    """
    微软公司于2024年1月10日在华盛顿雷德蒙德总部召开发布会，
    CEO萨提亚·纳德拉展示了最新的Windows 12操作系统。
    """,
    
    """
    昨天，OpenAI在旧金山宣布了GPT-5的发布计划，
    CEO Sam Altman表示这将是一个革命性的进步。
    """
]


# ============ 对比分析 ============

def compare_methods(text: str):
    """对比三种方法的效果"""
    print("\n" + "="*60)
    print("对比三种提取方法")
    print("="*60)
    print(f"\n原文:\n{text}\n")
    
    # 方法1
    print("\n【方法1: JSON Mode】")
    result1 = extract_with_json_mode(text)
    if result1:
        print(json.dumps(result1, indent=2, ensure_ascii=False))
    
    # 方法2
    print("\n【方法2: Function Calling】")
    result2 = extract_with_function_calling(text)
    if result2:
        print(json.dumps(result2, indent=2, ensure_ascii=False))
    
    # 方法3
    print("\n【方法3: Pydantic验证】")
    result3 = extract_with_pydantic(text)
    if result3:
        print(json.dumps(result3.model_dump(), indent=2, ensure_ascii=False))
    
    print("\n" + "="*60)
    print("对比总结:")
    print("- JSON Mode: 最简单，但需要在Prompt中详细描述格式")
    print("- Function Calling: 更结构化，模型理解更准确")
    print("- Pydantic: 最严格，有类型验证和默认值")
    print("="*60)


# ============ 主程序 ============

def main():
    """主函数"""
    print("="*60)
    print("🔍 智能信息提取器 v1.0")
    print("="*60)
    
    while True:
        print("\n请选择功能:")
        print("1. 单条提取（JSON Mode）")
        print("2. 单条提取（Function Calling）")
        print("3. 单条提取（Pydantic验证）")
        print("4. 批量提取测试数据")
        print("5. 对比三种方法")
        print("0. 退出")
        
        choice = input("\n请输入选项 (0-5): ").strip()
        
        if choice == "0":
            print("\n👋 再见!")
            break
            
        elif choice in ["1", "2", "3"]:
            text = input("\n请输入要提取的文本（或直接回车使用示例文本）:\n").strip()
            
            if not text:
                text = TEST_TEXTS[0]
                print(f"\n使用示例文本: {text[:50]}...")
            
            if choice == "1":
                result = extract_with_json_mode(text)
            elif choice == "2":
                result = extract_with_function_calling(text)
            else:
                result = extract_with_pydantic(text)
                if result:
                    result = result.model_dump()
            
            if result:
                print("\n✅ 提取结果:")
                print(json.dumps(result, indent=2, ensure_ascii=False))
            
        elif choice == "4":
            method = input("\n选择方法 (json_mode/function_calling/pydantic): ").strip()
            results = batch_extract(TEST_TEXTS, method)
            print(f"\n✅ 成功提取 {len(results)}/{len(TEST_TEXTS)} 条")
            
        elif choice == "5":
            compare_methods(TEST_TEXTS[0])
            
        else:
            print("❌ 无效选项")


# ============ 进阶挑战 ============
# 
# 1. 添加更多字段类型的支持
#    - 日期解析（支持多种日期格式）
#    - 金额解析（支持"100万"这种表达）
#    - 列表字段（如多个产品、多个人物）
#
# 2. 实现自动字段检测
#    根据文本内容自动确定需要提取哪些字段
#
# 3. 添加置信度评分
#    对每个提取的字段给出置信度
#
# 4. 支持更多数据源
#    - PDF文件提取
#    - 网页爬取并提取
#    - 图片OCR后提取
#
# 5. 构建评估系统
#    准备标注数据集，计算准确率、召回率
#
# 6. 添加错误恢复机制
#    当提取失败时，尝试简化文本或改写Prompt
#
# 7. 实现流式提取
#    边生成JSON边解析（处理超长文本）


if __name__ == "__main__":
    # 检查API Key
    if not os.getenv("OPENAI_API_KEY"):
        print("❌ 错误: 未设置 OPENAI_API_KEY 环境变量")
        print("请执行: export OPENAI_API_KEY='your-key-here'")
        sys.exit(1)
    
    main()

