from commands.base_command import BaseCommand
from widgets.form_command_tab import FormCommandTab

COMMAND_DESCRIPTION = "在现有目录中创建一个新的 Cargo 包"


class InitCommand(BaseCommand):
    def __init__(self, help_text):
        super().__init__("init", help_text)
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
                    "title": "基本选项",
                    "fields": [
                        {
                            "type": "text",
                            "name": "PATH",
                            "label": "项目路径",
                            "placeholder": "默认为当前目录 (可选)",
                            "option": ""
                        },
                        {
                            "type": "text",
                            "name": "--name",
                            "label": "包名称",
                            "placeholder": "默认为目录名 (可选)"
                        },
                        {
                            "type": "select",
                            "name": "--vcs",
                            "label": "版本控制系统",
                            "options": ["git", "hg", "pijul", "fossil", "none"]
                        },
                        {
                            "type": "checkbox",
                            "name": "--bin",
                            "label": "创建二进制项目 (默认)"
                        },
                        {
                            "type": "checkbox",
                            "name": "--lib",
                            "label": "创建库项目"
                        },
                        {
                            "type": "select",
                            "name": "--edition",
                            "label": "Rust 版本",
                            "options": ["2015", "2018", "2021", "2024"]
                        },
                        {
                            "type": "text",
                            "name": "--registry",
                            "label": "注册表",
                            "placeholder": "要使用的注册表 (可选)"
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

