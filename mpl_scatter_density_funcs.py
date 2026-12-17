"""مولّد تلقائياً — مكتبة mpl_scatter_density لـ APL.

مكتبة mpl_scatter_density للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية mpl_scatter_density، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

MPL_SCATTER_DENSITY_FUNCS = {
    "مبل_سكاتير_دينسيتي_أساس_يماج_ارتيست_أساس_يماج_ارتيست": "mpl_scatter_density.base_image_artist.BaseImageArtist",
    "مبل_سكاتير_دينسيتي_أساس_يماج_ارتيست_أساس_يماج_ارتيست_احذف": "mpl_scatter_density.base_image_artist.BaseImageArtist.remove",
    "مبل_سكاتير_دينسيتي_أساس_يماج_ارتيست_أساس_يماج_ارتيست_جلب_ترانسفورم": "mpl_scatter_density.base_image_artist.BaseImageArtist.get_transform",
    "مبل_سكاتير_دينسيتي_أساس_يماج_ارتيست_أساس_يماج_ارتيست_جلب_يكستينت": "mpl_scatter_density.base_image_artist.BaseImageArtist.get_extent",
    "مبل_سكاتير_دينسيتي_أساس_يماج_ارتيست_أساس_يماج_ارتيست_ضبط": "mpl_scatter_density.base_image_artist.BaseImageArtist.set",
    "مبل_سكاتير_دينسيتي_أساس_يماج_ارتيست_أساس_يماج_ارتيست_ضبط_دبي": "mpl_scatter_density.base_image_artist.BaseImageArtist.set_dpi",
    "مبل_سكاتير_دينسيتي_أساس_يماج_ارتيست_أساس_يماج_ارتيست_عند_بريس": "mpl_scatter_density.base_image_artist.BaseImageArtist.on_press",
    "مبل_سكاتير_دينسيتي_أساس_يماج_ارتيست_أساس_يماج_ارتيست_عند_ريليس": "mpl_scatter_density.base_image_artist.BaseImageArtist.on_release",
    "مبل_سكاتير_دينسيتي_أساس_يماج_ارتيست_أساس_يماج_ارتيست_ماك_يماج": "mpl_scatter_density.base_image_artist.BaseImageArtist.make_image",
    "مبل_سكاتير_دينسيتي_أساس_يماج_ارتيست_سوبورتس_ريسيز": "mpl_scatter_density.base_image_artist.supports_resize",
    "مبل_سكاتير_دينسيتي_ثابت_بيانات_دينسيتي_هيلبير_ثابت_بيانات_دينسيتي_هيلبير": "mpl_scatter_density.fixed_data_density_helper.FixedDataDensityHelper",
    "مبل_سكاتير_دينسيتي_ثابت_بيانات_دينسيتي_هيلبير_ثابت_بيانات_دينسيتي_هيلبير_دونريس": "mpl_scatter_density.fixed_data_density_helper.FixedDataDensityHelper.downres",
    "مبل_سكاتير_دينسيتي_ثابت_بيانات_دينسيتي_هيلبير_ثابت_بيانات_دينسيتي_هيلبير_ضبط_ك": "mpl_scatter_density.fixed_data_density_helper.FixedDataDensityHelper.set_c",
    "مبل_سكاتير_دينسيتي_ثابت_بيانات_دينسيتي_هيلبير_ثابت_بيانات_دينسيتي_هيلبير_ضبط_كسي": "mpl_scatter_density.fixed_data_density_helper.FixedDataDensityHelper.set_xy",
    "مبل_سكاتير_دينسيتي_ثابت_بيانات_دينسيتي_هيلبير_ثابت_بيانات_دينسيتي_هيلبير_وبريس": "mpl_scatter_density.fixed_data_density_helper.FixedDataDensityHelper.upres",
    "مبل_سكاتير_دينسيتي_جينيريك_دينسيتي_ارتيست_جينيريك_دينسيتي_ارتيست": "mpl_scatter_density.generic_density_artist.GenericDensityArtist",
    "مبل_سكاتير_دينسيتي_جينيريك_دينسيتي_ارتيست_جينيريك_دينسيتي_ارتيست_ضبط": "mpl_scatter_density.generic_density_artist.GenericDensityArtist.set",
    "مبل_سكاتير_دينسيتي_جينيريك_دينسيتي_ارتيست_جينيريك_دينسيتي_ارتيست_ضبط_بيانات": "mpl_scatter_density.generic_density_artist.GenericDensityArtist.set_data",
    "مبل_سكاتير_دينسيتي_جينيريك_دينسيتي_ارتيست_جينيريك_دينسيتي_ارتيست_ضبط_كليم": "mpl_scatter_density.generic_density_artist.GenericDensityArtist.set_clim",
    "مبل_سكاتير_دينسيتي_جينيريك_دينسيتي_ارتيست_جينيريك_دينسيتي_ارتيست_ضبط_كولور": "mpl_scatter_density.generic_density_artist.GenericDensityArtist.set_color",
    "مبل_سكاتير_دينسيتي_جينيريك_دينسيتي_ارتيست_جينيريك_دينسيتي_ارتيست_ضبط_نورم": "mpl_scatter_density.generic_density_artist.GenericDensityArtist.set_norm",
    "مبل_سكاتير_دينسيتي_سكاتير_دينسيتي_ارتيست_سكاتير_دينسيتي_ارتيست": "mpl_scatter_density.scatter_density_artist.ScatterDensityArtist",
    "مبل_سكاتير_دينسيتي_سكاتير_دينسيتي_ارتيست_سكاتير_دينسيتي_ارتيست_ضبط": "mpl_scatter_density.scatter_density_artist.ScatterDensityArtist.set",
    "مبل_سكاتير_دينسيتي_سكاتير_دينسيتي_ارتيست_سكاتير_دينسيتي_ارتيست_ضبط_ك": "mpl_scatter_density.scatter_density_artist.ScatterDensityArtist.set_c",
    "مبل_سكاتير_دينسيتي_سكاتير_دينسيتي_ارتيست_سكاتير_دينسيتي_ارتيست_ضبط_كسي": "mpl_scatter_density.scatter_density_artist.ScatterDensityArtist.set_xy",
    "مبل_سكاتير_دينسيتي_سكاتير_دينسيتي_ارتيست_سكاتير_دينسيتي_ارتيست_عند_بريس": "mpl_scatter_density.scatter_density_artist.ScatterDensityArtist.on_press",
    "مبل_سكاتير_دينسيتي_سكاتير_دينسيتي_ارتيست_سكاتير_دينسيتي_ارتيست_عند_ريليس": "mpl_scatter_density.scatter_density_artist.ScatterDensityArtist.on_release",
    "مبل_سكاتير_دينسيتي_سكاتير_دينسيتي_اكسيس_سكاتير_دينسيتي_اكسيس": "mpl_scatter_density.scatter_density_axes.ScatterDensityAxes",
    "مبل_سكاتير_دينسيتي_سكاتير_دينسيتي_اكسيس_سكاتير_دينسيتي_اكسيس_سكاتير_دينسيتي": "mpl_scatter_density.scatter_density_axes.ScatterDensityAxes.scatter_density",
    "مبل_سكاتير_دينسيتي_سكاتير_دينسيتي_اكسيس_سكاتير_دينسيتي_اكسيس_ضبط": "mpl_scatter_density.scatter_density_axes.ScatterDensityAxes.set",
    "مبل_سكاتير_دينسيتي_كولور_ماك_كماب": "mpl_scatter_density.color.make_cmap",
}

MPL_SCATTER_DENSITY_CONSTS = {
}

IMPORT_MODULES = ['mpl_scatter_density', 'mpl_scatter_density.base_image_artist', 'mpl_scatter_density.color', 'mpl_scatter_density.fixed_data_density_helper', 'mpl_scatter_density.generic_density_artist', 'mpl_scatter_density.scatter_density_artist', 'mpl_scatter_density.scatter_density_axes']
IMPORT_CHECK = r"(?<![\w.])(?:mpl_scatter_density)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

MPL_SCATTER_DENSITY_HELP = [
    "# mpl_scatter_density - مكتبة mpl_scatter_density للغة APL",
]

_MPL_SCATTER_DENSITY_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _mpl_scatter_density_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in MPL_SCATTER_DENSITY_CONSTS:
        return MPL_SCATTER_DENSITY_CONSTS[word]
    if word in MPL_SCATTER_DENSITY_FUNCS:
        return MPL_SCATTER_DENSITY_FUNCS[word] + (open_paren or "")
    return match.group(0)


def MPL_SCATTER_DENSITY_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _MPL_SCATTER_DENSITY_TOKEN.sub(_mpl_scatter_density_replace, text)
