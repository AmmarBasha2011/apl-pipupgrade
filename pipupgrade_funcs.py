"""مولّد تلقائياً — مكتبة pipupgrade لـ APL.

مكتبة pipupgrade للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pipupgrade، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PIPUPGRADE_FUNCS = {
    "بيبوبجراد_استثناء_بيبوبجراد_خطأ": "pipupgrade.exception.PipupgradeError",
    "بيبوبجراد_استثناء_ديبيندينسي_نوت_فاوند_خطأ": "pipupgrade.exception.DependencyNotFoundError",
    "بيبوبجراد_جلب_فيرسيون_نص": "pipupgrade.get_version_str",
    "بيبوبجراد_ذاكرة_مؤقتة_ذاكرة_مؤقتة": "pipupgrade.cache.Cache",
    "بيبوبجراد_ذاكرة_مؤقتة_ذاكرة_مؤقتة_إنشاء": "pipupgrade.cache.Cache.create",
    "بيبوبجراد_سيمفير_بارس": "pipupgrade.semver.parse",
    "بيبوبجراد_سيمفير_فرق": "pipupgrade.semver.difference",
    "بيبوبجراد_سيمفير_فيرسيون": "pipupgrade.semver.Version",
    "بيبوبجراد_كلي_كوماند": "pipupgrade.cli.command",
    "بيبوبجراد_كوماندس_إلى_بارامس": "pipupgrade.commands.to_params",
    "بيبوبجراد_كوماندس_هيلبير_بيب_وبجراد": "pipupgrade.commands.helper.pip_upgrade",
    "بيبوبجراد_كوماندس_هيلبير_جلب_ريجيستري_فروم_بيب": "pipupgrade.commands.helper.get_registry_from_pip",
    "بيبوبجراد_كوماندس_هيلبير_جلب_ريجيستري_فروم_ريكويريمينتس": "pipupgrade.commands.helper.get_registry_from_requirements",
    "بيبوبجراد_كوماندس_هيلبير_حدّث_بيب": "pipupgrade.commands.helper.update_pip",
    "بيبوبجراد_كوماندس_هيلبير_حدّث_بيبفيل": "pipupgrade.commands.helper.update_pipfile",
    "بيبوبجراد_كوماندس_هيلبير_حدّث_ريجيستري": "pipupgrade.commands.helper.update_registry",
    "بيبوبجراد_كوماندس_وتيل_جمّع_كوماندس": "pipupgrade.commands.util.group_commands",
    "بيبوبجراد_كوماندس_وتيل_كلي_فورمات": "pipupgrade.commands.util.cli_format",
    "بيبوبجراد_كوماندس_يمبورت_ور_ريس": "pipupgrade.commands.import_or_raise",
    "بيبوبجراد_موديل_باكاج_إلى_تاريخ_ووقت": "pipupgrade.model.package.to_datetime",
    "بيبوبجراد_موديل_باكاج_باكاج": "pipupgrade.model.package.Package",
    "بيبوبجراد_موديل_باكاج_باكاج_إلى_قاموس": "pipupgrade.model.package.Package.to_dict",
    "بيبوبجراد_موديل_بروجيكت_بروجيكت": "pipupgrade.model.project.Project",
    "بيبوبجراد_موديل_بروجيكت_بروجيكت_فروم_مسار": "pipupgrade.model.project.Project.from_path",
    "بيبوبجراد_موديل_بروجيكت_جلب_ينكلوديد_ريكويريمينتس": "pipupgrade.model.project.get_included_requirements",
    "بيبوبجراد_موديل_ريجيستري_ريجيستري": "pipupgrade.model.registry.Registry",
}

PIPUPGRADE_CONSTS = {
    "بيبوبجراد_إعداد_NAME": "pipupgrade.config.NAME",
    "بيبوبجراد_كلي_BOLD": "pipupgrade.cli.BOLD",
    "بيبوبجراد_كلي_CLEAR": "pipupgrade.cli.CLEAR",
    "بيبوبجراد_كلي_CYAN": "pipupgrade.cli.CYAN",
    "بيبوبجراد_كلي_EX_OK": "pipupgrade.cli.EX_OK",
    "بيبوبجراد_كلي_GRAY": "pipupgrade.cli.GRAY",
    "بيبوبجراد_كلي_GREEN": "pipupgrade.cli.GREEN",
    "بيبوبجراد_كلي_RED": "pipupgrade.cli.RED",
    "بيبوبجراد_كلي_ورانج": "pipupgrade.cli.ORANGE",
    "بيبوبجراد_كلي_يلو": "pipupgrade.cli.YELLOW",
    "بيبوبجراد_كوماندس_NAME": "pipupgrade.commands.NAME",
    "بيبوبجراد_موديل_باكاج_NAME": "pipupgrade.model.package.NAME",
    "بيبوبجراد_موديل_بروجيكت_NAME": "pipupgrade.model.project.NAME",
    "بيبوبجراد_موديل_ريجيستري_NAME": "pipupgrade.model.registry.NAME",
}

IMPORT_MODULES = ['pipupgrade', 'pipupgrade.cache', 'pipupgrade.cli', 'pipupgrade.commands', 'pipupgrade.commands.helper', 'pipupgrade.commands.util', 'pipupgrade.config', 'pipupgrade.exception', 'pipupgrade.model.package', 'pipupgrade.model.project', 'pipupgrade.model.registry', 'pipupgrade.semver']
IMPORT_CHECK = r"(?<![\w.])(?:pipupgrade)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PIPUPGRADE_HELP = [
    "# pipupgrade - مكتبة pipupgrade للغة APL",
]

_PIPUPGRADE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pipupgrade_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PIPUPGRADE_CONSTS:
        return PIPUPGRADE_CONSTS[word]
    if word in PIPUPGRADE_FUNCS:
        return PIPUPGRADE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PIPUPGRADE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PIPUPGRADE_TOKEN.sub(_pipupgrade_replace, text)
