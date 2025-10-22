DUOLINGO_BLUE = "#1CB0F6"
DUOLINGO_GREEN = "#58CC02"
DUOLINGO_GREEN_HOVER = "#4CAF00"
DUOLINGO_GREEN_PRESSED = "#3D8F00"
BACKGROUND_GRAY = "#F7F7F7"
TEXT_GRAY = "#4B4B4B"
LIGHT_GRAY = "#AFAFAF"
BORDER_GRAY = "#E5E5E5"
DARK_GRAY = "#2D2D2D"


def get_main_window_style():
    return f"""
        QMainWindow {{
            background-color: {BACKGROUND_GRAY};
        }}
        QTabWidget::pane {{
            border: none;
            background-color: transparent;
        }}
        QTabBar::tab {{
            background-color: white;
            color: {LIGHT_GRAY};
            padding: 12px 24px;
            margin-right: 4px;
            border-top-left-radius: 12px;
            border-top-right-radius: 12px;
            font-size: 11pt;
            font-weight: bold;
        }}
        QTabBar::tab:selected {{
            background-color: {DUOLINGO_BLUE};
            color: white;
        }}
        QTabBar::tab:hover:!selected {{
            background-color: {BORDER_GRAY};
        }}
    """


def get_header_style():
    return f"""
        QWidget {{
            background-color: white;
            border-bottom: 2px solid {BORDER_GRAY};
        }}
    """


def get_title_style():
    return f"color: {DUOLINGO_BLUE}; border: none;"


def get_subtitle_style():
    return f"color: {LIGHT_GRAY}; border: none;"


def get_command_title_style():
    return f"color: {DUOLINGO_BLUE}; margin-bottom: 10px;"


def get_description_style():
    return f"color: {TEXT_GRAY}; margin-bottom: 20px;"


def get_options_widget_style():
    return """
        QWidget {
            background-color: white;
            border-radius: 16px;
            padding: 20px;
        }
    """


def get_options_title_style():
    return f"color: {DUOLINGO_BLUE};"


def get_scroll_area_style():
    return "QScrollArea { border: none; background-color: transparent; }"


def get_run_button_style():
    return f"""
        QPushButton {{
            background-color: {DUOLINGO_GREEN};
            color: white;
            border: none;
            border-radius: 12px;
            padding: 12px;
        }}
        QPushButton:hover {{
            background-color: {DUOLINGO_GREEN_HOVER};
        }}
        QPushButton:pressed {{
            background-color: {DUOLINGO_GREEN_PRESSED};
        }}
    """


def get_option_container_style():
    return f"""
        QFrame {{
            background-color: {BACKGROUND_GRAY};
            border-radius: 8px;
            padding: 12px;
            margin: 5px 0;
        }}
    """


def get_checkbox_style():
    return f"color: {DUOLINGO_BLUE};"


def get_input_field_style():
    return f"""
        QLineEdit {{
            border: 2px solid {BORDER_GRAY};
            border-radius: 8px;
            padding: 8px;
            background-color: white;
        }}
        QLineEdit:focus {{
            border-color: {DUOLINGO_BLUE};
        }}
    """


def get_option_description_style():
    return "color: #777777; margin-top: 5px;"


def get_output_widget_style():
    return """
        QWidget {
            background-color: white;
            border-radius: 16px;
            padding: 20px;
        }
    """


def get_output_title_style():
    return f"color: {DUOLINGO_BLUE};"


def get_output_text_style():
    return f"""
        QTextEdit {{
            background-color: {DARK_GRAY};
            color: #FFFFFF;
            border: none;
            border-radius: 8px;
            padding: 12px;
        }}
    """

