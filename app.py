import streamlit as st
import pandas as pd
from db_config import get_connection, init_database

init_database()

st.set_page_config(page_title="宠物领养管理系统", page_icon="🐶", layout="wide")


def query(sql, params=None):
    conn = get_connection()
    try:
        df = pd.read_sql(sql, conn, params=params)
        return df
    finally:
        conn.close()


def execute(sql, params=None):
    conn = get_connection()
    try:
        cursor = conn.cursor()
        cursor.execute(sql, params)
        conn.commit()
        return cursor.rowcount
    finally:
        conn.close()


st.title("🐾 宠物领养管理系统")

menu = st.sidebar.radio(
    "功能菜单",
    ["首页概览", "宠物信息管理", "领养人管理", "领养申请审核", "回访记录管理"]
)

if menu == "首页概览":
    st.subheader("系统数据概览")

    pet_count = query("SELECT COUNT(*) AS 数量 FROM pet")
    adopter_count = query("SELECT COUNT(*) AS 数量 FROM adopter")
    application_count = query("SELECT COUNT(*) AS 数量 FROM adoption_application")
    visit_count = query("SELECT COUNT(*) AS 数量 FROM follow_up")

    col1, col2, col3, col4 = st.columns(4)
    col1.metric("宠物总数", int(pet_count.loc[0, "数量"]))
    col2.metric("领养人总数", int(adopter_count.loc[0, "数量"]))
    col3.metric("申请总数", int(application_count.loc[0, "数量"]))
    col4.metric("回访记录", int(visit_count.loc[0, "数量"]))

    st.divider()
    st.subheader("宠物状态分布")
    status_df = query("SELECT status AS 状态, COUNT(*) AS 数量 FROM pet GROUP BY status")
    st.bar_chart(status_df.set_index("状态"), horizontal=True)

elif menu == "宠物信息管理":
    st.subheader("宠物信息管理")

    pets = query("""
        SELECT id AS 编号, name AS 宠物名称, category AS 种类,
        breed AS 品种, gender AS 性别, age AS 年龄,
        health AS 健康状况, status AS 状态
        FROM pet
        ORDER BY id
    """)
    st.dataframe(pets, use_container_width=True, hide_index=True)

    with st.expander("新增宠物"):
        with st.form("add_pet_form"):
            pet_name = st.text_input("宠物名称")
            species = st.selectbox("种类", ["狗", "猫", "兔子", "其他"])
            breed = st.text_input("品种")
            gender = st.selectbox("性别", ["公", "母"])
            age = st.number_input("年龄", min_value=0, max_value=30, value=1)
            health_status = st.text_area("健康状况")
            status = st.selectbox("状态", ["待领养", "审核中", "已领养"])

            if st.form_submit_button("添加"):
                if not pet_name:
                    st.warning("请填写宠物名称")
                else:
                    execute("""
                        INSERT INTO pet(name, category, breed, gender, age, health, status)
                        VALUES (?, ?, ?, ?, ?, ?, ?)
                    """, (pet_name, species, breed, gender, age, health_status, status))
                    st.success("宠物信息添加成功")
                    st.rerun()

    with st.expander("修改宠物状态"):
        pet_id = st.number_input("宠物编号", min_value=1, step=1)
        new_status = st.selectbox(
            "新状态",
            ["待领养", "审核中", "已领养"],
            key="pet_status_select"
        )

        if st.button("更新状态"):
            execute("UPDATE pet SET status=? WHERE id=?", (new_status, pet_id))
            st.success("状态更新成功")
            st.rerun()

    with st.expander("删除宠物"):
        delete_id = st.number_input("要删除的宠物编号", min_value=1, step=1, key="delete_pet")
        if st.button("确认删除"):
            execute("DELETE FROM pet WHERE id=?", (delete_id,))
            st.success("删除成功")
            st.rerun()

elif menu == "领养人管理":
    st.subheader("领养人信息管理")

    adopters = query("""
        SELECT id AS 编号, name AS 姓名, phone AS 电话,
        address AS 地址, occupation AS 职业, family_condition AS 领养条件
        FROM adopter
        ORDER BY id
    """)
    st.dataframe(adopters, use_container_width=True, hide_index=True)

    with st.expander("新增领养人"):
        with st.form("add_adopter_form"):
            name = st.text_input("姓名")
            phone = st.text_input("电话")
            address = st.text_input("地址")
            occupation = st.text_input("职业")
            family_condition = st.text_area("领养条件")

            if st.form_submit_button("添加"):
                if not name or not phone:
                    st.warning("姓名和电话不能为空")
                else:
                    execute("""
                        INSERT INTO adopter(name, phone, address, occupation, family_condition, application_time)
                        VALUES (?, ?, ?, ?, ?, datetime('now'))
                    """, (name, phone, address, occupation, family_condition))
                    st.success("领养人添加成功")
                    st.rerun()

    with st.expander("删除领养人"):
        delete_adopter_id = st.number_input("领养人编号", min_value=1, step=1)
        if st.button("确认删除"):
            execute("DELETE FROM adopter WHERE id=?", (delete_adopter_id,))
            st.success("删除成功")
            st.rerun()

elif menu == "领养申请审核":
    st.subheader("领养申请审核")

    applications = query("""
        SELECT a.id AS 申请编号,
        p.name AS 宠物名称,
        ad.name AS 领养人,
        a.apply_time AS 申请时间,
        a.status AS 审核状态,
        a.opinion AS 审核意见,
        a.audit_time AS 审核时间
        FROM adoption_application a
        JOIN pet p ON a.pet_id = p.id
        JOIN adopter ad ON a.adopter_id = ad.id
        ORDER BY a.id
    """)
    st.dataframe(applications, use_container_width=True, hide_index=True)

    with st.expander("新增领养申请"):
        pets = query("SELECT id, name FROM pet WHERE status='待领养'")
        adopters = query("SELECT id, name FROM adopter")

        if pets.empty or adopters.empty:
            st.warning("暂无可选宠物或领养人，请先添加数据。")
        else:
            with st.form("add_application_form"):
                pet_option = st.selectbox(
                    "选择宠物",
                    pets["id"].tolist(),
                    format_func=lambda x: pets.loc[pets["id"] == x, "name"].iloc[0]
                )
                adopter_option = st.selectbox(
                    "选择领养人",
                    adopters["id"].tolist(),
                    format_func=lambda x: adopters.loc[adopters["id"] == x, "name"].iloc[0]
                )

                if st.form_submit_button("提交申请"):
                    execute("""
                        INSERT INTO adoption_application(pet_id, adopter_id, apply_time, status)
                        VALUES (?, ?, datetime('now'), '待审核')
                    """, (pet_option, adopter_option))
                    execute("UPDATE pet SET status='审核中' WHERE id=?", (pet_option,))
                    st.success("申请提交成功")
                    st.rerun()

    with st.expander("审核申请"):
        application_id = st.number_input("申请编号", min_value=1, step=1)
        audit_result = st.radio("审核结果", ["已通过", "已拒绝"])
        audit_opinion = st.text_area("审核意见")

        if st.button("提交审核"):
            execute("""
                UPDATE adoption_application
                SET status=?, opinion=?, audit_time=datetime('now')
                WHERE id=?
            """, (audit_result, audit_opinion, application_id))

            if audit_result == "已通过":
                execute("""
                    UPDATE pet
                    SET status='已领养'
                    WHERE id=(
                        SELECT pet_id FROM adoption_application WHERE id=?
                    )
                """, (application_id,))
            else:
                execute("""
                    UPDATE pet
                    SET status='待领养'
                    WHERE id=(
                        SELECT pet_id FROM adoption_application WHERE id=?
                    )
                """, (application_id,))

            st.success("审核完成")
            st.rerun()

elif menu == "回访记录管理":
    st.subheader("回访记录管理")

    visits = query("""
        SELECT f.id AS 回访编号,
        f.application_id AS 申请编号,
        p.name AS 宠物名称,
        ad.name AS 领养人,
        f.follow_date AS 回访日期,
        f.situation AS 生活情况,
        f.feedback AS 领养人反馈,
        f.remark AS 备注
        FROM follow_up f
        JOIN adoption_application a ON f.application_id = a.id
        JOIN pet p ON a.pet_id = p.id
        JOIN adopter ad ON a.adopter_id = ad.id
        ORDER BY f.id
    """)
    st.dataframe(visits, use_container_width=True, hide_index=True)

    with st.expander("新增回访记录"):
        approved = query("""
            SELECT id
            FROM adoption_application
            WHERE status='已通过'
        """)

        if approved.empty:
            st.warning("暂无已通过的申请，不能添加回访记录。")
        else:
            with st.form("add_visit_form"):
                application_id = st.selectbox(
                    "选择已通过的申请编号",
                    approved["id"].tolist()
                )
                follow_date = st.date_input("回访日期")
                situation = st.text_area("宠物生活情况")
                feedback = st.text_area("领养人反馈")
                remark = st.text_input("备注")

                if st.form_submit_button("添加回访"):
                    execute("""
                        INSERT INTO follow_up(application_id, follow_date, situation, feedback, remark)
                        VALUES (?, ?, ?, ?, ?)
                    """, (application_id, str(follow_date), situation, feedback, remark))
                    st.success("回访记录添加成功")
                    st.rerun()
