#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
东方财富热门股票每小时自动爬取脚本
"""

import time
import datetime
import os
import sys
from eastmoney_hot_stocks_crawler import get_eastmoney_hot_stocks, save_to_csv

def log_message(message):
    """记录日志消息"""
    current_time = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    print(f"[{current_time}] {message}")

def run_hourly_crawler():
    """每小时运行一次爬虫"""
    log_message("启动每小时热门股票爬取任务")
    
    try:
        while True:
            # 记录开始时间
            start_time = datetime.datetime.now()
            log_message("开始执行爬虫任务")
            
            try:
                # 执行爬虫
                timestamp, stocks = get_eastmoney_hot_stocks()
                
                if stocks:
                    log_message(f"成功获取到{len(stocks)}只热门股票")
                    # 保存到CSV
                    save_to_csv(timestamp, stocks)
                else:
                    log_message("未获取到热门股票数据")
            
            except Exception as e:
                log_message(f"爬虫执行出错: {str(e)}")
            
            # 计算下一次执行时间（整点）
            now = datetime.datetime.now()
            next_hour = now.replace(minute=0, second=0, microsecond=0) + datetime.timedelta(hours=1)
            sleep_seconds = (next_hour - now).total_seconds()
            
            log_message(f"任务完成，下次执行时间: {next_hour.strftime('%Y-%m-%d %H:%M:%S')}")
            log_message(f"等待 {sleep_seconds:.0f} 秒...")
            
            # 休眠到下一个整点
            time.sleep(sleep_seconds)
    
    except KeyboardInterrupt:
        log_message("程序被用户中断")
        sys.exit(0)

if __name__ == "__main__":
    run_hourly_crawler()