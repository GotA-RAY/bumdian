from dataclasses import dataclass
from typing import List, Dict, Any, Optional
from datetime import datetime
import json

@dataclass
class LuoguProblemOption:
    """洛谷题目选项"""
    key: str  # 选项键（A, B, C, D）
    value: str  # 选项内容

@dataclass
class LuoguProblem:
    """洛谷题目数据模型"""
    luogu_id: str  # 洛谷题目ID
    title: str  # 题目标题
    content: str  # 题目内容
    problem_type: str  # 题目类型: choice, fill, judge
    difficulty: str  # 难度: 入门, 普及, 提高, 省选, NOI
    tags: List[str]  # 标签
    options: List[LuoguProblemOption]  # 选项
    answer: Any  # 答案
    explanation: str  # 解析
    source: str  # 来源
    created_at: datetime  # 创建时间
    updated_at: datetime  # 更新时间
    
    def to_dict(self) -> Dict[str, Any]:
        """转换为字典格式"""
        return {
            "luogu_id": self.luogu_id,
            "title": self.title,
            "content": self.content,
            "type": self.problem_type,
            "difficulty": self.difficulty,
            "tags": self.tags,
            "options": [{"key": opt.key, "value": opt.value} for opt in self.options],
            "answer": self.answer,
            "explanation": self.explanation,
            "source": self.source,
            "created_at": self.created_at.isoformat(),
            "updated_at": self.updated_at.isoformat()
        }
    
    def to_json(self) -> str:
        """转换为JSON格式"""
        return json.dumps(self.to_dict(), ensure_ascii=False, indent=2)
    
    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> 'LuoguProblem':
        """从字典创建实例"""
        return cls(
            luogu_id=data["luogu_id"],
            title=data["title"],
            content=data["content"],
            problem_type=data["type"],
            difficulty=data["difficulty"],
            tags=data.get("tags", []),
            options=[LuoguProblemOption(**opt) for opt in data.get("options", [])],
            answer=data.get("answer"),
            explanation=data.get("explanation", ""),
            source=data.get("source", ""),
            created_at=datetime.fromisoformat(data["created_at"]),
            updated_at=datetime.fromisoformat(data["updated_at"])
        )

@dataclass
class CrawlResult:
    """爬取结果"""
    success: bool
    message: str
    problems: List[LuoguProblem]
    total_count: int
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
            "error_count": self.error_count,
            "start_time": self.start_time.isoformat(),
            "end_time": self.end_time.isoformat(),
            "duration_seconds": (self.end_time - self.start_time).total_seconds()
        }
