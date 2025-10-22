from commands.base_command import BaseCommand
from widgets.form_command_tab import FormCommandTab

COMMAND_DESCRIPTION = "显示包的信息"


class InfoCommand(BaseCommand):
    def __init__(self, help_text):
        super().__init__("info", help_text)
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
                    "title": "包选择",
                    "fields": [
                        {
                            "type": "text",
                            "name": "SPEC",
                            "label": "要检查的包 (必需)",
                            "placeholder": "包名称",
                            "option": ""
                        },
                        {
                            "type": "text",
                            "name": "--index",
                            "label": "注册表索引 URL",
                            "placeholder": "索引 URL (可选)"
                        },
                        {
                            "type": "text",
                            "name": "--registry",
                            "label": "注册表名称",
                            "placeholder": "注册表 (可选)"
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

