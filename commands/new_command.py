from commands.base_command import BaseCommand

COMMAND_DESCRIPTION = "创建一个新的 Cargo 包"


class NewCommand(BaseCommand):
    def __init__(self, help_text):
        super().__init__("new", help_text)
        self.command_description = COMMAND_DESCRIPTION

