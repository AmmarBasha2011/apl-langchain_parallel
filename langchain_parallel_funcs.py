"""مولّد تلقائياً — مكتبة langchain_parallel لـ APL.

مكتبة langchain_parallel للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية langchain_parallel، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

LANGCHAIN_PARALLEL_FUNCS = {
    "مكتبة_تاسكس_باراليل_تاسك_جمّع": "langchain_parallel.tasks.ParallelTaskGroup",
    "مكتبة_تاسكس_باراليل_تاسك_جمّع_ارون": "langchain_parallel.tasks.ParallelTaskGroup.arun",
    "مكتبة_تاسكس_باراليل_تاسك_جمّع_شغّل": "langchain_parallel.tasks.ParallelTaskGroup.run",
    "مكتبة_تاسكس_باراليل_تاسك_جمّع_موديل_بوست_ينيت": "langchain_parallel.tasks.ParallelTaskGroup.model_post_init",
    "مكتبة_تاسكس_باراليل_تاسك_شغّل_تول": "langchain_parallel.tasks.ParallelTaskRunTool",
    "مكتبة_تاسكس_باراليل_تاسك_شغّل_تول_موديل_بوست_ينيت": "langchain_parallel.tasks.ParallelTaskRunTool.model_post_init",
    "مكتبة_تاسكس_باراليل_تاسك_شغّل_ينبوت": "langchain_parallel.tasks.ParallelTaskRunInput",
    "مكتبة_تاسكس_باراليل_ديب_ريسيرتش": "langchain_parallel.tasks.ParallelDeepResearch",
    "مكتبة_تاسكس_باراليل_ديب_ريسيرتش_ينفوك": "langchain_parallel.tasks.ParallelDeepResearch.ainvoke",
    "مكتبة_تاسكس_باراليل_ديب_ريسيرتش_ينفوك_2": "langchain_parallel.tasks.ParallelDeepResearch.invoke",
    "مكتبة_تاسكس_باراليل_ينريتشمينت": "langchain_parallel.tasks.ParallelEnrichment",
    "مكتبة_تاسكس_باراليل_ينريتشمينت_ينفوك": "langchain_parallel.tasks.ParallelEnrichment.ainvoke",
    "مكتبة_تاسكس_باراليل_ينريتشمينت_ينفوك_2": "langchain_parallel.tasks.ParallelEnrichment.invoke",
    "مكتبة_تاسكس_بارس_باسيس": "langchain_parallel.tasks.parse_basis",
    "مكتبة_تاسكس_بويلد_تاسك_سبيك": "langchain_parallel.tasks.build_task_spec",
    "مكتبة_تاسكس_فيريفي_ويبهوك": "langchain_parallel.tasks.verify_webhook",
    "مكتبة_تاسكس_مكب_سيرفير": "langchain_parallel.tasks.McpServer",
    "مكتبة_تاسكس_مكب_سيرفير_إلى_سدك": "langchain_parallel.tasks.McpServer.to_sdk",
    "مكتبة_تشات_موديلس_تشات_باراليل_ويب": "langchain_parallel.chat_models.ChatParallelWeb",
    "مكتبة_تشات_موديلس_تشات_باراليل_ويب_جلب_لك_ناميسباك": "langchain_parallel.chat_models.ChatParallelWeb.get_lc_namespace",
    "مكتبة_تشات_موديلس_تشات_باراليل_ويب_فاليدات_ينفيرونمينت": "langchain_parallel.chat_models.ChatParallelWeb.validate_environment",
    "مكتبة_تشات_موديلس_تشات_باراليل_ويب_موديل_بوست_ينيت": "langchain_parallel.chat_models.ChatParallelWeb.model_post_init",
    "مكتبة_تشات_موديلس_تشات_باراليل_ويب_هل_لك_سيرياليزابل": "langchain_parallel.chat_models.ChatParallelWeb.is_lc_serializable",
    "مكتبة_تشات_موديلس_تشات_باراليل_ويب_ويث_ستروكتوريد_اوتبوت": "langchain_parallel.chat_models.ChatParallelWeb.with_structured_output",
    "مكتبة_ريتريفيرس_باراليل_سيرتش_ريتريفير": "langchain_parallel.retrievers.ParallelSearchRetriever",
    "مكتبة_ريتريفيرس_باراليل_سيرتش_ريتريفير_موديل_بوست_ينيت": "langchain_parallel.retrievers.ParallelSearchRetriever.model_post_init",
    "مكتبة_سيرتش_تول_باراليل_ويب_سيرتش_تول": "langchain_parallel.search_tool.ParallelWebSearchTool",
    "مكتبة_سيرتش_تول_باراليل_ويب_سيرتش_تول_فاليدات_ينفيرونمينت": "langchain_parallel.search_tool.ParallelWebSearchTool.validate_environment",
    "مكتبة_سيرتش_تول_باراليل_ويب_سيرتش_تول_موديل_بوست_ينيت": "langchain_parallel.search_tool.ParallelWebSearchTool.model_post_init",
    "مكتبة_سيرتش_تول_باراليل_ويب_سيرتش_ينبوت": "langchain_parallel.search_tool.ParallelWebSearchInput",
    "مكتبة_فيندال_باراليل_جد_كل_تول": "langchain_parallel.findall.ParallelFindAllTool",
    "مكتبة_فيندال_باراليل_جد_كل_تول_اكانسيل": "langchain_parallel.findall.ParallelFindAllTool.acancel",
    "مكتبة_فيندال_باراليل_جد_كل_تول_كانسيل": "langchain_parallel.findall.ParallelFindAllTool.cancel",
    "مكتبة_فيندال_باراليل_جد_كل_تول_موديل_بوست_ينيت": "langchain_parallel.findall.ParallelFindAllTool.model_post_init",
    "مكتبة_فيندال_باراليل_جد_كل_ينبوت": "langchain_parallel.findall.ParallelFindAllInput",
    "مكتبة_فيندال_جد_كل_استثناء_ينتري": "langchain_parallel.findall.FindAllExcludeEntry",
    "مكتبة_فيندال_جد_كل_استثناء_ينتري_إلى_سدك": "langchain_parallel.findall.FindAllExcludeEntry.to_sdk",
    "مكتبة_فيندال_جد_كل_طابق_شرط": "langchain_parallel.findall.FindAllMatchCondition",
    "مكتبة_فيندال_جد_كل_طابق_شرط_إلى_سدك": "langchain_parallel.findall.FindAllMatchCondition.to_sdk",
    "مكتبة_فيندال_جد_كل_ويبهوك": "langchain_parallel.findall.FindAllWebhook",
    "مكتبة_فيندال_جد_كل_ويبهوك_إلى_سدك": "langchain_parallel.findall.FindAllWebhook.to_sdk",
    "مكتبة_مونيتورس_باراليل_مونيتور": "langchain_parallel.monitors.ParallelMonitor",
    "مكتبة_مونيتورس_باراليل_مونيتور_إنشاء": "langchain_parallel.monitors.ParallelMonitor.create",
    "مكتبة_مونيتورس_باراليل_مونيتور_اجيت_يفينت_جمّع": "langchain_parallel.monitors.ParallelMonitor.aget_event_group",
    "مكتبة_مونيتورس_باراليل_مونيتور_احذف": "langchain_parallel.monitors.ParallelMonitor.delete",
    "مكتبة_مونيتورس_باراليل_مونيتور_اديليت": "langchain_parallel.monitors.ParallelMonitor.adelete",
    "مكتبة_مونيتورس_باراليل_مونيتور_اريتريف": "langchain_parallel.monitors.ParallelMonitor.aretrieve",
    "مكتبة_مونيتورس_باراليل_مونيتور_اسيمولات_يفينت": "langchain_parallel.monitors.ParallelMonitor.asimulate_event",
    "مكتبة_مونيتورس_باراليل_مونيتور_اكريت": "langchain_parallel.monitors.ParallelMonitor.acreate",
    "مكتبة_مونيتورس_باراليل_مونيتور_اليست": "langchain_parallel.monitors.ParallelMonitor.alist",
    "مكتبة_مونيتورس_باراليل_مونيتور_اليست_يفينتس": "langchain_parallel.monitors.ParallelMonitor.alist_events",
    "مكتبة_مونيتورس_باراليل_مونيتور_جلب_يفينت_جمّع": "langchain_parallel.monitors.ParallelMonitor.get_event_group",
    "مكتبة_مونيتورس_باراليل_مونيتور_ريتريف": "langchain_parallel.monitors.ParallelMonitor.retrieve",
    "مكتبة_مونيتورس_باراليل_مونيتور_سيمولات_يفينت": "langchain_parallel.monitors.ParallelMonitor.simulate_event",
    "مكتبة_مونيتورس_باراليل_مونيتور_قائمة": "langchain_parallel.monitors.ParallelMonitor.list",
    "مكتبة_مونيتورس_باراليل_مونيتور_قائمة_يفينتس": "langchain_parallel.monitors.ParallelMonitor.list_events",
    "مكتبة_مونيتورس_باراليل_مونيتور_موديل_بوست_ينيت": "langchain_parallel.monitors.ParallelMonitor.model_post_init",
    "مكتبة_مونيتورس_مونيتور_ويبهوك": "langchain_parallel.monitors.MonitorWebhook",
    "مكتبة_مونيتورس_مونيتور_ويبهوك_إلى_سدك": "langchain_parallel.monitors.MonitorWebhook.to_sdk",
    "مكتبة_يكستراكت_تول_باراليل_يكستراكت_تول": "langchain_parallel.extract_tool.ParallelExtractTool",
    "مكتبة_يكستراكت_تول_باراليل_يكستراكت_تول_فاليدات_ينفيرونمينت": "langchain_parallel.extract_tool.ParallelExtractTool.validate_environment",
    "مكتبة_يكستراكت_تول_باراليل_يكستراكت_تول_موديل_بوست_ينيت": "langchain_parallel.extract_tool.ParallelExtractTool.model_post_init",
    "مكتبة_يكستراكت_تول_باراليل_يكستراكت_ينبوت": "langchain_parallel.extract_tool.ParallelExtractInput",
}

LANGCHAIN_PARALLEL_CONSTS = {
}

IMPORT_MODULES = ['langchain_parallel', 'langchain_parallel.chat_models', 'langchain_parallel.extract_tool', 'langchain_parallel.findall', 'langchain_parallel.monitors', 'langchain_parallel.retrievers', 'langchain_parallel.search_tool', 'langchain_parallel.tasks']
IMPORT_CHECK = r"(?<![\w.])(?:langchain_parallel)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

LANGCHAIN_PARALLEL_HELP = [
    "# langchain_parallel - مكتبة langchain_parallel للغة APL",
]

_LANGCHAIN_PARALLEL_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _langchain_parallel_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in LANGCHAIN_PARALLEL_CONSTS:
        return LANGCHAIN_PARALLEL_CONSTS[word]
    if word in LANGCHAIN_PARALLEL_FUNCS:
        return LANGCHAIN_PARALLEL_FUNCS[word] + (open_paren or "")
    return match.group(0)


def LANGCHAIN_PARALLEL_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _LANGCHAIN_PARALLEL_TOKEN.sub(_langchain_parallel_replace, text)
