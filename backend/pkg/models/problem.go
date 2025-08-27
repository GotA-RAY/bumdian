package models

import (
	"time"

	"gorm.io/gorm"
)

// Problem 题目模型
type Problem struct {
	ID          uint           `json:"id" gorm:"primaryKey"`
	Title       string         `json:"title" gorm:"not null"`
	Description string         `json:"description" gorm:"type:text"`
	Difficulty  int            `json:"difficulty" gorm:"not null"`      // 1-5级难度
	TimeLimit   int            `json:"time_limit" gorm:"default:1000"`  // 毫秒
	MemoryLimit int            `json:"memory_limit" gorm:"default:128"` // MB
	Source      string         `json:"source" gorm:"not null"`          // local, luogu, codeforces
	SourceID    string         `json:"source_id"`                       // 来源平台的题目ID
	Tags        string         `json:"tags" gorm:"type:text"`           // JSON格式的标签数组
	IsActive    bool           `json:"is_active" gorm:"default:true"`
	CreatedAt   time.Time      `json:"created_at"`
	UpdatedAt   time.Time      `json:"updated_at"`
	DeletedAt   gorm.DeletedAt `json:"-" gorm:"index"`

	TestCases []TestCase `json:"test_cases" gorm:"foreignKey:ProblemID"`
}

// TestCase 测试用例模型
type TestCase struct {
	ID          uint           `json:"id" gorm:"primaryKey"`
	ProblemID   uint           `json:"problem_id" gorm:"not null"`
	Input       string         `json:"input" gorm:"type:text"`
	Output      string         `json:"output" gorm:"type:text"`
	Description string         `json:"description"`
	IsHidden    bool           `json:"is_hidden" gorm:"default:false"`
	CreatedAt   time.Time      `json:"created_at"`
	UpdatedAt   time.Time      `json:"updated_at"`
	DeletedAt   gorm.DeletedAt `json:"-" gorm:"index"`

	Problem Problem `json:"problem" gorm:"foreignKey:ProblemID"`
}

// Submission 提交记录模型
type Submission struct {
	ID         uint           `json:"id" gorm:"primaryKey"`
	UserID     uint           `json:"user_id" gorm:"not null"`
	ProblemID  uint           `json:"problem_id" gorm:"not null"`
	Language   string         `json:"language" gorm:"not null"` // python, cpp, java, javascript
	Code       string         `json:"code" gorm:"type:text"`
	Status     string         `json:"status" gorm:"not null"` // pending, running, accepted, wrong_answer, time_limit_exceeded, memory_limit_exceeded, compilation_error, runtime_error
	Score      int            `json:"score" gorm:"default:0"`
	TimeUsed   int            `json:"time_used"`   // 毫秒
	MemoryUsed int            `json:"memory_used"` // KB
	ErrorMsg   string         `json:"error_msg" gorm:"type:text"`
	CreatedAt  time.Time      `json:"created_at"`
	UpdatedAt  time.Time      `json:"updated_at"`
	DeletedAt  gorm.DeletedAt `json:"-" gorm:"index"`

	User    User    `json:"user" gorm:"foreignKey:UserID"`
	Problem Problem `json:"problem" gorm:"foreignKey:ProblemID"`
}
