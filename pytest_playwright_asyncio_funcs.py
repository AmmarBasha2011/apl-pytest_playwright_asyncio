"""مولّد تلقائياً — مكتبة pytest_playwright_asyncio لـ APL.

مكتبة pytest_playwright_asyncio للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pytest_playwright_asyncio، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PYTEST_PLAYWRIGHT_ASYNCIO_FUNCS = {
    "مكتبة_بيتيست_بليوريغت_إنشاء_كونتيكست_رد_نداء": "pytest_playwright_asyncio.pytest_playwright.CreateContextCallback",
    "مكتبة_بيتيست_بليوريغت_ارتيفاكتس_ريكوردير": "pytest_playwright_asyncio.pytest_playwright.ArtifactsRecorder",
    "مكتبة_بيتيست_بليوريغت_ارتيفاكتس_ريكوردير_إيقاف_ابي_ريكويست_تراسينج": "pytest_playwright_asyncio.pytest_playwright.ArtifactsRecorder.stop_api_request_tracing",
    "مكتبة_بيتيست_بليوريغت_ارتيفاكتس_ريكوردير_بدء_ابي_ريكويست_تراسينج": "pytest_playwright_asyncio.pytest_playwright.ArtifactsRecorder.start_api_request_tracing",
    "مكتبة_بيتيست_بليوريغت_ارتيفاكتس_ريكوردير_ديد_فينيش_تيست": "pytest_playwright_asyncio.pytest_playwright.ArtifactsRecorder.did_finish_test",
    "مكتبة_بيتيست_بليوريغت_ارتيفاكتس_ريكوردير_عند_ديد_إنشاء_بروسير_كونتيكست": "pytest_playwright_asyncio.pytest_playwright.ArtifactsRecorder.on_did_create_browser_context",
    "مكتبة_بيتيست_بليوريغت_ارتيفاكتس_ريكوردير_عند_ويل_أغلق_بروسير_كونتيكست": "pytest_playwright_asyncio.pytest_playwright.ArtifactsRecorder.on_will_close_browser_context",
    "مكتبة_بيتيست_بليوريغت_ارتيفاكتس_ريكوردير_عند_ويل_ديسبوس_ابي_ريكويست_كونتيكست": "pytest_playwright_asyncio.pytest_playwright.ArtifactsRecorder.on_will_dispose_api_request_context",
    "مكتبة_بيتيست_بليوريغت_ارتيفاكتس_ريكوردير_كوليكت_فيديوس": "pytest_playwright_asyncio.pytest_playwright.ArtifactsRecorder.collect_videos",
    "مكتبة_بيتيست_بليوريغت_بيتيست_ادوبتيون": "pytest_playwright_asyncio.pytest_playwright.pytest_addoption",
    "مكتبة_بيتيست_بليوريغت_بيتيست_جينيرات_تيستس": "pytest_playwright_asyncio.pytest_playwright.pytest_generate_tests",
    "مكتبة_بيتيست_بليوريغت_بيتيست_حمّل_ينيتيال_كونفتيستس": "pytest_playwright_asyncio.pytest_playwright.pytest_load_initial_conftests",
    "مكتبة_بيتيست_بليوريغت_بيتيست_رونتيست_استدعاء": "pytest_playwright_asyncio.pytest_playwright.pytest_runtest_call",
    "مكتبة_بيتيست_بليوريغت_بيتيست_رونتيست_سيتوب": "pytest_playwright_asyncio.pytest_playwright.pytest_runtest_setup",
    "مكتبة_بيتيست_بليوريغت_بيتيست_رونتيست_ماكيريبورت": "pytest_playwright_asyncio.pytest_playwright.pytest_runtest_makereport",
    "مكتبة_بيتيست_بليوريغت_بيتيست_كونفيجور": "pytest_playwright_asyncio.pytest_playwright.pytest_configure",
}

PYTEST_PLAYWRIGHT_ASYNCIO_CONSTS = {
    "مكتبة_بيتيست_بليوريغت_PW_SYNC_كانونيكال_NAME": "pytest_playwright_asyncio.pytest_playwright.PW_SYNC_CANONICAL_NAME",
    "مكتبة_بيتيست_بليوريغت_بلوجين_ينكومباتيبل_ميساج": "pytest_playwright_asyncio.pytest_playwright.PLUGIN_INCOMPATIBLE_MESSAGE",
    "مكتبة_بيتيست_بليوريغت_فسكود_بيثون_يكستينسيون_ID": "pytest_playwright_asyncio.pytest_playwright.VSCODE_PYTHON_EXTENSION_ID",
}

IMPORT_MODULES = ['pytest_playwright_asyncio', 'pytest_playwright_asyncio.pytest_playwright']
IMPORT_CHECK = r"(?<![\w.])(?:pytest_playwright_asyncio)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PYTEST_PLAYWRIGHT_ASYNCIO_HELP = [
    "# pytest_playwright_asyncio - مكتبة pytest_playwright_asyncio للغة APL",
]

_PYTEST_PLAYWRIGHT_ASYNCIO_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pytest_playwright_asyncio_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PYTEST_PLAYWRIGHT_ASYNCIO_CONSTS:
        return PYTEST_PLAYWRIGHT_ASYNCIO_CONSTS[word]
    if word in PYTEST_PLAYWRIGHT_ASYNCIO_FUNCS:
        return PYTEST_PLAYWRIGHT_ASYNCIO_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PYTEST_PLAYWRIGHT_ASYNCIO_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PYTEST_PLAYWRIGHT_ASYNCIO_TOKEN.sub(_pytest_playwright_asyncio_replace, text)
