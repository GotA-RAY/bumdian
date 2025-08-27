import { useState } from 'react'
import { useParams } from 'react-router-dom'
import { PlayIcon, ArrowPathIcon, CheckIcon, XMarkIcon } from '@heroicons/react/24/outline'

const Editor = () => {
  const { id } = useParams()
  const [code, setCode] = useState('print("Hello, World!")')
  const [language, setLanguage] = useState('python')
  const [isRunning, setIsRunning] = useState(false)
  const [output, setOutput] = useState('')
  const [result, setResult] = useState<'success' | 'error' | null>(null)

  const languages = [
    { value: 'python', label: 'Python' },
    { value: 'javascript', label: 'JavaScript' },
    { value: 'java', label: 'Java' },
    { value: 'cpp', label: 'C++' }
  ]

  const handleRun = async () => {
    setIsRunning(true)
    setResult(null)
    
    // 模拟代码运行
    setTimeout(() => {
      if (code.includes('Hello, World!')) {
        setOutput('Hello, World!')
        setResult('success')
      } else {
        setOutput('输出错误，请检查代码')
        setResult('error')
      }
      setIsRunning(false)
    }, 1000)
  }

  const handleSubmit = async () => {
    setIsRunning(true)
    setResult(null)
    
    // 模拟提交评测
    setTimeout(() => {
      if (code.includes('Hello, World!')) {
        setOutput('✅ 恭喜！所有测试用例通过！')
        setResult('success')
      } else {
        setOutput('❌ 测试用例失败，请检查代码')
        setResult('error')
      }
      setIsRunning(false)
    }, 2000)
  }

  return (
    <div className="max-w-7xl mx-auto">
      <div className="mb-6">
        <h1 className="text-3xl font-bold text-gray-900 mb-2">代码编辑器</h1>
        <p className="text-gray-600">编写你的代码并运行测试</p>
      </div>

      <div className="grid lg:grid-cols-2 gap-6">
        {/* 代码编辑器 */}
        <div className="space-y-4">
          <div className="flex items-center justify-between">
            <div className="flex items-center gap-4">
              <select
                value={language}
                onChange={(e) => setLanguage(e.target.value)}
                className="input-field w-32"
              >
                {languages.map(lang => (
                  <option key={lang.value} value={lang.value}>
                    {lang.label}
                  </option>
                ))}
              </select>
            </div>
            <div className="flex gap-2">
              <button
                onClick={handleRun}
                disabled={isRunning}
                className="btn-secondary inline-flex items-center"
              >
                {isRunning ? (
                  <ArrowPathIcon className="w-4 h-4 mr-2 animate-spin" />
                ) : (
                  <PlayIcon className="w-4 h-4 mr-2" />
                )}
                运行
              </button>
              <button
                onClick={handleSubmit}
                disabled={isRunning}
                className="btn-primary inline-flex items-center"
              >
                {isRunning ? (
                  <ArrowPathIcon className="w-4 h-4 mr-2 animate-spin" />
                ) : (
                  <CheckIcon className="w-4 h-4 mr-2" />
                )}
                提交
              </button>
            </div>
          </div>

          <div className="card p-0 overflow-hidden">
            <div className="bg-gray-50 px-4 py-2 border-b border-gray-200">
              <span className="text-sm font-medium text-gray-700">代码编辑器</span>
            </div>
            <textarea
              value={code}
              onChange={(e) => setCode(e.target.value)}
              className="w-full h-96 p-4 font-mono text-sm bg-white border-0 focus:outline-none resize-none"
              placeholder="在这里编写你的代码..."
            />
          </div>
        </div>

        {/* 输出面板 */}
        <div className="space-y-4">
          <div className="flex items-center justify-between">
            <h3 className="text-lg font-semibold text-gray-900">运行结果</h3>
            {result && (
              <div className={`flex items-center gap-1 px-2 py-1 rounded text-sm font-medium ${
                result === 'success' 
                  ? 'bg-green-100 text-green-700' 
                  : 'bg-red-100 text-red-700'
              }`}>
                {result === 'success' ? (
                  <CheckIcon className="w-4 h-4" />
                ) : (
                  <XMarkIcon className="w-4 h-4" />
                )}
                {result === 'success' ? '通过' : '失败'}
              </div>
            )}
          </div>

          <div className="card p-0 overflow-hidden">
            <div className="bg-gray-50 px-4 py-2 border-b border-gray-200">
              <span className="text-sm font-medium text-gray-700">输出</span>
            </div>
            <div className="p-4">
              {output ? (
                <pre className="whitespace-pre-wrap text-sm font-mono text-gray-800 bg-gray-50 p-3 rounded">
                  {output}
                </pre>
              ) : (
                <div className="text-gray-500 text-sm">
                  运行代码后，结果将显示在这里
                </div>
              )}
            </div>
          </div>

          {/* 题目信息 */}
          <div className="card">
            <h3 className="text-lg font-semibold text-gray-900 mb-4">题目信息</h3>
            <div className="space-y-3 text-sm">
              <div className="flex justify-between">
                <span className="text-gray-600">题目:</span>
                <span className="font-medium">Hello World</span>
              </div>
              <div className="flex justify-between">
                <span className="text-gray-600">难度:</span>
                <span className="px-2 py-1 bg-green-100 text-green-700 rounded text-xs">
                  入门
                </span>
              </div>
              <div className="flex justify-between">
                <span className="text-gray-600">时间限制:</span>
                <span>1000ms</span>
              </div>
              <div className="flex justify-between">
                <span className="text-gray-600">内存限制:</span>
                <span>128MB</span>
              </div>
            </div>
          </div>
        </div>
      </div>
    </div>
  )
}

export default Editor
