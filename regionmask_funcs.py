"""مولّد تلقائياً — مكتبة regionmask لـ APL.

مكتبة regionmask للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية regionmask، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

REGIONMASK_FUNCS = {
    "ريجيونماسك_كور_بلوت_بلوت_3D_ماسك": "regionmask.core.plot.plot_3D_mask",
    "ريجيونماسك_كور_بلوت_سيجمينتيز": "regionmask.core.plot.segmentize",
    "ريجيونماسك_كور_خيارات_جلب_خيارات": "regionmask.core.options.get_options",
    "ريجيونماسك_كور_خيارات_ضبط_خيارات": "regionmask.core.options.set_options",
    "ريجيونماسك_كور_ريجيونس_ريجيونس": "regionmask.core.regions.Regions",
    "ريجيونماسك_كور_ريجيونس_ريجيونس_إلى_جيوداتافرام": "regionmask.core.regions.Regions.to_geodataframe",
    "ريجيونماسك_كور_ريجيونس_ريجيونس_إلى_جيوسيريس": "regionmask.core.regions.Regions.to_geoseries",
    "ريجيونماسك_كور_ريجيونس_ريجيونس_إلى_داتافرام": "regionmask.core.regions.Regions.to_dataframe",
    "ريجيونماسك_كور_ريجيونس_ريجيونس_بلوت": "regionmask.core.regions.Regions.plot",
    "ريجيونماسك_كور_ريجيونس_ريجيونس_بلوت_ريجيونس": "regionmask.core.regions.Regions.plot_regions",
    "ريجيونماسك_كور_ريجيونس_ريجيونس_طبّق_مفاتيح": "regionmask.core.regions.Regions.map_keys",
    "ريجيونماسك_كور_ريجيونس_ريجيونس_فروم_جيوداتافرام": "regionmask.core.regions.Regions.from_geodataframe",
    "ريجيونماسك_كور_ريجيونس_ريجيونس_ماسك": "regionmask.core.regions.Regions.mask",
    "ريجيونماسك_كور_ريجيونس_ريجيونس_ماسك_3D": "regionmask.core.regions.Regions.mask_3D",
    "ريجيونماسك_كور_ريجيونس_ريجيونس_ماسك_3D_فراك_ابروكس": "regionmask.core.regions.Regions.mask_3D_frac_approx",
    "ريجيونماسك_كور_فورماتينج_ميب_ترونكات": "regionmask.core.formatting.maybe_truncate",
    "ريجيونماسك_كور_ماسك_ينفاليد_كوردس_خطأ": "regionmask.core.mask.InvalidCoordsError",
    "ريجيونماسك_كور_وتيلس_إنشاء_لون_لات_داتاري_فروم_باوندس": "regionmask.core.utils.create_lon_lat_dataarray_from_bounds",
    "ريجيونماسك_كور_وتيلس_سطّح_3D_ماسك": "regionmask.core.utils.flatten_3D_mask",
    "ريجيونماسك_كور_وتيلس_ونباكبيتس": "regionmask.core.utils.unpackbits",
    "ريجيونماسك_كور_وتيلس_يكوالي_سباسيد": "regionmask.core.utils.equally_spaced",
}

REGIONMASK_CONSTS = {
    "ريجيونماسك_كور_بلوت_TYPE_تشيكينج": "regionmask.core.plot.TYPE_CHECKING",
    "ريجيونماسك_كور_فورماتينج_TYPE_تشيكينج": "regionmask.core.formatting.TYPE_CHECKING",
}

IMPORT_MODULES = ['regionmask', 'regionmask.core.formatting', 'regionmask.core.mask', 'regionmask.core.options', 'regionmask.core.plot', 'regionmask.core.regions', 'regionmask.core.utils']
IMPORT_CHECK = r"(?<![\w.])(?:regionmask)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

REGIONMASK_HELP = [
    "# regionmask - مكتبة regionmask للغة APL",
]

_REGIONMASK_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _regionmask_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in REGIONMASK_CONSTS:
        return REGIONMASK_CONSTS[word]
    if word in REGIONMASK_FUNCS:
        return REGIONMASK_FUNCS[word] + (open_paren or "")
    return match.group(0)


def REGIONMASK_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _REGIONMASK_TOKEN.sub(_regionmask_replace, text)
