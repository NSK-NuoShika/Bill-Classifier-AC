import datetime
from pathlib import Path
from platformdirs import user_desktop_dir
from urlsyntax import is_valid_http_url
from classify.classify import classify
from config.config import get_config, save_config
from excel.excel_reader import AlipayExcelReader, WechatExcelReader
from excel.excel_writer import ExcelWriter
from model.bill import BillRecord
from util.terminal import clear

while True:
    print("请选择分类方式：1. LLM 大模型。")
    print("请输入数字：", end='')
    try:
        method = int(input().strip())
        if method > 1 or method <= 0:
            raise Exception
        break
    except:
        print("输入非法！")

clear()

config = get_config()

def print_config():
    print(f'BASE_URL: {config.llm_base_url}')
    print(f'API_KEY: {config.llm_api_key}')
    print(f'MODEL: {config.llm_model}')

    if config.llm_user_prompt is not None:
        print(f'USER_PROMPT: {config.llm_user_prompt}')
    else:
        print('USER_PROMPT: None')


reset = 0
if config.category is not None and config.llm_base_url is not None and config.llm_api_key is not None and config.llm_model is not None:
    print_config()
    while True:
        print("是否修改配置：1. 是；2. 否")
        print("请输入数字：", end = '')

        try:
            reset = int(input().strip())
            if reset <= 0 or reset > 2:
                raise Exception
            else:
                break
        except:
            print("输入非法！")

clear()

if reset == 1 or config.category is None:
    while True:
        print("请输入类别，以空格分隔：")

        try:
            category = input().strip().split()
            if len(category) < 1:
                raise Exception
            config.category = category
            break
        except:
            print("输入非法！")


if reset == 1 or config.llm_base_url is None or config.llm_api_key is None or config.llm_model is None:
    while True:
        print("请输入 BASE_URL：", end = '')
        url = input().strip()

        try:
            if not is_valid_http_url(url):
                raise Exception
            else:
                config.llm_base_url = url
                break
        except:
            print('输入非法！')

    print("请输入 API_KEY：", end = '')
    key = input().strip()
    config.llm_api_key = key

    print("请输入 MODEL：", end = '')
    model = input().strip()
    config.llm_model = model

if reset == 1 or config.llm_user_prompt is None:
    print("请输入 USER_PROMPT: ")
    config.llm_user_prompt = input().strip()

clear()

if reset == 0:
    print('当前配置：')
    print(f'BASE_URL: {config.llm_base_url}')
    print(f'API_KEY: {config.llm_api_key}')
    print(f'MODEL: {config.llm_model}')

    if config.llm_user_prompt is not None:
        print(f'USER_PROMPT: {config.llm_user_prompt}')


save_config()

excel_lst: list[AlipayExcelReader | WechatExcelReader] = list()

first_add = True
while True:
    if first_add:
        print("添加账单文件：1. 添加支付宝账单；2. 添加微信账单；3. 结束添加")
        first_add = False
    else:
        print("继续添加账单文件：1. 添加支付宝账单；2. 添加微信账单；3. 结束添加")

    print("请输入数字：", end = '')

    try:
        bill_type = int(input().strip())
        if bill_type <=0 or bill_type > 3:
            raise Exception

        if bill_type == 1:
            print("支付宝账单路径：")
            try:
                path = input().strip()
                excel_lst.append(AlipayExcelReader(path))
            except:
                print("路径非法！")
        elif bill_type == 2:
            print("微信账单路径：")
            try:
                path = Path(input().strip())
                excel_lst.append(WechatExcelReader(path))
            except:
                print("路径非法！")
        else:
            break
    except:
        print("输入非法！")

clear()

print("分类中...")

bill: list[BillRecord] = list()

for exr in excel_lst:
    exr.handel()
    bill.extend(exr.read())

times = 0
while times < 3:
    try:
        cate_tup = classify(bill)
        break
    except:
        times += 1

for i in range(len(bill)):
    bill[i].category = cate_tup[i]


exw = ExcelWriter()
exw.write(bill)
exw.save(Path(user_desktop_dir()) / f'output_bill_classifier_{int(datetime.datetime.now().timestamp() * 1000)}.xlsx')

clear()

print("分类完成，见桌面！")

