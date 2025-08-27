import sqlite3
import json
import logging
from typing import List, Optional, Dict, Any
from datetime import datetime
from models import LuoguProblem, LuoguProblemOption

logger = logging.getLogger(__name__)

class DatabaseManager:
    """数据库管理器"""
    
    def __init__(self, db_path: str = "luogu_problems.db"):
        self.db_path = db_path
        self.init_database()
    
    def init_database(self):
        """初始化数据库"""
        try:
            with sqlite3.connect(self.db_path) as conn:
                cursor = conn.cursor()
                
                # 创建洛谷题目表
                cursor.execute('''
                    CREATE TABLE IF NOT EXISTS luogu_problems (
                        id INTEGER PRIMARY KEY AUTOINCREMENT,
                        luogu_id TEXT UNIQUE NOT NULL,
                        title TEXT NOT NULL,
                        content TEXT,
                        problem_type TEXT NOT NULL,
                        difficulty TEXT,
                        tags TEXT,
                        options TEXT,
                        answer TEXT,
                        explanation TEXT,
                        source TEXT,
                        is_active BOOLEAN DEFAULT 1,
                        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                        updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
                    )
                ''')
                
                # 创建爬取日志表
                cursor.execute('''
                    CREATE TABLE IF NOT EXISTS crawl_logs (
                        id INTEGER PRIMARY KEY AUTOINCREMENT,
                        start_time TIMESTAMP,
                        end_time TIMESTAMP,
                        total_count INTEGER,
                        success_count INTEGER,
                        error_count INTEGER,
                        status TEXT,
                        message TEXT
                    )
                ''')
                
                conn.commit()
                logger.info("数据库初始化完成")
                
        except Exception as e:
            logger.error(f"数据库初始化失败: {e}")
            raise
    
    def save_problem(self, problem: LuoguProblem) -> bool:
        """保存题目到数据库"""
        try:
            with sqlite3.connect(self.db_path) as conn:
                cursor = conn.cursor()
                
                # 检查题目是否已存在
                cursor.execute("SELECT id FROM luogu_problems WHERE luogu_id = ?", (problem.luogu_id,))
                existing = cursor.fetchone()
                
                if existing:
                    # 更新现有题目
                    cursor.execute('''
                        UPDATE luogu_problems SET
                            title = ?, content = ?, problem_type = ?, difficulty = ?,
                            tags = ?, options = ?, answer = ?, explanation = ?, source = ?,
                            updated_at = CURRENT_TIMESTAMP
                        WHERE luogu_id = ?
                    ''', (
                        problem.title,
                        problem.content,
                        problem.problem_type,
                        problem.difficulty,
                        json.dumps(problem.tags, ensure_ascii=False),
                        json.dumps([{"key": opt.key, "value": opt.value} for opt in problem.options], ensure_ascii=False),
                        json.dumps(problem.answer, ensure_ascii=False),
                        problem.explanation,
                        problem.source,
                        problem.luogu_id
                    ))
                    logger.info(f"更新题目: {problem.luogu_id}")
                else:
                    # 插入新题目
                    cursor.execute('''
                        INSERT INTO luogu_problems (
                            luogu_id, title, content, problem_type, difficulty,
                            tags, options, answer, explanation, source
                        ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
                    ''', (
                        problem.luogu_id,
                        problem.title,
                        problem.content,
                        problem.problem_type,
                        problem.difficulty,
                        json.dumps(problem.tags, ensure_ascii=False),
                        json.dumps([{"key": opt.key, "value": opt.value} for opt in problem.options], ensure_ascii=False),
                        json.dumps(problem.answer, ensure_ascii=False),
                        problem.explanation,
                        problem.source
                    ))
                    logger.info(f"新增题目: {problem.luogu_id}")
                
                conn.commit()
                return True
                
        except Exception as e:
            logger.error(f"保存题目失败 {problem.luogu_id}: {e}")
            return False
    
    def get_problem(self, luogu_id: str) -> Optional[LuoguProblem]:
        """根据洛谷ID获取题目"""
        try:
            with sqlite3.connect(self.db_path) as conn:
                cursor = conn.cursor()
                cursor.execute("SELECT * FROM luogu_problems WHERE luogu_id = ?", (luogu_id,))
                row = cursor.fetchone()
                
                if row:
                    return self._row_to_problem(row)
                return None
                
        except Exception as e:
            logger.error(f"获取题目失败 {luogu_id}: {e}")
            return None
    
    def get_all_problems(self, limit: int = 100, offset: int = 0) -> List[LuoguProblem]:
        """获取所有题目"""
        try:
            with sqlite3.connect(self.db_path) as conn:
                cursor = conn.cursor()
                cursor.execute('''
                    SELECT * FROM luogu_problems 
                    WHERE is_active = 1 
                    ORDER BY created_at DESC 
                    LIMIT ? OFFSET ?
                ''', (limit, offset))
                
                rows = cursor.fetchall()
                return [self._row_to_problem(row) for row in rows]
                
        except Exception as e:
            logger.error(f"获取题目列表失败: {e}")
            return []
    
    def get_problems_by_type(self, problem_type: str) -> List[LuoguProblem]:
        """根据类型获取题目"""
        try:
            with sqlite3.connect(self.db_path) as conn:
                cursor = conn.cursor()
                cursor.execute('''
                    SELECT * FROM luogu_problems 
                    WHERE problem_type = ? AND is_active = 1 
                    ORDER BY created_at DESC
                ''', (problem_type,))
                
                rows = cursor.fetchall()
                return [self._row_to_problem(row) for row in rows]
                
        except Exception as e:
            logger.error(f"根据类型获取题目失败 {problem_type}: {e}")
            return []
    
    def get_problem_count(self) -> int:
        """获取题目总数"""
        try:
            with sqlite3.connect(self.db_path) as conn:
                cursor = conn.cursor()
                cursor.execute("SELECT COUNT(*) FROM luogu_problems WHERE is_active = 1")
                return cursor.fetchone()[0]
        except Exception as e:
            logger.error(f"获取题目总数失败: {e}")
            return 0
    
    def save_crawl_log(self, start_time: datetime, end_time: datetime, 
                      total_count: int, success_count: int, error_count: int,
                      status: str, message: str = ""):
        """保存爬取日志"""
        try:
            with sqlite3.connect(self.db_path) as conn:
                cursor = conn.cursor()
                cursor.execute('''
                    INSERT INTO crawl_logs (
                        start_time, end_time, total_count, success_count, 
                        error_count, status, message
                    ) VALUES (?, ?, ?, ?, ?, ?, ?)
                ''', (start_time, end_time, total_count, success_count, error_count, status, message))
                conn.commit()
                
        except Exception as e:
            logger.error(f"保存爬取日志失败: {e}")
    
    def _row_to_problem(self, row) -> LuoguProblem:
        """将数据库行转换为LuoguProblem对象"""
        try:
            # 解析选项
            options_data = json.loads(row[7]) if row[7] else []
            options = [LuoguProblemOption(key=opt["key"], value=opt["value"]) for opt in options_data]
            
            # 解析答案
            answer = json.loads(row[8]) if row[8] else None
            
            # 解析标签
            tags = json.loads(row[6]) if row[6] else []
            
            return LuoguProblem(
                luogu_id=row[1],
                title=row[2],
                content=row[3],
                problem_type=row[4],
                difficulty=row[5],
                tags=tags,
                options=options,
                answer=answer,
                explanation=row[9],
                source=row[10],
                created_at=datetime.fromisoformat(row[12]),
                updated_at=datetime.fromisoformat(row[13])
            )
        except Exception as e:
            logger.error(f"转换数据库行失败: {e}")
            raise
