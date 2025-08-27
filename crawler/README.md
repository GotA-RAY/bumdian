# 洛谷爬虫工具

一个用于爬取洛谷非编程题目的Python爬虫工具，支持将数据同步到Go后端。

## 功能特性

- 🕷️ **智能爬取**: 自动识别和爬取洛谷的选择题、填空题、判断题
- 🗄️ **本地存储**: 使用SQLite数据库本地存储爬取的数据
- 🔄 **API同步**: 支持将数据同步到Go后端API
- 📊 **统计信息**: 提供详细的爬取和同步统计
- 🛡️ **反爬虫**: 随机延迟、用户代理轮换等反爬虫措施
- 📝 **日志记录**: 完整的操作日志记录

## 支持的题目类型

- **选择题** (`choice`): 单选题、多选题
- **填空题** (`fill`): 填空题
- **判断题** (`judge`): 判断题

## 安装依赖

```bash
pip install -r requirements.txt
```

## 配置

创建 `.env` 文件来配置爬虫：

```env
# 后端API配置
BACKEND_API_URL=http://localhost:8080/api
BACKEND_API_KEY=your_api_key_here

# 爬虫配置
MAX_PROBLEMS_PER_RUN=100
CRAWL_INTERVAL_HOURS=24

# 日志配置
LOG_LEVEL=INFO
```

## 使用方法

### 1. 爬取题目

```bash
# 爬取50个题目（默认）
python main.py crawl

# 爬取指定数量的题目
python main.py crawl --max-problems 100

# 爬取指定类型的题目
python main.py crawl --type choice
```

### 2. 同步到后端

```bash
# 同步所有题目到后端
python main.py sync

# 同步指定类型的题目
python main.py sync --type choice
```

### 3. 查看统计信息

```bash
python main.py stats
```

### 4. 完整流程（爬取+同步）

```bash
# 执行完整流程
python main.py full --max-problems 50
```

### 5. 直接运行（默认爬取）

```bash
python main.py --max-problems 30
```

## 项目结构

```
crawler/
├── main.py              # 主程序入口
├── config.py            # 配置文件
├── models.py            # 数据模型
├── database.py          # 数据库操作
├── luogu_crawler.py     # 洛谷爬虫核心
├── api_sync.py          # API同步模块
├── requirements.txt     # Python依赖
├── README.md           # 说明文档
└── .env                # 环境变量配置
```

## 数据库结构

### luogu_problems 表

| 字段 | 类型 | 说明 |
|------|------|------|
| id | INTEGER | 主键 |
| luogu_id | TEXT | 洛谷题目ID |
| title | TEXT | 题目标题 |
| content | TEXT | 题目内容 |
| problem_type | TEXT | 题目类型 |
| difficulty | TEXT | 难度等级 |
| tags | TEXT | 标签（JSON） |
| options | TEXT | 选项（JSON） |
| answer | TEXT | 答案（JSON） |
| explanation | TEXT | 解析 |
| source | TEXT | 来源 |
| is_active | BOOLEAN | 是否激活 |
| created_at | TIMESTAMP | 创建时间 |
| updated_at | TIMESTAMP | 更新时间 |

### crawl_logs 表

| 字段 | 类型 | 说明 |
|------|------|------|
| id | INTEGER | 主键 |
| start_time | TIMESTAMP | 开始时间 |
| end_time | TIMESTAMP | 结束时间 |
| total_count | INTEGER | 总数量 |
| success_count | INTEGER | 成功数量 |
| error_count | INTEGER | 错误数量 |
| status | TEXT | 状态 |
| message | TEXT | 消息 |

## API接口

爬虫会向Go后端发送以下API请求：

### POST /api/luogu/problems

创建或更新洛谷题目：

```json
{
  "luogu_id": "P1001",
  "title": "题目标题",
  "content": "题目内容",
  "type": "choice",
  "difficulty": "入门",
  "tags": ["基础", "数学"],
  "options": [
    {"key": "A", "value": "选项A"},
    {"key": "B", "value": "选项B"}
  ],
  "answer": "A",
  "explanation": "解析内容",
  "source": "洛谷"
}
```

### GET /api/luogu/stats

获取后端统计信息：

```json
{
  "total_problems": 100,
  "last_updated": "2024-01-01T00:00:00Z"
}
```

### GET /api/health

检查后端健康状态。

## 注意事项

1. **遵守robots.txt**: 爬虫会遵守洛谷的robots.txt规则
2. **请求频率**: 默认请求间隔1-3秒，避免对服务器造成压力
3. **数据准确性**: 由于洛谷页面结构可能变化，解析逻辑可能需要调整
4. **法律合规**: 请确保爬取行为符合相关法律法规和网站使用条款

## 故障排除

### 常见问题

1. **导入错误**: 确保已安装所有依赖包
2. **网络超时**: 检查网络连接，适当增加超时时间
3. **解析失败**: 洛谷页面结构可能已更新，需要调整解析逻辑
4. **API同步失败**: 检查后端服务是否正常运行

### 日志文件

爬虫运行日志保存在 `crawler.log` 文件中，可以查看详细的运行信息。

## 开发计划

- [ ] 支持更多题目类型
- [ ] 添加定时任务功能
- [ ] 支持分布式爬取
- [ ] 添加Web管理界面
- [ ] 支持数据导出功能

## 许可证

MIT License
