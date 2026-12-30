import sqlite3
import os

DB_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), "pet_adoption.db")


def get_connection():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn


def init_database():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS pet (
            pet_id INTEGER PRIMARY KEY AUTOINCREMENT,
            pet_name TEXT NOT NULL,
            species TEXT NOT NULL,
            breed TEXT,
            gender TEXT,
            age TEXT,
            health_status TEXT,
            adoption_status TEXT DEFAULT '待领养',
            description TEXT,
            create_time TEXT DEFAULT (datetime('now'))
        )
    """)

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS adopter (
            adopter_id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            phone TEXT NOT NULL,
            id_card TEXT,
            address TEXT,
            occupation TEXT,
            family_situation TEXT,
            create_time TEXT DEFAULT (datetime('now'))
        )
    """)

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS adoption_application (
            application_id INTEGER PRIMARY KEY AUTOINCREMENT,
            pet_id INTEGER NOT NULL,
            adopter_id INTEGER NOT NULL,
            apply_reason TEXT,
            application_status TEXT DEFAULT '待审核',
            apply_time TEXT DEFAULT (datetime('now')),
            review_time TEXT,
            review_remark TEXT,
            FOREIGN KEY (pet_id) REFERENCES pet(pet_id),
            FOREIGN KEY (adopter_id) REFERENCES adopter(adopter_id)
        )
    """)

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS visit_record (
            visit_id INTEGER PRIMARY KEY AUTOINCREMENT,
            application_id INTEGER NOT NULL,
            visit_date TEXT NOT NULL,
            visit_content TEXT,
            visit_result TEXT,
            visitor TEXT,
            create_time TEXT DEFAULT (datetime('now')),
            FOREIGN KEY (application_id) REFERENCES adoption_application(application_id)
        )
    """)

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS user (
            user_id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT UNIQUE NOT NULL,
            password TEXT NOT NULL,
            role TEXT DEFAULT '管理员',
            create_time TEXT DEFAULT (datetime('now'))
        )
    """)

    cursor.execute("SELECT COUNT(*) AS count FROM pet")
    if cursor.fetchone()["count"] == 0:
        pets = [
            ("豆豆", "狗", "金毛", "公", "2岁", "已接种疫苗，身体健康", "待领养", "性格温顺，喜欢散步和与人互动。"),
            ("咪咪", "猫", "英短", "母", "1岁", "已驱虫，身体健康", "待领养", "安静黏人，适合室内饲养。"),
            ("小白", "猫", "中华田园猫", "公", "8个月", "已接种疫苗", "待领养", "活泼好动，喜欢玩逗猫棒。"),
            ("可乐", "狗", "柯基", "母", "3岁", "已绝育，身体健康", "已领养", "聪明乖巧，适应家庭生活。"),
            ("团子", "猫", "布偶", "母", "2岁", "已接种疫苗", "待领养", "毛发柔软，性格温柔。"),
            ("大黄", "狗", "中华田园犬", "公", "4岁", "已驱虫", "已领养", "忠诚护主，适合有院子的家庭。"),
            ("布丁", "狗", "泰迪", "母", "1岁半", "已接种疫苗", "待领养", "体型较小，容易照顾。")
        ]
        cursor.executemany("""
            INSERT INTO pet(pet_name, species, breed, gender, age, health_status, adoption_status, description)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?)
        """, pets)

    cursor.execute("SELECT COUNT(*) AS count FROM adopter")
    if cursor.fetchone()["count"] == 0:
        adopters = [
            ("王晨", "13800000001", "410100199901010001", "郑州市金水区", "教师", "三口之家，有固定住所"),
            ("李悦", "13800000002", "410100199902020002", "郑州市二七区", "设计师", "独居，有稳定收入"),
            ("张然", "13800000003", "410100199903030003", "郑州市中原区", "程序员", "夫妻二人居住"),
            ("陈雨", "13800000004", "410100199904040004", "郑州市惠济区", "学生", "与家人同住")
        ]
        cursor.executemany("""
            INSERT INTO adopter(name, phone, id_card, address, occupation, family_situation)
            VALUES (?, ?, ?, ?, ?, ?)
        """, adopters)

    cursor.execute("SELECT COUNT(*) AS count FROM adoption_application")
    if cursor.fetchone()["count"] == 0:
        applications = [
            (1, 1, "家中空间充足，有时间每天遛狗，能够长期照顾。", "已通过", "2026-12-20 10:30:00", "符合领养条件。"),
            (2, 2, "独居但作息规律，能够给猫咪稳定的生活环境。", "待审核", None, None),
            (4, 3, "有养犬经验，家中有独立活动空间。", "已通过", "2026-12-21 15:20:00", "审核通过。"),
            (3, 4, "家人均同意饲养，愿意按时接种疫苗和体检。", "审核中", None, None),
            (5, 2, "喜欢猫咪，能够接受定期回访。", "待审核", None, None)
        ]
        cursor.executemany("""
            INSERT INTO adoption_application(pet_id, adopter_id, apply_reason, application_status, review_time, review_remark)
            VALUES (?, ?, ?, ?, ?, ?)
        """, applications)

    cursor.execute("SELECT COUNT(*) AS count FROM visit_record")
    if cursor.fetchone()["count"] == 0:
        visits = [
            (1, "2026-12-25", "宠物适应良好，饮食和排便正常。", "满意", "管理员"),
            (3, "2026-12-26", "领养人能够按时遛狗，宠物精神状态良好。", "满意", "管理员"),
            (3, "2026-12-29", "回访时宠物与家人相处融洽，继续保持科学喂养。", "良好", "管理员")
        ]
        cursor.executemany("""
            INSERT INTO visit_record(application_id, visit_date, visit_content, visit_result, visitor)
            VALUES (?, ?, ?, ?, ?)
        """, visits)

    cursor.execute("SELECT COUNT(*) AS count FROM user")
    if cursor.fetchone()["count"] == 0:
        cursor.execute("""
            INSERT INTO user(username, password, role)
            VALUES ('admin', '123456', '管理员')
        """)

    conn.commit()
    conn.close()
