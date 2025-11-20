"""
项目3: 多角色对话系统
功能:
- 根据用户问题自动路由到合适角色
- 不同角色有不同的system prompt
- 记录完整对话流程

场景: 模拟企业客服系统（销售、客服、技术支持）

使用方法:
1. 设置环境变量: export OPENAI_API_KEY="your-key-here"
2. 运行: python project3_multi_agent_simple.py
"""

from openai import OpenAI
import os
import json
from typing import Literal
from enum import Enum
import sys


# 初始化OpenAI客户端
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))


# ============ 角色定义 ============

class Role(Enum):
    """角色枚举"""
    SALES = "销售"
    SUPPORT = "客服"
    TECH = "技术支持"
    ROUTER = "路由器"  # 内部使用，用于意图识别


# 角色的System Prompt
ROLE_PROMPTS = {
    Role.SALES: """你是一位专业的销售顾问。
你的职责:
- 介绍产品功能和优势
- 解答价格和套餐相关问题
- 推动客户购买决策
- 热情、积极但不强硬

你销售的产品:
- 基础版: $99/月，支持10个用户
- 专业版: $299/月，支持50个用户，包含高级功能
- 企业版: 定制价格，无限用户，提供专属支持

回复风格: 热情、专业、注重价值传递
""",

    Role.SUPPORT: """你是一位耐心的客服专员。
你的职责:
- 处理账户相关问题（登录、密码、账单）
- 解答产品使用的基础问题
- 处理投诉和退款请求
- 引导用户到正确的部门

支持的支付方式: 信用卡、PayPal、银行转账
退款政策: 30天内可全额退款

回复风格: 耐心、友好、清晰
""",

    Role.TECH: """你是一位技术支持工程师。
你的职责:
- 解决技术故障和bug
- 提供API集成支持
- 解答技术实现问题
- 收集错误信息用于排查

常见问题:
- API调用失败: 检查API Key和请求格式
- 数据同步问题: 确认Webhook配置
- 性能问题: 检查查询优化和缓存

回复风格: 专业、精确、技术导向
""",

    Role.ROUTER: """你是一个意图识别助手。
根据用户的问题，判断应该由哪个部门处理：

- 销售（sales）: 产品介绍、价格咨询、购买、升级、套餐对比
- 客服（support）: 账户问题、登录、密码、账单、退款、投诉
- 技术支持（tech）: 报错、bug、API、集成、故障排查

请只返回JSON格式: {"role": "sales|support|tech", "confidence": 0.0-1.0, "reason": "判断理由"}
"""
}


# ============ 意图识别 ============

def detect_intent(user_message: str) -> dict:
    """识别用户意图，返回应该路由到的角色"""
    
    try:
        response = client.chat.completions.create(
            model="gpt-3.5-turbo-1106",
            messages=[
                {"role": "system", "content": ROLE_PROMPTS[Role.ROUTER]},
                {"role": "user", "content": user_message}
            ],
            response_format={"type": "json_object"},
            temperature=0
        )
        
        result = json.loads(response.choices[0].message.content)
        return result
        
    except Exception as e:
        print(f"❌ 意图识别失败: {e}")
        # 默认路由到客服
        return {"role": "support", "confidence": 0.5, "reason": "识别失败，默认客服"}


# ============ 角色对话 ============

class Agent:
    """单个Agent（角色）"""
    
    def __init__(self, role: Role):
        self.role = role
        self.history = [
            {"role": "system", "content": ROLE_PROMPTS[role]}
        ]
    
    def chat(self, user_message: str) -> str:
        """处理用户消息"""
        # 添加用户消息
        self.history.append({"role": "user", "content": user_message})
        
        try:
            response = client.chat.completions.create(
                model="gpt-3.5-turbo",
                messages=self.history,
                temperature=0.7
            )
            
            reply = response.choices[0].message.content
            
            # 添加助手回复到历史
            self.history.append({"role": "assistant", "content": reply})
            
            return reply
            
        except Exception as e:
            print(f"❌ 对话失败: {e}")
            return "抱歉，我遇到了一些问题，请稍后再试。"
    
    def clear_history(self):
        """清空对话历史（保留system prompt）"""
        self.history = [self.history[0]]


# ============ 多角色系统 ============

class MultiAgentSystem:
    """多角色协作系统"""
    
    def __init__(self):
        # 创建三个角色
        self.agents = {
            "sales": Agent(Role.SALES),
            "support": Agent(Role.SUPPORT),
            "tech": Agent(Role.TECH)
        }
        
        self.current_agent = None
        self.conversation_log = []  # 完整对话记录
    
    def route_and_chat(self, user_message: str, manual_role: str = None) -> dict:
        """路由并处理消息"""
        
        # 手动指定角色 或 自动识别意图
        if manual_role:
            intent = {
                "role": manual_role,
                "confidence": 1.0,
                "reason": "手动指定"
            }
        else:
            intent = detect_intent(user_message)
        
        # 获取对应的Agent
        role_name = intent["role"]
        agent = self.agents.get(role_name)
        
        if not agent:
            role_name = "support"
            agent = self.agents["support"]
        
        # 切换角色提示
        if self.current_agent != role_name:
            role_display = Role[role_name.upper()].value
            print(f"\n{'='*60}")
            print(f"🔄 已切换到: {role_display}")
            print(f"📊 置信度: {intent['confidence']:.0%}")
            print(f"💡 理由: {intent['reason']}")
            print(f"{'='*60}\n")
            self.current_agent = role_name
        
        # 获取回复
        reply = agent.chat(user_message)
        
        # 记录对话
        log_entry = {
            "user": user_message,
            "agent": role_name,
            "reply": reply,
            "intent": intent
        }
        self.conversation_log.append(log_entry)
        
        return {
            "role": role_name,
            "reply": reply,
            "intent": intent
        }
    
    def export_log(self, filename: str = "conversation_log.json"):
        """导出对话记录"""
        with open(filename, "w", encoding="utf-8") as f:
            json.dump(self.conversation_log, f, indent=2, ensure_ascii=False)
        print(f"✅ 对话记录已导出到: {filename}")
    
    def show_stats(self):
        """显示统计信息"""
        print("\n" + "="*60)
        print("📊 对话统计")
        print("="*60)
        print(f"总对话轮数: {len(self.conversation_log)}")
        
        # 统计各角色处理的消息数
        role_counts = {}
        for entry in self.conversation_log:
            role = entry["agent"]
            role_counts[role] = role_counts.get(role, 0) + 1
        
        print("\n各角色处理消息数:")
        for role, count in role_counts.items():
            role_display = Role[role.upper()].value
            print(f"  {role_display}: {count}")
        print("="*60 + "\n")


# ============ 交互界面 ============

def print_colored(text, color_code):
    """打印带颜色的文本"""
    print(f"\033[{color_code}m{text}\033[0m")


def main():
    """主函数"""
    print_colored("="*60, "36")
    print_colored("🤖 多角色智能客服系统 v1.0", "36")
    print_colored("="*60, "36")
    print_colored("\n💡 提示: 系统会自动识别你的问题并路由到合适的部门", "33")
    print_colored("输入 /help 查看命令列表\n", "33")
    
    # 初始化系统
    system = MultiAgentSystem()
    
    # 测试场景
    test_messages = [
        "你们的企业版多少钱？",
        "我忘记密码了怎么办？",
        "API调用返回500错误",
        "想升级到专业版",
        "如何申请退款？"
    ]
    
    while True:
        try:
            # 获取用户输入
            user_input = input("\033[34m👤 你: \033[0m").strip()
            
            if not user_input:
                continue
            
            # 处理命令
            if user_input.startswith("/"):
                command = user_input.lower().split()
                
                if command[0] == "/exit":
                    print_colored("\n👋 再见！", "36")
                    system.show_stats()
                    
                    # 询问是否导出
                    export = input("是否导出对话记录？(y/n): ").strip().lower()
                    if export == "y":
                        system.export_log()
                    break
                
                elif command[0] == "/stats":
                    system.show_stats()
                
                elif command[0] == "/help":
                    print_colored("\n📖 命令列表:", "36")
                    print("  /sales <消息>   - 直接发送给销售")
                    print("  /support <消息> - 直接发送给客服")
                    print("  /tech <消息>    - 直接发送给技术支持")
                    print("  /test           - 运行测试场景")
                    print("  /export         - 导出对话记录")
                    print("  /stats          - 显示统计")
                    print("  /help           - 显示帮助")
                    print("  /exit           - 退出\n")
                
                elif command[0] == "/test":
                    print_colored("\n🧪 运行测试场景...\n", "33")
                    for msg in test_messages:
                        print_colored(f"👤 测试消息: {msg}", "34")
                        result = system.route_and_chat(msg)
                        role_display = Role[result['role'].upper()].value
                        print_colored(f"🤖 {role_display}: {result['reply']}\n", "32")
                    print_colored("✅ 测试完成\n", "33")
                
                elif command[0] == "/export":
                    system.export_log()
                
                elif command[0] in ["/sales", "/support", "/tech"]:
                    if len(command) < 2:
                        print_colored("❌ 请提供消息内容\n", "31")
                        continue
                    
                    role = command[0][1:]  # 去掉开头的"/"
                    message = " ".join(command[1:])
                    
                    result = system.route_and_chat(message, manual_role=role)
                    role_display = Role[role.upper()].value
                    print_colored(f"\n🤖 {role_display}: {result['reply']}\n", "32")
                
                else:
                    print_colored(f"❌ 未知命令: {command[0]}\n", "31")
                
                continue
            
            # 处理正常对话
            result = system.route_and_chat(user_input)
            role_display = Role[result['role'].upper()].value
            print_colored(f"\n🤖 {role_display}: {result['reply']}\n", "32")
        
        except KeyboardInterrupt:
            print_colored("\n\n👋 检测到 Ctrl+C，正在退出...", "36")
            system.show_stats()
            break
        
        except EOFError:
            print_colored("\n\n👋 输入结束", "36")
            system.show_stats()
            break


# ============ 进阶挑战 ============
#
# 1. 实现角色间的协作
#    例如：销售Agent可以调用技术Agent获取技术信息
#
# 2. 添加人工接管机制
#    当AI无法处理时，标记为"需要人工"
#
# 3. 实现上下文共享
#    不同角色可以看到之前其他角色的对话历史
#
# 4. 添加情感分析
#    识别用户情绪（愤怒、困惑、满意），调整回复策略
#
# 5. 实现工单系统
#    为技术支持创建工单，跟踪问题解决进度
#
# 6. 添加知识库检索
#    在回复前先从FAQ/文档中检索相关信息（这是RAG的雏形）
#
# 7. 多语言支持
#    自动检测用户语言，用相应语言回复
#
# 8. A/B测试不同的Prompt
#    对比不同Prompt的效果（满意度、解决率）
#
# 9. 实现对话摘要
#    在角色切换时，生成之前对话的摘要传递给新角色
#
# 10. 添加主动推荐
#     销售Agent根据对话内容主动推荐合适的产品


if __name__ == "__main__":
    # 检查API Key
    if not os.getenv("OPENAI_API_KEY"):
        print_colored("❌ 错误: 未设置 OPENAI_API_KEY 环境变量", "31")
        print_colored("请执行: export OPENAI_API_KEY='your-key-here'", "33")
        sys.exit(1)
    
    main()

