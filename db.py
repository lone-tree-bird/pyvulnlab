import pymysql
from pymysql.cursors import DictCursor

# 直接写死连接参数（先保持简单）
MYSQL = {
    "host": "127.0.0.1",
    "port": 3306,
    "user": "root",
    "password": "123456",      # 改成你的密码
    "database": "pyvulnlab",
    "charset": "utf8mb4",
    "cursorclass": DictCursor,
}

def query_one(sql, params=()):
    """执行查询，返回一条字典；没有则 None"""
    conn = pymysql.connect(**MYSQL)
    try:
        with conn.cursor() as cursor:
            cursor.execute(sql, params)
            return cursor.fetchone()
    finally:
        conn.close()

def query_all(sql, params=()):
    """执行查询，返回所有记录（列表，每项是一个字典）"""
    conn = pymysql.connect(**MYSQL)
    try:
        with conn.cursor() as cursor:
            cursor.execute(sql, params)
            return cursor.fetchall()
    finally:
        conn.close()

def execute(sql, params=()):
    """执行 INSERT/UPDATE/DELETE，返回影响行数"""
    conn = pymysql.connect(**MYSQL)
    try:
        with conn.cursor() as cursor:
            affected = cursor.execute(sql, params)
            conn.commit()
            return affected
    finally:
        conn.close()