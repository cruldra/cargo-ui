"""
Cargo GUI - Cargo 命令行工具的图形界面
为 Rust 开发者提供友好的 Cargo 命令操作界面
"""

import sys
from PySide6.QtWidgets import (QApplication, QMainWindow, QWidget, QVBoxLayout,
                               QHBoxLayout, QLabel, QListWidget, QStackedWidget,
                               QSplitter)
from PySide6.QtGui import QFont
from PySide6.QtCore import Qt
from utils.cargo_helper import get_cargo_commands, get_command_help
from commands.command_factory import create_command


class MainWindow(QMainWindow):
    """主窗口类,负责创建和管理整个应用程序界面"""

    def __init__(self):
        """初始化主窗口"""
        super().__init__()
        self.setWindowTitle("Cargo GUI")  # 设置窗口标题
        self.setGeometry(100, 100, 1200, 800)  # 设置窗口位置和大小 (x, y, width, height)
        self.init_ui()  # 初始化用户界面

    def init_ui(self):
        """初始化用户界面布局"""
        # 创建中心部件
        central_widget = QWidget()
        layout = QVBoxLayout()
        layout.setContentsMargins(0, 0, 0, 0)  # 移除边距,让界面更紧凑

        # 创建并添加顶部标题栏
        header = self.create_header()
        layout.addWidget(header)

        # 创建分割器,左侧是命令列表,右侧是命令内容
        splitter = QSplitter(Qt.Horizontal)

        # 创建左侧命令列表
        self.command_list = QListWidget()
        self.command_list.setFont(QFont("Segoe UI", 10))
        self.command_list.setMinimumWidth(150)  # 设置最小宽度
        self.command_list.setMaximumWidth(250)  # 设置最大宽度
        self.command_list.currentRowChanged.connect(self.on_command_changed)  # 连接选择变化信号

        # 创建右侧内容堆栈
        self.content_stack = QStackedWidget()

        # 添加到分割器
        splitter.addWidget(self.command_list)
        splitter.addWidget(self.content_stack)
        splitter.setStretchFactor(0, 0)  # 左侧不拉伸
        splitter.setStretchFactor(1, 1)  # 右侧拉伸填充

        layout.addWidget(splitter)

        # 设置布局并应用到中心部件
        central_widget.setLayout(layout)
        self.setCentralWidget(central_widget)

        # 加载所有 Cargo 命令
        self.load_cargo_commands()

    def create_header(self):
        """创建顶部标题栏

        Returns:
            QWidget: 包含标题和副标题的头部组件
        """
        header = QWidget()
        header.setFixedHeight(80)  # 固定头部高度

        # 创建水平布局
        layout = QHBoxLayout()
        layout.setContentsMargins(30, 0, 30, 0)  # 设置左右边距

        # 创建主标题
        title = QLabel("🦀 Cargo GUI")
        title.setFont(QFont("Segoe UI", 20, QFont.Bold))  # 设置字体:Segoe UI, 20号, 粗体
        layout.addWidget(title)

        # 添加弹性空间,将副标题推到右侧
        layout.addStretch()

        # 创建副标题
        subtitle = QLabel("让 Rust 开发更简单")
        subtitle.setFont(QFont("Segoe UI", 11))  # 设置字体:Segoe UI, 11号
        layout.addWidget(subtitle)

        header.setLayout(layout)
        return header

    def load_cargo_commands(self):
        """加载并创建所有 Cargo 命令

        从 cargo --list 获取所有可用命令,
        为每个命令创建界面并添加到列表和内容堆栈中
        """
        # 定义别名命令列表,这些命令不会显示在界面中
        alias_commands = {'b', 'c', 'r', 't', 'd', 'rm'}

        # 定义已移除的命令列表,这些命令不会显示在界面中
        removed_commands = {'git-checkout', 'miri'}

        # 获取所有可用的 Cargo 命令列表
        commands = get_cargo_commands()

        # 遍历所有命令
        for command_name in commands:
            # 跳过别名命令和已移除的命令
            if command_name in alias_commands or command_name in removed_commands:
                continue

            # 获取命令的帮助文本 (通过 cargo <command> --help)
            help_text = get_command_help(command_name)

            # 使用工厂模式创建命令对象
            command = create_command(command_name, help_text)

            # 创建命令的界面
            content = command.create_tab()

            # 添加到左侧列表
            self.command_list.addItem(command_name)

            # 添加到右侧内容堆栈
            self.content_stack.addWidget(content)

        # 默认选中第一个命令
        if self.command_list.count() > 0:
            self.command_list.setCurrentRow(0)

    def on_command_changed(self, index):
        """当选择的命令改变时,切换显示的内容

        Args:
            index: 选中的命令索引
        """
        if index >= 0:
            self.content_stack.setCurrentIndex(index)


if __name__ == "__main__":
    # 创建 Qt 应用程序实例
    app = QApplication(sys.argv)

    # 设置应用程序样式为 Fusion (跨平台一致的现代样式)
    app.setStyle("Fusion")

    # 创建并显示主窗口
    window = MainWindow()
    window.show()

    # 进入应用程序主循环,直到窗口关闭
    sys.exit(app.exec())
