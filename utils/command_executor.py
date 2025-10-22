"""
命令执行器模块
使用多线程异步执行 Cargo 命令,避免阻塞 UI 界面
"""

import subprocess
from PySide6.QtCore import QThread, Signal


class CommandExecutor(QThread):
    """命令执行器类,继承自 QThread

    在独立线程中执行命令,实时输出结果到 UI
    使用信号机制与主线程通信,避免阻塞界面
    """

    # 信号:当有新的输出行时发出,参数为输出文本
    output_ready = Signal(str)

    # 信号:当命令执行完成时发出
    finished = Signal()

    def __init__(self, command):
        """初始化命令执行器

        Args:
            command: 要执行的命令字符串,如 'cargo build --release'
        """
        super().__init__()
        self.command = command  # 保存要执行的命令

    def run(self):
        """线程的主函数,执行命令并实时输出结果

        此方法在独立线程中运行,不会阻塞主 UI 线程
        通过信号将输出发送到主线程显示
        """
        # 创建子进程执行命令
        process = subprocess.Popen(
            self.command,  # 要执行的命令
            shell=True,  # 使用 shell 执行(支持管道、重定向等)
            stdout=subprocess.PIPE,  # 捕获标准输出
            stderr=subprocess.STDOUT,  # 将标准错误重定向到标准输出
            text=True,  # 以文本模式读取输出
            bufsize=1  # 行缓冲,每行立即输出
        )

        # 逐行读取命令输出
        for line in iter(process.stdout.readline, ''):
            if line:
                # 发送输出行到主线程(通过信号)
                self.output_ready.emit(line)

        # 等待进程结束
        process.wait()

        # 发送完成信号
        self.finished.emit()

