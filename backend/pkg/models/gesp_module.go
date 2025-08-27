package models

import (
	"encoding/json"
	"time"

	"gorm.io/gorm"
)

// GESPModule GESP模块模型
type GESPModule struct {
	ID          uint           `json:"id" gorm:"primaryKey"`
	Name        string         `json:"name" gorm:"not null"`             // C++编程, Python编程, 图形化编程
	Code        string         `json:"code" gorm:"uniqueIndex;not null"` // cpp, python, graphical
	Description string         `json:"description" gorm:"type:text"`
	Icon        string         `json:"icon"`
	Color       string         `json:"color"` // blue, green, purple
	TotalLevels int            `json:"total_levels" gorm:"default:8"`
	IsActive    bool           `json:"is_active" gorm:"default:true"`
	CreatedAt   time.Time      `json:"created_at"`
	UpdatedAt   time.Time      `json:"updated_at"`
	DeletedAt   gorm.DeletedAt `json:"-" gorm:"index"`
}

// GESPModuleLevel GESP模块等级模型
type GESPModuleLevel struct {
	ID           uint           `json:"id" gorm:"primaryKey"`
	ModuleID     uint           `json:"module_id" gorm:"not null"`
	Level        int            `json:"level" gorm:"not null"`
	Name         string         `json:"name" gorm:"not null"`
	Description  string         `json:"description" gorm:"type:text"`
	Requirements string         `json:"requirements" gorm:"type:text"`
	Topics       string         `json:"topics" gorm:"type:text"` // JSON格式的主题数组
	IsActive     bool           `json:"is_active" gorm:"default:true"`
	CreatedAt    time.Time      `json:"created_at"`
	UpdatedAt    time.Time      `json:"updated_at"`
	DeletedAt    gorm.DeletedAt `json:"-" gorm:"index"`

	Module GESPModule `json:"module" gorm:"foreignKey:ModuleID"`
}

// GESPModuleExam GESP模块考试模型
type GESPModuleExam struct {
	ID            uint           `json:"id" gorm:"primaryKey"`
	ModuleID      uint           `json:"module_id" gorm:"not null"`
	Level         int            `json:"level" gorm:"not null"`
	Title         string         `json:"title" gorm:"not null"`
	Description   string         `json:"description" gorm:"type:text"`
	Duration      int            `json:"duration" gorm:"not null"` // 分钟
	QuestionCount int            `json:"question_count" gorm:"not null"`
	PassScore     int            `json:"pass_score" gorm:"not null"`
	StartTime     time.Time      `json:"start_time"`
	EndTime       time.Time      `json:"end_time"`
	IsActive      bool           `json:"is_active" gorm:"default:true"`
	CreatedAt     time.Time      `json:"created_at"`
	UpdatedAt     time.Time      `json:"updated_at"`
	DeletedAt     gorm.DeletedAt `json:"-" gorm:"index"`

	Module GESPModule `json:"module" gorm:"foreignKey:ModuleID"`
}

// GESPModuleSubmission GESP模块考试提交记录
type GESPModuleSubmission struct {
	ID        uint           `json:"id" gorm:"primaryKey"`
	UserID    uint           `json:"user_id" gorm:"not null"`
	ModuleID  uint           `json:"module_id" gorm:"not null"`
	Level     int            `json:"level" gorm:"not null"`
	Score     int            `json:"score" gorm:"default:0"`
	Status    string         `json:"status" gorm:"not null"` // passed, failed
	StartTime time.Time      `json:"start_time"`
	EndTime   *time.Time     `json:"end_time"`
	CreatedAt time.Time      `json:"created_at"`
	UpdatedAt time.Time      `json:"updated_at"`
	DeletedAt gorm.DeletedAt `json:"-" gorm:"index"`

	User   User       `json:"user" gorm:"foreignKey:UserID"`
	Module GESPModule `json:"module" gorm:"foreignKey:ModuleID"`
}

// GESPUserProgress GESP用户进度模型
type GESPUserProgress struct {
	ID        uint           `json:"id" gorm:"primaryKey"`
	UserID    uint           `json:"user_id" gorm:"not null"`
	ModuleID  uint           `json:"module_id" gorm:"not null"`
	Level     int            `json:"level" gorm:"not null"`
	Status    string         `json:"status" gorm:"not null"` // unlocked, in_progress, completed
	Score     int            `json:"score" gorm:"default:0"`
	CreatedAt time.Time      `json:"created_at"`
	UpdatedAt time.Time      `json:"updated_at"`
	DeletedAt gorm.DeletedAt `json:"-" gorm:"index"`

	User   User       `json:"user" gorm:"foreignKey:UserID"`
	Module GESPModule `json:"module" gorm:"foreignKey:ModuleID"`
}

// GetTopics 获取主题数组
func (l *GESPModuleLevel) GetTopics() []string {
	var topics []string
	if l.Topics != "" {
		json.Unmarshal([]byte(l.Topics), &topics)
	}
	return topics
}

// SetTopics 设置主题数组
func (l *GESPModuleLevel) SetTopics(topics []string) {
	if data, err := json.Marshal(topics); err == nil {
		l.Topics = string(data)
	}
}
