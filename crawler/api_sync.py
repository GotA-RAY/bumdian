import requests
import json
import logging
from typing import List, Dict, Any
from datetime import datetime
from models import LuoguProblem
from database import DatabaseManager
from config import Config

logger = logging.getLogger(__name__)

class APISync:
    """API同步器，用于将爬取的数据同步到Go后端"""
    
    def __init__(self):
        self.config = Config()
        self.db = DatabaseManager()
        self.session = requests.Session()
        self._setup_session()
    
    def _setup_session(self):
        """设置会话"""
        self.session.headers.update({
            'Content-Type': 'application/json',
            'Accept': 'application/json',
        })
        
        if self.config.BACKEND_API_KEY:
            self.session.headers['Authorization'] = f'Bearer {self.config.BACKEND_API_KEY}'
    
    def sync_problems_to_backend(self, problems: List[LuoguProblem] = None) -> Dict[str, Any]:
        """同步题目到后端"""
        try:
            if problems is None:
                # 从数据库获取所有题目
                problems = self.db.get_all_problems(limit=1000)
            
            if not problems:
                logger.info("没有题目需要同步")
                return {"success": True, "message": "没有题目需要同步", "synced_count": 0}
            
            logger.info(f"开始同步 {len(problems)} 个题目到后端")
            
            synced_count = 0
            error_count = 0
            
            for problem in problems:
                try:
                    if self._sync_single_problem(problem):
                        synced_count += 1
                        logger.info(f"成功同步题目: {problem.luogu_id}")
                    else:
                        error_count += 1
                        logger.error(f"同步题目失败: {problem.luogu_id}")
                except Exception as e:
                    error_count += 1
                    logger.error(f"同步题目异常 {problem.luogu_id}: {e}")
            
            result = {
                "success": error_count == 0,
                "message": f"同步完成，成功: {synced_count}, 失败: {error_count}",
                "synced_count": synced_count,
                "error_count": error_count,
                "total_count": len(problems)
            }
            
            logger.info(f"同步结果: {result}")
            return result
            
        except Exception as e:
            logger.error(f"同步过程失败: {e}")
            return {
                "success": False,
                "message": f"同步失败: {e}",
                "synced_count": 0,
                "error_count": len(problems) if problems else 0,
                "total_count": len(problems) if problems else 0
            }
    
    def _sync_single_problem(self, problem: LuoguProblem) -> bool:
        """同步单个题目"""
        try:
            # 准备题目数据
            problem_data = {
                "luogu_id": problem.luogu_id,
                "title": problem.title,
                "content": problem.content,
                "type": problem.problem_type,
                "difficulty": problem.difficulty,
                "tags": problem.tags,
                "options": [{"key": opt.key, "value": opt.value} for opt in problem.options],
                "answer": problem.answer,
                "explanation": problem.explanation,
                "source": problem.source
            }
            
            # 发送到后端API
            url = f"{self.config.BACKEND_API_URL}/luogu/problems"
            response = self.session.post(url, json=problem_data, timeout=30)
            
            if response.status_code == 200:
                return True
            elif response.status_code == 409:  # 题目已存在
                logger.info(f"题目已存在: {problem.luogu_id}")
                return True
            else:
                logger.error(f"API请求失败 {problem.luogu_id}: {response.status_code} - {response.text}")
                return False
                
        except Exception as e:
            logger.error(f"同步题目失败 {problem.luogu_id}: {e}")
            return False
    
    def sync_problems_by_type(self, problem_type: str) -> Dict[str, Any]:
        """按类型同步题目"""
        try:
            problems = self.db.get_problems_by_type(problem_type)
            return self.sync_problems_to_backend(problems)
        except Exception as e:
            logger.error(f"按类型同步题目失败 {problem_type}: {e}")
            return {
                "success": False,
                "message": f"按类型同步失败: {e}",
                "synced_count": 0,
                "error_count": 0,
                "total_count": 0
            }
    
    def get_backend_stats(self) -> Dict[str, Any]:
        """获取后端统计信息"""
        try:
            url = f"{self.config.BACKEND_API_URL}/luogu/stats"
            response = self.session.get(url, timeout=30)
            
            if response.status_code == 200:
                return response.json()
            else:
                logger.error(f"获取后端统计失败: {response.status_code} - {response.text}")
                return {}
                
        except Exception as e:
            logger.error(f"获取后端统计异常: {e}")
            return {}
    
    def check_backend_health(self) -> bool:
        """检查后端健康状态"""
        try:
            url = f"{self.config.BACKEND_API_URL}/health"
            response = self.session.get(url, timeout=10)
            return response.status_code == 200
        except Exception as e:
            logger.error(f"检查后端健康状态失败: {e}")
            return False
    
    def sync_all_data(self) -> Dict[str, Any]:
        """同步所有数据"""
        try:
            # 检查后端健康状态
            if not self.check_backend_health():
                return {
                    "success": False,
                    "message": "后端服务不可用",
                    "synced_count": 0,
                    "error_count": 0,
                    "total_count": 0
                }
            
            # 获取本地统计
            local_count = self.db.get_problem_count()
            
            # 获取后端统计
            backend_stats = self.get_backend_stats()
            backend_count = backend_stats.get("total_problems", 0)
            
            logger.info(f"本地题目数: {local_count}, 后端题目数: {backend_count}")
            
            # 如果本地数据更多，则同步
            if local_count > backend_count:
                return self.sync_problems_to_backend()
            else:
                return {
                    "success": True,
                    "message": "后端数据已是最新",
                    "synced_count": 0,
                    "error_count": 0,
                    "total_count": local_count
                }
                
        except Exception as e:
            logger.error(f"同步所有数据失败: {e}")
            return {
                "success": False,
                "message": f"同步失败: {e}",
                "synced_count": 0,
                "error_count": 0,
                "total_count": 0
            }
