import pymysql
import os

def get_db_connection():
    # 从环境变量或.env文件中读取数据库连接信息
    # 为了简单起见，这里我们硬编码，但在生产环境中强烈建议使用环境变量
    return pymysql.connect(
        host=os.getenv("DB_HOST", "localhost"),
        port=int(os.getenv("DB_PORT", 3306)),
        user=os.getenv("DB_USER", "root"),
        password=os.getenv("DB_PASSWORD", "liwenjun040824"),  # 请替换为您的数据库密码
        charset='utf8mb4',
        cursorclass=pymysql.cursors.DictCursor
    )

def execute_sql_file(cursor, filepath):
    with open(filepath, 'r', encoding='utf-8') as f:
        sql_script = f.read()
    # 分割SQL语句
    sql_commands = [cmd.strip() for cmd in sql_script.split(';') if cmd.strip()]
    for command in sql_commands:
        try:
            cursor.execute(command)
            print(f"Successfully executed: {command[:50]}...")
        except pymysql.MySQLError as e:
            print(f"Error executing command: {command[:50]}...\n{e}")

def main():
    conn = None
    try:
        # 1. 连接到MySQL服务器
        conn = get_db_connection()
        cursor = conn.cursor()

        # 2. 创建数据库
        db_name = os.getenv("DB_DATABASE", "ticketservicesystem")
        try:
            cursor.execute(f"CREATE DATABASE IF NOT EXISTS {db_name} CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci")
            print(f"Database '{db_name}' created or already exists.")
            cursor.execute(f"USE {db_name}")
            print(f"Switched to database '{db_name}'.")
        except pymysql.MySQLError as e:
            print(f"Error creating or switching to database: {e}")
            return

        # 3. 获取SQL文件路径
        base_dir = os.path.dirname(os.path.abspath(__file__))
        create_tables_sql = os.path.join(base_dir, 'create_tables.sql')
        init_data_sql = os.path.join(base_dir, 'init_sample_data.sql')

        # 4. 执行创建表的SQL
        print("\n--- Creating tables ---")
        execute_sql_file(cursor, create_tables_sql)

        # 5. 执行插入示例数据的SQL
        print("\n--- Inserting sample data ---")
        execute_sql_file(cursor, init_data_sql)

        conn.commit()
        print("\nDatabase initialization completed successfully.")

    except pymysql.MySQLError as e:
        print(f"An error occurred: {e}")
    finally:
        if conn:
            conn.close()
            print("Database connection closed.")

if __name__ == "__main__":
    main()