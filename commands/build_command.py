from commands.base_command import BaseCommand
from widgets.form_command_tab import FormCommandTab

COMMAND_DESCRIPTION = "编译本地包及其所有依赖"


class BuildCommand(BaseCommand):
    def __init__(self, help_text):
        super().__init__("build", help_text)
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
                    "title": "输出选项",
                    "fields": [
                        {
                            "type": "checkbox",
                            "name": "--future-incompat-report",
                            "label": "在构建结束时输出未来不兼容性报告"
                        },
                        {
                            "type": "select",
                            "name": "--message-format",
                            "label": "错误格式",
                            "options": ["human", "short", "json", "json-diagnostic-short", "json-diagnostic-rendered-ansi", "json-render-diagnostics"]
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
                            "placeholder": "要构建的包 (可选)",
                            "option": "-p"
                        },
                        {
                            "type": "checkbox",
                            "name": "--workspace",
                            "label": "构建工作空间中的所有包"
                        },
                        {
                            "type": "text",
                            "name": "--exclude",
                            "label": "排除的包",
                            "placeholder": "要排除的包 (可选)"
                        }
                    ]
                },
                {
                    "title": "目标选择",
                    "fields": [
                        {
                            "type": "checkbox",
                            "name": "--lib",
                            "label": "仅构建库"
                        },
                        {
                            "type": "checkbox",
                            "name": "--bins",
                            "label": "构建所有二进制文件"
                        },
                        {
                            "type": "text",
                            "name": "--bin",
                            "label": "指定二进制文件",
                            "placeholder": "二进制文件名称 (可选)"
                        },
                        {
                            "type": "checkbox",
                            "name": "--examples",
                            "label": "构建所有示例"
                        },
                        {
                            "type": "text",
                            "name": "--example",
                            "label": "指定示例",
                            "placeholder": "示例名称 (可选)"
                        },
                        {
                            "type": "checkbox",
                            "name": "--tests",
                            "label": "构建所有测试"
                        },
                        {
                            "type": "checkbox",
                            "name": "--all-targets",
                            "label": "构建所有目标"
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
                            "type": "checkbox",
                            "name": "--release",
                            "label": "发布模式 (优化构建)",
                            "option": "-r"
                        },
                        {
                            "type": "text",
                            "name": "--profile",
                            "label": "构建配置文件",
                            "placeholder": "配置文件名称 (可选)"
                        },
                        {
                            "type": "text",
                            "name": "--jobs",
                            "label": "并行任务数",
                            "placeholder": "默认为 CPU 核心数",
                            "option": "-j"
                        },
                        {
                            "type": "text",
                            "name": "--target",
                            "label": "目标平台",
                            "placeholder": "目标三元组 (可选)"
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
                            "label": "冻结模式 (等同于 --locked 和 --offline)"
                        }
                    ]
                },
                {
                    "title": "高级选项",
                    "fields": [
                        {
                            "type": "checkbox",
                            "name": "--keep-going",
                            "label": "出错时不中止构建"
                        },
                        {
                            "type": "checkbox",
                            "name": "--build-plan",
                            "label": "以 JSON 格式输出构建计划 (不稳定)"
                        },
                        {
                            "type": "checkbox",
                            "name": "--unit-graph",
                            "label": "以 JSON 格式输出构建图 (不稳定)"
                        },
                        {
                            "type": "text",
                            "name": "--timings",
                            "label": "时间输出格式 (不稳定)",
                            "placeholder": "html, json"
                        },
                        {
                            "type": "text",
                            "name": "--config",
                            "label": "覆盖配置值",
                            "placeholder": "KEY=VALUE 或 PATH"
                        },
                        {
                            "type": "text",
                            "name": "-Z",
                            "label": "不稳定标志",
                            "placeholder": "Cargo 不稳定标志"
                        }
                    ]
                }
            ]
        }

