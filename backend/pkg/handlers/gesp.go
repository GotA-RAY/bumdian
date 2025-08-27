package handlers

import (
	"net/http"
	"time"

	"kids-coding-platform/pkg/database"
	"kids-coding-platform/pkg/models"

	"github.com/gin-gonic/gin"
)

// GESPModuleResponse GESP模块响应
type GESPModuleResponse struct {
	Code         string `json:"code"`
	Name         string `json:"name"`
	Description  string `json:"description"`
	Icon         string `json:"icon"`
	Color        string `json:"color"`
	TotalLevels  int    `json:"total_levels"`
	CurrentLevel int    `json:"current_level"`
}

// GESPLevelResponse GESP等级响应
type GESPLevelResponse struct {
	Level        int      `json:"level"`
	Name         string   `json:"name"`
	Description  string   `json:"description"`
	Requirements string   `json:"requirements"`
	Topics       []string `json:"topics"`
}

// GESPExamResponse GESP考试响应
type GESPExamResponse struct {
	ID            uint      `json:"id"`
	Level         int       `json:"level"`
	Title         string    `json:"title"`
	Description   string    `json:"description"`
	Duration      int       `json:"duration"`
	QuestionCount int       `json:"question_count"`
	StartTime     time.Time `json:"start_time"`
	EndTime       time.Time `json:"end_time"`
}

// GESPSubmissionResponse GESP提交记录响应
type GESPSubmissionResponse struct {
	ID        uint       `json:"id"`
	Level     int        `json:"level"`
	Score     int        `json:"score"`
	Status    string     `json:"status"`
	StartTime time.Time  `json:"start_time"`
	EndTime   *time.Time `json:"end_time"`
}

// GESPOverviewResponse GESP概览响应
type GESPOverviewResponse struct {
	Module        GESPModuleResponse       `json:"module"`
	Levels        []GESPLevelResponse      `json:"levels"`
	UpcomingExams []GESPExamResponse       `json:"upcoming_exams"`
	ExamHistory   []GESPSubmissionResponse `json:"exam_history"`
}

// HandleGetGESPModules 获取GESP模块列表
func HandleGetGESPModules(c *gin.Context) {
	var modules []models.GESPModule
	if err := database.GetDB().Where("is_active = ?", true).Find(&modules).Error; err != nil {
		c.JSON(http.StatusInternalServerError, gin.H{"error": "获取模块失败"})
		return
	}

	var response []GESPModuleResponse
	for _, module := range modules {
		// 获取用户当前等级（这里简化处理，实际应该从用户进度表获取）
		currentLevel := 1 // 默认值

		response = append(response, GESPModuleResponse{
			Code:         module.Code,
			Name:         module.Name,
			Description:  module.Description,
			Icon:         module.Icon,
			Color:        module.Color,
			TotalLevels:  module.TotalLevels,
			CurrentLevel: currentLevel,
		})
	}

	c.JSON(http.StatusOK, gin.H{
		"success": true,
		"data":    response,
	})
}

// HandleGetGESPModule 获取特定GESP模块详情
func HandleGetGESPModule(c *gin.Context) {
	moduleCode := c.Param("code")

	var module models.GESPModule
	if err := database.GetDB().Where("code = ? AND is_active = ?", moduleCode, true).First(&module).Error; err != nil {
		c.JSON(http.StatusNotFound, gin.H{"error": "模块不存在"})
		return
	}

	// 获取等级信息
	var levels []models.GESPModuleLevel
	if err := database.GetDB().Where("module_id = ? AND is_active = ?", module.ID, true).Order("level").Find(&levels).Error; err != nil {
		c.JSON(http.StatusInternalServerError, gin.H{"error": "获取等级信息失败"})
		return
	}

	// 获取即将到来的考试
	var upcomingExams []models.GESPModuleExam
	if err := database.GetDB().Where("module_id = ? AND is_active = ? AND start_time > ?", module.ID, true, time.Now()).Order("start_time").Find(&upcomingExams).Error; err != nil {
		c.JSON(http.StatusInternalServerError, gin.H{"error": "获取考试信息失败"})
		return
	}

	// 获取考试历史（这里简化处理，实际应该从用户提交记录获取）
	var examHistory []models.GESPModuleSubmission
	if err := database.GetDB().Where("module_id = ?", module.ID).Order("created_at DESC").Limit(10).Find(&examHistory).Error; err != nil {
		c.JSON(http.StatusInternalServerError, gin.H{"error": "获取考试历史失败"})
		return
	}

	// 构建响应数据
	var levelResponses []GESPLevelResponse
	for _, level := range levels {
		levelResponses = append(levelResponses, GESPLevelResponse{
			Level:        level.Level,
			Name:         level.Name,
			Description:  level.Description,
			Requirements: level.Requirements,
			Topics:       level.GetTopics(),
		})
	}

	var examResponses []GESPExamResponse
	for _, exam := range upcomingExams {
		examResponses = append(examResponses, GESPExamResponse{
			ID:            exam.ID,
			Level:         exam.Level,
			Title:         exam.Title,
			Description:   exam.Description,
			Duration:      exam.Duration,
			QuestionCount: exam.QuestionCount,
			StartTime:     exam.StartTime,
			EndTime:       exam.EndTime,
		})
	}

	var historyResponses []GESPSubmissionResponse
	for _, submission := range examHistory {
		historyResponses = append(historyResponses, GESPSubmissionResponse{
			ID:        submission.ID,
			Level:     submission.Level,
			Score:     submission.Score,
			Status:    submission.Status,
			StartTime: submission.StartTime,
			EndTime:   submission.EndTime,
		})
	}

	// 获取用户当前等级
	currentLevel := 1 // 默认值，实际应该从用户进度表获取

	response := GESPOverviewResponse{
		Module: GESPModuleResponse{
			Code:         module.Code,
			Name:         module.Name,
			Description:  module.Description,
			Icon:         module.Icon,
			Color:        module.Color,
			TotalLevels:  module.TotalLevels,
			CurrentLevel: currentLevel,
		},
		Levels:        levelResponses,
		UpcomingExams: examResponses,
		ExamHistory:   historyResponses,
	}

	c.JSON(http.StatusOK, gin.H{
		"success": true,
		"data":    response,
	})
}

// HandleGetGESPLevels 获取GESP等级列表
func HandleGetGESPLevels(c *gin.Context) {
	moduleCode := c.Param("code")

	var module models.GESPModule
	if err := database.GetDB().Where("code = ? AND is_active = ?", moduleCode, true).First(&module).Error; err != nil {
		c.JSON(http.StatusNotFound, gin.H{"error": "模块不存在"})
		return
	}

	var levels []models.GESPModuleLevel
	if err := database.GetDB().Where("module_id = ? AND is_active = ?", module.ID, true).Order("level").Find(&levels).Error; err != nil {
		c.JSON(http.StatusInternalServerError, gin.H{"error": "获取等级信息失败"})
		return
	}

	var response []GESPLevelResponse
	for _, level := range levels {
		response = append(response, GESPLevelResponse{
			Level:        level.Level,
			Name:         level.Name,
			Description:  level.Description,
			Requirements: level.Requirements,
			Topics:       level.GetTopics(),
		})
	}

	c.JSON(http.StatusOK, gin.H{
		"success": true,
		"data":    response,
	})
}

// HandleGetGESPExams 获取GESP考试列表
func HandleGetGESPExams(c *gin.Context) {
	moduleCode := c.Param("code")

	var module models.GESPModule
	if err := database.GetDB().Where("code = ? AND is_active = ?", moduleCode, true).First(&module).Error; err != nil {
		c.JSON(http.StatusNotFound, gin.H{"error": "模块不存在"})
		return
	}

	var exams []models.GESPModuleExam
	if err := database.GetDB().Where("module_id = ? AND is_active = ?", module.ID, true).Order("start_time").Find(&exams).Error; err != nil {
		c.JSON(http.StatusInternalServerError, gin.H{"error": "获取考试信息失败"})
		return
	}

	var response []GESPExamResponse
	for _, exam := range exams {
		response = append(response, GESPExamResponse{
			ID:            exam.ID,
			Level:         exam.Level,
			Title:         exam.Title,
			Description:   exam.Description,
			Duration:      exam.Duration,
			QuestionCount: exam.QuestionCount,
			StartTime:     exam.StartTime,
			EndTime:       exam.EndTime,
		})
	}

	c.JSON(http.StatusOK, gin.H{
		"success": true,
		"data":    response,
	})
}

// HandleGetGESPHistory 获取GESP考试历史
func HandleGetGESPHistory(c *gin.Context) {
	moduleCode := c.Param("code")

	var module models.GESPModule
	if err := database.GetDB().Where("code = ? AND is_active = ?", moduleCode, true).First(&module).Error; err != nil {
		c.JSON(http.StatusNotFound, gin.H{"error": "模块不存在"})
		return
	}

	var submissions []models.GESPModuleSubmission
	if err := database.GetDB().Where("module_id = ?", module.ID).Order("created_at DESC").Find(&submissions).Error; err != nil {
		c.JSON(http.StatusInternalServerError, gin.H{"error": "获取考试历史失败"})
		return
	}

	var response []GESPSubmissionResponse
	for _, submission := range submissions {
		response = append(response, GESPSubmissionResponse{
			ID:        submission.ID,
			Level:     submission.Level,
			Score:     submission.Score,
			Status:    submission.Status,
			StartTime: submission.StartTime,
			EndTime:   submission.EndTime,
		})
	}

	c.JSON(http.StatusOK, gin.H{
		"success": true,
		"data":    response,
	})
}
