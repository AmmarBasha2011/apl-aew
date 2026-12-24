"""مولّد تلقائياً — مكتبة aew لـ APL.

مكتبة aew للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية aew، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

AEW_FUNCS = {
    "ايو_AEW": "aew.AEW",
    "ايو_AEW_جلب": "aew.AEW.get",
    "ايو_AEW_جلب_بوستس": "aew.AEW.get_posts",
    "ايو_بوست": "aew.Post",
    "ايو_بوست_جلب_سترونج_نص": "aew.Post.get_strong_text",
}

AEW_CONSTS = {
    "ايو_URL": "aew.URL",
}

IMPORT_MODULES = ['aew']
IMPORT_CHECK = r"(?<![\w.])(?:aew)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

AEW_HELP = [
    "# aew - مكتبة aew للغة APL",
]

_AEW_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _aew_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in AEW_CONSTS:
        return AEW_CONSTS[word]
    if word in AEW_FUNCS:
        return AEW_FUNCS[word] + (open_paren or "")
    return match.group(0)


def AEW_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _AEW_TOKEN.sub(_aew_replace, text)
