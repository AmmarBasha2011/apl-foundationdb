"""مولّد تلقائياً — مكتبة foundationdb لـ APL.

مكتبة fdb للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية fdb، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

FOUNDATIONDB_FUNCS = {
    "فدب_ابي_فيرسيون": "fdb.api_version",
    "فدب_افتح": "fdb.open",
    "فدب_ترانساكتيونال": "fdb.transactional",
    "فدب_جلب_ابي_فيرسيون": "fdb.get_api_version",
    "فدب_سوبسباك_يمبل_سوبسباك": "fdb.subspace_impl.Subspace",
    "فدب_سوبسباك_يمبل_سوبسباك_اس_فاونداتيوندب_مفتاح": "fdb.subspace_impl.Subspace.as_foundationdb_key",
    "فدب_سوبسباك_يمبل_سوبسباك_باك": "fdb.subspace_impl.Subspace.pack",
    "فدب_سوبسباك_يمبل_سوبسباك_باك_ويث_فيرسيونستامب": "fdb.subspace_impl.Subspace.pack_with_versionstamp",
    "فدب_سوبسباك_يمبل_سوبسباك_سوبسباك": "fdb.subspace_impl.Subspace.subspace",
    "فدب_سوبسباك_يمبل_سوبسباك_مدى": "fdb.subspace_impl.Subspace.range",
    "فدب_سوبسباك_يمبل_سوبسباك_مفتاح": "fdb.subspace_impl.Subspace.key",
    "فدب_سوبسباك_يمبل_سوبسباك_ونباك": "fdb.subspace_impl.Subspace.unpack",
    "فدب_سوبسباك_يمبل_سوبسباك_يحتوي": "fdb.subspace_impl.Subspace.contains",
    "فدب_صف_باك": "fdb.tuple.pack",
    "فدب_صف_باك_ويث_فيرسيونستامب": "fdb.tuple.pack_with_versionstamp",
    "فدب_صف_سينجل_عشري": "fdb.tuple.SingleFloat",
    "فدب_صف_فيرسيونستامب": "fdb.tuple.Versionstamp",
    "فدب_صف_فيرسيونستامب_إلى_بايتات": "fdb.tuple.Versionstamp.to_bytes",
    "فدب_صف_فيرسيونستامب_فاليدات_تر_فيرسيون": "fdb.tuple.Versionstamp.validate_tr_version",
    "فدب_صف_فيرسيونستامب_فاليدات_وسير_فيرسيون": "fdb.tuple.Versionstamp.validate_user_version",
    "فدب_صف_فيرسيونستامب_فروم_بايتات": "fdb.tuple.Versionstamp.from_bytes",
    "فدب_صف_فيرسيونستامب_كومبليتيد": "fdb.tuple.Versionstamp.completed",
    "فدب_صف_فيرسيونستامب_هل_كومبليت": "fdb.tuple.Versionstamp.is_complete",
    "فدب_صف_فيرسيونستامب_ينكومبليت": "fdb.tuple.Versionstamp.incomplete",
    "فدب_صف_كومبار": "fdb.tuple.compare",
    "فدب_صف_مدى": "fdb.tuple.range",
    "فدب_صف_ونباك": "fdb.tuple.unpack",
    "فدب_صف_يملك_ينكومبليت_فيرسيونستامب": "fdb.tuple.has_incomplete_versionstamp",
    "فدب_هل_ابي_فيرسيون_سيليكتيد": "fdb.is_api_version_selected",
}

FOUNDATIONDB_CONSTS = {
    "فدب_ابيفيرسيون_FDB_فيرسيون": "fdb.apiversion.FDB_VERSION",
    "فدب_ابيفيرسيون_لاتيست_API_فيرسيون": "fdb.apiversion.LATEST_API_VERSION",
    "فدب_صف_BYTES_CODE": "fdb.tuple.BYTES_CODE",
    "فدب_صف_FALSE_CODE": "fdb.tuple.FALSE_CODE",
    "فدب_صف_FLOAT_CODE": "fdb.tuple.FLOAT_CODE",
    "فدب_صف_INT_ZERO_CODE": "fdb.tuple.INT_ZERO_CODE",
    "فدب_صف_NEG_INT_START": "fdb.tuple.NEG_INT_START",
    "فدب_صف_NULL_CODE": "fdb.tuple.NULL_CODE",
    "فدب_صف_POS_INT_END": "fdb.tuple.POS_INT_END",
    "فدب_صف_TRUE_CODE": "fdb.tuple.TRUE_CODE",
    "فدب_صف_UUID_CODE": "fdb.tuple.UUID_CODE",
    "فدب_صف_داوبل_CODE": "fdb.tuple.DOUBLE_CODE",
    "فدب_صف_فيرسيونستامب_CODE": "fdb.tuple.VERSIONSTAMP_CODE",
    "فدب_صف_فيرسيونستامب_طول": "fdb.tuple.Versionstamp.LENGTH",
    "فدب_صف_نص_CODE": "fdb.tuple.STRING_CODE",
    "فدب_صف_نيستيد_CODE": "fdb.tuple.NESTED_CODE",
    "فدب_لاتيست_API_فيرسيون": "fdb.LATEST_API_VERSION",
}

IMPORT_MODULES = ['fdb', 'fdb.apiversion', 'fdb.subspace_impl', 'fdb.tuple']
IMPORT_CHECK = r"(?<![\w.])(?:fdb)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

FOUNDATIONDB_HELP = [
    "# foundationdb - مكتبة fdb للغة APL",
]

_FOUNDATIONDB_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _foundationdb_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in FOUNDATIONDB_CONSTS:
        return FOUNDATIONDB_CONSTS[word]
    if word in FOUNDATIONDB_FUNCS:
        return FOUNDATIONDB_FUNCS[word] + (open_paren or "")
    return match.group(0)


def FOUNDATIONDB_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _FOUNDATIONDB_TOKEN.sub(_foundationdb_replace, text)
