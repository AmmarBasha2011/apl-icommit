"""مولّد تلقائياً — مكتبة icommit لـ APL.

مكتبة app للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية app، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

ICOMMIT_FUNCS = {
    "اب_اب_جينيرات_كوميت_ميساج": "app.app.generate_commit_message",
    "اب_اب_شغّل": "app.app.run",
    "اب_اب_شغّل_كوماند": "app.app.run_command",
    "اب_اب_ينتيراكتيون_لوب": "app.app.interaction_loop",
    "اب_ابي_مفتاح_جلب_ابي_مفتاح": "app.api_key.get_api_key",
    "اب_ابي_مفتاح_ضبط_ابي_مفتاح": "app.api_key.set_api_key",
    "اب_جروق_ابي_مفتاح_جلب_ابي_مفتاح": "app.groq_api_key.get_api_key",
    "اب_جروق_ابي_مفتاح_ضبط_ابي_مفتاح": "app.groq_api_key.set_api_key",
    "اب_جروق_جينيراتور_جروق_جينيراتور": "app.groq_generator.GroqGenerator",
    "اب_جروق_جينيراتور_جروق_جينيراتور_جلب_مقطع_كونتينت": "app.groq_generator.GroqGenerator.get_chunk_content",
    "اب_جروق_جينيراتور_جروق_جينيراتور_جينيرات_كوميت_ميساج": "app.groq_generator.GroqGenerator.generate_commit_message",
    "اب_كلي_جلب_ستاجيد_ديف": "app.cli.get_staged_diff",
    "اب_كلي_جينيرات_كوميت_ميساج": "app.cli.generate_commit_message",
    "اب_كلي_مين": "app.cli.main",
    "اب_كوميت_مسج_كوميت_مسج": "app.commit_msg.CommitMsg",
    "اب_كوميت_مسج_كوميت_مسج_كلين_كوميت_ميساج": "app.commit_msg.CommitMsg.clean_commit_message",
    "اب_لم_LLM": "app.llm.LLM",
    "اب_لم_LLM_تدفق_برينت": "app.llm.LLM.stream_print",
    "اب_لم_LLM_جلب_مقطع_كونتينت": "app.llm.LLM.get_chunk_content",
    "اب_لم_LLM_جينيرات_كوميت_ميساج": "app.llm.LLM.generate_commit_message",
    "اب_ولاما_جينيراتور_ولاما_جينيراتور": "app.ollama_generator.OllamaGenerator",
    "اب_ولاما_جينيراتور_ولاما_جينيراتور_جلب_مقطع_كونتينت": "app.ollama_generator.OllamaGenerator.get_chunk_content",
    "اب_ولاما_جينيراتور_ولاما_جينيراتور_جينيرات_كوميت_ميساج": "app.ollama_generator.OllamaGenerator.generate_commit_message",
    "اب_ولاما_جينيراتور_ولاما_جينيراتور_ضبط_موديل": "app.ollama_generator.OllamaGenerator.set_model",
}

ICOMMIT_CONSTS = {
    "اب_ابي_مفتاح_إعداد_PATH": "app.api_key.CONFIG_PATH",
    "اب_جروق_ابي_مفتاح_إعداد_PATH": "app.groq_api_key.CONFIG_PATH",
    "اب_جروق_جينيراتور_كوميت_برومبت": "app.groq_generator.COMMIT_PROMPT",
    "اب_سيستيم_برومبت_كوميت_برومبت": "app.system_prompt.COMMIT_PROMPT",
    "اب_ولاما_جينيراتور_كوميت_برومبت": "app.ollama_generator.COMMIT_PROMPT",
}

IMPORT_MODULES = ['app', 'app.api_key', 'app.app', 'app.cli', 'app.commit_msg', 'app.groq_api_key', 'app.groq_generator', 'app.llm', 'app.ollama_generator', 'app.system_prompt']
IMPORT_CHECK = r"(?<![\w.])(?:app)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

ICOMMIT_HELP = [
    "# icommit - مكتبة app للغة APL",
]

_ICOMMIT_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _icommit_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in ICOMMIT_CONSTS:
        return ICOMMIT_CONSTS[word]
    if word in ICOMMIT_FUNCS:
        return ICOMMIT_FUNCS[word] + (open_paren or "")
    return match.group(0)


def ICOMMIT_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _ICOMMIT_TOKEN.sub(_icommit_replace, text)
