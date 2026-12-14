from ast import literal_eval
from openai import OpenAI
from model.bill import BillRecord
from config.config import get_config

BATCH_SIZE = 250

# 分类函数
def classify(bill: list[BillRecord], batch_size: int = BATCH_SIZE) -> list[str]:
    result: list[str] = list()

    # 分批处理
    for batch in [bill[start : start + batch_size] for start in range(0, len(bill), batch_size)]:
        times = 0
        while times < 3:
            try:
                result += _request(batch)
                break
            except Exception as e:
                times += 1
                if times >= 3:
                    raise e

    return result


# 请求 LLM
def _request(bill: list[BillRecord]) -> list[str]:
    client = OpenAI(base_url=get_config().llm_base_url,
                    api_key=get_config().llm_api_key)

    # chat completions 接口
    response = client.chat.completions.create(
        model=get_config().llm_model,  # type: ignore
        messages=[  # type: ignore
            {'role': 'system', 'content': SYSTEM_PROMPT},
            {'role': 'user', 'content': _get_optional_prompt()},
            {'role': 'user', 'content': _get_user_prompt()},
            {'role': 'user', 'content': _get_bill_prompt(bill)}
        ]
    )

    result = literal_eval(response.choices[0].message.content)  #type: ignore

    # 格式非法
    if not isinstance(result, list):
        raise Exception('The result is not a list.')

    # 长度非法
    if len(result) != len(bill):
        raise Exception('The length of result is not equal to the length of bill.')

    # 元素非法
    for i in result:
        if i not in get_config().category:
            raise Exception('The category is not in the list of categories.')

    return result   # type: ignore


# 用户提示词
def _get_user_prompt() -> str:
    return f'User Prompt: {get_config().llm_user_prompt}'


# 可选类别列表
def _get_optional_prompt() -> str:
    return f'Optional List: {' '.join(map(str, get_config().category))}'


# 待分类账单提示词
def _get_bill_prompt(bill: list[BillRecord]) -> str:
    prompt = ""
    for i in bill:
        prompt += str(i) + '\n'

    return prompt


# 系统提示词
SYSTEM_PROMPT = """You are a professional bill classifier. This request is initiated by a Python program.

The following will be input: the user prompt, optional list, and bills. The user prompt contains the user's personalized classification requirements; the optional list contain one or more selectable categories; each line of the bills is one record, and each line has multiple fields.

The bill input usually contains the following fields:

time, party, product, (income/expense/neutral)type, value.

Output requirements:

You may only output a list that conforms to Python syntax.

Do not output any explanation or description.

Do not output any characters other than the Python list.

The number of elements in the output list must exactly match the number of input bill records.

The order of the elements in the output tuple must correspond to the input order.

Each element in the output list must exist in the given optional list. You must not add categories that are not given, and you must not output an empty category. That is, the result of `if output category in optional list` must be true.

The output must follow the personalized classification requirements specified in the user prompt.

Correct example:
['Shopping', 'Medical', '其他']"""
