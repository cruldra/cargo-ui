from commands.base_command import BaseCommand
from widgets.form_command_tab import FormCommandTab

COMMAND_DESCRIPTION = "移除 Rust 二进制文件"


class UninstallCommand(BaseCommand):
    def __init__(self, help_text):
        super().__init__("uninstall", help_text)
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
                    "title": "卸载选项",
                    "fields": [
                        {
                            "type": "text",
                            "name": "SPEC",
                            "label": "要卸载的包",
                            "placeholder": "包名 (可选)",
                            "option": ""
                        },
                        {
                            "type": "text",
                            "name": "--root",
                            "label": "卸载包的目录",
                            "placeholder": "目录路径 (可选)"
                        }
                    ]
                },
                {
                    "title": "输出选项",
                    "fields": [
                        {
                            "type": "checkbox",
                            "name": "--verbose",
                            "label": "详细输出",
                            "option": "-v"
                        },
                        {
                            "type": "checkbox",
                            "name": "--quiet",
                            "label": "静默模式",
                            "option": "-q"
                        },
                        {
                            "type": "select",
                            "name": "--color",
                            "label": "颜色输出",
                            "options": ["auto", "always", "never"]
                        }
                    ]
                },
                {
                    "title": "包选择",
                    "fields": [
                        {
                            "type": "text",
                            "name": "--package",
                            "label": "要卸载的包",
                            "placeholder": "包名 (可选)",
                            "option": "-p"
                        }
                    ]
                },
                {
                    "title": "目标选择",
                    "fields": [
                        {
                            "type": "text",
                            "name": "--bin",
                            "label": "仅卸载指定二进制文件",
                            "placeholder": "二进制文件名 (可选)"
                        }
                    ]
                },
                {
                    "title": "清单选项",
                    "fields": [
                        {
                            "type": "checkbox",
                            "name": "--locked",
                            "label": "锁定依赖版本"
                        },
                        {
                            "type": "checkbox",
                            "name": "--offline",
                            "label": "离线模式"
                        },
                        {
                            "type": "checkbox",
                            "name": "--frozen",
                            "label": "冻结模式"
                        }
                    ]
                }
            ]
        }

