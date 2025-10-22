"""
命令工厂模块
使用工厂模式根据命令名称创建对应的命令对象
"""

from commands.add_command import AddCommand
from commands.build_command import BuildCommand
from commands.test_command import TestCommand
from commands.run_command import RunCommand
from commands.check_command import CheckCommand
from commands.clean_command import CleanCommand
from commands.new_command import NewCommand
from commands.init_command import InitCommand
from commands.publish_command import PublishCommand
from commands.bench_command import BenchCommand
from commands.clippy_command import ClippyCommand
from commands.doc_command import DocCommand
from commands.fmt_command import FmtCommand
from commands.fix_command import FixCommand
from commands.config_command import ConfigCommand
from commands.tree_command import TreeCommand
from commands.uninstall_command import UninstallCommand
from commands.update_command import UpdateCommand
from commands.vendor_command import VendorCommand
from commands.verify_project_command import VerifyProjectCommand
from commands.version_command import VersionCommand
from commands.yank_command import YankCommand
from commands.rustc_command import RustcCommand
from commands.rustdoc_command import RustdocCommand
from commands.search_command import SearchCommand
from commands.read_manifest_command import ReadManifestCommand
from commands.remove_command import RemoveCommand
from commands.report_command import ReportCommand
from commands.owner_command import OwnerCommand
from commands.package_command import PackageCommand
from commands.pkgid_command import PkgidCommand
from commands.generate_lockfile_command import GenerateLockfileCommand
from commands.help_command import HelpCommand
from commands.info_command import InfoCommand
from commands.install_command import InstallCommand
from commands.locate_project_command import LocateProjectCommand
from commands.login_command import LoginCommand
from commands.logout_command import LogoutCommand
from commands.metadata_command import MetadataCommand
from commands.fetch_command import FetchCommand
from commands.base_command import BaseCommand


# 命令映射表:将命令名称映射到对应的命令类
# 如果某个命令有特殊实现(如翻译),则使用专门的类
# 否则使用 BaseCommand 作为默认实现
COMMAND_MAP = {
    'add': AddCommand,  # cargo add - 添加依赖
    'build': BuildCommand,  # cargo build - 编译项目
    'b': BuildCommand,  # cargo b - build 的别名
    'test': TestCommand,  # cargo test - 运行测试
    'run': RunCommand,  # cargo run - 运行项目
    'check': CheckCommand,  # cargo check - 检查错误
    'c': CheckCommand,  # cargo c - check 的别名
    'clean': CleanCommand,  # cargo clean - 清理构建产物
    'new': NewCommand,  # cargo new - 创建新项目
    'init': InitCommand,  # cargo init - 初始化项目
    'publish': PublishCommand,  # cargo publish - 发布包
    'bench': BenchCommand,  # cargo bench - 运行基准测试
    'clippy': ClippyCommand,  # cargo clippy - 代码检查
    'config': ConfigCommand,  # cargo config - 检查配置
    'doc': DocCommand,  # cargo doc - 生成文档
    'fmt': FmtCommand,  # cargo fmt - 格式化代码
    'fix': FixCommand,  # cargo fix - 自动修复警告
    'tree': TreeCommand,  # cargo tree - 显示依赖树
    'uninstall': UninstallCommand,  # cargo uninstall - 卸载包
    'update': UpdateCommand,  # cargo update - 更新依赖
    'vendor': VendorCommand,  # cargo vendor - 本地化依赖
    'verify-project': VerifyProjectCommand,  # cargo verify-project - 验证项目
    'version': VersionCommand,  # cargo version - 显示版本
    'yank': YankCommand,  # cargo yank - yank crate
    'rustc': RustcCommand,  # cargo rustc - 编译并传递额外选项
    'rustdoc': RustdocCommand,  # cargo rustdoc - 生成文档并传递额外选项
    'search': SearchCommand,  # cargo search - 搜索包
    'read-manifest': ReadManifestCommand,  # cargo read-manifest - 读取清单
    'remove': RemoveCommand,  # cargo remove - 移除依赖
    'rm': RemoveCommand,  # cargo rm - remove 的别名
    'report': ReportCommand,  # cargo report - 生成报告
    'owner': OwnerCommand,  # cargo owner - 管理所有者
    'package': PackageCommand,  # cargo package - 打包
    'pkgid': PkgidCommand,  # cargo pkgid - 打印包 ID
    'generate-lockfile': GenerateLockfileCommand,  # cargo generate-lockfile - 生成锁文件
    'help': HelpCommand,  # cargo help - 显示帮助
    'info': InfoCommand,  # cargo info - 显示包信息
    'install': InstallCommand,  # cargo install - 安装二进制文件
    'locate-project': LocateProjectCommand,  # cargo locate-project - 定位项目
    'login': LoginCommand,  # cargo login - 登录
    'logout': LogoutCommand,  # cargo logout - 登出
    'metadata': MetadataCommand,  # cargo metadata - 元数据
    'fetch': FetchCommand,  # cargo fetch - 获取依赖
}


def create_command(command_name, help_text):
    """根据命令名称创建对应的命令对象(工厂方法)

    Args:
        command_name: 命令名称,如 'add', 'build'
        help_text: 命令的帮助文本

    Returns:
        BaseCommand: 命令对象实例
        - 如果命令在 COMMAND_MAP 中有专门的类,则返回该类的实例
        - 否则返回 BaseCommand 的实例(使用默认实现)
    """
    # 从映射表中查找命令对应的类
    command_class = COMMAND_MAP.get(command_name)

    if command_class:
        # 找到了专门的命令类,创建并返回实例
        return command_class(help_text)

    # 没有找到专门的类,使用基类创建默认实例
    return BaseCommand(command_name, help_text)

