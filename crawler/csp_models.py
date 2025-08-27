from dataclasses import dataclass, field
from typing import List, Optional, Dict, Any
from datetime import datetime
from enum import Enum

class CSPLevel(Enum):
    """CSP级别"""
    CSP_J = "CSP-J"  # 入门级
    CSP_S = "CSP-S"  # 提高级
    CSP_J_S = "CSP-J/S"  # 通用

class ProblemType(Enum):
    """题目类型"""
    CHOICE = "choice"  # 选择题
    FILL = "fill"      # 填空题
    JUDGE = "judge"    # 判断题
    PROGRAMMING = "programming"  # 编程题

class Difficulty(Enum):
    """难度等级"""
    BEGINNER = "入门"
    POPULAR = "普及"
    ADVANCED = "提高"
    PROVINCIAL = "省选"
    NOI = "NOI"

@dataclass
class CSPProblemOption:
    """CSP题目选项"""
    key: str  # 选项标识 (A, B, C, D)
    value: str  # 选项内容
    is_correct: bool = False  # 是否为正确答案

@dataclass
class CSPProblem:
    """CSP题目模型"""
    # 基本信息
    luogu_id: str  # 洛谷题目ID
    title: str  # 题目标题
    content: str  # 题目内容
    problem_type: ProblemType  # 题目类型
    
    # CSP相关信息
    csp_level: Optional[CSPLevel] = None  # CSP级别
    difficulty: Optional[Difficulty] = None  # 难度等级
    tags: List[str] = field(default_factory=list)  # 标签列表
    
    # 题目选项（选择题）
    options: List[CSPProblemOption] = field(default_factory=list)
    
    # 答案和解析
    answer: Optional[str] = None  # 答案
    explanation: Optional[str] = None  # 解析
    
    # 元数据
    source: str = "洛谷CSP"  # 来源
    created_at: datetime = field(default_factory=datetime.now)
    updated_at: datetime = field(default_factory=datetime.now)
    
    # 爬取信息
    crawl_status: str = "pending"  # 爬取状态: pending, success, failed
    error_message: Optional[str] = None  # 错误信息
    
    def to_dict(self) -> Dict[str, Any]:
        """转换为字典格式"""
        return {
            "luogu_id": self.luogu_id,
            "title": self.title,
            "content": self.content,
            "problem_type": self.problem_type.value,
            "csp_level": self.csp_level.value if self.csp_level else None,
            "difficulty": self.difficulty.value if self.difficulty else None,
            "tags": self.tags,
            "options": [{"key": opt.key, "value": opt.value, "is_correct": opt.is_correct} for opt in self.options],
            "answer": self.answer,
            "explanation": self.explanation,
            "source": self.source,
            "created_at": self.created_at.isoformat(),
            "updated_at": self.updated_at.isoformat(),
            "crawl_status": self.crawl_status,
            "error_message": self.error_message
        }

@dataclass
class CSPCrawlResult:
    """CSP爬取结果"""
    success: bool
    message: str
    problems: List[CSPProblem]
    total_count: int
    success_count: int
    error_count: int
    start_time: datetime
    end_time: datetime
    
    def to_dict(self) -> Dict[str, Any]:
        """转换为字典格式"""
        return {
            "success": self.success,
            "message": self.message,
            "problems": [problem.to_dict() for problem in self.problems],
            "total_count": self.total_count,
            "success_count": self.success_count,
            "error_count": self.error_count,
            "start_time": self.start_time.isoformat(),
            "end_time": self.end_time.isoformat()
        }

@dataclass
class CSPCategory:
    """CSP分类"""
    name: str  # 分类名称
    level: CSPLevel  # CSP级别
    tags: List[str]  # 相关标签
    problem_count: int = 0  # 题目数量
    
    def to_dict(self) -> Dict[str, Any]:
        """转换为字典格式"""
        return {
            "name": self.name,
            "level": self.level.value,
            "tags": self.tags,
            "problem_count": self.problem_count
        }
