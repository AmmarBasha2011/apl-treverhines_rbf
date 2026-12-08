"""مولّد تلقائياً — مكتبة treverhines_rbf لـ APL.

مكتبة rbf للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية rbf، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

TREVERHINES_RBF_FUNCS = {
    "ربف_باسيس_RBF": "rbf.basis.RBF",
    "ربف_باسيس_RBF_امسح_ذاكرة_مؤقتة": "rbf.basis.RBF.clear_cache",
    "ربف_باسيس_RBF_سينتير_قيمة": "rbf.basis.RBF.center_value",
    "ربف_باسيس_أضف_بريكومبيليد_إلى_ربف_كاتشيس": "rbf.basis.add_precompiled_to_rbf_caches",
    "ربف_باسيس_امسح_ربف_كاتشيس": "rbf.basis.clear_rbf_caches",
    "ربف_باسيس_جلب_ر": "rbf.basis.get_r",
    "ربف_باسيس_جلب_ربف": "rbf.basis.get_rbf",
    "ربف_باسيس_جلب_يبس": "rbf.basis.get_eps",
    "ربف_باسيس_سبارس_RBF": "rbf.basis.SparseRBF",
    "ربف_بد_دومين_اس_دومين": "rbf.pde.domain.as_domain",
    "ربف_بد_دومين_دومين": "rbf.pde.domain.Domain",
    "ربف_بد_دومين_دومين_بويلد_رتري": "rbf.pde.domain.Domain.build_rtree",
    "ربف_بد_دومين_دومين_تقاطع_بوينت": "rbf.pde.domain.Domain.intersection_point",
    "ربف_بد_دومين_دومين_تقاطع_عدد": "rbf.pde.domain.Domain.intersection_count",
    "ربف_بد_دومين_دومين_سناب": "rbf.pde.domain.Domain.snap",
    "ربف_بد_دومين_دومين_ورينت_سيمبليسيس": "rbf.pde.domain.Domain.orient_simplices",
    "ربف_بد_دومين_دومين_يحتوي": "rbf.pde.domain.Domain.contains",
    "ربف_بد_دومين_سفير": "rbf.pde.domain.sphere",
    "ربف_بد_دومين_سكوار": "rbf.pde.domain.square",
    "ربف_بد_دومين_سيركل": "rbf.pde.domain.circle",
    "ربف_بد_دومين_كوب": "rbf.pde.domain.cube",
    "ربف_بد_فد_ويغت_ماتريكس": "rbf.pde.fd.weight_matrix",
    "ربف_بد_فد_ويغتس": "rbf.pde.fd.weights",
    "ربف_بد_نوديس_أدنى_ينيرجي_نوديس": "rbf.pde.nodes.min_energy_nodes",
    "ربف_بد_نوديس_بريبار_نوديس": "rbf.pde.nodes.prepare_nodes",
    "ربف_بد_نوديس_بويسون_ديسك_نوديس": "rbf.pde.nodes.poisson_disc_nodes",
    "ربف_بد_نوديس_ديسبيرس": "rbf.pde.nodes.disperse",
    "ربف_بد_نوديس_نيغبور_ارجسورت": "rbf.pde.nodes.neighbor_argsort",
    "ربف_بد_هالتون_جلوبال_هالتون_تسلسل": "rbf.pde.halton.GlobalHaltonSequence",
    "ربف_بد_هالتون_هالتون_تسلسل": "rbf.pde.halton.HaltonSequence",
    "ربف_بد_هالتون_هالتون_تسلسل_راندينت": "rbf.pde.halton.HaltonSequence.randint",
    "ربف_بد_هالتون_هالتون_تسلسل_عشوائي": "rbf.pde.halton.HaltonSequence.random",
    "ربف_بد_هالتون_هالتون_تسلسل_ونيفورم": "rbf.pde.halton.HaltonSequence.uniform",
    "ربف_بد_يلاستيك_يلاستيك_2_د_بودي_فورك": "rbf.pde.elastic.elastic2d_body_force",
    "ربف_بد_يلاستيك_يلاستيك_2_د_ديسبلاسيمينت": "rbf.pde.elastic.elastic2d_displacement",
    "ربف_بد_يلاستيك_يلاستيك_2_د_سورفاك_فورك": "rbf.pde.elastic.elastic2d_surface_force",
    "ربف_بد_يلاستيك_يلاستيك_3_د_بودي_فورك": "rbf.pde.elastic.elastic3d_body_force",
    "ربف_بد_يلاستيك_يلاستيك_3_د_ديسبلاسيمينت": "rbf.pde.elastic.elastic3d_displacement",
    "ربف_بد_يلاستيك_يلاستيك_3_د_سورفاك_فورك": "rbf.pde.elastic.elastic3d_surface_force",
    "ربف_جاوس_اوتليرس": "rbf.gauss.outliers",
    "ربف_جاوس_جاوسيان_بروسيس": "rbf.gauss.GaussianProcess",
    "ربف_جاوس_جاوسيان_بروسيس_أضف": "rbf.gauss.GaussianProcess.add",
    "ربف_جاوس_جاوسيان_بروسيس_اوتليرس": "rbf.gauss.GaussianProcess.outliers",
    "ربف_جاوس_جاوسيان_بروسيس_باسيس": "rbf.gauss.GaussianProcess.basis",
    "ربف_جاوس_جاوسيان_بروسيس_ديفيرينتيات": "rbf.gauss.GaussianProcess.differentiate",
    "ربف_جاوس_جاوسيان_بروسيس_سكال": "rbf.gauss.GaussianProcess.scale",
    "ربف_جاوس_جاوسيان_بروسيس_سوبتراكت": "rbf.gauss.GaussianProcess.subtract",
    "ربف_جاوس_جاوسيان_بروسيس_شرط": "rbf.gauss.GaussianProcess.condition",
    "ربف_جاوس_جاوسيان_بروسيس_عينة": "rbf.gauss.GaussianProcess.sample",
    "ربف_جاوس_جاوسيان_بروسيس_فاريانك": "rbf.gauss.GaussianProcess.variance",
    "ربف_جاوس_جاوسيان_بروسيس_كوفاريانك": "rbf.gauss.GaussianProcess.covariance",
    "ربف_جاوس_جاوسيان_بروسيس_ليكيليهود": "rbf.gauss.GaussianProcess.likelihood",
    "ربف_جاوس_جاوسيان_بروسيس_متوسط": "rbf.gauss.GaussianProcess.mean",
    "ربف_جاوس_جاوسيان_بروسيس_ميمويز": "rbf.gauss.GaussianProcess.memoize",
    "ربف_جاوس_جاوسيان_بروسيس_مينسد": "rbf.gauss.GaussianProcess.meansd",
    "ربف_جاوس_جاوسيان_بروسيس_هل_بوسيتيف_ديفينيت": "rbf.gauss.GaussianProcess.is_positive_definite",
    "ربف_جاوس_جباسيس": "rbf.gauss.gpbasis",
    "ربف_جاوس_جبجيبس": "rbf.gauss.gpgibbs",
    "ربف_جاوس_جبس": "rbf.gauss.gpse",
    "ربف_جاوس_جبولي": "rbf.gauss.gppoly",
    "ربف_جاوس_جبيسو": "rbf.gauss.gpiso",
    "ربف_جاوس_جبيكسب": "rbf.gauss.gpexp",
    "ربف_جاوس_ديفيرينتياتور": "rbf.gauss.differentiator",
    "ربف_جاوس_زيرو_دينس_كوفاريانك": "rbf.gauss.zero_dense_covariance",
    "ربف_جاوس_زيرو_سبارس_كوفاريانك": "rbf.gauss.zero_sparse_covariance",
    "ربف_جاوس_زيرو_فاريانك": "rbf.gauss.zero_variance",
    "ربف_جاوس_زيرو_متوسط": "rbf.gauss.zero_mean",
    "ربف_جاوس_كوفاريانك_ديفيرينتياتور": "rbf.gauss.covariance_differentiator",
    "ربف_جاوس_ليكيليهود": "rbf.gauss.likelihood",
    "ربف_جاوس_يمبتي_باسيس": "rbf.gauss.empty_basis",
    "ربف_جبروك_اوتليرس": "rbf.gproc.outliers",
    "ربف_جبروك_جاوسيان_بروسيس": "rbf.gproc.GaussianProcess",
    "ربف_جبروك_جاوسيان_بروسيس_أضف": "rbf.gproc.GaussianProcess.add",
    "ربف_جبروك_جاوسيان_بروسيس_اوتليرس": "rbf.gproc.GaussianProcess.outliers",
    "ربف_جبروك_جاوسيان_بروسيس_باسيس": "rbf.gproc.GaussianProcess.basis",
    "ربف_جبروك_جاوسيان_بروسيس_ديفيرينتيات": "rbf.gproc.GaussianProcess.differentiate",
    "ربف_جبروك_جاوسيان_بروسيس_سجل_ليكيليهود": "rbf.gproc.GaussianProcess.log_likelihood",
    "ربف_جبروك_جاوسيان_بروسيس_سكال": "rbf.gproc.GaussianProcess.scale",
    "ربف_جبروك_جاوسيان_بروسيس_سوبتراكت": "rbf.gproc.GaussianProcess.subtract",
    "ربف_جبروك_جاوسيان_بروسيس_شرط": "rbf.gproc.GaussianProcess.condition",
    "ربف_جبروك_جاوسيان_بروسيس_عينة": "rbf.gproc.GaussianProcess.sample",
    "ربف_جبروك_جاوسيان_بروسيس_فاريانك": "rbf.gproc.GaussianProcess.variance",
    "ربف_جبروك_جاوسيان_بروسيس_كوفاريانك": "rbf.gproc.GaussianProcess.covariance",
    "ربف_جبروك_جاوسيان_بروسيس_متوسط": "rbf.gproc.GaussianProcess.mean",
    "ربف_جبروك_جاوسيان_بروسيس_هل_بوسيتيف_ديفينيت": "rbf.gproc.GaussianProcess.is_positive_definite",
    "ربف_جبروك_جبجيبس": "rbf.gproc.gpgibbs",
    "ربف_جبروك_جبولي": "rbf.gproc.gppoly",
    "ربف_جبروك_جبيسو": "rbf.gproc.gpiso",
    "ربف_جبروك_ديفيرينتياتور": "rbf.gproc.differentiator",
    "ربف_جبروك_زيرو_فاريانك": "rbf.gproc.zero_variance",
    "ربف_جبروك_زيرو_كوفاريانك": "rbf.gproc.zero_covariance",
    "ربف_جبروك_زيرو_متوسط": "rbf.gproc.zero_mean",
    "ربف_جبروك_سجل_ليكيليهود": "rbf.gproc.log_likelihood",
    "ربف_جبروك_عينة": "rbf.gproc.sample",
    "ربف_جبروك_كوفاريانك_ديفيرينتياتور": "rbf.gproc.covariance_differentiator",
    "ربف_جبروك_نيف_فاريانك_كونستروكتور": "rbf.gproc.naive_variance_constructor",
    "ربف_جبروك_يمبتي_باسيس": "rbf.gproc.empty_basis",
    "ربف_لينالج_GMRES_سولفير": "rbf.linalg.GMRESSolver",
    "ربف_لينالج_GMRES_سولفير_سولف": "rbf.linalg.GMRESSolver.solve",
    "ربف_لينالج_اس_اري": "rbf.linalg.as_array",
    "ربف_لينالج_اس_سبارس_ور_اري": "rbf.linalg.as_sparse_or_array",
    "ربف_لينالج_بارتيتيونيد_بوس_ديف_سولفير": "rbf.linalg.PartitionedPosDefSolver",
    "ربف_لينالج_بارتيتيونيد_بوس_ديف_سولفير_سولف": "rbf.linalg.PartitionedPosDefSolver.solve",
    "ربف_لينالج_بارتيتيونيد_سولفير": "rbf.linalg.PartitionedSolver",
    "ربف_لينالج_بارتيتيونيد_سولفير_سولف": "rbf.linalg.PartitionedSolver.solve",
    "ربف_لينالج_بوس_ديف_سولفير": "rbf.linalg.PosDefSolver",
    "ربف_لينالج_بوس_ديف_سولفير_L": "rbf.linalg.PosDefSolver.L",
    "ربف_لينالج_بوس_ديف_سولفير_سجل_ديت": "rbf.linalg.PosDefSolver.log_det",
    "ربف_لينالج_بوس_ديف_سولفير_سولف": "rbf.linalg.PosDefSolver.solve",
    "ربف_لينالج_بوس_ديف_سولفير_سولف_L": "rbf.linalg.PosDefSolver.solve_L",
    "ربف_لينالج_سولفير": "rbf.linalg.Solver",
    "ربف_لينالج_سولفير_سولف": "rbf.linalg.Solver.solve",
    "ربف_لينالج_هل_بوسيتيف_ديفينيت": "rbf.linalg.is_positive_definite",
    "ربف_وتيلس_KD_تري": "rbf.utils.KDTree",
    "ربف_وتيلس_KD_تري_كويري": "rbf.utils.KDTree.query",
    "ربف_وتيلس_اسيرت_شاب": "rbf.utils.assert_shape",
    "ربف_وتيلس_امسح_ميمويز_كاتشيس": "rbf.utils.clear_memoize_caches",
    "ربف_وتيلس_جلب_ارج_عدد": "rbf.utils.get_arg_count",
    "ربف_وتيلس_ميمويز": "rbf.utils.Memoize",
    "ربف_وتيلس_ميمويز_اري_ينبوت": "rbf.utils.MemoizeArrayInput",
    "ربف_وتيلس_ميمويز_امسح_ذاكرة_مؤقتة": "rbf.utils.Memoize.clear_cache",
    "ربف_وتيلس_نو_شاب_اسيرتيونس": "rbf.utils.no_shape_assertions",
    "ربف_ينتيربولات_K_نيريست_RBF_ينتيربولانت": "rbf.interpolate.KNearestRBFInterpolant",
    "ربف_ينتيربولات_RBF_ينتيربولانت": "rbf.interpolate.RBFInterpolant",
    "ربف_ينتيربولات_RBF_ينتيربولانت_جمل": "rbf.interpolate.RBFInterpolant.gml",
    "ربف_ينتيربولات_RBF_ينتيربولانت_لوكف": "rbf.interpolate.RBFInterpolant.loocv",
}

TREVERHINES_RBF_CONSTS = {
    "ربف_بد_هالتون_جلوبال_هالتون_تسلسل_COUNT": "rbf.pde.halton.GlobalHaltonSequence.COUNT",
    "ربف_لينالج_HAS_تشولمود": "rbf.linalg.HAS_CHOLMOD",
    "ربف_لينالج_تشولمود_MSG": "rbf.linalg.CHOLMOD_MSG",
}

IMPORT_MODULES = ['rbf', 'rbf.basis', 'rbf.gauss', 'rbf.gproc', 'rbf.interpolate', 'rbf.linalg', 'rbf.pde.domain', 'rbf.pde.elastic', 'rbf.pde.fd', 'rbf.pde.halton', 'rbf.pde.nodes', 'rbf.utils']
IMPORT_CHECK = r"(?<![\w.])(?:rbf)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

TREVERHINES_RBF_HELP = [
    "# treverhines_rbf - مكتبة rbf للغة APL",
]

_TREVERHINES_RBF_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _treverhines_rbf_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in TREVERHINES_RBF_CONSTS:
        return TREVERHINES_RBF_CONSTS[word]
    if word in TREVERHINES_RBF_FUNCS:
        return TREVERHINES_RBF_FUNCS[word] + (open_paren or "")
    return match.group(0)


def TREVERHINES_RBF_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _TREVERHINES_RBF_TOKEN.sub(_treverhines_rbf_replace, text)
