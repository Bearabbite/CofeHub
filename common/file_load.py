# common/file_load.py
import yaml
import os
from loguru import logger
from common.log_utils import print_info, print_success, print_error, print_debug

class FileLoad:
    def __init__(self, config_dir="config"):
        self.base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
        self.config_dir = os.path.join(self.base_dir, config_dir)
        print_debug(f"配置文件目录: {self.config_dir}")

    def load_yaml(self, filename="test_app.yaml"):
        yaml_path = os.path.join(self.config_dir, filename)
        try:
            with open(yaml_path, "r", encoding="utf-8") as f:
                config_data = yaml.safe_load(f)
            print_debug(f"✅ 成功加载配置文件: {yaml_path}")
            return config_data
        except Exception as e:
            print_error(f"❌ 加载配置文件失败: {e}")
            raise

    def get_element_locator(self, page_name, element_key, filename="test_app.yaml"):
        config = self.load_yaml(filename)
        try:
            element_info = config[page_name][element_key]
            return element_info.get("type"), element_info.get("value")
        except KeyError:
            print_error(f"❌ 未找到元素: {page_name}.{element_key}")
            raise