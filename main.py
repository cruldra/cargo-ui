"""
Cargo GUI - Cargo 命令行工具的图形界面
为 Rust 开发者提供友好的 Cargo 命令操作界面
"""

import sys
from PySide6.QtWidgets import QApplication, QMainWindow, QWidget, QVBoxLayout, QHBoxLayout, QTabWidget, QLabel
from PySide6.QtGui import QFont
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

        # 创建标签页组件,每个 Cargo 命令一个标签页
        self.tab_widget = QTabWidget()
        self.tab_widget.setDocumentMode(True)  # 使用文档模式,标签页更简洁
        layout.addWidget(self.tab_widget)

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
        """加载并创建所有 Cargo 命令的标签页

        从 cargo --list 获取所有可用命令,
        为每个命令创建一个标签页,显示命令选项和执行界面
        """
        # 获取所有可用的 Cargo 命令列表
        commands = get_cargo_commands()

        # 遍历前15个命令(避免加载过多命令导致界面卡顿)
        for command_name in commands[:15]:
            # 获取命令的帮助文本 (通过 cargo <command> --help)
            help_text = get_command_help(command_name)

            # 使用工厂模式创建命令对象
            command = create_command(command_name, help_text)

            # 创建命令的标签页界面
            tab = command.create_tab()

            # 将标签页添加到标签页组件中
            self.tab_widget.addTab(tab, command_name)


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
