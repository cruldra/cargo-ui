"""
命令标签页组件
为每个 Cargo 命令创建一个标签页,包含选项配置和输出显示
"""

from PySide6.QtWidgets import (QWidget, QVBoxLayout, QHBoxLayout, QLabel,
                               QPushButton, QTextEdit, QScrollArea, QFrame,
                               QLineEdit, QCheckBox, QSplitter)
from PySide6.QtCore import Qt
from PySide6.QtGui import QFont
from utils.command_executor import CommandExecutor


class CommandTab(QWidget):
    """命令标签页组件

    为单个 Cargo 命令创建完整的 UI 界面,包括:
    - 命令标题和描述
    - 选项配置区域(复选框、输入框)
    - 命令输出区域(终端样式)
    - 执行按钮
    """

    def __init__(self, command_name, help_text, option_translations=None, description_translations=None, command_description=None):
        """初始化命令标签页

        Args:
            command_name: 命令名称,如 'add', 'build'
            help_text: 命令的帮助文本(从 cargo <command> --help 获取)
            option_translations: 选项名称的中文翻译字典
            description_translations: 选项描述的中文翻译字典
            command_description: 命令描述的中文翻译
        """
        super().__init__()
        self.command_name = command_name  # 命令名称
        self.help_text = help_text  # 帮助文本
        self.option_translations = option_translations or {}  # 选项翻译
        self.description_translations = description_translations or {}  # 描述翻译
        self.command_description = command_description  # 命令描述翻译
        self.init_ui()  # 初始化界面

    def init_ui(self):
        """初始化用户界面布局"""
        # 创建主布局
        layout = QVBoxLayout()
        layout.setSpacing(20)  # 组件间距
        layout.setContentsMargins(30, 30, 30, 30)  # 边距

        # 创建命令标题
        title = QLabel(f"cargo {self.command_name}")
        title.setFont(QFont("Segoe UI", 24, QFont.Bold))
        layout.addWidget(title)

        # 提取并显示命令描述
        description = self.extract_description()
        if description:
            desc_label = QLabel(description)
            desc_label.setFont(QFont("Segoe UI", 11))
            desc_label.setWordWrap(True)  # 自动换行
            layout.addWidget(desc_label)

        # 创建分割器,将选项区和输出区上下分割
        splitter = QSplitter(Qt.Vertical)

        # 创建选项配置区域
        options_widget = self.create_options_widget()
        splitter.addWidget(options_widget)

        # 创建输出显示区域
        output_widget = self.create_output_widget()
        splitter.addWidget(output_widget)

        # 设置两个区域的初始大小比例(1:1)
        splitter.setStretchFactor(0, 1)
        splitter.setStretchFactor(1, 1)

        layout.addWidget(splitter)

        self.setLayout(layout)

    def extract_description(self):
        """提取命令描述

        优先使用翻译的描述,如果没有则从帮助文本的第一行提取

        Returns:
            str: 命令描述文本
        """
        # 如果有中文翻译,优先使用
        if self.command_description:
            return self.command_description

        # 否则从帮助文本第一行提取
        lines = self.help_text.split('\n')
        if len(lines) > 0:
            return lines[0].strip()
        return ""
        
    def create_options_widget(self):
        """创建选项配置区域

        包含:
        - 标题 "选项"
        - 可滚动的选项列表(复选框和输入框)
        - 运行按钮

        Returns:
            QWidget: 选项配置组件
        """
        widget = QWidget()

        layout = QVBoxLayout()

        # 创建 "选项" 标题
        options_title = QLabel("选项")
        options_title.setFont(QFont("Segoe UI", 14, QFont.Bold))
        layout.addWidget(options_title)

        # 创建可滚动区域,用于显示所有选项
        scroll = QScrollArea()
        scroll.setWidgetResizable(True)  # 自动调整大小
        scroll.setFrameShape(QFrame.NoFrame)  # 无边框

        # 创建滚动区域的内容容器
        scroll_content = QWidget()
        scroll_layout = QVBoxLayout()

        # 存储所有选项控件的字典 {选项名: 控件}
        self.option_widgets = {}

        # 解析帮助文本,创建选项控件
        self.parse_options(scroll_layout)

        scroll_content.setLayout(scroll_layout)
        scroll.setWidget(scroll_content)
        layout.addWidget(scroll)

        # 创建运行按钮
        run_button = QPushButton(f"运行 cargo {self.command_name}")
        run_button.setFont(QFont("Segoe UI", 12, QFont.Bold))
        run_button.setMinimumHeight(50)  # 设置最小高度,让按钮更醒目
        run_button.clicked.connect(self.run_command)  # 连接点击事件
        layout.addWidget(run_button)

        widget.setLayout(layout)
        return widget
        
    def parse_options(self, layout):
        """解析帮助文本,提取所有选项并创建对应的 UI 控件

        从 cargo <command> --help 的输出中解析选项信息
        每个选项包括:选项名称(如 --features)和描述文本

        Args:
            layout: 要添加选项控件的布局
        """
        lines = self.help_text.split('\n')
        i = 0

        # 章节关键词列表,用于识别帮助文本中的章节标题
        # 这些行不是选项,需要跳过
        section_keywords = ['Arguments:', 'Options:', 'Manifest Options:', 'Package Selection:', 'Source:', 'Section:']

        while i < len(lines):
            line = lines[i].strip()

            # 跳过章节标题行
            if any(line.startswith(keyword) for keyword in section_keywords):
                i += 1
                continue

            # 识别选项行(以 - 开头,但不是 ---)
            if line.startswith('-') and not line.startswith('---'):
                option_line = line  # 选项行,如 "-F, --features <FEATURES>"
                description_lines = []  # 收集选项的描述文本

                # 读取后续的描述行
                i += 1
                while i < len(lines):
                    next_line = lines[i].strip()

                    # 遇到下一个章节标题,停止
                    if any(next_line.startswith(keyword) for keyword in section_keywords):
                        break

                    # 遇到下一个选项,停止
                    if next_line.startswith('-') and not next_line.startswith('---'):
                        break

                    # 收集非空的描述行
                    if next_line:
                        description_lines.append(next_line)
                    i += 1

                # 创建选项的 UI 控件
                self.create_option_widget(option_line, ' '.join(description_lines), layout)
            else:
                i += 1
                
    def create_option_widget(self, option_line, description, layout):
        """为单个选项创建 UI 控件

        根据选项类型创建不同的控件:
        - 布尔选项:只有复选框
        - 需要值的选项:复选框 + 输入框

        Args:
            option_line: 选项行文本,如 "-F, --features <FEATURES>"
            description: 选项描述文本
            layout: 要添加控件的布局
        """
        # 创建容器框架
        container = QFrame()
        container_layout = QVBoxLayout()

        # 提取选项名称(第一个单词)
        option_parts = option_line.split()
        option_name = option_parts[0] if option_parts else option_line

        # 获取选项名称的中文翻译
        translated_name = self.option_translations.get(option_name, option_name)

        # 翻译选项描述
        translated_desc = description
        for eng, chn in self.description_translations.items():
            if eng in description:
                translated_desc = description.replace(eng, chn)
                break

        # 判断选项是否需要值(通过检查是否包含 <> 或 [])
        # 例如: --features <FEATURES> 需要值, --verbose 不需要值
        has_value = '<' in option_line or '>' in option_line or '[' in option_line

        if has_value:
            # 需要值的选项:创建复选框 + 输入框
            h_layout = QHBoxLayout()

            # 创建复选框,显示选项名和翻译
            checkbox = QCheckBox(f"{option_name} ({translated_name})")
            checkbox.setFont(QFont("Segoe UI", 10, QFont.Bold))
            h_layout.addWidget(checkbox)

            # 创建输入框,用于输入选项值
            input_field = QLineEdit()
            input_field.setPlaceholderText("输入值...")
            input_field.setEnabled(False)  # 初始禁用,勾选复选框后启用
            h_layout.addWidget(input_field)

            # 连接复选框状态变化事件:勾选时启用输入框,取消勾选时禁用
            checkbox.toggled.connect(lambda checked: input_field.setEnabled(checked))

            container_layout.addLayout(h_layout)
            # 保存控件引用(元组:复选框和输入框)
            self.option_widgets[option_name] = (checkbox, input_field)
        else:
            # 布尔选项:只创建复选框
            checkbox = QCheckBox(f"{option_name} ({translated_name})")
            checkbox.setFont(QFont("Segoe UI", 10, QFont.Bold))
            container_layout.addWidget(checkbox)
            # 保存控件引用(只有复选框)
            self.option_widgets[option_name] = checkbox

        # 添加选项描述标签
        if translated_desc:
            desc_label = QLabel(translated_desc)
            desc_label.setFont(QFont("Segoe UI", 9))
            desc_label.setWordWrap(True)  # 自动换行
            container_layout.addWidget(desc_label)

        container.setLayout(container_layout)
        layout.addWidget(container)
        
    def create_output_widget(self):
        """创建输出显示区域

        包含:
        - 标题 "输出"
        - 只读文本框,显示命令执行的输出(终端样式)

        Returns:
            QWidget: 输出显示组件
        """
        widget = QWidget()

        layout = QVBoxLayout()

        # 创建 "输出" 标题
        output_title = QLabel("输出")
        output_title.setFont(QFont("Segoe UI", 14, QFont.Bold))
        layout.addWidget(output_title)

        # 创建输出文本框
        self.output_text = QTextEdit()
        self.output_text.setReadOnly(True)  # 只读,用户不能编辑
        self.output_text.setFont(QFont("Consolas", 10))  # 使用等宽字体,模拟终端
        layout.addWidget(self.output_text)

        widget.setLayout(layout)
        return widget

    def run_command(self):
        """执行 Cargo 命令

        根据用户选择的选项构建完整的命令字符串,
        然后在独立线程中执行命令,实时显示输出
        """
        # 清空之前的输出
        self.output_text.clear()

        # 构建命令:从 "cargo <command>" 开始
        command_parts = ["cargo", self.command_name]

        # 遍历所有选项控件,收集用户选择的选项
        for option_name, widget in self.option_widgets.items():
            if isinstance(widget, tuple):
                # 需要值的选项(复选框 + 输入框)
                checkbox, input_field = widget
                if checkbox.isChecked():
                    command_parts.append(option_name)  # 添加选项名
                    value = input_field.text().strip()
                    if value:
                        command_parts.append(value)  # 添加选项值
            elif isinstance(widget, QCheckBox):
                # 布尔选项(只有复选框)
                if widget.isChecked():
                    command_parts.append(option_name)

        # 组合成完整的命令字符串
        command = " ".join(command_parts)

        # 在输出区显示要执行的命令
        self.output_text.append(f"$ {command}\n")

        # 创建命令执行器,在独立线程中执行命令
        self.executor = CommandExecutor(command)

        # 连接信号:当有新输出时,调用 append_output 方法
        self.executor.output_ready.connect(self.append_output)

        # 连接信号:当命令执行完成时,调用 command_finished 方法
        self.executor.finished.connect(self.command_finished)

        # 启动执行器线程
        self.executor.start()

    def append_output(self, text):
        """追加命令输出到文本框

        Args:
            text: 要追加的文本(一行输出)
        """
        self.output_text.insertPlainText(text)  # 插入文本
        self.output_text.ensureCursorVisible()  # 滚动到最新输出

    def command_finished(self):
        """命令执行完成的回调函数

        在输出区显示完成提示
        """
        self.output_text.append("\n✓ 命令执行完成")

