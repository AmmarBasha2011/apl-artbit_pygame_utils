"""مولّد تلقائياً — مكتبة artbit_pygame_utils لـ APL.

مكتبة pygame_utils للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pygame_utils، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

ARTBIT_PYGAME_UTILS_FUNCS = {
    "بيجام_وتيلس_ابستاتس_اب_إحصاءات": "pygame_utils.appstats.AppStats",
    "بيجام_وتيلس_ابستاتس_اب_إحصاءات_جلب": "pygame_utils.appstats.AppStats.get",
    "بيجام_وتيلس_ابستاتس_اب_إحصاءات_عينة": "pygame_utils.appstats.AppStats.sample",
    "بيجام_وتيلس_ابستاتس_اب_حالة": "pygame_utils.appstats.AppStat",
    "بيجام_وتيلس_ابستاتس_اب_حالة_ريسيت": "pygame_utils.appstats.AppStat.reset",
    "بيجام_وتيلس_ابستاتس_اب_حالة_عينة": "pygame_utils.appstats.AppStat.sample",
    "بيجام_وتيلس_بول_وبجيكت_بول": "pygame_utils.pool.ObjectPool",
    "بيجام_وتيلس_بول_وبجيكت_بول_جلب": "pygame_utils.pool.ObjectPool.get",
    "بيجام_وتيلس_بول_وبجيكت_بول_ريتورن_وبجيكت": "pygame_utils.pool.ObjectPool.return_object",
    "بيجام_وتيلس_بول_وبجيكت_بول_ينيت": "pygame_utils.pool.ObjectPool.init",
    "بيجام_وتيلس_توين_توين": "pygame_utils.tween.Tween",
    "بيجام_وتيلس_توين_توين_إيقاف": "pygame_utils.tween.Tween.stop",
    "بيجام_وتيلس_توين_توين_باوس": "pygame_utils.tween.Tween.pause",
    "بيجام_وتيلس_توين_توين_بدء": "pygame_utils.tween.Tween.start",
    "بيجام_وتيلس_توين_توين_بروبس": "pygame_utils.tween.TweenProps",
    "بيجام_وتيلس_توين_توين_جمّع": "pygame_utils.tween.TweenGroup",
    "بيجام_وتيلس_توين_توين_جمّع_إيقاف": "pygame_utils.tween.TweenGroup.stop",
    "بيجام_وتيلس_توين_توين_جمّع_عند": "pygame_utils.tween.TweenGroup.on",
    "بيجام_وتيلس_توين_توين_حدّث": "pygame_utils.tween.Tween.update",
    "بيجام_وتيلس_توين_توين_دون": "pygame_utils.tween.Tween.done",
    "بيجام_وتيلس_توين_توين_ريستارت": "pygame_utils.tween.Tween.restart",
    "بيجام_وتيلس_توين_توين_ريسيت": "pygame_utils.tween.Tween.reset",
    "بيجام_وتيلس_توين_توين_عند": "pygame_utils.tween.Tween.on",
    "بيجام_وتيلس_توين_توين_فليب": "pygame_utils.tween.Tween.flip",
    "بيجام_وتيلس_توين_توين_كومبليت": "pygame_utils.tween.Tween.complete",
    "بيجام_وتيلس_توين_توين_وف": "pygame_utils.tween.Tween.off",
    "بيجام_وتيلس_توين_توين_ونباوس": "pygame_utils.tween.Tween.unpause",
    "بيجام_وتيلس_توين_توينس": "pygame_utils.tween.Tweens",
    "بيجام_وتيلس_توين_توينس_ألحق": "pygame_utils.tween.Tweens.append",
    "بيجام_وتيلس_توين_توينس_إيقاف": "pygame_utils.tween.Tweens.stop",
    "بيجام_وتيلس_توين_توينس_باوس": "pygame_utils.tween.Tweens.pause",
    "بيجام_وتيلس_توين_توينس_حدّث": "pygame_utils.tween.Tweens.update",
    "بيجام_وتيلس_توين_توينس_ريسيت": "pygame_utils.tween.Tweens.reset",
    "بيجام_وتيلس_توين_توينس_ونباوس": "pygame_utils.tween.Tweens.unpause",
    "بيجام_وتيلس_توين_جلب_توين": "pygame_utils.tween.get_tween",
    "بيجام_وتيلس_توين_ليرب": "pygame_utils.tween.lerp",
    "بيجام_وتيلس_توين_نو": "pygame_utils.tween.now",
    "بيجام_وتيلس_تيكستوريباكير_تيكستور_باكير": "pygame_utils.texturepacker.TexturePacker",
    "بيجام_وتيلس_تيكستوريباكير_تيكستور_باكير_جلب": "pygame_utils.texturepacker.TexturePacker.get",
    "بيجام_وتيلس_تيكستوريباكير_تيكستور_باكير_جلب_فراميس": "pygame_utils.texturepacker.TexturePacker.get_frames",
    "بيجام_وتيلس_تيمير_تيميد_كالباكس": "pygame_utils.timer.TimedCallbacks",
    "بيجام_وتيلس_تيمير_تيميد_كالباكس_ألحق": "pygame_utils.timer.TimedCallbacks.append",
    "بيجام_وتيلس_تيمير_تيميد_كالباكس_حدّث": "pygame_utils.timer.TimedCallbacks.update",
    "بيجام_وتيلس_تيمير_تيميد_كالباكس_شغّل_ينتيرفال": "pygame_utils.timer.TimedCallbacks.run_interval",
    "بيجام_وتيلس_تيمير_تيميد_كالباكس_ضبط_مهلة": "pygame_utils.timer.TimedCallbacks.set_timeout",
    "بيجام_وتيلس_تيمير_تيميد_كالباكس_ضبط_ينتيرفال": "pygame_utils.timer.TimedCallbacks.set_interval",
    "بيجام_وتيلس_تيمير_تيميد_كالباكس_كانسيل": "pygame_utils.timer.TimedCallbacks.cancel",
    "بيجام_وتيلس_تيمير_تيميد_كالباكس_كانسيل_مهلة": "pygame_utils.timer.TimedCallbacks.cancel_timeout",
    "بيجام_وتيلس_تيمير_تيميد_كالباكس_كانسيل_ينتيرفال": "pygame_utils.timer.TimedCallbacks.cancel_interval",
    "بيجام_وتيلس_تيمير_تيمير": "pygame_utils.timer.Timer",
    "بيجام_وتيلس_تيمير_تيمير_إيقاف": "pygame_utils.timer.Timer.stop",
    "بيجام_وتيلس_تيمير_تيمير_باوس": "pygame_utils.timer.Timer.pause",
    "بيجام_وتيلس_تيمير_تيمير_بدء": "pygame_utils.timer.Timer.start",
    "بيجام_وتيلس_تيمير_تيمير_حدّث": "pygame_utils.timer.Timer.update",
    "بيجام_وتيلس_تيمير_تيمير_ونباوس": "pygame_utils.timer.Timer.unpause",
    "بيجام_وتيلس_تيمير_جام_تيمير": "pygame_utils.timer.GameTimer",
    "بيجام_وتيلس_تيمير_جام_تيمير_حدّث": "pygame_utils.timer.GameTimer.update",
    "بيجام_وتيلس_تيمير_جام_تيمير_حدّث_وقت": "pygame_utils.timer.GameTimer.update_time",
    "بيجام_وتيلس_تيمير_جام_تيمير_ضبط_مهلة": "pygame_utils.timer.GameTimer.set_timeout",
    "بيجام_وتيلس_تيمير_جام_تيمير_ضبط_ينتيرفال": "pygame_utils.timer.GameTimer.set_interval",
    "بيجام_وتيلس_تيمير_جام_تيمير_فبس": "pygame_utils.timer.GameTimer.fps",
    "بيجام_وتيلس_تيمير_جام_تيمير_فرام": "pygame_utils.timer.GameTimer.frame",
    "بيجام_وتيلس_تيمير_جام_تيمير_فرق_وقت": "pygame_utils.timer.GameTimer.delta_time",
    "بيجام_وتيلس_تيمير_جام_تيمير_كانسيل_مهلة": "pygame_utils.timer.GameTimer.cancel_timeout",
    "بيجام_وتيلس_تيمير_جام_تيمير_كانسيل_ينتيرفال": "pygame_utils.timer.GameTimer.cancel_interval",
    "بيجام_وتيلس_تيمير_جام_تيمير_وقت": "pygame_utils.timer.GameTimer.time",
    "بيجام_وتيلس_ريجيستري_ريجيستري": "pygame_utils.registry.Registry",
    "بيجام_وتيلس_ريجيستري_ريجيستري_أدنى": "pygame_utils.registry.Registry.min",
    "بيجام_وتيلس_ريجيستري_ريجيستري_أغلق": "pygame_utils.registry.Registry.close",
    "بيجام_وتيلس_ريجيستري_ريجيستري_أقصى": "pygame_utils.registry.Registry.max",
    "بيجام_وتيلس_ريجيستري_ريجيستري_احذف": "pygame_utils.registry.Registry.delete",
    "بيجام_وتيلس_ريجيستري_ريجيستري_اقرأ": "pygame_utils.registry.Registry.read",
    "بيجام_وتيلس_ريجيستري_ريجيستري_اقرأ_دب": "pygame_utils.registry.Registry.read_db",
    "بيجام_وتيلس_ريجيستري_ريجيستري_اكتب": "pygame_utils.registry.Registry.write",
    "بيجام_وتيلس_ريجيستري_ريجيستري_اكتب_دب": "pygame_utils.registry.Registry.write_db",
    "بيجام_وتيلس_ريجيستري_ريجيستري_اكتب_لوكال": "pygame_utils.registry.Registry.write_local",
    "بيجام_وتيلس_ريجيستري_ريجيستري_جلب": "pygame_utils.registry.Registry.get",
    "بيجام_وتيلس_ريجيستري_ريجيستري_حمّل": "pygame_utils.registry.Registry.load",
    "بيجام_وتيلس_ريجيستري_ريجيستري_ديكريمينت": "pygame_utils.registry.Registry.decrement",
    "بيجام_وتيلس_ريجيستري_ريجيستري_ريسيت": "pygame_utils.registry.Registry.reset",
    "بيجام_وتيلس_ريجيستري_ريجيستري_ستور": "pygame_utils.registry.Registry.store",
    "بيجام_وتيلس_ريجيستري_ريجيستري_ضبط": "pygame_utils.registry.Registry.set",
    "بيجام_وتيلس_ريجيستري_ريجيستري_كويت": "pygame_utils.registry.Registry.quit",
    "بيجام_وتيلس_ريجيستري_ريجيستري_يتش": "pygame_utils.registry.Registry.each",
    "بيجام_وتيلس_ريجيستري_ريجيستري_ينكريمينت": "pygame_utils.registry.Registry.increment",
    "بيجام_وتيلس_ستوبواتش_ستوبواتش": "pygame_utils.stopwatch.Stopwatch",
    "بيجام_وتيلس_ستوبواتش_ستوبواتش_إحصاءات": "pygame_utils.stopwatch.Stopwatch.stats",
    "بيجام_وتيلس_ستوبواتش_ستوبواتش_إيقاف": "pygame_utils.stopwatch.Stopwatch.stop",
    "بيجام_وتيلس_ستوبواتش_ستوبواتش_بدء": "pygame_utils.stopwatch.Stopwatch.start",
    "بيجام_وتيلس_ستوبواتش_ستوبواتش_ريسيت": "pygame_utils.stopwatch.Stopwatch.reset",
    "بيجام_وتيلس_ستوبواتش_ستوبواتش_هل_رونينج": "pygame_utils.stopwatch.Stopwatch.is_running",
    "بيجام_وتيلس_ستوبواتش_ستوبواتش_هل_ستوبيد": "pygame_utils.stopwatch.Stopwatch.is_stopped",
    "بيجام_وتيلس_ستوبواتش_ستوبواتش_وقت": "pygame_utils.stopwatch.Stopwatch.time",
    "بيجام_وتيلس_ستوبواتش_سينجل_ستوبواتش": "pygame_utils.stopwatch.SingleStopwatch",
    "بيجام_وتيلس_ستوبواتش_سينجل_ستوبواتش_إيقاف": "pygame_utils.stopwatch.SingleStopwatch.stop",
    "بيجام_وتيلس_ستوبواتش_سينجل_ستوبواتش_بدء": "pygame_utils.stopwatch.SingleStopwatch.start",
    "بيجام_وتيلس_ستوبواتش_سينجل_ستوبواتش_ريسيت": "pygame_utils.stopwatch.SingleStopwatch.reset",
    "بيجام_وتيلس_ستوبواتش_سينجل_ستوبواتش_نو": "pygame_utils.stopwatch.SingleStopwatch.now",
    "بيجام_وتيلس_ستوبواتش_سينجل_ستوبواتش_هل_رونينج": "pygame_utils.stopwatch.SingleStopwatch.is_running",
    "بيجام_وتيلس_ستوبواتش_سينجل_ستوبواتش_هل_ستوبيد": "pygame_utils.stopwatch.SingleStopwatch.is_stopped",
    "بيجام_وتيلس_ستوبواتش_سينجل_ستوبواتش_وقت": "pygame_utils.stopwatch.SingleStopwatch.time",
    "بيجام_وتيلس_لوجير_لوجير": "pygame_utils.logger.Logger",
    "بيجام_وتيلس_لوجير_لوجير_ارجس_إلى_نص": "pygame_utils.logger.Logger.args_to_string",
    "بيجام_وتيلس_لوجير_لوجير_جلب_ليفيل": "pygame_utils.logger.Logger.get_level",
    "بيجام_وتيلس_لوجير_لوجير_خطأ": "pygame_utils.logger.Logger.error",
    "بيجام_وتيلس_لوجير_لوجير_ديبوج": "pygame_utils.logger.Logger.debug",
    "بيجام_وتيلس_لوجير_لوجير_ضبط_ليفيل": "pygame_utils.logger.Logger.set_level",
    "بيجام_وتيلس_لوجير_لوجير_معلومات": "pygame_utils.logger.Logger.info",
    "بيجام_وتيلس_لوجير_لوجير_وارنينج": "pygame_utils.logger.Logger.warning",
    "بيجام_وتيلس_يسينج_يسينج": "pygame_utils.easing.Easing",
    "بيجام_وتيلس_يسينج_يسينج_حدّث": "pygame_utils.easing.Easing.update",
    "بيجام_وتيلس_يسينج_يسينج_فونكتيونس": "pygame_utils.easing.EasingFunctions",
    "بيجام_وتيلس_يسينج_يسينج_فونكتيونس_لينير": "pygame_utils.easing.EasingFunctions.linear",
    "بيجام_وتيلس_يسينج_يسينج_فونكتيونس_يس_اوت_سيرك": "pygame_utils.easing.EasingFunctions.ease_out_circ",
    "بيجام_وتيلس_يسينج_يسينج_فونكتيونس_يس_اوت_سين": "pygame_utils.easing.EasingFunctions.ease_out_sine",
    "بيجام_وتيلس_يسينج_يسينج_فونكتيونس_يس_اوت_كواد": "pygame_utils.easing.EasingFunctions.ease_out_quad",
    "بيجام_وتيلس_يسينج_يسينج_فونكتيونس_يس_اوت_كوارت": "pygame_utils.easing.EasingFunctions.ease_out_quart",
    "بيجام_وتيلس_يسينج_يسينج_فونكتيونس_يس_اوت_كوبيك": "pygame_utils.easing.EasingFunctions.ease_out_cubic",
    "بيجام_وتيلس_يسينج_يسينج_فونكتيونس_يس_اوت_كوينت": "pygame_utils.easing.EasingFunctions.ease_out_quint",
    "بيجام_وتيلس_يسينج_يسينج_فونكتيونس_يس_اوت_يكسبو": "pygame_utils.easing.EasingFunctions.ease_out_expo",
    "بيجام_وتيلس_يسينج_يسينج_فونكتيونس_يس_اوت_يلاستيك": "pygame_utils.easing.EasingFunctions.ease_out_elastic",
    "بيجام_وتيلس_يسينج_يسينج_فونكتيونس_يس_ين_اوت_سيرك": "pygame_utils.easing.EasingFunctions.ease_in_out_circ",
    "بيجام_وتيلس_يسينج_يسينج_فونكتيونس_يس_ين_اوت_سين": "pygame_utils.easing.EasingFunctions.ease_in_out_sine",
    "بيجام_وتيلس_يسينج_يسينج_فونكتيونس_يس_ين_اوت_كواد": "pygame_utils.easing.EasingFunctions.ease_in_out_quad",
    "بيجام_وتيلس_يسينج_يسينج_فونكتيونس_يس_ين_اوت_كوارت": "pygame_utils.easing.EasingFunctions.ease_in_out_quart",
    "بيجام_وتيلس_يسينج_يسينج_فونكتيونس_يس_ين_اوت_كوبيك": "pygame_utils.easing.EasingFunctions.ease_in_out_cubic",
    "بيجام_وتيلس_يسينج_يسينج_فونكتيونس_يس_ين_اوت_كوينت": "pygame_utils.easing.EasingFunctions.ease_in_out_quint",
    "بيجام_وتيلس_يسينج_يسينج_فونكتيونس_يس_ين_اوت_يكسبو": "pygame_utils.easing.EasingFunctions.ease_in_out_expo",
    "بيجام_وتيلس_يسينج_يسينج_فونكتيونس_يس_ين_اوت_يلاستيك": "pygame_utils.easing.EasingFunctions.ease_in_out_elastic",
    "بيجام_وتيلس_يسينج_يسينج_فونكتيونس_يس_ين_سيرك": "pygame_utils.easing.EasingFunctions.ease_in_circ",
    "بيجام_وتيلس_يسينج_يسينج_فونكتيونس_يس_ين_سين": "pygame_utils.easing.EasingFunctions.ease_in_sine",
    "بيجام_وتيلس_يسينج_يسينج_فونكتيونس_يس_ين_كواد": "pygame_utils.easing.EasingFunctions.ease_in_quad",
    "بيجام_وتيلس_يسينج_يسينج_فونكتيونس_يس_ين_كوارت": "pygame_utils.easing.EasingFunctions.ease_in_quart",
    "بيجام_وتيلس_يسينج_يسينج_فونكتيونس_يس_ين_كوبيك": "pygame_utils.easing.EasingFunctions.ease_in_cubic",
    "بيجام_وتيلس_يسينج_يسينج_فونكتيونس_يس_ين_كوينت": "pygame_utils.easing.EasingFunctions.ease_in_quint",
    "بيجام_وتيلس_يسينج_يسينج_فونكتيونس_يس_ين_يكسبو": "pygame_utils.easing.EasingFunctions.ease_in_expo",
    "بيجام_وتيلس_يسينج_يسينج_فونكتيونس_يس_ين_يلاستيك": "pygame_utils.easing.EasingFunctions.ease_in_elastic",
    "بيجام_وتيلس_يسينج_يسينج_يس": "pygame_utils.easing.Easing.ease",
    "بيجام_وتيلس_يفينتس_رد_نداء_قائمة": "pygame_utils.events.CallbackList",
    "بيجام_وتيلس_يفينتس_رد_نداء_قائمة_فير": "pygame_utils.events.CallbackList.fire",
    "بيجام_وتيلس_يفينتس_يفينت": "pygame_utils.events.Event",
    "بيجام_وتيلس_يفينتس_يفينتس": "pygame_utils.events.Events",
    "بيجام_وتيلس_يفينتس_يفينتس_تريجير": "pygame_utils.events.Events.trigger",
    "بيجام_وتيلس_يفينتس_يفينتس_ريسيت": "pygame_utils.events.Events.reset",
    "بيجام_وتيلس_يفينتس_يفينتس_عند": "pygame_utils.events.Events.on",
    "بيجام_وتيلس_يفينتس_يفينتس_وف": "pygame_utils.events.Events.off",
    "بيجام_وتيلس_يفينتس_يفينتس_ونك": "pygame_utils.events.Events.once",
    "بيجام_وتيلس_يفينتس_يفينتس_يميت": "pygame_utils.events.Events.emit",
}

ARTBIT_PYGAME_UTILS_CONSTS = {
    "بيجام_وتيلس_تيكستوريباكير_HAS_بيجام": "pygame_utils.texturepacker.HAS_PYGAME",
    "بيجام_وتيلس_تيمير_HAS_بيجام": "pygame_utils.timer.HAS_PYGAME",
    "بيجام_وتيلس_ريجيستري_ريجيستري_ستشيما": "pygame_utils.registry.Registry.SCHEMA",
}

IMPORT_MODULES = ['pygame_utils', 'pygame_utils.appstats', 'pygame_utils.easing', 'pygame_utils.events', 'pygame_utils.logger', 'pygame_utils.pool', 'pygame_utils.registry', 'pygame_utils.stopwatch', 'pygame_utils.texturepacker', 'pygame_utils.timer', 'pygame_utils.tween']
IMPORT_CHECK = r"(?<![\w.])(?:pygame_utils)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

ARTBIT_PYGAME_UTILS_HELP = [
    "# artbit_pygame_utils - مكتبة pygame_utils للغة APL",
]

_ARTBIT_PYGAME_UTILS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _artbit_pygame_utils_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in ARTBIT_PYGAME_UTILS_CONSTS:
        return ARTBIT_PYGAME_UTILS_CONSTS[word]
    if word in ARTBIT_PYGAME_UTILS_FUNCS:
        return ARTBIT_PYGAME_UTILS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def ARTBIT_PYGAME_UTILS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _ARTBIT_PYGAME_UTILS_TOKEN.sub(_artbit_pygame_utils_replace, text)
