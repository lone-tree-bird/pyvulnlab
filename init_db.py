"""初始化 MySQL 数据库，插入预置数据"""
import os
import pymysql
from config import Config

def init_database():
    os.makedirs(Config.UPLOAD_FOLDER, exist_ok=True)

    conn = pymysql.connect(
        host=Config.MYSQL_HOST,
        port=Config.MYSQL_PORT,
        user=Config.MYSQL_USER,
        password=Config.MYSQL_PASSWORD,
        charset="utf8mb4",
    )
    try:
        with conn.cursor() as cursor:
            cursor.execute(
                f"CREATE DATABASE IF NOT EXISTS `{Config.MYSQL_DATABASE}` "
                "DEFAULT CHARACTER SET utf8mb4"
            )
        conn.commit()
    finally:
        conn.close()

    conn = pymysql.connect(
        host=Config.MYSQL_HOST,
        port=Config.MYSQL_PORT,
        user=Config.MYSQL_USER,
        password=Config.MYSQL_PASSWORD,
        database=Config.MYSQL_DATABASE,
        charset="utf8mb4",
    )
    try:
        with conn.cursor() as cursor:
            cursor.execute("SET FOREIGN_KEY_CHECKS = 0")
            cursor.execute("DROP TABLE IF EXISTS comments")
            cursor.execute("DROP TABLE IF EXISTS posts")
            cursor.execute("DROP TABLE IF EXISTS users")
            cursor.execute("SET FOREIGN_KEY_CHECKS = 1")

            cursor.execute("""
                CREATE TABLE users (
                    id INT PRIMARY KEY AUTO_INCREMENT,
                    username VARCHAR(64) UNIQUE NOT NULL,
                    password VARCHAR(128) NOT NULL,
                    role VARCHAR(20) DEFAULT 'user',
                    created_at DATETIME DEFAULT CURRENT_TIMESTAMP
                )
            """)
            cursor.execute("""
                CREATE TABLE posts (
                    id INT PRIMARY KEY AUTO_INCREMENT,
                    title VARCHAR(255) NOT NULL,
                    content TEXT NOT NULL,
                    author_id INT,
                    created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
                    FOREIGN KEY (author_id) REFERENCES users(id)
                )
            """)
            cursor.execute("""
                CREATE TABLE comments (
                    id INT PRIMARY KEY AUTO_INCREMENT,
                    post_id INT NOT NULL,
                    content TEXT NOT NULL,
                    author_id INT,
                    created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
                    FOREIGN KEY (post_id) REFERENCES posts(id),
                    FOREIGN KEY (author_id) REFERENCES users(id)
                )
            """)

            users = [
                ("admin", "admin123", "admin"),
                ("user1", "123456", "user"),
                ("user2", "password", "user"),
            ]
            cursor.executemany(
                "INSERT INTO users (username, password, role) VALUES (%s, %s, %s)",
                users,
            )

            posts = [
                ("欢迎来到 PyVulnLab", "这是一个用于渗透测试教学的靶场，请勿部署到公网！", 1),
                ("SQL 注入实验指南", "尝试在搜索框输入特殊字符...", 1),
                ("XSS 实验指南", "尝试在评论区插入 HTML 标签...", 2),
            ]
            cursor.executemany(
                "INSERT INTO posts (title, content, author_id) VALUES (%s, %s, %s)",
                posts,
            )

        conn.commit()
    finally:
        conn.close()

    print("[+] 数据库初始化完成")
    print(f"[+] 数据库: {Config.MYSQL_DATABASE} @ {Config.MYSQL_HOST}:{Config.MYSQL_PORT}")
    print("[+] 预置账号: admin/admin123, user1/123456")

if __name__ == "__main__":
    init_database()
