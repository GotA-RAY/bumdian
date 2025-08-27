#!/usr/bin/env python3
"""
统一的CSP爬虫 - 爬取洛谷有题的选择题
"""

import requests
import json
import re
import time
import random
import logging
from urllib.parse import unquote
from datetime import datetime
from typing import List, Dict, Any

# 设置日志
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)

class CSPCrawler:
    """统一的CSP爬虫 - 爬取洛谷有题"""
    
    def __init__(self):
        self.session = requests.Session()
        self.session.headers.update({
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36',
            'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,image/webp,*/*;q=0.8',
            'Accept-Language': 'zh-CN,zh;q=0.9,en;q=0.8',
            'Accept-Encoding': 'gzip, deflate',
            'Connection': 'keep-alive',
            'Upgrade-Insecure-Requests': '1'
        })
    
    def extract_contests(self) -> List[Dict[str, Any]]:
        """从洛谷有题首页提取比赛信息"""
        try:
            url = "https://ti.luogu.com.cn/problemset/"
            
            response = self.session.get(url, timeout=30)
            response.raise_for_status()
            
            # 查找嵌入的JSON数据
            json_match = re.search(r'window\._feInjection\s*=\s*JSON\.parse\(decodeURIComponent\("([^"]+)"\)\)', response.text)
            
            if not json_match:
                logger.error("未找到JSON数据")
                return []
            
            # 解码JSON数据
            json_str = unquote(json_match.group(1))
            data = json.loads(json_str)
            
            contests = []
            
            if 'currentData' in data and 'problemsets' in data['currentData']:
                problemsets = data['currentData']['problemsets']
                if 'result' in problemsets:
                    contest_list = problemsets['result']
                    
                    for contest in contest_list:
                        try:
                            contest_data = {
                                'id': str(contest.get('id', '')),
                                'name': contest.get('name', ''),
                                'problem_count': contest.get('problemCount', 0),
                                'description': contest.get('description', ''),
                                'type': self._get_contest_type(contest.get('name', '')),
                                'duration': contest.get('duration', 7200),
                                'created_at': contest.get('createTime', {}).get('date', ''),
                                'problems': []
                            }
                            contests.append(contest_data)
                            
                        except Exception as e:
                            logger.error(f"解析比赛失败: {e}")
                            continue
            
            logger.info(f"从洛谷有题找到 {len(contests)} 个比赛")
            return contests
            
        except Exception as e:
            logger.error(f"提取比赛信息失败: {e}")
            return []
    
    def _get_contest_type(self, name: str) -> str:
        """根据比赛名称判断类型"""
        name = name.upper()
        if 'CSP' in name:
            if 'J' in name or '入门' in name:
                return 'CSP-J'
            elif 'S' in name or '提高' in name:
                return 'CSP-S'
            else:
                return 'CSP'
        elif 'GESP' in name:
            return 'GESP'
        elif 'BCSP' in name:
            return 'BCSP-X'
        elif 'NOIP' in name:
            return 'NOIP'
        elif 'NOI' in name:
            return 'NOI'
        else:
            return '其他'
    
    def _get_problem_detail(self, contest_id: str) -> List[Dict[str, Any]]:
        """获取比赛中的所有题目详情"""
        try:
            url = f"https://ti.luogu.com.cn/problemset/{contest_id}"
            
            response = self.session.get(url, timeout=30)
            response.raise_for_status()
            
            # 查找嵌入的JSON数据
            json_match = re.search(r'window\._feInjection\s*=\s*JSON\.parse\(decodeURIComponent\("([^"]+)"\)\)', response.text)
            
            if not json_match:
                logger.warning(f"未找到JSON数据: {contest_id}")
                return []
            
            # 解码JSON数据
            json_str = unquote(json_match.group(1))
            data = json.loads(json_str)
            
            problems = []
            
            if 'currentData' in data and 'problemset' in data['currentData']:
                problemset = data['currentData']['problemset']
                if 'problems' in problemset:
                    problem_list = problemset['problems']
                    
                    for problem in problem_list:
                        try:
                            # 提取题目信息
                            problem_id = str(problem.get('id', ''))
                            problem_type = problem.get('type', '')
                            description = problem.get('description', '')
                            score = problem.get('score', 0)
                            
                            # 提取选项和答案
                            options = []
                            answer = ''
                            
                            if 'questions' in problem and problem['questions']:
                                question = problem['questions'][0]
                                choices = question.get('choices', [])
                                correct_answers = question.get('correctAnswers', [])
                                
                                # 处理选项
                                for i, choice in enumerate(choices):
                                    option_label = chr(65 + i)  # A, B, C, D...
                                    options.append({
                                        'label': option_label,
                                        'content': choice.strip()
                                    })
                                
                                # 处理答案
                                if correct_answers:
                                    answer = correct_answers[0] if len(correct_answers) == 1 else ','.join(correct_answers)
                            
                            # 解码HTML实体
                            import html
                            description = html.unescape(description)
                            
                            # 清理LaTeX标记
                            description = re.sub(r'\\[a-zA-Z]+', '', description)
                            description = re.sub(r'\$[^$]*\$', '', description)
                            
                            problem_data = {
                                'id': problem_id,
                                'contest_id': contest_id,
                                'title': f"题目 {problem_id}",
                                'content': description,
                                'type': problem_type,
                                'score': score,
                                'options': options,
                                'answer': answer,
                                'difficulty': '入门' if score <= 2 else '普及' if score <= 4 else '提高',
                                'tags': ['CSP', '选择题']
                            }
                            
                            problems.append(problem_data)
                            
                        except Exception as e:
                            logger.error(f"解析题目失败: {e}")
                            continue
            
            logger.info(f"成功解析 {len(problems)} 个题目")
            return problems
            
        except Exception as e:
            logger.error(f"获取比赛题目失败 {contest_id}: {e}")
            return []
    
    def crawl_problems(self, contests: List[Dict[str, Any]], max_contests: int = 3) -> List[Dict[str, Any]]:
        """爬取题目"""
        logger.info(f"开始爬取 {max_contests} 个比赛的题目...")
        
        all_problems = []
        
        for i, contest in enumerate(contests[:max_contests]):
            contest_id = contest['id']
            contest_name = contest['name']
            
            logger.info(f"爬取比赛 {i+1}/{max_contests}: {contest_name}")
            logger.info(f"开始爬取比赛 {contest_id} 的题目...")
            
            # 随机延迟
            time.sleep(random.uniform(1, 3))
            
            problems = self._get_problem_detail(contest_id)
            
            if problems:
                logger.info(f"找到 {len(problems)} 个题目")
                all_problems.extend(problems)
                logger.info(f"成功爬取 {len(problems)} 个题目")
            else:
                logger.warning(f"未找到题目")
        
        return all_problems
    
    def save_data(self, contests: List[Dict[str, Any]], problems: List[Dict[str, Any]]):
        """保存数据到JSON文件"""
        logger.info("=== 第三步：保存数据 ===")
        
        # 保存比赛数据
        with open('csp_contests.json', 'w', encoding='utf-8') as f:
            json.dump(contests, f, ensure_ascii=False, indent=2)
        
        # 保存题目数据
        with open('csp_problems.json', 'w', encoding='utf-8') as f:
            json.dump(problems, f, ensure_ascii=False, indent=2)
        
        # 生成统计信息
        stats = {
            'total_contests': len(contests),
            'total_problems': len(problems),
            'crawl_time': datetime.now().isoformat(),
            'contest_types': {}
        }
        
        # 统计比赛类型
        for contest in contests:
            contest_type = contest['type']
            if contest_type not in stats['contest_types']:
                stats['contest_types'][contest_type] = {'count': 0, 'total_problems': 0}
            stats['contest_types'][contest_type]['count'] += 1
            stats['contest_types'][contest_type]['total_problems'] += contest['problem_count']
        
        # 保存统计信息
        with open('csp_stats.json', 'w', encoding='utf-8') as f:
            json.dump(stats, f, ensure_ascii=False, indent=2)
        
        logger.info("数据保存完成")
    
    def print_stats(self, contests: List[Dict[str, Any]], problems: List[Dict[str, Any]]):
        """打印统计信息"""
        print("=" * 50)
        print("CSP爬虫统计信息 (洛谷有题)")
        print("=" * 50)
        print(f"总比赛数: {len(contests)}")
        print(f"总题目数: {len(problems)}")
        print()
        
        # 统计比赛类型
        contest_types = {}
        for contest in contests:
            contest_type = contest['type']
            if contest_type not in contest_types:
                contest_types[contest_type] = {'count': 0, 'total_problems': 0}
            contest_types[contest_type]['count'] += 1
            contest_types[contest_type]['total_problems'] += contest['problem_count']
        
        print("比赛类型统计:")
        for contest_type, data in contest_types.items():
            print(f"  {contest_type}: {data['count']} 个比赛, {data['total_problems']} 道题目")
        print()
        
        print("前10个比赛:")
        for i, contest in enumerate(contests[:10]):
            print(f"  {i+1}. {contest['name']} (类型: {contest['type']}, 题目数: {contest['problem_count']})")
        print("=" * 50)
    
    def run(self):
        """运行爬虫"""
        try:
            logger.info("=== 第一步：提取比赛信息 ===")
            contests = self.extract_contests()
            
            if not contests:
                logger.error("未找到任何比赛")
                return
            
            logger.info(f"成功提取 {len(contests)} 个比赛")
            
            logger.info("=== 第二步：爬取题目 ===")
            problems = self.crawl_problems(contests, max_contests=len(contests))
            
            logger.info("=== 第三步：保存数据 ===")
            self.save_data(contests, problems)
            
            self.print_stats(contests, problems)
            
            logger.info("爬虫运行完成")
            
        except Exception as e:
            logger.error(f"爬虫运行失败: {e}")

def main():
    crawler = CSPCrawler()
    crawler.run()

if __name__ == "__main__":
    main()