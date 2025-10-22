from commands.base_command import BaseCommand
from widgets.form_command_tab import FormCommandTab

COMMAND_DESCRIPTION = "更新本地锁文件中记录的依赖"


class UpdateCommand(BaseCommand):
    def __init__(self, help_text):
        super().__init__("update", help_text)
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
                    "title": "更新选项",
                    "fields": [
                        {
                            "type": "text",
                            "name": "SPEC",
                            "label": "要更新的包",
                            "placeholder": "包名 (可选)",
                            "option": ""
                        },
                        {
                            "type": "checkbox",
                            "name": "--dry-run",
                            "label": "试运行 (不实际写入锁文件)",
                            "option": "-n"
                        },
                        {
                            "type": "checkbox",
                            "name": "--recursive",
                            "label": "强制更新所有依赖"
                        },
                        {
                            "type": "text",
                            "name": "--precise",
                            "label": "更新到精确版本",
                            "placeholder": "版本号 (可选)"
                        },
                        {
                            "type": "checkbox",
                            "name": "--breaking",
                            "label": "更新到最新的破坏性版本 (不稳定)",
                            "option": "-b"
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
                            "type": "checkbox",
                            "name": "--workspace",
                            "label": "仅更新工作空间包",
                            "option": "-w"
                        }
                    ]
                },
                {
                    "title": "清单选项",
                    "fields": [
                        {
                            "type": "text",
                            "name": "--manifest-path",
                            "label": "Cargo.toml 路径",
                            "placeholder": "Cargo.toml 文件路径 (可选)"
                        },
                        {
                            "type": "checkbox",
                            "name": "--ignore-rust-version",
                            "label": "忽略 rust-version 规范"
                        },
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

