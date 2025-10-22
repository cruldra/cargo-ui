from commands.base_command import BaseCommand
from widgets.form_command_tab import FormCommandTab

COMMAND_DESCRIPTION = "从索引中移除已推送的 crate"


class YankCommand(BaseCommand):
    def __init__(self, help_text):
        super().__init__("yank", help_text)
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
                    "title": "Yank 选项",
                    "fields": [
                        {
                            "type": "text",
                            "name": "CRATE",
                            "label": "要 yank 的 crate",
                            "placeholder": "crate 名称 (可选)",
                            "option": ""
                        },
                        {
                            "type": "text",
                            "name": "--version",
                            "label": "要 yank 或 un-yank 的版本",
                            "placeholder": "版本号 (可选)"
                        },
                        {
                            "type": "checkbox",
                            "name": "--undo",
                            "label": "撤销 yank,将版本放回索引"
                        },
                        {
                            "type": "text",
                            "name": "--index",
                            "label": "要 yank 的注册表索引 URL",
                            "placeholder": "索引 URL (可选)"
                        },
                        {
                            "type": "text",
                            "name": "--registry",
                            "label": "要 yank 的注册表",
                            "placeholder": "注册表名称 (可选)"
                        },
                        {
                            "type": "text",
                            "name": "--token",
                            "label": "认证时使用的 API token",
                            "placeholder": "API token (可选)"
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

