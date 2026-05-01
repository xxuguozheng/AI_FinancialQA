import os
import streamlit as st
from datetime import datetime
from utils.path_tool import get_abs_path


LOG_COLORS = {
    "ERROR": "#ff4444",
    "WARNING": "#ffaa00",
    "INFO": "#4488ff",
    "DEBUG": "#888888",
}


def get_log_level_color(line):
    for level, color in LOG_COLORS.items():
        if f" - {level} - " in line:
            return color
    return "#000000"


def render():
    st.title("📋 分析日志查看器")
    st.divider()

    logs_path = get_abs_path("logs")

    if not os.path.exists(logs_path):
        st.error(f"❌ 日志目录不存在: {logs_path}")
        return

    log_files = [f for f in os.listdir(logs_path) if f.endswith(".log")]
    log_files.sort(reverse=True)

    if not log_files:
        st.info("📭 暂无日志文件")
        return

    st.markdown(f"### 📁 日志文件列表 (共 {len(log_files)} 个)")

    for log_file in log_files:
        log_path = os.path.join(logs_path, log_file)

        file_stat = os.stat(log_path)
        file_size = file_stat.st_size
        file_modified = datetime.fromtimestamp(file_stat.st_mtime).strftime("%Y-%m-%d %H:%M:%S")

        if file_size < 1024:
            size_str = f"{file_size} B"
        elif file_size < 1024 * 1024:
            size_str = f"{file_size / 1024:.2f} KB"
        else:
            size_str = f"{file_size / (1024 * 1024):.2f} MB"

        file_info = f"{size_str} | 修改: {file_modified}"

        with st.expander(f"📄 {log_file}  ({file_info})"):
            try:
                with open(log_path, "r", encoding="utf-8") as f:
                    lines = f.readlines()

                total_lines = len(lines)
                st.markdown(f"**总行数**: {total_lines}")

                filter_level = st.selectbox(
                    "筛选日志级别",
                    options=["全部", "ERROR", "WARNING", "INFO", "DEBUG"],
                    key=f"filter_{log_file}"
                )

                show_lines = st.slider(
                    "显示行数",
                    min_value=10,
                    max_value=min(500, total_lines),
                    value=min(100, total_lines),
                    key=f"slider_{log_file}"
                )

                filtered_lines = lines
                if filter_level != "全部":
                    filtered_lines = [l for l in lines if f" - {filter_level} - " in l]

                display_lines = filtered_lines[-show_lines:] if len(filtered_lines) > show_lines else filtered_lines

                st.markdown("---")
                st.markdown(f"**日志内容** (显示 {len(display_lines)}/{len(filtered_lines)} 行):")

                log_container = st.container()
                with log_container:
                    for line in display_lines:
                        color = get_log_level_color(line)
                        st.markdown(
                            f'<div style="font-family: monospace; font-size: 12px; color: {color}; padding: 2px 0;">{line.rstrip()}</div>',
                            unsafe_allow_html=True
                        )

                col1, col2 = st.columns([1, 4])
                with col1:
                    if st.button(f"⬇️ 下载完整日志", key=f"download_{log_file}"):
                        st.download_button(
                            label="下载",
                            data=open(log_path, "r", encoding="utf-8").read(),
                            file_name=log_file,
                            mime="text/plain",
                            key=f"dlbtn_{log_file}"
                        )

                with col2:
                    if total_lines > 1000:
                        st.caching = True
                        st.info(f"💡 日志文件较大 ({size_str})，建议下载后使用文本编辑器查看完整内容")

            except Exception as e:
                st.error(f"❌ 读取日志文件失败: {str(e)}")

    st.divider()
    st.markdown("""
    ### 📖 日志级别说明
    - **ERROR (红色)**: 错误信息，表示程序运行中出现的问题
    - **WARNING (橙色)**: 警告信息，表示潜在的问题
    - **INFO (蓝色)**: 一般信息，表示程序运行状态
    - **DEBUG (灰色)**: 调试信息，仅在开发环境显示
    """)