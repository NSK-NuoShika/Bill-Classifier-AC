import argparse
from pathlib import Path
from config.config import get_config
from core import vertify_url, start_classify
from excel.excel_reader import WechatExcelReader, AlipayExcelReader

parser = argparse.ArgumentParser(prog = 'Bill-Classifier',
                                 description = 'Classify bill using LLM.')

parser.add_argument('--base-url',
                    required = True,
                    type = str,
                    help = 'Base URL of LLM, must be a valid HTTP or HTTPS URL.')

parser.add_argument('--api-key',
                    required = True,
                    type = str,
                    help = 'API key for LLM.')

parser.add_argument('--model',
                    required = True,
                    type = str,
                    help = 'Model to use.')

parser.add_argument('--user-prompt',
                    required = False,
                    type = str,
                    default = "",
                    help = 'User prompt to use for LLM.')

parser.add_argument('--category',
                    required = True,
                    type = str,
                    nargs = '+',
                    help = 'Category to classify.')

parser.add_argument('--alipay-file',
                    required = False,
                    type = str,
                    nargs = '+',
                    help = 'File of Alipay bill.'
                    )

parser.add_argument('--wechat-file',
                    required = False,
                    type = str,
                    nargs = '+',
                    help = 'File of Wechat bill.'
                    )

parser.add_argument('--output',
                    required = True,
                    type = str,
                    help = 'File to save the result.')

args = parser.parse_args()

if not vertify_url(args.base_url):
    raise ValueError("Base URL is not valid.")

if not Path(args.output).is_dir():
    raise ValueError("Output directory is not valid.")

config = get_config()
config.llm_base_url = args.base_url
config.llm_api_key = args.api_key
config.llm_model = args.model
config.llm_user_prompt = args.user_prompt
config.category = args.category

excel_lst: list[AlipayExcelReader | WechatExcelReader] = list()

if args.alipay_file is not None:
    excel_lst.extend([AlipayExcelReader(x) for x in args.alipay_file])
if args.wechat_file is not None:
    excel_lst.extend([WechatExcelReader(x) for x in args.wechat_file])

start_classify(excel_lst, Path(args.output))

