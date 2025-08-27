import { Link } from 'react-router-dom'
import { 
  CodeBracketIcon, 
  ChartBarIcon, 
  AcademicCapIcon,
  PlayIcon
} from '@heroicons/react/24/outline'

const Home = () => {
  const features = [
    {
      name: '编程题目',
      description: '丰富的编程题目，涵盖多种编程语言和难度等级',
      icon: CodeBracketIcon,
      href: '/problems',
      color: 'bg-blue-500'
    },
    {
      name: '学习进度',
      description: '跟踪你的学习进度，查看完成情况和薄弱环节',
      icon: ChartBarIcon,
      href: '/progress',
      color: 'bg-green-500'
    },
    {
      name: 'GESP考试',
      description: '编程等级考试，检验你的编程能力水平',
      icon: AcademicCapIcon,
      href: '/gesp',
      color: 'bg-purple-500'
    }
  ]

  return (
    <div className="max-w-7xl mx-auto">
      {/* Hero Section */}
      <div className="text-center py-12 lg:py-20">
        <h1 className="text-4xl lg:text-6xl font-bold text-gray-900 mb-6">
          欢迎来到
          <span className="text-primary-600"> 少儿编程</span>
          <br />
          学习平台
        </h1>
        <p className="text-xl text-gray-600 mb-8 max-w-3xl mx-auto">
          专为少儿设计的编程学习平台，通过有趣的题目和交互式学习体验，
          让孩子们在快乐中掌握编程技能
        </p>
        <div className="flex flex-col sm:flex-row gap-4 justify-center">
          <Link
            to="/problems"
            className="btn-primary inline-flex items-center justify-center"
          >
            <PlayIcon className="w-5 h-5 mr-2" />
            开始学习
          </Link>
          <Link
            to="/gesp"
            className="btn-secondary inline-flex items-center justify-center"
          >
            <AcademicCapIcon className="w-5 h-5 mr-2" />
            参加考试
          </Link>
        </div>
      </div>

      {/* Features Section */}
      <div className="py-12">
        <h2 className="text-3xl font-bold text-center text-gray-900 mb-12">
          平台特色功能
        </h2>
        <div className="grid md:grid-cols-3 gap-8">
          {features.map((feature) => (
            <Link
              key={feature.name}
              to={feature.href}
              className="card hover:shadow-lg transition-shadow duration-300 group"
            >
              <div className={`w-12 h-12 ${feature.color} rounded-lg flex items-center justify-center mb-4 group-hover:scale-110 transition-transform duration-200`}>
                <feature.icon className="w-6 h-6 text-white" />
              </div>
              <h3 className="text-xl font-semibold text-gray-900 mb-2">
                {feature.name}
              </h3>
              <p className="text-gray-600">
                {feature.description}
              </p>
            </Link>
          ))}
        </div>
      </div>

      {/* Stats Section */}
      <div className="py-12 bg-white rounded-xl shadow-sm border border-gray-200">
        <div className="grid md:grid-cols-4 gap-8 text-center">
          <div>
            <div className="text-3xl font-bold text-primary-600 mb-2">1000+</div>
            <div className="text-gray-600">编程题目</div>
          </div>
          <div>
            <div className="text-3xl font-bold text-green-600 mb-2">5000+</div>
            <div className="text-gray-600">注册用户</div>
          </div>
          <div>
            <div className="text-3xl font-bold text-purple-600 mb-2">10+</div>
            <div className="text-gray-600">编程语言</div>
          </div>
          <div>
            <div className="text-3xl font-bold text-orange-600 mb-2">98%</div>
            <div className="text-gray-600">用户满意度</div>
          </div>
        </div>
      </div>
    </div>
  )
}

export default Home
