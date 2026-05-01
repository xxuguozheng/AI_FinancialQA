#!/bin/bash

# 国有金融运营分析与智能决策系统一键启动脚本
# 适用于 Linux 系统

clear
echo ""
echo "国有金融运营分析与智能决策系统"
echo "========================================"
echo "正在启动应用..."

# 检查Python是否安装
if ! command -v python3 &> /dev/null; then
    echo "错误：未检测到Python。请先安装Python 3.8或更高版本。"
    read -p "按回车退出..."
    exit 1
fi

# 检查依赖是否已安装
echo "检查依赖..."
if ! python3 -m pip list | grep -E "streamlit|langchain|chromadb|dashscope|pyyaml" &> /dev/null; then
    echo "安装依赖中..."
    python3 -m pip install -r requirements.txt
    if [ $? -ne 0 ]; then
        echo "错误：依赖安装失败。"
        read -p "按回车退出..."
        exit 1
    fi
    echo "依赖安装完成。"
fi

# 启动应用
echo "启动Streamlit应用..."
python3 -m streamlit run app.py

read -p "按回车退出..."