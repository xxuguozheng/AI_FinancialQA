import os
import streamlit as st
from datetime import datetime
from utils.path_tool import get_abs_path
from rag.vector_store import VectorStoreService


vector_store = VectorStoreService()


def get_file_info(filepath):
    stat = os.stat(filepath)
    return {
        "name": os.path.basename(filepath),
        "size": stat.st_size,
        "modified": datetime.fromtimestamp(stat.st_mtime).strftime("%Y-%m-%d %H:%M:%S"),
        "path": filepath
    }


def format_size(size):
    if size < 1024:
        return f"{size} B"
    elif size < 1024 * 1024:
        return f"{size / 1024:.2f} KB"
    else:
        return f"{size / (1024 * 1024):.2f} MB"


def render():
    st.title("📁 财报管理中心")
    st.divider()

    data_path = get_abs_path("data")
    external_path = get_abs_path("data/external")

    tab1, tab2 = st.tabs(["📤 上传文件", "📋 已上传文件"])

    with tab1:
        st.markdown("### 上传新财报文件")
        st.info("💡 支持上传 .txt 和 .pdf 格式的财报文件，上传后将存入向量库用于RAG检索")

        uploaded_file = st.file_uploader(
            "选择要上传的文件",
            type=["txt", "pdf"],
            help="支持 .txt 和 .pdf 格式"
        )

        if uploaded_file:
            col1, col2 = st.columns([1, 2])
            with col1:
                st.markdown("#### 文件信息")
                st.markdown(f"**文件名**: {uploaded_file.name}")
                st.markdown(f"**文件大小**: {format_size(uploaded_file.size)}")
                st.markdown(f"**文件类型**: {uploaded_file.type}")

            with col2:
                file_content = uploaded_file.getvalue()
                if uploaded_file.type == "text/plain":
                    try:
                        content_preview = file_content.decode("utf-8")[:500]
                        st.markdown("#### 内容预览")
                        st.text_area("", content_preview + ("..." if len(content_preview) >= 500 else ""), height=150, disabled=True, label_visibility="collapsed")
                    except:
                        st.warning("无法预览文件内容")

            target_dir = st.selectbox(
                "选择上传目录",
                options=["data", "data/external"],
                format_func=lambda x: "财报向量库目录 (data)" if x == "data" else "外部金融数据目录 (data/external)"
            )

            if st.button("🚀 开始上传", type="primary"):
                target_path = get_abs_path(target_dir)
                save_path = os.path.join(target_path, uploaded_file.name)

                if os.path.exists(save_path):
                    st.error(f"❌ 文件 {uploaded_file.name} 已存在，请先删除或重命名")
                else:
                    try:
                        with open(save_path, "wb") as f:
                            f.write(file_content)
                        
                        # 立即更新向量库
                        if target_dir == "data":
                            with st.spinner("正在更新向量库..."):
                                vector_store.load_document()
                            st.success(f"✅ 文件 {uploaded_file.name} 上传成功并已加入向量库！")
                            st.info("🎉 您现在可以在智能对话中使用此文件进行RAG检索")
                        else:
                            st.success(f"✅ 文件 {uploaded_file.name} 上传成功！")
                            st.info("📊 文件已保存到外部金融数据目录")
                        
                        # 移除st.rerun()，让用户看到成功提示
                        # st.rerun()
                    except Exception as e:
                        st.error(f"❌ 上传失败: {str(e)}")

    with tab2:
        col1, col2 = st.columns(2)

        with col1:
            st.markdown("### 📚 财报向量库文件")
            st.markdown("这些财报文件将用于RAG检索")

            if os.path.exists(data_path):
                files = [f for f in os.listdir(data_path) if os.path.isfile(os.path.join(data_path, f)) and f.endswith((".txt", ".pdf"))]
                if files:
                    for f in files:
                        filepath = os.path.join(data_path, f)
                        info = get_file_info(filepath)

                        file_info = f"{format_size(info['size'])} | 修改: {info['modified']}"

                        with st.expander(f"📄 {info['name']} ({file_info})"):
                            try:
                                with open(filepath, "r", encoding="utf-8") as file:
                                    content = file.read()
                                st.text_area("文件内容", content, height=200, disabled=True, label_visibility="collapsed", key=f"content_{f}")
                            except Exception as e:
                                st.error(f"无法读取文件: {str(e)}")

                            if st.button(f"🗑️ 删除文件", key=f"del_{f}"):
                                try:
                                    os.remove(filepath)
                                    st.success(f"已删除 {f}")
                                    st.rerun()
                                except Exception as e:
                                    st.error(f"删除失败: {str(e)}")
                else:
                    st.info("暂无文件")
            else:
                st.error("数据目录不存在")

        with col2:
            st.markdown("### 📊 外部金融数据文件")
            st.markdown("这些文件用于外部金融业务数据查询")

            if os.path.exists(external_path):
                files = [f for f in os.listdir(external_path) if os.path.isfile(os.path.join(external_path, f))]
                if files:
                    for f in files:
                        filepath = os.path.join(external_path, f)
                        info = get_file_info(filepath)

                        file_info = f"{format_size(info['size'])} | 修改: {info['modified']}"

                        with st.expander(f"📄 {info['name']} ({file_info})"):
                            try:
                                with open(filepath, "r", encoding="utf-8") as file:
                                    content = file.read()
                                st.text_area("文件内容", content, height=200, disabled=True, label_visibility="collapsed", key=f"content_ext_{f}")
                            except Exception as e:
                                st.error(f"无法读取文件: {str(e)}")

                            if st.button(f"🗑️ 删除文件", key=f"del_ext_{f}"):
                                try:
                                    os.remove(filepath)
                                    st.success(f"已删除 {f}")
                                    st.rerun()
                                except Exception as e:
                                    st.error(f"删除失败: {str(e)}")
                else:
                    st.info("暂无文件")
            else:
                st.error("外部数据目录不存在")

    st.divider()
    st.markdown("""
    ### 💡 温馨提示
    - **财报向量库文件**：上传到 `data` 目录的财报文件会被处理后存入向量库，用于RAG检索
    - **外部金融数据文件**：上传到 `data/external` 目录的文件会被作为外部金融业务数据查询
    - 删除文件后，如需重新使用需要重新上传
    """)