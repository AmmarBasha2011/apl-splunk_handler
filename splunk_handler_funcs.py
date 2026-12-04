"""مولّد تلقائياً — مكتبة splunk_handler لـ APL.

مكتبة splunk_handler للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية splunk_handler، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

SPLUNK_HANDLER_FUNCS = {
    "سبلونك_هاندلير_انتظار_ونتيل_يمبتي": "splunk_handler.wait_until_empty",
    "سبلونك_هاندلير_بيرفورم_يكسيت": "splunk_handler.perform_exit",
    "سبلونك_هاندلير_سبلونك_هاندلير": "splunk_handler.SplunkHandler",
    "سبلونك_هاندلير_سبلونك_هاندلير_أغلق": "splunk_handler.SplunkHandler.close",
    "سبلونك_هاندلير_سبلونك_هاندلير_اكتب_ديبوج_سجل": "splunk_handler.SplunkHandler.write_debug_log",
    "سبلونك_هاندلير_سبلونك_هاندلير_اكتب_سجل": "splunk_handler.SplunkHandler.write_log",
    "سبلونك_هاندلير_سبلونك_هاندلير_انتظار_ونتيل_يمبتي": "splunk_handler.SplunkHandler.wait_until_empty",
    "سبلونك_هاندلير_سبلونك_هاندلير_بدء_وركير_ثريد": "splunk_handler.SplunkHandler.start_worker_thread",
    "سبلونك_هاندلير_سبلونك_هاندلير_جيتسبلونكاتر": "splunk_handler.SplunkHandler.getsplunkattr",
    "سبلونك_هاندلير_سبلونك_هاندلير_شوتدون": "splunk_handler.SplunkHandler.shutdown",
    "سبلونك_هاندلير_سبلونك_هاندلير_فورك_فلوش": "splunk_handler.SplunkHandler.force_flush",
    "سبلونك_هاندلير_سبلونك_هاندلير_فورمات_ريكورد": "splunk_handler.SplunkHandler.format_record",
    "سبلونك_هاندلير_سبلونك_هاندلير_يمبتي_كويوي": "splunk_handler.SplunkHandler.empty_queue",
    "سبلونك_هاندلير_سبلونك_هاندلير_يميت": "splunk_handler.SplunkHandler.emit",
    "سبلونك_هاندلير_فورك_فلوش": "splunk_handler.force_flush",
}

SPLUNK_HANDLER_CONSTS = {
    "سبلونك_هاندلير_افتراضي_QUEUE_SIZE": "splunk_handler.DEFAULT_QUEUE_SIZE",
}

IMPORT_MODULES = ['splunk_handler']
IMPORT_CHECK = r"(?<![\w.])(?:splunk_handler)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

SPLUNK_HANDLER_HELP = [
    "# splunk_handler - مكتبة splunk_handler للغة APL",
]

_SPLUNK_HANDLER_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _splunk_handler_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in SPLUNK_HANDLER_CONSTS:
        return SPLUNK_HANDLER_CONSTS[word]
    if word in SPLUNK_HANDLER_FUNCS:
        return SPLUNK_HANDLER_FUNCS[word] + (open_paren or "")
    return match.group(0)


def SPLUNK_HANDLER_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _SPLUNK_HANDLER_TOKEN.sub(_splunk_handler_replace, text)
