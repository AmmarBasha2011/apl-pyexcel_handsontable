"""مولّد تلقائياً — مكتبة pyexcel_handsontable لـ APL.

مكتبة pyexcel_handsontable للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pyexcel_handsontable، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PYEXCEL_HANDSONTABLE_FUNCS = {
    "بيكسيل_هاندسونتابل_مي_بلوجين_معلومات": "pyexcel_handsontable.MyPluginInfo",
    "بيكسيل_هاندسونتابل_مي_بلوجين_معلومات_تاجس": "pyexcel_handsontable.MyPluginInfo.tags",
    "بيكسيل_هاندسونتابل_هاندسونتابل_تاريخ_وقت_ينكودير": "pyexcel_handsontable.handsontable.DateTimeEncoder",
    "بيكسيل_هاندسونتابل_هاندسونتابل_تاريخ_وقت_ينكودير_افتراضي": "pyexcel_handsontable.handsontable.DateTimeEncoder.default",
    "بيكسيل_هاندسونتابل_هاندسونتابل_هاندسون_تابل": "pyexcel_handsontable.handsontable.HandsonTable",
    "بيكسيل_هاندسونتابل_هاندسونتابل_هاندسون_تابل_ريندير_بوك": "pyexcel_handsontable.handsontable.HandsonTable.render_book",
    "بيكسيل_هاندسونتابل_هاندسونتابل_هاندسون_تابل_ريندير_شيت": "pyexcel_handsontable.handsontable.HandsonTable.render_sheet",
    "بيكسيل_هاندسونتابل_هاندسونتابل_هاندسون_تابل_ين_جوبيتير": "pyexcel_handsontable.handsontable.HandsonTableInJupyter",
    "بيكسيل_هاندسونتابل_هاندسونتابل_هاندسون_تابل_ين_جوبيتير_جلب_يو": "pyexcel_handsontable.handsontable.HandsonTableInJupyter.get_io",
    "بيكسيل_هاندسونتابل_هاندسونتابل_هاندسون_تابل_ين_جوبيتير_ريندير_بوك": "pyexcel_handsontable.handsontable.HandsonTableInJupyter.render_book",
    "بيكسيل_هاندسونتابل_هاندسونتابل_هاندسون_تابل_ين_جوبيتير_ريندير_بوك_إلى_تدفق": "pyexcel_handsontable.handsontable.HandsonTableInJupyter.render_book_to_stream",
    "بيكسيل_هاندسونتابل_هاندسونتابل_هاندسون_تابل_ين_جوبيتير_ريندير_شيت": "pyexcel_handsontable.handsontable.HandsonTableInJupyter.render_sheet",
    "بيكسيل_هاندسونتابل_هاندسونتابل_هاندسون_تابل_ين_جوبيتير_ريندير_شيت_إلى_تدفق": "pyexcel_handsontable.handsontable.HandsonTableInJupyter.render_sheet_to_stream",
}

PYEXCEL_HANDSONTABLE_CONSTS = {
    "بيكسيل_هاندسونتابل_هاندسونتابل_CSS_URL": "pyexcel_handsontable.handsontable.CSS_URL",
    "بيكسيل_هاندسونتابل_هاندسونتابل_HOST": "pyexcel_handsontable.handsontable.HOST",
    "بيكسيل_هاندسونتابل_هاندسونتابل_JS_URL": "pyexcel_handsontable.handsontable.JS_URL",
}

IMPORT_MODULES = ['pyexcel_handsontable', 'pyexcel_handsontable.handsontable']
IMPORT_CHECK = r"(?<![\w.])(?:pyexcel_handsontable)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PYEXCEL_HANDSONTABLE_HELP = [
    "# pyexcel_handsontable - مكتبة pyexcel_handsontable للغة APL",
]

_PYEXCEL_HANDSONTABLE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pyexcel_handsontable_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PYEXCEL_HANDSONTABLE_CONSTS:
        return PYEXCEL_HANDSONTABLE_CONSTS[word]
    if word in PYEXCEL_HANDSONTABLE_FUNCS:
        return PYEXCEL_HANDSONTABLE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PYEXCEL_HANDSONTABLE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PYEXCEL_HANDSONTABLE_TOKEN.sub(_pyexcel_handsontable_replace, text)
