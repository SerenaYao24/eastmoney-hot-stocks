from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time
import datetime
import csv
import os



def get_eastmoney_hot_stocks():
    """获取东方财富网站的个股人气前三十，并返回带有时间戳的数据"""
    try:
        # 配置 Chrome 选项
        chrome_options = Options()
        chrome_options.add_argument("--headless")  # 无头模式
        chrome_options.add_argument("--disable-gpu")
        chrome_options.add_argument("--no-sandbox")
        chrome_options.add_argument("--disable-dev-shm-usage")
        chrome_options.add_argument("--window-size=1920,1080")  # 设置窗口大小
        chrome_options.add_argument("--user-agent=Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/139.0.0.0 Safari/537.36")  # 设置用户代理
        
        # 尝试使用系统默认Chrome，如果失败则使用指定路径
        try:
            driver = webdriver.Chrome(options=chrome_options)
            print("使用系统默认Chrome浏览器")
        except:
            try:
                # 指定测试版 Chrome 路径
                chrome_options.binary_location = "/Users/heloise/Downloads/chrome-mac-x64/Google Chrome for Testing.app/Contents/MacOS/Google Chrome for Testing"
                
                # 使用 Service 类指定 chromedriver 路径
                service = Service(executable_path="/usr/local/bin/chromedriver")
                driver = webdriver.Chrome(service=service, options=chrome_options)
                print("使用指定路径的Chrome浏览器")
            except Exception as e:
                print(f"启动Chrome失败: {str(e)}")
                raise

        # 东方财富人气榜官方页面URL
        url = "http://guba.eastmoney.com/rank/"
        print(f"正在访问: {url}")
        
        # 设置页面加载超时
        driver.set_page_load_timeout(60)
        
        try:
            driver.get(url)
            print("页面加载中...")
        except Exception as e:
            print(f"页面加载超时，尝试刷新: {str(e)}")
            driver.refresh()
        
        # 等待页面加载，使用多个可能的选择器
        max_retries = 3
        for retry in range(max_retries):
            try:
                for selector in [".rank_table tbody tr", ".stock-table tbody tr", ".table-responsive table tbody tr"]:
                    try:
                        WebDriverWait(driver, 20).until(
                            EC.presence_of_element_located((By.CSS_SELECTOR, selector))
                        )
                        print(f"页面已加载，使用选择器: {selector}")
                        break
                    except:
                        continue
                break
            except Exception as e:
                if retry < max_retries - 1:
                    print(f"等待页面加载失败，正在重试 ({retry+1}/{max_retries}): {str(e)}")
                    driver.refresh()
                    time.sleep(5)
                else:
                    print(f"页面加载失败，已达到最大重试次数: {str(e)}")
                    raise
        
        # 提取前三十个股名称
        stocks = []
        page = 1
        
        while len(stocks) < 30 and page <= 3:  # 最多尝试3页
            print(f"正在爬取第 {page} 页数据...")
            

            
            # 获取当前页的所有行，尝试多个可能的选择器
            rows = []
            for selector in [".rank_table tbody tr", ".stock-table tbody tr", ".table-responsive table tbody tr"]:
                try:
                    rows = driver.find_elements(By.CSS_SELECTOR, selector)
                    if rows and len(rows) > 0:
                        print(f"使用选择器 '{selector}' 找到 {len(rows)} 行数据")
                        break
                except:
                    continue
            
            if not rows:
                print("未找到任何股票数据行")
                # 尝试截图保存页面状态
                try:
                    screenshot_path = f"error_screenshot_{datetime.datetime.now().strftime('%Y%m%d_%H%M%S')}.png"
                    driver.save_screenshot(screenshot_path)
                    print(f"已保存页面截图: {screenshot_path}")
                except:
                    pass
                continue
                
            for row in rows:
                try:
                    # 尝试多个可能的单元格位置获取股票名称
                    name = None
                    for cell_index in [5, 4, 3, 2]:  # 尝试不同的单元格位置
                        try:
                            name = row.find_element(By.CSS_SELECTOR, f"td:nth-child({cell_index})").text
                            if name and name.strip():
                                print(f"在第{cell_index}个单元格找到股票: {name}")
                                break
                        except:
                            continue
                    
                    if name and name.strip():
                        stocks.append(name.strip())
                        print(f"提取到股票: {name}")
                        
                        # 如果已经获取到30个股票，就退出循环
                        if len(stocks) >= 30:
                            break
                    else:
                        print("找到行但未能提取股票名称")
                except Exception as e:
                    print(f"提取股票名称失败: {str(e)}")
            
            # 如果还没有获取到30个股票，尝试翻到下一页
            if len(stocks) < 30 and page < 3:
                try:
                    print("尝试翻到下一页...")
                    
                    # 使用XPath查找包含"下一页"文本的元素
                    xpath_elements = driver.find_elements(By.XPATH, "//a[contains(text(), '下一页') or contains(text(), '下页')]")
                    if xpath_elements and len(xpath_elements) > 0:
                        # 尝试滚动到元素位置
                        driver.execute_script("arguments[0].scrollIntoView(true);", xpath_elements[0])
                        time.sleep(1)
                        
                        # 使用JavaScript点击
                        driver.execute_script("arguments[0].click();", xpath_elements[0])
                        print("已翻到下一页")
                        
                        # 等待新页面加载
                        time.sleep(3)
                        
                        # 等待页面元素加载
                        for selector in [".rank_table tbody tr", ".stock-table tbody tr", ".table-responsive table tbody tr"]:
                            try:
                                WebDriverWait(driver, 10).until(
                                    EC.presence_of_element_located((By.CSS_SELECTOR, selector))
                                )
                                break
                            except:
                                continue
                        
                        page += 1
                    else:
                        print("未找到下一页按钮，可能已经是最后一页")
                        break
                        
                except Exception as e:
                    print(f"翻页失败: {str(e)}")
                    break
            else:
                break
                
        # 如果获取的股票超过30个，只保留前30个
        stocks = stocks[:30]
        
        # 添加时间戳
        timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        return timestamp, stocks
        
    except Exception as e:
        print(f"获取东方财富个股人气榜失败: {str(e)}")
        timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        return timestamp, []
        
    finally:
        try:
            if 'driver' in locals():
                driver.quit()
                print("浏览器已关闭")
        except:
            pass

def save_to_csv(timestamp, stocks):
    """将热门股票数据保存到CSV文件"""
    # 确保目录存在
    data_dir = "data"
    if not os.path.exists(data_dir):
        try:
            os.makedirs(data_dir)
            print(f"创建数据目录: {data_dir}")
        except Exception as e:
            print(f"创建数据目录失败: {str(e)}")
            # 如果无法创建目录，使用当前目录
            data_dir = "."
    
    filename = os.path.join(data_dir, "hot_stocks_history.csv")
    file_exists = os.path.isfile(filename)
    
    # 创建备份
    if file_exists:
        try:
            backup_dir = os.path.join(data_dir, "backups")
            if not os.path.exists(backup_dir):
                os.makedirs(backup_dir)
            
            backup_filename = os.path.join(backup_dir, f"hot_stocks_history_{datetime.datetime.now().strftime('%Y%m%d_%H%M%S')}.csv")
            import shutil
            shutil.copy2(filename, backup_filename)
            print(f"已创建数据备份: {backup_filename}")
        except Exception as e:
            print(f"创建备份失败: {str(e)}")
    
    try:
        with open(filename, 'a', newline='', encoding='utf-8') as f:
            writer = csv.writer(f)
            
            # 如果文件不存在，写入表头
            if not file_exists:
                header = ['时间戳'] + [f'排名{i}' for i in range(1, 31)]
                writer.writerow(header)
            
            # 确保stocks列表长度为30，不足的用空字符串填充
            if len(stocks) < 30:
                print(f"警告：只获取到 {len(stocks)} 个股票，不足30个")
                stocks = stocks + [''] * (30 - len(stocks))
            elif len(stocks) > 30:
                print(f"警告：获取到 {len(stocks)} 个股票，超过30个，将只保留前30个")
                stocks = stocks[:30]
            
            # 写入数据
            row = [timestamp] + stocks
            writer.writerow(row)
            
            print(f"数据已保存到 {filename}")
            
            # 记录日志
            log_dir = "logs"
            if not os.path.exists(log_dir):
                try:
                    os.makedirs(log_dir)
                except:
                    log_dir = "."
            
            log_file = os.path.join(log_dir, f"crawler_{datetime.datetime.now().strftime('%Y%m%d')}.log")
            with open(log_file, 'a', encoding='utf-8') as log:
                log.write(f"{timestamp} - 成功获取并保存了 {len(stocks)} 个热门股票\n")
                
    except Exception as e:
        error_msg = f"保存数据到CSV失败: {str(e)}"
        print(error_msg)
        
        # 记录错误日志
        try:
            log_dir = "logs"
            if not os.path.exists(log_dir):
                try:
                    os.makedirs(log_dir)
                except:
                    log_dir = "."
            
            error_log = os.path.join(log_dir, f"error_{datetime.datetime.now().strftime('%Y%m%d')}.log")
            with open(error_log, 'a', encoding='utf-8') as log:
                log.write(f"{timestamp} - {error_msg}\n")
        except:
            pass



if __name__ == "__main__":
    start_time = datetime.datetime.now()
    print(f"开始获取东方财富网个股人气榜... 时间: {start_time.strftime('%Y-%m-%d %H:%M:%S')}")
    
    max_retries = 3
    for retry in range(max_retries):
        try:
            print(f"开始第 {retry+1}/{max_retries} 次尝试...")
            timestamp, stocks = get_eastmoney_hot_stocks()
            
            if stocks:
                print(f"成功获取到 {len(stocks)} 个热门股票")
                print("东方财富网个股人气前三十排名:")
                for i, stock in enumerate(stocks, 1):
                    print(f"{i}. {stock}")
                
                # 保存到CSV
                save_to_csv(timestamp, stocks)
                break  # 成功获取数据，退出重试循环
            else:
                print(f"未能获取到个股人气榜数据 (尝试 {retry+1}/{max_retries})")
                if retry < max_retries - 1:
                    wait_time = 10
                    print(f"将在{wait_time}秒后重试...")
                    time.sleep(wait_time)
        except Exception as e:
            print(f"爬取过程中发生错误: {str(e)} (尝试 {retry+1}/{max_retries})")
            if retry < max_retries - 1:
                wait_time = 10
                print(f"将在{wait_time}秒后重试...")
                time.sleep(wait_time)
    
    end_time = datetime.datetime.now()
    duration = end_time - start_time
    print(f"爬取任务结束，时间: {end_time.strftime('%Y-%m-%d %H:%M:%S')}")
    print(f"总耗时: {duration.total_seconds():.2f} 秒")