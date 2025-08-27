import axios from 'axios'

// 创建axios实例
const api = axios.create({
  baseURL: '/api',
  timeout: 10000,
  headers: {
    'Content-Type': 'application/json',
  },
})

// 请求拦截器
api.interceptors.request.use(
  (config) => {
    // 可以在这里添加token等认证信息
    const token = localStorage.getItem('token')
    if (token) {
      config.headers.Authorization = `Bearer ${token}`
    }
    return config
  },
  (error) => {
    return Promise.reject(error)
  }
)

// 响应拦截器
api.interceptors.response.use(
  (response) => {
    return response.data
  },
  (error) => {
    console.error('API请求错误:', error)
    return Promise.reject(error)
  }
)

// GESP相关API
export const gespAPI = {
  // 获取所有GESP模块
  getModules: () => api.get('/gesp/modules'),
  
  // 获取特定模块详情
  getModule: (code: string) => api.get(`/gesp/modules/${code}`),
  
  // 获取模块等级列表
  getLevels: (code: string) => api.get(`/gesp/modules/${code}/levels`),
  
  // 获取模块考试列表
  getExams: (code: string) => api.get(`/gesp/modules/${code}/exams`),
  
  // 获取模块考试历史
  getHistory: (code: string) => api.get(`/gesp/modules/${code}/history`),
}

// 用户相关API
export const userAPI = {
  // 用户注册
  register: (data: any) => api.post('/users/register', data),
  
  // 用户登录
  login: (data: any) => api.post('/users/login', data),
  
  // 获取用户资料
  getProfile: () => api.get('/users/profile'),
  
  // 更新用户资料
  updateProfile: (data: any) => api.put('/users/profile', data),
}

// 题目相关API
export const problemAPI = {
  // 获取题目列表
  getProblems: (params?: any) => api.get('/problems', { params }),
  
  // 获取题目详情
  getProblem: (id: string) => api.get(`/problems/${id}`),
  
  // 提交解答
  submitSolution: (id: string, data: any) => api.post(`/problems/${id}/submit`, data),
}

// 进度相关API
export const progressAPI = {
  // 获取学习进度
  getProgress: () => api.get('/progress'),
  
  // 获取统计数据
  getStats: () => api.get('/progress/stats'),
}

export default api
