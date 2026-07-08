import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

class Config:
    SECRET_KEY = "pyvulnlab-secret-key-not-for-production"

    # MySQL 连接（使用小皮面板自带的 MySQL，密码以面板「数据库」页显示为准）
    MYSQL_HOST = "127.0.0.1"
    MYSQL_PORT = 3306
    MYSQL_USER = "root"
    MYSQL_PASSWORD = "123456"          # 小皮面板常见默认密码，请按实际修改
    MYSQL_DATABASE = "pyvulnlab"     # 运行 init_db.py 会自动创建，无需在面板手建

    UPLOAD_FOLDER = os.path.join(BASE_DIR, "uploads")
    MAX_CONTENT_LENGTH = 10 * 1024 * 1024  # 2MB
    ALLOWED_CONTENT_TYPES = {"image/jpeg", "image/png", "image/gif"}
