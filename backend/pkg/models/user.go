package models

import (
	"time"

	"gorm.io/gorm"
)

// User 用户模型
type User struct {
	ID        uint           `json:"id" gorm:"primaryKey"`
	Username  string         `json:"username" gorm:"uniqueIndex;not null"`
	Email     string         `json:"email" gorm:"uniqueIndex;not null"`
	Password  string         `json:"-" gorm:"not null"` // 不在JSON中显示密码
	Nickname  string         `json:"nickname"`
	Avatar    string         `json:"avatar"`
	Bio       string         `json:"bio"`
	Level     int            `json:"level" gorm:"default:1"`
	Points    int            `json:"points" gorm:"default:0"`
	LuoguID   string         `json:"luogu_id" gorm:"uniqueIndex"` // 洛谷用户ID
	CreatedAt time.Time      `json:"created_at"`
	UpdatedAt time.Time      `json:"updated_at"`
	DeletedAt gorm.DeletedAt `json:"-" gorm:"index"`
}

// UserProgress 用户进度模型
type UserProgress struct {
	ID              uint           `json:"id" gorm:"primaryKey"`
	UserID          uint           `json:"user_id" gorm:"not null"`
	ProblemID       uint           `json:"problem_id" gorm:"not null"`
	Status          string         `json:"status" gorm:"not null"` // solved, attempted, not_started
	SubmissionCount int            `json:"submission_count" gorm:"default:0"`
	BestScore       int            `json:"best_score" gorm:"default:0"`
	LastSubmittedAt *time.Time     `json:"last_submitted_at"`
	CreatedAt       time.Time      `json:"created_at"`
	UpdatedAt       time.Time      `json:"updated_at"`
	DeletedAt       gorm.DeletedAt `json:"-" gorm:"index"`

	User    User    `json:"user" gorm:"foreignKey:UserID"`
	Problem Problem `json:"problem" gorm:"foreignKey:ProblemID"`
}

// UserAchievement 用户成就模型
type UserAchievement struct {
	ID            uint           `json:"id" gorm:"primaryKey"`
	UserID        uint           `json:"user_id" gorm:"not null"`
	AchievementID uint           `json:"achievement_id" gorm:"not null"`
	UnlockedAt    time.Time      `json:"unlocked_at"`
	CreatedAt     time.Time      `json:"created_at"`
	UpdatedAt     time.Time      `json:"updated_at"`
	DeletedAt     gorm.DeletedAt `json:"-" gorm:"index"`

	User        User        `json:"user" gorm:"foreignKey:UserID"`
	Achievement Achievement `json:"achievement" gorm:"foreignKey:AchievementID"`
}
