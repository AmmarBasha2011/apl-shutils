"""مولّد تلقائياً — مكتبة shutils لـ APL.

مكتبة shutils للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية shutils، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

SHUTILS_FUNCS = {
    "شوتيلس_رونتيم_ريستارت": "shutils.runtime.restart",
    "شوتيلس_سيتينجس_سيتينجس": "shutils.settings.Settings",
    "شوتيلس_سيتينجس_سيتينجس_ينستانك": "shutils.settings.Settings.instance",
    "شوتيلس_كونيكتيونس_ميسقل_كونيكتيون": "shutils.connections.MysqlConnection",
    "شوتيلس_كونيكتيونس_ميسقل_كونيكتيون_كويري_كل": "shutils.connections.MysqlConnection.queryAll",
    "شوتيلس_كونيكتيونس_ميسقل_كونيكتيون_كويري_واحد": "shutils.connections.MysqlConnection.queryOne",
    "شوتيلس_كونيكتيونس_ميسقل_كونيكتيون_يكسيكوت": "shutils.connections.MysqlConnection.execute",
    "شوتيلس_كونيكتيونس_ميسقل_كونيكتيون_ينستانك": "shutils.connections.MysqlConnection.instance",
    "شوتيلس_وس_مسار_كليندير": "shutils.os.path.cleandir",
}

SHUTILS_CONSTS = {
}

IMPORT_MODULES = ['shutils', 'shutils.connections', 'shutils.os.path', 'shutils.runtime', 'shutils.settings']
IMPORT_CHECK = r"(?<![\w.])(?:shutils)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

SHUTILS_HELP = [
    "# shutils - مكتبة shutils للغة APL",
]

_SHUTILS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _shutils_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in SHUTILS_CONSTS:
        return SHUTILS_CONSTS[word]
    if word in SHUTILS_FUNCS:
        return SHUTILS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def SHUTILS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _SHUTILS_TOKEN.sub(_shutils_replace, text)
