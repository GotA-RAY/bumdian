package main

import (
	"log"
	"os"

	"kids-coding-platform/pkg/database"
	"kids-coding-platform/pkg/handlers"

	"github.com/gin-gonic/gin"
	"github.com/joho/godotenv"
)

func main() {

	log.Println("server turn on")
	// 加载环境变量
	if err := godotenv.Load(); err != nil {
		log.Println("No .env file found, using system environment variables")
	}

	// 初始化数据库
	if err := database.InitDatabase(); err != nil {
		log.Fatal("数据库初始化失败:", err)
	}

	// 设置Gin模式
	if os.Getenv("GIN_MODE") == "" {
		gin.SetMode(gin.ReleaseMode)
	}

	// 创建Gin路由器
	r := gin.Default()

	// 添加CORS中间件
	r.Use(func(c *gin.Context) {
		c.Header("Access-Control-Allow-Origin", "*")
		c.Header("Access-Control-Allow-Methods", "GET, POST, PUT, DELETE, OPTIONS")
		c.Header("Access-Control-Allow-Headers", "Origin, Content-Type, Content-Length, Accept-Encoding, X-CSRF-Token, Authorization")

		if c.Request.Method == "OPTIONS" {
			c.AbortWithStatus(204)
			return
		}

		c.Next()
	})

	// API路由组
	api := r.Group("/api")
	{
		// 健康检查
		api.GET("/health", func(c *gin.Context) {
			c.JSON(200, gin.H{
				"status":  "ok",
				"message": "少儿编程平台后端服务运行正常",
			})
		})

		// 用户相关路由
		users := api.Group("/users")
		{
			users.POST("/register", func(c *gin.Context) {
				c.JSON(200, gin.H{
					"message": "注册功能待实现",
				})
			})
			users.POST("/login", func(c *gin.Context) {
				c.JSON(200, gin.H{
					"message": "登录功能待实现",
				})
			})
			users.GET("/profile", func(c *gin.Context) {
				c.JSON(200, gin.H{
					"message": "获取用户资料功能待实现",
				})
			})
			users.PUT("/profile", func(c *gin.Context) {
				c.JSON(200, gin.H{
					"message": "更新用户资料功能待实现",
				})
			})
		}

		// 题目相关路由
		problems := api.Group("/problems")
		{
			problems.GET("", func(c *gin.Context) {
				c.JSON(200, gin.H{
					"message": "获取题目列表功能待实现",
				})
			})
			problems.GET("/:id", func(c *gin.Context) {
				id := c.Param("id")
				c.JSON(200, gin.H{
					"message": "获取题目详情功能待实现",
					"id":      id,
				})
			})
			problems.POST("/:id/submit", func(c *gin.Context) {
				id := c.Param("id")
				c.JSON(200, gin.H{
					"message": "提交解答功能待实现",
					"id":      id,
				})
			})
		}

		// GESP考试相关路由
		gesp := api.Group("/gesp")
		{
			gesp.GET("/modules", handlers.HandleGetGESPModules)
			gesp.GET("/modules/:code", handlers.HandleGetGESPModule)
			gesp.GET("/modules/:code/levels", handlers.HandleGetGESPLevels)
			gesp.GET("/modules/:code/exams", handlers.HandleGetGESPExams)
			gesp.GET("/modules/:code/history", handlers.HandleGetGESPHistory)
		}

		// 洛谷题目API
		luogu := api.Group("/luogu")
		{
			luogu.POST("/problems", handlers.HandleCreateLuoguProblem)
			luogu.GET("/problems", handlers.HandleGetLuoguProblems)
			luogu.GET("/problems/:id", handlers.HandleGetLuoguProblem)
			luogu.DELETE("/problems/:id", handlers.HandleDeleteLuoguProblem)
			luogu.GET("/stats", handlers.HandleGetLuoguStats)
		}

		// 进度相关路由
		progress := api.Group("/progress")
		{
			progress.GET("", func(c *gin.Context) {
				c.JSON(200, gin.H{
					"message": "获取学习进度功能待实现",
				})
			})
			progress.GET("/stats", func(c *gin.Context) {
				c.JSON(200, gin.H{
					"message": "获取统计数据功能待实现",
				})
			})
		}
	}

	// 获取端口
	port := os.Getenv("SERVER_PORT")
	if port == "" {
		port = "8080"
	}

	// 启动服务器
	log.Printf("服务器启动在端口 %s", port)
	if err := r.Run(":" + port); err != nil {
		log.Fatal("启动服务器失败:", err)
	}
}
