import json
from pathlib import Path
from urlsyntax import is_valid_http_url

CONFIG_FILE = Path(__file__).resolve().parent.parent.parent / 'config.json'

# 配置类
class Config:
    def __init__(self,
                 category: list[str] | None = None,
                 llm_base_url: str | None = None,
                 llm_api_key: str | None = None,
                 llm_model: str | None = None,
                 llm_user_prompt: str | None = None) -> None:

        self.category = category
        self.llm_base_url = llm_base_url
        self.llm_api_key = llm_api_key
        self.llm_model = llm_model
        self.llm_user_prompt = llm_user_prompt


# 加载配置文件
def _build_config() -> Config:
    config = Config()

    try:
        with open(CONFIG_FILE, 'r', encoding = 'utf-8') as f:
            conf_js = json.load(f)

        if conf_js['category'] is None:
            config.category = None
        else:
            if not isinstance(conf_js['category'], list):
                raise TypeError('Category must be a list')
            config.category = [str(x) for x in conf_js['category']]

        if conf_js['llm']['base_url'] is None:
            config.llm_base_url = None
        else:
            if is_valid_http_url(conf_js['llm']['base_url']):
                config.llm_base_url = conf_js['llm']['base_url']
            else:
                raise TypeError('Base URL is not valid')

        if conf_js['llm']['api_key'] is None:
            config.llm_api_key = None
        else:
            config.llm_api_key = str(conf_js['llm']['api_key'])

        if conf_js['llm']['model'] is None:
            config.llm_model = None
        else:
            config.llm_model = str(conf_js['llm']['model'])

        if conf_js['llm']['user_prompt'] is None:
            config.llm_user_prompt = None
        else:
            config.llm_user_prompt = str(conf_js['llm']['user_prompt'])

    # 加载失败置空
    except:
        config = Config()
        save_config()

    return config


# 保存配置
def save_config() -> None:
    conf_js = dict()
    conf_js['llm'] = dict()

    conf_js['category'] = _config.category
    conf_js['llm']['base_url'] = _config.llm_base_url
    conf_js['llm']['api_key'] = _config.llm_api_key
    conf_js['llm']['model'] = _config.llm_model
    conf_js['llm']['user_prompt'] = _config.llm_user_prompt

    with open(CONFIG_FILE, 'w', encoding = 'utf-8') as f:
        json.dump(conf_js, f, indent = 4, ensure_ascii = False)


# 单例
def get_config() -> Config:
    return _config


_config = Config()
_config = _build_config()
