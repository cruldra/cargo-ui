from commands.base_command import BaseCommand

COMMAND_DESCRIPTION = "执行包的所有单元测试和集成测试"


class TestCommand(BaseCommand):
    def __init__(self, help_text):
        super().__init__("test", help_text)
        self.command_description = COMMAND_DESCRIPTION

