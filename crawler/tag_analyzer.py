#!/usr/bin/env python3
"""
题目标签分析工具 - 为已爬取的题目自动生成标签
"""

import json
import re
import logging
from typing import List, Dict, Any

# 设置日志
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)

class TagAnalyzer:
    """题目标签分析器"""
    
    def __init__(self):
        # 定义标签关键词映射
        self.tag_keywords = {
            '算法': ['算法', '排序', '查找', '递归', '分治', '贪心', '动态规划', '回溯', '分支限界'],
            '数据结构': ['数组', '链表', '栈', '队列', '树', '图', '堆', '哈希表', '二叉树', '红黑树', 'B树'],
            '编程语言': ['C++', 'Java', 'Python', 'C语言', '语法', '变量', '函数', '类', '指针', '引用'],
            '计算机基础': ['CPU', '内存', '硬盘', '操作系统', '网络', '数据库', '编译原理', '计算机组成'],
            '数学': ['数学', '概率', '统计', '组合', '排列', '数论', '几何', '代数', '微积分'],
            '逻辑': ['逻辑', '推理', '判断', '条件', '循环', '分支', '布尔', '真值表'],
            '字符串': ['字符串', '字符', '文本', '匹配', '替换', '分割', '连接'],
            '文件操作': ['文件', '读写', '输入输出', '流', '缓冲区', '目录'],
            '网络': ['网络', '协议', 'TCP', 'UDP', 'HTTP', 'IP', 'DNS', '路由器'],
            '数据库': ['数据库', 'SQL', '关系', '表', '查询', '索引', '事务'],
            '操作系统': ['进程', '线程', '调度', '内存管理', '文件系统', '死锁'],
            '编译原理': ['编译器', '解释器', '语法分析', '词法分析', '语义分析'],
            '复杂度': ['时间复杂度', '空间复杂度', 'O(n)', 'O(log n)', 'O(1)', '效率'],
            '位运算': ['位运算', '与', '或', '非', '异或', '左移', '右移', '位操作'],
            '进制': ['二进制', '八进制', '十进制', '十六进制', '进制转换'],
            '编码': ['编码', 'ASCII', 'UTF-8', 'Unicode', '字符编码'],
            '面向对象': ['类', '对象', '继承', '封装', '多态', '接口', '抽象'],
            '设计模式': ['设计模式', '单例', '工厂', '观察者', '策略'],
            '软件工程': ['软件工程', '需求分析', '设计', '测试', '维护', '版本控制'],
            '信息安全': ['安全', '加密', '解密', '密码', '认证', '授权', '漏洞'],
            '人工智能': ['人工智能', '机器学习', '深度学习', '神经网络', '算法优化']
        }
        
        # 比赛类型标签
        self.contest_tags = {
            'NOIP': ['NOIP', '全国信息学奥林匹克联赛'],
            'CSP-J': ['CSP-J', '入门级', '初级'],
            'CSP-S': ['CSP-S', '提高级', '高级'],
            'GESP': ['GESP', '图形化编程'],
            'BCSP-X': ['BCSP-X', '基础编程'],
            'NOI': ['NOI', '全国信息学奥林匹克竞赛']
        }
    
    def analyze_problem_content(self, content: str, contest_type: str) -> List[str]:
        """分析题目内容，生成标签"""
        tags = []
        content_lower = content.lower()
        
        # 根据比赛类型添加标签
        for contest_tag, keywords in self.contest_tags.items():
            if any(keyword.lower() in content_lower for keyword in keywords):
                tags.append(contest_tag)
        
        # 根据内容关键词添加标签
        for tag, keywords in self.tag_keywords.items():
            if any(keyword in content for keyword in keywords):
                tags.append(tag)
        
        # 特殊规则
        if re.search(r'\d+\s*[+\-*/]\s*\d+', content):
            tags.append('数学运算')
        
        if re.search(r'[a-zA-Z]\s*[=<>]\s*[a-zA-Z0-9]', content):
            tags.append('变量赋值')
        
        if '循环' in content or 'for' in content or 'while' in content:
            tags.append('循环结构')
        
        if 'if' in content or '条件' in content or '判断' in content:
            tags.append('条件判断')
        
        if '数组' in content or '[' in content and ']' in content:
            tags.append('数组操作')
        
        if '指针' in content or '*' in content:
            tags.append('指针操作')
        
        if '函数' in content or '调用' in content:
            tags.append('函数调用')
        
        # 去重并返回
        return list(set(tags))
    
    def analyze_problems(self, problems_file: str = 'csp_problems.json', 
                        contests_file: str = 'csp_contests.json') -> Dict[str, Any]:
        """分析所有题目的标签"""
        try:
            # 读取题目数据
            with open(problems_file, 'r', encoding='utf-8') as f:
                problems = json.load(f)
            
            # 读取比赛数据
            with open(contests_file, 'r', encoding='utf-8') as f:
                contests = json.load(f)
            
            # 创建比赛ID到类型的映射
            contest_type_map = {contest['id']: contest['type'] for contest in contests}
            
            # 分析每个题目
            tagged_problems = []
            tag_statistics = {}
            
            for problem in problems:
                contest_type = contest_type_map.get(problem['contest_id'], '其他')
                content = problem.get('content', '')
                
                # 生成标签
                tags = self.analyze_problem_content(content, contest_type)
                
                # 更新题目数据
                problem['tags'] = tags
                problem['contest_type'] = contest_type
                tagged_problems.append(problem)
                
                # 统计标签
                for tag in tags:
                    if tag not in tag_statistics:
                        tag_statistics[tag] = 0
                    tag_statistics[tag] += 1
            
            # 生成分析报告
            report = {
                'total_problems': len(tagged_problems),
                'tag_statistics': tag_statistics,
                'most_common_tags': sorted(tag_statistics.items(), key=lambda x: x[1], reverse=True)[:10],
                'contest_type_distribution': {}
            }
            
            # 统计比赛类型分布
            for problem in tagged_problems:
                contest_type = problem['contest_type']
                if contest_type not in report['contest_type_distribution']:
                    report['contest_type_distribution'][contest_type] = 0
                report['contest_type_distribution'][contest_type] += 1
            
            return {
                'problems': tagged_problems,
                'report': report
            }
            
        except Exception as e:
            logger.error(f"分析题目标签失败: {e}")
            return None
    
    def save_tagged_problems(self, tagged_data: Dict[str, Any], 
                           output_file: str = 'csp_problems_tagged.json'):
        """保存带标签的题目数据"""
        try:
            with open(output_file, 'w', encoding='utf-8') as f:
                json.dump(tagged_data['problems'], f, ensure_ascii=False, indent=2)
            
            logger.info(f"带标签的题目数据已保存到: {output_file}")
            
            # 保存分析报告
            report_file = 'tag_analysis_report.json'
            with open(report_file, 'w', encoding='utf-8') as f:
                json.dump(tagged_data['report'], f, ensure_ascii=False, indent=2)
            
            logger.info(f"标签分析报告已保存到: {report_file}")
            
        except Exception as e:
            logger.error(f"保存带标签数据失败: {e}")
    
    def print_analysis_report(self, report: Dict[str, Any]):
        """打印分析报告"""
        print("=" * 60)
        print("题目标签分析报告")
        print("=" * 60)
        print(f"总题目数: {report['total_problems']}")
        print()
        
        print("最常用标签 (前10个):")
        for tag, count in report['most_common_tags']:
            print(f"  {tag}: {count} 题")
        print()
        
        print("比赛类型分布:")
        for contest_type, count in report['contest_type_distribution'].items():
            print(f"  {contest_type}: {count} 题")
        print()
        
        print("所有标签统计:")
        for tag, count in sorted(report['tag_statistics'].items(), key=lambda x: x[1], reverse=True):
            print(f"  {tag}: {count} 题")
        print("=" * 60)

def main():
    """主函数"""
    analyzer = TagAnalyzer()
    
    logger.info("开始分析题目标签...")
    
    # 分析题目
    tagged_data = analyzer.analyze_problems()
    
    if tagged_data:
        # 保存结果
        analyzer.save_tagged_problems(tagged_data)
        
        # 打印报告
        analyzer.print_analysis_report(tagged_data['report'])
        
        logger.info("标签分析完成！")
    else:
        logger.error("标签分析失败！")

if __name__ == "__main__":
    main()