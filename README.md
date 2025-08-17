# 热门股票爬虫项目

这个项目用于爬取东方财富网站的热门股票前 30 名数据，并进行分析。

## 环境要求

- Python 3.12
- 依赖包：selenium, pandas, matplotlib

## 使用说明

### 1. 检查环境

运行以下命令检查 Python 版本和依赖项：

```bash
python check_env.py
```

### 2. 安装依赖

如果缺少依赖项，运行以下命令安装：

```bash
pip install selenium pandas matplotlib
```

### 3. 启动爬虫

运行以下命令启动爬虫（每小时自动爬取一次数据）：

```bash
./start_crawler.sh
```

### 4. 停止爬虫

运行以下命令停止爬虫：

```bash
./stop_crawler.sh
```

### 5. 分析数据

运行以下命令分析已爬取的数据：

```bash
python analyze_hot_stocks.py
```

## 文件说明

- `check_env.py`: 检查 Python 版本和依赖项
- `setup_env.sh`: 安装依赖项
- `start_crawler.sh`: 启动爬虫
- `stop_crawler.sh`: 停止爬虫
- `hourly_crawler.py`: 每小时自动爬取数据的脚本
- `eastmoney_hot_stocks_crawler.py`: 东方财富网站爬虫核心代码
- `analyze_hot_stocks.py`: 数据分析脚本
- `hot_stocks_history.csv`: 爬取的历史数据
- `logs/`: 爬虫日志目录

## 注意事项

- 本项目使用 Python 3.12 运行
- 确保 Chrome 浏览器和 ChromeDriver 已正确安装
- 爬虫运行日志保存在 logs 目录下