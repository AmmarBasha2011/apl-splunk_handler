Last updated: 2026-12-04

# مكتبة splunk_handler للغة APL

مكتبة splunk_handler للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `splunk_handler`.

## التثبيت

```
عمار مكتبة تحميل splunk_handler
```

أو من داخل مشروعك:

```apl
استورد splunk_handler
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `splunk_handler`، فلازم تكون متسطبة:

```
pip install splunk-handler
```

## الكلمات اللي بتضيفها

**16 عنصراً عربياً** (الدوال: 15، الثوابت: 1).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `سبلونك_هاندلير_انتظار_ونتيل_يمبتي` | `splunk_handler.wait_until_empty` | دالة |
| `سبلونك_هاندلير_بيرفورم_يكسيت` | `splunk_handler.perform_exit` | دالة |
| `سبلونك_هاندلير_سبلونك_هاندلير` | `splunk_handler.SplunkHandler` | دالة |
| `سبلونك_هاندلير_سبلونك_هاندلير_أغلق` | `splunk_handler.SplunkHandler.close` | دالة |
| `سبلونك_هاندلير_سبلونك_هاندلير_اكتب_ديبوج_سجل` | `splunk_handler.SplunkHandler.write_debug_log` | دالة |
| `سبلونك_هاندلير_سبلونك_هاندلير_اكتب_سجل` | `splunk_handler.SplunkHandler.write_log` | دالة |
| `سبلونك_هاندلير_سبلونك_هاندلير_انتظار_ونتيل_يمبتي` | `splunk_handler.SplunkHandler.wait_until_empty` | دالة |
| `سبلونك_هاندلير_سبلونك_هاندلير_بدء_وركير_ثريد` | `splunk_handler.SplunkHandler.start_worker_thread` | دالة |
| `سبلونك_هاندلير_سبلونك_هاندلير_جيتسبلونكاتر` | `splunk_handler.SplunkHandler.getsplunkattr` | دالة |
| `سبلونك_هاندلير_سبلونك_هاندلير_شوتدون` | `splunk_handler.SplunkHandler.shutdown` | دالة |
| `سبلونك_هاندلير_سبلونك_هاندلير_فورك_فلوش` | `splunk_handler.SplunkHandler.force_flush` | دالة |
| `سبلونك_هاندلير_سبلونك_هاندلير_فورمات_ريكورد` | `splunk_handler.SplunkHandler.format_record` | دالة |
| `سبلونك_هاندلير_سبلونك_هاندلير_يمبتي_كويوي` | `splunk_handler.SplunkHandler.empty_queue` | دالة |
| `سبلونك_هاندلير_سبلونك_هاندلير_يميت` | `splunk_handler.SplunkHandler.emit` | دالة |
| `سبلونك_هاندلير_فورك_فلوش` | `splunk_handler.force_flush` | دالة |
| `سبلونك_هاندلير_افتراضي_QUEUE_SIZE` | `splunk_handler.DEFAULT_QUEUE_SIZE` | ثابت |
