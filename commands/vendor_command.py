from commands.base_command import BaseCommand
from widgets.form_command_tab import FormCommandTab

COMMAND_DESCRIPTION = "将项目的所有依赖本地化到 vendor 目录"


class VendorCommand(BaseCommand):
    def __init__(self, help_text):
        super().__init__("vendor", help_text)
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
                    "title": "Vendor 选项",
                    "fields": [
                        {
                            "type": "text",
                            "name": "PATH",
                            "label": "Vendor 目录路径",
                            "placeholder": "默认: vendor",
                            "option": ""
                        },
                        {
                            "type": "checkbox",
                            "name": "--no-delete",
                            "label": "不删除 vendor 目录中的旧 crate"
                        },
                        {
                            "type": "text",
                            "name": "--sync",
                            "label": "要同步和 vendor 的额外 Cargo.toml",
                            "placeholder": "TOML 文件路径 (可选)",
                            "option": "-s"
                        },
                        {
                            "type": "checkbox",
                            "name": "--respect-source-config",
                            "label": "遵守 .cargo/config 中的 [source] 配置"
                        },
                        {
                            "type": "checkbox",
                            "name": "--versioned-dirs",
                            "label": "始终在子目录名中包含版本"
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

