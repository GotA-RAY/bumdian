import { useParams, Link } from 'react-router-dom'
import { PlayIcon, DocumentTextIcon } from '@heroicons/react/24/outline'

const ProblemDetail = () => {
  const { id } = useParams()

  // 模拟题目数据
  const problem = {
    id: '1',
    title: 'Hello World',
    difficulty: 1,
    tags: ['基础', '输出'],
    source: 'luogu',
    description: `## 题目描述

请输出一行字符串 "Hello, World!"。

## 输入格式

无

## 输出格式

输出一行字符串 "Hello, World!"。

## 样例

### 输入
\`\`\`
\`\`\`

### 输出
\`\`\`
Hello, World!
\`\`\`

## 提示

这是你的第一个编程题目，加油！`,
    timeLimit: 1000,
    memoryLimit: 128,
    testCases: [
      {
        input: '',
        output: 'Hello, World!',
        description: '基本测试'
      }
    ]
  }

  return (
    <div className="max-w-7xl mx-auto">
      {/* 题目头部 */}
      <div className="bg-white rounded-xl shadow-sm border border-gray-200 p-6 mb-6">
        <div className="flex items-center justify-between mb-4">
          <div>
            <h1 className="text-3xl font-bold text-gray-900 mb-2">{problem.title}</h1>
            <div className="flex items-center gap-4 text-sm text-gray-600">
              <span className={`px-2 py-1 rounded text-xs font-medium ${
                problem.difficulty === 1 ? 'bg-green-100 text-green-700' :
                problem.difficulty === 2 ? 'bg-blue-100 text-blue-700' :
                problem.difficulty === 3 ? 'bg-yellow-100 text-yellow-700' :
                problem.difficulty === 4 ? 'bg-orange-100 text-orange-700' :
                'bg-red-100 text-red-700'
              }`}>
                {problem.difficulty === 1 ? '入门' : 
                 problem.difficulty === 2 ? '简单' :
                 problem.difficulty === 3 ? '中等' :
                 problem.difficulty === 4 ? '困难' : '专家'}
              </span>
              <span>时间限制: {problem.timeLimit}ms</span>
              <span>内存限制: {problem.memoryLimit}MB</span>
              <span>来源: {problem.source === 'luogu' ? '洛谷' : '本地'}</span>
            </div>
          </div>
          <Link
            to={`/editor/${problem.id}`}
            className="btn-primary inline-flex items-center"
          >
            <PlayIcon className="w-5 h-5 mr-2" />
            开始编程
          </Link>
        </div>
        
        <div className="flex flex-wrap gap-2">
          {problem.tags.map(tag => (
            <span
              key={tag}
              className="px-3 py-1 bg-gray-100 text-gray-700 text-sm rounded-full"
            >
              {tag}
            </span>
          ))}
        </div>
      </div>

      {/* 题目内容 */}
      <div className="grid lg:grid-cols-3 gap-6">
        {/* 题目描述 */}
        <div className="lg:col-span-2">
          <div className="card">
            <div className="flex items-center gap-2 mb-4">
              <DocumentTextIcon className="w-5 h-5 text-gray-500" />
              <h2 className="text-xl font-semibold text-gray-900">题目描述</h2>
            </div>
            <div className="prose prose-sm max-w-none">
              <div className="whitespace-pre-wrap text-gray-700 leading-relaxed">
                {problem.description}
              </div>
            </div>
          </div>
        </div>

        {/* 侧边栏 */}
        <div className="space-y-6">
          {/* 测试用例 */}
          <div className="card">
            <h3 className="text-lg font-semibold text-gray-900 mb-4">测试用例</h3>
            <div className="space-y-3">
              {problem.testCases.map((testCase, index) => (
                <div key={index} className="border border-gray-200 rounded-lg p-3">
                  <div className="text-sm font-medium text-gray-700 mb-2">
                    测试用例 {index + 1}
                  </div>
                  <div className="space-y-2 text-sm">
                    <div>
                      <span className="font-medium text-gray-600">输入:</span>
                      <pre className="mt-1 bg-gray-50 p-2 rounded text-xs font-mono">
                        {testCase.input || '(无)'}
                      </pre>
                    </div>
                    <div>
                      <span className="font-medium text-gray-600">输出:</span>
                      <pre className="mt-1 bg-gray-50 p-2 rounded text-xs font-mono">
                        {testCase.output}
                      </pre>
                    </div>
                  </div>
                </div>
              ))}
            </div>
          </div>

          {/* 相关题目 */}
          <div className="card">
            <h3 className="text-lg font-semibold text-gray-900 mb-4">相关题目</h3>
            <div className="space-y-2">
              <Link
                to="/problems/2"
                className="block p-3 rounded-lg border border-gray-200 hover:border-primary-300 hover:bg-primary-50 transition-colors"
              >
                <div className="font-medium text-gray-900">A + B Problem</div>
                <div className="text-sm text-gray-600">基础数学运算</div>
              </Link>
              <Link
                to="/problems/3"
                className="block p-3 rounded-lg border border-gray-200 hover:border-primary-300 hover:bg-primary-50 transition-colors"
              >
                <div className="font-medium text-gray-900">斐波那契数列</div>
                <div className="text-sm text-gray-600">递归算法</div>
              </Link>
            </div>
          </div>
        </div>
      </div>
    </div>
  )
}

export default ProblemDetail
