from commands.base_command import BaseCommand

COMMAND_DESCRIPTION = "在现有目录中创建一个新的 Cargo 包"


class InitCommand(BaseCommand):
    def __init__(self, help_text):
        super().__init__("init", help_text)
        self.command_description = COMMAND_DESCRIPTION

