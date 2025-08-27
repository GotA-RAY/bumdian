package models

import (
	"encoding/json"
	"time"

	"gorm.io/gorm"
)

// LuoguProblem 洛谷题目模型
type LuoguProblem struct {
	ID          uint           `json:"id" gorm:"primaryKey"`
	LuoguID     string         `json:"luogu_id" gorm:"uniqueIndex;not null"` // 洛谷题目ID
	Title       string         `json:"title" gorm:"not null"`                // 题目标题
	Content     string         `json:"content" gorm:"type:text"`             // 题目内容
	Type        string         `json:"type" gorm:"not null"`                 // 题目类型: choice, fill, judge
	Difficulty  string         `json:"difficulty"`                           // 难度: 入门, 普及, 提高, 省选, NOI
	Tags        string         `json:"tags" gorm:"type:text"`                // 标签（JSON数组）
	Options     string         `json:"options" gorm:"type:text"`             // 选项（JSON对象）
	Answer      string         `json:"answer" gorm:"type:text"`              // 答案
	Explanation string         `json:"explanation" gorm:"type:text"`         // 解析
	Source      string         `json:"source"`                               // 来源
	IsActive    bool           `json:"is_active" gorm:"default:true"`
	CreatedAt   time.Time      `json:"created_at"`
	UpdatedAt   time.Time      `json:"updated_at"`
	DeletedAt   gorm.DeletedAt `json:"-" gorm:"index"`
}

// LuoguProblemOption 洛谷题目选项
type LuoguProblemOption struct {
	Key   string `json:"key"`   // 选项键（A, B, C, D）
	Value string `json:"value"` // 选项内容
}

// GetTags 获取标签数组
func (p *LuoguProblem) GetTags() []string {
	var tags []string
	if p.Tags != "" {
		json.Unmarshal([]byte(p.Tags), &tags)
	}
	return tags
}

// SetTags 设置标签数组
func (p *LuoguProblem) SetTags(tags []string) {
	if data, err := json.Marshal(tags); err == nil {
		p.Tags = string(data)
	}
}

// GetOptions 获取选项数组
func (p *LuoguProblem) GetOptions() []LuoguProblemOption {
	var options []LuoguProblemOption
	if p.Options != "" {
		json.Unmarshal([]byte(p.Options), &options)
	}
	return options
}

// SetOptions 设置选项数组
func (p *LuoguProblem) SetOptions(options []LuoguProblemOption) {
	if data, err := json.Marshal(options); err == nil {
		p.Options = string(data)
	}
}

// GetAnswer 获取答案
func (p *LuoguProblem) GetAnswer() interface{} {
	var answer interface{}
	if p.Answer != "" {
		json.Unmarshal([]byte(p.Answer), &answer)
	}
	return answer
}

// SetAnswer 设置答案
func (p *LuoguProblem) SetAnswer(answer interface{}) {
	if data, err := json.Marshal(answer); err == nil {
		p.Answer = string(data)
	}
}
