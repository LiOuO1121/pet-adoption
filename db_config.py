import os
import sqlite3

DB_PATH = os.path.join(os.path.dirname(__file__), "pet_adoption.db")


def get_connection():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn


def init_database():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS pet (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            category TEXT NOT NULL,
            breed TEXT,
            gender TEXT,
            age INTEGER,
            health TEXT,
            status TEXT DEFAULT '待领养'
        )
    """)

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS adopter (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            phone TEXT,
            address TEXT,
            occupation TEXT,
            family_condition TEXT,
            application_time TEXT
        )
    """)

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS adoption_application (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            pet_id INTEGER NOT NULL,
            adopter_id INTEGER NOT NULL,
            apply_time TEXT,
            status TEXT DEFAULT '待审核',
            opinion TEXT,
            audit_time TEXT,
            FOREIGN KEY (pet_id) REFERENCES pet(id),
            FOREIGN KEY (adopter_id) REFERENCES adopter(id)
        )
    """)

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS follow_up (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            application_id INTEGER NOT NULL,
            follow_date TEXT,
            situation TEXT,
            feedback TEXT,
            remark TEXT,
            FOREIGN KEY (application_id) REFERENCES adoption_application(id)
        )
    """)

    cursor.execute("SELECT COUNT(*) FROM pet")
    if cursor.fetchone()[0] == 0:
        pets = [
            ("豆豆", "狗", "金毛", "公", 2, "已驱虫、已接种疫苗，身体健康", "已领养"),
            ("奶糖", "猫", "英短", "母", 1, "已绝育、已接种疫苗，身体健康", "已领养"),
            ("团子", "猫", "橘猫", "公", 3, "已绝育，身体健康", "审核中"),
            ("小白", "狗", "中华田园犬", "母", 1, "已驱虫，正在观察", "已领养"),
            ("可乐", "兔子", "垂耳兔", "母", 1, "身体健康", "待领养"),
            ("布丁", "猫", "布偶猫", "母", 1, "已驱虫、已接种疫苗，身体健康", "审核中"),
            ("年糕", "狗", "柯基", "公", 1, "已驱虫、已接种疫苗，身体健康", "待领养"),
        ]
        cursor.executemany(
            "INSERT INTO pet(name, category, breed, gender, age, health, status) VALUES (?, ?, ?, ?, ?, ?, ?)",
            pets
        )

    cursor.execute("SELECT COUNT(*) FROM adopter")
    if cursor.fetchone()[0] == 0:
        adopters = [
            ("林晓", "13800000001", "郑州市金水区", "学生", "有稳定居住环境", "2026-12-29 12:53:14"),
            ("王梓涵", "13800000002", "郑州市二七区", "职员", "有独立住房", "2026-12-29 12:53:14"),
            ("张宇轩", "13800000003", "郑州市中原区", "职员", "租房，居住空间较小", "2026-12-29 12:53:14"),
            ("周宁", "13800000004", "郑州市惠济区", "学生", "有家人共同照顾", "2026-12-29 13:20:00"),
        ]
        cursor.executemany(
            "INSERT INTO adopter(name, phone, address, occupation, family_condition, application_time) VALUES (?, ?, ?, ?, ?, ?)",
            adopters
        )

    cursor.execute("SELECT COUNT(*) FROM adoption_application")
    if cursor.fetchone()[0] == 0:
        applications = [
            (3, 1, "2026-12-29 12:53:14", "待审核", None, None),
            (4, 2, "2026-12-29 12:53:14", "已通过", "领养条件符合，同意领养", "2026-12-28 10:00:00"),
            (1, 3, "2026-12-29 12:53:14", "已拒绝", "暂不具备稳定的养宠条件", "2026-12-28 14:30:00"),
            (1, 1, "2026-12-29 13:09:27", "已通过", "领养条件符合，同意领养。", "2026-12-29 13:10:13"),
            (2, 1, "2026-12-29 06:33:53", "已通过", "领养条件符合，同意领养。", "2026-12-29 06:34:39"),
        ]
        cursor.executemany(
            "INSERT INTO adoption_application(pet_id, adopter_id, apply_time, status, opinion, audit_time) VALUES (?, ?, ?, ?, ?, ?)",
            applications
        )

    cursor.execute("SELECT COUNT(*) FROM follow_up")
    if cursor.fetchone()[0] == 0:
        follow_ups = [
            (2, "2026-12-29", "宠物适应良好，饮食正常。", "领养人反馈照顾细心。", "继续保持定期回访。"),
            (4, "2026-12-29", "豆豆精神状态良好。", "已按时完成疫苗接种。", "下次回访时间为一个月后。"),
            (5, "2026-12-29", "奶糖适应新环境，食欲正常。", "领养人表示会按时绝育和接种疫苗。", "后续继续关注宠物健康情况。"),
        ]
        cursor.executemany(
            "INSERT INTO follow_up(application_id, follow_date, situation, feedback, remark) VALUES (?, ?, ?, ?, ?)",
            follow_ups
        )

    conn.commit()
    conn.close()
