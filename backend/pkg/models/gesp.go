package models

import (
	"time"

	"gorm.io/gorm"
)

// GESPLevel GESP等级模型
type GESPLevel struct {
	ID           uint           `json:"id" gorm:"primaryKey"`
	Level        int            `json:"level" gorm:"uniqueIndex;not null"`
	Name         string         `json:"name" gorm:"not null"`
	Description  string         `json:"description" gorm:"type:text"`
	Requirements string         `json:"requirements" gorm:"type:text"`
	IsActive     bool           `json:"is_active" gorm:"default:true"`
	CreatedAt    time.Time      `json:"created_at"`
	UpdatedAt    time.Time      `json:"updated_at"`
	DeletedAt    gorm.DeletedAt `json:"-" gorm:"index"`
}

// GESPExam GESP考试模型
type GESPExam struct {
	ID            uint           `json:"id" gorm:"primaryKey"`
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
}

// GESPQuestion GESP题目模型
type GESPQuestion struct {
	ID        uint           `json:"id" gorm:"primaryKey"`
	ExamID    uint           `json:"exam_id" gorm:"not null"`
	Type      string         `json:"type" gorm:"not null"` // programming, multiple_choice
	Title     string         `json:"title" gorm:"not null"`
	Content   string         `json:"content" gorm:"type:text"`
	Options   string         `json:"options" gorm:"type:text"` // JSON格式的选项数组
	Answer    string         `json:"answer" gorm:"type:text"`
	Score     int            `json:"score" gorm:"default:1"`
	Order     int            `json:"order" gorm:"not null"`
	CreatedAt time.Time      `json:"created_at"`
	UpdatedAt time.Time      `json:"updated_at"`
	DeletedAt gorm.DeletedAt `json:"-" gorm:"index"`

	Exam GESPExam `json:"exam" gorm:"foreignKey:ExamID"`
}

// GESPSubmission GESP考试提交记录
type GESPSubmission struct {
	ID        uint           `json:"id" gorm:"primaryKey"`
	UserID    uint           `json:"user_id" gorm:"not null"`
	ExamID    uint           `json:"exam_id" gorm:"not null"`
	Score     int            `json:"score" gorm:"default:0"`
	Status    string         `json:"status" gorm:"not null"` // passed, failed
	StartTime time.Time      `json:"start_time"`
	EndTime   *time.Time     `json:"end_time"`
	CreatedAt time.Time      `json:"created_at"`
	UpdatedAt time.Time      `json:"updated_at"`
	DeletedAt gorm.DeletedAt `json:"-" gorm:"index"`

	User User     `json:"user" gorm:"foreignKey:UserID"`
	Exam GESPExam `json:"exam" gorm:"foreignKey:ExamID"`
}

// Achievement 成就模型
type Achievement struct {
	ID          uint           `json:"id" gorm:"primaryKey"`
	Name        string         `json:"name" gorm:"not null"`
	Description string         `json:"description" gorm:"type:text"`
	Icon        string         `json:"icon"`
	Type        string         `json:"type" gorm:"not null"`       // problem_solved, streak, level_up, etc.
	Condition   string         `json:"condition" gorm:"type:text"` // JSON格式的解锁条件
	Points      int            `json:"points" gorm:"default:0"`
	IsActive    bool           `json:"is_active" gorm:"default:true"`
	CreatedAt   time.Time      `json:"created_at"`
	UpdatedAt   time.Time      `json:"updated_at"`
	DeletedAt   gorm.DeletedAt `json:"-" gorm:"index"`
}
