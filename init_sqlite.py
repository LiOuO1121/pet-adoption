import sqlite3
import os

db_path = os.path.join(os.path.dirname(__file__), "pet_adoption.db")

if os.path.exists(db_path):
    os.remove(db_path)

conn = sqlite3.connect(db_path)
cursor = conn.cursor()

cursor.executescript("""
CREATE TABLE admin (
    admin_id INTEGER PRIMARY KEY AUTOINCREMENT,
    username TEXT NOT NULL UNIQUE,
    password TEXT NOT NULL,
    real_name TEXT
);

CREATE TABLE pet (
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

CREATE TABLE adopter (
    adopter_id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    phone TEXT NOT NULL UNIQUE,
    address TEXT,
    occupation TEXT,
    reason TEXT,
    create_time TEXT DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE application (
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

CREATE TABLE visit (
    visit_id INTEGER PRIMARY KEY AUTOINCREMENT,
    application_id INTEGER NOT NULL,
    visit_time TEXT NOT NULL,
    living_status TEXT,
    feedback TEXT,
    remark TEXT,
    FOREIGN KEY (application_id) REFERENCES application(application_id)
);
""")

cursor.executemany(
    "INSERT INTO admin (admin_id, username, password, real_name) VALUES (?, ?, ?, ?)",
    [(1, "admin", "123456", "系统管理员")]
)

cursor.executemany(
    """
    INSERT INTO pet
    (pet_id, pet_name, species, breed, gender, age, health_status, photo, status, create_time)
    VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
    """,
    [
        (1, "豆豆", "狗", "金毛", "公", 2, "已驱虫、已接种疫苗，身体健康", None, "已领养", "2026-12-29 12:53:14"),
        (2, "奶糖", "猫", "英短", "母", 1, "已绝育、已接种疫苗，身体健康", None, "待领养", "2026-12-29 12:53:14"),
        (3, "团子", "猫", "橘猫", "公", 3, "已绝育，身体健康", None, "审核中", "2026-12-29 12:53:14"),
        (4, "小白", "狗", "中华田园犬", "母", 1, "已驱虫，正在观察", None, "已领养", "2026-12-29 12:53:14"),
        (5, "可乐", "兔子", "垂耳兔", "母", 1, "身体健康", None, "待领养", "2026-12-29 12:53:14"),
        (6, "布丁", "猫", "布偶猫", "母", 1, "已驱虫、已接种疫苗，身体健康", None, "审核中", "2026-12-29 13:07:19"),
    ]
)

cursor.executemany(
    """
    INSERT INTO adopter
    (adopter_id, name, phone, address, occupation, reason, create_time)
    VALUES (?, ?, ?, ?, ?, ?, ?)
    """,
    [
        (1, "林晓", "13800000001", "河南省郑州市金水区", "学生", "喜欢小动物，有时间照顾宠物", "2026-12-29 12:53:14"),
        (2, "王梓涵", "13800000002", "河南省郑州市金水区", "职员", "家里有独立空间，希望领养一只猫", "2026-12-29 12:53:14"),
        (3, "张宇轩", "13800000003", "河南省郑州市二七区", "教师", "有养宠经验，希望领养一只狗", "2026-12-29 12:53:14"),
    ]
)

cursor.executemany(
    """
    INSERT INTO application
    (application_id, pet_id, adopter_id, apply_time, status, audit_opinion, audit_time)
    VALUES (?, ?, ?, ?, ?, ?, ?)
    """,
    [
        (1, 3, 1, "2026-12-29 12:53:14", "待审核", None, None),
        (2, 4, 2, "2026-12-29 12:53:14", "已通过", "领养条件符合，同意领养", "2026-12-28 10:00:00"),
        (3, 1, 3, "2026-12-29 12:53:14", "已拒绝", "暂不具备稳定的养宠条件", "2026-12-28 14:30:00"),
        (4, 1, 1, "2026-12-29 13:09:27", "已通过", "领养条件符合，同意领养。", "2026-12-29 13:10:13"),
    ]
)

cursor.executemany(
    """
    INSERT INTO visit
    (visit_id, application_id, visit_time, living_status, feedback, remark)
    VALUES (?, ?, ?, ?, ?, ?)
    """,
    [
        (1, 2, "2027-01-01 10:00:00", "宠物适应良好，饮食和睡眠正常", "领养人表示会继续按时接种疫苗并定期回访", "首次回访"),
        (2, 4, "2026-12-29 00:00:00", "宠物适应良好，饮食和睡眠正常", "领养人表示会按时喂食并定期回访", "首次回访"),
    ]
)

conn.commit()
conn.close()

print("SQLite 数据库创建成功：", db_path)
