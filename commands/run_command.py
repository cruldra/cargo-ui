from commands.base_command import BaseCommand

COMMAND_DESCRIPTION = "运行本地包的二进制文件或示例"


class RunCommand(BaseCommand):
    def __init__(self, help_text):
        super().__init__("run", help_text)
        self.command_description = COMMAND_DESCRIPTION

