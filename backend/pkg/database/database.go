package database

import (
	"fmt"
	"log"
	"os"

	"gorm.io/driver/postgres"
	"gorm.io/driver/sqlite"
	"gorm.io/gorm"
	"gorm.io/gorm/logger"

	"kids-coding-platform/pkg/models"
)

var DB *gorm.DB

// InitDatabase 初始化数据库连接
func InitDatabase() error {
	var err error

	dbType := os.Getenv("DB_TYPE")
	if dbType == "" {
		dbType = "sqlite" // 默认使用SQLite
	}

	switch dbType {
	case "postgres":
		err = initPostgreSQL()
	case "sqlite":
		err = initSQLite()
	default:
		return fmt.Errorf("unsupported database type: %s", dbType)
	}

	if err != nil {
		return err
	}

	// 自动迁移数据库表
	err = autoMigrate()
	if err != nil {
		return err
	}

	// 初始化种子数据
	if err := SeedData(); err != nil {
		log.Printf("初始化种子数据失败: %v", err)
		return err
	}

	log.Println("数据库初始化完成")
	return nil
}

// initPostgreSQL 初始化PostgreSQL连接
func initPostgreSQL() error {
	host := os.Getenv("DB_HOST")
	port := os.Getenv("DB_PORT")
	user := os.Getenv("DB_USER")
	password := os.Getenv("DB_PASSWORD")
	dbname := os.Getenv("DB_NAME")

	if host == "" {
		host = "localhost"
	}
	if port == "" {
		port = "5432"
	}
	if user == "" {
		user = "admin"
	}
	if password == "" {
		password = "password123"
	}
	if dbname == "" {
		dbname = "kids_coding"
	}

	dsn := fmt.Sprintf("host=%s user=%s password=%s dbname=%s port=%s sslmode=disable TimeZone=Asia/Shanghai",
		host, user, password, dbname, port)

	var err error
	DB, err = gorm.Open(postgres.Open(dsn), &gorm.Config{
		Logger: logger.Default.LogMode(logger.Info),
	})

	return err
}

// initSQLite 初始化SQLite连接
func initSQLite() error {
	dbPath := os.Getenv("DB_PATH")
	if dbPath == "" {
		dbPath = "data/kids_coding.db"
	}

	// 确保数据目录存在
	dir := "data"
	if _, err := os.Stat(dir); os.IsNotExist(err) {
		if err := os.MkdirAll(dir, 0755); err != nil {
			return err
		}
	}

	var err error
	DB, err = gorm.Open(sqlite.Open(dbPath), &gorm.Config{
		Logger: logger.Default.LogMode(logger.Info),
	})

	return err
}

// autoMigrate 自动迁移数据库表
func autoMigrate() error {
	return DB.AutoMigrate(
		&models.User{},
		&models.UserProgress{},
		&models.UserAchievement{},
		&models.Problem{},
		&models.TestCase{},
		&models.Submission{},
		&models.GESPLevel{},
		&models.GESPExam{},
		&models.GESPQuestion{},
		&models.GESPSubmission{},
		&models.Achievement{},
		&models.GESPModule{},
		&models.GESPModuleLevel{},
		&models.GESPModuleExam{},
		&models.GESPModuleSubmission{},
		&models.GESPUserProgress{},
		&models.LuoguProblem{},
	)
}

// GetDB 获取数据库实例
func GetDB() *gorm.DB {
	return DB
}
