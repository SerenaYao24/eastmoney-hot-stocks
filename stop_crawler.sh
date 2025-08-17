#!/bin/bash

# 停止热门股票爬虫脚本
# 使用方法: ./stop_crawler.sh

# 获取脚本所在目录
SCRIPT_DIR="$( cd "$( dirname "${BASH_SOURCE[0]}" )" && pwd )"
cd "$SCRIPT_DIR"

# 检查PID文件是否存在
PID_FILE="$SCRIPT_DIR/crawler.pid"
if [ ! -f "$PID_FILE" ]; then
    echo "错误: 未找到爬虫进程ID文件，爬虫可能未运行"
    exit 1
fi

# 读取PID
PID=$(cat "$PID_FILE")
if [ -z "$PID" ]; then
    echo "错误: 进程ID为空"
    rm "$PID_FILE"
    exit 1
fi

# 检查进程是否存在
if ps -p $PID > /dev/null; then
    echo "停止爬虫进程 (PID: $PID)..."
    kill $PID
    sleep 2
    
    # 再次检查进程是否已停止
    if ps -p $PID > /dev/null; then
        echo "进程未响应，强制终止..."
        kill -9 $PID
    fi
    
    echo "爬虫已停止"
else
    echo "爬虫进程 (PID: $PID) 已不存在"
fi

# 删除PID文件
rm "$PID_FILE"
echo "已清理PID文件"