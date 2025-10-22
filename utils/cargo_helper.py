"""
Cargo 辅助函数模块
提供与 Cargo 命令行工具交互的辅助函数
"""

import subprocess


def get_cargo_commands():
    """获取所有可用的 Cargo 命令列表

    通过执行 'cargo --list' 命令获取系统中所有已安装的 Cargo 命令

    Returns:
        list[str]: 命令名称列表,如 ['add', 'build', 'test', 'run', ...]
    """
    # 执行 cargo --list 命令
    result = subprocess.run(
        ["cargo", "--list"],  # 命令和参数
        capture_output=True,  # 捕获标准输出和标准错误
        text=True  # 以文本模式返回输出(而不是字节)
    )

    commands = []

    # 解析命令输出,提取命令名称
    for line in result.stdout.split('\n'):
        line = line.strip()  # 去除首尾空白

        # 跳过空行和标题行
        if line and not line.startswith('Installed Commands:'):
            # 分割行,获取命令名称(第一个单词)
            parts = line.split(maxsplit=1)  # 最多分割成2部分

            if parts:
                command_name = parts[0]

                # 过滤掉以 'cargo' 开头的命令(这些是别名或特殊命令)
                if not command_name.startswith('cargo'):
                    commands.append(command_name)

    return commands


def get_command_help(command_name):
    """获取指定 Cargo 命令的帮助文本

    通过执行 'cargo <command> --help' 获取命令的详细帮助信息
    帮助信息包括命令描述、用法、选项等

    Args:
        command_name: 命令名称,如 'add', 'build'

    Returns:
        str: 命令的帮助文本
    """
    # 执行 cargo <command> --help 命令
    result = subprocess.run(
        ["cargo", command_name, "--help"],  # 例如: cargo add --help
        capture_output=True,  # 捕获输出
        text=True  # 文本模式
    )

    # 返回标准输出(帮助文本)
    return result.stdout

