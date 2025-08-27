import requests
import time
import random
import logging
import re
from typing import List, Optional, Dict, Any
from datetime import datetime
from bs4 import BeautifulSoup
from fake_useragent import UserAgent
from config import Config
from models import LuoguProblem, LuoguProblemOption, CrawlResult
from database import DatabaseManager

logger = logging.getLogger(__name__)

class LuoguCrawler:
    """洛谷爬虫"""
    
    def __init__(self):
        self.config = Config()
        self.db = DatabaseManager()
        self.session = requests.Session()
        self.ua = UserAgent()
        self._setup_session()
    
    def _setup_session(self):
        """设置会话"""
        self.session.headers.update({
            'User-Agent': self.ua.random,
            'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,image/webp,*/*;q=0.8',
            'Accept-Language': 'zh-CN,zh;q=0.8,en-US;q=0.5,en;q=0.3',
            'Accept-Encoding': 'gzip, deflate',
            'Connection': 'keep-alive',
            'Upgrade-Insecure-Requests': '1',
        })
    
    def _get_random_delay(self) -> float:
        """获取随机延迟时间"""
        return random.uniform(1.0, 3.0)
    
    def _change_user_agent(self):
        """更换用户代理"""
        self.session.headers['User-Agent'] = self.ua.random
    
    def get_problem_list(self, page: int = 1, difficulty: str = None, tag: str = None) -> List[str]:
        """获取题目列表"""
        try:
            url = f"{self.config.LUOGU_LIST_URL}?page={page}"
            if difficulty:
                url += f"&difficulty={difficulty}"
            if tag:
                url += f"&tag={tag}"
            
            logger.info(f"获取题目列表: {url}")
            response = self.session.get(url, timeout=self.config.REQUEST_TIMEOUT)
            response.raise_for_status()
            
            soup = BeautifulSoup(response.text, 'html.parser')
            problem_links = soup.find_all('a', href=re.compile(r'/problem/[A-Z0-9]+'))
            
            problem_ids = []
            for link in problem_links:
                href = link.get('href')
                if href:
                    problem_id = href.split('/')[-1]
                    problem_ids.append(problem_id)
            
            logger.info(f"获取到 {len(problem_ids)} 个题目ID")
            return problem_ids
            
        except Exception as e:
            logger.error(f"获取题目列表失败: {e}")
            return []
    
    def get_problem_detail(self, problem_id: str) -> Optional[LuoguProblem]:
        """获取题目详情"""
        try:
            url = f"{self.config.LUOGU_PROBLEM_URL}/{problem_id}"
            logger.info(f"获取题目详情: {url}")
            
            response = self.session.get(url, timeout=self.config.REQUEST_TIMEOUT)
            response.raise_for_status()
            
            soup = BeautifulSoup(response.text, 'html.parser')
            
            # 解析题目信息
            problem = self._parse_problem_page(soup, problem_id)
            
            if problem:
                # 检查是否为非编程题
                if problem.problem_type in self.config.PROBLEM_TYPES:
                    logger.info(f"成功解析非编程题: {problem_id}")
                    return problem
                else:
                    logger.info(f"跳过编程题: {problem_id}")
                    return None
            
            return None
            
        except Exception as e:
            logger.error(f"获取题目详情失败 {problem_id}: {e}")
            return None
    
    def _parse_problem_page(self, soup: BeautifulSoup, problem_id: str) -> Optional[LuoguProblem]:
        """解析题目页面"""
        try:
            # 获取题目标题
            title_elem = soup.find('h1', class_='lfe-h1')
            title = title_elem.get_text().strip() if title_elem else f"题目 {problem_id}"
            
            # 获取题目内容
            content_elem = soup.find('div', class_='am-article-bd')
            content = content_elem.get_text().strip() if content_elem else ""
            
            # 判断题目类型
            problem_type = self._detect_problem_type(soup)
            
            # 获取难度
            difficulty = self._extract_difficulty(soup)
            
            # 获取标签
            tags = self._extract_tags(soup)
            
            # 获取选项（如果是选择题）
            options = []
            if problem_type == "choice":
                options = self._extract_options(soup)
            
            # 获取答案
            answer = self._extract_answer(soup, problem_type)
            
            # 获取解析
            explanation = self._extract_explanation(soup)
            
            # 获取来源
            source = self._extract_source(soup)
            
            now = datetime.now()
            return LuoguProblem(
                luogu_id=problem_id,
                title=title,
                content=content,
                problem_type=problem_type,
                difficulty=difficulty,
                tags=tags,
                options=options,
                answer=answer,
                explanation=explanation,
                source=source,
                created_at=now,
                updated_at=now
            )
            
        except Exception as e:
            logger.error(f"解析题目页面失败 {problem_id}: {e}")
            return None
    
    def _detect_problem_type(self, soup: BeautifulSoup) -> str:
        """检测题目类型"""
        # 检查是否有选项（选择题）
        if soup.find('div', class_='am-form-group') and soup.find_all('input', type='radio'):
            return "choice"
        
        # 检查是否有填空题
        if soup.find('input', type='text') or soup.find('textarea'):
            return "fill"
        
        # 检查是否有判断题
        if soup.find_all('input', type='radio') and len(soup.find_all('input', type='radio')) == 2:
            return "judge"
        
        # 默认为编程题
        return "programming"
    
    def _extract_difficulty(self, soup: BeautifulSoup) -> str:
        """提取难度"""
        difficulty_elem = soup.find('span', class_='am-badge')
        if difficulty_elem:
            difficulty = difficulty_elem.get_text().strip()
            if difficulty in self.config.DIFFICULTY_LEVELS:
                return difficulty
        return "未知"
    
    def _extract_tags(self, soup: BeautifulSoup) -> List[str]:
        """提取标签"""
        tags = []
        tag_elems = soup.find_all('a', class_='am-badge')
        for tag_elem in tag_elems:
            tag = tag_elem.get_text().strip()
            if tag and tag not in self.config.DIFFICULTY_LEVELS:
                tags.append(tag)
        return tags
    
    def _extract_options(self, soup: BeautifulSoup) -> List[LuoguProblemOption]:
        """提取选项"""
        options = []
        option_elems = soup.find_all('div', class_='am-form-group')
        
        for i, elem in enumerate(option_elems):
            label = elem.find('label')
            if label:
                key = chr(65 + i)  # A, B, C, D...
                value = label.get_text().strip()
                options.append(LuoguProblemOption(key=key, value=value))
        
        return options
    
    def _extract_answer(self, soup: BeautifulSoup, problem_type: str) -> Any:
        """提取答案"""
        # 这里需要根据实际页面结构来提取答案
        # 由于洛谷的答案通常在隐藏区域，这里提供一个基础实现
        if problem_type == "choice":
            # 选择题答案通常是A、B、C、D中的一个或多个
            return "A"  # 默认答案，实际需要根据页面解析
        elif problem_type == "judge":
            # 判断题答案通常是true或false
            return True
        elif problem_type == "fill":
            # 填空题答案通常是字符串
            return ""
        else:
            return None
    
    def _extract_explanation(self, soup: BeautifulSoup) -> str:
        """提取解析"""
        # 查找解析部分
        explanation_elem = soup.find('div', class_='am-article-bd')
        if explanation_elem:
            return explanation_elem.get_text().strip()
        return ""
    
    def _extract_source(self, soup: BeautifulSoup) -> str:
        """提取来源"""
        source_elem = soup.find('div', class_='am-article-meta')
        if source_elem:
            return source_elem.get_text().strip()
        return "洛谷"
    
    def crawl_problems(self, max_problems: int = None) -> CrawlResult:
        """爬取题目"""
        start_time = datetime.now()
        problems = []
        error_count = 0
        
        if max_problems is None:
            max_problems = self.config.MAX_PROBLEMS_PER_RUN
        
        logger.info(f"开始爬取洛谷题目，最大数量: {max_problems}")
        
        try:
            # 获取题目列表
            problem_ids = []
            page = 1
            
            while len(problem_ids) < max_problems:
                page_ids = self.get_problem_list(page=page)
                if not page_ids:
                    break
                
                problem_ids.extend(page_ids)
                page += 1
                
                # 随机延迟
                time.sleep(self._get_random_delay())
                self._change_user_agent()
            
            # 限制题目数量
            problem_ids = problem_ids[:max_problems]
            
            # 爬取每个题目的详情
            for i, problem_id in enumerate(problem_ids):
                try:
                    logger.info(f"爬取题目 {i+1}/{len(problem_ids)}: {problem_id}")
                    
                    problem = self.get_problem_detail(problem_id)
                    if problem:
                        # 保存到数据库
                        if self.db.save_problem(problem):
                            problems.append(problem)
                            logger.info(f"成功保存题目: {problem_id}")
                        else:
                            error_count += 1
                            logger.error(f"保存题目失败: {problem_id}")
                    else:
                        logger.info(f"跳过题目: {problem_id}")
                    
                    # 随机延迟
                    time.sleep(self._get_random_delay())
                    self._change_user_agent()
                    
                except Exception as e:
                    error_count += 1
                    logger.error(f"爬取题目失败 {problem_id}: {e}")
                    continue
            
            end_time = datetime.now()
            
            # 保存爬取日志
            self.db.save_crawl_log(
                start_time=start_time,
                end_time=end_time,
                total_count=len(problem_ids),
                success_count=len(problems),
                error_count=error_count,
                status="completed",
                message=f"成功爬取 {len(problems)} 个题目"
            )
            
            return CrawlResult(
                success=True,
                message=f"成功爬取 {len(problems)} 个题目",
                problems=problems,
                total_count=len(problem_ids),
                error_count=error_count,
                start_time=start_time,
                end_time=end_time
            )
            
        except Exception as e:
            end_time = datetime.now()
            logger.error(f"爬取过程失败: {e}")
            
            # 保存错误日志
            self.db.save_crawl_log(
                start_time=start_time,
                end_time=end_time,
                total_count=0,
                success_count=len(problems),
                error_count=error_count,
                status="error",
                message=str(e)
            )
            
            return CrawlResult(
                success=False,
                message=f"爬取失败: {e}",
                problems=problems,
                total_count=0,
                error_count=error_count,
                start_time=start_time,
                end_time=end_time
            )
