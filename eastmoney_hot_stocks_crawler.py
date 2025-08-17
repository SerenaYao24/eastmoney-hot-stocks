from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time

def get_eastmoney_hot_stocks():
    """获取东方财富网站的个股人气前十"""
    try:
        # 配置 Chrome 选项
        chrome_options = Options()
        chrome_options.add_argument("--headless")  # 无头模式
        chrome_options.add_argument("--disable-gpu")
        chrome_options.add_argument("--no-sandbox")
        chrome_options.add_argument("--disable-dev-shm-usage")

        # 指定测试版 Chrome 路径
        chrome_options.binary_location = "/Users/heloise/Downloads/chrome-mac-x64/Google Chrome for Testing.app/Contents/MacOS/Google Chrome for Testing"

        # 使用 Service 类指定 chromedriver 路径
        service = Service(executable_path="/usr/local/bin/chromedriver")
        driver = webdriver.Chrome(service=service, options=chrome_options)

        # 东方财富人气榜官方页面URL
        url = "http://guba.eastmoney.com/rank/"
        print(f"正在访问: {url}")
        
        driver.get(url)
        print("页面加载中...")
        
        # 等待页面加载
        WebDriverWait(driver, 30).until(
            EC.presence_of_element_located((By.CSS_SELECTOR, ".rank_table tbody tr"))
        )
        
        # 提取前十个股名称
        stocks = []
        rows = driver.find_elements(By.CSS_SELECTOR, ".rank_table tbody tr")[:10]
        
        for row in rows:
            try:
                # 股票名称在第5个单元格
                name = row.find_element(By.CSS_SELECTOR, "td:nth-child(5)").text
                stocks.append(name)
                print(f"提取到股票: {name}")
            except Exception as e:
                print(f"提取股票名称失败: {str(e)}")
        
        return stocks
        
    except Exception as e:
        print(f"获取东方财富个股人气榜失败: {str(e)}")
        return []
        
    finally:
        try:
            if 'driver' in locals():
                driver.quit()
                print("浏览器已关闭")
        except:
            pass

if __name__ == "__main__":
    print("开始获取东方财富网个股人气榜...")
    stocks = get_eastmoney_hot_stocks()
    
    if stocks:
        print("\n东方财富网个股人气前十排名:")
        for i, stock in enumerate(stocks, 1):
            print(f"{i}. {stock}")
    else:
        print("未能获取到个股人气榜数据")
