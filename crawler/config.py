import os
from dotenv import load_dotenv

# 加载环境变量
load_dotenv()

class Config:
    # 洛谷配置
    LUOGU_BASE_URL = "https://www.luogu.com.cn"
    LUOGU_PROBLEM_URL = "https://www.luogu.com.cn/problem"
    LUOGU_LIST_URL = "https://ti.luogu.com.cn/problemset"  # 更新为CSP题目列表URL
    
    # 请求配置
    REQUEST_TIMEOUT = 30
    REQUEST_DELAY = 2  # 请求间隔（秒）
    MAX_RETRIES = 3
    
    # 用户代理
    USER_AGENTS = [
        "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36",
        "Mozilla/5.0 (Windows NT 10.0; Win64; x64; rv:89.0) Gecko/20100101 Firefox/89.0",
        "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36"
    ]
    
    # 数据库配置
    DATABASE_URL = os.getenv("DATABASE_URL", "sqlite:///luogu_problems.db")
    
    # 后端API配置
    BACKEND_API_URL = os.getenv("BACKEND_API_URL", "http://localhost:8080/api")
    BACKEND_API_KEY = os.getenv("BACKEND_API_KEY", "")
    
    # 爬虫配置
    MAX_PROBLEMS_PER_RUN = int(os.getenv("MAX_PROBLEMS_PER_RUN", "100"))
    CRAWL_INTERVAL_HOURS = int(os.getenv("CRAWL_INTERVAL_HOURS", "24"))
    
    # CSP题目类型过滤
    CSP_PROBLEM_TYPES = ["choice", "fill", "judge", "programming"]  # 包含编程题
    
    # CSP相关标签
    CSP_TAGS = [
        "CSP-J", "CSP-S", "CSP-J/S", "CSP", "信息学奥赛", "NOIP", "NOI",
        "算法", "数据结构", "动态规划", "图论", "数学", "字符串", "搜索"
    ]
    
    # 难度过滤
    DIFFICULTY_LEVELS = ["入门", "普及", "提高", "省选", "NOI"]
    
    # 日志配置
    LOG_LEVEL = os.getenv("LOG_LEVEL", "INFO")
    LOG_FILE = "crawler.log"
