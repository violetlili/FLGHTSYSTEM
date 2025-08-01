import pymysql

try:
    conn = pymysql.connect(
        host="localhost",
        port=3306,
        user="root",
        password="liwenjun040824",  # 替换为你的密码
        database="ticket_service"
    )
    print("✅ 数据库连接成功！")
except Exception as e:
    print(f"❌ 数据库连接失败：{e}")