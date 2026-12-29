Last updated: 2026-12-08

# مكتبة ccremote للغة APL

مكتبة ccremote للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `ccremote`.

## التثبيت

```
عمار مكتبة تحميل ccremote
```

أو من داخل مشروعك:

```apl
استورد ccremote
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `ccremote`، فلازم تكون متسطبة:

```
pip install ccremote
```

## الكلمات اللي بتضيفها

**31 عنصراً عربياً** (الدوال: 26، الثوابت: 5).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `كريموت_إعداد_إعداد_خطأ` | `ccremote.config.ConfigError` | دالة |
| `كريموت_إعداد_إعداد_ملف_يكسيستس` | `ccremote.config.config_file_exists` | دالة |
| `كريموت_إعداد_حمّل_إعداد` | `ccremote.config.load_config` | دالة |
| `كريموت_إعداد_ساف_سيسيون_يد` | `ccremote.config.save_session_id` | دالة |
| `كريموت_إعداد_كونفيجوراتيون` | `ccremote.config.Configuration` | دالة |
| `كريموت_إعداد_كونفيجوراتيون_سيتينجس_كوستوميس_ساورسيس` | `ccremote.config.Configuration.settings_customise_sources` | دالة |
| `كريموت_بوت_إنشاء_ديسباتشير` | `ccremote.bot.create_dispatcher` | دالة |
| `كريموت_بوت_ريجيستير_كوماندس` | `ccremote.bot.register_commands` | دالة |
| `كريموت_بوت_سيند_درافت` | `ccremote.bot.send_draft` | دالة |
| `كريموت_بوت_سيند_ميساج` | `ccremote.bot.send_message` | دالة |
| `كريموت_بوت_ونريجيستير_كوماندس` | `ccremote.bot.unregister_commands` | دالة |
| `كريموت_ريلي_بارس_كلاود_يفينت` | `ccremote.relay.parse_claude_event` | دالة |
| `كريموت_ريلي_ترانسكريب_فويك` | `ccremote.relay.transcribe_voice` | دالة |
| `كريموت_ريلي_درافت_بويلدير` | `ccremote.relay.DraftBuilder` | دالة |
| `كريموت_ريلي_درافت_بويلدير_بروسيس` | `ccremote.relay.DraftBuilder.process` | دالة |
| `كريموت_ريلي_درافت_بويلدير_بويلد_درافت` | `ccremote.relay.DraftBuilder.build_draft` | دالة |
| `كريموت_ريلي_درافت_بويلدير_بويلد_فينال` | `ccremote.relay.DraftBuilder.build_final` | دالة |
| `كريموت_ريلي_دونلود_اتاتشمينت` | `ccremote.relay.download_attachment` | دالة |
| `كريموت_ريلي_ديدوبليكات_دينيالس` | `ccremote.relay.deduplicate_denials` | دالة |
| `كريموت_ريلي_ريلي_برومبت_إلى_كلاود` | `ccremote.relay.relay_prompt_to_claude` | دالة |
| `كريموت_ريلي_سيتوب_ريلي_هاندليرس` | `ccremote.relay.setup_relay_handlers` | دالة |
| `كريموت_كلي_مين` | `ccremote.cli.main` | دالة |
| `كريموت_ماركدون_مد_إلى_تج_هتمل` | `ccremote.markdown.md_to_tg_html` | دالة |
| `كريموت_موديلس_سيسيون` | `ccremote.models.Session` | دالة |
| `كريموت_موديلس_سيسيون_تيرمينات` | `ccremote.models.Session.terminate` | دالة |
| `كريموت_موديلس_سيسيون_ستاتوس` | `ccremote.models.SessionStatus` | دالة |
| `كريموت_إعداد_SETUP_ينستروكتيونس` | `ccremote.config.SETUP_INSTRUCTIONS` | ثابت |
| `كريموت_بوت_TYPE_تشيكينج` | `ccremote.bot.TYPE_CHECKING` | ثابت |
| `كريموت_كلي_SETUP_ينستروكتيونس` | `ccremote.cli.SETUP_INSTRUCTIONS` | ثابت |
| `كريموت_موديلس_سيسيون_ستاتوس_اكتيف` | `ccremote.models.SessionStatus.ACTIVE` | ثابت |
| `كريموت_موديلس_سيسيون_ستاتوس_تيرميناتيد` | `ccremote.models.SessionStatus.TERMINATED` | ثابت |
