# -*- coding: utf-8 -*-
print("脚本开始执行...")
import os
import sys
from datetime import datetime

# 将项目根目录添加到Python路径
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from app.database.models import User
from app.core.security import get_password_hash
from app.database.connection import test_database_connection, get_database_info
print("模块导入完成。")

def create_admin_user():
    """创建一个管理员用户"""
    print("正在检查数据库连接...")
    if not test_database_connection():
        print("❌ 数据库连接失败，请检查 .env 文件中的配置。")
        return

    db_info = get_database_info()
    print(f"✅ 数据库连接成功: {db_info['database_name']}")

    # 管理员信息
    admin_username = "admin"
    admin_email = "liwj@example.com"
    admin_password = "123456"
    admin_id_card = "123456789012345678"

    try:
        # 检查管理员用户是否已存在
        print(f"正在查询用户: {admin_username}")
        existing_user = User.get_by_username(admin_username)
        if existing_user:
            print(f"🔵 管理员用户 '{admin_username}' 已存在，无需创建。")
            return
        print(f"用户 '{admin_username}' 不存在，准备创建新用户。")

        # 创建新管理员用户
        print("正在创建新用户实例...")
        admin_user = User(
            username=admin_username,
            email=admin_email,
            password=admin_password,  # 明文存储
            phone="12345678900",
            id_card=admin_id_card,
            real_name="李汶骏",
            gender="男",
            age=30,
            user_type="admin",
            vip_level=9,
            created_at=datetime.now()
        )
        print("新用户实例创建成功。")

        # 保存用户
        print("正在将新用户保存到数据库...")
        user_id = admin_user.save()
        print(f"✅ 管理员用户 '{admin_username}' 创建成功！")
        print(f"   - 用户ID: {user_id}")
        print(f"   - 登录密码: {admin_password}")

    except Exception as e:
        print(f"❌ 创建管理员用户失败: {e}")

if __name__ == "__main__":
    print("进入主函数...")
    create_admin_user()
    print("脚本执行完毕。")