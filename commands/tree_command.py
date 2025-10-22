from commands.base_command import BaseCommand
from widgets.form_command_tab import FormCommandTab

COMMAND_DESCRIPTION = "显示依赖关系树的可视化"


class TreeCommand(BaseCommand):
    def __init__(self, help_text):
        super().__init__("tree", help_text)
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
                    "title": "显示选项",
                    "fields": [
                        {
                            "type": "text",
                            "name": "--edges",
                            "label": "要显示的依赖类型",
                            "placeholder": "features, normal, build, dev, all 等",
                            "option": "-e"
                        },
                        {
                            "type": "text",
                            "name": "--invert",
                            "label": "反转树方向并聚焦指定包",
                            "placeholder": "包名 (可选)",
                            "option": "-i"
                        },
                        {
                            "type": "text",
                            "name": "--prune",
                            "label": "从依赖树中修剪指定包",
                            "placeholder": "包名 (可选)"
                        },
                        {
                            "type": "text",
                            "name": "--depth",
                            "label": "最大显示深度",
                            "placeholder": "数字 (可选)"
                        },
                        {
                            "type": "select",
                            "name": "--prefix",
                            "label": "前缀 (缩进) 样式",
                            "options": ["indent", "depth", "none"]
                        },
                        {
                            "type": "checkbox",
                            "name": "--no-dedupe",
                            "label": "不去重 (重复显示所有共享依赖)"
                        },
                        {
                            "type": "checkbox",
                            "name": "--duplicates",
                            "label": "仅显示有多个版本的依赖",
                            "option": "-d"
                        },
                        {
                            "type": "select",
                            "name": "--charset",
                            "label": "输出字符集",
                            "options": ["utf8", "ascii"]
                        },
                        {
                            "type": "text",
                            "name": "--format",
                            "label": "打印依赖的格式字符串",
                            "placeholder": "默认: {p}",
                            "option": "-f"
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
                            "label": "作为树根的包",
                            "placeholder": "包名 (可选)",
                            "option": "-p"
                        },
                        {
                            "type": "checkbox",
                            "name": "--workspace",
                            "label": "显示工作空间中所有包的树"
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
                            "name": "--target",
                            "label": "过滤匹配目标平台的依赖",
                            "placeholder": "目标三元组或 all (可选)"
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

