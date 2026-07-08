from flask import Blueprint, render_template, session, request, redirect, url_for
from db import query_all, query_one, execute
from flask import session, request, redirect, url_for   # 确保顶部已导入
posts_bp = Blueprint("posts", __name__)

@posts_bp.route("/")
def index():
    # 从数据库读取所有文章，按 id 倒序（最新的在前面）
    posts = query_all("SELECT id, title, content FROM posts ORDER BY id DESC")
    return render_template("index.html", posts=posts)

# 新增：文章详情页（包含评论列表 + 评论提交）
@posts_bp.route("/post/<int:post_id>", methods=["GET", "POST"])
def detail(post_id):
    # 1. 查询文章
    post = query_one("SELECT id, title, content, author_id FROM posts WHERE id = %s", (post_id,))
    if not post:
        return "文章不存在", 404

    # 2. 查询作者用户名
    author = query_one("SELECT username FROM users WHERE id = %s", (post["author_id"],))
    post["author"] = author["username"] if author else "未知"

    # 3. 处理评论提交（POST）
    from flask import session, request, redirect, url_for
    if request.method == "POST":
        content = request.form.get("content", "").strip()
        user_id = session.get("user_id")
        if not user_id:
            return "请先登录", 403
        if content:
            from db import execute
            execute(
                "INSERT INTO comments (content, post_id, author_id) VALUES (%s, %s, %s)",
                (content, post_id, user_id)
            )
            # 提交后重定向，避免刷新页面重复提交
            return redirect(url_for("posts.detail", post_id=post_id))

    # 4. 查询评论列表（关联用户名）
    comments = query_all("""
        SELECT c.id, c.content, c.created_at, u.username
        FROM comments c
        JOIN users u ON c.author_id = u.id
        WHERE c.post_id = %s
        ORDER BY c.created_at DESC
    """, (post_id,))

    return render_template("post_detail.html", post=post, comments=comments)


@posts_bp.route( "/post/new", methods = [ "GET", "POST" ] )
def new_post( ):
    # 检查是否已登录
    if "user_id" not in session:
        return redirect( url_for( "auth.login" ) )

    if request.method == "POST":
        title = request.form.get( "title", "" ).strip( )
        content = request.form.get( "content", "" ).strip( )

        if not title or not content:
            return render_template( "new_post.html", error = "标题和内容不能为空" )

        execute(
            "INSERT INTO posts (title, content, author_id) VALUES (%s, %s, %s)",
            (title, content, session[ "user_id" ])
        )
        return redirect( url_for( "posts.index" ) )

    return render_template( "new_post.html" )

@posts_bp.route("/search")
def search():
    keyword = request.args.get("q", "").strip()
    posts = []
    if keyword:
        # 模糊搜索标题和内容
        posts = query_all(
            "SELECT id, title, content FROM posts WHERE title LIKE %s OR content LIKE %s ORDER BY id DESC",
            (f"%{keyword}%", f"%{keyword}%")
        )
    return render_template("search.html", keyword=keyword, posts=posts)

