"""مولّد تلقائياً — مكتبة codesigs لـ APL.

مكتبة codesigs للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية codesigs، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

CODESIGS_FUNCS = {
    "مكتبة_كور_بي_سيجس": "codesigs.core.py_sigs",
    "مكتبة_كور_جافا_سيجس": "codesigs.core.java_sigs",
    "مكتبة_كور_جس_سيجس": "codesigs.core.js_sigs",
    "مكتبة_كور_جو_سيجس": "codesigs.core.go_sigs",
    "مكتبة_كور_روبي_سيجس": "codesigs.core.ruby_sigs",
    "مكتبة_كور_روست_سيجس": "codesigs.core.rust_sigs",
    "مكتبة_كور_سويفت_سيجس": "codesigs.core.swift_sigs",
    "مكتبة_كور_فب_سيجس": "codesigs.core.php_sigs",
    "مكتبة_كور_كس_سيليكتورس": "codesigs.core.css_selectors",
    "مكتبة_كور_كشارب_سيجس": "codesigs.core.csharp_sigs",
    "مكتبة_كور_كوتلين_سيجس": "codesigs.core.kotlin_sigs",
    "مكتبة_كور_لوا_سيجس": "codesigs.core.lua_sigs",
    "مكتبة_كور_ملف_سيجس": "codesigs.core.file_sigs",
    "مكتبة_كور_يبي_بارس": "codesigs.core.ipy_parse",
    "مكتبة_كور_يكست_سيجس": "codesigs.core.ext_sigs",
}

CODESIGS_CONSTS = {
    "مكتبة_كور_IN_COLAB": "codesigs.core.IN_COLAB",
    "مكتبة_كور_IN_جوبيتير": "codesigs.core.IN_JUPYTER",
    "مكتبة_كور_IN_نوتيبوك": "codesigs.core.IN_NOTEBOOK",
    "مكتبة_كور_IN_يبيثون": "codesigs.core.IN_IPYTHON",
}

IMPORT_MODULES = ['codesigs', 'codesigs.core']
IMPORT_CHECK = r"(?<![\w.])(?:codesigs)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

CODESIGS_HELP = [
    "# codesigs - مكتبة codesigs للغة APL",
]

_CODESIGS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _codesigs_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in CODESIGS_CONSTS:
        return CODESIGS_CONSTS[word]
    if word in CODESIGS_FUNCS:
        return CODESIGS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def CODESIGS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _CODESIGS_TOKEN.sub(_codesigs_replace, text)
