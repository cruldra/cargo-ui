from commands.base_command import BaseCommand

COMMAND_DESCRIPTION = "编译本地包及其所有依赖"


class BuildCommand(BaseCommand):
    def __init__(self, help_text):
        super().__init__("build", help_text)
        self.command_description = COMMAND_DESCRIPTION

