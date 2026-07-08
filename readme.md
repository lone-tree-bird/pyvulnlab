# PyVulnLab

一个基于 **Flask + MySQL** 的轻量级 Web 渗透测试靶场，专为网络安全教学和漏洞验证设计。


## 📖 项目简介

PyVulnLab 是一个包含完整用户系统、文章发布、评论、搜索、文件上传和管理后台的简易博客系统。代码**从零手写**，结构清晰，适合作为：

- Python Web 开发入门项目
- Web 安全漏洞分析与验证平台
- 渗透测试工具（Burp Suite）实操练习环境


## 🎯 功能模块

| 模块 | 功能 |
|------|------|
| 用户系统 | 注册、登录、个人中心 |
| 文章系统 | 发布、详情、评论 |
| 搜索功能 | 关键词模糊搜索 |
| 文件上传 | 图片上传与展示 |
| 管理后台 | 用户列表、调试信息 |


## 🛠️ 技术栈

| 技术 | 说明 |
|------|------|
| Python 3.8+ | 后端语言 |
| Flask 3.x | Web 框架 |
| PyMySQL 1.1.x | MySQL 驱动 |
| MySQL 5.7+ | 数据库（小皮面板提供） |
| Jinja2 | 模板引擎 |


## 📂 项目结构
pyvulnlab/
├── app.py                 # 程序入口
├── config.py              # 配置文件
├── db.py                  # 数据库操作
├── init_db.py             # 初始化脚本
├── requirements.txt       # 依赖列表
├── routes/
│   ├── __init__.py        # 包标识
│   ├── auth.py            # 登录/注册
│   ├── posts.py           # 文章/评论/搜索
│   ├── upload.py          # 文件上传
│   └── admin.py           # 管理后台
├── templates/
│   ├── base.html          # 父模板
│   ├── index.html         # 首页
│   ├── login.html         # 登录
│   ├── register.html      # 注册
│   ├── profile.html       # 个人中心
│   ├── post_detail.html   # 文章详情
│   ├── new_post.html      # 发布文章
│   ├── search.html        # 搜索
│   ├── upload.html        # 上传
│   ├── admin_users.html   # 用户管理
│   ├── admin_debug.html   # 调试信息
│   ├── 404.html           # 404
│   └── 500.html           # 500
├── uploads/               # 上传目录
└── .venv/                 # 虚拟环境（不提交）



## 🚀 快速启动

### 1. 环境准备

- 安装 **小皮面板**（phpstudy）并启动 MySQL
- 安装 Python 3.8+（安装时勾选“Add Python to PATH”）
- 安装 PyCharm（社区版即可）

### 2. 创建虚拟环境并安装依赖

```bash
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt -i https://pypi.tuna.tsinghua.edu.cn/simple
```
### 3. 修改数据库配置
```
打开 config.py，将 MYSQL_PASSWORD 改为小皮面板中显示的 MySQL root 密码：
MYSQL_PASSWORD = "你的密码"
```
### 4. 初始化数据库
```
python init_db.py
```
看到以下输出即成功：
```
[+] 数据库初始化完成
[+] 数据库：pyvulnlab @ 127.0.0.1:3306
[+] 预置账号：admin/admin123, user1/123456
```
### 5. 启动项目
```
python app.py
```
浏览器访问：http://127.0.0.1:5000
