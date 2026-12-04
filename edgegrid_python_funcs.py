"""مولّد تلقائياً — مكتبة edgegrid_python لـ APL.

مكتبة akamai للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية akamai، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

EDGEGRID_PYTHON_FUNCS = {
    "اكامي_يدجيجريد_يدجيجريد_أساس_64_شا_256": "akamai.edgegrid.edgegrid.base64_sha256",
    "اكامي_يدجيجريد_يدجيجريد_أساس_64_هماك_شا_256": "akamai.edgegrid.edgegrid.base64_hmac_sha256",
    "اكامي_يدجيجريد_يدجيجريد_اقرأ_بودي_كونتينت": "akamai.edgegrid.edgegrid.read_body_content",
    "اكامي_يدجيجريد_يدجيجريد_اقرأ_تدفق_اند_ريويند": "akamai.edgegrid.edgegrid.read_stream_and_rewind",
    "اكامي_يدجيجريد_يدجيجريد_جديد_نونك": "akamai.edgegrid.edgegrid.new_nonce",
    "اكامي_يدجيجريد_يدجيجريد_ديتيرمين_بودي_طول": "akamai.edgegrid.edgegrid.determine_body_len",
    "اكامي_يدجيجريد_يدجيجريد_يج_تيميستامب": "akamai.edgegrid.edgegrid.eg_timestamp",
    "اكامي_يدجيجريد_يدجيجريد_يدج_جريد_اوث": "akamai.edgegrid.edgegrid.EdgeGridAuth",
    "اكامي_يدجيجريد_يدجيجريد_يدج_جريد_اوث_فروم_يدجيرك": "akamai.edgegrid.edgegrid.EdgeGridAuth.from_edgerc",
    "اكامي_يدجيجريد_يدجيجريد_يدج_جريد_اوث_هاندل_ريديريكت": "akamai.edgegrid.edgegrid.EdgeGridAuth.handle_redirect",
    "اكامي_يدجيجريد_يدجيجريد_يدج_جريد_اوث_هيديرس": "akamai.edgegrid.edgegrid.EdgeGridAuthHeaders",
    "اكامي_يدجيجريد_يدجيجريد_يدج_جريد_اوث_هيديرس_جلب_هيدير_فيرسيونس": "akamai.edgegrid.edgegrid.EdgeGridAuthHeaders.get_header_versions",
    "اكامي_يدجيجريد_يدجيجريد_يدج_جريد_اوث_هيديرس_سيجن_ريكويست": "akamai.edgegrid.edgegrid.EdgeGridAuthHeaders.sign_request",
    "اكامي_يدجيجريد_يدجيجريد_يدج_جريد_اوث_هيديرس_كانونيكاليز_هيديرس": "akamai.edgegrid.edgegrid.EdgeGridAuthHeaders.canonicalize_headers",
    "اكامي_يدجيجريد_يدجيجريد_يدج_جريد_اوث_هيديرس_ماك_اوث_هيدير": "akamai.edgegrid.edgegrid.EdgeGridAuthHeaders.make_auth_header",
    "اكامي_يدجيجريد_يدجيجريد_يدج_جريد_اوث_هيديرس_ماك_بيانات_إلى_سيجن": "akamai.edgegrid.edgegrid.EdgeGridAuthHeaders.make_data_to_sign",
    "اكامي_يدجيجريد_يدجيجريد_يدج_جريد_اوث_هيديرس_ماك_سيجنينج_مفتاح": "akamai.edgegrid.edgegrid.EdgeGridAuthHeaders.make_signing_key",
    "اكامي_يدجيجريد_يدجيجريد_يدج_جريد_اوث_هيديرس_ماك_كونتينت_هاش": "akamai.edgegrid.edgegrid.EdgeGridAuthHeaders.make_content_hash",
    "اكامي_يدجيجريد_يدجيرك_يدج_رك": "akamai.edgegrid.edgerc.EdgeRc",
    "اكامي_يدجيجريد_يدجيرك_يدج_رك_جيتليست": "akamai.edgegrid.edgerc.EdgeRc.getlist",
    "اكامي_يدجيجريد_يدجيرك_يدج_رك_وبتيونكسفورم": "akamai.edgegrid.edgerc.EdgeRc.optionxform",
}

EDGEGRID_PYTHON_CONSTS = {
}

IMPORT_MODULES = ['akamai', 'akamai.edgegrid.edgegrid', 'akamai.edgegrid.edgerc']
IMPORT_CHECK = r"(?<![\w.])(?:akamai)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

EDGEGRID_PYTHON_HELP = [
    "# edgegrid_python - مكتبة akamai للغة APL",
]

_EDGEGRID_PYTHON_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _edgegrid_python_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in EDGEGRID_PYTHON_CONSTS:
        return EDGEGRID_PYTHON_CONSTS[word]
    if word in EDGEGRID_PYTHON_FUNCS:
        return EDGEGRID_PYTHON_FUNCS[word] + (open_paren or "")
    return match.group(0)


def EDGEGRID_PYTHON_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _EDGEGRID_PYTHON_TOKEN.sub(_edgegrid_python_replace, text)
