from commands.base_command import BaseCommand

COMMAND_DESCRIPTION = "添加依赖到 Cargo.toml 清单文件"

OPTION_TRANSLATIONS = {
    '--no-default-features': '禁用默认特性',
    '--default-features': '重新启用默认特性',
    '-F': '要激活的特性',
    '--features': '要激活的特性',
    '--optional': '标记为可选依赖',
    '--no-optional': '标记为必需依赖',
    '--public': '标记为公共依赖(不稳定)',
    '--no-public': '标记为私有依赖(不稳定)',
    '--rename': '重命名依赖',
    '-n': '试运行',
    '--dry-run': '试运行',
    '-v': '详细输出',
    '--verbose': '详细输出',
    '-q': '安静模式',
    '--quiet': '安静模式',
    '--color': '着色',
    '--config': '覆盖配置值',
    '-Z': '不稳定标志',
    '-h': '打印帮助',
    '--help': '打印帮助',
    '--manifest-path': 'Cargo.toml 路径',
    '--lockfile-path': 'Cargo.lock 路径(不稳定)',
    '--ignore-rust-version': '忽略 rust-version 规范',
    '--locked': '断言 Cargo.lock 保持不变',
    '--offline': '离线运行',
    '--frozen': '冻结模式',
    '-p': '要修改的包',
    '--package': '要修改的包',
    '--path': '本地 crate 的文件系统路径',
    '--base': '添加本地 crate 时使用的路径基础(不稳定)',
    '--git': 'Git 仓库位置',
    '--branch': 'Git 分支',
    '--tag': 'Git 标签',
    '--rev': 'Git 引用',
    '--registry': '此依赖的包注册表',
    '--dev': '添加为开发依赖',
    '--build': '添加为构建依赖',
    '--target': '添加到指定目标平台',
}

DESCRIPTION_TRANSLATIONS = {
    'Disable the default features': '禁用默认特性',
    'Re-enable the default features': '重新启用默认特性',
    'Space or comma separated list of features to activate': '要激活的特性列表(空格或逗号分隔)',
    'Mark the dependency as optional': '将依赖标记为可选。包名将作为 crate 的特性公开。',
    'Mark the dependency as required': '将依赖标记为必需。该包将从特性中移除。',
    'Mark the dependency as public (unstable)': '将依赖标记为公共(不稳定)。该依赖可以在库的公共 API 中引用。',
    'Mark the dependency as private (unstable)': '将依赖标记为私有(不稳定)。虽然可以在实现中使用该 crate,但不能在公共 API 中引用。',
    'Rename the dependency': '重命名依赖。示例用途:依赖同一 crate 的多个版本;依赖来自不同注册表的同名 crate。',
    "Don't actually write the manifest": '不实际写入清单文件',
    'Use verbose output (-vv very verbose/build.rs output)': '使用详细输出(-vv 非常详细/build.rs 输出)',
    'Do not print cargo log messages': '不打印 cargo 日志消息',
    'Coloring': '着色选项',
    'Override a configuration value': '覆盖配置值',
    "Unstable (nightly-only) flags to Cargo, see 'cargo -Z help' for details": '不稳定(仅 nightly)标志,详见 cargo -Z help',
    "Print help (see a summary with '-h')": '打印帮助(使用 -h 查看摘要)',
    'Path to Cargo.toml': 'Cargo.toml 文件路径',
    'Path to Cargo.lock (unstable)': 'Cargo.lock 文件路径(不稳定)',
    'Ignore `rust-version` specification in packages': '忽略包中的 rust-version 规范',
    'Assert that `Cargo.lock` will remain unchanged': '断言 Cargo.lock 保持不变',
    'Run without accessing the network': '离线运行,不访问网络',
    'Equivalent to specifying both --locked and --offline': '等同于同时指定 --locked 和 --offline',
    'Package to modify': '要修改的包',
    'Filesystem path to local crate to add': '要添加的本地 crate 的文件系统路径',
    'The path base to use when adding from a local crate (unstable).': '从本地 crate 添加时使用的路径基础(不稳定)',
    'Git repository location': 'Git 仓库位置。如果没有其他信息,cargo 将使用主分支的最新提交。',
    'Git branch to download the crate from': '下载 crate 的 Git 分支',
    'Git tag to download the crate from': '下载 crate 的 Git 标签',
    'Git reference to download the crate from': '下载 crate 的 Git 引用。这是通用选项,处理远程仓库中的哈希到命名引用。',
    'Package registry for this dependency': '此依赖的包注册表',
    'Add as development dependency': '添加为开发依赖。开发依赖不用于构建包,但用于编译测试、示例和基准测试。这些依赖不会传播到依赖此包的其他包。',
    'Add as build dependency': '添加为构建依赖。构建依赖仅可用于构建脚本(build.rs 文件)。',
    'Add as dependency to the given target platform': '添加到指定目标平台的依赖',
}


class AddCommand(BaseCommand):
    def __init__(self, help_text):
        super().__init__("add", help_text)
        self.command_description = COMMAND_DESCRIPTION
        self.option_translations = OPTION_TRANSLATIONS
        self.description_translations = DESCRIPTION_TRANSLATIONS

