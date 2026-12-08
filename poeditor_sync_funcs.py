"""مولّد تلقائياً — مكتبة poeditor_sync لـ APL.

مكتبة cmd للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية cmd، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

POEDITOR_SYNC_FUNCS = {
    "كمد_كمد": "cmd.Cmd",
    "كمد_كمد_افتراضي": "cmd.Cmd.default",
    "كمد_كمد_بارسيلين": "cmd.Cmd.parseline",
    "كمد_كمد_بريكمد": "cmd.Cmd.precmd",
    "كمد_كمد_بريلوب": "cmd.Cmd.preloop",
    "كمد_كمد_برينت_توبيكس": "cmd.Cmd.print_topics",
    "كمد_كمد_بوستكمد": "cmd.Cmd.postcmd",
    "كمد_كمد_بوستلوب": "cmd.Cmd.postloop",
    "كمد_كمد_جلب_ناميس": "cmd.Cmd.get_names",
    "كمد_كمد_دو_هيلب": "cmd.Cmd.do_help",
    "كمد_كمد_كمدلوب": "cmd.Cmd.cmdloop",
    "كمد_كمد_كولومنيز": "cmd.Cmd.columnize",
    "كمد_كمد_كومبليت": "cmd.Cmd.complete",
    "كمد_كمد_كومبليت_هيلب": "cmd.Cmd.complete_help",
    "كمد_كمد_كومبليتيديفاولت": "cmd.Cmd.completedefault",
    "كمد_كمد_كومبليتيناميس": "cmd.Cmd.completenames",
    "كمد_كمد_ونيكمد": "cmd.Cmd.onecmd",
    "كمد_كمد_يمبتيلين": "cmd.Cmd.emptyline",
}

POEDITOR_SYNC_CONSTS = {
    "كمد_برومبت": "cmd.PROMPT",
    "كمد_يدينتشارس": "cmd.IDENTCHARS",
}

IMPORT_MODULES = ['cmd']
IMPORT_CHECK = r"(?<![\w.])(?:cmd)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

POEDITOR_SYNC_HELP = [
    "# poeditor_sync - مكتبة cmd للغة APL",
]

_POEDITOR_SYNC_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _poeditor_sync_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in POEDITOR_SYNC_CONSTS:
        return POEDITOR_SYNC_CONSTS[word]
    if word in POEDITOR_SYNC_FUNCS:
        return POEDITOR_SYNC_FUNCS[word] + (open_paren or "")
    return match.group(0)


def POEDITOR_SYNC_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _POEDITOR_SYNC_TOKEN.sub(_poeditor_sync_replace, text)
