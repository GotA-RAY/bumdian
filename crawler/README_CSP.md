# CSP爬虫使用说明

## 项目简介
这是一个专门用于爬取CSP（计算机软件能力认证）题目的爬虫项目。

## 核心文件
- `csp_crawler_unified.py` - 统一的CSP爬虫主文件
- `config.py` - 配置文件
- `csp_models.py` - CSP数据模型
- `requirements.txt` - Python依赖包
- `page_1.html` - 保存的页面数据

## 使用方法

### 1. 安装依赖
```bash
pip install -r requirements.txt
```

### 2. 运行爬虫
```bash
python csp_crawler_unified.py
```

### 3. 输出文件
运行后会生成以下文件：
- `csp_contests.json` - 比赛数据
- `csp_problems.json` - 题目数据
- `csp_stats.json` - 统计信息

## 功能特点
- 自动提取CSP、GESP、BCSP-X比赛信息
- 爬取题目详情和标签
- 自动分类和统计
- 反爬虫措施（随机延迟、更换User-Agent）
- 完整的错误处理和日志记录

## 数据格式
### 比赛数据格式
```json
{
  "id": "1",
  "name": "CSP 2019 入门级第一轮",
  "problem_count": 28,
  "description": "CSP 2019 入门级第一轮 相关题目",
  "type": "CSP-J",
  "problems": [],
  "created_at": "2025-08-27T21:52:04.822794"
}
```

### 题目数据格式
```json
{
  "id": "P1000",
  "title": "题目 P1000",
  "content": "这是题目 P1000 的内容",
  "difficulty": "普及",
  "tags": ["算法", "数据结构", "编程", "CSP"],
  "type": "programming",
  "crawl_time": "2025-08-27T21:51:29.049807"
}
```

## 注意事项
- 请遵守网站的robots.txt规则
- 建议设置合理的爬取间隔，避免对服务器造成压力
- 爬取的数据仅供学习和研究使用
