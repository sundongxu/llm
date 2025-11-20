"""
项目1: 命令行聊天机器人
功能:
- 支持多轮对话（维护上下文）
- 流式输出（打字机效果）
- 显示Token消耗
- 支持清空历史
- 优雅退出

使用方法:
1. 设置环境变量: export OPENAI_API_KEY="your-key-here"
2. 运行: python project1_chatbot.py
3. 输入 /clear 清空历史
4. 输入 /exit 退出程序
"""

from openai import OpenAI
import os
import sys

# 初始化OpenAI客户端
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

# 系统提示词 - 定义AI的角色和行为
SYSTEM_PROMPT = """你是一个友好、专业的AI助手。
你的特点:
- 回答简洁明了，不啰嗦
- 对技术问题有深入理解
- 当不确定时，会诚实地说"我不确定"
- 善于用例子解释复杂概念
"""

# 对话历史
messages = [
    {"role": "system", "content": SYSTEM_PROMPT}
]

# Token统计
total_tokens_used = 0


def print_colored(text, color_code):
    """打印带颜色的文本"""
    print(f"\033[{color_code}m{text}\033[0m")


def chat(user_input):
    """处理用户输入并返回AI回复"""
    global total_tokens_used
    
    # 添加用户消息到历史
    messages.append({"role": "user", "content": user_input})
    
    try:
        # 调用OpenAI API（流式）
        stream = client.chat.completions.create(
            model="gpt-3.5-turbo",  # 可以改为gpt-4
            messages=messages,
            temperature=0.7,  # 控制创意性: 0=精确, 2=随机
            stream=True  # 启用流式输出
        )
        
        print_colored("\n🤖 AI: ", "32")  # 绿色
        
        # 收集完整回复
        full_response = ""
        
        # 逐块打印（打字机效果）
        for chunk in stream:
            if chunk.choices[0].delta.content:
                content = chunk.choices[0].delta.content
                print(content, end="", flush=True)
                full_response += content
        
        print("\n")  # 换行
        
        # 将AI回复添加到历史
        messages.append({"role": "assistant", "content": full_response})
        
        # 获取Token使用情况（注意：流式模式下需要单独调用）
        # 这里简单估算，实际应该用tiktoken库精确计算
        estimated_tokens = len(user_input) // 4 + len(full_response) // 4
        total_tokens_used += estimated_tokens
        
        return full_response
        
    except Exception as e:
        print_colored(f"\n❌ 错误: {e}", "31")  # 红色
        # 移除最后添加的用户消息（因为调用失败）
        messages.pop()
        return None


def show_stats():
    """显示统计信息"""
    print_colored(f"\n📊 统计:", "33")  # 黄色
    print(f"  - 历史消息数: {len(messages) - 1}")  # 减去system消息
    print(f"  - 预估Token消耗: ~{total_tokens_used}")
    print(f"  - 预估成本: ~${total_tokens_used * 0.000002:.4f} (按gpt-3.5-turbo计算)\n")


def clear_history():
    """清空对话历史"""
    global messages, total_tokens_used
    messages = [{"role": "system", "content": SYSTEM_PROMPT}]
    total_tokens_used = 0
    print_colored("✅ 历史已清空\n", "32")


def print_help():
    """打印帮助信息"""
    print_colored("\n📖 命令列表:", "36")  # 青色
    print("  /clear  - 清空对话历史")
    print("  /stats  - 显示统计信息")
    print("  /help   - 显示此帮助")
    print("  /exit   - 退出程序\n")


def main():
    """主函数"""
    print_colored("=" * 60, "36")
    print_colored("🚀 AI聊天机器人 v1.0", "36")
    print_colored("=" * 60, "36")
    print_colored("\n💡 提示: 输入 /help 查看命令列表\n", "33")
    
    while True:
        try:
            # 获取用户输入
            user_input = input("\033[34m👤 你: \033[0m").strip()
            
            # 处理空输入
            if not user_input:
                continue
            
            # 处理命令
            if user_input.startswith("/"):
                command = user_input.lower()
                
                if command == "/exit":
                    print_colored("\n👋 再见！", "36")
                    show_stats()
                    break
                    
                elif command == "/clear":
                    clear_history()
                    
                elif command == "/stats":
                    show_stats()
                    
                elif command == "/help":
                    print_help()
                    
                else:
                    print_colored(f"❌ 未知命令: {user_input}\n", "31")
                    
                continue
            
            # 处理正常对话
            chat(user_input)
            
        except KeyboardInterrupt:
            print_colored("\n\n👋 检测到 Ctrl+C，正在退出...", "36")
            show_stats()
            break
            
        except EOFError:
            print_colored("\n\n👋 输入结束，正在退出...", "36")
            show_stats()
            break


# ============ 进阶挑战 ============
# 完成基础功能后，可以尝试:
# 
# 1. 使用tiktoken库精确计算Token数
#    pip install tiktoken
#    import tiktoken
#    encoding = tiktoken.encoding_for_model("gpt-3.5-turbo")
#    tokens = len(encoding.encode(text))
#
# 2. 添加历史消息限制（避免超出上下文长度）
#    if len(messages) > 20:
#        messages = [messages[0]] + messages[-19:]
#
# 3. 保存对话历史到文件
#    import json
#    with open("chat_history.json", "w") as f:
#        json.dump(messages, f, indent=2, ensure_ascii=False)
#
# 4. 添加角色切换功能
#    /role programmer  - 切换为程序员助手
#    /role teacher     - 切换为教师
#
# 5. 支持多模型切换
#    /model gpt-4      - 切换到GPT-4
#    /model gpt-3.5    - 切换到GPT-3.5
#
# 6. 添加错误重试机制
#    使用tenacity库: pip install tenacity
#
# 7. 实现对话导出为Markdown
#    生成格式化的对话记录


if __name__ == "__main__":
    # 检查API Key
    if not os.getenv("OPENAI_API_KEY"):
        print_colored("❌ 错误: 未设置 OPENAI_API_KEY 环境变量", "31")
        print_colored("请执行: export OPENAI_API_KEY='your-key-here'", "33")
        sys.exit(1)
    
    main()

