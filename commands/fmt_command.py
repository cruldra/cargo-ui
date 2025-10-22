from commands.base_command import BaseCommand
from widgets.form_command_tab import FormCommandTab

COMMAND_DESCRIPTION = "使用 rustfmt 格式化当前 crate 的所有 bin 和 lib 文件"


class FmtCommand(BaseCommand):
    def __init__(self, help_text):
        super().__init__("fmt", help_text)
        self.command_description = COMMAND_DESCRIPTION
    
    def create_tab(self):
        """创建表单式的命令标签页"""
        return FormCommandTab(
            command_name=self.command_name,
            command_description=self.command_description,
            form_config=self.get_form_config()
        )
    
    def get_form_config(self):
        """获取表单配置"""
        return {
            "sections": [
                {
                    "title": "格式化选项",
                    "fields": [
                        {
                            "type": "checkbox",
                            "name": "--check",
                            "label": "检查模式 (不修改文件,仅检查格式)"
                        },
                        {
                            "type": "checkbox",
                            "name": "--all",
                            "label": "格式化所有包及其本地路径依赖"
                        }
                    ]
                },
                {
                    "title": "输出选项",
                    "fields": [
                        {
                            "type": "checkbox",
                            "name": "--quiet",
                            "label": "静默模式 (不输出到 stdout)",
                            "option": "-q"
                        },
                        {
                            "type": "checkbox",
                            "name": "--verbose",
                            "label": "详细输出",
                            "option": "-v"
                        },
                        {
                            "type": "select",
                            "name": "--message-format",
                            "label": "消息格式",
                            "options": ["short", "json", "human"]
                        }
                    ]
                },
                {
                    "title": "包选择",
                    "fields": [
                        {
                            "type": "text",
                            "name": "--package",
                            "label": "包名称",
                            "placeholder": "要格式化的包 (可选)",
                            "option": "-p"
                        },
                        {
                            "type": "text",
                            "name": "--manifest-path",
                            "label": "Cargo.toml 路径",
                            "placeholder": "Cargo.toml 文件路径 (可选)"
                        }
                    ]
                }
            ]
        }

