from commands.base_command import BaseCommand
from widgets.form_command_tab import FormCommandTab

COMMAND_DESCRIPTION = "将包上传到注册表"


class PublishCommand(BaseCommand):
    def __init__(self, help_text):
        super().__init__("publish", help_text)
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
                    "title": "发布选项",
                    "fields": [
                        {
                            "type": "checkbox",
                            "name": "--dry-run",
                            "label": "试运行 (执行所有检查但不上传)",
                            "option": "-n"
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
                            "label": "上传时使用的 token",
                            "placeholder": "API token (可选)"
                        },
                        {
                            "type": "checkbox",
                            "name": "--no-verify",
                            "label": "不通过构建来验证内容"
                        },
                        {
                            "type": "checkbox",
                            "name": "--allow-dirty",
                            "label": "允许打包脏工作目录"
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
                            "label": "要发布的包",
                            "placeholder": "包名 (可选)",
                            "option": "-p"
                        },
                        {
                            "type": "checkbox",
                            "name": "--workspace",
                            "label": "发布工作空间中的所有包"
                        },
                        {
                            "type": "text",
                            "name": "--exclude",
                            "label": "不发布指定的包",
                            "placeholder": "包名 (可选)"
                        }
                    ]
                },
                {
                    "title": "特性选择",
                    "fields": [
                        {
                            "type": "text",
                            "name": "--features",
                            "label": "要激活的特性",
                            "placeholder": "特性列表 (空格或逗号分隔)",
                            "option": "-F"
                        },
                        {
                            "type": "checkbox",
                            "name": "--all-features",
                            "label": "激活所有可用特性"
                        },
                        {
                            "type": "checkbox",
                            "name": "--no-default-features",
                            "label": "不激活默认特性"
                        }
                    ]
                },
                {
                    "title": "编译选项",
                    "fields": [
                        {
                            "type": "text",
                            "name": "--jobs",
                            "label": "并行任务数",
                            "placeholder": "默认为 CPU 核心数",
                            "option": "-j"
                        },
                        {
                            "type": "checkbox",
                            "name": "--keep-going",
                            "label": "出错时不中止构建"
                        },
                        {
                            "type": "text",
                            "name": "--target",
                            "label": "目标平台三元组",
                            "placeholder": "目标三元组 (可选)"
                        },
                        {
                            "type": "text",
                            "name": "--target-dir",
                            "label": "输出目录",
                            "placeholder": "目录路径 (可选)"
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
