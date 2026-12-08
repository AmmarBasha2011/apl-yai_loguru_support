"""مولّد تلقائياً — مكتبة yai_loguru_support لـ APL.

مكتبة yai_loguru_support للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية yai_loguru_support، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

YAI_LOGURU_SUPPORT_FUNCS = {
    "ي_لوجورو_سوبورت_أساس_أساس_سينك": "yai_loguru_support.base.BaseSink",
    "ي_لوجورو_سوبورت_أساس_أساس_سينك_إيقاف": "yai_loguru_support.base.BaseSink.stop",
    "ي_لوجورو_سوبورت_أساس_أساس_سينك_استارت": "yai_loguru_support.base.BaseSink.astart",
    "ي_لوجورو_سوبورت_أساس_أساس_سينك_استوب": "yai_loguru_support.base.BaseSink.astop",
    "ي_لوجورو_سوبورت_أساس_أساس_سينك_اكتب": "yai_loguru_support.base.BaseSink.write",
    "ي_لوجورو_سوبورت_أساس_أساس_سينك_جلب_ميتريكس": "yai_loguru_support.base.BaseSink.get_metrics",
    "ي_لوجورو_سوبورت_أساس_سينك_إعداد": "yai_loguru_support.base.SinkConfig",
    "ي_لوجورو_سوبورت_أساس_سينك_خطأ": "yai_loguru_support.base.SinkError",
    "ي_لوجورو_سوبورت_أساس_سينك_كونفيجوراتيون_خطأ": "yai_loguru_support.base.SinkConfigurationError",
    "ي_لوجورو_سوبورت_أساس_سينك_كونيكتيون_خطأ": "yai_loguru_support.base.SinkConnectionError",
    "ي_لوجورو_سوبورت_أساس_سينك_ميتريكس": "yai_loguru_support.base.SinkMetrics",
    "ي_لوجورو_سوبورت_أساس_سينك_ميتريكس_إلى_قاموس": "yai_loguru_support.base.SinkMetrics.to_dict",
    "ي_لوجورو_سوبورت_أساس_سينك_ميتريكس_ريسيت": "yai_loguru_support.base.SinkMetrics.reset",
    "ي_لوجورو_سوبورت_أساس_سينك_ميتريكس_ريكورد_سوكسيس": "yai_loguru_support.base.SinkMetrics.record_success",
    "ي_لوجورو_سوبورت_أساس_سينك_ميتريكس_ريكورد_فيلور": "yai_loguru_support.base.SinkMetrics.record_failure",
    "ي_لوجورو_سوبورت_أساس_سينك_ميتريكس_ريكورد_كونيكتيون_خطأ": "yai_loguru_support.base.SinkMetrics.record_connection_error",
    "ي_لوجورو_سوبورت_ستراتيجيس_ديريكتوري_ستراتيجيس_جد_بروجيكت_روت": "yai_loguru_support.strategies.directory_strategies.find_project_root",
    "ي_لوجورو_سوبورت_ستراتيجيس_ديريكتوري_ستراتيجيس_ديلي_ديريكتوري_ستراتيجي": "yai_loguru_support.strategies.directory_strategies.DailyDirectoryStrategy",
    "ي_لوجورو_سوبورت_ستراتيجيس_ديريكتوري_ستراتيجيس_ديلي_ديريكتوري_ستراتيجي_جلب_سجل_مسار": "yai_loguru_support.strategies.directory_strategies.DailyDirectoryStrategy.get_log_path",
    "ي_لوجورو_سوبورت_ستراتيجيس_ديريكتوري_ستراتيجيس_ديلي_ديريكتوري_ستراتيجي_جلب_ميتاداتا": "yai_loguru_support.strategies.directory_strategies.DailyDirectoryStrategy.get_metadata",
    "ي_لوجورو_سوبورت_ستراتيجيس_ديريكتوري_ستراتيجيس_سجل_مسار_ستراتيجي": "yai_loguru_support.strategies.directory_strategies.LogPathStrategy",
    "ي_لوجورو_سوبورت_ستراتيجيس_ديريكتوري_ستراتيجيس_سجل_مسار_ستراتيجي_جلب_سجل_مسار": "yai_loguru_support.strategies.directory_strategies.LogPathStrategy.get_log_path",
    "ي_لوجورو_سوبورت_ستراتيجيس_ديريكتوري_ستراتيجيس_سجل_مسار_ستراتيجي_جلب_ميتاداتا": "yai_loguru_support.strategies.directory_strategies.LogPathStrategy.get_metadata",
    "ي_لوجورو_سوبورت_ستراتيجيس_ديريكتوري_ستراتيجيس_سيمبل_ملف_ستراتيجي": "yai_loguru_support.strategies.directory_strategies.SimpleFileStrategy",
    "ي_لوجورو_سوبورت_ستراتيجيس_ديريكتوري_ستراتيجيس_سيمبل_ملف_ستراتيجي_جلب_سجل_مسار": "yai_loguru_support.strategies.directory_strategies.SimpleFileStrategy.get_log_path",
    "ي_لوجورو_سوبورت_ستراتيجيس_ديريكتوري_ستراتيجيس_سيمبل_ملف_ستراتيجي_جلب_ميتاداتا": "yai_loguru_support.strategies.directory_strategies.SimpleFileStrategy.get_metadata",
    "ي_لوجورو_سوبورت_ستراتيجيس_ديريكتوري_ستراتيجيس_هاورلي_ديريكتوري_ستراتيجي": "yai_loguru_support.strategies.directory_strategies.HourlyDirectoryStrategy",
    "ي_لوجورو_سوبورت_ستراتيجيس_ديريكتوري_ستراتيجيس_هاورلي_ديريكتوري_ستراتيجي_جلب_سجل_مسار": "yai_loguru_support.strategies.directory_strategies.HourlyDirectoryStrategy.get_log_path",
    "ي_لوجورو_سوبورت_ستراتيجيس_ديريكتوري_ستراتيجيس_هاورلي_ديريكتوري_ستراتيجي_جلب_ميتاداتا": "yai_loguru_support.strategies.directory_strategies.HourlyDirectoryStrategy.get_metadata",
    "ي_لوجورو_سوبورت_ستراتيجيس_ديريكتوري_ستراتيجيس_ينسور_ديريكتوري": "yai_loguru_support.strategies.directory_strategies.ensure_directory",
    "ي_لوجورو_سوبورت_مونيتورينج_اليرت_تشانيل": "yai_loguru_support.monitoring.AlertChannel",
    "ي_لوجورو_سوبورت_مونيتورينج_اليرت_تشانيل_سيند_اليرت": "yai_loguru_support.monitoring.AlertChannel.send_alert",
    "ي_لوجورو_سوبورت_مونيتورينج_اليرت_رول": "yai_loguru_support.monitoring.AlertRule",
    "ي_لوجورو_سوبورت_مونيتورينج_اليرت_ليفيل": "yai_loguru_support.monitoring.AlertLevel",
    "ي_لوجورو_سوبورت_مونيتورينج_جلب_جلوبال_مونيتور": "yai_loguru_support.monitoring.get_global_monitor",
    "ي_لوجورو_سوبورت_مونيتورينج_سجل_اليرت_تشانيل": "yai_loguru_support.monitoring.LogAlertChannel",
    "ي_لوجورو_سوبورت_مونيتورينج_سجل_اليرت_تشانيل_سيند_اليرت": "yai_loguru_support.monitoring.LogAlertChannel.send_alert",
    "ي_لوجورو_سوبورت_مونيتورينج_سيتوب_مونيتورينج": "yai_loguru_support.monitoring.setup_monitoring",
    "ي_لوجورو_سوبورت_مونيتورينج_سينك_مونيتور": "yai_loguru_support.monitoring.SinkMonitor",
    "ي_لوجورو_سوبورت_مونيتورينج_سينك_مونيتور_أضف_اليرت_تشانيل": "yai_loguru_support.monitoring.SinkMonitor.add_alert_channel",
    "ي_لوجورو_سوبورت_مونيتورينج_سينك_مونيتور_أضف_اليرت_رول": "yai_loguru_support.monitoring.SinkMonitor.add_alert_rule",
    "ي_لوجورو_سوبورت_مونيتورينج_سينك_مونيتور_أضف_سينك": "yai_loguru_support.monitoring.SinkMonitor.add_sink",
    "ي_لوجورو_سوبورت_مونيتورينج_سينك_مونيتور_إيقاف_مونيتورينج": "yai_loguru_support.monitoring.SinkMonitor.stop_monitoring",
    "ي_لوجورو_سوبورت_مونيتورينج_سينك_مونيتور_احذف_سينك": "yai_loguru_support.monitoring.SinkMonitor.remove_sink",
    "ي_لوجورو_سوبورت_مونيتورينج_سينك_مونيتور_بدء_مونيتورينج": "yai_loguru_support.monitoring.SinkMonitor.start_monitoring",
    "ي_لوجورو_سوبورت_مونيتورينج_سينك_مونيتور_جلب_داشبورد_بيانات": "yai_loguru_support.monitoring.SinkMonitor.get_dashboard_data",
    "ي_لوجورو_سوبورت_مونيتورينج_سينك_مونيتور_يكسبورت_ميتريكس": "yai_loguru_support.monitoring.SinkMonitor.export_metrics",
    "ي_لوجورو_سوبورت_مونيتورينج_كونسول_اليرت_تشانيل": "yai_loguru_support.monitoring.ConsoleAlertChannel",
    "ي_لوجورو_سوبورت_مونيتورينج_كونسول_اليرت_تشانيل_سيند_اليرت": "yai_loguru_support.monitoring.ConsoleAlertChannel.send_alert",
    "ي_لوجورو_سوبورت_مونيتورينج_ويبهوك_اليرت_تشانيل": "yai_loguru_support.monitoring.WebhookAlertChannel",
    "ي_لوجورو_سوبورت_مونيتورينج_ويبهوك_اليرت_تشانيل_سيند_اليرت": "yai_loguru_support.monitoring.WebhookAlertChannel.send_alert",
    "ي_لوجورو_سوبورت_وتيلس_إنشاء_برودوكتيون_سيتوب": "yai_loguru_support.utils.create_production_setup",
    "ي_لوجورو_سوبورت_وتيلس_جراسيفول_شوتدون": "yai_loguru_support.utils.GracefulShutdown",
    "ي_لوجورو_سوبورت_وتيلس_جراسيفول_شوتدون_ريجيستير_رد_نداء": "yai_loguru_support.utils.GracefulShutdown.register_callback",
    "ي_لوجورو_سوبورت_وتيلس_جراسيفول_شوتدون_ريجيستير_سينك": "yai_loguru_support.utils.GracefulShutdown.register_sink",
    "ي_لوجورو_سوبورت_وتيلس_جراسيفول_شوتدون_سيتوب_اتيكسيت": "yai_loguru_support.utils.GracefulShutdown.setup_atexit",
    "ي_لوجورو_سوبورت_وتيلس_جراسيفول_شوتدون_سيتوب_دجانجو": "yai_loguru_support.utils.GracefulShutdown.setup_django",
    "ي_لوجورو_سوبورت_وتيلس_جراسيفول_شوتدون_سيتوب_سيجنال_هاندليرس": "yai_loguru_support.utils.GracefulShutdown.setup_signal_handlers",
    "ي_لوجورو_سوبورت_وتيلس_جراسيفول_شوتدون_سيتوب_فاستابي": "yai_loguru_support.utils.GracefulShutdown.setup_fastapi",
    "ي_لوجورو_سوبورت_وتيلس_جراسيفول_شوتدون_سيتوب_فلاسك": "yai_loguru_support.utils.GracefulShutdown.setup_flask",
    "ي_لوجورو_سوبورت_وتيلس_جراسيفول_شوتدون_شوتدون_كل": "yai_loguru_support.utils.GracefulShutdown.shutdown_all",
    "ي_لوجورو_سوبورت_وتيلس_جراسيفول_شوتدون_ونريجيستير_سينك": "yai_loguru_support.utils.GracefulShutdown.unregister_sink",
    "ي_لوجورو_سوبورت_وتيلس_ريجيستير_سينك_فور_شوتدون": "yai_loguru_support.utils.register_sink_for_shutdown",
    "ي_لوجورو_سوبورت_وتيلس_سيتوب_جراسيفول_شوتدون": "yai_loguru_support.utils.setup_graceful_shutdown",
    "ي_لوجورو_سوبورت_وتيلس_ماناجيد_سينك": "yai_loguru_support.utils.managed_sink",
    "ي_لوجورو_سوبورت_ونيفيد_إعداد_جلب_لوجير_ميتاداتا": "yai_loguru_support.unified_config.get_logger_metadata",
    "ي_لوجورو_سوبورت_ونيفيد_إعداد_سيتوب_برود_تسجيل": "yai_loguru_support.unified_config.setup_prod_logging",
    "ي_لوجورو_سوبورت_ونيفيد_إعداد_سيتوب_تسجيل": "yai_loguru_support.unified_config.setup_logging",
    "ي_لوجورو_سوبورت_ونيفيد_إعداد_سيتوب_ديف_تسجيل": "yai_loguru_support.unified_config.setup_dev_logging",
    "ي_لوجورو_سوبورت_ونيفيد_إعداد_سيتوب_كونسول_فقط_تسجيل": "yai_loguru_support.unified_config.setup_console_only_logging",
}

YAI_LOGURU_SUPPORT_CONSTS = {
}

IMPORT_MODULES = ['yai_loguru_support', 'yai_loguru_support.base', 'yai_loguru_support.monitoring', 'yai_loguru_support.strategies.directory_strategies', 'yai_loguru_support.unified_config', 'yai_loguru_support.utils']
IMPORT_CHECK = r"(?<![\w.])(?:yai_loguru_support)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

YAI_LOGURU_SUPPORT_HELP = [
    "# yai_loguru_support - مكتبة yai_loguru_support للغة APL",
]

_YAI_LOGURU_SUPPORT_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _yai_loguru_support_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in YAI_LOGURU_SUPPORT_CONSTS:
        return YAI_LOGURU_SUPPORT_CONSTS[word]
    if word in YAI_LOGURU_SUPPORT_FUNCS:
        return YAI_LOGURU_SUPPORT_FUNCS[word] + (open_paren or "")
    return match.group(0)


def YAI_LOGURU_SUPPORT_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _YAI_LOGURU_SUPPORT_TOKEN.sub(_yai_loguru_support_replace, text)
