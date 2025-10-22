from commands.base_command import BaseCommand

COMMAND_DESCRIPTION = "删除 target 目录中的生成文件"


class CleanCommand(BaseCommand):
    def __init__(self, help_text):
        super().__init__("clean", help_text)
        self.command_description = COMMAND_DESCRIPTION

