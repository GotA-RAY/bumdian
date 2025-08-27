import { Link, useLocation } from 'react-router-dom'
import { 
  HomeIcon, 
  CodeBracketIcon, 
  ChartBarIcon, 
  AcademicCapIcon,
  UserIcon,
  ChevronLeftIcon,
  ChevronRightIcon
} from '@heroicons/react/24/outline'

interface SidebarProps {
  isOpen: boolean
  onToggle: () => void
}

const Sidebar = ({ isOpen, onToggle }: SidebarProps) => {
  const location = useLocation()

  const navigation = [
    { name: '首页', href: '/', icon: HomeIcon },
    { name: '题目', href: '/problems', icon: CodeBracketIcon },
    { name: '进度', href: '/progress', icon: ChartBarIcon },
    { name: 'GESP', href: '/gesp', icon: AcademicCapIcon },
    { name: '个人中心', href: '/profile', icon: UserIcon },
  ]

  return (
    <div className={`hidden lg:flex lg:flex-col lg:fixed lg:inset-y-0 lg:pt-16 lg:pb-0 lg:bg-white lg:border-r lg:border-gray-200 lg:z-10 transition-all duration-300 ${
      isOpen ? 'lg:w-64' : 'lg:w-16'
    }`}>
      <div className="flex-1 flex flex-col min-h-0">
        {/* 切换按钮 */}
        <div className="flex justify-end p-2">
          <button
            onClick={onToggle}
            className="p-1 rounded-md text-gray-400 hover:text-gray-600 hover:bg-gray-100"
          >
            {isOpen ? (
              <ChevronLeftIcon className="h-5 w-5" />
            ) : (
              <ChevronRightIcon className="h-5 w-5" />
            )}
          </button>
        </div>
        
        <nav className="flex-1 px-2 py-2 space-y-1">
          {navigation.map((item) => {
            const isActive = location.pathname === item.href
            return (
              <Link
                key={item.name}
                to={item.href}
                className={`group flex items-center px-2 py-2 text-sm font-medium rounded-md transition-colors duration-200 ${
                  isActive
                    ? 'bg-primary-100 text-primary-700 border-r-2 border-primary-600'
                    : 'text-gray-600 hover:bg-gray-50 hover:text-gray-900'
                }`}
                title={!isOpen ? item.name : undefined}
              >
                <item.icon
                  className={`flex-shrink-0 h-6 w-6 ${
                    isActive ? 'text-primary-600' : 'text-gray-400 group-hover:text-gray-500'
                  } ${isOpen ? 'mr-3' : 'mx-auto'}`}
                />
                {isOpen && <span>{item.name}</span>}
              </Link>
            )
          })}
        </nav>
      </div>
    </div>
  )
}

export default Sidebar
