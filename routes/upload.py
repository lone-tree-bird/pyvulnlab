import os
from flask import Blueprint, render_template, request, redirect, url_for, session, current_app
from werkzeug.utils import secure_filename

upload_bp = Blueprint("upload", __name__)


@upload_bp.route("/upload", methods=["GET", "POST"])
def upload():
    if "user_id" not in session:
        return redirect(url_for("auth.login"))

    # 获取已上传文件列表
    upload_folder = current_app.config["UPLOAD_FOLDER"]
    files = []
    if os.path.exists(upload_folder):
        for filename in os.listdir(upload_folder):
            filepath = os.path.join(upload_folder, filename)
            if os.path.isfile(filepath):
                files.append({
                    "name": filename,
                    "size": os.path.getsize(filepath),
                    "url": f"/uploads/{filename}"
                })

    if request.method == "POST":
        if "file" not in request.files:
            return render_template("upload.html", files=files, error="没有选择文件")

        file = request.files["file"]
        if file.filename == "":
            return render_template("upload.html", files=files, error="没有选择文件")

        # 检查文件类型
        allowed_types = current_app.config["ALLOWED_CONTENT_TYPES"]
        if file.mimetype not in allowed_types:
            return render_template("upload.html", files=files, error="只允许上传 JPEG、PNG、GIF 图片")

        # 安全保存
        filename = secure_filename(file.filename)
        # 如果文件名重复，加时间戳
        if os.path.exists(os.path.join(upload_folder, filename)):
            name, ext = os.path.splitext(filename)
            import time
            filename = f"{name}_{int(time.time())}{ext}"

        file.save(os.path.join(upload_folder, filename))
        return redirect(url_for("upload.upload"))

    return render_template("upload.html", files=files)