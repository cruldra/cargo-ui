from commands.base_command import BaseCommand
from widgets.form_command_tab import FormCommandTab

COMMAND_DESCRIPTION = "安装 Rust 二进制文件"


class InstallCommand(BaseCommand):
    def __init__(self, help_text):
        super().__init__("install", help_text)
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
                    "title": "安装选项",
                    "fields": [
                        {
                            "type": "text",
                            "name": "CRATE",
                            "label": "要安装的 crate",
                            "placeholder": "crate 名称 (可选,可指定版本如 crate@version)",
                            "option": ""
                        },
                        {
                            "type": "text",
                            "name": "--version",
                            "label": "指定要安装的版本",
                            "placeholder": "版本号 (可选)"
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
                            "name": "--git",
                            "label": "Git URL",
                            "placeholder": "从 Git 仓库安装 (可选)"
                        },
                        {
                            "type": "text",
                            "name": "--branch",
                            "label": "Git 分支",
                            "placeholder": "分支名 (可选)"
                        },
                        {
                            "type": "text",
                            "name": "--tag",
                            "label": "Git 标签",
                            "placeholder": "标签名 (可选)"
                        },
                        {
                            "type": "text",
                            "name": "--rev",
                            "label": "Git 提交",
                            "placeholder": "提交 SHA (可选)"
                        },
                        {
                            "type": "text",
                            "name": "--path",
                            "label": "本地路径",
                            "placeholder": "本地 crate 路径 (可选)"
                        },
                        {
                            "type": "text",
                            "name": "--root",
                            "label": "安装目录",
                            "placeholder": "安装到指定目录 (可选)"
                        },
                        {
                            "type": "checkbox",
                            "name": "--force",
                            "label": "强制覆盖已存在的 crate 或二进制文件",
                            "option": "-f"
                        },
                        {
                            "type": "checkbox",
                            "name": "--dry-run",
                            "label": "试运行 (不稳定)",
                            "option": "-n"
                        },
                        {
                            "type": "checkbox",
                            "name": "--no-track",
                            "label": "不保存跟踪信息"
                        },
                        {
                            "type": "checkbox",
                            "name": "--list",
                            "label": "列出所有已安装的包及其版本"
                        },
                        {
                            "type": "select",
                            "name": "--message-format",
                            "label": "错误格式",
                            "options": ["human", "short", "json", "json-diagnostic-short", "json-diagnostic-rendered-ansi", "json-render-diagnostics"]
                        },
                        {
                            "type": "checkbox",
                            "name": "--debug",
                            "label": "使用调试模式构建 (dev 配置文件)"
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
                            "name": "--ignore-rust-version",
                            "label": "忽略包中的 rust-version 规范"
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
                },
                {
                    "title": "目标选择",
                    "fields": [
                        {
                            "type": "text",
                            "name": "--bin",
                            "label": "仅安装指定的二进制文件",
                            "placeholder": "二进制文件名 (可选)"
                        },
                        {
                            "type": "checkbox",
                            "name": "--bins",
                            "label": "安装所有二进制文件"
                        },
                        {
                            "type": "text",
                            "name": "--example",
                            "label": "仅安装指定的示例",
                            "placeholder": "示例名 (可选)"
                        },
                        {
                            "type": "checkbox",
                            "name": "--examples",
                            "label": "安装所有示例"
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
                            "name": "--profile",
                            "label": "配置文件",
                            "placeholder": "配置文件名 (可选)"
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
                        },
                        {
                            "type": "text",
                            "name": "--timings",
                            "label": "计时输出格式 (不稳定)",
                            "placeholder": "html, json (逗号分隔)"
                        }
                    ]
                }
            ]
        }

