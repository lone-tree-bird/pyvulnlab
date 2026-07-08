from flask import Blueprint, render_template, request, redirect, url_for, session
from db import query_one, execute   # 导入 execute

auth_bp = Blueprint("auth", __name__)


@auth_bp.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        username = request.form.get("username", "").strip()
        password = request.form.get("password", "").strip()

        user = query_one(
            "SELECT id, username, password, role FROM users WHERE username = %s AND password = %s",
            (username, password)
        )

        if user:
            session["user_id"] = user["id"]
            session["username"] = user["username"]
            session["role"] = user["role"]
            return redirect(url_for("posts.index"))
        else:
            return render_template("login.html", error="用户名或密码错误")

    return render_template("login.html")


@auth_bp.route("/logout")
def logout():
    session.clear()
    return redirect(url_for("posts.index"))


@auth_bp.route("/profile")
def profile():
    if "user_id" not in session:
        return redirect(url_for("auth.login"))

    user = query_one(
        "SELECT id, username, role, created_at FROM users WHERE id = %s",
        (session["user_id"],)
    )

    return render_template("profile.html", user=user)


@auth_bp.route("/register", methods=["GET", "POST"])
def register():
    if request.method == "POST":
        username = request.form.get("username", "").strip()
        password = request.form.get("password", "").strip()
        confirm = request.form.get("confirm_password", "").strip()

        if not username or not password:
            return render_template("register.html", error="用户名和密码不能为空")
        if password != confirm:
            return render_template("register.html", error="两次密码输入不一致")

        existing = query_one("SELECT id FROM users WHERE username = %s", (username,))
        if existing:
            return render_template("register.html", error="用户名已被占用")

        execute(
            "INSERT INTO users (username, password, role) VALUES (%s, %s, %s)",
            (username, password, "user")
        )
        return redirect(url_for("auth.login"))

    return render_template("register.html")