"""
基础命令类
所有 Cargo 命令的基类,提供统一的接口和默认实现
"""

from widgets.command_tab import CommandTab


class BaseCommand:
    """Cargo 命令的基类

    所有具体的命令类(如 AddCommand, BuildCommand)都继承自此类
    提供命令的基本属性和创建标签页的方法
    """

    def __init__(self, command_name, help_text):
        """初始化命令对象

        Args:
            command_name: 命令名称,如 'add', 'build', 'test'
            help_text: 命令的帮助文本,通过 cargo <command> --help 获取
        """
        self.command_name = command_name  # 命令名称
        self.help_text = help_text  # 命令帮助文本
        self.command_description = None  # 命令描述的中文翻译(可选)
        self.option_translations = {}  # 选项名称的中文翻译映射
        self.description_translations = {}  # 选项描述的中文翻译映射

    def create_tab(self):
        """创建命令的标签页界面

        Returns:
            CommandTab: 命令的标签页组件,包含选项配置和执行界面
        """
        return CommandTab(
            self.command_name,  # 命令名称
            self.help_text,  # 帮助文本
            self.option_translations,  # 选项翻译
            self.description_translations,  # 描述翻译
            self.command_description  # 命令描述翻译
        )

    def get_name(self):
        """获取命令名称

        Returns:
            str: 命令名称
        """
        return self.command_name

