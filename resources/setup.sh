#!/bin/bash

# ============================================
# AI应用工程师学习路线 - 环境安装脚本
# ============================================

set -e  # 遇到错误立即退出

echo "=================================="
echo "🚀 AI应用工程师学习环境安装"
echo "=================================="
echo ""

# 检查Python版本
echo "📋 检查Python版本..."
if command -v python3 &> /dev/null; then
    PYTHON_VERSION=$(python3 --version | cut -d' ' -f2 | cut -d'.' -f1,2)
    echo "✅ 当前Python版本: $PYTHON_VERSION"
    
    if (( $(echo "$PYTHON_VERSION < 3.10" | bc -l) )); then
        echo "⚠️  警告: Python版本低于3.10，建议升级"
        echo "   macOS: brew install python@3.11"
        echo "   Ubuntu: sudo apt install python3.11"
    fi
else
    echo "❌ 错误: 未找到Python3"
    echo "请先安装Python 3.10+"
    exit 1
fi

echo ""

# 检查pip
echo "📋 检查pip..."
if command -v pip3 &> /dev/null; then
    echo "✅ pip已安装"
else
    echo "❌ 错误: 未找到pip"
    exit 1
fi

echo ""

# 询问是否创建虚拟环境
read -p "是否创建虚拟环境？(推荐) [Y/n] " -n 1 -r
echo ""
if [[ $REPLY =~ ^[Yy]$ ]] || [[ -z $REPLY ]]; then
    echo "📦 创建虚拟环境..."
    python3 -m venv venv
    source venv/bin/activate
    echo "✅ 虚拟环境已创建并激活"
    echo "   下次使用请运行: source venv/bin/activate"
fi

echo ""

# 安装依赖
read -p "选择安装选项 [1: 基础包, 2: 全部包]: " -n 1 -r INSTALL_OPTION
echo ""

if [[ $INSTALL_OPTION == "1" ]]; then
    echo "📦 安装基础依赖（第一阶段）..."
    pip3 install --upgrade pip
    pip3 install openai>=1.0.0 python-dotenv>=1.0.0 pydantic>=2.0.0 tiktoken>=0.5.0
    echo "✅ 基础依赖安装完成"
    echo "   后续阶段请运行: pip install -r requirements.txt"
    
elif [[ $INSTALL_OPTION == "2" ]]; then
    echo "📦 安装全部依赖（所有阶段）..."
    pip3 install --upgrade pip
    pip3 install -r requirements.txt
    echo "✅ 全部依赖安装完成"
    
else
    echo "❌ 无效选项"
    exit 1
fi

echo ""

# 检查API Key
echo "🔑 检查API Key..."
if [ -z "$OPENAI_API_KEY" ]; then
    echo "⚠️  未设置OPENAI_API_KEY环境变量"
    echo ""
    read -p "是否现在设置？[Y/n] " -n 1 -r
    echo ""
    if [[ $REPLY =~ ^[Yy]$ ]] || [[ -z $REPLY ]]; then
        read -p "请输入你的OpenAI API Key: " API_KEY
        echo "export OPENAI_API_KEY='$API_KEY'" >> ~/.bashrc
        echo "export OPENAI_API_KEY='$API_KEY'" >> ~/.zshrc
        export OPENAI_API_KEY="$API_KEY"
        echo "✅ API Key已设置"
        echo "   (已添加到 ~/.bashrc 和 ~/.zshrc)"
    else
        echo "⚠️  请手动设置: export OPENAI_API_KEY='your-key-here'"
    fi
else
    echo "✅ OPENAI_API_KEY已设置"
fi

echo ""

# 测试安装
echo "🧪 测试安装..."
read -p "是否测试OpenAI API连接？[Y/n] " -n 1 -r
echo ""
if [[ $REPLY =~ ^[Yy]$ ]] || [[ -z $REPLY ]]; then
    python3 -c "
from openai import OpenAI
import sys

try:
    client = OpenAI()
    response = client.chat.completions.create(
        model='gpt-3.5-turbo',
        messages=[{'role': 'user', 'content': 'Hi'}],
        max_tokens=10
    )
    print('✅ API连接测试成功！')
    print(f'   模型回复: {response.choices[0].message.content}')
except Exception as e:
    print(f'❌ API连接测试失败: {e}')
    sys.exit(1)
"
fi

echo ""
echo "=================================="
echo "🎉 安装完成！"
echo "=================================="
echo ""
echo "下一步:"
echo "  1. 阅读学习指南: cat README.md"
echo "  2. 快速开始: cat QUICKSTART.md"
echo "  3. 进入第一阶段: cd stage-1-basics"
echo "  4. 运行第一个项目: python project1_chatbot.py"
echo ""
echo "如果创建了虚拟环境，下次使用请先运行:"
echo "  source venv/bin/activate"
echo ""
echo "学习愉快！🚀"

