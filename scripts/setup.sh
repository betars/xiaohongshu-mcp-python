#!/bin/bash

# 快速启动脚本

set -e

# Ensure we are in the project root
cd "$(dirname "$0")/.."

echo "================================"
echo "Xiaohongshu MCP Python Setup"
echo "================================"
echo ""

# 检查 Python 版本
echo "Checking Python version..."
python_version=$(python3 --version 2>&1 | awk '{print $2}')
echo "Python version: $python_version"

# 创建虚拟环境
if [ ! -d "venv" ]; then
    echo ""
    echo "Creating virtual environment..."
    python3 -m venv venv
    echo "✓ Virtual environment created"
else
    echo "✓ Virtual environment already exists"
fi

# 激活虚拟环境
echo ""
echo "Activating virtual environment..."
source venv/bin/activate

# 安装依赖
echo ""
echo "Installing dependencies..."
pip install --upgrade pip
pip install -r requirements.txt
echo "✓ Dependencies installed"

# 安装 Playwright 浏览器
echo ""
echo "Installing Playwright browsers..."
playwright install chromium
echo "✓ Playwright browsers installed"

# 创建必要的目录
echo ""
echo "Creating necessary directories..."
mkdir -p data images logs
echo "✓ Directories created"

# 复制环境变量文件
if [ ! -f ".env" ]; then
    echo ""
    echo "Creating .env file..."
    cp .env.example .env
    echo "✓ .env file created"
    echo ""
    echo "⚠️  Please edit .env file to configure your settings"
else
    echo "✓ .env file already exists"
fi

echo ""
echo "================================"
echo "Setup completed successfully!"
echo "================================"
echo ""
echo "To start the server:"
echo "  1. Activate virtual environment: source venv/bin/activate"
echo "  2. Run the server: python main.py"
echo ""
echo "Or use Docker:"
echo "  docker-compose up -d"
echo ""
