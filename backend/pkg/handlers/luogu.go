package handlers

import (
	"net/http"
	"strconv"
	"time"

	"kids-coding-platform/pkg/database"
	"kids-coding-platform/pkg/models"

	"github.com/gin-gonic/gin"
)

// CreateLuoguProblemRequest 创建洛谷题目请求
type CreateLuoguProblemRequest struct {
	LuoguID     string                      `json:"luogu_id" binding:"required"`
	Title       string                      `json:"title" binding:"required"`
	Content     string                      `json:"content"`
	Type        string                      `json:"type" binding:"required"`
	Difficulty  string                      `json:"difficulty"`
	Tags        []string                    `json:"tags"`
	Options     []models.LuoguProblemOption `json:"options"`
	Answer      interface{}                 `json:"answer"`
	Explanation string                      `json:"explanation"`
	Source      string                      `json:"source"`
}

// HandleCreateLuoguProblem 创建洛谷题目
func HandleCreateLuoguProblem(c *gin.Context) {
	var req CreateLuoguProblemRequest
	if err := c.ShouldBindJSON(&req); err != nil {
		c.JSON(http.StatusBadRequest, gin.H{
			"success": false,
			"message": "请求参数错误: " + err.Error(),
		})
		return
	}

	// 检查题目是否已存在
	var existingProblem models.LuoguProblem
	if err := database.DB.Where("luogu_id = ?", req.LuoguID).First(&existingProblem).Error; err == nil {
		// 题目已存在，更新
		existingProblem.Title = req.Title
		existingProblem.Content = req.Content
		existingProblem.Type = req.Type
		existingProblem.Difficulty = req.Difficulty
		existingProblem.SetTags(req.Tags)
		existingProblem.SetOptions(req.Options)
		existingProblem.SetAnswer(req.Answer)
		existingProblem.Explanation = req.Explanation
		existingProblem.Source = req.Source
		existingProblem.UpdatedAt = time.Now()

		if err := database.DB.Save(&existingProblem).Error; err != nil {
			c.JSON(http.StatusInternalServerError, gin.H{
				"success": false,
				"message": "更新题目失败: " + err.Error(),
			})
			return
		}

		c.JSON(http.StatusOK, gin.H{
			"success": true,
			"message": "题目更新成功",
			"data":    existingProblem,
		})
		return
	}

	// 创建新题目
	problem := models.LuoguProblem{
		LuoguID:     req.LuoguID,
		Title:       req.Title,
		Content:     req.Content,
		Type:        req.Type,
		Difficulty:  req.Difficulty,
		Explanation: req.Explanation,
		Source:      req.Source,
		IsActive:    true,
	}
	problem.SetTags(req.Tags)
	problem.SetOptions(req.Options)
	problem.SetAnswer(req.Answer)

	if err := database.DB.Create(&problem).Error; err != nil {
		c.JSON(http.StatusInternalServerError, gin.H{
			"success": false,
			"message": "创建题目失败: " + err.Error(),
		})
		return
	}

	c.JSON(http.StatusCreated, gin.H{
		"success": true,
		"message": "题目创建成功",
		"data":    problem,
	})
}

// HandleGetLuoguProblems 获取洛谷题目列表
func HandleGetLuoguProblems(c *gin.Context) {
	var problems []models.LuoguProblem

	query := database.DB.Where("is_active = ?", true)

	// 按类型过滤
	if problemType := c.Query("type"); problemType != "" {
		query = query.Where("type = ?", problemType)
	}

	// 按难度过滤
	if difficulty := c.Query("difficulty"); difficulty != "" {
		query = query.Where("difficulty = ?", difficulty)
	}

	// 分页
	page, _ := strconv.Atoi(c.DefaultQuery("page", "1"))
	pageSize, _ := strconv.Atoi(c.DefaultQuery("page_size", "20"))
	offset := (page - 1) * pageSize

	var total int64
	query.Model(&models.LuoguProblem{}).Count(&total)

	if err := query.Offset(offset).Limit(pageSize).Order("created_at DESC").Find(&problems).Error; err != nil {
		c.JSON(http.StatusInternalServerError, gin.H{
			"success": false,
			"message": "获取题目列表失败: " + err.Error(),
		})
		return
	}

	c.JSON(http.StatusOK, gin.H{
		"success": true,
		"data": gin.H{
			"problems":  problems,
			"total":     total,
			"page":      page,
			"page_size": pageSize,
		},
	})
}

// HandleGetLuoguProblem 获取单个洛谷题目
func HandleGetLuoguProblem(c *gin.Context) {
	id := c.Param("id")

	var problem models.LuoguProblem
	if err := database.DB.Where("id = ? OR luogu_id = ?", id, id).First(&problem).Error; err != nil {
		c.JSON(http.StatusNotFound, gin.H{
			"success": false,
			"message": "题目不存在",
		})
		return
	}

	c.JSON(http.StatusOK, gin.H{
		"success": true,
		"data":    problem,
	})
}

// HandleGetLuoguStats 获取洛谷题目统计信息
func HandleGetLuoguStats(c *gin.Context) {
	var totalProblems int64
	var typeStats []struct {
		Type  string `json:"type"`
		Count int64  `json:"count"`
	}
	var difficultyStats []struct {
		Difficulty string `json:"difficulty"`
		Count      int64  `json:"count"`
	}

	// 总题目数
	database.DB.Model(&models.LuoguProblem{}).Where("is_active = ?", true).Count(&totalProblems)

	// 按类型统计
	database.DB.Model(&models.LuoguProblem{}).
		Select("type, count(*) as count").
		Where("is_active = ?", true).
		Group("type").
		Scan(&typeStats)

	// 按难度统计
	database.DB.Model(&models.LuoguProblem{}).
		Select("difficulty, count(*) as count").
		Where("is_active = ?", true).
		Group("difficulty").
		Scan(&difficultyStats)

	// 获取最后更新时间
	var lastUpdated time.Time
	database.DB.Model(&models.LuoguProblem{}).
		Select("MAX(updated_at)").
		Scan(&lastUpdated)

	c.JSON(http.StatusOK, gin.H{
		"success": true,
		"data": gin.H{
			"total_problems":   totalProblems,
			"type_stats":       typeStats,
			"difficulty_stats": difficultyStats,
			"last_updated":     lastUpdated,
		},
	})
}

// HandleDeleteLuoguProblem 删除洛谷题目
func HandleDeleteLuoguProblem(c *gin.Context) {
	id := c.Param("id")

	var problem models.LuoguProblem
	if err := database.DB.Where("id = ? OR luogu_id = ?", id, id).First(&problem).Error; err != nil {
		c.JSON(http.StatusNotFound, gin.H{
			"success": false,
			"message": "题目不存在",
		})
		return
	}

	// 软删除
	problem.IsActive = false
	if err := database.DB.Save(&problem).Error; err != nil {
		c.JSON(http.StatusInternalServerError, gin.H{
			"success": false,
			"message": "删除题目失败: " + err.Error(),
		})
		return
	}

	c.JSON(http.StatusOK, gin.H{
		"success": true,
		"message": "题目删除成功",
	})
}
