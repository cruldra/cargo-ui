from commands.base_command import BaseCommand
from widgets.form_command_tab import FormCommandTab

COMMAND_DESCRIPTION = "添加依赖到 Cargo.toml 清单文件"


class AddCommand(BaseCommand):
    def __init__(self, help_text):
        super().__init__("add", help_text)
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
                    "title": "依赖信息",
                    "fields": [
                        {
                            "type": "text",
                            "name": "DEP_ID",
                            "label": "依赖包名",
                            "placeholder": "例如: serde 或 serde@1.0 (必填)",
                            "option": ""
                        },
                        {
                            "type": "text",
                            "name": "--rename",
                            "label": "重命名依赖",
                            "placeholder": "为依赖指定别名 (可选)"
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
                            "name": "--no-default-features",
                            "label": "禁用默认特性"
                        },
                        {
                            "type": "checkbox",
                            "name": "--default-features",
                            "label": "重新启用默认特性"
                        }
                    ]
                },
                {
                    "title": "依赖类型",
                    "fields": [
                        {
                            "type": "checkbox",
                            "name": "--optional",
                            "label": "标记为可选依赖"
                        },
                        {
                            "type": "checkbox",
                            "name": "--dev",
                            "label": "添加为开发依赖"
                        },
                        {
                            "type": "checkbox",
                            "name": "--build",
                            "label": "添加为构建依赖"
                        },
                        {
                            "type": "text",
                            "name": "--target",
                            "label": "目标平台",
                            "placeholder": "添加到指定目标平台 (可选)"
                        }
                    ]
                },
                {
                    "title": "依赖来源",
                    "fields": [
                        {
                            "type": "text",
                            "name": "--path",
                            "label": "本地路径",
                            "placeholder": "本地 crate 的文件系统路径 (可选)"
                        },
                        {
                            "type": "text",
                            "name": "--git",
                            "label": "Git 仓库",
                            "placeholder": "Git 仓库 URL (可选)"
                        },
                        {
                            "type": "text",
                            "name": "--branch",
                            "label": "Git 分支",
                            "placeholder": "Git 分支名 (可选)"
                        },
                        {
                            "type": "text",
                            "name": "--tag",
                            "label": "Git 标签",
                            "placeholder": "Git 标签名 (可选)"
                        },
                        {
                            "type": "text",
                            "name": "--rev",
                            "label": "Git 引用",
                            "placeholder": "Git 提交哈希或引用 (可选)"
                        },
                        {
                            "type": "text",
                            "name": "--registry",
                            "label": "注册表",
                            "placeholder": "包注册表名称 (可选)"
                        }
                    ]
                },
                {
                    "title": "输出选项",
                    "fields": [
                        {
                            "type": "checkbox",
                            "name": "--dry-run",
                            "label": "试运行 (不实际写入)",
                            "option": "-n"
                        },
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
                            "placeholder": "要修改的包 (可选)",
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
