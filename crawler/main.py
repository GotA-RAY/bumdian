#!/usr/bin/env python3
"""
洛谷爬虫主程序
用于爬取洛谷的非编程题目并同步到Go后端
"""

import argparse
import logging
import sys
import time
from datetime import datetime
from colorama import init, Fore, Style
from tqdm import tqdm

from config import Config
from luogu_crawler import LuoguCrawler
from api_sync import APISync
from database import DatabaseManager

# 初始化colorama
init(autoreset=True)

def setup_logging():
    """设置日志"""
    config = Config()
    
    # 创建日志格式
    formatter = logging.Formatter(
        '%(asctime)s - %(name)s - %(levelname)s - %(message)s'
    )
    
    # 文件处理器
    file_handler = logging.FileHandler(config.LOG_FILE, encoding='utf-8')
    file_handler.setLevel(getattr(logging, config.LOG_LEVEL))
    file_handler.setFormatter(formatter)
    
    # 控制台处理器
    console_handler = logging.StreamHandler(sys.stdout)
    console_handler.setLevel(logging.INFO)
    console_handler.setFormatter(formatter)
    
    # 配置根日志器
    root_logger = logging.getLogger()
    root_logger.setLevel(logging.INFO)
    root_logger.addHandler(file_handler)
    root_logger.addHandler(console_handler)

def print_banner():
    """打印程序横幅"""
    banner = f"""
{Fore.CYAN}╔══════════════════════════════════════════════════════════════╗
║                    {Fore.YELLOW}洛谷爬虫工具{Fore.CYAN}                              ║
║                 {Fore.GREEN}Luogu Problem Crawler{Fore.CYAN}                        ║
║                                                                    ║
║  {Fore.WHITE}功能: 爬取洛谷非编程题目并同步到Go后端                    {Fore.CYAN}║
║  {Fore.WHITE}支持: 选择题、填空题、判断题                            {Fore.CYAN}║
╚══════════════════════════════════════════════════════════════╝{Style.RESET_ALL}
"""
    print(banner)

def crawl_problems(args):
    """爬取题目"""
    print(f"{Fore.YELLOW}开始爬取洛谷题目...{Style.RESET_ALL}")
    
    crawler = LuoguCrawler()
    result = crawler.crawl_problems(max_problems=args.max_problems)
    
    if result.success:
        print(f"{Fore.GREEN}✓ 爬取成功!{Style.RESET_ALL}")
        print(f"  成功爬取: {result.total_count} 个题目")
        print(f"  错误数量: {result.error_count} 个")
        print(f"  耗时: {(result.end_time - result.start_time).total_seconds():.2f} 秒")
    else:
        print(f"{Fore.RED}✗ 爬取失败!{Style.RESET_ALL}")
        print(f"  错误信息: {result.message}")
    
    return result

def sync_to_backend(args):
    """同步到后端"""
    print(f"{Fore.YELLOW}开始同步数据到后端...{Style.RESET_ALL}")
    
    api_sync = APISync()
    
    if args.type:
        result = api_sync.sync_problems_by_type(args.type)
    else:
        result = api_sync.sync_all_data()
    
    if result["success"]:
        print(f"{Fore.GREEN}✓ 同步成功!{Style.RESET_ALL}")
        print(f"  同步数量: {result['synced_count']} 个")
        print(f"  错误数量: {result['error_count']} 个")
        print(f"  消息: {result['message']}")
    else:
        print(f"{Fore.RED}✗ 同步失败!{Style.RESET_ALL}")
        print(f"  错误信息: {result['message']}")
    
    return result

def show_stats():
    """显示统计信息"""
    print(f"{Fore.YELLOW}获取统计信息...{Style.RESET_ALL}")
    
    db = DatabaseManager()
    api_sync = APISync()
    
    # 本地统计
    local_count = db.get_problem_count()
    print(f"{Fore.CYAN}本地数据库:{Style.RESET_ALL}")
    print(f"  题目总数: {local_count}")
    
    # 按类型统计
    for problem_type in ["choice", "fill", "judge"]:
        problems = db.get_problems_by_type(problem_type)
        print(f"  {problem_type}: {len(problems)} 个")
    
    # 后端统计
    backend_stats = api_sync.get_backend_stats()
    if backend_stats:
        print(f"{Fore.CYAN}后端API:{Style.RESET_ALL}")
        print(f"  题目总数: {backend_stats.get('total_problems', 0)}")
        print(f"  最后更新: {backend_stats.get('last_updated', '未知')}")
    else:
        print(f"{Fore.RED}无法获取后端统计信息{Style.RESET_ALL}")

def main():
    """主函数"""
    parser = argparse.ArgumentParser(description="洛谷爬虫工具")
    parser.add_argument("--max-problems", type=int, default=50, 
                       help="最大爬取题目数量 (默认: 50)")
    parser.add_argument("--type", choices=["choice", "fill", "judge"],
                       help="指定题目类型")
    
    subparsers = parser.add_subparsers(dest="command", help="可用命令")
    
    # 爬取命令
    crawl_parser = subparsers.add_parser("crawl", help="爬取题目")
    crawl_parser.add_argument("--max-problems", type=int, default=50,
                             help="最大爬取题目数量 (默认: 50)")
    
    # 同步命令
    sync_parser = subparsers.add_parser("sync", help="同步到后端")
    sync_parser.add_argument("--type", choices=["choice", "fill", "judge"],
                            help="指定题目类型")
    
    # 统计命令
    subparsers.add_parser("stats", help="显示统计信息")
    
    # 完整流程命令
    full_parser = subparsers.add_parser("full", help="完整流程(爬取+同步)")
    full_parser.add_argument("--max-problems", type=int, default=50,
                            help="最大爬取题目数量 (默认: 50)")
    
    args = parser.parse_args()
    
    # 设置日志
    setup_logging()
    
    # 打印横幅
    print_banner()
    
    try:
        if args.command == "crawl":
            crawl_problems(args)
        elif args.command == "sync":
            sync_to_backend(args)
        elif args.command == "stats":
            show_stats()
        elif args.command == "full":
            print(f"{Fore.CYAN}执行完整流程...{Style.RESET_ALL}")
            
            # 1. 爬取题目
            crawl_result = crawl_problems(args)
            
            if crawl_result.success and crawl_result.problems:
                print(f"\n{Fore.CYAN}等待3秒后开始同步...{Style.RESET_ALL}")
                time.sleep(3)
                
                # 2. 同步到后端
                sync_result = sync_to_backend(args)
                
                if sync_result["success"]:
                    print(f"\n{Fore.GREEN}✓ 完整流程执行成功!{Style.RESET_ALL}")
                else:
                    print(f"\n{Fore.RED}✗ 同步步骤失败!{Style.RESET_ALL}")
            else:
                print(f"\n{Fore.RED}✗ 爬取步骤失败，跳过同步!{Style.RESET_ALL}")
        else:
            # 默认执行爬取
            crawl_problems(args)
    
    except KeyboardInterrupt:
        print(f"\n{Fore.YELLOW}用户中断操作{Style.RESET_ALL}")
        sys.exit(1)
    except Exception as e:
        print(f"\n{Fore.RED}程序执行出错: {e}{Style.RESET_ALL}")
        sys.exit(1)

if __name__ == "__main__":
    main()
