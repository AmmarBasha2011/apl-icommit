Last updated: 2026-12-08

# مكتبة icommit للغة APL

مكتبة app للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `app`.

## التثبيت

```
عمار مكتبة تحميل icommit
```

أو من داخل مشروعك:

```apl
استورد app
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `app`، فلازم تكون متسطبة:

```
pip install icommit
```

## الكلمات اللي بتضيفها

**29 عنصراً عربياً** (الدوال: 24، الثوابت: 5).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `اب_اب_جينيرات_كوميت_ميساج` | `app.app.generate_commit_message` | دالة |
| `اب_اب_شغّل` | `app.app.run` | دالة |
| `اب_اب_شغّل_كوماند` | `app.app.run_command` | دالة |
| `اب_اب_ينتيراكتيون_لوب` | `app.app.interaction_loop` | دالة |
| `اب_ابي_مفتاح_جلب_ابي_مفتاح` | `app.api_key.get_api_key` | دالة |
| `اب_ابي_مفتاح_ضبط_ابي_مفتاح` | `app.api_key.set_api_key` | دالة |
| `اب_جروق_ابي_مفتاح_جلب_ابي_مفتاح` | `app.groq_api_key.get_api_key` | دالة |
| `اب_جروق_ابي_مفتاح_ضبط_ابي_مفتاح` | `app.groq_api_key.set_api_key` | دالة |
| `اب_جروق_جينيراتور_جروق_جينيراتور` | `app.groq_generator.GroqGenerator` | دالة |
| `اب_جروق_جينيراتور_جروق_جينيراتور_جلب_مقطع_كونتينت` | `app.groq_generator.GroqGenerator.get_chunk_content` | دالة |
| `اب_جروق_جينيراتور_جروق_جينيراتور_جينيرات_كوميت_ميساج` | `app.groq_generator.GroqGenerator.generate_commit_message` | دالة |
| `اب_كلي_جلب_ستاجيد_ديف` | `app.cli.get_staged_diff` | دالة |
| `اب_كلي_جينيرات_كوميت_ميساج` | `app.cli.generate_commit_message` | دالة |
| `اب_كلي_مين` | `app.cli.main` | دالة |
| `اب_كوميت_مسج_كوميت_مسج` | `app.commit_msg.CommitMsg` | دالة |
| `اب_كوميت_مسج_كوميت_مسج_كلين_كوميت_ميساج` | `app.commit_msg.CommitMsg.clean_commit_message` | دالة |
| `اب_لم_LLM` | `app.llm.LLM` | دالة |
| `اب_لم_LLM_تدفق_برينت` | `app.llm.LLM.stream_print` | دالة |
| `اب_لم_LLM_جلب_مقطع_كونتينت` | `app.llm.LLM.get_chunk_content` | دالة |
| `اب_لم_LLM_جينيرات_كوميت_ميساج` | `app.llm.LLM.generate_commit_message` | دالة |
| `اب_ولاما_جينيراتور_ولاما_جينيراتور` | `app.ollama_generator.OllamaGenerator` | دالة |
| `اب_ولاما_جينيراتور_ولاما_جينيراتور_جلب_مقطع_كونتينت` | `app.ollama_generator.OllamaGenerator.get_chunk_content` | دالة |
| `اب_ولاما_جينيراتور_ولاما_جينيراتور_جينيرات_كوميت_ميساج` | `app.ollama_generator.OllamaGenerator.generate_commit_message` | دالة |
| `اب_ولاما_جينيراتور_ولاما_جينيراتور_ضبط_موديل` | `app.ollama_generator.OllamaGenerator.set_model` | دالة |
| `اب_ابي_مفتاح_إعداد_PATH` | `app.api_key.CONFIG_PATH` | ثابت |
| `اب_جروق_ابي_مفتاح_إعداد_PATH` | `app.groq_api_key.CONFIG_PATH` | ثابت |
| `اب_جروق_جينيراتور_كوميت_برومبت` | `app.groq_generator.COMMIT_PROMPT` | ثابت |
| `اب_سيستيم_برومبت_كوميت_برومبت` | `app.system_prompt.COMMIT_PROMPT` | ثابت |
| `اب_ولاما_جينيراتور_كوميت_برومبت` | `app.ollama_generator.COMMIT_PROMPT` | ثابت |
