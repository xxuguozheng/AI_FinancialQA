import streamlit as st
from dotenv import load_dotenv
import os
load_dotenv()
st.set_page_config(
    page_title="国有金融机构专属 运营分析 + 财报智能决策支持系统",
    page_icon="🏦",
    layout="wide",
    initial_sidebar_state="expanded"
)

# 隐藏默认的页面选择器
st.markdown("""
<style>
[data-testid="stSidebarNavItems"] {
    display: none !important;
}
</style>
""", unsafe_allow_html=True)

PAGES = {
    "📊 项目概览": "pages.overview",
    "💬 智能对话": "pages.chat",
    "📁 财报管理": "pages.file_manager",
    "📋 分析日志": "pages.log_viewer",
}


def main():
    st.sidebar.title("🏦 金融机构智能分析系统")
    st.sidebar.divider()

    st.sidebar.markdown("### 功能导航")

    selection = st.sidebar.radio(
        "请选择功能模块",
        options=list(PAGES.keys()),
        index=0,
        label_visibility="collapsed"
    )

    st.sidebar.divider()
    st.sidebar.markdown("""
    <style>
    .sidebar-info {
        font-size: 0.8em;
        color: gray;
        text-align: center;
        padding: 10px;
    }
    </style>
    <div class="sidebar-info">
    基于 RAG + LangChain Agent<br/>
    提供智能财报分析与决策支持
    </div>
    """, unsafe_allow_html=True)

    page_module = PAGES[selection]
    page = __import__(page_module, fromlist=["render"])
    page.render()


if __name__ == "__main__":
    main()