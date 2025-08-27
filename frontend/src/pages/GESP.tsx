import { useState, useEffect } from 'react'
import { 
  AcademicCapIcon, 
  ClockIcon, 
  TrophyIcon, 
  ChartBarIcon,
  CodeBracketIcon,
  CommandLineIcon,
  PaintBrushIcon,
  CheckCircleIcon,
  XCircleIcon,
  PlayIcon,
  BookOpenIcon,
  StarIcon
} from '@heroicons/react/24/outline'
import { gespAPI } from '../services/api'

const GESP = () => {
  const [activeModule, setActiveModule] = useState('cpp')
  const [activeTab, setActiveTab] = useState('overview')
  const [loading, setLoading] = useState(false)
  const [error, setError] = useState<string | null>(null)
  const [modules, setModules] = useState<any[]>([])
  const [currentModuleData, setCurrentModuleData] = useState<any>(null)

  // GESP模块数据（默认数据）
  const gespModules = {
    cpp: {
      name: 'C++编程',
      icon: CodeBracketIcon,
      description: 'C++语言编程能力认证',
      color: 'blue',
      currentLevel: 2,
      totalLevels: 8,
      examHistory: [
        { level: 1, score: 85, date: '2024-01-15', status: 'passed' },
        { level: 2, score: 78, date: '2024-01-20', status: 'failed' },
        { level: 2, score: 92, date: '2024-01-25', status: 'passed' }
      ],
      upcomingExams: [
        { level: 3, date: '2024-02-01', duration: 90, questions: 20 },
        { level: 4, date: '2024-02-15', duration: 120, questions: 25 }
      ],
      levelInfo: [
        { level: 1, name: 'C++ 1级', description: '基础语法和变量', requirements: '无基础要求', topics: ['变量声明', '基本数据类型', '输入输出'] },
        { level: 2, name: 'C++ 2级', description: '控制结构和函数', requirements: '通过1级考试', topics: ['if语句', '循环结构', '函数定义'] },
        { level: 3, name: 'C++ 3级', description: '数组和字符串', requirements: '通过2级考试', topics: ['一维数组', '字符串处理', '排序算法'] },
        { level: 4, name: 'C++ 4级', description: '指针和结构体', requirements: '通过3级考试', topics: ['指针基础', '结构体', '动态内存'] }
      ]
    },
    python: {
      name: 'Python编程',
      icon: CommandLineIcon,
      description: 'Python语言编程能力认证',
      color: 'green',
      currentLevel: 1,
      totalLevels: 8,
      examHistory: [
        { level: 1, score: 88, date: '2024-01-10', status: 'passed' }
      ],
      upcomingExams: [
        { level: 2, date: '2024-02-05', duration: 90, questions: 20 }
      ],
      levelInfo: [
        { level: 1, name: 'Python 1级', description: '基础语法和数据类型', requirements: '无基础要求', topics: ['变量和数据类型', '基本运算', 'print函数'] },
        { level: 2, name: 'Python 2级', description: '控制流程和函数', requirements: '通过1级考试', topics: ['if-elif-else', 'for循环', '函数定义'] },
        { level: 3, name: 'Python 3级', description: '列表和字典', requirements: '通过2级考试', topics: ['列表操作', '字典使用', '字符串方法'] },
        { level: 4, name: 'Python 4级', description: '文件操作和异常', requirements: '通过3级考试', topics: ['文件读写', '异常处理', '模块导入'] }
      ]
    },
    graphical: {
      name: '图形化编程',
      icon: PaintBrushIcon,
      description: '图形化编程能力认证',
      color: 'purple',
      currentLevel: 3,
      totalLevels: 6,
      examHistory: [
        { level: 1, score: 90, date: '2023-12-01', status: 'passed' },
        { level: 2, score: 85, date: '2023-12-15', status: 'passed' },
        { level: 3, score: 82, date: '2024-01-05', status: 'passed' }
      ],
      upcomingExams: [
        { level: 4, date: '2024-02-10', duration: 120, questions: 30 }
      ],
      levelInfo: [
        { level: 1, name: '图形化 1级', description: '基础图形绘制', requirements: '无基础要求', topics: ['基本图形', '颜色设置', '简单动画'] },
        { level: 2, name: '图形化 2级', description: '交互和事件', requirements: '通过1级考试', topics: ['鼠标事件', '键盘事件', '交互设计'] },
        { level: 3, name: '图形化 3级', description: '复杂图形和算法', requirements: '通过2级考试', topics: ['递归图形', '分形算法', '图形变换'] },
        { level: 4, name: '图形化 4级', description: '游戏开发基础', requirements: '通过3级考试', topics: ['游戏循环', '碰撞检测', '音效处理'] }
      ]
    }
  }

  const tabs = [
    { id: 'overview', name: '考试概览', icon: AcademicCapIcon },
    { id: 'history', name: '考试历史', icon: ChartBarIcon },
    { id: 'practice', name: '练习模式', icon: TrophyIcon },
    { id: 'levels', name: '等级详情', icon: BookOpenIcon }
  ]

  // 加载模块列表（添加调试信息）
  useEffect(() => {
    const loadModules = async () => {
      try {
        console.log('开始加载模块列表...')
        setLoading(true)
        const response = await gespAPI.getModules()
        console.log('API响应:', response)
        if (response && response.success) {
          console.log('设置模块数据:', response.data)
          setModules(response.data)
        } else {
          console.log('API响应格式不正确:', response)
        }
      } catch (err) {
        console.error('加载模块失败:', err)
        setError('加载模块失败')
      } finally {
        setLoading(false)
      }
    }

    loadModules()
  }, [])

  // 加载当前模块数据（添加调试信息）
  useEffect(() => {
    const loadModuleData = async () => {
      try {
        console.log('开始加载模块数据:', activeModule)
        setLoading(true)
        const response = await gespAPI.getModule(activeModule)
        console.log('模块数据响应:', response)
        if (response && response.success) {
          console.log('设置当前模块数据:', response.data)
          setCurrentModuleData(response.data)
        } else {
          console.log('模块数据响应格式不正确:', response)
        }
      } catch (err) {
        console.error('加载模块数据失败:', err)
        setError('加载模块数据失败')
      } finally {
        setLoading(false)
      }
    }

    if (activeModule) {
      loadModuleData()
    }
  }, [activeModule])

  // 使用默认数据（暂时不使用API数据）
  const currentModule = gespModules[activeModule as keyof typeof gespModules]

  const getStatusColor = (status: string) => {
    return status === 'passed' ? 'bg-green-100 text-green-700' : 'bg-red-100 text-red-700'
  }

  const getStatusText = (status: string) => {
    return status === 'passed' ? '通过' : '未通过'
  }

  const getModuleColor = (color: string) => {
    const colors = {
      blue: 'bg-blue-500',
      green: 'bg-green-500',
      purple: 'bg-purple-500'
    }
    return colors[color as keyof typeof colors] || 'bg-gray-500'
  }

  const getModuleTextColor = (color: string) => {
    const colors = {
      blue: 'text-blue-600',
      green: 'text-green-600',
      purple: 'text-purple-600'
    }
    return colors[color as keyof typeof colors] || 'text-gray-600'
  }

  console.log('GESP组件渲染，当前模块:', currentModule)

  return (
    <div className="max-w-7xl mx-auto">
      <div className="mb-8">
        <h1 className="text-3xl font-bold text-gray-900 mb-2">GESP编程等级考试</h1>
        <p className="text-gray-600">检验你的编程能力水平，获得权威认证</p>
      </div>

      {/* 调试信息 */}
      <div className="card mb-4">
        <h3 className="text-lg font-semibold text-gray-900 mb-2">调试信息</h3>
        <p className="text-sm text-gray-600">当前模块: {activeModule}</p>
        <p className="text-sm text-gray-600">加载状态: {loading ? '加载中' : '已完成'}</p>
        <p className="text-sm text-gray-600">错误信息: {error || '无'}</p>
        <p className="text-sm text-gray-600">模块数据: {currentModuleData ? '已加载' : '使用默认数据'}</p>
      </div>

      {/* 模块选择 */}
      <div className="card mb-6">
        <h3 className="text-lg font-semibold text-gray-900 mb-4">选择考试模块</h3>
        <div className="grid md:grid-cols-3 gap-4">
          {Object.entries(gespModules).map(([key, module]) => (
            <button
              key={key}
              onClick={() => setActiveModule(key)}
              className={`p-4 rounded-lg border-2 transition-all duration-200 ${
                activeModule === key
                  ? `border-${module.color}-300 bg-${module.color}-50`
                  : 'border-gray-200 hover:border-gray-300'
              }`}
            >
              <div className="flex items-center gap-3">
                <div className={`p-2 rounded-lg ${getModuleColor(module.color)}`}>
                  <module.icon className="w-6 h-6 text-white" />
                </div>
                <div className="text-left">
                  <h4 className="font-semibold text-gray-900">{module.name}</h4>
                  <p className="text-sm text-gray-600">{module.description}</p>
                </div>
              </div>
            </button>
          ))}
        </div>
      </div>

      {/* 当前模块信息 */}
      <div className="card mb-8">
        <div className="flex items-center justify-between mb-4">
          <div className="flex items-center gap-3">
            <div className={`p-3 rounded-lg ${getModuleColor(currentModule.color)}`}>
              <currentModule.icon className="w-8 h-8 text-white" />
            </div>
            <div>
              <h2 className="text-2xl font-bold text-gray-900">{currentModule.name}</h2>
              <p className="text-gray-600">{currentModule.description}</p>
            </div>
          </div>
          <div className="text-right">
            <div className="text-3xl font-bold text-gray-900 mb-1">
              {currentModule.currentLevel}/{currentModule.totalLevels}
            </div>
            <div className="text-sm text-gray-600">当前等级</div>
          </div>
        </div>
        
        <div className="mt-6">
          <div className="bg-gray-200 rounded-full h-3">
            <div
              className={`${getModuleColor(currentModule.color)} h-3 rounded-full transition-all duration-300`}
              style={{ width: `${(currentModule.currentLevel / currentModule.totalLevels) * 100}%` }}
            />
          </div>
        </div>
      </div>

      {/* 标签页导航 */}
      <div className="card mb-6">
        <nav className="-mb-px flex space-x-8">
          {tabs.map(tab => (
            <button
              key={tab.id}
              onClick={() => setActiveTab(tab.id)}
              className={`py-2 px-1 border-b-2 font-medium text-sm flex items-center gap-2 ${
                activeTab === tab.id
                  ? `border-${currentModule.color}-500 ${getModuleTextColor(currentModule.color)}`
                  : 'border-transparent text-gray-500 hover:text-gray-700 hover:border-gray-300'
              }`}
            >
              <tab.icon className="w-5 h-5" />
              {tab.name}
            </button>
          ))}
        </nav>
      </div>

      {/* 标签页内容 */}
      {activeTab === 'overview' && (
        <div className="space-y-6">
          {/* 等级信息 */}
          <div className="card">
            <h3 className="text-lg font-semibold text-gray-900 mb-6">等级说明</h3>
            <div className="grid md:grid-cols-2 gap-6">
              {currentModule.levelInfo.map((level: any) => (
                <div
                  key={level.level}
                  className={`p-4 rounded-lg border-2 ${
                    level.level === currentModule.currentLevel
                      ? `border-${currentModule.color}-300 bg-${currentModule.color}-50`
                      : 'border-gray-200'
                  }`}
                >
                  <div className="flex items-center justify-between mb-2">
                    <h4 className="font-semibold text-gray-900">{level.name}</h4>
                    {level.level === currentModule.currentLevel && (
                      <span className={`px-2 py-1 bg-${currentModule.color}-100 ${getModuleTextColor(currentModule.color)} text-xs rounded-full`}>
                        当前等级
                      </span>
                    )}
                  </div>
                  <p className="text-sm text-gray-600 mb-2">{level.description}</p>
                  <p className="text-xs text-gray-500 mb-3">要求: {level.requirements}</p>
                  <div className="space-y-1">
                    <p className="text-xs font-medium text-gray-700">考试内容:</p>
                    <div className="flex flex-wrap gap-1">
                      {level.topics.map((topic: string, index: number) => (
                        <span key={index} className="px-2 py-1 bg-gray-100 text-xs text-gray-600 rounded">
                          {topic}
                        </span>
                      ))}
                    </div>
                  </div>
                </div>
              ))}
            </div>
          </div>

          {/* 即将到来的考试 */}
          <div className="card">
            <h3 className="text-lg font-semibold text-gray-900 mb-6">即将到来的考试</h3>
            <div className="space-y-4">
              {currentModule.upcomingExams.map((exam: any, index: number) => (
                <div key={index} className="flex items-center justify-between p-4 border border-gray-200 rounded-lg">
                  <div>
                    <h4 className="font-semibold text-gray-900">{currentModule.name} {exam.level}级考试</h4>
                    <p className="text-sm text-gray-600">考试时间: {exam.date}</p>
                  </div>
                  <div className="text-right">
                    <div className="flex items-center gap-4 text-sm text-gray-600">
                      <span className="flex items-center gap-1">
                        <ClockIcon className="w-4 h-4" />
                        {exam.duration}分钟
                      </span>
                      <span>{exam.questions}题</span>
                    </div>
                    <button className={`btn-primary mt-2 bg-${currentModule.color}-600 hover:bg-${currentModule.color}-700`}>
                      报名考试
                    </button>
                  </div>
                </div>
              ))}
            </div>
          </div>
        </div>
      )}

      {activeTab === 'history' && (
        <div className="card">
          <h3 className="text-lg font-semibold text-gray-900 mb-6">考试历史</h3>
          <div className="space-y-4">
            {currentModule.examHistory.map((exam: any, index: number) => (
              <div key={index} className="flex items-center justify-between p-4 border border-gray-200 rounded-lg">
                <div>
                  <h4 className="font-semibold text-gray-900">{currentModule.name} {exam.level}级考试</h4>
                  <p className="text-sm text-gray-600">考试时间: {exam.date}</p>
                </div>
                <div className="text-right">
                  <div className="text-2xl font-bold text-gray-900 mb-1">{exam.score}分</div>
                  <span className={`px-2 py-1 rounded text-xs font-medium ${getStatusColor(exam.status)}`}>
                    {getStatusText(exam.status)}
                  </span>
                </div>
              </div>
            ))}
          </div>
        </div>
      )}

      {activeTab === 'practice' && (
        <div className="space-y-6">
          <div className="card">
            <h3 className="text-lg font-semibold text-gray-900 mb-6">练习模式</h3>
            <div className="grid md:grid-cols-3 gap-6">
              <div className="text-center p-6 border border-gray-200 rounded-lg hover:border-primary-300 transition-colors">
                <div className="text-3xl mb-4">📝</div>
                <h4 className="font-semibold text-gray-900 mb-2">模拟考试</h4>
                <p className="text-sm text-gray-600 mb-4">完整的考试体验</p>
                <button className={`btn-primary bg-${currentModule.color}-600 hover:bg-${currentModule.color}-700`}>
                  开始模拟
                </button>
              </div>
              <div className="text-center p-6 border border-gray-200 rounded-lg hover:border-primary-300 transition-colors">
                <div className="text-3xl mb-4">🎯</div>
                <h4 className="font-semibold text-gray-900 mb-2">专项练习</h4>
                <p className="text-sm text-gray-600 mb-4">按知识点练习</p>
                <button className={`btn-primary bg-${currentModule.color}-600 hover:bg-${currentModule.color}-700`}>
                  开始练习
                </button>
              </div>
              <div className="text-center p-6 border border-gray-200 rounded-lg hover:border-primary-300 transition-colors">
                <div className="text-3xl mb-4">📊</div>
                <h4 className="font-semibold text-gray-900 mb-2">错题重做</h4>
                <p className="text-sm text-gray-600 mb-4">复习错题</p>
                <button className={`btn-primary bg-${currentModule.color}-600 hover:bg-${currentModule.color}-700`}>
                  开始复习
                </button>
              </div>
            </div>
          </div>

          {/* 练习统计 */}
          <div className="card">
            <h3 className="text-lg font-semibold text-gray-900 mb-6">练习统计</h3>
            <div className="grid md:grid-cols-4 gap-6">
              <div className="text-center p-4 bg-blue-50 rounded-lg">
                <div className="text-2xl font-bold text-blue-600 mb-1">156</div>
                <div className="text-sm text-gray-600">总练习次数</div>
              </div>
              <div className="text-center p-4 bg-green-50 rounded-lg">
                <div className="text-2xl font-bold text-green-600 mb-1">89%</div>
                <div className="text-sm text-gray-600">正确率</div>
              </div>
              <div className="text-center p-4 bg-yellow-50 rounded-lg">
                <div className="text-2xl font-bold text-yellow-600 mb-1">23</div>
                <div className="text-sm text-gray-600">连续练习天数</div>
              </div>
              <div className="text-center p-4 bg-purple-50 rounded-lg">
                <div className="text-2xl font-bold text-purple-600 mb-1">4</div>
                <div className="text-sm text-gray-600">获得徽章</div>
              </div>
            </div>
          </div>
        </div>
      )}

      {activeTab === 'levels' && (
        <div className="space-y-6">
          <div className="card">
            <h3 className="text-lg font-semibold text-gray-900 mb-6">等级详情</h3>
            <div className="space-y-6">
              {currentModule.levelInfo.map((level: any) => (
                <div key={level.level} className="border border-gray-200 rounded-lg p-6">
                  <div className="flex items-center justify-between mb-4">
                    <div className="flex items-center gap-3">
                      <div className={`w-12 h-12 rounded-full flex items-center justify-center ${
                        level.level <= currentModule.currentLevel 
                          ? getModuleColor(currentModule.color) 
                          : 'bg-gray-200'
                      }`}>
                        {level.level <= currentModule.currentLevel ? (
                          <CheckCircleIcon className="w-6 h-6 text-white" />
                        ) : (
                          <StarIcon className="w-6 h-6 text-gray-400" />
                        )}
                      </div>
                      <div>
                        <h4 className="text-xl font-bold text-gray-900">{level.name}</h4>
                        <p className="text-gray-600">{level.description}</p>
                      </div>
                    </div>
                    <div className="text-right">
                      <div className="text-sm text-gray-500">要求</div>
                      <div className="text-sm font-medium text-gray-900">{level.requirements}</div>
                    </div>
                  </div>
                  
                  <div className="mb-4">
                    <h5 className="font-semibold text-gray-900 mb-2">考试内容</h5>
                    <div className="grid md:grid-cols-2 gap-2">
                      {level.topics.map((topic: string, index: number) => (
                        <div key={index} className="flex items-center gap-2">
                          <div className="w-2 h-2 bg-green-500 rounded-full"></div>
                          <span className="text-sm text-gray-700">{topic}</span>
                        </div>
                      ))}
                    </div>
                  </div>

                  <div className="flex gap-3">
                    <button className={`btn-primary bg-${currentModule.color}-600 hover:bg-${currentModule.color}-700`}>
                      <PlayIcon className="w-4 h-4 mr-2" />
                      开始练习
                    </button>
                    <button className="btn-secondary">
                      <BookOpenIcon className="w-4 h-4 mr-2" />
                      查看详情
                    </button>
                  </div>
                </div>
              ))}
            </div>
          </div>
        </div>
      )}
    </div>
  )
}

export default GESP
