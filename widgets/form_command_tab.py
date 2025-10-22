"""
表单式命令标签页组件
使用表单布局展示命令选项,类似于图片中的样式
"""

from PySide6.QtWidgets import (QWidget, QVBoxLayout, QHBoxLayout, QLabel,
                               QPushButton, QTextEdit, QLineEdit, QCheckBox,
                               QSplitter, QScrollArea, QFrame, QGroupBox, QComboBox)
from PySide6.QtCore import Qt
from PySide6.QtGui import QFont
from utils.command_executor import CommandExecutor


class FormCommandTab(QWidget):
    """表单式命令标签页
    
    使用表单布局展示命令选项,每个选项都有清晰的标签和输入框
    """
    
    def __init__(self, command_name, command_description, form_config):
        """初始化表单式命令标签页
        
        Args:
            command_name: 命令名称
            command_description: 命令描述
            form_config: 表单配置字典,包含 sections 列表
        """
        super().__init__()
        self.command_name = command_name
        self.command_description = command_description
        self.form_config = form_config
        self.field_widgets = {}  # 存储所有字段控件
        self.init_ui()
        
    def init_ui(self):
        """初始化用户界面"""
        # 设置深色背景
        self.setStyleSheet("""
            QWidget {
                background-color: #1e1e1e;
                color: #ffffff;
            }
        """)

        layout = QVBoxLayout()
        layout.setSpacing(20)
        layout.setContentsMargins(30, 30, 30, 30)

        # 创建命令标题
        title = QLabel(f"cargo {self.command_name}")
        title.setFont(QFont("Segoe UI", 24, QFont.Bold))
        title.setStyleSheet("color: #ffffff;")
        layout.addWidget(title)
        
        # 创建命令描述
        if self.command_description:
            desc_label = QLabel(self.command_description)
            desc_label.setFont(QFont("Segoe UI", 11))
            desc_label.setWordWrap(True)
            layout.addWidget(desc_label)
        
        # 创建分割器
        splitter = QSplitter(Qt.Vertical)
        
        # 创建表单区域
        form_widget = self.create_form_widget()
        splitter.addWidget(form_widget)
        
        # 创建输出区域
        output_widget = self.create_output_widget()
        splitter.addWidget(output_widget)
        
        splitter.setStretchFactor(0, 1)
        splitter.setStretchFactor(1, 1)
        
        layout.addWidget(splitter)
        
        self.setLayout(layout)
    
    def create_form_widget(self):
        """创建表单区域"""
        widget = QWidget()
        layout = QVBoxLayout()
        
        # 创建滚动区域
        scroll = QScrollArea()
        scroll.setWidgetResizable(True)
        scroll.setFrameShape(QFrame.NoFrame)
        
        scroll_content = QWidget()
        scroll_layout = QVBoxLayout()
        scroll_layout.setSpacing(20)
        
        # 根据配置创建各个分组
        for section in self.form_config.get("sections", []):
            group_box = self.create_section_group(section)
            scroll_layout.addWidget(group_box)
        
        scroll_layout.addStretch()
        scroll_content.setLayout(scroll_layout)
        scroll.setWidget(scroll_content)
        layout.addWidget(scroll)
        
        # 创建运行按钮
        run_button = QPushButton(f"运行 cargo {self.command_name}")
        run_button.setFont(QFont("Segoe UI", 12, QFont.Bold))
        run_button.setMinimumHeight(50)
        run_button.clicked.connect(self.run_command)
        layout.addWidget(run_button)
        
        widget.setLayout(layout)
        return widget
    
    def create_section_group(self, section):
        """创建一个分组框

        Args:
            section: 分组配置字典,包含 title 和 fields

        Returns:
            QGroupBox: 分组框控件
        """
        group_box = QGroupBox(section.get("title", ""))
        group_box.setFont(QFont("Segoe UI", 12, QFont.Bold))

        layout = QVBoxLayout()
        layout.setSpacing(15)
        layout.setContentsMargins(15, 15, 15, 15)

        # 创建各个字段
        for field in section.get("fields", []):
            field_widget = self.create_field_widget(field)
            if field_widget:
                layout.addWidget(field_widget)

        group_box.setLayout(layout)
        return group_box
    
    def create_field_widget(self, field):
        """创建单个字段控件

        Args:
            field: 字段配置字典

        Returns:
            QWidget: 字段控件
        """
        field_type = field.get("type")
        field_name = field.get("name")

        if field_type == "text":
            return self.create_text_field(field)
        elif field_type == "checkbox":
            return self.create_checkbox_field(field)
        elif field_type == "select":
            return self.create_select_field(field)

        return None
    
    def create_text_field(self, field):
        """创建文本输入字段

        Args:
            field: 字段配置

        Returns:
            QWidget: 文本字段控件
        """
        widget = QWidget()
        layout = QVBoxLayout()
        layout.setContentsMargins(0, 0, 0, 0)
        layout.setSpacing(8)

        # 创建标签,格式: 标签名(选项名)
        option_name = field.get("name", "")
        label_text = f"{field.get('label', '')} ({option_name})"
        label = QLabel(label_text)
        label.setFont(QFont("Segoe UI", 10))
        layout.addWidget(label)

        # 创建输入框
        input_field = QLineEdit()
        input_field.setPlaceholderText(field.get("placeholder", ""))
        input_field.setFont(QFont("Segoe UI", 10))
        input_field.setMinimumHeight(35)
        layout.addWidget(input_field)

        # 保存控件引用
        self.field_widgets[field.get("name")] = {
            "type": "text",
            "widget": input_field,
            "option": field.get("option", field.get("name"))
        }

        widget.setLayout(layout)
        return widget
    
    def create_checkbox_field(self, field):
        """创建复选框字段

        Args:
            field: 字段配置

        Returns:
            QCheckBox: 复选框控件
        """
        # 创建标签,格式: 标签名(选项名)
        option_name = field.get("name", "")
        label_text = f"{field.get('label', '')} ({option_name})"
        checkbox = QCheckBox(label_text)
        checkbox.setFont(QFont("Segoe UI", 10))

        # 保存控件引用
        self.field_widgets[field.get("name")] = {
            "type": "checkbox",
            "widget": checkbox,
            "option": field.get("option", field.get("name"))
        }

        return checkbox

    def create_select_field(self, field):
        """创建下拉框字段

        Args:
            field: 字段配置

        Returns:
            QWidget: 下拉框字段控件
        """
        widget = QWidget()
        layout = QVBoxLayout()
        layout.setContentsMargins(0, 0, 0, 0)
        layout.setSpacing(8)

        # 创建标签,格式: 标签名(选项名)
        option_name = field.get("name", "")
        label_text = f"{field.get('label', '')} ({option_name})"
        label = QLabel(label_text)
        label.setFont(QFont("Segoe UI", 10))
        layout.addWidget(label)

        # 创建下拉框
        combo_box = QComboBox()
        combo_box.setFont(QFont("Segoe UI", 10))
        combo_box.setMinimumHeight(35)

        # 添加选项
        options = field.get("options", [])
        combo_box.addItem("")  # 添加空选项作为默认值
        for option in options:
            combo_box.addItem(option)

        layout.addWidget(combo_box)

        # 保存控件引用
        self.field_widgets[field.get("name")] = {
            "type": "select",
            "widget": combo_box,
            "option": field.get("option", field.get("name"))
        }

        widget.setLayout(layout)
        return widget
    
    def create_output_widget(self):
        """创建输出显示区域"""
        widget = QWidget()
        layout = QVBoxLayout()
        
        # 创建 "输出" 标题
        output_title = QLabel("输出")
        output_title.setFont(QFont("Segoe UI", 14, QFont.Bold))
        layout.addWidget(output_title)
        
        # 创建输出文本框
        self.output_text = QTextEdit()
        self.output_text.setReadOnly(True)
        self.output_text.setFont(QFont("Consolas", 10))
        layout.addWidget(self.output_text)
        
        widget.setLayout(layout)
        return widget
    
    def run_command(self):
        """执行命令"""
        self.output_text.clear()

        # 构建命令
        command_parts = ["cargo", self.command_name]

        # 遍历所有字段,收集用户输入
        for field_name, field_info in self.field_widgets.items():
            field_type = field_info["type"]
            widget = field_info["widget"]
            option = field_info["option"]

            if field_type == "text":
                # 文本字段:如果有值则添加
                value = widget.text().strip()
                if value:
                    command_parts.append(option)
                    command_parts.append(value)
            elif field_type == "checkbox":
                # 复选框:如果选中则添加
                if widget.isChecked():
                    command_parts.append(option)
            elif field_type == "select":
                # 下拉框:如果选择了非空值则添加
                value = widget.currentText().strip()
                if value:
                    command_parts.append(option)
                    command_parts.append(value)

        # 组合命令
        command = " ".join(command_parts)
        self.output_text.append(f"$ {command}\n")

        # 执行命令
        self.executor = CommandExecutor(command)
        self.executor.output_ready.connect(self.append_output)
        self.executor.finished.connect(self.command_finished)
        self.executor.start()
    
    def append_output(self, text):
        """追加输出"""
        self.output_text.insertPlainText(text)
        self.output_text.ensureCursorVisible()
    
    def command_finished(self):
        """命令执行完成"""
        self.output_text.append("\n✓ 命令执行完成")

