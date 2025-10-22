from commands.base_command import BaseCommand
from widgets.form_command_tab import FormCommandTab

COMMAND_DESCRIPTION = "从 Cargo.toml 清单文件中移除依赖"


class RemoveCommand(BaseCommand):
    def __init__(self, help_text):
        super().__init__("remove", help_text)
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
                    "title": "移除选项",
                    "fields": [
                        {
                            "type": "text",
                            "name": "DEP_ID",
                            "label": "要移除的依赖",
                            "placeholder": "依赖名称 (必填)",
                            "option": ""
                        },
                        {
                            "type": "checkbox",
                            "name": "--dry-run",
                            "label": "试运行 (不实际写入清单)",
                            "option": "-n"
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
                    "title": "依赖类型",
                    "fields": [
                        {
                            "type": "checkbox",
                            "name": "--dev",
                            "label": "从开发依赖中移除"
                        },
                        {
                            "type": "checkbox",
                            "name": "--build",
                            "label": "从构建依赖中移除"
                        },
                        {
                            "type": "text",
                            "name": "--target",
                            "label": "从目标依赖中移除",
                            "placeholder": "目标平台 (可选)"
                        }
                    ]
                },
                {
                    "title": "包选择",
                    "fields": [
                        {
                            "type": "text",
                            "name": "--package",
                            "label": "要从中移除依赖的包",
                            "placeholder": "包名 (可选)",
                            "option": "-p"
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

