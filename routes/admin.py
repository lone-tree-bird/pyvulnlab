import os
import sys
from flask import Blueprint, render_template, session, redirect, url_for
from db import query_all

admin_bp = Blueprint( "admin", __name__ )


@admin_bp.route( "/admin/users" )
def admin_users( ):
    # 仅管理员可访问
    if "user_id" not in session or session.get( "role" ) != "admin":
        return redirect( url_for( "auth.login" ) )

    users = query_all( "SELECT id, username, password, role, created_at FROM users ORDER BY id" )
    return render_template( "admin_users.html", users = users )


@admin_bp.route( "/admin/debug" )
def admin_debug( ):
    if "user_id" not in session or session.get( "role" ) != "admin":
        return redirect( url_for( "auth.login" ) )

    debug_info = {
        "Python 版本": sys.version,
        "当前工作目录": os.getcwd( ),
        "环境变量 (部分)": { k: v for k, v in os.environ.items( ) if "PATH" in k or "PYTHON" in k },
        "已安装的包": [ pkg for pkg in sys.modules.keys( ) if not pkg.startswith( "_" ) ]
    }
    return render_template( "admin_debug.html", debug_info = debug_info )