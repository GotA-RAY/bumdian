import { useState } from 'react'
import { ChartBarIcon, CalendarIcon, TrophyIcon } from '@heroicons/react/24/outline'

const Progress = () => {
  const [selectedPeriod, setSelectedPeriod] = useState('week')

  // 模拟进度数据
  const progressData = {
    totalProblems: 1000,
    solvedProblems: 25,
    currentStreak: 7,
    longestStreak: 15,
    weeklyProgress: [
      { day: '周一', solved: 3 },
      { day: '周二', solved: 5 },
      { day: '周三', solved: 2 },
      { day: '周四', solved: 4 },
      { day: '周五', solved: 6 },
      { day: '周六', solved: 3 },
      { day: '周日', solved: 2 }
    ],
    recentProblems: [
      { id: '1', title: 'Hello World', difficulty: 1, solvedAt: '2024-01-20', status: 'solved' },
      { id: '2', title: 'A + B Problem', difficulty: 1, solvedAt: '2024-01-19', status: 'solved' },
      { id: '3', title: '斐波那契数列', difficulty: 2, solvedAt: '2024-01-18', status: 'attempted' },
      { id: '4', title: '排序算法', difficulty: 3, solvedAt: '2024-01-17', status: 'solved' }
    ],
    difficultyStats: [
      { difficulty: '入门', solved: 15, total: 200, color: 'bg-green-500' },
      { difficulty: '简单', solved: 8, total: 300, color: 'bg-blue-500' },
      { difficulty: '中等', solved: 2, total: 400, color: 'bg-yellow-500' },
      { difficulty: '困难', solved: 0, total: 100, color: 'bg-red-500' }
    ]
  }

  const periods = [
    { value: 'week', label: '本周' },
    { value: 'month', label: '本月' },
    { value: 'year', label: '今年' }
  ]

  const getStatusColor = (status: string) => {
    switch (status) {
      case 'solved':
        return 'bg-green-100 text-green-700'
      case 'attempted':
        return 'bg-yellow-100 text-yellow-700'
      default:
        return 'bg-gray-100 text-gray-700'
    }
  }

  const getStatusText = (status: string) => {
    switch (status) {
      case 'solved':
        return '已解决'
      case 'attempted':
        return '尝试中'
      default:
        return '未开始'
    }
  }

  return (
    <div className="max-w-7xl mx-auto">
      <div className="mb-8">
        <h1 className="text-3xl font-bold text-gray-900 mb-2">学习进度</h1>
        <p className="text-gray-600">跟踪你的编程学习进度和成就</p>
      </div>

      {/* 统计卡片 */}
      <div className="grid md:grid-cols-4 gap-6 mb-8">
        <div className="card text-center">
          <div className="text-3xl font-bold text-primary-600 mb-2">
            {progressData.solvedProblems}
          </div>
          <div className="text-gray-600">已解决题目</div>
        </div>
        <div className="card text-center">
          <div className="text-3xl font-bold text-green-600 mb-2">
            {progressData.currentStreak}
          </div>
          <div className="text-gray-600">连续学习天数</div>
        </div>
        <div className="card text-center">
          <div className="text-3xl font-bold text-purple-600 mb-2">
            {Math.round((progressData.solvedProblems / progressData.totalProblems) * 100)}%
          </div>
          <div className="text-gray-600">完成率</div>
        </div>
        <div className="card text-center">
          <div className="text-3xl font-bold text-orange-600 mb-2">
            {progressData.longestStreak}
          </div>
          <div className="text-gray-600">最长连续天数</div>
        </div>
      </div>

      <div className="grid lg:grid-cols-2 gap-6">
        {/* 周进度图表 */}
        <div className="card">
          <div className="flex items-center justify-between mb-6">
            <h3 className="text-lg font-semibold text-gray-900">本周进度</h3>
            <div className="flex gap-2">
              {periods.map(period => (
                <button
                  key={period.value}
                  onClick={() => setSelectedPeriod(period.value)}
                  className={`px-3 py-1 rounded text-sm font-medium ${
                    selectedPeriod === period.value
                      ? 'bg-primary-100 text-primary-700'
                      : 'bg-gray-100 text-gray-700 hover:bg-gray-200'
                  }`}
                >
                  {period.label}
                </button>
              ))}
            </div>
          </div>
          
          <div className="space-y-3">
            {progressData.weeklyProgress.map((day, index) => (
              <div key={index} className="flex items-center gap-4">
                <div className="w-16 text-sm text-gray-600">{day.day}</div>
                <div className="flex-1 bg-gray-200 rounded-full h-2">
                  <div
                    className="bg-primary-600 h-2 rounded-full transition-all duration-300"
                    style={{ width: `${(day.solved / 10) * 100}%` }}
                  />
                </div>
                <div className="w-12 text-sm font-medium text-gray-900 text-right">
                  {day.solved}题
                </div>
              </div>
            ))}
          </div>
        </div>

        {/* 难度分布 */}
        <div className="card">
          <h3 className="text-lg font-semibold text-gray-900 mb-6">难度分布</h3>
          <div className="space-y-4">
            {progressData.difficultyStats.map((stat, index) => (
              <div key={index}>
                <div className="flex justify-between items-center mb-2">
                  <span className="text-sm font-medium text-gray-700">{stat.difficulty}</span>
                  <span className="text-sm text-gray-600">
                    {stat.solved}/{stat.total}
                  </span>
                </div>
                <div className="bg-gray-200 rounded-full h-2">
                  <div
                    className={`${stat.color} h-2 rounded-full transition-all duration-300`}
                    style={{ width: `${(stat.solved / stat.total) * 100}%` }}
                  />
                </div>
              </div>
            ))}
          </div>
        </div>
      </div>

      {/* 最近题目 */}
      <div className="card mt-6">
        <h3 className="text-lg font-semibold text-gray-900 mb-6">最近题目</h3>
        <div className="space-y-4">
          {progressData.recentProblems.map(problem => (
            <div key={problem.id} className="flex items-center justify-between p-4 border border-gray-200 rounded-lg">
              <div className="flex items-center gap-4">
                <div className={`w-3 h-3 rounded-full ${
                  problem.status === 'solved' ? 'bg-green-500' :
                  problem.status === 'attempted' ? 'bg-yellow-500' : 'bg-gray-300'
                }`} />
                <div>
                  <h4 className="font-medium text-gray-900">{problem.title}</h4>
                  <p className="text-sm text-gray-600">解决时间: {problem.solvedAt}</p>
                </div>
              </div>
              <div className="flex items-center gap-2">
                <span className={`px-2 py-1 rounded text-xs font-medium ${getStatusColor(problem.status)}`}>
                  {getStatusText(problem.status)}
                </span>
                <span className={`px-2 py-1 rounded text-xs font-medium ${
                  problem.difficulty === 1 ? 'bg-green-100 text-green-700' :
                  problem.difficulty === 2 ? 'bg-blue-100 text-blue-700' :
                  problem.difficulty === 3 ? 'bg-yellow-100 text-yellow-700' :
                  'bg-red-100 text-red-700'
                }`}>
                  {problem.difficulty === 1 ? '入门' : 
                   problem.difficulty === 2 ? '简单' :
                   problem.difficulty === 3 ? '中等' : '困难'}
                </span>
              </div>
            </div>
          ))}
        </div>
      </div>
    </div>
  )
}

export default Progress
