#!/usr/bin/env python
# -*- coding: utf-8 -*-

"""
检查 Python 版本和依赖项
"""

import sys
import platform
import subprocess
import pkg_resources

def check_python_version():
    """检查 Python 版本"""
    print("Python 版本信息:")
    print(f"Python 版本: {platform.python_version()}")
    print(f"Python 实现: {platform.python_implementation()}")
    print(f"Python 编译器: {platform.python_compiler()}")
    print(f"Python 构建: {platform.python_build()}")
    
    # 检查是否为 Python 3.12
    major, minor, _ = platform.python_version_tuple()
    if int(major) == 3 and int(minor) == 12:
        print("✅ 当前 Python 版本为 3.12，符合项目要求")
    else:
        print(f"⚠️ 当前 Python 版本为 {major}.{minor}，项目推荐使用 Python 3.12")

def check_dependencies():
    """检查项目依赖项"""
    required_packages = ['selenium', 'pandas', 'matplotlib']
    
    print("\n依赖项检查:")
    for package in required_packages:
        try:
            version = pkg_resources.get_distribution(package).version
            print(f"✅ {package} {version} 已安装")
        except pkg_resources.DistributionNotFound:
            print(f"❌ {package} 未安装")

def main():
    """主函数"""
    print("热门股票爬虫环境检查工具")
    print("=" * 30)
    
    check_python_version()
    check_dependencies()
    
    print("\n如果有缺失的依赖项，请运行:")
    print("pip install selenium pandas matplotlib")

if __name__ == "__main__":
    main()