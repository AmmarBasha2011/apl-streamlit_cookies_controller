"""مولّد تلقائياً — مكتبة streamlit_cookies_controller لـ APL.

مكتبة streamlit_cookies_controller للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية streamlit_cookies_controller، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

STREAMLIT_COOKIES_CONTROLLER_FUNCS = {
    "ستريمليت_كوكيس_كونترولير_كوكي_كونترولير_كوكي_كونترولير": "streamlit_cookies_controller.cookie_controller.CookieController",
    "ستريمليت_كوكيس_كونترولير_كوكي_كونترولير_كوكي_كونترولير_احذف": "streamlit_cookies_controller.cookie_controller.CookieController.remove",
    "ستريمليت_كوكيس_كونترولير_كوكي_كونترولير_كوكي_كونترولير_جلب": "streamlit_cookies_controller.cookie_controller.CookieController.get",
    "ستريمليت_كوكيس_كونترولير_كوكي_كونترولير_كوكي_كونترولير_جلب_كل": "streamlit_cookies_controller.cookie_controller.CookieController.getAll",
    "ستريمليت_كوكيس_كونترولير_كوكي_كونترولير_كوكي_كونترولير_ريفريش": "streamlit_cookies_controller.cookie_controller.CookieController.refresh",
    "ستريمليت_كوكيس_كونترولير_كوكي_كونترولير_كوكي_كونترولير_ضبط": "streamlit_cookies_controller.cookie_controller.CookieController.set",
    "ستريمليت_كوكيس_كونترولير_وتيلس_احذف_يمبتي_يليمينت_كونتينير": "streamlit_cookies_controller.utils.RemoveEmptyElementContainer",
}

STREAMLIT_COOKIES_CONTROLLER_CONSTS = {
}

IMPORT_MODULES = ['streamlit_cookies_controller', 'streamlit_cookies_controller.cookie_controller', 'streamlit_cookies_controller.utils']
IMPORT_CHECK = r"(?<![\w.])(?:streamlit_cookies_controller)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

STREAMLIT_COOKIES_CONTROLLER_HELP = [
    "# streamlit_cookies_controller - مكتبة streamlit_cookies_controller للغة APL",
]

_STREAMLIT_COOKIES_CONTROLLER_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _streamlit_cookies_controller_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in STREAMLIT_COOKIES_CONTROLLER_CONSTS:
        return STREAMLIT_COOKIES_CONTROLLER_CONSTS[word]
    if word in STREAMLIT_COOKIES_CONTROLLER_FUNCS:
        return STREAMLIT_COOKIES_CONTROLLER_FUNCS[word] + (open_paren or "")
    return match.group(0)


def STREAMLIT_COOKIES_CONTROLLER_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _STREAMLIT_COOKIES_CONTROLLER_TOKEN.sub(_streamlit_cookies_controller_replace, text)
