作品介绍
本作品名为：智慧金融运营分析系统，主要用于国有金融机构专属运营分析 + 财报智能决策支持，专为国有银行数字化运营决策打造。
核心价值
破解数据孤岛、财报编制低效、同业对标缺失、智能决策不足等痛点，大幅提升运营分析效率，统一数据口径，强化风险预警。
技术架构
采用 Python 3.11 + 后端、Streamlit 前端，基于RAG+LangChain Agent智能引擎，搭配 ChromaDB 向量数据库与通义千问大模型，构建高可靠 AI 分析体系。
核心能力
覆盖营收分析、成本管控、资产质量评估、同业对标、智能问答等场景，可自动解析财报，减少 80% 以上人工工作量，提供前瞻性决策支持。
项目亮点
全流程规范实施、成本与风险可控，最终交付一体化智能决策平台，为国有金融机构提供高效、精准、安全的数字化运营支撑。


本作品主要框架来源于B站课程《AI大模型RAG与Agent智能体开发项目实战课程》的部分内容所在开源仓库： https://gitee.com/javacaoyu/rag_agent 
剩余部分借助了字节跳动旗下的Trae CN的集成开发环境中的多种AI模型辅助代码开发

1. 项目准备阶段
1.1 环境准备
1.获取API密钥访问阿里云官网：https://www.aliyun.com注册/登录账号进入DashScope控制台，创建API密钥
2.下载项目代码，解压并进入项目的根目录
3.安装Python下载并安装Python 3.11+，同时确保Python中的pip工具也已经安装
4.设置环境变量的API KEY：需要在根目录中用记事本打开 .env 文件，在对应位置填入第一步获得的API KEY的值
1.2 配置系统参数
1.修改配置文件（可根据需要进行个性化修改）
•config/rag.yml：修改模型配置
chat_model_name: qwen3-max # 可根据需要调整主对话模型 
embedding_model_name: text-embedding-v4 # 可根据需要调整向量嵌入模型
•config/chroma.yml：修改向量数据库配置
collection_name: agent      # 设置向量库表名
persist_directory: chroma_db k: 3      # 检索结果数量 
data_path: data     # 财报等数据存放的相对位置
md5_hex_store: md5.text     # 用于查重检验的MD5文件的相对位置
allow_knowledge_file_type: ["txt", "csv"]     # 允许上传文件类型
chunk_size: 200     # 切分的文段块大小 
chunk_overlap: 20     # 允许每段重复的字符数
separators: ["\n\n", "\n", ".", "!", "?", "。", "！", "？", " ", ""]    # 文段的切分依据符号
1.3 数据准备
1.财报数据系统已内置四大银行2024-2025年的财报摘要如需添加新的财报数据，将文件放入 data/ 目录支持TXT和PDF格式
2.外部数据data/external/records.csv：可根据需要添加外部数据
2. 启动与停止
2.1 使用一键启动脚本
Windows系统：
# 双击运行或在命令行执行
start_app.bat
Linux/macOS系统：
# 添加执行权限
chmod +x start_app.sh
# 运行脚本
./start_app.sh
PS：第一次使用一键脚本运行时会下载需要的依赖，请耐心等待，第二次及以后运行就不需要了（完成后若弹出以下内容可直接按回车键，不需要输入邮箱内容）




2.2 停止服务
•Windows：关闭命令行窗口
•Linux/macOS：按 Ctrl+C 终止进程



