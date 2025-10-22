from commands.base_command import BaseCommand
from widgets.form_command_tab import FormCommandTab

COMMAND_DESCRIPTION = "管理注册表上 crate 的所有者"


class OwnerCommand(BaseCommand):
    def __init__(self, help_text):
        super().__init__("owner", help_text)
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
                    "title": "所有者选项",
                    "fields": [
                        {
                            "type": "text",
                            "name": "CRATE",
                            "label": "Crate 名称",
                            "placeholder": "crate 名称 (可选)",
                            "option": ""
                        },
                        {
                            "type": "text",
                            "name": "--add",
                            "label": "添加所有者",
                            "placeholder": "用户或团队名称",
                            "option": "-a"
                        },
                        {
                            "type": "text",
                            "name": "--remove",
                            "label": "移除所有者",
                            "placeholder": "用户或团队名称",
                            "option": "-r"
                        },
                        {
                            "type": "checkbox",
                            "name": "--list",
                            "label": "列出 crate 的所有者",
                            "option": "-l"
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
                        },
                        {
                            "type": "text",
                            "name": "--token",
                            "label": "API token",
                            "placeholder": "认证 token (可选)"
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

