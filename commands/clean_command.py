from commands.base_command import BaseCommand
from widgets.form_command_tab import FormCommandTab

COMMAND_DESCRIPTION = "删除 target 目录中的生成文件"


class CleanCommand(BaseCommand):
    def __init__(self, help_text):
        super().__init__("clean", help_text)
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
                    "title": "清理选项",
                    "fields": [
                        {
                            "type": "checkbox",
                            "name": "--doc",
                            "label": "仅清理文档目录"
                        },
                        {
                            "type": "checkbox",
                            "name": "--dry-run",
                            "label": "显示将要删除的内容但不实际删除",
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
                    "title": "包选择",
                    "fields": [
                        {
                            "type": "text",
                            "name": "--package",
                            "label": "包名称",
                            "placeholder": "要清理的包 (可选)",
                            "option": "-p"
                        }
                    ]
                },
                {
                    "title": "编译选项",
                    "fields": [
                        {
                            "type": "checkbox",
                            "name": "--release",
                            "label": "清理发布模式的文件",
                            "option": "-r"
                        },
                        {
                            "type": "text",
                            "name": "--profile",
                            "label": "构建配置文件",
                            "placeholder": "要清理的配置文件 (可选)"
                        },
                        {
                            "type": "text",
                            "name": "--target",
                            "label": "目标平台",
                            "placeholder": "要清理的目标三元组 (可选)"
                        },
                        {
                            "type": "text",
                            "name": "--target-dir",
                            "label": "输出目录",
                            "placeholder": "生成文件的目录 (可选)"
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

