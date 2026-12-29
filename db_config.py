import os
import sqlite3

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DB_PATH = os.path.join(BASE_DIR, "pet_adoption.db")


def get_connection():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn


def init_database():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.executescript("""
    CREATE TABLE IF NOT EXISTS admin (
        admin_id INTEGER PRIMARY KEY AUTOINCREMENT,
        username TEXT NOT NULL UNIQUE,
        password TEXT NOT NULL,
        real_name TEXT
    );

    CREATE TABLE IF NOT EXISTS adopter (
        adopter_id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT NOT NULL,
        phone TEXT NOT NULL UNIQUE,
        address TEXT,
        occupation TEXT,
        reason TEXT,
        create_time TEXT DEFAULT CURRENT_TIMESTAMP
    );

    CREATE TABLE IF NOT EXISTS pet (
        pet_id INTEGER PRIMARY KEY AUTOINCREMENT,
        pet_name TEXT NOT NULL,
        species TEXT NOT NULL,
        breed TEXT,
        gender TEXT,
        age INTEGER,
        health_status TEXT,
        photo TEXT,
        status TEXT DEFAULT '待领养',
        create_time TEXT DEFAULT CURRENT_TIMESTAMP
    );

    CREATE TABLE IF NOT EXISTS application (
        application_id INTEGER PRIMARY KEY AUTOINCREMENT,
        pet_id INTEGER NOT NULL,
        adopter_id INTEGER NOT NULL,
        apply_time TEXT DEFAULT CURRENT_TIMESTAMP,
        status TEXT DEFAULT '待审核',
        audit_opinion TEXT,
        audit_time TEXT,
        FOREIGN KEY (pet_id) REFERENCES pet(pet_id),
        FOREIGN KEY (adopter_id) REFERENCES adopter(adopter_id)
    );

    CREATE TABLE IF NOT EXISTS visit (
        visit_id INTEGER PRIMARY KEY AUTOINCREMENT,
        application_id INTEGER NOT NULL,
        visit_time TEXT NOT NULL,
        living_status TEXT,
        feedback TEXT,
        remark TEXT,
        FOREIGN KEY (application_id) REFERENCES application(application_id)
    );
    """)

    cursor.execute("SELECT COUNT(*) FROM admin")
    if cursor.fetchone()[0] == 0:
        cursor.execute(
            "INSERT INTO admin(username, password, real_name) VALUES (?, ?, ?)",
            ("admin", "123456", "系统管理员")
        )

    cursor.execute("SELECT COUNT(*) FROM adopter")
    if cursor.fetchone()[0] == 0:
        adopters = [
            ("林晓", "13800000001", "河南省郑州市金水区", "学生", "喜欢小动物，有时间照顾宠物"),
            ("王梓涵", "13800000002", "河南省郑州市金水区", "职员", "家里有独立空间，希望领养一只猫"),
            ("张宇轩", "13800000003", "河南省郑州市二七区", "教师", "有养宠经验，希望领养一只狗"),
        ]
        cursor.executemany(
            "INSERT INTO adopter(name, phone, address, occupation, reason) VALUES (?, ?, ?, ?, ?)",
            adopters
        )

    cursor.execute("SELECT COUNT(*) FROM pet")
    if cursor.fetchone()[0] == 0:
        pets = [
            ("豆豆", "狗", "金毛", "公", 2, "已驱虫、已接种疫苗，身体健康", None, "已领养"),
            ("奶糖", "猫", "英短", "母", 1, "已绝育、已接种疫苗，身体健康", None, "待领养"),
            ("团子", "猫", "橘猫", "公", 3, "已绝育，身体健康", None, "审核中"),
            ("小白", "狗", "中华田园犬", "母", 1, "已驱虫，正在观察", None, "已领养"),
            ("可乐", "兔子", "垂耳兔", "母", 1, "身体健康", None, "待领养"),
            ("布丁", "猫", "布偶猫", "母", 1, "已驱虫、已接种疫苗，身体健康", None, "审核中"),
        ]
        cursor.executemany(
            """
            INSERT INTO pet(pet_name, species, breed, gender, age, health_status, photo, status)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?)
            """,
            pets
        )

    cursor.execute("SELECT COUNT(*) FROM application")
    if cursor.fetchone()[0] == 0:
        applications = [
            (3, 1, "2026-12-29 12:53:14", "待审核", None, None),
            (4, 2, "2026-12-29 12:53:14", "已通过", "领养条件符合，同意领养", "2026-12-28 10:00:00"),
            (1, 3, "2026-12-29 12:53:14", "已拒绝", "暂不具备稳定的养宠条件", "2026-12-28 14:30:00"),
            (1, 1, "2026-12-29 13:09:27", "已通过", "领养条件符合，同意领养。", "2026-12-29 13:10:13"),
        ]
        cursor.executemany(
            """
            INSERT INTO application(pet_id, adopter_id, apply_time, status, audit_opinion, audit_time)
            VALUES (?, ?, ?, ?, ?, ?)
            """,
            applications
        )

    cursor.execute("SELECT COUNT(*) FROM visit")
    if cursor.fetchone()[0] == 0:
        visits = [
            (2, "2027-01-01 10:00:00", "宠物适应良好，饮食和睡眠正常", "领养人表示会继续按时接种疫苗并定期回访", "首次回访"),
            (4, "2026-12-29 00:00:00", "宠物适应良好，饮食和睡眠正常", "领养人表示会按时喂食并定期回访", "首次回访"),
        ]
        cursor.executemany(
            """
            INSERT INTO visit(application_id, visit_time, living_status, feedback, remark)
            VALUES (?, ?, ?, ?, ?)
            """,
            visits
        )

    conn.commit()
    conn.close()


init_database()
