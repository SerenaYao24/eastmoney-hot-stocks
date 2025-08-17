#!/bin/bash

# 启动热门股票每小时爬虫脚本
# 使用方法: ./start_crawler.sh

# 获取脚本所在目录
SCRIPT_DIR="$( cd "$( dirname "${BASH_SOURCE[0]}" )" && pwd )"
cd "$SCRIPT_DIR"

# 检查日志目录
LOG_DIR="$SCRIPT_DIR/logs"
if [ ! -d "$LOG_DIR" ]; then
    mkdir -p "$LOG_DIR"
    echo "创建日志目录: $LOG_DIR"
fi

# 日志文件名
LOG_FILE="$LOG_DIR/crawler_$(date +%Y%m%d_%H%M%S).log"

echo "启动热门股票爬虫..."
echo "日志将保存到: $LOG_FILE"

# 使用已有的 base 虚拟环境和 Python 3.12
echo "使用 base 虚拟环境和 Python 3.12 运行爬虫..."

# 在后台运行爬虫，使用 Python 3.12，并将输出重定向到日志文件
nohup python hourly_crawler.py > "$LOG_FILE" 2>&1 &

# 获取进程ID
PID=$!
echo "爬虫已启动，进程ID: $PID"
echo $PID > "$SCRIPT_DIR/crawler.pid"
echo "进程ID已保存到 crawler.pid 文件"
echo "使用 'kill $PID' 命令可以停止爬虫"