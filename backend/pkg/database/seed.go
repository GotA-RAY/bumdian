package database

import (
	"kids-coding-platform/pkg/models"
	"time"
)

// SeedData 初始化种子数据
func SeedData() error {
	db := GetDB()

	// 创建GESP模块
	modules := []models.GESPModule{
		{
			Name:        "C++编程",
			Code:        "cpp",
			Description: "C++语言编程能力认证",
			Icon:        "CodeBracketIcon",
			Color:       "blue",
			TotalLevels: 8,
			IsActive:    true,
		},
		{
			Name:        "Python编程",
			Code:        "python",
			Description: "Python语言编程能力认证",
			Icon:        "CommandLineIcon",
			Color:       "green",
			TotalLevels: 8,
			IsActive:    true,
		},
		{
			Name:        "图形化编程",
			Code:        "graphical",
			Description: "图形化编程能力认证",
			Icon:        "PaintBrushIcon",
			Color:       "purple",
			TotalLevels: 6,
			IsActive:    true,
		},
	}

	for _, module := range modules {
		var existingModule models.GESPModule
		if err := db.Where("code = ?", module.Code).First(&existingModule).Error; err != nil {
			if err := db.Create(&module).Error; err != nil {
				return err
			}
		}
	}

	// 获取模块ID
	var cppModule, pythonModule, graphicalModule models.GESPModule
	db.Where("code = ?", "cpp").First(&cppModule)
	db.Where("code = ?", "python").First(&pythonModule)
	db.Where("code = ?", "graphical").First(&graphicalModule)

	// C++等级数据
	cppLevels := []models.GESPModuleLevel{
		{
			ModuleID:     cppModule.ID,
			Level:        1,
			Name:         "C++ 1级",
			Description:  "基础语法和变量",
			Requirements: "无基础要求",
			IsActive:     true,
		},
		{
			ModuleID:     cppModule.ID,
			Level:        2,
			Name:         "C++ 2级",
			Description:  "控制结构和函数",
			Requirements: "通过1级考试",
			IsActive:     true,
		},
		{
			ModuleID:     cppModule.ID,
			Level:        3,
			Name:         "C++ 3级",
			Description:  "数组和字符串",
			Requirements: "通过2级考试",
			IsActive:     true,
		},
		{
			ModuleID:     cppModule.ID,
			Level:        4,
			Name:         "C++ 4级",
			Description:  "指针和结构体",
			Requirements: "通过3级考试",
			IsActive:     true,
		},
	}

	// Python等级数据
	pythonLevels := []models.GESPModuleLevel{
		{
			ModuleID:     pythonModule.ID,
			Level:        1,
			Name:         "Python 1级",
			Description:  "基础语法和数据类型",
			Requirements: "无基础要求",
			IsActive:     true,
		},
		{
			ModuleID:     pythonModule.ID,
			Level:        2,
			Name:         "Python 2级",
			Description:  "控制流程和函数",
			Requirements: "通过1级考试",
			IsActive:     true,
		},
		{
			ModuleID:     pythonModule.ID,
			Level:        3,
			Name:         "Python 3级",
			Description:  "列表和字典",
			Requirements: "通过2级考试",
			IsActive:     true,
		},
		{
			ModuleID:     pythonModule.ID,
			Level:        4,
			Name:         "Python 4级",
			Description:  "文件操作和异常",
			Requirements: "通过3级考试",
			IsActive:     true,
		},
	}

	// 图形化等级数据
	graphicalLevels := []models.GESPModuleLevel{
		{
			ModuleID:     graphicalModule.ID,
			Level:        1,
			Name:         "图形化 1级",
			Description:  "基础图形绘制",
			Requirements: "无基础要求",
			IsActive:     true,
		},
		{
			ModuleID:     graphicalModule.ID,
			Level:        2,
			Name:         "图形化 2级",
			Description:  "交互和事件",
			Requirements: "通过1级考试",
			IsActive:     true,
		},
		{
			ModuleID:     graphicalModule.ID,
			Level:        3,
			Name:         "图形化 3级",
			Description:  "复杂图形和算法",
			Requirements: "通过2级考试",
			IsActive:     true,
		},
		{
			ModuleID:     graphicalModule.ID,
			Level:        4,
			Name:         "图形化 4级",
			Description:  "游戏开发基础",
			Requirements: "通过3级考试",
			IsActive:     true,
		},
	}

	// 设置主题数据
	cppLevels[0].SetTopics([]string{"变量声明", "基本数据类型", "输入输出"})
	cppLevels[1].SetTopics([]string{"if语句", "循环结构", "函数定义"})
	cppLevels[2].SetTopics([]string{"一维数组", "字符串处理", "排序算法"})
	cppLevels[3].SetTopics([]string{"指针基础", "结构体", "动态内存"})

	pythonLevels[0].SetTopics([]string{"变量和数据类型", "基本运算", "print函数"})
	pythonLevels[1].SetTopics([]string{"if-elif-else", "for循环", "函数定义"})
	pythonLevels[2].SetTopics([]string{"列表操作", "字典使用", "字符串方法"})
	pythonLevels[3].SetTopics([]string{"文件读写", "异常处理", "模块导入"})

	graphicalLevels[0].SetTopics([]string{"基本图形", "颜色设置", "简单动画"})
	graphicalLevels[1].SetTopics([]string{"鼠标事件", "键盘事件", "交互设计"})
	graphicalLevels[2].SetTopics([]string{"递归图形", "分形算法", "图形变换"})
	graphicalLevels[3].SetTopics([]string{"游戏循环", "碰撞检测", "音效处理"})

	// 创建等级数据
	allLevels := append(append(cppLevels, pythonLevels...), graphicalLevels...)
	for _, level := range allLevels {
		var existingLevel models.GESPModuleLevel
		if err := db.Where("module_id = ? AND level = ?", level.ModuleID, level.Level).First(&existingLevel).Error; err != nil {
			if err := db.Create(&level).Error; err != nil {
				return err
			}
		}
	}

	// 创建考试数据
	exams := []models.GESPModuleExam{
		{
			ModuleID:      cppModule.ID,
			Level:         3,
			Title:         "C++ 3级考试",
			Description:   "数组和字符串编程能力测试",
			Duration:      90,
			QuestionCount: 20,
			PassScore:     60,
			StartTime:     time.Now().AddDate(0, 0, 7),
			EndTime:       time.Now().AddDate(0, 0, 7).Add(90 * time.Minute),
			IsActive:      true,
		},
		{
			ModuleID:      cppModule.ID,
			Level:         4,
			Title:         "C++ 4级考试",
			Description:   "指针和结构体编程能力测试",
			Duration:      120,
			QuestionCount: 25,
			PassScore:     70,
			StartTime:     time.Now().AddDate(0, 0, 14),
			EndTime:       time.Now().AddDate(0, 0, 14).Add(120 * time.Minute),
			IsActive:      true,
		},
		{
			ModuleID:      pythonModule.ID,
			Level:         2,
			Title:         "Python 2级考试",
			Description:   "控制流程和函数编程能力测试",
			Duration:      90,
			QuestionCount: 20,
			PassScore:     60,
			StartTime:     time.Now().AddDate(0, 0, 5),
			EndTime:       time.Now().AddDate(0, 0, 5).Add(90 * time.Minute),
			IsActive:      true,
		},
		{
			ModuleID:      graphicalModule.ID,
			Level:         4,
			Title:         "图形化 4级考试",
			Description:   "游戏开发基础能力测试",
			Duration:      120,
			QuestionCount: 30,
			PassScore:     70,
			StartTime:     time.Now().AddDate(0, 0, 10),
			EndTime:       time.Now().AddDate(0, 0, 10).Add(120 * time.Minute),
			IsActive:      true,
		},
	}

	for _, exam := range exams {
		var existingExam models.GESPModuleExam
		if err := db.Where("module_id = ? AND level = ?", exam.ModuleID, exam.Level).First(&existingExam).Error; err != nil {
			if err := db.Create(&exam).Error; err != nil {
				return err
			}
		}
	}

	// 创建示例用户（如果不存在）
	var existingUser models.User
	if err := db.Where("username = ?", "demo").First(&existingUser).Error; err != nil {
		user := models.User{
			Username: "demo",
			Email:    "demo@example.com",
			Password: "$2a$10$92IXUNpkjO0rOQ5byMi.Ye4oKoEa3Ro9llC/.og/at2.uheWG/igi", // password
			Nickname: "演示用户",
			Level:    2,
			Points:   150,
		}
		if err := db.Create(&user).Error; err != nil {
			return err
		}
	}

	return nil
}
