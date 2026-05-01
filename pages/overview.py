import streamlit as st


def render():
    st.title("📊 项目概览")
    st.divider()
    
    # 顶部横幅
    with st.container():
        st.markdown("""
        <div style="background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); padding: 30px; border-radius: 10px; text-align: center; margin-bottom: 30px; box-shadow: 0 4px 15px rgba(102, 126, 234, 0.4);">
            <h2 style="color: white; margin: 0;">国有金融机构专属 运营分析 + 财报智能决策支持系统</h2>
            <p style="color: white; opacity: 0.95; margin-top: 10px;">基于 RAG + LangChain Agent 的智能金融分析平台</p>
        </div>
        """, unsafe_allow_html=True)
    
    # 系统功能介绍
    st.markdown("### 🎯 系统功能介绍")
    st.info("本系统专为国有金融机构设计，利用先进的人工智能技术，提供全方位的运营分析和财报智能决策支持服务，帮助金融机构在复杂多变的金融环境中保持竞争优势。")
    
    # 功能卡片
    col1, col2, col3 = st.columns(3)
    
    with col1:
        with st.expander("📊 经营营收分析", expanded=True):
            st.markdown("深入分析金融机构的营收结构、增长趋势和来源分布，提供精准的营收运营分析")
        
        with st.expander("💰 成本与利润管控", expanded=True):
            st.markdown("全面分析成本结构、利润来源和管控效果，优化成本配置，提升盈利能力")

    with col2:
        with st.expander("🛡️ 资产质量与风控", expanded=True):
            st.markdown("评估资产质量、不良贷款率和风险管理效果，确保资产安全和风险可控")
        
        with st.expander("📈 同业对标分析", expanded=True):
            st.markdown("与四大行等同业机构进行多维度对标分析，识别优势与不足，制定改进策略")

    with col3:
        with st.expander("🔄 周期决策分析", expanded=True):
            st.markdown("基于经济周期和行业周期的分析，提供前瞻性的决策支持和战略规划")
        
        with st.expander("💬 智能决策问答", expanded=True):
            st.markdown("通过自然语言交互，回答金融运营和财报相关问题，提供智能决策建议")
    
    st.divider()
    
    # 使用指南
    st.markdown("### 📖 功能指南")
    
    guide_cols = st.columns(3)
    
    with guide_cols[0]:
        st.markdown("#### 💬 智能对话")
        st.markdown("直接向智能助手提问，获取金融运营分析、财报解读和决策建议")
    
    with guide_cols[1]:
        st.markdown("#### 📁 财报管理")
        st.markdown("上传和管理金融机构财报文件，支持 txt 和 pdf 格式")
    
    with guide_cols[2]:
        st.markdown("#### 📋 分析日志")
        st.markdown("查看系统分析日志，了解智能体的执行过程和分析逻辑")
    
    st.divider()
    
    # 联系我们
    with st.container():
        st.markdown("### 📞 联系我们")
        st.info("如有任何问题或建议，请联系系统管理员")
        st.markdown("邮箱：1160476355@qq.com | QQ：1160476355")
