import { useState } from 'react'
import { UserIcon, CogIcon, TrophyIcon } from '@heroicons/react/24/outline'

const Profile = () => {
  const [activeTab, setActiveTab] = useState('profile')

  // 模拟用户数据
  const user = {
    username: '小明',
    email: 'xiaoming@example.com',
    avatar: null,
    joinDate: '2024-01-15',
    solvedProblems: 25,
    totalSubmissions: 150,
    rank: 128,
    achievements: [
      { name: '编程新手', description: '完成第一个题目', icon: '🎯' },
      { name: '坚持不懈', description: '连续7天练习', icon: '🔥' },
      { name: '算法达人', description: '解决10个算法题', icon: '🧠' }
    ]
  }

  const tabs = [
    { id: 'profile', name: '个人资料', icon: UserIcon },
    { id: 'achievements', name: '成就', icon: TrophyIcon },
    { id: 'settings', name: '设置', icon: CogIcon }
  ]

  return (
    <div className="max-w-7xl mx-auto">
      <div className="mb-8">
        <h1 className="text-3xl font-bold text-gray-900 mb-2">个人中心</h1>
        <p className="text-gray-600">管理你的个人信息和学习进度</p>
      </div>

      <div className="grid lg:grid-cols-4 gap-6">
        {/* 侧边栏 */}
        <div className="lg:col-span-1">
          <div className="card">
            <div className="text-center mb-6">
              <div className="w-20 h-20 bg-primary-100 rounded-full flex items-center justify-center mx-auto mb-4">
                {user.avatar ? (
                  <img src={user.avatar} alt="头像" className="w-20 h-20 rounded-full" />
                ) : (
                  <UserIcon className="w-10 h-10 text-primary-600" />
                )}
              </div>
              <h2 className="text-xl font-semibold text-gray-900">{user.username}</h2>
              <p className="text-gray-600 text-sm">加入时间: {user.joinDate}</p>
            </div>

            <div className="space-y-4">
              <div className="flex justify-between items-center">
                <span className="text-gray-600">已解决题目</span>
                <span className="font-semibold text-primary-600">{user.solvedProblems}</span>
              </div>
              <div className="flex justify-between items-center">
                <span className="text-gray-600">总提交次数</span>
                <span className="font-semibold text-gray-900">{user.totalSubmissions}</span>
              </div>
              <div className="flex justify-between items-center">
                <span className="text-gray-600">排名</span>
                <span className="font-semibold text-gray-900">#{user.rank}</span>
              </div>
            </div>
          </div>
        </div>

        {/* 主内容区 */}
        <div className="lg:col-span-3">
          <div className="card">
            {/* 标签页导航 */}
            <div className="border-b border-gray-200 mb-6">
              <nav className="-mb-px flex space-x-8">
                {tabs.map(tab => (
                  <button
                    key={tab.id}
                    onClick={() => setActiveTab(tab.id)}
                    className={`py-2 px-1 border-b-2 font-medium text-sm flex items-center gap-2 ${
                      activeTab === tab.id
                        ? 'border-primary-500 text-primary-600'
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
            {activeTab === 'profile' && (
              <div className="space-y-6">
                <h3 className="text-lg font-semibold text-gray-900">个人资料</h3>
                <form className="space-y-4">
                  <div>
                    <label className="block text-sm font-medium text-gray-700 mb-1">
                      用户名
                    </label>
                    <input
                      type="text"
                      defaultValue={user.username}
                      className="input-field"
                    />
                  </div>
                  <div>
                    <label className="block text-sm font-medium text-gray-700 mb-1">
                      邮箱
                    </label>
                    <input
                      type="email"
                      defaultValue={user.email}
                      className="input-field"
                    />
                  </div>
                  <div>
                    <label className="block text-sm font-medium text-gray-700 mb-1">
                      个人简介
                    </label>
                    <textarea
                      rows={4}
                      className="input-field"
                      placeholder="介绍一下你自己..."
                    />
                  </div>
                  <div className="flex justify-end">
                    <button type="submit" className="btn-primary">
                      保存修改
                    </button>
                  </div>
                </form>
              </div>
            )}

            {activeTab === 'achievements' && (
              <div className="space-y-6">
                <h3 className="text-lg font-semibold text-gray-900">成就系统</h3>
                <div className="grid md:grid-cols-2 gap-4">
                  {user.achievements.map((achievement, index) => (
                    <div
                      key={index}
                      className="border border-gray-200 rounded-lg p-4 hover:border-primary-300 transition-colors"
                    >
                      <div className="flex items-center gap-3">
                        <div className="text-2xl">{achievement.icon}</div>
                        <div>
                          <h4 className="font-semibold text-gray-900">{achievement.name}</h4>
                          <p className="text-sm text-gray-600">{achievement.description}</p>
                        </div>
                      </div>
                    </div>
                  ))}
                </div>
              </div>
            )}

            {activeTab === 'settings' && (
              <div className="space-y-6">
                <h3 className="text-lg font-semibold text-gray-900">账户设置</h3>
                <div className="space-y-4">
                  <div>
                    <h4 className="font-medium text-gray-900 mb-2">通知设置</h4>
                    <div className="space-y-2">
                      <label className="flex items-center">
                        <input type="checkbox" className="mr-2" defaultChecked />
                        <span className="text-sm text-gray-700">邮件通知</span>
                      </label>
                      <label className="flex items-center">
                        <input type="checkbox" className="mr-2" defaultChecked />
                        <span className="text-sm text-gray-700">题目推荐</span>
                      </label>
                      <label className="flex items-center">
                        <input type="checkbox" className="mr-2" />
                        <span className="text-sm text-gray-700">成就通知</span>
                      </label>
                    </div>
                  </div>
                  <div>
                    <h4 className="font-medium text-gray-900 mb-2">隐私设置</h4>
                    <div className="space-y-2">
                      <label className="flex items-center">
                        <input type="checkbox" className="mr-2" defaultChecked />
                        <span className="text-sm text-gray-700">公开学习进度</span>
                      </label>
                      <label className="flex items-center">
                        <input type="checkbox" className="mr-2" />
                        <span className="text-sm text-gray-700">显示真实姓名</span>
                      </label>
                    </div>
                  </div>
                  <div className="flex justify-end">
                    <button className="btn-primary">保存设置</button>
                  </div>
                </div>
              </div>
            )}
          </div>
        </div>
      </div>
    </div>
  )
}

export default Profile
