from commands.base_command import BaseCommand

COMMAND_DESCRIPTION = "将包上传到注册表"


class PublishCommand(BaseCommand):
    def __init__(self, help_text):
        super().__init__("publish", help_text)
        self.command_description = COMMAND_DESCRIPTION

