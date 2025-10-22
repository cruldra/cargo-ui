"""
命令工厂模块
使用工厂模式根据命令名称创建对应的命令对象
"""

from commands.add_command import AddCommand
from commands.build_command import BuildCommand
from commands.test_command import TestCommand
from commands.run_command import RunCommand
from commands.check_command import CheckCommand
from commands.clean_command import CleanCommand
from commands.new_command import NewCommand
from commands.init_command import InitCommand
from commands.publish_command import PublishCommand
from commands.base_command import BaseCommand


# 命令映射表:将命令名称映射到对应的命令类
# 如果某个命令有特殊实现(如翻译),则使用专门的类
# 否则使用 BaseCommand 作为默认实现
COMMAND_MAP = {
    'add': AddCommand,  # cargo add - 添加依赖
    'build': BuildCommand,  # cargo build - 编译项目
    'test': TestCommand,  # cargo test - 运行测试
    'run': RunCommand,  # cargo run - 运行项目
    'check': CheckCommand,  # cargo check - 检查错误
    'clean': CleanCommand,  # cargo clean - 清理构建产物
    'new': NewCommand,  # cargo new - 创建新项目
    'init': InitCommand,  # cargo init - 初始化项目
    'publish': PublishCommand,  # cargo publish - 发布包
}


def create_command(command_name, help_text):
    """根据命令名称创建对应的命令对象(工厂方法)

    Args:
        command_name: 命令名称,如 'add', 'build'
        help_text: 命令的帮助文本

    Returns:
        BaseCommand: 命令对象实例
        - 如果命令在 COMMAND_MAP 中有专门的类,则返回该类的实例
        - 否则返回 BaseCommand 的实例(使用默认实现)
    """
    # 从映射表中查找命令对应的类
    command_class = COMMAND_MAP.get(command_name)

    if command_class:
        # 找到了专门的命令类,创建并返回实例
        return command_class(help_text)

    # 没有找到专门的类,使用基类创建默认实例
    return BaseCommand(command_name, help_text)

