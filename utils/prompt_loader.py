from utils.config_handler import prompts_conf
from utils.path_tool import get_abs_path
from utils.logger_handler import logger


def load_system_prompts():
    try:
        system_prompt_path = get_abs_path(prompts_conf["main_prompt_path"])
    except KeyError as e:
        logger.error(f"[load_system_prompts]在yaml配置项中没有main_prompt_path配置项")
        raise e

    try:
        return open(system_prompt_path, "r", encoding="utf-8").read()
    except Exception as e:
        logger.error(f"[load_system_prompts]解析系统提示词出错，{str(e)}")
        raise e


def load_rag_prompts():
    try:
        rag_prompt_path = get_abs_path(prompts_conf["rag_summarize_prompt_path"])
    except KeyError as e:
        logger.error(f"[load_rag_prompts]在yaml配置项中没有rag_summarize_prompt_path配置项")
        raise e

    try:
        return open(rag_prompt_path, "r", encoding="utf-8").read()
    except Exception as e:
        logger.error(f"[load_rag_prompts]解析RAG总结提示词出错，{str(e)}")
        raise e


def load_report_prompts(context: dict = None):
    try:
        report_prompt_path = get_abs_path(prompts_conf["report_prompt_path"])
    except KeyError as e:
        logger.error(f"[load_report_prompts]在yaml配置项中没有report_prompt_path配置项")
        raise e

    try:
        prompt_content = open(report_prompt_path, "r", encoding="utf-8").read()
        
        # 如果提供了context，用其中的用户指定信息替换提示词中的占位符
        if context:
            user_bank = context.get("user_specified_bank")
            user_bank_name = context.get("user_specified_bank_name")
            user_period = context.get("user_specified_period")
            user_period_name = context.get("user_specified_period_name")
            is_full_year = context.get("is_full_year", False)
            
            # 如果用户指定了银行，在提示词开头添加说明
            if user_bank and user_bank_name:
                bank_instruction = f"\n\n【用户指定信息】\n银行：{user_bank_name}（代码：{user_bank}）\n"
                prompt_content = prompt_content.replace(
                    "你是专业的金融机构财报分析报告写手。",
                    f"你是专业的金融机构财报分析报告写手。{bank_instruction}"
                )
            
            # 如果用户指定了时间段，在提示词中添加说明
            if user_period:
                if is_full_year:
                    period_instruction = f"时间段：{user_period.split(',')[0].split('-')[0]}年全年（2025年Q1-Q4）\n"
                else:
                    period_instruction = f"时间段：{user_period_name or user_period}\n"
                prompt_content = prompt_content.replace(
                    "根据查询回来的信息，写一份金融机构运营情况和财报分析报告并给出智能决策建议。",
                    f"根据查询回来的信息，写一份金融机构运营情况和财报分析报告并给出智能决策建议。\n{period_instruction}"
                )
        
        return prompt_content
    except Exception as e:
        logger.error(f"[load_report_prompts]解析报告生成提示词出错，{str(e)}")
        raise e


if __name__ == '__main__':
    print(load_system_prompts())

