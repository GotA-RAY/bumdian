import { useState } from 'react'
import { Link } from 'react-router-dom'
import { MagnifyingGlassIcon, FunnelIcon } from '@heroicons/react/24/outline'

const Problems = () => {
  const [searchTerm, setSearchTerm] = useState('')
  const [selectedDifficulty, setSelectedDifficulty] = useState('all')
  const [selectedTags, setSelectedTags] = useState<string[]>([])

  // 模拟数据
  const problems = [
    {
      id: '1',
      title: 'Hello World',
      difficulty: 1,
      tags: ['基础', '输出'],
      source: 'luogu',
      acceptanceRate: 95,
      solved: false
    },
    {
      id: '2',
      title: 'A + B Problem',
      difficulty: 1,
      tags: ['基础', '数学'],
      source: 'luogu',
      acceptanceRate: 90,
      solved: true
    },
    {
      id: '3',
      title: '斐波那契数列',
      difficulty: 2,
      tags: ['算法', '递归'],
      source: 'local',
      acceptanceRate: 75,
      solved: false
    }
  ]

  const difficulties = [
    { value: 'all', label: '全部难度' },
    { value: '1', label: '入门' },
    { value: '2', label: '简单' },
    { value: '3', label: '中等' },
    { value: '4', label: '困难' },
    { value: '5', label: '专家' }
  ]

  const allTags = ['基础', '算法', '数学', '字符串', '数组', '递归', '动态规划', '图论']

  const filteredProblems = problems.filter(problem => {
    const matchesSearch = problem.title.toLowerCase().includes(searchTerm.toLowerCase())
    const matchesDifficulty = selectedDifficulty === 'all' || problem.difficulty.toString() === selectedDifficulty
    const matchesTags = selectedTags.length === 0 || selectedTags.some(tag => problem.tags.includes(tag))
    
    return matchesSearch && matchesDifficulty && matchesTags
  })

  const toggleTag = (tag: string) => {
    setSelectedTags(prev => 
      prev.includes(tag) 
        ? prev.filter(t => t !== tag)
        : [...prev, tag]
    )
  }

  return (
    <div className="max-w-7xl mx-auto">
      <div className="mb-8">
        <h1 className="text-3xl font-bold text-gray-900 mb-4">编程题目</h1>
        <p className="text-gray-600">选择你感兴趣的题目开始练习编程技能</p>
      </div>

      {/* 搜索和筛选 */}
      <div className="bg-white rounded-xl shadow-sm border border-gray-200 p-6 mb-6">
        <div className="flex flex-col lg:flex-row gap-4">
          {/* 搜索框 */}
          <div className="flex-1">
            <div className="relative">
              <MagnifyingGlassIcon className="absolute left-3 top-1/2 transform -translate-y-1/2 h-5 w-5 text-gray-400" />
              <input
                type="text"
                placeholder="搜索题目..."
                value={searchTerm}
                onChange={(e) => setSearchTerm(e.target.value)}
                className="input-field pl-10"
              />
            </div>
          </div>

          {/* 难度筛选 */}
          <div className="lg:w-48">
            <select
              value={selectedDifficulty}
              onChange={(e) => setSelectedDifficulty(e.target.value)}
              className="input-field"
            >
              {difficulties.map(difficulty => (
                <option key={difficulty.value} value={difficulty.value}>
                  {difficulty.label}
                </option>
              ))}
            </select>
          </div>
        </div>

        {/* 标签筛选 */}
        <div className="mt-4">
          <div className="flex items-center gap-2 mb-3">
            <FunnelIcon className="h-5 w-5 text-gray-400" />
            <span className="text-sm font-medium text-gray-700">标签筛选：</span>
          </div>
          <div className="flex flex-wrap gap-2">
            {allTags.map(tag => (
              <button
                key={tag}
                onClick={() => toggleTag(tag)}
                className={`px-3 py-1 rounded-full text-sm font-medium transition-colors ${
                  selectedTags.includes(tag)
                    ? 'bg-primary-100 text-primary-700 border border-primary-300'
                    : 'bg-gray-100 text-gray-700 hover:bg-gray-200'
                }`}
              >
                {tag}
              </button>
            ))}
          </div>
        </div>
      </div>

      {/* 题目列表 */}
      <div className="space-y-4">
        {filteredProblems.map(problem => (
          <Link
            key={problem.id}
            to={`/problems/${problem.id}`}
            className="card hover:shadow-md transition-shadow duration-200 block"
          >
            <div className="flex items-center justify-between">
              <div className="flex-1">
                <div className="flex items-center gap-3 mb-2">
                  <h3 className="text-lg font-semibold text-gray-900">
                    {problem.title}
                  </h3>
                  {problem.solved && (
                    <span className="px-2 py-1 bg-green-100 text-green-700 text-xs font-medium rounded-full">
                      已解决
                    </span>
                  )}
                </div>
                <div className="flex items-center gap-4 text-sm text-gray-600">
                  <span className={`px-2 py-1 rounded text-xs font-medium ${
                    problem.difficulty === 1 ? 'bg-green-100 text-green-700' :
                    problem.difficulty === 2 ? 'bg-blue-100 text-blue-700' :
                    problem.difficulty === 3 ? 'bg-yellow-100 text-yellow-700' :
                    problem.difficulty === 4 ? 'bg-orange-100 text-orange-700' :
                    'bg-red-100 text-red-700'
                  }`}>
                    {difficulties.find(d => d.value === problem.difficulty.toString())?.label}
                  </span>
                  <span>通过率: {problem.acceptanceRate}%</span>
                  <span>来源: {problem.source === 'luogu' ? '洛谷' : '本地'}</span>
                </div>
                <div className="flex flex-wrap gap-1 mt-2">
                  {problem.tags.map(tag => (
                    <span
                      key={tag}
                      className="px-2 py-1 bg-gray-100 text-gray-600 text-xs rounded"
                    >
                      {tag}
                    </span>
                  ))}
                </div>
              </div>
              <div className="text-right">
                <div className="text-2xl text-gray-400">→</div>
              </div>
            </div>
          </Link>
        ))}
      </div>

      {filteredProblems.length === 0 && (
        <div className="text-center py-12">
          <div className="text-gray-400 text-lg">没有找到匹配的题目</div>
          <p className="text-gray-500 mt-2">尝试调整搜索条件或筛选器</p>
        </div>
      )}
    </div>
  )
}

export default Problems
