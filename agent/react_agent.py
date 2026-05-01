from langchain.agents import create_agent
from model.factory import chat_model
from utils.prompt_loader import load_system_prompts
from agent.tools.agent_tools import (rag_summarize, parse_user_intent_func, parse_user_intent, get_financial_news, get_operation_revenue, 
                                     get_cost_profit, get_asset_quality, get_peer_analysis, get_bank_id, 
                                     get_current_month, fetch_bank_data, fill_context_for_report)
from agent.tools.middleware import monitor_tool, log_before_model, report_prompt_switch


class ReactAgent:
    def __init__(self):
        self.agent = create_agent(
            model=chat_model,
            system_prompt=load_system_prompts(),
            tools=[rag_summarize, parse_user_intent, get_financial_news, get_operation_revenue, get_cost_profit, 
                   get_asset_quality, get_peer_analysis, get_bank_id, get_current_month, 
                   fetch_bank_data, fill_context_for_report],
            middleware=[monitor_tool, log_before_model, report_prompt_switch],
        )

    def execute_stream(self, query: str, messages: list = None):   # 按流式执行
        # 构建消息列表，包含历史消息和当前查询
        if messages:
            # 如果有历史消息，使用它们作为上下文
            input_dict = {
                "messages": messages + [{"role": "user", "content": query}]
            }
        else:
            # 否则只使用当前查询
            input_dict = {
                "messages": [
                    {"role": "user", "content": query},
                ]
            }

        # 检测是否需要生成报告
        report_keywords = ["生成", "报告"]
        need_report = any(keyword in query for keyword in report_keywords)

        # 解析用户输入中的银行和时间段信息
        parsed_intent = parse_user_intent_func(query)
        
        # 构建context，包含用户指定的银行和时间段信息
        context = {
            "report": need_report,
            "user_specified_bank": parsed_intent.get("bank_id"),
            "user_specified_period": parsed_intent.get("period"),
            "user_specified_bank_name": parsed_intent.get("original_bank"),
            "user_specified_period_name": parsed_intent.get("original_period"),
            "is_full_year": parsed_intent.get("is_full_year", False)
        }

        # 第三个参数context就是上下文runtime中的信息，就是我们做提示词切换的标记
        for chunk in self.agent.stream(input_dict, stream_mode="values", context=context):
            latest_message = chunk["messages"][-1]
            if latest_message.content:
                yield latest_message.content.strip() + "\n"     # 通过yield迭代器来完成流式返回


if __name__ == '__main__':
    agent = ReactAgent()

    for chunk in agent.execute_stream("给我生成我的使用报告"):
        print(chunk, end="", flush=True)
