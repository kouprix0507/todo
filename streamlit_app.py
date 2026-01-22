import streamlit as st
from st_supabase_connection import SupabaseConnection

# ページ設定
st.set_page_config(page_title="Simple Todo App", layout="centered")
st.title("✅ Supabase Todo List")

# 1. Supabase への接続
# st.secrets から自動的に url と key を取得します
conn = st.connection("supabase", type=SupabaseConnection)

# 2. タスク追加機能
with st.form("add_task_form", clear_on_submit=True):
    new_task = st.text_input("新しいタスクを入力")
    submit_button = st.form_submit_button("追加")

    if submit_button and new_task:
        conn.table("todos").insert({"task": new_task, "is_complete": False}).execute()
        st.rerun()

# 3. タスク一覧の取得と表示
st.subheader("現在のタスク")
response = conn.table("todos").select("*").order("id").execute()
todos = response.data

if not todos:
    st.info("タスクはありません。")
else:
    for todo in todos:
        col1, col2, col3 = st.columns([0.1, 0.7, 0.2])

        # 完了チェックボックス
        with col1:
            is_done = st.checkbox("done", value=todo["is_complete"], key=f"check_{todo['id']}", label_visibility="collapsed")
            if is_done != todo["is_complete"]:
                conn.table("todos").update({"is_complete": is_done}).eq("id", todo["id"]).execute()
                st.rerun()

        # タスク名（完了済みなら打ち消し線を表示したいところですが、シンプルに表示）
        with col2:
            st.write(todo["task"])

        # 削除ボタン
        with col3:
            if st.button("削除", key=f"del_{todo['id']}"):
                conn.table("todos").delete().eq("id", todo["id"]).execute()
                st.rerun()