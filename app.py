from flask import Flask
from routes.posts import posts_bp
from routes.auth import auth_bp
from routes.upload import upload_bp
from routes.admin import admin_bp

app = Flask(__name__)

# 设置密钥（用于加密 session）
app.secret_key = "pyvulnlab-secret-key-not-for-production"

from config import Config
app.config.from_object(Config)
from flask import send_from_directory

@app.route("/uploads/<filename>")
def uploaded_file(filename):
    return send_from_directory(app.config["UPLOAD_FOLDER"], filename)

# 注册蓝图
app.register_blueprint(posts_bp)
app.register_blueprint(auth_bp)
app.register_blueprint(upload_bp)
app.register_blueprint(admin_bp)

@app.errorhandler(404)
def page_not_found(e):
    return render_template("404.html"), 404

@app.errorhandler(500)
def internal_server_error(e):
    return render_template("500.html"), 500

if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000, debug=True)