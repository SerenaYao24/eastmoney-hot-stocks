#!/bin/bash

# 安装依赖到已有的 base 虚拟环境
# 使用方法: ./setup_env.sh

# 获取脚本所在目录
SCRIPT_DIR="$( cd "$( dirname "${BASH_SOURCE[0]}" )" && pwd )"
cd "$SCRIPT_DIR"

echo "开始配置热门股票爬虫环境..."

# 显示Python版本信息
echo "当前Python版本信息:"
python --version

# 安装依赖
echo "安装依赖包到已有的 base 虚拟环境..."
pip install selenium pandas matplotlib

echo "环境配置完成！"
echo "使用方法:"
echo "1. 运行 ./start_crawler.sh 启动爬虫"
echo "2. 运行 ./stop_crawler.sh 停止爬虫"
echo "3. 可以直接运行 python analyze_hot_stocks.py 分析数据"