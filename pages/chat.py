import time
import streamlit as st
from agent.react_agent import ReactAgent


def render():
    st.title("💬 智能对话助手")
    st.divider()
    st.markdown("""
    <style>
    .stChatMessage {
        padding: 10px;
    }
    
    /* 流式输出的样式 */
    .streaming-content {
        font-style: italic;
        color: #666;
        opacity: 0.8;
    }
    
    /* 最终回答的样式 */
    .final-answer {
        font-weight: normal;
        color: #333;
        opacity: 1;
    }
    </style>
    """, unsafe_allow_html=True)

    if "agent" not in st.session_state:
        st.session_state["agent"] = ReactAgent()

    if "message" not in st.session_state:
        st.session_state["message"] = []

    if "greeting_shown" not in st.session_state:
        greeting = {
            "role": "assistant",
            "content": "您好！我是国有金融机构专属的运营分析与财报智能决策支持系统 👋\n\n我可以帮助您：\n- 分析银行经营营收运营情况\n- 进行成本与利润管控分析\n- 评估资产质量与风控运营状况\n- 开展同业对标与周期决策分析\n- 回答金融运营和财报相关问题\n\n请问您想了解些什么呢？"
        }
        st.session_state["message"].append(greeting)
        st.session_state["greeting_shown"] = True

    for message in st.session_state["message"]:
        with st.chat_message(message["role"]):
            st.markdown(message["content"])

    prompt = st.chat_input(placeholder="请输入您的问题...")

    if prompt:
        st.chat_message("user").write(prompt)
        st.session_state["message"].append({"role": "user", "content": prompt})

        response_messages = []
        with st.spinner("智能助手思考中..."):
            # 传递对话历史给agent
            res_stream = st.session_state["agent"].execute_stream(prompt, st.session_state["message"])

        with st.chat_message("assistant"):
            # 使用自定义的流式输出，应用样式
            response_placeholder = st.empty()
            streamed_content = ""
            
            def styled_capture(generator, cache_list):
                nonlocal streamed_content
                for chunk in generator:
                    cache_list.append(chunk)
                    for char in chunk:
                        time.sleep(0.03)
                        streamed_content += char
                        # 应用流式输出样式
                        response_placeholder.markdown(f"<div class='streaming-content'>{streamed_content}</div>", unsafe_allow_html=True)
                        yield char
            
            full_response = ""
            for char in styled_capture(res_stream, response_messages):
                full_response += char
            
            # 最终显示时应用最终回答样式
            response_placeholder.markdown(f"<div class='final-answer'>{full_response}</div>", unsafe_allow_html=True)

        st.session_state["message"].append({"role": "assistant", "content": response_messages[-1] if response_messages else ""})
        st.rerun()

    with st.sidebar:
        st.divider()
        if st.button("🗑️ 清空对话历史"):
            st.session_state["message"] = []
            st.session_state["greeting_shown"] = False
            st.rerun()

        st.divider()
        st.markdown("### 💡 提问指南")
        st.markdown("""
        
        系统优先从向量库检索您上传的财报文件，其次使用内置专业数据进行补充分析。
        
        ---
        
        **✅ 推荐提问格式**
        
        1. **财报报告生成**（推荐）：
           「生成2025年中国银行的财报分析报告」
           「生成工商银行2025年Q1的财报分析报告」
        
        2. **具体经营分析**：
           「中国银行2025年Q1的经营营收情况如何？」
           「农业银行2025年的成本与利润情况？」
        
        3. **资产质量评估**：
           「工商银行2025年Q2的资产质量与风控状况？」
           「建设银行的不良贷款率和拨备覆盖率？」
        
        4. **同业对标分析**：
           「中国银行与其他四大行的净息差对比？」
           「2025年Q1四大行业绩对比分析？」
        
        5. **行业资讯查询**：
           「金融行业有什么最新动态？」
           「银行业最新政策解读？」
        
        ---
        
        **📝 提问建议**
        
        - 请尽量**明确指定银行名称**（如：中国银行、工商银行、农业银行、建设银行）
        - 请尽量**明确指定时间段**（如：2025年、2025年Q1、2025年上半年）
        - 如需生成报告，建议使用「生成XX银行XX时间的财报分析报告」格式
        - 上传的财报文件将优先被检索，请确保文件已上传至「财报管理」页面
        """)