from commands.base_command import BaseCommand

COMMAND_DESCRIPTION = "检查本地包及其所有依赖是否有错误"


class CheckCommand(BaseCommand):
    def __init__(self, help_text):
        super().__init__("check", help_text)
        self.command_description = COMMAND_DESCRIPTION

