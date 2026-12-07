"""مولّد تلقائياً — مكتبة dedsec_decode لـ APL.

مكتبة dedsec_decoder للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية dedsec_decoder، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

DEDSEC_DECODE_FUNCS = {
    "ديدسيك_ديكودير_كلي_مين": "dedsec_decoder.cli.main",
    "ديدسيك_ديكودير_كور_بيناري_بيناري_كونفيرتير": "dedsec_decoder.core.binary.BinaryConverter",
    "ديدسيك_ديكودير_كور_بيناري_بيناري_كونفيرتير_ديكود": "dedsec_decoder.core.binary.BinaryConverter.decode",
    "ديدسيك_ديكودير_كور_بيناري_بيناري_كونفيرتير_ينكود": "dedsec_decoder.core.binary.BinaryConverter.encode",
    "ديدسيك_ديكودير_كور_ديسبلي_ديسبلي_ماناجير": "dedsec_decoder.core.display.DisplayManager",
    "ديدسيك_ديكودير_كور_ديسبلي_ديسبلي_ماناجير_شو_بانير": "dedsec_decoder.core.display.DisplayManager.show_banner",
    "ديدسيك_ديكودير_كور_ديسبلي_ديسبلي_ماناجير_شو_لودينج": "dedsec_decoder.core.display.DisplayManager.show_loading",
    "ديدسيك_ديكودير_كور_ديسبلي_ديسبلي_ماناجير_شو_ينتيرفاك": "dedsec_decoder.core.display.DisplayManager.show_interface",
    "ديدسيك_ديكودير_وتيلس_تيرمينال_تيرمينال_وتيلس": "dedsec_decoder.utils.terminal.TerminalUtils",
    "ديدسيك_ديكودير_وتيلس_تيرمينال_تيرمينال_وتيلس_امسح_سكرين": "dedsec_decoder.utils.terminal.TerminalUtils.clear_screen",
    "ديدسيك_ديكودير_وتيلس_تيرمينال_تيرمينال_وتيلس_جلب_تيرمينال_ويدث": "dedsec_decoder.utils.terminal.TerminalUtils.get_terminal_width",
    "ديدسيك_ديكودير_وتيلس_تيرمينال_تيرمينال_وتيلس_شو_بروجريس_بار": "dedsec_decoder.utils.terminal.TerminalUtils.show_progress_bar",
}

DEDSEC_DECODE_CONSTS = {
}

IMPORT_MODULES = ['dedsec_decoder', 'dedsec_decoder.cli', 'dedsec_decoder.core.binary', 'dedsec_decoder.core.display', 'dedsec_decoder.utils.terminal']
IMPORT_CHECK = r"(?<![\w.])(?:dedsec_decoder)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

DEDSEC_DECODE_HELP = [
    "# dedsec_decode - مكتبة dedsec_decoder للغة APL",
]

_DEDSEC_DECODE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _dedsec_decode_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in DEDSEC_DECODE_CONSTS:
        return DEDSEC_DECODE_CONSTS[word]
    if word in DEDSEC_DECODE_FUNCS:
        return DEDSEC_DECODE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def DEDSEC_DECODE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _DEDSEC_DECODE_TOKEN.sub(_dedsec_decode_replace, text)
