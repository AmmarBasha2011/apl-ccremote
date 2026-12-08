"""مولّد تلقائياً — مكتبة ccremote لـ APL.

مكتبة ccremote للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية ccremote، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

CCREMOTE_FUNCS = {
    "كريموت_إعداد_إعداد_خطأ": "ccremote.config.ConfigError",
    "كريموت_إعداد_إعداد_ملف_يكسيستس": "ccremote.config.config_file_exists",
    "كريموت_إعداد_حمّل_إعداد": "ccremote.config.load_config",
    "كريموت_إعداد_ساف_سيسيون_يد": "ccremote.config.save_session_id",
    "كريموت_إعداد_كونفيجوراتيون": "ccremote.config.Configuration",
    "كريموت_إعداد_كونفيجوراتيون_سيتينجس_كوستوميس_ساورسيس": "ccremote.config.Configuration.settings_customise_sources",
    "كريموت_بوت_إنشاء_ديسباتشير": "ccremote.bot.create_dispatcher",
    "كريموت_بوت_ريجيستير_كوماندس": "ccremote.bot.register_commands",
    "كريموت_بوت_سيند_درافت": "ccremote.bot.send_draft",
    "كريموت_بوت_سيند_ميساج": "ccremote.bot.send_message",
    "كريموت_بوت_ونريجيستير_كوماندس": "ccremote.bot.unregister_commands",
    "كريموت_ريلي_بارس_كلاود_يفينت": "ccremote.relay.parse_claude_event",
    "كريموت_ريلي_ترانسكريب_فويك": "ccremote.relay.transcribe_voice",
    "كريموت_ريلي_درافت_بويلدير": "ccremote.relay.DraftBuilder",
    "كريموت_ريلي_درافت_بويلدير_بروسيس": "ccremote.relay.DraftBuilder.process",
    "كريموت_ريلي_درافت_بويلدير_بويلد_درافت": "ccremote.relay.DraftBuilder.build_draft",
    "كريموت_ريلي_درافت_بويلدير_بويلد_فينال": "ccremote.relay.DraftBuilder.build_final",
    "كريموت_ريلي_دونلود_اتاتشمينت": "ccremote.relay.download_attachment",
    "كريموت_ريلي_ديدوبليكات_دينيالس": "ccremote.relay.deduplicate_denials",
    "كريموت_ريلي_ريلي_برومبت_إلى_كلاود": "ccremote.relay.relay_prompt_to_claude",
    "كريموت_ريلي_سيتوب_ريلي_هاندليرس": "ccremote.relay.setup_relay_handlers",
    "كريموت_كلي_مين": "ccremote.cli.main",
    "كريموت_ماركدون_مد_إلى_تج_هتمل": "ccremote.markdown.md_to_tg_html",
    "كريموت_موديلس_سيسيون": "ccremote.models.Session",
    "كريموت_موديلس_سيسيون_تيرمينات": "ccremote.models.Session.terminate",
    "كريموت_موديلس_سيسيون_ستاتوس": "ccremote.models.SessionStatus",
}

CCREMOTE_CONSTS = {
    "كريموت_إعداد_SETUP_ينستروكتيونس": "ccremote.config.SETUP_INSTRUCTIONS",
    "كريموت_بوت_TYPE_تشيكينج": "ccremote.bot.TYPE_CHECKING",
    "كريموت_كلي_SETUP_ينستروكتيونس": "ccremote.cli.SETUP_INSTRUCTIONS",
    "كريموت_موديلس_سيسيون_ستاتوس_اكتيف": "ccremote.models.SessionStatus.ACTIVE",
    "كريموت_موديلس_سيسيون_ستاتوس_تيرميناتيد": "ccremote.models.SessionStatus.TERMINATED",
}

IMPORT_MODULES = ['ccremote', 'ccremote.bot', 'ccremote.cli', 'ccremote.config', 'ccremote.markdown', 'ccremote.models', 'ccremote.relay']
IMPORT_CHECK = r"(?<![\w.])(?:ccremote)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

CCREMOTE_HELP = [
    "# ccremote - مكتبة ccremote للغة APL",
]

_CCREMOTE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _ccremote_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in CCREMOTE_CONSTS:
        return CCREMOTE_CONSTS[word]
    if word in CCREMOTE_FUNCS:
        return CCREMOTE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def CCREMOTE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _CCREMOTE_TOKEN.sub(_ccremote_replace, text)
